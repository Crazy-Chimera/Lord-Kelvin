import unittest
from the_i.formula_registry_deduplication_proposal import validate_formula_registry_deduplication_proposal
class FormulaRegistryDeduplicationProposalTests(unittest.TestCase):
 def test_eleven_pairs_are_classified_without_changes(self):
  r=validate_formula_registry_deduplication_proposal()
  self.assertTrue(r["ok"],r["diagnostics"])
  self.assertEqual(r["candidate_pair_count"],11)
  self.assertEqual(r["classification_counts"],{"EXACT_STRUCTURAL_DUPLICATE_CANDIDATE":3,"SEMANTIC_ALIAS_CANDIDATE":5,"LABEL_OR_CONSTRUCT_CONFLICT_CANDIDATE":3})
 def test_primary_registry_projection_is_hypothetical(self):
  r=validate_formula_registry_deduplication_proposal()
  self.assertEqual(r["primary_registry_count"],490)
  self.assertEqual(r["projected_primary_count_exact_structural_only"],487)
  self.assertEqual(r["projected_primary_count_all_pairs"],479)
 def test_validator_rejects_applied_merge(self):
  import json
  from the_i.formula_registry_deduplication_proposal import BASE
  d=json.loads(BASE.read_text());d["records"][0]["action_applied"]=True
  self.assertFalse(validate_formula_registry_deduplication_proposal(d)["ok"])
 def test_validator_rejects_semantic_overclassification(self):
  import json
  from the_i.formula_registry_deduplication_proposal import BASE
  d=json.loads(BASE.read_text());d["records"][0]["classification"]="EXACT_STRUCTURAL_DUPLICATE_CANDIDATE"
  self.assertFalse(validate_formula_registry_deduplication_proposal(d)["ok"])
if __name__=="__main__":unittest.main()
