import unittest
from the_i.parameter_semantic_discrepancy_register import validate_parameter_semantic_discrepancies
class ParameterSemanticDiscrepancyTests(unittest.TestCase):
 def test_all_parameter_records_are_covered(self):
  r=validate_parameter_semantic_discrepancies()
  self.assertTrue(r["ok"],r["diagnostics"])
  self.assertEqual(r["parameter_coverage_count"],19)
 def test_all_findings_remain_unresolved(self):
  r=validate_parameter_semantic_discrepancies()
  self.assertEqual(r["finding_count"],10)
  self.assertEqual(r["unknown_count"],10)
 def test_no_premature_resolution_allowed(self):
  import json
  from pathlib import Path
  from the_i.parameter_semantic_discrepancy_register import BASE
  d=json.loads(BASE.read_text());d["findings"][0]["status"]="RESOLVED"
  self.assertFalse(validate_parameter_semantic_discrepancies(d)["ok"])
 def test_duplicate_parameter_coverage_rejected(self):
  import json
  from the_i.parameter_semantic_discrepancy_register import BASE
  d=json.loads(BASE.read_text());d["findings"][1]["parameter_keys"].append(d["findings"][0]["parameter_keys"][0])
  self.assertFalse(validate_parameter_semantic_discrepancies(d)["ok"])
if __name__=="__main__":unittest.main()
