import json
import tempfile
import unittest
from pathlib import Path
from the_i.profile_method_eligibility_audit import (
    REGISTER, TAXONOMY, validate_profile_method_eligibility,
)

class ProfileMethodEligibilityTests(unittest.TestCase):
    def _run(self, mutate):
        taxonomy = json.loads(TAXONOMY.read_text(encoding="utf-8"))
        register = json.loads(REGISTER.read_text(encoding="utf-8"))
        mutate(taxonomy, register)
        with tempfile.TemporaryDirectory() as td:
            tp, rp = Path(td)/"taxonomy.json", Path(td)/"register.json"
            tp.write_text(json.dumps(taxonomy), encoding="utf-8")
            rp.write_text(json.dumps(register), encoding="utf-8")
            return validate_profile_method_eligibility(tp, rp)

    def test_baseline_register_matches_all_ten_taxonomy_objects(self):
        result = validate_profile_method_eligibility()
        self.assertTrue(result["ok"], result["errors"])
        self.assertEqual(result["taxonomy_record_count"], 10)
        self.assertEqual(result["method_record_count"], 10)
        self.assertEqual(result["active_runtime_profile_claims"], 0)

    def test_lifecycle_milestone_cannot_be_promoted_to_executable_profile(self):
        def mutate(taxonomy, register):
            row = next(r for r in register["records"] if r["profile_id"] == "the_i_v039")
            row["method_claims"][0]["implementation_status"] = "PARTIAL_RECONSTRUCTION_ONLY"
            row["method_claims"][0]["evidence_status"] = "PARTIAL_SPECIFICATION"
        result = self._run(mutate)
        self.assertFalse(result["ok"])
        self.assertTrue(any("NON_PROFILE_EXECUTION_PROMOTION" in e for e in result["errors"]))

    def test_taxonomy_kind_cannot_be_silently_rewritten(self):
        def mutate(taxonomy, register):
            next(r for r in register["records"] if r["profile_id"] == "substrate_star")["object_kind"] = "EXECUTABLE_AGENT"
        result = self._run(mutate)
        self.assertFalse(result["ok"])
        self.assertIn("OBJECT_KIND_MISMATCH:substrate_star", result["errors"])

    def test_claim_without_source_reference_is_rejected(self):
        def mutate(taxonomy, register):
            next(r for r in register["records"] if r["profile_id"] == "agent_omega")["method_claims"][0]["evidence_refs"] = []
        result = self._run(mutate)
        self.assertFalse(result["ok"])
        self.assertTrue(any("MISSING_EVIDENCE_REFERENCE:agent_omega" in e for e in result["errors"]))

    def test_method_cannot_claim_validation_without_validated_status_vocabulary(self):
        def mutate(taxonomy, register):
            next(r for r in register["records"] if r["profile_id"] == "phi_theory")["method_claims"][0]["validation_status"] = "VALIDATED"
        result = self._run(mutate)
        self.assertFalse(result["ok"])
        self.assertTrue(any("INVALID_VALIDATION_STATUS" in e for e in result["errors"]))

if __name__ == "__main__":
    unittest.main()
