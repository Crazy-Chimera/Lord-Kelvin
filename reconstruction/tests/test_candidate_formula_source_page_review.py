import json,tempfile,unittest
from pathlib import Path
from the_i.candidate_formula_source_page_review_validator import (
 BINDINGS,REVIEWS,validate_candidate_formula_source_page_review
)

class CandidateFormulaSourcePageReviewTests(unittest.TestCase):
 def _inputs(self):
  return (json.loads(BINDINGS.read_text(encoding="utf-8")),
          json.loads(REVIEWS.read_text(encoding="utf-8")))
 def _run(self,mutate=None):
  b,r=self._inputs()
  if mutate:mutate(b,r)
  return validate_candidate_formula_source_page_review(b,r)
 def test_all_candidate_aliases_have_exact_source_page_reviews(self):
  result=validate_candidate_formula_source_page_review()
  self.assertTrue(result["ok"],result["errors"])
  self.assertEqual(result["candidate_alias_count"],14)
  self.assertEqual(result["reviewed_candidate_count"],14)
  self.assertEqual(result["source_locator_matches"],14)
  self.assertEqual(result["semantic_bindings_approved"],0)
 def test_review_cannot_change_candidate_formula_id(self):
  def change(b,r):r["records"][0]["candidate_formula_id"]="OMEGA.RATE"
  result=self._run(change)
  self.assertFalse(result["ok"])
  self.assertIn("CANDIDATE_ID_MISMATCH:"+self._inputs()[1]["records"][0]["parameter_key"],result["errors"])
 def test_review_page_must_match_source_equation_page(self):
  def change(b,r):r["records"][0]["physical_pdf_page"]=999
  result=self._run(change)
  self.assertFalse(result["ok"])
  self.assertTrue(any(x.startswith("EQUATION_LOCATOR_MISMATCH:") for x in result["errors"]))
 def test_review_must_not_approve_semantic_binding(self):
  def change(b,r):r["records"][0]["semantic_binding_approved"]=True
  result=self._run(change)
  self.assertFalse(result["ok"])
  self.assertTrue(any(x.startswith("SOURCE_REVIEW_MUST_NOT_APPROVE_BINDING:") for x in result["errors"]))
 def test_every_candidate_alias_requires_review_record(self):
  def change(b,r):r["records"].pop()
  result=self._run(change)
  self.assertFalse(result["ok"])
  self.assertIn("CANDIDATE_REVIEW_COVERAGE_MISMATCH",result["errors"])
 def test_empty_excerpt_is_rejected(self):
  def change(b,r):r["records"][0]["source_excerpt"]=""
  result=self._run(change)
  self.assertFalse(result["ok"])
  self.assertTrue(any(x.startswith("MISSING_SOURCE_EXCERPT:") for x in result["errors"]))
if __name__=="__main__":unittest.main()
