import unittest
from the_i.collision_occurrence_audit import build_collision_occurrence_audit,validate_collision_occurrence_audit
from the_i.formula_fingerprint_index import normalize_expression
class CollisionOccurrenceAuditTests(unittest.TestCase):
 def test_all_24_collision_groups_have_location_topology(self):
  x=build_collision_occurrence_audit();r=validate_collision_occurrence_audit(x)
  self.assertTrue(r["ok"],r["diagnostics"])
  self.assertEqual(r["collision_group_count"],24)
  self.assertEqual(r["collision_record_count"],49)
 def test_all_member_expressions_match_after_normalization(self):
  x=build_collision_occurrence_audit()
  for g in x["groups"]:
   self.assertEqual(len({g["normalized_expression"]}),1)
   self.assertTrue(all(g["normalized_expression"]==normalize_expression(m["literal_expression"]) for m in g["members"]))
 def test_cross_corpus_group_remains_separate(self):
  x=build_collision_occurrence_audit()
  g=next(r for r in x["groups"] if r["occurrence_pattern"]=="CROSS_CORPUS")
  ids={m["formula_id"] for m in g["members"]}
  self.assertEqual(ids,{"OMEGA.RATE","AGENT_OMEGA.OMEGA_PROCESS_RATE"})
  self.assertEqual(g["merge_decision"],"NO_MERGE")
 def test_all_groups_remain_unknown(self):
  x=build_collision_occurrence_audit()
  self.assertTrue(all(g["semantic_equivalence"]=="UNKNOWN" and g["review_status"]=="UNREVIEWED" for g in x["groups"]))
 def test_validator_rejects_literal_expression_mutation(self):
  x=build_collision_occurrence_audit();x["groups"][0]["members"][0]["literal_expression"]="not the same"
  self.assertFalse(validate_collision_occurrence_audit(x)["ok"])
 def test_validator_rejects_merge(self):
  x=build_collision_occurrence_audit();x["groups"][0]["merge_decision"]="MERGE"
  self.assertFalse(validate_collision_occurrence_audit(x)["ok"])
if __name__=="__main__":unittest.main()
