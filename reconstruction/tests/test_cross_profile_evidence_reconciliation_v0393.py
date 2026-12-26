import unittest
from the_i.cross_profile_evidence_reconciliation_v0_3_93 import audit_cross_profile_reconciliation

def fixture():
    registry = {"records": [
        {"profile_id": "alpha", "object_kind": "FOUNDATIONAL_THEORY",
         "method_claims": [{"method_id": "method-a", "evidence_status": "SOURCE_DESCRIBED",
                            "implementation_status": "NOT_VERIFIED"}]},
        {"profile_id": "milestone", "object_kind": "LIFECYCLE_MILESTONE",
         "method_claims": [{"method_id": "old-method", "evidence_status": "HISTORICAL_REPORT_ONLY"}]},
        {"profile_id": "substrate_star", "object_kind": "IDEAL_TERMINAL_STATE_CONCEPT",
         "method_claims": [{"method_id": "none_terminal_state_only", "evidence_status": "NOT_APPLICABLE"}]},
    ]}
    contract = {
        "contract_id": "C1", "active_profile_id": "alpha", "method_id": "method-a",
        "fit_evidence_refs": ["fit-1"],
        "authorization": {"authorization_ref": "auth-1"},
        "implementation": {"verification_ref": "impl-1"},
        "execution": {"evidence_ref": "exec-1"},
        "independent_validation": {"evidence_ref": "val-1"},
        "failure_and_rollback": {"evidence_ref": None},
        "fallback": {"authorization_ref": None},
    }
    package = {"contract_id": "C1", "contract_links": {
        "fit_evidence_refs": ["fit-1"], "authorization_ref": "auth-1",
        "implementation_ref": "impl-1", "execution_evidence_ref": "exec-1",
        "validation_evidence_ref": "val-1", "failure_evidence_ref": None,
        "fallback_authorization_ref": None}}
    traces = [{"active_profile_id": "alpha", "method_id": "method-a"}]
    return registry, traces, contract, package

class CrossProfileReconciliationTests(unittest.TestCase):
    def run_audit(self, data=None):
        return audit_cross_profile_reconciliation(*(data or fixture()))

    def test_consistent_explicit_chain_passes(self):
        self.assertTrue(self.run_audit()["ok"])

    def test_unknown_or_absent_trace_is_warning_not_promotion(self):
        d = list(fixture()); d[1] = []
        result = self.run_audit(d)
        self.assertTrue(result["ok"])
        self.assertIn("NO_DECISION_TRACE_RECORDS_SUPPLIED", result["warnings"])

    def test_unknown_profile_rejected(self):
        d = list(fixture()); d[2]["active_profile_id"] = "missing"
        self.assertIn("ACTIVE_PROFILE_NOT_UNIQUELY_REGISTERED", self.run_audit(d)["errors"])

    def test_method_from_another_profile_not_promoted(self):
        d = list(fixture()); d[2]["method_id"] = "old-method"
        self.assertIn("METHOD_NOT_UNIQUELY_REGISTERED_UNDER_ACTIVE_PROFILE", self.run_audit(d)["errors"])

    def test_lifecycle_milestone_cannot_be_active(self):
        d = list(fixture()); d[2]["active_profile_id"] = "milestone"; d[2]["method_id"] = "old-method"
        self.assertIn("LIFECYCLE_MILESTONE_CANNOT_BE_ACTIVE_PROFILE", self.run_audit(d)["errors"])

    def test_not_applicable_profile_method_rejected(self):
        d = list(fixture()); d[2]["active_profile_id"] = "substrate_star"; d[2]["method_id"] = "none_terminal_state_only"
        self.assertIn("PROFILE_METHOD_IS_NOT_APPLICABLE", self.run_audit(d)["errors"])

    def test_trace_profile_mismatch_detected(self):
        d = list(fixture()); d[1][0]["active_profile_id"] = "other"
        self.assertIn("TRACE_PROFILE_MISMATCH:0", self.run_audit(d)["errors"])

    def test_trace_method_mismatch_detected(self):
        d = list(fixture()); d[1][0]["method_id"] = "other"
        self.assertIn("TRACE_METHOD_MISMATCH:0", self.run_audit(d)["errors"])

    def test_contract_evidence_reference_mismatch_detected(self):
        d = list(fixture()); d[3]["contract_links"]["execution_evidence_ref"] = "different"
        self.assertIn("EXECUTION_REFERENCE_MISMATCH", self.run_audit(d)["errors"])

    def test_contract_id_mismatch_detected(self):
        d = list(fixture()); d[3]["contract_id"] = "other"
        self.assertIn("EVIDENCE_PACKAGE_CONTRACT_ID_MISMATCH", self.run_audit(d)["errors"])

    def test_capability_and_truth_are_not_claimed(self):
        result = self.run_audit()
        self.assertEqual(result["capability_validation"], "NOT_PERFORMED")
        self.assertEqual(result["evidence_truth_sufficiency_and_authenticity"], "NOT_PERFORMED")

if __name__ == "__main__":
    unittest.main()
