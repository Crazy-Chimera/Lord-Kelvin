import unittest
from the_i.execution_evidence_integrity_audit_v0_3_92 import audit_evidence_package

def item(eid, kind, producer, group):
    return {"evidence_id": eid, "kind": kind, "subject_ref": "contract:C1",
            "artifact_ref": "artifact:" + eid, "sha256": "a" * 64,
            "collected_at": "2026-12-26T15:00:00Z", "producer_id": producer,
            "independence_group": group}

def valid_package():
    return {"contract_id": "C1", "evidence_items": [
        item("fit1", "FIT", "caller", "group-a"),
        item("exec1", "EXECUTION", "runner", "group-b"),
        item("val1", "INDEPENDENT_VALIDATION", "auditor", "group-c"),
    ], "contract_links": {"fit_evidence_refs": ["fit1"],
                          "execution_evidence_ref": "exec1",
                          "validation_evidence_ref": "val1"}}

class EvidenceIntegrityTests(unittest.TestCase):
    def test_valid_package_passes_structural_audit(self):
        self.assertTrue(audit_evidence_package(valid_package())["ok"])

    def test_dangling_reference_fails(self):
        p = valid_package()
        p["contract_links"]["execution_evidence_ref"] = "missing"
        self.assertIn("DANGLING_EVIDENCE_REFERENCE:execution_evidence_ref:missing",
                      audit_evidence_package(p)["errors"])

    def test_kind_mismatch_fails(self):
        p = valid_package()
        p["contract_links"]["execution_evidence_ref"] = "fit1"
        self.assertTrue(any(x.startswith("EVIDENCE_KIND_MISMATCH:execution_evidence_ref")
                            for x in audit_evidence_package(p)["errors"]))

    def test_duplicate_evidence_id_fails(self):
        p = valid_package()
        p["evidence_items"].append(item("fit1", "FIT", "other", "other"))
        self.assertIn("DUPLICATE_EVIDENCE_ID:fit1", audit_evidence_package(p)["errors"])

    def test_bad_digest_syntax_fails(self):
        p = valid_package()
        p["evidence_items"][0]["sha256"] = "not-a-hash"
        self.assertIn("INVALID_SHA256_SYNTAX:fit1", audit_evidence_package(p)["errors"])

    def test_validation_must_have_distinct_producer(self):
        p = valid_package()
        p["evidence_items"][2]["producer_id"] = "runner"
        self.assertIn("VALIDATION_PRODUCER_NOT_INDEPENDENT",
                      audit_evidence_package(p)["errors"])

    def test_validation_must_have_distinct_independence_group(self):
        p = valid_package()
        p["evidence_items"][2]["independence_group"] = "group-b"
        self.assertIn("VALIDATION_INDEPENDENCE_GROUP_COLLISION",
                      audit_evidence_package(p)["errors"])

    def test_unreferenced_evidence_is_warning(self):
        p = valid_package()
        p["evidence_items"].append(item("extra", "OUTPUT", "builder", "group-d"))
        self.assertTrue(any(x.startswith("UNREFERENCED_EVIDENCE_ITEMS")
                            for x in audit_evidence_package(p)["warnings"]))

    def test_hash_is_not_claimed_verified(self):
        result = audit_evidence_package(valid_package())
        self.assertEqual(result["hash_verification"], "NOT_PERFORMED")
        self.assertEqual(result["issuer_authentication"], "NOT_PERFORMED")

    def test_non_object_rejected(self):
        self.assertFalse(audit_evidence_package(None)["ok"])

if __name__ == "__main__":
    unittest.main()
