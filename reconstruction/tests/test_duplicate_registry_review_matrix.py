import unittest
from the_i.duplicate_registry_review_matrix import build_duplicate_registry_review_matrix,validate_duplicate_registry_review_matrix
class DuplicateRegistryReviewMatrixTests(unittest.TestCase):
 def test_all_11_candidates_have_pairwise_review_records(self):
  x=build_duplicate_registry_review_matrix();r=validate_duplicate_registry_review_matrix(x)
  self.assertTrue(r["ok"],r["diagnostics"])
  self.assertEqual((r["candidate_cluster_count"],r["candidate_registry_record_count"],r["primary_registry_count"]),(11,22,490))
  self.assertEqual(r["unknown_count"],11)
 def test_ten_rho_and_one_phi_omega2_review_signal(self):
  x=build_duplicate_registry_review_matrix()
  self.assertEqual(sum(r["review_signal"].startswith("RHO_") for r in x["clusters"]),10)
  self.assertEqual(sum(r["review_signal"].startswith("PHI_OMEGA2_") for r in x["clusters"]),1)
 def test_rho_docstring_conflict_is_preserved(self):
  x=build_duplicate_registry_review_matrix()
  rho=[r for r in x["clusters"] if r["review_signal"].startswith("RHO_")]
  self.assertTrue(all(r["source_module_docstring_conflict"] for r in rho))
  self.assertTrue(all(r["source_section_match"] is False for r in rho))
 def test_phi_omega2_pair_has_matching_semantic_metadata(self):
  x=build_duplicate_registry_review_matrix()
  r=next(r for r in x["clusters"] if r["review_signal"].startswith("PHI_OMEGA2_"))
  self.assertTrue(r["formula_family_match"] and r["namespace_match"] and r["source_section_match"])
 def test_v0360_deduplication_classes_are_preserved(self):\n  x=build_duplicate_registry_review_matrix()\n  self.assertEqual(x["deduplication_classification_counts"],{"EXACT_STRUCTURAL_DUPLICATE_CANDIDATE":3,"LABEL_OR_CONSTRUCT_CONFLICT_CANDIDATE":3,"SEMANTIC_ALIAS_CANDIDATE":5})\n def test_every_candidate_remains_unresolved(self):
  x=build_duplicate_registry_review_matrix()
  self.assertTrue(all(r["review_status"]=="UNREVIEWED" and r["semantic_equivalence"]=="UNKNOWN" and r["merge_decision"]=="NO_MERGE" for r in x["clusters"]))
 def test_validator_rejects_canonical_decision(self):
  x=build_duplicate_registry_review_matrix();x["clusters"][0]["decision_state"]="APPROVED_DELETE"
  self.assertFalse(validate_duplicate_registry_review_matrix(x)["ok"])
 def test_validator_rejects_metadata_mutation(self):
  x=build_duplicate_registry_review_matrix();x["clusters"][0]["namespaces"][0]="INVENTED"
  self.assertFalse(validate_duplicate_registry_review_matrix(x)["ok"])
if __name__=="__main__":unittest.main()
