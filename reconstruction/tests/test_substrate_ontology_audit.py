import json, tempfile, unittest
from pathlib import Path
from the_i.substrate_ontology_audit_validator import validate_audit, DEFAULT_PATH

class SubstrateOntologyAuditTests(unittest.TestCase):
 def test_source_audit_validates_without_semantic_resolution(self):
  r=validate_audit()
  self.assertTrue(r["ok"],r["errors"])
  self.assertEqual(r["claim_count"],16)
  self.assertEqual(r["layer_catalogue_count"],11)
 def test_iota_cannot_be_promoted_to_eleventh_integral_input(self):
  d=json.loads(DEFAULT_PATH.read_text(encoding="utf-8"))
  d["proposed_model"]["iota_input_count"]=11
  with tempfile.TemporaryDirectory() as td:
   p=Path(td)/"audit.json";p.write_text(json.dumps(d),encoding="utf-8")
   r=validate_audit(p)
  self.assertFalse(r["ok"])
  self.assertIn("IOTA_INPUT_COUNT_MUST_REMAIN_TEN",r["errors"])
 def test_omega_dual_substrate_claim_must_be_retained(self):
  d=json.loads(DEFAULT_PATH.read_text(encoding="utf-8"))
  d["claims"]=[x for x in d["claims"] if x["id"]!="OMEGA.SUBSTRATE_DUAL_VALUE"]
  with tempfile.TemporaryDirectory() as td:
   p=Path(td)/"audit.json";p.write_text(json.dumps(d),encoding="utf-8")
   r=validate_audit(p)
  self.assertFalse(r["ok"])
  self.assertIn("REQUIRED_SOURCE_CLAIM_MISSING",r["errors"])
if __name__=="__main__":unittest.main()
