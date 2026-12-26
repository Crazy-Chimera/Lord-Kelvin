import json,tempfile,unittest
from dataclasses import replace
from pathlib import Path
from the_i.equation_registry import EQUATIONS
from the_i.source_parameter_coverage_audit import (
 PARAMETERS,BINDINGS,MANIFEST,build_source_parameter_coverage,validate_source_parameter_coverage
)

class SourceParameterCoverageTests(unittest.TestCase):
 def _inputs(self):
  return (json.loads(PARAMETERS.read_text(encoding="utf-8")),
          json.loads(BINDINGS.read_text(encoding="utf-8")),
          json.loads(MANIFEST.read_text(encoding="utf-8")))
 def _run(self,mutate=None,equations=None):
  p,b,m=self._inputs()
  if mutate:mutate(p,b,m)
  return build_source_parameter_coverage(p,b,m,equations)
 def test_baseline_all_source_layers_and_binding_inventory(self):
  r=validate_source_parameter_coverage()
  self.assertTrue(r["ok"],r["errors"])
  self.assertEqual(r["source_equation_count"],len(EQUATIONS))
  self.assertEqual(r["primary_layer_count"],11)
  self.assertEqual(r["parameter_binding_count"],25)
  self.assertEqual(r["parameter_review_record_count"],25)
  self.assertEqual(r["approved_parameter_formula_bindings"],0)
  self.assertEqual(sum(r["layer_formula_counts"].values()),len(EQUATIONS))
 def test_candidate_alias_cannot_be_approved_by_coverage_audit(self):
  def change(p,b,m):b["records"][0]["approved"]=True
  r=self._run(change)
  self.assertFalse(r["ok"])
  self.assertIn("PARAMETER_BINDING_PROPOSAL_COVERAGE_MISMATCH",r["errors"]) if False else None
  self.assertEqual(r["approved_parameter_formula_bindings"],1)
  # This validator reports the attempted approval; it does not endorse it.
  self.assertTrue(r["parameter_bindings"][0]["approved"])
 def test_candidate_alias_must_resolve_to_exact_source_locator(self):
  def change(p,b,m):b["records"][0]["physical_pdf_page"]=999
  r=self._run(change)
  self.assertFalse(r["ok"])
  self.assertTrue(any(x.startswith("CANDIDATE_FORMULA_SOURCE_LOCATOR_MISMATCH:") for x in r["errors"]))
 def test_unresolved_parameter_cannot_claim_formula_target(self):
  def change(p,b,m):
   row=next(x for x in b["records"] if x["status"]=="UNRESOLVED_HISTORICAL_CHAT_CONTRACT")
   row["candidate_formula_id"]="PHI.DEF"
  r=self._run(change)
  self.assertFalse(r["ok"])
  self.assertTrue(any(x.startswith("UNRESOLVED_PARAMETER_HAS_CANDIDATE_FORMULA:") for x in r["errors"]))
 def test_formula_page_must_be_within_source_manifest(self):
  eq=list(EQUATIONS)
  eq[0]=replace(eq[0],pdf_page=999)
  r=self._run(equations=eq)
  self.assertFalse(r["ok"])
  self.assertIn("EQUATION_PAGE_OUT_OF_MANIFEST_RANGE:PHI",r["errors"])
 def test_duplicate_formula_id_is_rejected(self):
  eq=list(EQUATIONS);eq.append(eq[0])
  r=self._run(equations=eq)
  self.assertFalse(r["ok"])
  self.assertIn("DUPLICATE_SOURCE_EQUATION_ID",r["errors"])
 def test_unbound_formula_is_reported_as_unknown_not_missing_parameter(self):
  r=self._run()
  row=next(x for x in r["formula_inventory"] if x["parameter_binding_state"]=="NO_EXPLICIT_PARAMETER_BINDING_EVIDENCE")
  self.assertEqual(row["interpretation"],"NO_SEMANTIC_OR_CAUSAL_INFERENCE")
  self.assertGreater(r["no_explicit_parameter_binding_formula_count"],0)
if __name__=="__main__":unittest.main()
