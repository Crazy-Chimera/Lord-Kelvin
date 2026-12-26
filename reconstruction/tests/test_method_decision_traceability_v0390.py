import unittest
from the_i.method_decision_traceability_v0_3_90 import validate_trace_records

def valid_record(**overrides):
    row = {
        "trace_id": "trace-001", "event_type": "DECISION_RECORDED",
        "timestamp": "2026-12-26T00:00:00Z", "task_type": "structural_analysis",
        "active_profile_id": "phi_theory", "method_id": "structural_relation_analysis",
        "task_method_fit": "SUPPORTED", "fit_evidence_ref": "task-evidence:001",
        "decision_status": "PROFILE_METHOD_ANALYTICALLY_ELIGIBLE",
        "decision_evidence_refs": ["register:phi_theory/structural_relation_analysis"],
        "execution_status": "NOT_ATTEMPTED", "execution_evidence_refs": [],
        "fallback_status": "NOT_REQUIRED", "depth_mode": "ADVANCED",
        "depth_mode_basis": "caller-supplied", "validation_status": "NOT_ASSESSED",
        "validation_evidence_refs": [], "prior_trace_id": None,
    }
    row.update(overrides)
    return row

class MethodDecisionTraceabilityTests(unittest.TestCase):
    def test_complete_record_passes_structural_validation(self):
        result = validate_trace_records([valid_record()])
        self.assertTrue(result["ok"], result["errors"])
        self.assertEqual(result["validation_scope"], "STRUCTURAL_TRACEABILITY_ONLY")

    def test_missing_provenance_field_fails(self):
        row = valid_record()
        del row["fit_evidence_ref"]
        result = validate_trace_records([row])
        self.assertFalse(result["ok"])
        self.assertIn("RECORD_0:MISSING:fit_evidence_ref", result["errors"])

    def test_supported_fit_requires_evidence(self):
        result = validate_trace_records([valid_record(fit_evidence_ref=None)])
        self.assertIn("RECORD_0:SUPPORTED_FIT_REQUIRES_EVIDENCE", result["errors"])

    def test_duplicate_trace_ids_fail(self):
        result = validate_trace_records([valid_record(), valid_record()])
        self.assertTrue(any("DUPLICATE_TRACE_ID" in e for e in result["errors"]))

    def test_unknown_execution_status_fails(self):
        result = validate_trace_records([valid_record(execution_status="SUCCEDED")])
        self.assertIn("RECORD_0:INVALID_EXECUTION_STATUS", result["errors"])

    def test_unknown_execution_status_does_not_skip_outcome_validation(self):
        result = validate_trace_records([valid_record(execution_status="SUCCEDED", execution_evidence_refs=[])])
        self.assertFalse(result["ok"])
        self.assertIn("RECORD_0:INVALID_EXECUTION_STATUS", result["errors"])

    def test_execution_success_requires_evidence(self):
        result = validate_trace_records([valid_record(execution_status="SUCCEEDED")])
        self.assertIn("RECORD_0:EXECUTION_OUTCOME_REQUIRES_EVIDENCE", result["errors"])

    def test_execution_attempt_event_cannot_claim_not_attempted(self):
        result = validate_trace_records([valid_record(event_type="EXECUTION_ATTEMPT_RECORDED")])
        self.assertIn("RECORD_0:EXECUTION_ATTEMPT_CONTRADICTS_STATUS", result["errors"])

    def test_depth_mode_requires_explicit_basis(self):
        result = validate_trace_records([valid_record(depth_mode_basis=None)])
        self.assertIn("RECORD_0:DEPTH_MODE_BASIS_REQUIRED", result["errors"])

    def test_invalid_depth_mode_fails(self):
        result = validate_trace_records([valid_record(depth_mode="R=12")])
        self.assertIn("RECORD_0:INVALID_DEPTH_MODE", result["errors"])

    def test_validation_outcome_requires_evidence(self):
        result = validate_trace_records([valid_record(validation_status="PASSED")])
        self.assertIn("RECORD_0:VALIDATION_OUTCOME_REQUIRES_EVIDENCE", result["errors"])

    def test_non_list_input_fails(self):
        result = validate_trace_records({})
        self.assertFalse(result["ok"])
        self.assertIn("RECORDS_MUST_BE_A_LIST", result["errors"])

if __name__ == "__main__":
    unittest.main()
