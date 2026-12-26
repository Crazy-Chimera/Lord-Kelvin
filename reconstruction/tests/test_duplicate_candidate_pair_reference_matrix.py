import unittest
from the_i.duplicate_candidate_pair_reference_matrix import build_duplicate_candidate_pair_reference_matrix,validate_duplicate_candidate_pair_reference_matrix
class DuplicateCandidatePairReferenceMatrixTests(unittest.TestCase):
 def test_all_11_pairs_and_22_formula_ids_are_covered(self):
  x=build_duplicate_candidate_pair_reference_matrix();r=validate_duplicate_candidate_pair_reference_matrix(x)
  self.assertTrue(r["ok"],r["diagnostics"])
  self.assertEqual((r["candidate_pair_count"],r["candidate_formula_id_count"]),(11,22))
  self.assertEqual(r["unknown_count"],11)
 def test_reference_totals_match_v0362_audit(self):
  x=build_duplicate_candidate_pair_reference_matrix()
  self.assertEqual(x["reference_occurrence_count"],189)
  self.assertEqual(x["source_definition_reference_count"],69)
  self.assertEqual(x["non_source_definition_reference_count"],120)
 def test_three_five_three_candidate_classes_are_preserved(self):
  x=build_duplicate_candidate_pair_reference_matrix()
  self.assertEqual(x["deduplication_classification_counts"],{"EXACT_STRUCTURAL_DUPLICATE_CANDIDATE":3,"LABEL_OR_CONSTRUCT_CONFLICT_CANDIDATE":3,"SEMANTIC_ALIAS_CANDIDATE":5})
 def test_all_candidate_ids_have_source_definition_locator(self):
  x=build_duplicate_candidate_pair_reference_matrix()
  self.assertTrue(all(p["left"]["source_definition_paths"] and p["right"]["source_definition_paths"] for p in x["pairs"]))
 def test_no_pair_is_authorized_for_migration(self):
  x=build_duplicate_candidate_pair_reference_matrix()
  self.assertTrue(all(p["canonical_id_decision"]=="UNKNOWN" and p["migration_decision"]=="NOT_AUTHORIZED" for p in x["pairs"]))
 def test_validator_rejects_migration_promotion(self):
  x=build_duplicate_candidate_pair_reference_matrix();x["pairs"][0]["migration_decision"]="APPROVED"
  self.assertFalse(validate_duplicate_candidate_pair_reference_matrix(x)["ok"])
if __name__=="__main__":unittest.main()
