import unittest
from the_i.formula_registry_input_overlap_audit import validate_formula_registry_input_overlap
class FormulaRegistryInputOverlapTests(unittest.TestCase):
 def test_eleven_overlapping_source_module_pairs(self):
  r=validate_formula_registry_input_overlap()
  self.assertTrue(r["ok"],r["diagnostics"])
  self.assertEqual((r["overlap_cluster_count"],r["overlapping_registry_record_count"],r["source_page_occurrence_count"]),(11,22,11))
 def test_rho_module_docstring_conflict_is_recorded(self):
  r=validate_formula_registry_input_overlap()
  self.assertTrue(r["rho_module_docstring_conflict"])
 def test_primary_registry_count_remains_490(self):
  r=validate_formula_registry_input_overlap();self.assertEqual(r["primary_equation_registry_count"],490)
 def test_validator_rejects_premature_remediation(self):
  import json
  from the_i.formula_registry_input_overlap_audit import BASE
  d=json.loads(BASE.read_text());d["records"][0]["review_status"]="MERGED"
  self.assertFalse(validate_formula_registry_input_overlap(d)["ok"])
if __name__=="__main__":unittest.main()
