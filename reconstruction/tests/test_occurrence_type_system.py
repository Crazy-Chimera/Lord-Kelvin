import unittest
from the_i.occurrence_type_system import build_occurrence_catalog, validate_occurrence_catalog

class OccurrenceTypeSystemTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.catalog = build_occurrence_catalog()

    def test_catalog_indexes_literal_source_occurrences(self):
        self.assertGreater(self.catalog["occurrence_count"], 0)
        self.assertEqual(self.catalog["occurrence_count"], len(self.catalog["occurrences"]))
        self.assertEqual(self.catalog["resolved_type_count"], 0)

    def test_every_occurrence_keeps_exact_provenance(self):
        for row in self.catalog["occurrences"]:
            self.assertTrue(row["source_document"].endswith(".pdf"))
            self.assertGreater(row["physical_pdf_page"], 0)
            self.assertTrue(row["equation_id"])
            self.assertTrue(row["literal_expression"])

    def test_no_type_or_units_are_inferred(self):
        for row in self.catalog["occurrences"]:
            self.assertEqual(row["candidate_type_signature"], "UNKNOWN")
            self.assertEqual(row["units"], "UNKNOWN")
            self.assertEqual(row["domain"], "UNKNOWN")
            self.assertEqual(row["codomain"], "UNKNOWN")
            self.assertEqual(row["dimensional_status"], "UNKNOWN")
            self.assertEqual(row["binding_status"], "UNRESOLVED")

    def test_overloaded_symbol_separation_rules_exist(self):
        ids = {x["rule_id"] for x in self.catalog["binding_separation_rules"]}
        self.assertTrue({"R_DEPTH_VS_FUNCTION","C_COMPLEXITY_VS_CONVERGENCE",
                         "A_VS_ALPHA","S_UNITY_VS_OTHER_S","OMEGA_IDENTITIES",
                         "SIGMA_ROLES","DEPTH_BASES"}.issubset(ids))

    def test_theta_rho_sigma_depths_are_not_interchangeable(self):
        rule = next(x for x in self.catalog["binding_separation_rules"] if x["rule_id"]=="DEPTH_BASES")
        self.assertIn("R_Θ", rule["separate_bindings"])
        self.assertIn("R_Ρ", rule["separate_bindings"])
        self.assertIn("R_Σ", rule["separate_bindings"])
        self.assertIn("NO_AVERAGING_NO_IMPUTATION_NO_SUBSTITUTION", rule["conversion"])

    def test_occurrence_ids_are_unique(self):
        ids = [x["occurrence_id"] for x in self.catalog["occurrences"]]
        self.assertEqual(len(ids), len(set(ids)))

    def test_validator_rejects_false_type_resolution(self):
        import copy
        bad = copy.deepcopy(self.catalog)
        bad["occurrences"][0]["units"] = "dimensionless"
        result = validate_occurrence_catalog(bad)
        self.assertFalse(result["ok"])
        self.assertIn("UNSUPPORTED_TYPE_ASSERTION", {x["code"] for x in result["diagnostics"]})

    def test_unknown_contracts_are_reported_not_passed(self):
        result = validate_occurrence_catalog(self.catalog)
        self.assertTrue(result["ok"])
        self.assertEqual(result["resolved_type_count"], 0)
        self.assertEqual(result["unknown_count"], self.catalog["occurrence_count"])

if __name__ == "__main__":
    unittest.main()
