import unittest
from the_i.duplicate_registry_candidate_matrix import build_duplicate_registry_candidate_matrix,validate_duplicate_registry_candidate_matrix
class DuplicateRegistryCandidateMatrixTests(unittest.TestCase):
 def test_all_11_page_occurrence_clusters_are_covered(self):
  x=build_duplicate_registry_candidate_matrix();r=validate_duplicate_registry_candidate_matrix(x)
  self.assertTrue(r["ok"],r["diagnostics"])
  self.assertEqual(r["cluster_count"],11)
  self.assertEqual(r["registry_record_count"],22)
  self.assertEqual(r["source_literal_occurrence_count"],11)
 def test_ten_rho_and_one_phi_omega2_clusters(self):
  x=build_duplicate_registry_candidate_matrix()
  rho=[r for r in x["clusters"] if "RELATIONAL CO-DEFINITION" in r["source_document"]]
  phi=[r for r in x["clusters"] if "RESONANCE" in r["source_document"]]
  self.assertEqual(len(rho),10);self.assertEqual(len(phi),1)
 def test_all_candidates_remain_unmerged(self):
  x=build_duplicate_registry_candidate_matrix()
  self.assertTrue(all(r["review_status"]=="UNREVIEWED" and r["semantic_equivalence"]=="UNKNOWN" and r["merge_decision"]=="NO_MERGE" for r in x["clusters"]))
 def test_every_registry_member_matches_source_locator_and_expression(self):
  x=build_duplicate_registry_candidate_matrix()
  self.assertTrue(all(all(m["source_document"]==r["source_document"] and m["physical_pdf_page"]==r["physical_pdf_page"] for m in r["members"]) for r in x["clusters"]))
 def test_validator_rejects_formula_id_mutation(self):
  x=build_duplicate_registry_candidate_matrix();x["clusters"][0]["formula_ids"][0]="NOT_A_FORMULA"
  self.assertFalse(validate_duplicate_registry_candidate_matrix(x)["ok"])
 def test_validator_rejects_source_page_hash_mutation(self):
  x=build_duplicate_registry_candidate_matrix();x["clusters"][0]["source_page_raw_sha256"]="0"*64
  self.assertFalse(validate_duplicate_registry_candidate_matrix(x)["ok"])
 def test_validator_rejects_merge_decision(self):
  x=build_duplicate_registry_candidate_matrix();x["clusters"][0]["merge_decision"]="MERGE"
  self.assertFalse(validate_duplicate_registry_candidate_matrix(x)["ok"])
if __name__=="__main__":unittest.main()
