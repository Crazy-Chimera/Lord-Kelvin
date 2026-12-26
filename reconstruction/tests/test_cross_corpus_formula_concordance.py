import unittest
from the_i.cross_corpus_formula_concordance import build_cross_corpus_formula_concordance,validate_cross_corpus_formula_concordance
class CrossCorpusFormulaConcordanceTests(unittest.TestCase):
 def test_only_exact_literal_match_is_reported(self):
  r=validate_cross_corpus_formula_concordance()
  self.assertTrue(r["ok"],r["diagnostics"])
  self.assertEqual(r["primary_registry_count"],490)
  self.assertEqual(r["supplemental_formula_count"],4)
  self.assertEqual(r["exact_match_pair_count"],1)
  self.assertEqual(r["unmatched_formula_count"],3)
 def test_agent_omega_rate_match_does_not_establish_identity(self):
  d=build_cross_corpus_formula_concordance()
  row=next(x for x in d["formula_records"] if x["source_record_id"]=="AGENT_OMEGA.OMEGA_PROCESS_RATE")
  self.assertEqual(row["candidate_matches"][0]["formula_id"],"OMEGA.RATE")
  self.assertEqual(row["relation_status"],"EXACT_LITERAL_MATCH_CANDIDATE")
  self.assertEqual(row["semantic_identity"],"UNKNOWN")
 def test_unmatched_formula_does_not_mean_no_relationship(self):
  d=build_cross_corpus_formula_concordance()
  rows=[x for x in d["formula_records"] if not x["candidate_matches"]]
  self.assertEqual(len(rows),3)
  self.assertTrue(all(x["relation_status"]=="NO_EXACT_LITERAL_MATCH" for x in rows))
 def test_substrate_assertion_is_not_compared_as_formula(self):
  d=build_cross_corpus_formula_concordance()
  self.assertEqual(len(d["state_assertions"]),1)
  self.assertEqual(d["state_assertions"][0]["classification"],"STATE_ASSERTION_NOT_FORMULA")
  self.assertFalse(d["state_assertions"][0]["compared_to_primary_registry"])
 def test_validator_rejects_identity_promotion(self):
  d=build_cross_corpus_formula_concordance()
  d["formula_records"][0]["semantic_identity"]="SAME_FORMULA"
  self.assertFalse(validate_cross_corpus_formula_concordance(d)["ok"])
 def test_validator_rejects_false_literal_match(self):
  d=build_cross_corpus_formula_concordance()
  d["formula_records"][0]["candidate_matches"]=[{"formula_id":"PHI.DEF"}]
  self.assertFalse(validate_cross_corpus_formula_concordance(d)["ok"])
 def test_validator_rejects_candidate_page_mutation(self):
  d=build_cross_corpus_formula_concordance()
  row=next(x for x in d["formula_records"] if x["candidate_matches"])
  row["candidate_matches"][0]["physical_pdf_page"]=999
  self.assertFalse(validate_cross_corpus_formula_concordance(d)["ok"])
if __name__=="__main__":unittest.main()
