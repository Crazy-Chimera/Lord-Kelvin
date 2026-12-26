"""Physical source-page review of candidate formula aliases (v0.3.82).

This confirms a literal candidate and locator on the cited PDF page. It does not
approve semantic parameter binding, executable use, units, types, or conversions.
"""
from __future__ import annotations
import json
from pathlib import Path
from .equation_registry import EQUATIONS

ROOT=Path(__file__).resolve().parent
BINDINGS=ROOT/"formula_binding_reconciliation_proposal.json"
REVIEWS=ROOT/"candidate_formula_source_page_review_v0.3.82.json"

def _load(path):
 return json.loads(Path(path).read_text(encoding="utf-8"))

def validate_candidate_formula_source_page_review(binding_data=None,review_data=None,equations=None):
 bindings=binding_data if binding_data is not None else _load(BINDINGS)
 reviews=review_data if review_data is not None else _load(REVIEWS)
 eqs=list(EQUATIONS if equations is None else equations)
 eq_by_id={e.equation_id:e for e in eqs}
 candidates={r.get("parameter_key"):r for r in bindings.get("records",[]) if r.get("status")=="CANDIDATE_ALIAS_REQUIRES_REVIEW"}
 rows=reviews.get("records",[])
 errors=[]
 keys=[r.get("parameter_key") for r in rows]
 if len(keys)!=len(set(keys)):errors.append("DUPLICATE_REVIEW_PARAMETER_KEY")
 if set(keys)!=set(candidates):errors.append("CANDIDATE_REVIEW_COVERAGE_MISMATCH")
 if reviews.get("reviewed_candidate_count")!=len(rows):errors.append("REVIEW_COUNT_MISMATCH")
 for row in rows:
  key=row.get("parameter_key"); binding=candidates.get(key,{})
  fid=row.get("candidate_formula_id"); eq=eq_by_id.get(fid)
  if eq is None:errors.append("REVIEW_TARGET_NOT_IN_EQUATION_REGISTRY:"+str(key));continue
  if fid!=binding.get("candidate_formula_id"):errors.append("CANDIDATE_ID_MISMATCH:"+str(key))
  if row.get("source_document")!=binding.get("source_document") or row.get("physical_pdf_page")!=binding.get("physical_pdf_page"):
   errors.append("BINDING_LOCATOR_MISMATCH:"+str(key))
  if eq.source_document!=row.get("source_document") or eq.pdf_page!=row.get("physical_pdf_page"):
   errors.append("EQUATION_LOCATOR_MISMATCH:"+str(key))
  if not row.get("source_excerpt","").strip():errors.append("MISSING_SOURCE_EXCERPT:"+str(key))
  if row.get("review_basis")!="DIRECT_PHYSICAL_PDF_PAGE_TEXT_INSPECTION":
   errors.append("UNSUPPORTED_REVIEW_BASIS:"+str(key))
  if row.get("review_status")!="SOURCE_LOCATOR_REVIEWED_BINDING_UNAPPROVED":
   errors.append("UNSUPPORTED_REVIEW_STATUS:"+str(key))
  if row.get("semantic_binding_approved") is not False:
   errors.append("SOURCE_REVIEW_MUST_NOT_APPROVE_BINDING:"+str(key))
  if binding.get("approved") is True:
   errors.append("BINDING_PROPOSAL_ALREADY_APPROVED:"+str(key))
 return {
  "validator":"agent-omega-candidate-formula-source-page-review/0.3.82",
  "ok":not errors,"error_count":len(errors),"errors":errors,
  "candidate_alias_count":len(candidates),"reviewed_candidate_count":len(rows),
  "source_locator_matches":sum(1 for r in rows if r.get("candidate_formula_id") in eq_by_id and
    eq_by_id[r["candidate_formula_id"]].source_document==r.get("source_document") and
    eq_by_id[r["candidate_formula_id"]].pdf_page==r.get("physical_pdf_page")),
  "semantic_bindings_approved":sum(1 for r in rows if r.get("semantic_binding_approved") is True),
  "status":"SOURCE_PAGE_AND_LOCATOR_REVIEW_ONLY",
  "limitations":["A page match is not proof that the parameter and formula have the same semantic role.",
   "Source snippets are documentary excerpts, not normalized formula rewrites.",
   "No units, types, calibration, domains, codomains, admissibility or runtime behavior are inferred."]
 }
if __name__=="__main__":
 print(json.dumps(validate_candidate_formula_source_page_review(),ensure_ascii=False,indent=2))
 raise SystemExit(0 if validate_candidate_formula_source_page_review()["ok"] else 1)
