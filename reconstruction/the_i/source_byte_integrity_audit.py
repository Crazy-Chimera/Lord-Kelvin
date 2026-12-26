"""Verify source PDF bytes against the recorded manifest when files are available (v0.3.56)."""
from __future__ import annotations
import argparse, hashlib, json
from pathlib import Path
from .source_document_manifest import BASE as MANIFEST

def audit_source_bytes(source_dir=None, manifest=None):
    data = manifest if manifest is not None else json.loads(MANIFEST.read_text(encoding="utf-8"))
    root = Path(source_dir) if source_dir is not None else None
    rows, errors, unknown = [], [], []
    for i, doc in enumerate(data.get("documents", [])):
        filename = doc.get("filename", "")
        path = root / filename if root is not None else None
        if path is None or not path.is_file():
            rows.append({"document_id": doc.get("document_id"), "filename": filename,
                         "status": "BYTES_UNAVAILABLE", "expected_sha256": doc.get("sha256")})
            unknown.append({"code": "SOURCE_BYTES_UNAVAILABLE", "location": f"documents[{i}]"})
            continue
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        size = path.stat().st_size
        match = digest == doc.get("sha256")
        rows.append({"document_id": doc.get("document_id"), "filename": filename,
                     "status": "MATCH" if match else "HASH_MISMATCH",
                     "expected_sha256": doc.get("sha256"), "actual_sha256": digest,
                     "size_bytes": size})
        if not match:
            errors.append({"code": "SOURCE_SHA256_MISMATCH", "location": f"documents[{i}]",
                           "expected": doc.get("sha256"), "actual": digest})
    return {"validator": "agent-omega.source-byte-integrity-audit/0.3.56",
            "ok": not errors, "error_count": len(errors), "unknown_count": len(unknown),
            "document_count": len(rows), "matched_count": sum(r["status"] == "MATCH" for r in rows),
            "unavailable_count": sum(r["status"] == "BYTES_UNAVAILABLE" for r in rows),
            "mismatch_count": sum(r["status"] == "HASH_MISMATCH" for r in rows),
            "documents": rows, "diagnostics": errors + unknown,
            "limitations": ["A MATCH establishes byte identity with the recorded snapshot only.",
                            "It does not establish source authenticity, correctness, or formula validity.",
                            "Missing bytes remain UNKNOWN; they are not treated as a match."]}

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--source-dir")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    result = audit_source_bytes(a.source_dir)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    raise SystemExit(0 if result["ok"] else 1)

if __name__ == "__main__":
    main()
