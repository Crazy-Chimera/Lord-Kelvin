"""Parameter semantic discrepancy register v0.3.48."""
from __future__ import annotations
import argparse,json
from pathlib import Path
from .parameter_provenance_audit import _key
BASE=Path(__file__).with_name("parameter_semantic_discrepancy_register_v0.3.48.json")
PARAMS=Path(__file__).with_name("profile_parameter_registry_proposal.json")
ALLOWED={"SOURCE_SEMANTIC_TENSION","FORMULA_ID_SOURCE_LOCATOR_MISMATCH","GLYPH_NAMESPACE_COLLISION","R_SYMBOL_SCOPE_COLLISION","E_SYMBOL_SCOPE_COLLISION","TARGET_VS_SOURCE_VALUE","CROSS_PROFILE_SAME_GLYPH","ALPHA_GLYPH_AND_FUNCTION_COLLISION","HISTORICAL_OBJECTIVE_CONTRACT_GAP","EXTERNAL_CORPUS_BOUNDARY"}
def validate_parameter_semantic_discrepancies(data=None):
 x=data if data is not None else json.loads(BASE.read_text(encoding="utf-8"))
 params={_key(r) for r in json.loads(PARAMS.read_text(encoding="utf-8"))["records"]}
 rows=x.get("findings",[]);errors=[];unknown=[];covered=[]
 ids=[r.get("finding_id") for r in rows]
 if len(ids)!=len(set(ids)):errors.append({"code":"DUPLICATE_FINDING_ID"})
 for i,r in enumerate(rows):
  loc=f"findings[{i}]";covered.extend(r.get("parameter_keys",[]))
  if r.get("type") not in ALLOWED:errors.append({"code":"UNSUPPORTED_FINDING_TYPE","location":loc})
  if r.get("status")!="UNRESOLVED_NO_REPAIR":errors.append({"code":"FINDING_PREMATURELY_RESOLVED","location":loc})
  if not r.get("evidence") or not r.get("unresolved_questions"):errors.append({"code":"FINDING_EVIDENCE_OR_QUESTIONS_MISSING","location":loc})
  if not r.get("summary"):errors.append({"code":"FINDING_SUMMARY_MISSING","location":loc})
  unknown.append({"code":"SEMANTIC_DISCREPANCY_REQUIRES_REVIEW","location":loc})
 if set(covered)!=params:errors.append({"code":"PARAMETER_COVERAGE_INCOMPLETE_OR_FOREIGN","missing":sorted(params-set(covered)),"foreign":sorted(set(covered)-params)})
 if len(covered)!=len(set(covered)):errors.append({"code":"PARAMETER_COVERAGE_DUPLICATED"})
 if x.get("finding_count")!=len(rows):errors.append({"code":"FINDING_COUNT_MISMATCH"})
 if x.get("status")!="AUDIT_FINDINGS_ONLY":errors.append({"code":"FALSE_RESOLUTION_STATE"})
 return {"validator":"agent-omega.parameter-semantic-discrepancy-validation/0.3.48","ok":not errors,
  "error_count":len(errors),"unknown_count":len(unknown),"finding_count":len(rows),
  "parameter_coverage_count":len(covered),"diagnostics":errors+unknown,
  "limitations":["Findings identify review obligations, not proven mathematical contradictions.","No semantic or profile resolution is performed."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.parse_args()
 r=validate_parameter_semantic_discrepancies();print(json.dumps(r,ensure_ascii=False,indent=2));raise SystemExit(0 if r["ok"] else 1)
if __name__=="__main__":main()
