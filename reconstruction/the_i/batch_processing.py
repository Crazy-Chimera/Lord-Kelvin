"""Deterministic, resumable, integrity-checked batch processing primitives."""
from __future__ import annotations
import argparse, hashlib, json, os, tempfile
from pathlib import Path
from typing import Any, Callable, Iterable

SCHEMA_VERSION = "agent-omega.resumable-batch-checkpoint/0.3.53"

def canonical_bytes(value: Any) -> bytes:
    return json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":"), allow_nan=False).encode("utf-8")

def sha256_json(value: Any) -> str:
    return hashlib.sha256(canonical_bytes(value)).hexdigest()

def _checkpoint_hashable(checkpoint: dict) -> dict:
    return {k: v for k, v in checkpoint.items() if k != "checkpoint_sha256"}

def seal_checkpoint(checkpoint: dict) -> dict:
    result = dict(checkpoint)
    result["checkpoint_sha256"] = sha256_json(_checkpoint_hashable(result))
    return result

def _atomic_write(path: Path, payload: dict) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    data = json.dumps(payload, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False) + "\n"
    fd, temp_name = tempfile.mkstemp(prefix=f".{path.name}.", suffix=".tmp", dir=str(path.parent))
    try:
        with os.fdopen(fd, "w", encoding="utf-8", newline="\n") as stream:
            stream.write(data); stream.flush(); os.fsync(stream.fileno())
        os.replace(temp_name, path)
        try:
            dir_fd = os.open(str(path.parent), os.O_RDONLY)
            try: os.fsync(dir_fd)
            finally: os.close(dir_fd)
        except OSError: pass
    except BaseException:
        try: os.unlink(temp_name)
        except FileNotFoundError: pass
        raise

def new_checkpoint(records: list, processor_id: str, chunk_size: int) -> dict:
    return seal_checkpoint({"schema_version": SCHEMA_VERSION, "plan_sha256": sha256_json(records),
        "record_count": len(records), "processor_id": processor_id, "chunk_size": chunk_size,
        "next_index": 0, "outputs": [], "chunks": [], "chain_head": "0" * 64})

def validate_checkpoint(checkpoint: dict, records: list, processor_id: str, chunk_size: int) -> dict:
    errors = []
    if checkpoint.get("schema_version") != SCHEMA_VERSION: errors.append("CHECKPOINT_SCHEMA_MISMATCH")
    if checkpoint.get("plan_sha256") != sha256_json(records) or checkpoint.get("record_count") != len(records): errors.append("INPUT_PLAN_MISMATCH")
    if checkpoint.get("processor_id") != processor_id: errors.append("PROCESSOR_ID_MISMATCH")
    if checkpoint.get("chunk_size") != chunk_size: errors.append("CHUNK_SIZE_MISMATCH")
    outputs, chunks = checkpoint.get("outputs"), checkpoint.get("chunks")
    if not isinstance(outputs, list) or not isinstance(chunks, list):
        errors.append("CHECKPOINT_COLLECTION_INVALID"); outputs, chunks = [], []
    cursor, previous = 0, "0" * 64
    for i, chunk in enumerate(chunks):
        start, end = chunk.get("start"), chunk.get("end")
        if chunk.get("index") != i or start != cursor or not isinstance(end, int) or end <= start or end > len(records):
            errors.append("CHUNK_RANGE_INVALID"); break
        if end != min(start + chunk_size, len(records)): errors.append("CHUNK_SIZE_BOUNDARY_INVALID")
        if chunk.get("input_sha256") != sha256_json(records[start:end]): errors.append("CHUNK_INPUT_HASH_MISMATCH")
        chunk_outputs = outputs[start:end] if len(outputs) >= end else None
        if chunk_outputs is None or chunk.get("output_sha256") != sha256_json(chunk_outputs): errors.append("CHUNK_OUTPUT_HASH_MISMATCH")
        if chunk.get("previous_chain_hash") != previous: errors.append("CHAIN_LINK_MISMATCH")
        if chunk.get("chunk_sha256") != sha256_json({k:v for k,v in chunk.items() if k != "chunk_sha256"}): errors.append("CHUNK_HASH_MISMATCH")
        previous, cursor = chunk.get("chunk_sha256", ""), end
    if checkpoint.get("next_index") != cursor or len(outputs) != cursor: errors.append("CHECKPOINT_CURSOR_MISMATCH")
    if checkpoint.get("chain_head") != previous: errors.append("CHAIN_HEAD_MISMATCH")
    if checkpoint.get("checkpoint_sha256") != sha256_json(_checkpoint_hashable(checkpoint)): errors.append("CHECKPOINT_HASH_MISMATCH")
    return {"ok": not errors, "error_count": len(errors), "errors": errors, "next_index": cursor,
            "completed_chunks": len(chunks), "record_count": len(records)}

def run_batch(records: Iterable[Any], processor: Callable[[Any], Any], *, processor_id: str,
              checkpoint_path: str | os.PathLike, chunk_size: int = 25,
              max_chunks: int | None = None, resume: bool = True) -> dict:
    """Process ordered JSON-compatible records; persist after each complete chunk."""
    items = list(records)
    if not isinstance(processor_id, str) or not processor_id: raise ValueError("processor_id must be a non-empty stable version identifier")
    if isinstance(chunk_size, bool) or not isinstance(chunk_size, int) or chunk_size < 1: raise ValueError("chunk_size must be a positive integer")
    if max_chunks is not None and (isinstance(max_chunks, bool) or not isinstance(max_chunks, int) or max_chunks < 0): raise ValueError("max_chunks must be non-negative or None")
    path = Path(checkpoint_path)
    if path.exists():
        if not resume: raise FileExistsError(f"checkpoint already exists: {path}")
        checkpoint = json.loads(path.read_text(encoding="utf-8"))
        validation = validate_checkpoint(checkpoint, items, processor_id, chunk_size)
        if not validation["ok"]: raise ValueError("checkpoint integrity validation failed: " + ",".join(validation["errors"]))
    else:
        checkpoint = new_checkpoint(items, processor_id, chunk_size); _atomic_write(path, checkpoint)
    processed_chunks = 0
    while checkpoint["next_index"] < len(items):
        if max_chunks is not None and processed_chunks >= max_chunks: break
        start = checkpoint["next_index"]; end = min(start + chunk_size, len(items))
        batch_outputs = [processor(record) for record in items[start:end]]
        canonical_bytes(batch_outputs)
        chunk = {"index": len(checkpoint["chunks"]), "start": start, "end": end,
                 "input_sha256": sha256_json(items[start:end]), "output_sha256": sha256_json(batch_outputs),
                 "previous_chain_hash": checkpoint["chain_head"]}
        chunk["chunk_sha256"] = sha256_json(chunk)
        updated = dict(checkpoint); updated["outputs"] = checkpoint["outputs"] + batch_outputs
        updated["chunks"] = checkpoint["chunks"] + [chunk]; updated["next_index"] = end
        updated["chain_head"] = chunk["chunk_sha256"]
        checkpoint = seal_checkpoint(updated); _atomic_write(path, checkpoint); processed_chunks += 1
    integrity = validate_checkpoint(checkpoint, items, processor_id, chunk_size)
    if not integrity["ok"]: raise RuntimeError("post-commit checkpoint validation failed")
    return {"complete": checkpoint["next_index"] == len(items), "processed_this_call": sum(
        c["end"]-c["start"] for c in (checkpoint["chunks"][-processed_chunks:] if processed_chunks else [])),
        "next_index": checkpoint["next_index"], "record_count": len(items),
        "completed_chunks": len(checkpoint["chunks"]), "outputs": list(checkpoint["outputs"]),
        "checkpoint_sha256": checkpoint["checkpoint_sha256"], "integrity": integrity}

def self_check() -> dict:
    import tempfile
    records = [{"id": i, "value": i * 2} for i in range(7)]
    with tempfile.TemporaryDirectory() as tmp:
        path = Path(tmp) / "checkpoint.json"
        first = run_batch(records, lambda r: {"id":r["id"],"value":r["value"]+1},
            processor_id="self-check/1", checkpoint_path=path, chunk_size=2, max_chunks=2)
        second = run_batch(records, lambda r: {"id":r["id"],"value":r["value"]+1},
            processor_id="self-check/1", checkpoint_path=path, chunk_size=2)
        if first["complete"] or not second["complete"] or len(second["outputs"]) != len(records): raise AssertionError("resume self-check failed")
        return {"ok":True,"paused_after_index":first["next_index"],"resumed_to_index":second["next_index"],
                "chunks":second["completed_chunks"],"checkpoint_sha256":second["checkpoint_sha256"]}

def main():
    parser=argparse.ArgumentParser(); parser.add_argument("--self-check",action="store_true"); parser.add_argument("--json",action="store_true")
    parser.parse_args(); result=self_check(); print(json.dumps(result,ensure_ascii=False,indent=2)); raise SystemExit(0 if result["ok"] else 1)
if __name__=="__main__": main()
