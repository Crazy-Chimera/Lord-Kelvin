"""Validate proposal-only cross-corpus formula binding aliases v0.3.46."""
from __future__ import annotations
import argparse,json
from pathlib import Path
from .equation_registry import EQUATIONS
from .parameter_provenance_audit import _key
BASE=Path(__file__).with_name("formula_binding_reconciliation_proposal.json")
PARAMS=Path(__file__).with_name("profile_parameter_registry_proposal.json")
ALLOWED={"CANDIDATE_ALIAS_REQUIRES_REVIEW","UNRESOLVED_EXTERNAL_CORPUS","UNRESOLVED_HISTORICAL_CHAT_CONTRACT","UNRESOLVED_DESIGN_TARGET_ARTIFACT","UNRESOLVED_SOURCE_FORMULA_NOT_IN_REGISTRY"}
def validate_binding_proposal(data=None):
 x=data if data is not None else json.loads(BASE.read_text(encoding="utf-8"))
 params=json.loads(PARAMS.read_text(encoding="utf-8"))["records"]
 expected={_key(r) for r in params};rows=x.get("records",[]);errors=[];unknown=[]
 ids=[r.get("parameter_key") for r in rows]
 if len(ids)!=len(set(ids)):errors.append({"code":"DUPLICATE_PARAMETER_KEY"})
 if set(ids)!=expected:errors.append({"code":"PARAMETER_COVERAGE_MISMATCH"})
 eqs={e.equation_id:e for e in EQUATIONS}
 for i,r in enumerate(rows):
  loc=f"records[{i}]";status=r.get("status");fid=r.get("candidate_formula_id")
  if status not in ALLOWED:errors.append({"code":"UNSUPPORTED_BINDING_STATUS","location":loc})
  if r.get("approved") is not False:errors.append({"code":"ALIAS_MUST_NOT_BE_APPROVED","location":loc})
  if status=="CANDIDATE_ALIAS_REQUIRES_REVIEW":
   eq=eqs.get(fid)
   if not eq:errors.append({"code":"CANDIDATE_TARGET_NOT_IN_REGISTRY","location":loc})
   elif eq.source_document!=r.get("source_document") or eq.pdf_page!=r.get("physical_pdf_page"):
    errors.append({"code":"SOURCE_LOCATOR_MISMATCH","location":loc})
  elif fid is not None:errors.append({"code":"UNRESOLVED_ROW_HAS_FORMULA_TARGET","location":loc})
  unknown.append({"code":"BINDING_REQUIRES_REVIEW","location":loc,"status":status})
 if x.get("status")!="REVIEW_PROPOSAL_ONLY":errors.append({"code":"FALSE_APPROVAL_STATE"})
 return {"validator":"agent-omega-formula-binding-proposal-validation/0.3.46","ok":not errors,
  "error_count":len(errors),"unknown_count":len(unknown),"parameter_count":len(rows),
  "candidate_alias_count":sum(r.get("status")=="CANDIDATE_ALIAS_REQUIRES_REVIEW" for r in rows),
  "unresolved_count":sum(r.get("status")!="CANDIDATE_ALIAS_REQUIRES_REVIEW" for r in rows),
  "diagnostics":errors+unknown,"limitations":["Candidate aliases are not approved bindings.","UNKNOWN is not PASS."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.parse_args()
 result=validate_binding_proposal();print(json.dumps(result,ensure_ascii=False,indent=2));raise SystemExit(0 if result["ok"] else 1)
if __name__=="__main__":main()
