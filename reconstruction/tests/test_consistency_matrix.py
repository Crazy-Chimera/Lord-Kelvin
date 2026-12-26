import unittest
from the_i.consistency_matrix import build_consistency_matrix, validate_consistency_matrix

class ConsistencyMatrixTests(unittest.TestCase):
    def test_matrix_covers_all_source_formulae(self):
        matrix=build_consistency_matrix()
        self.assertEqual(matrix["source_formula_count"],490)
        self.assertEqual(matrix["matrix_row_count"],490)
        self.assertTrue(validate_consistency_matrix(matrix)["ok"])
    def test_each_row_keeps_source_locator_and_unknown_contract(self):
        matrix=build_consistency_matrix()
        for row in matrix["rows"]:
            self.assertTrue(row["source"]["document"].endswith(".pdf"))
            self.assertGreater(row["source"]["physical_pdf_page"],0)
            self.assertEqual(row["mathematical_contract"]["units"],"UNKNOWN")
            self.assertEqual(row["mathematical_contract"]["mathematical_consistency"],"NOT_ASSESSED")
    def test_profile_and_depth_separation_policies_are_preserved(self):
        matrix=build_consistency_matrix()
        policies=matrix["special_case_policies"]
        self.assertIn("not equated",policies["THE_I_external_R"])
        self.assertIn("independent",policies["DEPTH_BASES"])
    def test_validator_rejects_resolved_units(self):
        matrix=build_consistency_matrix()
        matrix["rows"][0]["mathematical_contract"]["units"]="dimensionless"
        self.assertFalse(validate_consistency_matrix(matrix)["ok"])
    def test_validator_rejects_missing_formula(self):
        matrix=build_consistency_matrix()
        matrix["rows"].pop()
        self.assertFalse(validate_consistency_matrix(matrix)["ok"])

if __name__=="__main__": unittest.main()
