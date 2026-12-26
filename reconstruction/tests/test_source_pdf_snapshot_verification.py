import hashlib, json, tempfile, unittest
from pathlib import Path
from unittest.mock import patch
from the_i import source_pdf_snapshot_verification as verifier

class SourcePdfSnapshotVerificationTests(unittest.TestCase):
    def _fixture(self, root, filename="sample.pdf", text="page one\f"):
        path = Path(root) / filename
        path.write_bytes(b"synthetic-pdf-bytes")
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        manifest = {"documents": [{
            "document_id": "SAMPLE", "filename": filename, "corpus_role": "PRIMARY_LAYER_SOURCE",
            "page_count": 1, "sha256": digest,
            "extraction": {"extracted_character_count": len(text), "nonempty_page_count": 1}
        }]}
        mp = Path(root) / "manifest.json"
        mp.write_text(json.dumps(manifest), encoding="utf-8")
        return path, mp, text

    def test_exact_snapshot_matches_all_four_integrity_fields(self):
        with tempfile.TemporaryDirectory() as root:
            _, mp, text = self._fixture(root)
            responses = ["Pages:           1\n", text]
            def fake_run(args):
                from subprocess import CompletedProcess
                return CompletedProcess(args, 0, stdout=responses.pop(0), stderr="")
            with patch.object(verifier, "_run", side_effect=fake_run):
                result = verifier.verify_source_pdf_snapshots(root, mp)
            self.assertEqual(result["status"], "VERIFIED")
            self.assertEqual(result["counts"]["MATCH"], 1)

    def test_changed_pdf_bytes_are_detected(self):
        with tempfile.TemporaryDirectory() as root:
            path, mp, text = self._fixture(root)
            path.write_bytes(b"changed-pdf-bytes")
            responses = ["Pages:           1\n", text]
            def fake_run(args):
                from subprocess import CompletedProcess
                return CompletedProcess(args, 0, stdout=responses.pop(0), stderr="")
            with patch.object(verifier, "_run", side_effect=fake_run):
                result = verifier.verify_source_pdf_snapshots(root, mp)
            self.assertEqual(result["status"], "INCOMPLETE_OR_MISMATCH")
            self.assertIn("sha256", result["results"][0]["mismatches"])

    def test_missing_source_pdf_is_not_reported_as_match(self):
        with tempfile.TemporaryDirectory() as root:
            _, mp, _ = self._fixture(root)
            (Path(root) / "sample.pdf").unlink()
            result = verifier.verify_source_pdf_snapshots(root, mp)
            self.assertEqual(result["counts"]["MISSING_OR_AMBIGUOUS_FILE"], 1)
            self.assertNotEqual(result["status"], "VERIFIED")

if __name__ == "__main__":
    unittest.main()
