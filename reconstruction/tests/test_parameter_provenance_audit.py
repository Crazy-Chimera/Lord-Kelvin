import unittest
from the_i.parameter_provenance_audit import build_parameter_provenance_audit,validate_parameter_provenance_audit
class ParameterProvenanceAuditTests(unittest.TestCase):
 def test_exact_registry_coverage_and_validation(self):
  data=build_parameter_provenance_audit()
  self.assertEqual(data["registry_record_count"],25)
  self.assertEqual(data["audit_row_count"],25)
  self.assertTrue(validate_parameter_provenance_audit(data)["ok"])
 def test_formula_binding_is_exact_not_fuzzy(self):
  data=build_parameter_provenance_audit()
  self.assertEqual(data["formula_binding_counts"].get("RESOLVED_TO_EQUATION_REGISTRY",0),0)
  self.assertEqual(data["formula_binding_counts"].get("UNRESOLVED_IN_EQUATION_REGISTRY",0),25)
 def test_targets_and_source_values_remain_distinct(self):
  data=build_parameter_provenance_audit()
  classes={r["value_evidence"]["value_class"] for r in data["records"]}
  self.assertEqual(classes,{"UNKNOWN","TARGET","SOURCE_VALUE"})
  self.assertTrue(all(not r["conversion"]["approved"] for r in data["records"]))
 def test_same_glyph_does_not_authorize_conversion(self):
  data=build_parameter_provenance_audit()
  self.assertGreater(data["glyph_collision_group_count"],0)
  self.assertTrue(all(x["conversion_status"]=="PROHIBITED_WITHOUT_EXPLICIT_EVIDENCE" for x in data["glyph_collision_groups"]))
 def test_validator_rejects_approved_conversion(self):
  data=build_parameter_provenance_audit()
  data["records"][0]["conversion"]["approved"]=True
  self.assertFalse(validate_parameter_provenance_audit(data)["ok"])
 def test_validator_rejects_dangling_parameter_key(self):
  data=build_parameter_provenance_audit()
  data["records"].pop()
  self.assertFalse(validate_parameter_provenance_audit(data)["ok"])
if __name__=="__main__":unittest.main()
