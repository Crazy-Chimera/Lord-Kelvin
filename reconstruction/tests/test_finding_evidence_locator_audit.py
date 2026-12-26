import unittest
from the_i.finding_evidence_locator_audit import build_finding_evidence_locator_audit,validate_finding_evidence_locator_audit
class FindingEvidenceLocatorTests(unittest.TestCase):
 def test_every_discrepancy_finding_has_evidence(self):
  r=validate_finding_evidence_locator_audit()
  self.assertTrue(r["ok"],r["diagnostics"])
  self.assertEqual(r["finding_count"],10)
  self.assertEqual(r["findings_with_evidence_count"],10)
 def test_pdf_pages_and_fingerprints_are_located(self):
  r=validate_finding_evidence_locator_audit()
  self.assertEqual(r["primary_pdf_evidence_count"],28)
  self.assertEqual(r["error_count"],0)
 def test_chat_and_audit_summaries_are_not_primary_pdf_quotes(self):
  d=build_finding_evidence_locator_audit()
  rows=[r for r in d["records"] if r["source_kind"]!="PRIMARY_PDF"]
  self.assertEqual(len(rows),5)
  self.assertTrue(all(r["excerpt_kind"]=="SUMMARY_OR_HISTORICAL_EXCERPT" for r in rows))
 def test_rejects_out_of_range_page(self):
  d=build_finding_evidence_locator_audit()
  row=next(r for r in d["records"] if r["source_kind"]=="PRIMARY_PDF")
  row["physical_pdf_page"]=999
  self.assertFalse(validate_finding_evidence_locator_audit(d)["ok"])
 def test_rejects_changed_pdf_fingerprint(self):
  d=build_finding_evidence_locator_audit()
  row=next(r for r in d["records"] if r["source_kind"]=="PRIMARY_PDF")
  row["pdf_sha256"]="0"*64
  self.assertFalse(validate_finding_evidence_locator_audit(d)["ok"])
 def test_rejects_unknown_internal_formula_id(self):
  d=build_finding_evidence_locator_audit()
  row=next(r for r in d["records"] if r["formula_registry_status"]=="INTERNAL_FORMULA_REGISTRY")
  row["formula_id"]="MADE_UP.ID"
  self.assertFalse(validate_finding_evidence_locator_audit(d)["ok"])
 def test_rejects_unknown_external_formula_id(self):
  d=build_finding_evidence_locator_audit()
  row=next(r for r in d["records"] if r["formula_registry_status"]=="EXTERNAL_CORPUS_FORMULA")
  row["formula_id"]="UNKNOWN.EXTERNAL"
  self.assertFalse(validate_finding_evidence_locator_audit(d)["ok"])
 def test_rejects_orphan_finding(self):
  d=build_finding_evidence_locator_audit()
  d["records"][0]["finding_id"]="PSEM-404"
  self.assertFalse(validate_finding_evidence_locator_audit(d)["ok"])
if __name__=="__main__":unittest.main()
