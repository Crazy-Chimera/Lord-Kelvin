import json, tempfile, unittest
from pathlib import Path
from the_i.depth_basis_profile_scope_reconciliation_validator import validate_reconciliation, DEFAULT_PATH

class DepthBasisProfileScopeTests(unittest.TestCase):
 def test_nine_log_ratios_and_historical_three_basis_profile(self):
  r=validate_reconciliation()
  self.assertTrue(r["ok"],r["errors"])
  self.assertEqual(r["aspect_count"],11)
  self.assertEqual(r["log_ratio_count"],9)
 def test_iota_log_ratio_cannot_be_omitted_from_source_count(self):
  d=json.loads(DEFAULT_PATH.read_text(encoding="utf-8"))
  d["depth_map"]=[x for x in d["depth_map"] if x["layer"]!="ΙΩΤΑ"]
  with tempfile.TemporaryDirectory() as td:
   p=Path(td)/"audit.json";p.write_text(json.dumps(d),encoding="utf-8")
   r=validate_reconciliation(p)
  self.assertFalse(r["ok"])
  self.assertIn("ELEVEN_ASPECT_SET_MISMATCH",r["errors"])
  self.assertIn("LOCAL_BACKGROUND_RATIO_SET_MISMATCH",r["errors"])
 def test_iota_formula_must_match_canonical_layer_registry(self):
  d=json.loads(DEFAULT_PATH.read_text(encoding="utf-8"))
  row=next(x for x in d["depth_map"] if x["layer"]=="ΙΩΤΑ")
  row["expression"]="R=log₂(Σ_local/Σ_background)"
  with tempfile.TemporaryDirectory() as td:
   p=Path(td)/"audit.json";p.write_text(json.dumps(d),encoding="utf-8")
   r=validate_reconciliation(p)
  self.assertFalse(r["ok"])
  self.assertIn("LAYER_REGISTRY_DEPTH_FORMULA_MISMATCH:ΙΩΤΑ",r["errors"])
 def test_no_averaging_or_imputation_rule_is_mandatory(self):
  d=json.loads(DEFAULT_PATH.read_text(encoding="utf-8"))
  d["historical_the_i_boundary"]["prohibitions"].remove("No averaging of Θ/Ρ/Σ")
  with tempfile.TemporaryDirectory() as td:
   p=Path(td)/"audit.json";p.write_text(json.dumps(d),encoding="utf-8")
   r=validate_reconciliation(p)
  self.assertFalse(r["ok"])
  self.assertIn("HISTORICAL_EVIDENCE_DISCIPLINE_CHANGED",r["errors"])
 def test_discovered_candidates_cannot_expand_historical_v037_scope(self):
  d=json.loads(DEFAULT_PATH.read_text(encoding="utf-8"))
  d["historical_the_i_boundary"]["separate_diagnostic_bases"].append("ΙΩΤΑ")
  with tempfile.TemporaryDirectory() as td:
   p=Path(td)/"audit.json";p.write_text(json.dumps(d),encoding="utf-8")
   r=validate_reconciliation(p)
  self.assertFalse(r["ok"])
  self.assertIn("V037_DIAGNOSTIC_BASES_CHANGED",r["errors"])
if __name__=="__main__":unittest.main()
