import unittest
from the_i.candidate_source_tuple_delta_audit import build_candidate_source_tuple_delta_audit,validate_candidate_source_tuple_delta_audit,FIELDS
class CandidateSourceTupleDeltaAuditTests(unittest.TestCase):
 def test_all_candidate_pairs_have_exact_field_deltas(self):
  x=build_candidate_source_tuple_delta_audit();v=validate_candidate_source_tuple_delta_audit(x)
  self.assertTrue(v["ok"],v["diagnostics"])
  self.assertEqual((x["candidate_pair_count"],x["candidate_source_row_count"],x["primary_registry_count"]),(11,22,490))
  self.assertEqual(x["tuple_field_count"],8)
 def test_field_delta_values_match_difference_flags(self):
  x=build_candidate_source_tuple_delta_audit()
  for p in x["pairs"]:
   self.assertEqual(p["different_fields"],[k for k in FIELDS if p["field_deltas"][k]["left"]!=p["field_deltas"][k]["right"]])
   self.assertEqual(p["different_field_count"],len(p["different_fields"]))
 def test_ids_and_module_origins_remain_distinct(self):
  x=build_candidate_source_tuple_delta_audit()
  self.assertTrue(all(len(set(p["formula_ids"]))==2 and len(set(p["source_modules"]))==2 for p in x["pairs"]))
 def test_no_semantic_or_migration_decision_is_made(self):
  x=build_candidate_source_tuple_delta_audit()
  self.assertTrue(all(p["semantic_equivalence"]=="UNKNOWN" and p["canonical_id"]=="UNKNOWN" and p["migration_decision"]=="NOT_AUTHORIZED" for p in x["pairs"]))
 def test_validator_rejects_delta_tampering(self):
  x=build_candidate_source_tuple_delta_audit();x["pairs"][0]["field_deltas"]["source_note"]["different"]=not x["pairs"][0]["field_deltas"]["source_note"]["different"]
  self.assertFalse(validate_candidate_source_tuple_delta_audit(x)["ok"])
 def test_validator_rejects_canonicalization(self):
  x=build_candidate_source_tuple_delta_audit();x["pairs"][0]["canonical_id"]="RHO.CANONICAL"
  self.assertFalse(validate_candidate_source_tuple_delta_audit(x)["ok"])
if __name__=="__main__":unittest.main()
