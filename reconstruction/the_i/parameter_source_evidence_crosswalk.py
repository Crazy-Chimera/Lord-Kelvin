"""Conservative parameter-to-source evidence binding crosswalk validator v0.3.51."""
from __future__ import annotations
import argparse,json
from pathlib import Path
BASE=Path(__file__).with_name("parameter_source_evidence_crosswalk_v0.3.51.json")
def build_parameter_source_evidence_crosswalk():
 return json.loads(BASE.read_text(encoding="utf-8"))
def validate_parameter_source_evidence_crosswalk(data=None):
 x=data if data is not None else build_parameter_source_evidence_crosswalk()
 rows=x.get("bindings",[]);errors=[];unknown=[]
 if x.get("binding_count")!=len(rows):errors.append({"code":"BINDING_COUNT_MISMATCH"})
 if x.get("parameter_registry_record_count")!=len(rows):errors.append({"code":"PARAMETER_REGISTRY_COVERAGE_MISMATCH"})
 ids=[(r.get("profile_id"),r.get("namespace"),r.get("parameter_id")) for r in rows]
 if len(ids)!=len(set(ids)):errors.append({"code":"DUPLICATE_PARAMETER_BINDING"})
 allowed={"NO_EXACT_SOURCE_EVIDENCE","SOURCE_LOCATED_FORMULA_UNBOUND","SOURCE_LOCATOR_FORMULA_ID_MISMATCH","EXACT_FORMULA_BINDING_PRESENT","MIXED_FORMULA_BINDINGS"}
 counts={}
 for i,r in enumerate(rows):
  status=r.get("status");counts[status]=counts.get(status,0)+1
  if status not in allowed:errors.append({"code":"UNSUPPORTED_BINDING_STATUS","index":i})
  formulas=r.get("evidence_formula_ids",[])
  if status=="EXACT_FORMULA_BINDING_PRESENT" and (r.get("formula_id") not in formulas or any(f!=r.get("formula_id") for f in formulas)):errors.append({"code":"FALSE_EXACT_FORMULA_BINDING","index":i})
  if status=="SOURCE_LOCATOR_FORMULA_ID_MISMATCH" and (not formulas or r.get("formula_id") in formulas):errors.append({"code":"FALSE_FORMULA_MISMATCH","index":i})
  if status=="SOURCE_LOCATED_FORMULA_UNBOUND" and (not r.get("evidence_ids") or formulas):errors.append({"code":"FALSE_UNBOUND_STATUS","index":i})
  if status=="NO_EXACT_SOURCE_EVIDENCE" and r.get("evidence_ids"):errors.append({"code":"FALSE_MISSING_EVIDENCE_STATUS","index":i})
  if status in {"NO_EXACT_SOURCE_EVIDENCE","SOURCE_LOCATED_FORMULA_UNBOUND","SOURCE_LOCATOR_FORMULA_ID_MISMATCH","MIXED_FORMULA_BINDINGS"}:unknown.append({"code":"PARAMETER_SOURCE_BINDING_NOT_RESOLVED","index":i,"status":status})
 if x.get("status")!="BINDING_RECONCILIATION_ONLY":errors.append({"code":"FALSE_RESOLUTION_STATE"})
 if x.get("status_counts")!=counts:errors.append({"code":"STATUS_COUNT_MISMATCH"})
 return {"validator":"agent-omega.parameter-source-evidence-crosswalk-validation/0.3.51","ok":not errors,"error_count":len(errors),"unknown_count":len(unknown),"binding_count":len(rows),"status_counts":counts,"diagnostics":errors+unknown,"limitations":["Exact text matching does not establish semantic identity or mathematical correctness.","Curated chat/audit summaries may not provide complete source-level locators."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.add_argument("--summary",action="store_true");a=p.parse_args()
 r=validate_parameter_source_evidence_crosswalk()
 print(json.dumps({k:v for k,v in r.items() if k!="diagnostics"} if a.summary else r,ensure_ascii=False,indent=2))
 raise SystemExit(0 if r["ok"] else 1)
if __name__=="__main__":main()
