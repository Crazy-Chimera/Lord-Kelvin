import unittest
from the_i.supplemental_source_corpus_registry import validate_supplemental_source_corpus
class SupplementalSourceCorpusTests(unittest.TestCase):
 def test_three_separate_corpora_and_five_records(self):
  r=validate_supplemental_source_corpus()
  self.assertTrue(r["ok"],r["diagnostics"])
  self.assertEqual((r["corpus_count"],r["record_count"],r["formula_record_count"],r["state_assertion_count"]),(3,5,4,1))
 def test_primary_490_registry_is_not_expanded(self):
  import json
  from the_i.supplemental_source_corpus_registry import BASE
  d=json.loads(BASE.read_text());self.assertEqual(d["primary_layer_equation_registry_count"],490)
  self.assertTrue(all(not x["primary_layer_registry_member"] for x in d["records"]))
 def test_cross_corpus_literal_match_does_not_establish_identity(self):
  import json
  from the_i.supplemental_source_corpus_registry import BASE
  d=json.loads(BASE.read_text())
  rel=d["records"][1]["related_records"][0];self.assertFalse(rel["identity_established"])
  rel["identity_established"]=True
  self.assertFalse(validate_supplemental_source_corpus(d)["ok"])
 def test_state_assertion_not_promoted_to_formula(self):
  import json
  from the_i.supplemental_source_corpus_registry import BASE
  d=json.loads(BASE.read_text());d["records"][-1]["record_kind"]="FORMULA"
  d["formula_record_count"]=5;d["state_assertion_count"]=0
  self.assertFalse(validate_supplemental_source_corpus(d)["ok"])
 def test_invalid_page_rejected(self):
  import json
  from the_i.supplemental_source_corpus_registry import BASE
  d=json.loads(BASE.read_text());d["records"][0]["physical_pdf_pages"]=[0]
  self.assertFalse(validate_supplemental_source_corpus(d)["ok"])
if __name__=="__main__":unittest.main()
