import json,tempfile,unittest
from pathlib import Path
from unittest.mock import patch
from the_i.profile_interface_ownership_audit import (
 validate_profile_interface_ownership,MANIFEST,TAXONOMY,PARAMETERS,LAYER_REGISTRY
)
import the_i.profile_interface_ownership_audit as audit

class ProfileInterfaceOwnershipTests(unittest.TestCase):
 def _run(self,mutate=None):
  m=json.loads(MANIFEST.read_text(encoding="utf-8"))
  t=json.loads(TAXONOMY.read_text(encoding="utf-8"))
  p=json.loads(PARAMETERS.read_text(encoding="utf-8"))
  if mutate:mutate(m,t,p)
  with tempfile.TemporaryDirectory() as td:
   mp=Path(td)/"manifest.json";tp=Path(td)/"taxonomy.json"
   pp=Path(td)/"parameters.json";lp=Path(td)/"layer_registry.py"
   mp.write_text(json.dumps(m,ensure_ascii=False),encoding="utf-8")
   tp.write_text(json.dumps(t,ensure_ascii=False),encoding="utf-8")
   pp.write_text(json.dumps(p,ensure_ascii=False),encoding="utf-8")
   lp.write_text(LAYER_REGISTRY.read_text(encoding="utf-8"),encoding="utf-8")
   return validate_profile_interface_ownership(mp,tp,pp,lp)
 def test_baseline_profile_ownership_and_interfaces(self):
  r=validate_profile_interface_ownership()
  self.assertTrue(r["ok"],r["errors"])
  self.assertEqual(r["profile_count"],10)
  self.assertEqual(r["taxonomy_count"],10)
  self.assertEqual(r["parameter_binding_count"],25)
  self.assertEqual(r["depth_binding_count"],9)
  self.assertEqual(r["approved_conversions"],0)
 def test_external_objective_r_cannot_be_owned_by_layer_catalogue(self):
  def change(m,t,p):
   next(x for x in p["records"] if x["parameter_id"]=="R_external")["profile_id"]="the_i_eleven_layer_stack"
  r=self._run(change)
  self.assertFalse(r["ok"])
  self.assertIn("SPECIAL_PARAMETER_CARDINALITY:the_i:R_external",r["errors"])
 def test_layer_candidate_cannot_become_historical_the_i_input(self):
  def change(m,t,p):
   next(x for x in p["records"] if x["parameter_id"]=="R_iota")["allowed_consumer_profiles"].append("the_i")
  r=self._run(change)
  self.assertFalse(r["ok"])
  self.assertIn("DEPTH_PARAMETER_CONSUMER_SCOPE:R_iota",r["errors"])
 def test_prime_target_is_not_a_source_value_for_another_profile(self):
  def change(m,t,p):
   next(x for x in p["records"] if x["parameter_id"]=="R_target")["allowed_consumer_profiles"].append("the_i")
  r=self._run(change)
  self.assertFalse(r["ok"])
  self.assertIn("UNKNOWN_CONSUMER_PROFILE:R_target:the_i",r["errors"]) if "the_i" not in {x["profile_id"] for x in p["records"]} else self.assertIn("OWNER_NOT_AUTHORIZED_CONSUMER:R_target",r["errors"])
 def test_same_glyph_in_agent_and_layer_profiles_stays_distinct(self):
  with patch.object(audit,"PROFILE_LAYER_RELATIONS",{
   **audit.PROFILE_LAYER_RELATIONS,
   "agent_omega":{"OMEGA":"SOURCE_LAYER"}
  }):
   r=validate_profile_interface_ownership()
  self.assertFalse(r["ok"])
  self.assertIn("AGENT_OMEGA_LAYER_OMEGA_COLLAPSE",r["errors"])
 def test_duplicate_profile_parameter_binding_is_rejected(self):
  def change(m,t,p):p["records"].append(dict(p["records"][0]))
  r=self._run(change)
  self.assertFalse(r["ok"])
  self.assertIn("DUPLICATE_PROFILE_PARAMETER_BINDING",r["errors"])
if __name__=="__main__":unittest.main()
