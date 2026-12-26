import json, tempfile, unittest
from pathlib import Path
from the_i.profile_source_claim_audit_validator import validate_audit, DEFAULT_PATH

class ProfileSourceClaimAuditTests(unittest.TestCase):
 def test_source_claim_audit_is_structurally_valid(self):
  result=validate_audit()
  self.assertTrue(result["ok"],result["errors"])
  self.assertEqual(result["claim_count"],9)
  self.assertEqual(result["finding_count"],5)
 def test_gamma_source_tension_cannot_be_collapsed(self):
  data=json.loads(DEFAULT_PATH.read_text(encoding="utf-8"))
  row=next(x for x in data["claims"] if x["id"]=="GAMMA.GLOSSARY.SUBSTRATE.C_ZERO")
  row["status"]="SOURCE_CONFIRMED"
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/"audit.json";p.write_text(json.dumps(data),encoding="utf-8")
   result=validate_audit(p)
  self.assertFalse(result["ok"])
  self.assertIn("GAMMA_GLOSSARY_AMBIGUITY_NOT_PRESERVED",result["errors"])
 def test_duplicate_claim_id_is_rejected(self):
  data=json.loads(DEFAULT_PATH.read_text(encoding="utf-8"))
  data["claims"].append(dict(data["claims"][0]))
  with tempfile.TemporaryDirectory() as d:
   p=Path(d)/"audit.json";p.write_text(json.dumps(data),encoding="utf-8")
   result=validate_audit(p)
  self.assertFalse(result["ok"])
  self.assertIn("DUPLICATE_CLAIM_ID",result["errors"])
if __name__=="__main__":unittest.main()
