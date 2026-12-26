import unittest
from the_i.parameter_source_evidence_crosswalk import build_parameter_source_evidence_crosswalk,validate_parameter_source_evidence_crosswalk
class ParameterSourceEvidenceCrosswalkTests(unittest.TestCase):
 def test_crosswalk_covers_all_parameter_records(self):
  r=validate_parameter_source_evidence_crosswalk()
  self.assertTrue(r["ok"],r["diagnostics"])
  self.assertEqual(r["binding_count"],25)
 def test_known_agent_omega_formula_locator_mismatch_is_preserved(self):
  d=build_parameter_source_evidence_crosswalk()
  r=next(x for x in d["bindings"] if x["profile_id"]=="agent_omega" and x["parameter_id"]=="Omega_process")
  self.assertEqual(r["status"],"SOURCE_LOCATOR_FORMULA_ID_MISMATCH")
  self.assertEqual(r["formula_id"],"AGENT_OMEGA.SELF_STATE_INTEGRAL")
  self.assertIn("OMEGA.RATE",r["evidence_formula_ids"])
  self.assertIn("AGENT_OMEGA.OMEGA_PROCESS_RATE",r["evidence_formula_ids"])
  self.assertEqual(r["corroborating_evidence_ids"],["PSEM02-AGENT-OMEGA-RATE"])
  self.assertEqual(r["evidence_ids"],["PSEM02-OMEGA-RATE","PSEM04-OMEGA-R-INPUT"])
 def test_phi_and_layer_specific_ids_are_not_silently_aliased(self):
  d=build_parameter_source_evidence_crosswalk()
  self.assertTrue(any(x["status"]=="SOURCE_LOCATOR_FORMULA_ID_MISMATCH" and x["profile_id"]=="phi_theory" for x in d["bindings"]))
  self.assertTrue(any(x["status"]=="SOURCE_LOCATOR_FORMULA_ID_MISMATCH" and x["namespace"]=="THETA_DEPTH" for x in d["bindings"]))
 def test_agent_omega_cross_corpus_corroboration_is_not_merged(self):
  d=build_parameter_source_evidence_crosswalk()
  r=next(x for x in d["bindings"] if x["parameter_id"]=="Omega_process")
  self.assertIn("PSEM02-AGENT-OMEGA-RATE",r["corroborating_evidence_ids"])
  self.assertEqual(r["corroborating_relation_status"],"LITERAL_MATCH_CANDIDATE_ONLY")
  self.assertNotIn("PSEM02-AGENT-OMEGA-RATE",r["evidence_ids"])
 def test_rho_filename_alias_resolves_source_evidence(self):
  d=build_parameter_source_evidence_crosswalk()
  r=next(x for x in d["bindings"] if x["namespace"]=="RHO_DEPTH")
  self.assertEqual(r["status"],"SOURCE_LOCATOR_FORMULA_ID_MISMATCH")
  self.assertEqual(r["evidence_formula_ids"],["RHO.R_DEPTH"])
  self.assertTrue(r["source_filename_alias_resolved"])
 def test_corrobating_source_does_not_replace_direct_source_locator(self):
  d=build_parameter_source_evidence_crosswalk()
  r=next(x for x in d["bindings"] if x["parameter_id"]=="Omega_process")
  self.assertNotIn("PSEM02-AGENT-OMEGA-RATE",r["evidence_ids"])
  self.assertIn("PSEM02-AGENT-OMEGA-RATE",r["corroborating_evidence_ids"])
  self.assertEqual(r["corroborating_relation_status"],"LITERAL_MATCH_CANDIDATE_ONLY")
 def test_unknown_evidence_is_not_pass(self):
  d=build_parameter_source_evidence_crosswalk()
  self.assertTrue(any(x["status"]=="NO_EXACT_SOURCE_EVIDENCE" for x in d["bindings"]))
  self.assertGreater(validate_parameter_source_evidence_crosswalk()["unknown_count"],0)
 def test_rejects_false_exact_binding(self):
  d=build_parameter_source_evidence_crosswalk()
  r=next(x for x in d["bindings"] if x["status"]=="EXACT_FORMULA_BINDING_PRESENT")
  r["evidence_formula_ids"]=["WRONG.ID"]
  self.assertFalse(validate_parameter_source_evidence_crosswalk(d)["ok"])
if __name__=="__main__":unittest.main()
