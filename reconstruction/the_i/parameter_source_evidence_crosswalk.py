"""Conservative parameter-to-source evidence binding crosswalk validator v0.3.52."""
from __future__ import annotations
import argparse,json
from pathlib import Path
BASE=Path(__file__).with_name("parameter_source_evidence_crosswalk_v0.3.51.json")
EVIDENCE=Path(__file__).with_name("finding_evidence_locator_audit_v0.3.49.json")
MANIFEST=Path(__file__).with_name("source_document_manifest_v0.3.50.json")
def build_parameter_source_evidence_crosswalk():
 return json.loads(BASE.read_text(encoding="utf-8"))
def validate_parameter_source_evidence_crosswalk(data=None):
 x=data if data is not None else build_parameter_source_evidence_crosswalk()
 rows=x.get("bindings",[]);errors=[];unknown=[]
 if x.get("binding_count")!=len(rows):errors.append({"code":"BINDING_COUNT_MISMATCH"})
 if x.get("parameter_registry_record_count")!=len(rows):errors.append({"code":"PARAMETER_REGISTRY_COVERAGE_MISMATCH"})
 ids=[(r.get("profile_id"),r.get("namespace"),r.get("parameter_id")) for r in rows]
 if len(ids)!=len(set(ids)):errors.append({"code":"DUPLICATE_PARAMETER_BINDING"})
 evidence=json.loads(EVIDENCE.read_text(encoding="utf-8"))["records"]
 ev_by_id={r["evidence_id"]:r for r in evidence}
 manifest=json.loads(MANIFEST.read_text(encoding="utf-8"))["documents"]
 by_name={}
 for d in manifest:
  for name in [d["filename"]]+d.get("source_filename_aliases",[]):by_name[name]=d
 allowed={"NO_EXACT_SOURCE_EVIDENCE","SOURCE_LOCATED_FORMULA_UNBOUND","SOURCE_LOCATOR_FORMULA_ID_MISMATCH","EXACT_FORMULA_BINDING_PRESENT","MIXED_FORMULA_BINDINGS"}
 counts={}
 for i,r in enumerate(rows):
  status=r.get("status");counts[status]=counts.get(status,0)+1;loc=f"bindings[{i}]"
  if status not in allowed:errors.append({"code":"UNSUPPORTED_BINDING_STATUS","location":loc})
  ids_for_row=r.get("evidence_ids",[]);corroborating_ids=r.get("corroborating_evidence_ids",[]);all_evidence_ids=ids_for_row+corroborating_ids;formulas=r.get("evidence_formula_ids",[])
  if len(all_evidence_ids)!=len(set(all_evidence_ids)):errors.append({"code":"DUPLICATE_EVIDENCE_REFERENCE","location":loc})
  missing=[eid for eid in all_evidence_ids if eid not in ev_by_id]
  if missing:errors.append({"code":"UNKNOWN_EVIDENCE_REFERENCE","location":loc,"evidence_ids":missing})
  observed=sorted({ev_by_id[eid].get("formula_id") for eid in all_evidence_ids if eid in ev_by_id and ev_by_id[eid].get("formula_id")})
  if corroborating_ids and r.get("corroborating_relation_status")!="LITERAL_MATCH_CANDIDATE_ONLY":errors.append({"code":"CORROBORATING_RELATION_NOT_CANDIDATE_ONLY","location":loc})
  for eid in corroborating_ids:
   ev=ev_by_id.get(eid)
   if ev and ev.get("source_kind")!="PRIMARY_PDF":errors.append({"code":"CORROBORATING_EVIDENCE_NOT_PRIMARY_PDF","location":loc,"evidence_id":eid})
  if sorted(set(formulas))!=observed:errors.append({"code":"EVIDENCE_FORMULA_ID_SET_MISMATCH","location":loc,"expected":observed,"actual":formulas})
  if status=="EXACT_FORMULA_BINDING_PRESENT" and (r.get("formula_id") not in formulas or any(f!=r.get("formula_id") for f in formulas)):errors.append({"code":"FALSE_EXACT_FORMULA_BINDING","location":loc})
  if status=="SOURCE_LOCATOR_FORMULA_ID_MISMATCH" and (not formulas or r.get("formula_id") in formulas):errors.append({"code":"FALSE_FORMULA_MISMATCH","location":loc})
  if status=="SOURCE_LOCATED_FORMULA_UNBOUND" and (not ids_for_row or formulas):errors.append({"code":"FALSE_UNBOUND_STATUS","location":loc})
  if status=="NO_EXACT_SOURCE_EVIDENCE" and all_evidence_ids:errors.append({"code":"FALSE_MISSING_EVIDENCE_STATUS","location":loc})
  canonical=r.get("canonical_source_document")
  alias_resolved=r.get("source_filename_alias_resolved",False)
  manifest_doc=by_name.get(r.get("source_id"))
  if alias_resolved:
   if not manifest_doc or manifest_doc.get("filename")!=canonical or r.get("source_id") not in manifest_doc.get("source_filename_aliases",[]):errors.append({"code":"INVALID_SOURCE_FILENAME_ALIAS_RESOLUTION","location":loc})
  elif canonical and (not manifest_doc or manifest_doc.get("filename")!=canonical):errors.append({"code":"CANONICAL_SOURCE_DOCUMENT_MISMATCH","location":loc})
  if manifest_doc:
   if r.get("page") is not None and not 1<=r["page"]<=manifest_doc["page_count"]:errors.append({"code":"SOURCE_PAGE_OUT_OF_RANGE","location":loc})
   for eid in ids_for_row:
    ev=ev_by_id.get(eid)
    if ev and ev.get("source_kind")=="PRIMARY_PDF":
     if ev.get("source_document")!=manifest_doc["filename"]:errors.append({"code":"EVIDENCE_SOURCE_DOCUMENT_MISMATCH","location":loc,"evidence_id":eid})
  elif r.get("page") is not None and r.get("source_id","").lower().endswith(".pdf"):
   errors.append({"code":"PDF_SOURCE_NOT_IN_MANIFEST","location":loc})
  if status in {"NO_EXACT_SOURCE_EVIDENCE","SOURCE_LOCATED_FORMULA_UNBOUND","SOURCE_LOCATOR_FORMULA_ID_MISMATCH","MIXED_FORMULA_BINDINGS"}:unknown.append({"code":"PARAMETER_SOURCE_BINDING_NOT_RESOLVED","location":loc,"status":status})
 if x.get("status")!="BINDING_RECONCILIATION_ONLY":errors.append({"code":"FALSE_RESOLUTION_STATE"})
 if x.get("status_counts")!=counts:errors.append({"code":"STATUS_COUNT_MISMATCH"})
 return {"validator":"agent-omega.parameter-source-evidence-crosswalk-validation/0.3.52","ok":not errors,"error_count":len(errors),"unknown_count":len(unknown),"binding_count":len(rows),"status_counts":counts,"diagnostics":errors+unknown,
  "limitations":["Exact text matching does not establish semantic identity or mathematical correctness.","Curated chat/audit summaries may not provide complete source-level locators.","Filename aliases resolve document spelling only; they do not resolve formula semantics."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.add_argument("--summary",action="store_true");a=p.parse_args()
 r=validate_parameter_source_evidence_crosswalk()
 print(json.dumps({k:v for k,v in r.items() if k!="diagnostics"} if a.summary else r,ensure_ascii=False,indent=2))
 raise SystemExit(0 if r["ok"] else 1)
if __name__=="__main__":main()
