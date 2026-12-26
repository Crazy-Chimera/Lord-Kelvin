import unittest
from the_i.collision_pairwise_provenance import build_collision_pairwise_provenance_matrix,validate_collision_pairwise_provenance_matrix
class CollisionPairwiseProvenanceTests(unittest.TestCase):
 def test_all_pairs_within_literal_collision_groups_are_covered(self):
  x=build_collision_pairwise_provenance_matrix();r=validate_collision_pairwise_provenance_matrix(x)
  self.assertTrue(r["ok"],r["diagnostics"])
  self.assertEqual(r["collision_group_count"],24)
  self.assertEqual(r["collision_record_count"],49)
  self.assertEqual(r["pair_count"],26)
 def test_cross_corpus_pair_is_separate_and_unmerged(self):
  x=build_collision_pairwise_provenance_matrix()
  rows=[p for p in x["pairs"] if p["provenance_pattern"]=="CROSS_CORPUS"]
  self.assertEqual(len(rows),1)
  ids={rows[0]["record_a"]["formula_id"],rows[0]["record_b"]["formula_id"]}
  self.assertEqual(ids,{"OMEGA.RATE","AGENT_OMEGA.OMEGA_PROCESS_RATE"})
  self.assertEqual(rows[0]["merge_decision"],"NO_MERGE")
 def test_all_pairs_remain_semantic_unknown(self):
  x=build_collision_pairwise_provenance_matrix()
  self.assertTrue(all(p["semantic_identity"]=="UNKNOWN" for p in x["pairs"]))
 def test_validator_rejects_provenance_tampering(self):
  x=build_collision_pairwise_provenance_matrix();x["pairs"][0]["differing_dimensions"].append("invented")
  self.assertFalse(validate_collision_pairwise_provenance_matrix(x)["ok"])
 def test_validator_rejects_semantic_equivalence(self):
  x=build_collision_pairwise_provenance_matrix();x["pairs"][0]["semantic_identity"]="EQUIVALENT"
  self.assertFalse(validate_collision_pairwise_provenance_matrix(x)["ok"])
if __name__=="__main__":unittest.main()
