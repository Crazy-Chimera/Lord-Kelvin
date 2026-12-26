import unittest
from the_i.state_space_reconstruction import build_state_space_reconstruction, validate_state_space_reconstruction

class StateSpaceReconstructionTests(unittest.TestCase):
 def test_490_source_rows_without_semantic_promotion(self):
  d=build_state_space_reconstruction(); v=validate_state_space_reconstruction(d)
  self.assertTrue(v["ok"],v["errors"])
  self.assertEqual(d["source_formula_count"],490)
  self.assertEqual(d["reconstructed_formula_count"],490)
  self.assertEqual(d["resolved_state_variable_count"],0)
  self.assertEqual(d["resolved_independent_coordinate_count"],0)
  self.assertEqual(d["resolved_causal_edge_count"],0)
 def test_iota_is_ten_input_meta_aspect(self):
  o=build_state_space_reconstruction()["catalogue_ontology"]
  self.assertEqual(o["named_aspect_count"],11)
  self.assertEqual(o["foundational_input_aspects_before_iota"],10)
  self.assertEqual(len(o["iota_integral_input_glyphs"]),10)
  self.assertEqual(o["iota_role"],"UNIFYING_META_ASPECT_OR_WHOLE")
  self.assertEqual(o["state_vector"],"NOT_INSTANTIATED")
 def test_state_variable_promotion_is_rejected(self):
  d=build_state_space_reconstruction(); d["formula_records"][0]["semantic_state_variable"]=True
  v=validate_state_space_reconstruction(d)
  self.assertFalse(v["ok"])
  self.assertTrue(any(x.startswith("UNSUPPORTED_STATE_VARIABLE_ASSERTION") for x in v["errors"]))
 def test_causality_and_independence_promotion_is_rejected(self):
  d=build_state_space_reconstruction()
  d["formula_records"][0]["causal_status"]="CAUSAL"
  d["formula_records"][1]["independence_status"]="INDEPENDENT"
  v=validate_state_space_reconstruction(d)
  self.assertFalse(v["ok"])
  self.assertTrue(any(x.startswith("UNSUPPORTED_CAUSAL_ASSERTION") for x in v["errors"]))
  self.assertTrue(any(x.startswith("UNSUPPORTED_INDEPENDENCE_ASSERTION") for x in v["errors"]))
 def test_catalogue_and_lifecycle_milestones_remain_distinct(self):
  c=build_state_space_reconstruction()["profile_object_classes"]
  self.assertEqual(c["the_i_eleven_layer_stack"],"SOURCE_LAYER_CATALOGUE")
  for key in ("the_i_v037","the_i_v038","the_i_v039"): self.assertEqual(c[key],"LIFECYCLE_MILESTONE")

if __name__=="__main__": unittest.main()
