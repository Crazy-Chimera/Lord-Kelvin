import json,tempfile,unittest
from pathlib import Path
from the_i.depth_parameter_source_scope_validator import (
 validate_depth_parameter_bindings,PARAMETERS,SCOPE
)
class DepthParameterSourceScopeTests(unittest.TestCase):
 def _run(self,mutate):
  p=json.loads(PARAMETERS.read_text(encoding="utf-8"))
  s=json.loads(SCOPE.read_text(encoding="utf-8"))
  mutate(p,s)
  with tempfile.TemporaryDirectory() as td:
   pp=Path(td)/"parameters.json";sp=Path(td)/"scope.json"
   pp.write_text(json.dumps(p,ensure_ascii=False),encoding="utf-8")
   sp.write_text(json.dumps(s,ensure_ascii=False),encoding="utf-8")
   return validate_depth_parameter_bindings(pp,sp)
 def test_nine_primary_depth_rows_and_historical_subset(self):
  r=validate_depth_parameter_bindings()
  self.assertTrue(r["ok"],r["errors"])
  self.assertEqual(r["layer_depth_rows"],9)
  self.assertEqual(r["historical_diagnostic_rows"],3)
  self.assertEqual(r["source_discovered_candidates"],6)
  self.assertEqual(r["external_objective_r_rows"],1)
 def test_candidate_cannot_be_promoted_to_the_i_v037_consumer(self):
  def mutate(p,s):
   row=next(x for x in p["records"] if x["parameter_id"]=="R_iota")
   row["allowed_consumer_profiles"].append("the_i")
  r=self._run(mutate)
  self.assertFalse(r["ok"])
  self.assertIn("HISTORICAL_CONSUMER_SCOPE_MISMATCH:R_iota",r["errors"])
 def test_theta_rho_sigma_remain_independent_the_i_diagnostics(self):
  def mutate(p,s):
   row=next(x for x in p["records"] if x["parameter_id"]=="R_theta")
   row["allowed_consumer_profiles"].remove("the_i")
  r=self._run(mutate)
  self.assertFalse(r["ok"])
  self.assertIn("HISTORICAL_CONSUMER_SCOPE_MISMATCH:R_theta",r["errors"])
 def test_external_objective_r_cannot_be_replaced_by_layer_r(self):
  def mutate(p,s):
   row=next(x for x in p["records"] if x["parameter_id"]=="R_external")
   row["profile_id"]="the_i_eleven_layer_stack"
  r=self._run(mutate)
  self.assertFalse(r["ok"])
  self.assertIn("EXTERNAL_OBJECTIVE_R_MUST_BE_UNIQUE",r["errors"])
 def test_source_locator_cannot_be_cross_bound_to_another_layer(self):
  def mutate(p,s):
   row=next(x for x in p["records"] if x["parameter_id"]=="R_iota")
   row["source_ref"]["source_id"]="10. Σ - ESSENCE (THE GROUND OF ALL RELATIONS)(1).pdf"
   row["source_ref"]["locator"]="PDF p.8 — R=log₂(Σ_local/Σ_background)."
  r=self._run(mutate)
  self.assertFalse(r["ok"])
  self.assertIn("WRONG_PRIMARY_SOURCE:R_iota",r["errors"])
  self.assertIn("WRONG_SOURCE_FORMULA_LOCATOR:R_iota",r["errors"])
if __name__=="__main__":unittest.main()
