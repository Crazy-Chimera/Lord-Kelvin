import unittest
from the_i.profile_method_decision_gate_v0_3_89 import decide_profile_method

class ProfileMethodDecisionGateTests(unittest.TestCase):
    def test_missing_explicit_task_inputs_returns_unknown(self):
        result = decide_profile_method(
            task_type=None, active_profile_id="phi_theory",
            method_id="structural_relation_analysis", task_method_fit="SUPPORTED",
            fit_evidence_ref="user:test",
        )
        self.assertEqual(result["analytic_status"], "UNKNOWN")
        self.assertIn("EXPLICIT_TASK_PROFILE_AND_METHOD_REQUIRED", result["reasons"])

    def test_supported_fit_allows_analytic_eligibility_only(self):
        result = decide_profile_method(
            task_type="structural_analysis", active_profile_id="phi_theory",
            method_id="structural_relation_analysis", task_method_fit="SUPPORTED",
            fit_evidence_ref="user:explicit-task-fit", execution_requested=True,
        )
        self.assertEqual(result["analytic_status"], "PROFILE_METHOD_ANALYTICALLY_ELIGIBLE")
        self.assertEqual(result["execution_status"], "EXECUTION_NOT_VERIFIED")
        self.assertFalse(result["claims"]["runtime_capability_verified"])
        self.assertFalse(result["claims"]["execution_authorized"])

    def test_supported_fit_without_evidence_is_rejected(self):
        result = decide_profile_method(
            task_type="structural_analysis", active_profile_id="phi_theory",
            method_id="structural_relation_analysis", task_method_fit="SUPPORTED",
        )
        self.assertEqual(result["analytic_status"], "UNKNOWN")
        self.assertIn("FIT_EVIDENCE_REFERENCE_REQUIRED", result["reasons"])

    def test_unregistered_method_is_not_selected(self):
        result = decide_profile_method(
            task_type="anything", active_profile_id="agent_omega",
            method_id="invented_method", task_method_fit="SUPPORTED",
            fit_evidence_ref="user:test",
        )
        self.assertEqual(result["analytic_status"], "UNKNOWN")
        self.assertIn("METHOD_NOT_REGISTERED_FOR_ACTIVE_PROFILE", result["reasons"])

    def test_partial_reconstruction_does_not_verify_execution(self):
        result = decide_profile_method(
            task_type="path_evaluation", active_profile_id="the_i",
            method_id="trajectory_objective_evaluation", task_method_fit="SUPPORTED",
            fit_evidence_ref="user:test", execution_requested=True,
        )
        self.assertEqual(result["execution_status"], "EXECUTION_NOT_VERIFIED")
        self.assertEqual(result["implementation_status"], "PARTIAL_RECONSTRUCTION_ONLY")

    def test_phi_r3_fallback_is_only_a_routing_status(self):
        result = decide_profile_method(
            task_type="unknown_task", active_profile_id="phi_theory",
            method_id="structural_relation_analysis", task_method_fit="NOT_ESTABLISHED",
            phi_r3_authorized=True,
        )
        self.assertEqual(result["fallback_status"], "FALLBACK_TO_PHI_R3")
        self.assertIn("FALLBACK_AUTHORIZED_BUT_NOT_EXECUTED", result["reasons"])

    def test_depth_mode_is_caller_supplied_not_derived_from_r(self):
        result = decide_profile_method(
            task_type="structural_analysis", active_profile_id="phi_theory",
            method_id="structural_relation_analysis", task_method_fit="SUPPORTED",
            fit_evidence_ref="user:test", depth_mode="ADVANCED",
        )
        self.assertEqual(result["depth_mode_status"], "CALLER_SUPPLIED_NOT_OPTIMIZED")
        self.assertEqual(result["depth_mode"], "ADVANCED")

    def test_invalid_depth_mode_is_not_accepted(self):
        result = decide_profile_method(
            task_type="structural_analysis", active_profile_id="phi_theory",
            method_id="structural_relation_analysis", task_method_fit="SUPPORTED",
            fit_evidence_ref="user:test", depth_mode="R=12",
        )
        self.assertEqual(result["depth_mode_status"], "UNKNOWN")
        self.assertIn("INVALID_RECURSION_DEPTH_MODE", result["reasons"])

    def test_lifecycle_milestone_is_never_an_active_method_profile(self):
        result = decide_profile_method(
            task_type="path_evaluation", active_profile_id="the_i_v039",
            method_id="v039_multilayer_evaluation_plan", task_method_fit="SUPPORTED",
            fit_evidence_ref="user:test",
        )
        self.assertEqual(result["analytic_status"], "NOT_APPLICABLE")
        self.assertIn("LIFECYCLE_MILESTONE_IS_NOT_AN_ACTIVE_PROFILE", result["reasons"])

    def test_substrate_terminal_concept_has_no_agent_method(self):
        result = decide_profile_method(
            task_type="agent_execution", active_profile_id="substrate_star",
            method_id="none_terminal_state_only", task_method_fit="SUPPORTED",
            fit_evidence_ref="user:test",
        )
        self.assertEqual(result["analytic_status"], "NOT_APPLICABLE")
        self.assertIn("TERMINAL_STATE_CONCEPT_HAS_NO_AGENT_METHOD", result["reasons"])

if __name__ == "__main__":
    unittest.main()
