import unittest
from the_i.formula_fingerprint_index import build_formula_fingerprint_index,validate_formula_fingerprint_index
class FormulaFingerprintIndexTests(unittest.TestCase):
 def test_indexes_all_primary_and_supplemental_formula_records(self):
  x=build_formula_fingerprint_index()
  self.assertEqual(x["primary_formula_count"],490)
  self.assertEqual(x["supplemental_formula_count"],4)
  self.assertEqual(x["indexed_formula_count"],494)
  self.assertEqual(x["state_assertion_excluded_count"],1)
  self.assertTrue(validate_formula_fingerprint_index(x)["ok"])
 def test_agent_omega_rate_has_candidate_cross_corpus_literal_collision(self):
  x=build_formula_fingerprint_index()
  groups=[g for g in x["collision_groups"] if {m["formula_id"] for m in g["members"]}>={"OMEGA.RATE","AGENT_OMEGA.OMEGA_PROCESS_RATE"}]
  self.assertEqual(len(groups),1)
  self.assertEqual(len(groups[0]["corpora"]),2)
 def test_pause_resume_has_same_fingerprint_as_single_pass(self):
  full=build_formula_fingerprint_index()
  resumed=build_formula_fingerprint_index(pause_after_chunks=3)
  self.assertEqual(full["batch_checkpoint_sha256"],resumed["batch_checkpoint_sha256"])
  self.assertEqual(full["records"],resumed["records"])
 def test_state_assertion_is_not_indexed_as_formula(self):
  x=build_formula_fingerprint_index()
  self.assertFalse(any(r["formula_id"]=="GAMMA.SUBSTRATE_STAR_STATE" for r in x["records"]))
 def test_validator_rejects_mutated_expression_hash(self):
  x=build_formula_fingerprint_index()
  x["records"][0]["normalized_expression_sha256"]="0"*64
  self.assertFalse(validate_formula_fingerprint_index(x)["ok"])
 def test_validator_rejects_semantic_identity_claim(self):
  x=build_formula_fingerprint_index()
  x["records"][0]["semantic_identity"]="EQUIVALENT"
  self.assertFalse(validate_formula_fingerprint_index(x)["ok"])
 def test_validator_rejects_collision_group_tampering(self):
  x=build_formula_fingerprint_index()
  x["collision_groups"]=[]
  self.assertFalse(validate_formula_fingerprint_index(x)["ok"])
if __name__=="__main__":unittest.main()
