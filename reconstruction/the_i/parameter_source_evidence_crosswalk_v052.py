"""Manifest-alias-aware direct/corroborating parameter-source crosswalk v0.3.52."""
from __future__ import annotations
import argparse,json,re
from pathlib import Path
BASE=Path(__file__).with_name("parameter_source_evidence_crosswalk_v0.3.52.json")
PARAMS=Path(__file__).with_name("profile_parameter_registry_proposal.json")
EVIDENCE=Path(__file__).with_name("finding_evidence_locator_audit_v0.3.49.json")
MANIFEST=Path(__file__).with_name("source_document_manifest_v0.3.50.json")
def build_parameter_source_evidence_crosswalk():
 return json.loads(BASE.read_text(encoding="utf-8"))
def validate_parameter_source_evidence_crosswalk(data=None):
 x=data if data is not None else build_parameter_source_evidence_crosswalk()
 params=json.loads(PARAMS.read_text(encoding="utf-8"))["records"]
 evidence=json.loads(EVIDENCE.read_text(encoding="utf-8"))["records"]
 manifest=json.loads(MANIFEST.read_text(encoding="utf-8"))["documents"]
 by_name={}
 for d in manifest:
  for name in [d["filename"]]+d.get("source_filename_aliases",[]):by_name[name]=d
 ev_by_id={e["evidence_id"]:e for e in evidence}
 rows=x.get("bindings",[]);errors=[];unknown=[]
 if len(rows)!=len(params) or x.get("binding_count")!=len(rows):errors.append({"code":"PARAMETER_BINDING_COVERAGE_MISMATCH"})
 if x.get("evidence_record_count")!=len(evidence):errors.append({"code":"EVIDENCE_RECORD_COUNT_MISMATCH"})
 if x.get("source_manifest_document_count")!=len(manifest):errors.append({"code":"SOURCE_MANIFEST_COUNT_MISMATCH"})
 keys=[(r.get("profile_id"),r.get("namespace"),r.get("parameter_id")) for r in rows]
 if len(keys)!=len(set(keys)):errors.append({"code":"DUPLICATE_PARAMETER_BINDING"})
 counts={}
 allowed={"NO_EXACT_SOURCE_EVIDENCE","SOURCE_LOCATED_FORMULA_UNBOUND","SOURCE_LOCATOR_FORMULA_ID_MISMATCH","EXACT_FORMULA_BINDING_PRESENT","MIXED_FORMULA_BINDINGS"}
 for i,(r,p) in enumerate(zip(rows,params)):
  loc=f"bindings[{i}]";status=r.get("status");counts[status]=counts.get(status,0)+1
  if (r.get("profile_id"),r.get("namespace"),r.get("parameter_id"),r.get("formula_id"))!=(p.get("profile_id"),p.get("namespace"),p.get("parameter_id"),p.get("formula_id")):errors.append({"code":"PARAMETER_BINDING_IDENTITY_MISMATCH","location":loc})
  source=p.get("source_ref",{}).get("source_id","")
  doc=by_name.get(source);canonical=doc["filename"] if doc else None
  accepted=[canonical]+doc.get("source_filename_aliases",[]) if doc else [source]
  if r.get("canonical_source_document")!=canonical or r.get("accepted_source_filenames")!=accepted:errors.append({"code":"SOURCE_FILENAME_ALIAS_SET_MISMATCH","location":loc})
  alias_resolved=bool(doc and source!=canonical)
  if r.get("source_filename_alias_resolved",False)!=alias_resolved or r.get("filename_alias_used")!=alias_resolved:errors.append({"code":"SOURCE_FILENAME_ALIAS_FLAG_MISMATCH","location":loc})
  locator=p.get("source_ref",{}).get("locator","")
  m=re.search(r"PDF\s+p{1,2}\.\s*(\d+)",locator,re.I)
  page=int(m.group(1)) if m else None
  if r.get("page")!=page:errors.append({"code":"SOURCE_PAGE_LOCATOR_MISMATCH","location":loc})
  if doc and page is not None and not 1<=page<=doc["page_count"]:errors.append({"code":"SOURCE_PAGE_OUT_OF_RANGE","location":loc})
  direct=r.get("evidence_ids",[]);corroborating=r.get("corroborating_evidence_ids",[])
  if len(direct+corroborating)!=len(set(direct+corroborating)):errors.append({"code":"DUPLICATE_EVIDENCE_REFERENCE","location":loc})
  missing=[eid for eid in direct+corroborating if eid not in ev_by_id]
  if missing:errors.append({"code":"UNKNOWN_EVIDENCE_REFERENCE","location":loc,"evidence_ids":missing})
  direct_rows=[ev_by_id[eid] for eid in direct if eid in ev_by_id]
  corroborating_rows=[ev_by_id[eid] for eid in corroborating if eid in ev_by_id]
  for ev in direct_rows:
   if doc and ev.get("source_kind")=="PRIMARY_PDF":
    if ev.get("source_document")!=canonical or (page is not None and ev.get("physical_pdf_page")!=page):errors.append({"code":"DIRECT_EVIDENCE_LOCATOR_MISMATCH","location":loc,"evidence_id":ev["evidence_id"]})
   elif not doc and ev.get("source_document")!=source:errors.append({"code":"NON_PDF_DIRECT_SOURCE_MISMATCH","location":loc,"evidence_id":ev["evidence_id"]})
  for ev in corroborating_rows:
   if ev.get("source_kind")!="PRIMARY_PDF" or ev.get("source_document") in accepted or r.get("corroborating_relation_status")!="LITERAL_MATCH_CANDIDATE_ONLY":errors.append({"code":"CORROBORATING_EVIDENCE_NOT_CANDIDATE_ONLY","location":loc,"evidence_id":ev["evidence_id"]})
  direct_formula_ids=sorted({ev["formula_id"] for ev in direct_rows if ev.get("formula_id")})
  corroborating_formula_ids=sorted({ev["formula_id"] for ev in corroborating_rows if ev.get("formula_id")})
  if r.get("evidence_formula_ids")!=direct_formula_ids:errors.append({"code":"DIRECT_EVIDENCE_FORMULA_ID_SET_MISMATCH","location":loc,"expected":direct_formula_ids,"actual":r.get("evidence_formula_ids")})
  if r.get("corroborating_formula_ids")!=corroborating_formula_ids:errors.append({"code":"CORROBORATING_FORMULA_ID_SET_MISMATCH","location":loc,"expected":corroborating_formula_ids,"actual":r.get("corroborating_formula_ids")})
  expected=p.get("formula_id")
  if not direct:
   computed="NO_EXACT_SOURCE_EVIDENCE"
  elif not direct_formula_ids:
   computed="SOURCE_LOCATED_FORMULA_UNBOUND"
  elif expected in direct_formula_ids and all(f==expected for f in direct_formula_ids):
   computed="EXACT_FORMULA_BINDING_PRESENT"
  elif expected in direct_formula_ids:
   computed="MIXED_FORMULA_BINDINGS"
  else:
   computed="SOURCE_LOCATOR_FORMULA_ID_MISMATCH"
  if status!=computed:errors.append({"code":"BINDING_STATUS_MISMATCH","location":loc,"expected":computed,"actual":status})
  if status not in allowed:errors.append({"code":"UNSUPPORTED_BINDING_STATUS","location":loc})
  if status!="EXACT_FORMULA_BINDING_PRESENT":unknown.append({"code":"PARAMETER_SOURCE_BINDING_NOT_RESOLVED","location":loc,"status":status})
 for status_name in allowed:counts.setdefault(status_name,0)
 declared=x.get("status_counts",{})
 if any(declared.get(k,0)!=v for k,v in counts.items()) or any(k not in counts and v!=0 for k,v in declared.items()):errors.append({"code":"STATUS_COUNT_MISMATCH"})
 if x.get("status")!="BINDING_RECONCILIATION_ONLY":errors.append({"code":"FALSE_RESOLUTION_STATE"})
 return {"validator":"agent-omega.parameter-source-evidence-crosswalk-validation/0.3.52","ok":not errors,"error_count":len(errors),"unknown_count":len(unknown),"binding_count":len(rows),"evidence_record_count":len(evidence),"status_counts":counts,"filename_alias_binding_count":sum(bool(r.get("source_filename_alias_resolved")) for r in rows),"diagnostics":errors+unknown,"limitations":["Direct and corroborating source evidence are kept separate.","Explicit filename aliases resolve spelling only; they do not establish formula semantic identity.","Exact source/page/formula traceability does not establish mathematical or empirical validity."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.add_argument("--summary",action="store_true");a=p.parse_args()
 r=validate_parameter_source_evidence_crosswalk()
 print(json.dumps({k:v for k,v in r.items() if k!="diagnostics"} if a.summary else r,ensure_ascii=False,indent=2))
 raise SystemExit(0 if r["ok"] else 1)
if __name__=="__main__":main()
