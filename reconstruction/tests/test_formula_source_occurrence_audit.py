import unittest
from the_i.formula_source_occurrence_audit import validate_formula_source_occurrence_audit
class FormulaSourceOccurrenceAuditTests(unittest.TestCase):
 def test_eleven_same_page_duplicate_candidates(self):
  r=validate_formula_source_occurrence_audit()
  self.assertTrue(r["ok"],r["diagnostics"])
  self.assertEqual((r["candidate_cluster_count"],r["registry_record_count"],r["source_literal_occurrence_count"]),(11,22,11))
 def test_rho_appendix_page_has_ten_candidate_clusters(self):
  import json
  from the_i.formula_source_occurrence_audit import BASE
  d=json.loads(BASE.read_text())
  rho=[x for x in d["records"] if x["source_document"].startswith("9. P") and x["physical_pdf_page"]==22]
  self.assertEqual(len(rho),10)
  self.assertTrue(all(x["source_page_occurrence_count"]==1 for x in rho))
 def test_phi_omega2_depth_pair_is_same_section(self):
  import json
  from the_i.formula_source_occurrence_audit import BASE
  d=json.loads(BASE.read_text())
  x=next(x for x in d["records"] if x["cluster_id"]=="PHI-OMEGA2-P19-DEPTH")
  self.assertEqual(x["source_sections"],["§5.1.3"])
  self.assertEqual(x["source_page_occurrence_count"],1)
 def test_validator_rejects_claim_of_two_page_occurrences(self):
  import json
  from the_i.formula_source_occurrence_audit import BASE
  d=json.loads(BASE.read_text());d["records"][0]["source_page_occurrence_count"]=2
  self.assertFalse(validate_formula_source_occurrence_audit(d)["ok"])
 def test_validator_rejects_merged_registry_records(self):
  import json
  from the_i.formula_source_occurrence_audit import BASE
  d=json.loads(BASE.read_text());d["records"][0]["registry_record_count"]=1
  self.assertFalse(validate_formula_source_occurrence_audit(d)["ok"])
if __name__=="__main__":unittest.main()
