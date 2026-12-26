import unittest
from the_i.parameter_source_evidence_crosswalk_v052 import build_parameter_source_evidence_crosswalk,validate_parameter_source_evidence_crosswalk
class ParameterSourceEvidenceCrosswalkV052Tests(unittest.TestCase):
 def test_manifest_alias_resolves_rho_source_locator(self):
  d=build_parameter_source_evidence_crosswalk()
  r=next(x for x in d["bindings"] if x["parameter_id"]=="R_rho")
  self.assertTrue(r["source_filename_alias_resolved"])
  self.assertIn("PSEM04-RHO-DEPTH",r["evidence_ids"])
  self.assertEqual(r["status"],"SOURCE_LOCATOR_FORMULA_ID_MISMATCH")
 def test_agent_self_integral_exact_binding_is_not_polluted_by_same_page_formula(self):
  d=build_parameter_source_evidence_crosswalk()
  r=next(x for x in d["bindings"] if x["parameter_id"]=="C_self")
  self.assertEqual(r["status"],"EXACT_FORMULA_BINDING_PRESENT")
  self.assertEqual(r["evidence_formula_ids"],["AGENT_OMEGA.SELF_STATE_INTEGRAL"])
  self.assertNotIn("PSEM02-AGENT-OMEGA-RATE",r["evidence_ids"])
 def test_agent_omega_formula_id_mismatch_remains(self):
  d=build_parameter_source_evidence_crosswalk()
  r=next(x for x in d["bindings"] if x["parameter_id"]=="Omega_process")
  self.assertEqual(r["status"],"SOURCE_LOCATOR_FORMULA_ID_MISMATCH")
  self.assertIn("OMEGA.RATE",r["evidence_formula_ids"])
  self.assertNotIn("AGENT_OMEGA.SELF_STATE_INTEGRAL",r["evidence_formula_ids"])
  self.assertEqual(r["corroborating_evidence_ids"],["PSEM02-AGENT-OMEGA-RATE"])
  self.assertEqual(r["corroborating_formula_ids"],["AGENT_OMEGA.OMEGA_PROCESS_RATE"])
 def test_27_evidence_records_and_all_25_bindings_are_reconciled(self):
  r=validate_parameter_source_evidence_crosswalk()
  self.assertTrue(r["ok"],r["diagnostics"])
  self.assertEqual(r["binding_count"],25)
  self.assertEqual(r["evidence_record_count"],27)
 def test_explicit_alias_only_no_fuzzy_match(self):
  d=build_parameter_source_evidence_crosswalk()
  r=next(x for x in d["bindings"] if x["parameter_id"]=="R_rho")
  self.assertEqual(len(r["accepted_source_filenames"]),2)
  r["accepted_source_filenames"].append("invented-near-match.pdf")
  self.assertFalse(validate_parameter_source_evidence_crosswalk(d)["ok"])
 def test_agent_omega_self_page_has_two_distinct_formula_occurrences(self):
  d=build_parameter_source_evidence_crosswalk()
  r=next(x for x in d["bindings"] if x["parameter_id"]=="C_self")
  self.assertEqual(r["status"],"EXACT_FORMULA_BINDING_PRESENT")
  self.assertEqual(r["evidence_ids"],["PSEM02-AGENT-SELF-INTEGRAL","PSEM03-AGENT-CSELF","PSEM10-AGENT-CSELF"])
  self.assertEqual(r["evidence_formula_ids"],["AGENT_OMEGA.SELF_STATE_INTEGRAL"])
  self.assertNotIn("PSEM02-AGENT-OMEGA-RATE",r["evidence_ids"])
 def test_unresolved_formula_identity_stays_unknown(self):
  r=validate_parameter_source_evidence_crosswalk()
  self.assertGreater(r["unknown_count"],0)
if __name__=="__main__":unittest.main()
