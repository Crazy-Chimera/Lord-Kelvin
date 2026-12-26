import unittest
from the_i.source_page_binding_audit import build_source_page_binding_audit,validate_source_page_binding_audit
class SourcePageBindingAuditTests(unittest.TestCase):
 def test_candidate_coverage_and_source_excerpt(self):
  data=build_source_page_binding_audit()
  self.assertEqual(data["evidence_record_count"],12)
  self.assertEqual(data["parameter_coverage_count"],14)
  result=validate_source_page_binding_audit(data);self.assertTrue(result["ok"],result["diagnostics"])
 def test_all_candidate_aliases_remain_unapproved(self):
  data=build_source_page_binding_audit()
  self.assertTrue(all(not r["approved"] for r in data["rows"]))
  self.assertTrue(all(r["semantic_status"]=="NOT_ESTABLISHED" for r in data["rows"]))
 def test_theta_rho_sigma_depth_bases_are_distinct(self):
  data=build_source_page_binding_audit()
  rows={r["formula_id"]:r for r in data["rows"]}
  self.assertIn("Θ_local",rows["THETA.R_DEPTH"]["source_excerpt"])
  self.assertIn("Ρ_local",rows["RHO.R_DEPTH"]["source_excerpt"])
  self.assertIn("Σ_local",rows["SIGMA.R_DEPTH"]["source_excerpt"])
 def test_six_additional_depth_candidates_are_not_the_i_v037_diagnostics(self):
  data=build_source_page_binding_audit()
  by={r["formula_id"]:r for r in data["rows"]}
  for formula_id in ("OMEGA2.R_DEPTH","PHI_OMEGA2.R_DEPTH","GAMMA.R_DEPTH","PI.R_DEPTH","PSI.R_DEPTH","IOTA.R_DEPTH"):
   self.assertIn(formula_id,by)
   self.assertIn("not an accepted THE I v0.3.7 diagnostic",by[formula_id]["scope_note"])
 def test_validator_rejects_source_page_mismatch(self):
  data=build_source_page_binding_audit();data["rows"][0]["source_locator_match"]=False
  self.assertFalse(validate_source_page_binding_audit(data)["ok"])
 def test_validator_rejects_missing_glyph(self):
  data=build_source_page_binding_audit();data["rows"][0]["glyphs_present"][data["rows"][0]["parameter_keys"][0]]=False
  self.assertFalse(validate_source_page_binding_audit(data)["ok"])
 def test_validator_rejects_approval(self):
  data=build_source_page_binding_audit();data["rows"][0]["approved"]=True
  self.assertFalse(validate_source_page_binding_audit(data)["ok"])
if __name__=="__main__":unittest.main()
