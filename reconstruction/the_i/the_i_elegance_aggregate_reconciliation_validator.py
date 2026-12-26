"""Conservative validator for THE I elegance aggregate reconciliation v0.3.75."""
from __future__ import annotations
import json
from pathlib import Path
DEFAULT_PATH=Path(__file__).with_name("the_i_elegance_aggregate_reconciliation_v0.3.75.json")
REQUIRED={"CATALOGUE_11","IOTA_INTEGRAL_10","THE_I_ELEVEN_COMPONENT_VECTOR","THE_I_GEOMETRIC_MEAN","THE_I_PATH_ELEGANCE","THE_I_OBJECTIVE"}
def validate_reconciliation(path=DEFAULT_PATH):
 d=json.loads(Path(path).read_text(encoding="utf-8"));errors=[]
 rows=d.get("representations",[]);ids=[r.get("id") for r in rows]
 if len(ids)!=len(set(ids)):errors.append("DUPLICATE_REPRESENTATION_ID")
 if set(ids)!=REQUIRED:errors.append("REPRESENTATION_SET_MISMATCH")
 by={r.get("id"):r for r in rows}
 if by.get("IOTA_INTEGRAL_10",{}).get("input_count")!=10:errors.append("IOTA_INPUT_COUNT_CHANGED")
 if by.get("THE_I_ELEVEN_COMPONENT_VECTOR",{}).get("count")!=11:errors.append("HISTORICAL_VECTOR_COUNT_CHANGED")
 if "E_ΙΩΤΑ" not in by.get("THE_I_ELEVEN_COMPONENT_VECTOR",{}).get("members",[]):errors.append("E_IOTA_DROPPED")
 if by.get("THE_I_GEOMETRIC_MEAN",{}).get("status","").find("UNRESOLVED")<0:errors.append("GEOMETRIC_MEAN_PREMATURELY_RESOLVED")
 if by.get("THE_I_PATH_ELEGANCE",{}).get("expression")!="E[γ] = ∫_γ (C/K) ds":errors.append("PATH_ELEGANCE_EXPRESSION_CHANGED")
 if by.get("THE_I_OBJECTIVE",{}).get("expression")!="J_I[γ] = L[γ] · (1/D[γ]) · E_total[γ]":errors.append("OBJECTIVE_EXPRESSION_CHANGED")
 findings={x.get("id") for x in d.get("findings",[])}
 if findings!={"EA-01","EA-02","EA-03","EA-04","EA-05","EA-06"}:errors.append("FINDING_SET_MISMATCH")
 policy=" ".join(d.get("required_policy",[])).casefold()
 for term in ("do not assert eleven independent components","do not silently expand or collapse","potentially dependent"):
  if term not in policy:errors.append("REQUIRED_POLICY_MISSING:"+term)
 return {"ok":not errors,"error_count":len(errors),"errors":errors,"representation_count":len(rows),"finding_count":len(findings),"status":d.get("status")}
if __name__=="__main__":
 r=validate_reconciliation();print(json.dumps(r,ensure_ascii=False,indent=2));raise SystemExit(0 if r["ok"] else 1)
