import json,tempfile,unittest
from pathlib import Path
from the_i.profile_depth_parameter_scope_validator import validate_depth_parameter_scope,REGISTRY,DEPTH

class ProfileDepthParameterScopeTests(unittest.TestCase):
 def _run(self,mutate):
  reg=json.loads(REGISTRY.read_text(encoding="utf-8"))
  depth=json.loads(DEPTH.read_text(encoding="utf-8"))
  mutate(reg,depth)
  with tempfile.TemporaryDirectory() as td:
   rp=Path(td)/"registry.json";dp=Path(td)/"depth.json"
   rp.write_text(json.dumps(reg),encoding="utf-8");dp.write_text(json.dumps(depth),encoding="utf-8")
   return validate_depth_parameter_scope(rp,dp)
 def test_nine_layer_depth_parameters_and_historical_three_are_scoped(self):
  r=validate_depth_parameter_scope()
  self.assertTrue(r["ok"],r["errors"])
  self.assertEqual(r["layer_depth_parameter_count"],9)
 def test_theta_rho_sigma_are_available_as_separate_the_i_diagnostics(self):
  def mutate(reg,depth):
   row=next(x for x in reg["records"] if x["parameter_id"]=="R_rho")
   row["allowed_consumer_profiles"].remove("the_i")
  r=self._run(mutate)
  self.assertFalse(r["ok"])
  self.assertIn("HISTORICAL_DEPTH_CONSUMER_SCOPE_MISMATCH:R_rho",r["errors"])
 def test_other_six_source_ratios_are_not_promoted_to_the_i_v037(self):
  def mutate(reg,depth):
   row=next(x for x in reg["records"] if x["parameter_id"]=="R_iota")
   row["allowed_consumer_profiles"].append("the_i")
  r=self._run(mutate)
  self.assertFalse(r["ok"])
  self.assertIn("UNAPPROVED_SOURCE_DEPTH_CONSUMER:R_iota",r["errors"])
 def test_external_r_and_prime_target_remain_distinct(self):
  def mutate(reg,depth):
   row=next(x for x in reg["records"] if x["parameter_id"]=="R_external")
   row["profile_id"]="prime_omega"
  r=self._run(mutate)
  self.assertFalse(r["ok"])
  self.assertIn("THE_I_EXTERNAL_R_BINDING_MISMATCH",r["errors"])
 def test_layer_depth_values_remain_unknown_and_unconverted(self):
  def mutate(reg,depth):
   row=next(x for x in reg["records"] if x["parameter_id"]=="R_theta")
   row["value_class"]="SOURCE_VALUE"
   row["conversion"]["approved"]=True
  r=self._run(mutate)
  self.assertFalse(r["ok"])
  self.assertIn("DEPTH_VALUE_PREMATURELY_RESOLVED:R_theta",r["errors"])
  self.assertIn("DEPTH_CONVERSION_PREMATURELY_APPROVED:R_theta",r["errors"])
if __name__=="__main__":unittest.main()
