import unittest

from the_i.equation_registry import EQUATIONS
from the_i.operator_wellposedness_audit import (
    _operator_observations,
    build_operator_wellposedness_audit,
    validate_operator_wellposedness_audit,
)


class OperatorWellposednessAuditTests(unittest.TestCase):
    def test_complete_source_formula_coverage_and_provenance(self):
        data = build_operator_wellposedness_audit()
        expected = {e.equation_id: e for e in EQUATIONS}
        self.assertEqual(len(EQUATIONS), data["audited_formula_count"])
        self.assertTrue(validate_operator_wellposedness_audit(data)["ok"])
        for row in data["records"]:
            eq = expected[row["formula_id"]]
            self.assertEqual(eq.expression, row["literal_expression"])
            self.assertEqual(eq.source_document, row["source"]["document"])
            self.assertEqual(eq.pdf_page, row["source"]["physical_pdf_page"])

    def test_operator_scanner_marks_domain_obligations_unknown(self):
        obs = _operator_observations("Y = log₂(A/B) + ∫₀ᵗ X dτ")
        kinds = {x["operator_family_candidate"] for x in obs["operator_occurrences"]}
        self.assertIn("LOGARITHM", kinds)
        self.assertIn("INTEGRAL", kinds)
        self.assertIn("DIVISION", kinds)
        self.assertEqual("UNKNOWN", obs["logarithm_argument_candidates"][0]["positivity_and_real_domain"])
        self.assertEqual("NOT_ESTABLISHED", obs["denominator_candidates"][0]["zero_exclusion"])

    def test_derivative_slash_is_not_mislabeled_as_plain_division(self):
        obs = _operator_observations("dX/dt = a·X")
        kinds = {x["operator_family_candidate"] for x in obs["operator_occurrences"]}
        self.assertIn("DERIVATIVE_NOTATION_SLASH", kinds)
        self.assertNotIn("DIVISION", kinds)

    def test_sigma_and_omega2_source_distinctions_remain(self):
        by_id = {r["formula_id"]: r for r in build_operator_wellposedness_audit()["records"]}
        self.assertEqual("Σ = ∫ Ρ dΡ", by_id["SIGMA.DEF"]["literal_expression"])
        self.assertIn("dΣ/dt", by_id["SIGMA.EVOLUTION"]["literal_expression"])
        self.assertIn("∫₀ᵗ", by_id["OMEGA2.MEMORY_INTEGRAL"]["literal_expression"])
        self.assertIn("dΩ²/dt", by_id["OMEGA2.MEMORY_ODE"]["literal_expression"])

    def test_no_wellposedness_or_operator_contract_is_claimed(self):
        data = build_operator_wellposedness_audit()
        self.assertEqual(0, data["resolved_operator_contract_count"])
        self.assertEqual(0, data["resolved_wellposedness_count"])
        for row in data["records"]:
            self.assertEqual("UNKNOWN", row["wellposedness_contract"]["domain"])
            self.assertEqual("NOT_ASSESSED", row["wellposedness_contract"]["existence"])

    def test_validator_rejects_false_domain_resolution(self):
        data = build_operator_wellposedness_audit()
        data["records"][0]["wellposedness_contract"]["domain"] = "REAL"
        result = validate_operator_wellposedness_audit(data)
        self.assertFalse(result["ok"])
        self.assertIn("UNSUPPORTED_CONTRACT_RESOLUTION",
                      {d["code"] for d in result["diagnostics"]})


if __name__ == "__main__":
    unittest.main()
