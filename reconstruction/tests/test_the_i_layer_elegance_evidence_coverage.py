import json, tempfile, unittest
from pathlib import Path
from the_i.the_i_layer_elegance_evidence_coverage_validator import validate_coverage, DEFAULT_PATH

class TheILayerEleganceCoverageTests(unittest.TestCase):
 def test_eleven_components_are_catalogued_without_invented_formulas(self):
  r=validate_coverage()
  self.assertTrue(r["ok"],r["errors"])
  self.assertEqual(r["component_count"],11)
  self.assertEqual(r["finding_count"],6)
 def test_layer_evolution_function_cannot_be_substituted_for_missing_elegance_formula(self):
  d=json.loads(DEFAULT_PATH.read_text(encoding="utf-8"))
  row=next(x for x in d["components"] if x["component"]=="E_GAMMA")
  row["binding_status"]="SOURCE_CONFIRMED_E_GAMMA_IS_C"
  with tempfile.TemporaryDirectory() as td:
   p=Path(td)/"coverage.json";p.write_text(json.dumps(d),encoding="utf-8")
   r=validate_coverage(p)
  self.assertFalse(r["ok"])
  self.assertTrue(any("UNSUPPORTED_COMPONENT_BINDING:E_GAMMA"==e for e in r["errors"]))
 def test_phi_formula_not_overbound_to_subscripted_vector_item(self):
  d=json.loads(DEFAULT_PATH.read_text(encoding="utf-8"))
  row=next(x for x in d["components"] if x["component"]=="E_PHI")
  row["binding_status"]="EXPLICIT_E_PHI_FORMULA"
  with tempfile.TemporaryDirectory() as td:
   p=Path(td)/"coverage.json";p.write_text(json.dumps(d),encoding="utf-8")
   r=validate_coverage(p)
  self.assertFalse(r["ok"])
  self.assertIn("PHI_E_BINDING_OVERCLAIMED_OR_LOST",r["errors"])
if __name__=="__main__":unittest.main()
