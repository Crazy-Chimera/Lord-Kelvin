import unittest
from the_i.duplicate_candidate_pair_reference_matrix import build_duplicate_candidate_pair_reference_matrix,validate_duplicate_candidate_pair_reference_matrix
from the_i.candidate_reference_impact_audit import build_candidate_reference_impact_audit
class DuplicateCandidatePairReferenceMatrixTests(unittest.TestCase):
 def test_all_11_pairs_and_22_formula_ids_are_covered(self):
  x=build_duplicate_candidate_pair_reference_matrix();r=validate_duplicate_candidate_pair_reference_matrix(x)
  self.assertTrue(r["ok"],r["diagnostics"])
  self.assertEqual((r["candidate_pair_count"],r["candidate_formula_id_count"]),(11,22))
  self.assertEqual(r["unknown_count"],11)
 def test_reference_totals_match_current_v0362_candidate_audit(self):
  x=build_duplicate_candidate_pair_reference_matrix()
  audit=build_candidate_reference_impact_audit()
  by_id={r["formula_id"]:r for r in audit["candidates"]}
  ids={r["formula_id"] for pair in x["pairs"] for r in (pair["left"],pair["right"])}
  expected=[by_id[fid] for fid in ids]
  self.assertEqual(x["reference_occurrence_count"],sum(r["reference_occurrence_count"] for r in expected))
  self.assertEqual(x["source_definition_reference_count"],sum(r["category_occurrence_counts"].get("SOURCE_DEFINITION",0) for r in expected))
  self.assertEqual(x["non_source_definition_reference_count"],sum(sum(v for k,v in r["category_occurrence_counts"].items() if k!="SOURCE_DEFINITION") for r in expected))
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
