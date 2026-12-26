import unittest
from the_i.candidate_source_row_identity_audit import build_candidate_source_row_identity_audit,validate_candidate_source_row_identity_audit
class CandidateSourceRowIdentityAuditTests(unittest.TestCase):
 def test_all_11_pairs_resolve_to_22_unique_source_tuples(self):
  x=build_candidate_source_row_identity_audit();r=validate_candidate_source_row_identity_audit(x)
  self.assertTrue(r["ok"],r["diagnostics"])
  self.assertEqual((r["candidate_pair_count"],r["candidate_source_row_count"],r["primary_registry_count"]),(11,22,490))
 def test_formula_ids_are_layer_plus_local_key(self):
  x=build_candidate_source_row_identity_audit()
  self.assertTrue(x["formula_id_construction_rule_present"])
  self.assertTrue(all(o["formula_id_matches_layer_and_local_key"] for p in x["pairs"] for o in p["origins"]))
 def test_every_pair_has_two_different_local_keys_and_modules(self):
  x=build_candidate_source_row_identity_audit()
  self.assertTrue(all(p["local_keys_differ"] and p["source_modules_differ"] for p in x["pairs"]))
 def test_three_five_three_classes_are_preserved(self):
  x=build_candidate_source_row_identity_audit()
  self.assertEqual(x["deduplication_classification_counts"],{"EXACT_STRUCTURAL_DUPLICATE_CANDIDATE":3,"LABEL_OR_CONSTRUCT_CONFLICT_CANDIDATE":3,"SEMANTIC_ALIAS_CANDIDATE":5})
 def test_all_pairs_remain_unmigrated(self):
  x=build_candidate_source_row_identity_audit()
  self.assertTrue(all(p["canonical_id_decision"]=="UNKNOWN" and p["migration_decision"]=="NOT_AUTHORIZED" for p in x["pairs"]))
 def test_validator_rejects_source_key_mutation(self):
  x=build_candidate_source_row_identity_audit();x["pairs"][0]["origins"][0]["local_key"]="WRONG"
  self.assertFalse(validate_candidate_source_row_identity_audit(x)["ok"])
 def test_validator_rejects_migration_authorization(self):
  x=build_candidate_source_row_identity_audit();x["pairs"][0]["migration_decision"]="APPROVED"
  self.assertFalse(validate_candidate_source_row_identity_audit(x)["ok"])
if __name__=="__main__":unittest.main()
