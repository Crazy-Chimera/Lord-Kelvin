import unittest,json
from the_i.formula_binding_reconciliation import validate_binding_proposal,BASE
class FormulaBindingProposalTests(unittest.TestCase):
 def test_all_parameter_records_are_covered(self):
  r=validate_binding_proposal();self.assertEqual(r["parameter_count"],25);self.assertTrue(r["ok"])
 def test_candidate_aliases_are_not_approved(self):
  r=validate_binding_proposal();self.assertEqual(r["candidate_alias_count"],14);self.assertEqual(r["unresolved_count"],17)
 def test_validator_rejects_approved_alias(self):
  d=json.loads(BASE.read_text());d["records"][0]["approved"]=True
  self.assertFalse(validate_binding_proposal(d)["ok"])
 def test_validator_rejects_wrong_source_page(self):
  d=json.loads(BASE.read_text());d["records"][0]["physical_pdf_page"]=99
  self.assertFalse(validate_binding_proposal(d)["ok"])
if __name__=="__main__":unittest.main()
