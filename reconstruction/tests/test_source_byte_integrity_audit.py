import hashlib, tempfile, unittest
from pathlib import Path
from the_i.source_byte_integrity_audit import audit_source_bytes

class SourceByteIntegrityAuditTests(unittest.TestCase):
    def test_exact_hash_match(self):
        payload=b"source-pdf-snapshot"
        manifest={"documents":[{"document_id":"X","filename":"x.pdf","sha256":hashlib.sha256(payload).hexdigest()}]}
        with tempfile.TemporaryDirectory() as d:
            Path(d,"x.pdf").write_bytes(payload)
            r=audit_source_bytes(d,manifest)
        self.assertTrue(r["ok"]); self.assertEqual(r["matched_count"],1); self.assertEqual(r["unknown_count"],0)
    def test_hash_mismatch_is_error(self):
        manifest={"documents":[{"document_id":"X","filename":"x.pdf","sha256":"0"*64}]}
        with tempfile.TemporaryDirectory() as d:
            Path(d,"x.pdf").write_bytes(b"different")
            r=audit_source_bytes(d,manifest)
        self.assertFalse(r["ok"]); self.assertEqual(r["mismatch_count"],1)
    def test_missing_bytes_remain_unknown_not_match(self):
        manifest={"documents":[{"document_id":"X","filename":"missing.pdf","sha256":"0"*64}]}
        with tempfile.TemporaryDirectory() as d:
            r=audit_source_bytes(d,manifest)
        self.assertTrue(r["ok"]); self.assertEqual(r["unknown_count"],1); self.assertEqual(r["matched_count"],0)
if __name__=="__main__": unittest.main()
