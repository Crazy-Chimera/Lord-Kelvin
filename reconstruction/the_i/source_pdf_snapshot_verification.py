"""Verify uploaded PDF snapshots against the source document manifest (v0.3.69)."""
from __future__ import annotations
import argparse, hashlib, json, re, subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
DEFAULT_MANIFEST = HERE / "source_document_manifest_v0.3.50.json"

def _sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def _run(args: list[str]) -> subprocess.CompletedProcess:
    return subprocess.run(args, check=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)

def verify_source_pdf_snapshots(pdf_dir: str | Path, manifest_path: str | Path = DEFAULT_MANIFEST) -> dict:
    root = Path(pdf_dir)
    manifest = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    results = []
    for doc in manifest["documents"]:
        names = [doc["filename"], *doc.get("source_filename_aliases", [])]
        found = [root / name for name in names if (root / name).is_file()]
        unique = {p.resolve() for p in found}
        if len(unique) != 1:
            results.append({"document_id": doc["document_id"], "status": "MISSING_OR_AMBIGUOUS_FILE",
                            "candidate_paths": [str(p) for p in found]})
            continue
        path = next(iter(unique))
        digest = _sha256(path)
        info = _run(["pdfinfo", str(path)]).stdout
        match = re.search(r"^Pages:\s+(\d+)\s*$", info, re.MULTILINE)
        if not match:
            raise ValueError(f"pdfinfo did not report page count for {path}")
        page_count = int(match.group(1))
        extracted = _run(["pdftotext", "-layout", str(path), "-"]).stdout
        pages = extracted.split("\f")
        page_texts = pages[:-1] if pages and not pages[-1].strip() else pages
        nonempty = sum(bool(page.strip()) for page in page_texts)
        actual = {"sha256": digest, "page_count": page_count,
                  "extracted_character_count": len(extracted), "nonempty_page_count": nonempty}
        expected = {"sha256": doc["sha256"], "page_count": doc["page_count"],
                    "extracted_character_count": doc["extraction"]["extracted_character_count"],
                    "nonempty_page_count": doc["extraction"]["nonempty_page_count"]}
        mismatches = [key for key in expected if actual[key] != expected[key]]
        results.append({"document_id": doc["document_id"], "filename": doc["filename"],
                        "corpus_role": doc["corpus_role"], "actual": actual,
                        "expected": expected, "mismatches": mismatches,
                        "status": "MATCH" if not mismatches else "MISMATCH"})
    counts = {status: sum(r["status"] == status for r in results)
              for status in ("MATCH", "MISMATCH", "MISSING_OR_AMBIGUOUS_FILE")}
    return {"schema_version": "agent-omega.source-pdf-snapshot-verification/0.3.69",
            "status": "VERIFIED" if counts["MATCH"] == len(manifest["documents"]) else "INCOMPLETE_OR_MISMATCH",
            "manifest_document_count": len(manifest["documents"]), "results": results,
            "counts": counts,
            "scope": ["Verifies PDF byte SHA-256, physical page count, pdftotext -layout character count and nonempty-page count.",
                      "Does not compare individual equation strings with PDF page text.",
                      "Does not establish mathematical validity, semantic equivalence or source authority."]}

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--pdf-dir", required=True, help="Directory containing the uploaded source PDFs")
    parser.add_argument("--manifest", default=str(DEFAULT_MANIFEST))
    args = parser.parse_args()
    result = verify_source_pdf_snapshots(args.pdf_dir, args.manifest)
    print(json.dumps(result, ensure_ascii=False, indent=2))
    raise SystemExit(0 if result["status"] == "VERIFIED" else 1)

if __name__ == "__main__":
    main()
