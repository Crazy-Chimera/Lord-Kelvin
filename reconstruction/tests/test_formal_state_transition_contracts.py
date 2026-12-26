import unittest

from the_i.equation_registry import EQUATIONS
from the_i.formal_state_transition_contracts import (
    build_formal_state_transition_contracts,
    validate_formal_state_transition_contracts,
)


class FormalStateTransitionContractsTests(unittest.TestCase):
    def test_candidate_rows_preserve_exact_source_coverage(self):
        data = build_formal_state_transition_contracts()
        expected = {e.equation_id: e for e in EQUATIONS}
        self.assertGreater(data["audited_candidate_record_count"], 0)
        self.assertTrue(validate_formal_state_transition_contracts(data)["ok"])
        for row in data["records"]:
            eq = expected[row["formula_id"]]
            self.assertEqual(eq.expression, row["literal_expression"])
            self.assertEqual(eq.source_document, row["source"]["document"])
            self.assertEqual(eq.pdf_page, row["source"]["physical_pdf_page"])

    def test_no_executable_transition_is_promoted(self):
        data = build_formal_state_transition_contracts()
        self.assertEqual(0, data["resolved_executable_transition_count"])
        self.assertTrue(all(r["contract_status"]["executable_transition"] == "NOT_ESTABLISHED"
                            for r in data["records"]))
        self.assertTrue(validate_formal_state_transition_contracts(data)["ok"])

    def test_initial_conditions_are_not_fabricated(self):
        data = build_formal_state_transition_contracts()
        for row in data["records"]:
            for candidate in row["initial_boundary_condition_candidates"]:
                self.assertEqual("SAME_LAYER_LITERAL_CONDITION_CANDIDATE_ONLY",
                                 candidate["relationship"])
                self.assertEqual("UNKNOWN", candidate["initial_or_boundary_semantics"])

    def test_sigma_and_omega2_distinctions_remain(self):
        data = build_formal_state_transition_contracts()
        by_id = {r["formula_id"]: r for r in data["records"]}
        self.assertEqual("Σ = ∫ Ρ dΡ", by_id["SIGMA.DEFINITION"]["literal_expression"])
        self.assertIn("dΣ/dt", by_id["SIGMA.EVOLUTION"]["literal_expression"])
        self.assertIn("∫", by_id["OMEGA2.MEMORY_INTEGRAL"]["literal_expression"])
        self.assertIn("dΩ²/dt", by_id["OMEGA2.MEMORY_ODE"]["literal_expression"])

    def test_parameter_bindings_are_not_semantic_approvals(self):
        data = build_formal_state_transition_contracts()
        for row in data["records"]:
            for binding in row["candidate_parameter_bindings"]:
                self.assertEqual("NOT_ESTABLISHED", binding["semantic_binding"])
                self.assertEqual("NOT_ASSESSED", binding["profile_compatibility"])

    def test_validator_rejects_transition_promotion(self):
        data = build_formal_state_transition_contracts()
        data["records"][0]["contract_status"]["executable_transition"] = "EXECUTABLE_ODE"
        result = validate_formal_state_transition_contracts(data)
        self.assertFalse(result["ok"])
        self.assertIn("EXECUTABLE_TRANSITION_PROMOTION",
                      {d["code"] for d in result["diagnostics"]})


if __name__ == "__main__":
    unittest.main()
