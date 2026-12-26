import unittest
from the_i.layer_transition_evidence_audit import build_layer_transition_evidence_audit, validate_layer_transition_evidence_audit

class LayerTransitionEvidenceAuditTests(unittest.TestCase):
 def test_complete_pair_matrix(self):
  d=build_layer_transition_evidence_audit(); v=validate_layer_transition_evidence_audit(d)
  self.assertTrue(v["ok"],v["errors"]); self.assertEqual(d["layer_count"],11)
  self.assertEqual(d["pair_matrix_row_count"],121); self.assertEqual(len(d["pair_matrix"]),121)
 def test_input_candidates_are_not_causal_edges(self):
  d=build_layer_transition_evidence_audit()
  pairs={(x["source_aspect"],x["dependent_aspect"]) for x in d["registry_input_candidates"]}
  for pair in (("PHI","OMEGA"),("PHI","OMEGA2"),("OMEGA","OMEGA2"),("RHO","SIGMA")): self.assertIn(pair,pairs)
  self.assertTrue(all(x["causal_status"]=="NOT_ESTABLISHED" for x in d["registry_input_candidates"]))
  self.assertEqual(d["resolved_causal_edge_count"],0)
 def test_rho_co_definition_is_mutual_not_directed(self):
  rows=build_layer_transition_evidence_audit()["mutual_co_definition_candidates"]
  self.assertEqual(len(rows),8)
  self.assertTrue(all(x["directionality"]=="MUTUAL_RELATIONAL_NOT_DIRECTED_CAUSAL" for x in rows))
 def test_iota_has_ten_prior_aspect_inputs(self):
  x=build_layer_transition_evidence_audit()["iota_integration"]
  self.assertEqual(x["input_count"],10); self.assertNotIn("IOTA",x["input_aspects"])
  self.assertFalse(x["iota_is_input_to_own_integral"])
 def test_evolution_records_do_not_establish_state_transitions(self):
  d=build_layer_transition_evidence_audit()
  self.assertGreater(d["evolution_formula_count"],0); self.assertEqual(d["resolved_state_transition_count"],0)
  self.assertTrue(all(x["state_variable"]=="UNKNOWN" for x in d["layer_rows"]))
 def test_causal_promotion_is_rejected(self):
  d=build_layer_transition_evidence_audit(); d["registry_input_candidates"][0]["causal_status"]="CAUSAL"
  v=validate_layer_transition_evidence_audit(d)
  self.assertFalse(v["ok"]); self.assertIn("INPUT_CANDIDATE_PROMOTED_TO_CAUSAL",v["errors"])
 def test_iota_eleven_input_mutation_is_rejected(self):
  d=build_layer_transition_evidence_audit(); d["iota_integration"]["input_aspects"].append("IOTA"); d["iota_integration"]["input_count"]=11
  v=validate_layer_transition_evidence_audit(d)
  self.assertFalse(v["ok"]); self.assertIn("IOTA_TEN_INPUT_BOUNDARY_MISMATCH",v["errors"])
if __name__=="__main__": unittest.main()
