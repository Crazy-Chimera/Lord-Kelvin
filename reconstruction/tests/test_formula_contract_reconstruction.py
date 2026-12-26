import unittest

from the_i.formula_contract_reconstruction import (
    build_formula_contract_catalog,
    validate_formula_contract_catalog,
)

class FormulaContractReconstructionTests(unittest.TestCase):
    def test_catalog_covers_every_registry_formula(self):
        catalog = build_formula_contract_catalog()
        self.assertEqual(catalog["source_equation_count"], catalog["formula_contract_count"])
        self.assertGreater(catalog["formula_contract_count"], 0)

    def test_contracts_remain_unknown_not_false_pass(self):
        report = validate_formula_contract_catalog()
        self.assertTrue(report["ok"])
        self.assertEqual(report["resolved_formula_type_count"], 0)
        self.assertEqual(report["dimensional_pass_count"], 0)
        for row in build_formula_contract_catalog()["formula_contracts"]:
            self.assertEqual(row["contract"]["units"], "UNKNOWN")
            self.assertEqual(row["contract"]["dimensional_status"], "UNKNOWN")
            self.assertEqual(row["contract"]["mathematical_validity"], "NOT_ASSESSED")

    def test_literal_source_expression_is_preserved(self):
        catalog = build_formula_contract_catalog()
        row = next(r for r in catalog["formula_contracts"] if r["formula_id"] == "OMEGA2.MEMORY_ODE")
        self.assertEqual(row["literal_expression"], "dΩ²/dt = Φ·Ω − λ·Ω²")
        self.assertEqual(row["source_document"], "3. Ω² – MEMORY (THE SELF-REFERENTIAL MEMORY OF REALITY)(1).pdf")

    def test_cross_formula_tensions_are_not_reconciled(self):
        catalog = build_formula_contract_catalog()
        relations = {r["relation_id"]: r for r in catalog["cross_formula_relations"]}
        self.assertIn("OMEGA2_INTEGRAL_VS_ODE", relations)
        self.assertEqual(relations["OMEGA2_INTEGRAL_VS_ODE"]["status"], "COEXISTENCE_RELATION_UNSPECIFIED")
        self.assertIn("SIGMA_DEFINITION_VS_EVOLUTION", relations)
        self.assertEqual(relations["SIGMA_DEFINITION_VS_EVOLUTION"]["status"], "SOURCE_NOTE_FLAGS_DERIVATION_TENSION")

    def test_validator_rejects_invented_units(self):
        catalog = build_formula_contract_catalog()
        catalog["formula_contracts"][0]["contract"]["units"] = "dimensionless"
        report = validate_formula_contract_catalog(catalog)
        self.assertFalse(report["ok"])
        self.assertGreater(report["error_count"], 0)

    def test_validator_rejects_false_math_validity(self):
        catalog = build_formula_contract_catalog()
        catalog["formula_contracts"][0]["contract"]["mathematical_validity"] = "VALID"
        self.assertFalse(validate_formula_contract_catalog(catalog)["ok"])

if __name__ == "__main__":
    unittest.main()
