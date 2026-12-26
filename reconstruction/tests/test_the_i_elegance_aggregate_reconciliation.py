import json, tempfile, unittest
from pathlib import Path
from the_i.the_i_elegance_aggregate_reconciliation_validator import validate_reconciliation, DEFAULT_PATH

class TheIEleganceAggregateReconciliationTests(unittest.TestCase):
 def test_six_representations_remain_separate(self):
  r=validate_reconciliation()
  self.assertTrue(r["ok"],r["errors"])
  self.assertEqual(r["representation_count"],6)
  self.assertEqual(r["finding_count"],6)
 def test_iota_component_is_not_silently_removed(self):
  d=json.loads(DEFAULT_PATH.read_text(encoding="utf-8"))
  row=next(x for x in d["representations"] if x["id"]=="THE_I_ELEVEN_COMPONENT_VECTOR")
  row["members"].remove("E_ΙΩΤΑ")
  with tempfile.TemporaryDirectory() as td:
   p=Path(td)/"audit.json";p.write_text(json.dumps(d),encoding="utf-8")
   r=validate_reconciliation(p)
  self.assertFalse(r["ok"])
  self.assertIn("E_IOTA_DROPPED",r["errors"])
 def test_geometric_mean_cannot_be_marked_resolved_without_contract(self):
  d=json.loads(DEFAULT_PATH.read_text(encoding="utf-8"))
  row=next(x for x in d["representations"] if x["id"]=="THE_I_GEOMETRIC_MEAN")
  row["status"]="VALIDATED"
  with tempfile.TemporaryDirectory() as td:
   p=Path(td)/"audit.json";p.write_text(json.dumps(d),encoding="utf-8")
   r=validate_reconciliation(p)
  self.assertFalse(r["ok"])
  self.assertIn("GEOMETRIC_MEAN_PREMATURELY_RESOLVED",r["errors"])
if __name__=="__main__":unittest.main()
