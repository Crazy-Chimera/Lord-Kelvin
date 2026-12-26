import unittest

from the_i.profile_method_execution_contract_v0_3_91 import validate_execution_contract

def valid_record():
    return {
        "contract_id": "EXAMPLE-001",
        "task_type": "ANALYSIS",
        "active_profile_id": "agent_omega",
        "method_id": "source_review",
        "fit_decision": "ANALYTICALLY_ELIGIBLE",
        "fit_evidence_refs": ["evidence:fit-1"],
        "input_data_refs": ["input:dataset-1"],
        "preconditions": ["inputs are available"],
        "constraints": ["read-only"],
        "authorization": {"status": "NOT_REQUESTED", "authorization_ref": None,
                          "authorized_by": None, "scope": None},
        "implementation": {"status": "NOT_VERIFIED", "verification_ref": None},
        "execution": {"attempt_status": "NOT_ATTEMPTED", "outcome": "NOT_RUN",
                      "evidence_ref": None},
        "expected_output_schema_ref": "schema:result-v1",
        "invariant_checks": ["source provenance preserved"],
        "independent_validation": {"status": "NOT_VALIDATED", "evidence_ref": None},
        "failure_and_rollback": {"status": "NOT_TRIGGERED", "evidence_ref": None},
        "fallback": {"status": "NOT_REQUESTED", "authorization_ref": None},
        "original_R": 12,
        "recursion_depth_mode": None,
        "recursion_depth_mode_basis": None,
    }

class ExecutionContractTests(unittest.TestCase):
    def test_minimal_non_executing_contract_is_valid(self):
        self.assertTrue(validate_execution_contract(valid_record())["ok"])

    def test_missing_fields_fail(self):
        row = valid_record()
        del row["method_id"]
        self.assertIn("MISSING:method_id", validate_execution_contract(row)["errors"])

    def test_supported_fit_requires_evidence(self):
        row = valid_record()
        row["fit_evidence_refs"] = []
        self.assertIn("ANALYTICAL_ELIGIBILITY_REQUIRES_EVIDENCE",
                      validate_execution_contract(row)["errors"])

    def test_authorized_requires_identity_scope_and_reference(self):
        row = valid_record()
        row["authorization"] = {"status": "AUTHORIZED"}
        errors = validate_execution_contract(row)["errors"]
        self.assertIn("AUTHORIZED_REQUIRES_AUTHORIZATION_REF", errors)
        self.assertIn("AUTHORIZED_REQUIRES_AUTHORIZED_BY", errors)
        self.assertIn("AUTHORIZED_REQUIRES_SCOPE", errors)

    def test_recursion_depth_mode_basis_is_required_even_when_null(self):
        row = valid_record()
        del row["recursion_depth_mode_basis"]
        self.assertIn("MISSING:recursion_depth_mode_basis",
                      validate_execution_contract(row)["errors"])

    def test_attempt_requires_analytical_eligibility(self):
        row = valid_record()
        row["fit_decision"] = "UNKNOWN"
        row["authorization"] = {"status": "AUTHORIZED", "authorization_ref": "auth:1",
                                "authorized_by": "caller", "scope": "single-run"}
        row["implementation"] = {"status": "VERIFIED", "verification_ref": "impl:1"}
        row["execution"] = {"attempt_status": "ATTEMPTED", "outcome": "UNKNOWN",
                            "evidence_ref": None}
        self.assertIn("ATTEMPT_REQUIRES_ANALYTICAL_ELIGIBILITY",
                      validate_execution_contract(row)["errors"])

    def test_attempt_requires_authorization(self):
        row = valid_record()
        row["execution"] = {"attempt_status": "ATTEMPTED", "outcome": "UNKNOWN",
                            "evidence_ref": None}
        self.assertIn("ATTEMPT_REQUIRES_EXPLICIT_AUTHORIZATION",
                      validate_execution_contract(row)["errors"])

    def test_attempt_requires_verified_implementation(self):
        row = valid_record()
        row["authorization"] = {"status": "AUTHORIZED", "authorization_ref": "auth:1",
                                "authorized_by": "caller", "scope": "single-run"}
        row["execution"] = {"attempt_status": "ATTEMPTED", "outcome": "UNKNOWN",
                            "evidence_ref": None}
        self.assertIn("ATTEMPT_REQUIRES_VERIFIED_IMPLEMENTATION",
                      validate_execution_contract(row)["errors"])

    def test_success_requires_attempt_and_evidence(self):
        row = valid_record()
        row["execution"] = {"attempt_status": "NOT_ATTEMPTED", "outcome": "SUCCEEDED",
                            "evidence_ref": None}
        errors = validate_execution_contract(row)["errors"]
        self.assertIn("EXECUTION_OUTCOME_REQUIRES_ATTEMPT", errors)
        self.assertIn("EXECUTION_OUTCOME_REQUIRES_EVIDENCE", errors)

    def test_validation_pass_requires_success(self):
        row = valid_record()
        row["independent_validation"] = {"status": "PASSED", "evidence_ref": "validation:1"}
        self.assertIn("VALIDATION_PASS_REQUIRES_SUCCESSFUL_EXECUTION",
                      validate_execution_contract(row)["errors"])

    def test_depth_mode_is_not_original_R(self):
        row = valid_record()
        row["recursion_depth_mode"] = "ADVANCED"
        errors = validate_execution_contract(row)["errors"]
        self.assertIn("RECURSION_DEPTH_MODE_REQUIRES_CALLER_BASIS", errors)
        self.assertTrue(any("ORIGINAL_R_IS_PRESERVED" in w
                            for w in validate_execution_contract(row)["warnings"]))

    def test_fallback_requires_authorization_reference(self):
        row = valid_record()
        row["fallback"] = {"status": "ROUTED_WITH_AUTHORIZATION"}
        self.assertIn("FALLBACK_ROUTING_REQUIRES_AUTHORIZATION_REF",
                      validate_execution_contract(row)["errors"])

    def test_validator_never_grants_capabilities(self):
        result = validate_execution_contract(valid_record())
        self.assertFalse(result["automatic_execution"])
        self.assertFalse(result["authorization_granted_by_validator"])
        self.assertFalse(result["implementation_verified_by_validator"])

if __name__ == "__main__":
    unittest.main()
