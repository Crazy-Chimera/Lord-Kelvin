import unittest
from the_i.formula_collision_review import build_formula_collision_review,validate_formula_collision_review
class FormulaCollisionReviewTests(unittest.TestCase):
 def test_all_literal_collision_groups_are_covered(self):
  x=build_formula_collision_review();r=validate_formula_collision_review(x)
  self.assertTrue(r["ok"],r["diagnostics"])
  self.assertEqual(r["collision_group_count"],24)
  self.assertEqual(r["collision_record_count"],49)
 def test_one_cross_corpus_group_remains_unmerged(self):
  x=build_formula_collision_review()
  cross=[g for g in x["groups"] if g["collision_scope"]=="CROSS_CORPUS"]
  self.assertEqual(len(cross),1)
  ids={m["formula_id"] for m in cross[0]["members"]}
  self.assertIn("OMEGA.RATE",ids);self.assertIn("AGENT_OMEGA.OMEGA_PROCESS_RATE",ids)
  self.assertEqual(cross[0]["merge_decision"],"NO_MERGE")
 def test_all_groups_remain_unreviewed_and_unknown(self):
  x=build_formula_collision_review()
  self.assertTrue(all(g["review_status"]=="UNREVIEWED" and g["semantic_equivalence"]=="UNKNOWN" for g in x["groups"]))
 def test_same_page_and_multi_page_occurrences_are_distinguished(self):
  x=build_formula_collision_review()
  by_ids={frozenset(m["formula_id"] for m in g["members"]):g for g in x["groups"]}
  rho=frozenset({"RHO.DARK_ENERGY_APPENDIX_B","RHO.DARK_ENERGY"})
  psi=frozenset({"PSI.DARK_ENERGY","PSI.DARK_ENERGY_BODY"})
  self.assertEqual(by_ids[rho]["source_occurrence_pattern"],"SAME_DOCUMENT_SAME_PAGE")
  self.assertEqual(by_ids[psi]["source_occurrence_pattern"],"SAME_DOCUMENT_MULTI_PAGE")
  self.assertEqual(x["source_occurrence_pattern_counts"],{"CROSS_DOCUMENT":7,"SAME_DOCUMENT_MULTI_PAGE":7,"SAME_DOCUMENT_SAME_PAGE":10})
 def test_collision_members_keep_source_sections(self):
  x=build_formula_collision_review()
  self.assertTrue(all("source_section" in m for g in x["groups"] for m in g["members"]))
 def test_validator_rejects_merge(self):
  x=build_formula_collision_review();x["groups"][0]["merge_decision"]="MERGE"
  self.assertFalse(validate_formula_collision_review(x)["ok"])
 def test_validator_rejects_semantic_equivalence_claim(self):
  x=build_formula_collision_review();x["groups"][0]["semantic_equivalence"]="EQUIVALENT"
  self.assertFalse(validate_formula_collision_review(x)["ok"])
 def test_each_member_includes_exact_source_expression_and_normalized_text(self):
  x=build_formula_collision_review()
  for group in x["groups"]:
   for member in group["members"]:
    self.assertTrue(member["literal_expression"])
    self.assertTrue(member["normalized_expression"])
 def test_validator_rejects_literal_expression_tampering(self):
  x=build_formula_collision_review()
  x["groups"][0]["members"][0]["literal_expression"]="invented"
  self.assertFalse(validate_formula_collision_review(x)["ok"])
 def test_validator_rejects_member_tampering(self):
  x=build_formula_collision_review();x["groups"][0]["members"].pop()
  self.assertFalse(validate_formula_collision_review(x)["ok"])
if __name__=="__main__":unittest.main()
