"""Manifest-alias-aware parameter/source evidence crosswalk v0.3.52."""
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
 ev_by_id={e["evidence_id"]:e for e in evidence}
 rows=x.get("bindings",[]);errors=[];unknown=[]
 if len(rows)!=len(params) or x.get("binding_count")!=len(rows):errors.append({"code":"PARAMETER_BINDING_COVERAGE_MISMATCH"})
 if x.get("evidence_record_count")!=len(evidence):errors.append({"code":"EVIDENCE_RECORD_COUNT_MISMATCH"})
 if x.get("source_manifest_document_count")!=len(manifest):errors.append({"code":"SOURCE_MANIFEST_COUNT_MISMATCH"})
 keys=[(r.get("profile_id"),r.get("namespace"),r.get("parameter_id")) for r in rows]
 if len(keys)!=len(set(keys)):errors.append({"code":"DUPLICATE_PARAMETER_BINDING"})
 counts={k:0 for k in ("EXACT_FORMULA_BINDING_PRESENT","SOURCE_LOCATOR_FORMULA_ID_MISMATCH","SOURCE_LOCATED_FORMULA_UNBOUND","NO_EXACT_SOURCE_EVIDENCE","MIXED_FORMULA_BINDINGS")}
 for i,(r,p) in enumerate(zip(rows,params)):
  status=r.get("status");counts[status]=counts.get(status,0)+1;loc=f"bindings[{i}]"
  if (r.get("profile_id"),r.get("namespace"),r.get("parameter_id"),r.get("formula_id"))!=(p.get("profile_id"),p.get("namespace"),p.get("parameter_id"),p.get("formula_id")):errors.append({"code":"PARAMETER_BINDING_IDENTITY_MISMATCH","location":loc})
  source=p.get("source_ref",{}).get("source_id","")
  accepted=[source]
  for d in manifest:
   aliases=d.get("source_filename_aliases",[])
   if d["filename"]==source or source in aliases:accepted=list(dict.fromkeys([d["filename"]]+aliases))
  if r.get("accepted_source_filenames")!=accepted:errors.append({"code":"SOURCE_FILENAME_ALIAS_SET_MISMATCH","location":loc})
  locator=p.get("source_ref",{}).get("locator","")
  m=re.search(r"PDF\s+p{1,2}\.?\s*(\d+)",locator,re.I)
  page=int(m.group(1)) if m else None
  if r.get("page")!=page:errors.append({"code":"SOURCE_PAGE_LOCATOR_MISMATCH","location":loc})
  direct_ids=r.get("evidence_ids",[]);corroborating_ids=r.get("corroborating_evidence_ids",[])
  if len(direct_ids+corroborating_ids)!=len(set(direct_ids+corroborating_ids)):errors.append({"code":"DUPLICATE_EVIDENCE_REFERENCE","location":loc})
  missing=[eid for eid in direct_ids+corroborating_ids if eid not in ev_by_id]
  if missing:errors.append({"code":"UNKNOWN_EVIDENCE_REFERENCE","location":loc,"evidence_ids":missing})
  direct=[ev_by_id[eid] for eid in direct_ids if eid in ev_by_id]
  corroborating=[ev_by_id[eid] for eid in corroborating_ids if eid in ev_by_id]
  for ev in direct:
   if ev.get("source_document") not in accepted:errors.append({"code":"DIRECT_EVIDENCE_SOURCE_MISMATCH","location":loc,"evidence_id":ev["evidence_id"]})
   if page is not None and ev.get("physical_pdf_page")!=page:errors.append({"code":"DIRECT_EVIDENCE_PAGE_MISMATCH","location":loc,"evidence_id":ev["evidence_id"]})
   if page is None and ev.get("source_kind")=="PRIMARY_PDF":errors.append({"code":"PDF_EVIDENCE_WITHOUT_PARAMETER_PAGE","location":loc,"evidence_id":ev["evidence_id"]})
  for ev in corroborating:
   if ev.get("source_kind")!="PRIMARY_PDF":errors.append({"code":"CORROBORATING_EVIDENCE_NOT_PRIMARY_PDF","location":loc,"evidence_id":ev["evidence_id"]})
   if ev.get("source_document") in accepted:errors.append({"code":"CORROBORATING_EVIDENCE_IS_DIRECT_SOURCE","location":loc,"evidence_id":ev["evidence_id"]})
  direct_fs=sorted({ev["formula_id"] for ev in direct if ev.get("formula_id")})
  corroborating_fs=sorted({ev["formula_id"] for ev in corroborating if ev.get("formula_id")})
  if r.get("evidence_formula_ids")!=direct_fs:errors.append({"code":"DIRECT_EVIDENCE_FORMULA_SET_MISMATCH","location":loc,"expected":direct_fs,"actual":r.get("evidence_formula_ids")})
  if r.get("corroborating_formula_ids",[])!=corroborating_fs:errors.append({"code":"CORROBORATING_FORMULA_SET_MISMATCH","location":loc,"expected":corroborating_fs,"actual":r.get("corroborating_formula_ids",[])})
  if corroborating_ids and r.get("corroborating_relation_status")!="LITERAL_MATCH_CANDIDATE_ONLY":errors.append({"code":"CORROBORATING_RELATION_OVERCLAIM","location":loc})
  candidate_fs=sorted(set(direct_fs+corroborating_fs))
  if r.get("candidate_formula_ids",candidate_fs)!=candidate_fs:errors.append({"code":"CANDIDATE_FORMULA_SET_MISMATCH","location":loc})
  exact=p.get("formula_id") in direct_fs
  if status=="EXACT_FORMULA_BINDING_PRESENT" and (not exact or any(f!=p.get("formula_id") for f in direct_fs)):errors.append({"code":"FALSE_EXACT_BINDING","location":loc})
  if status=="SOURCE_LOCATOR_FORMULA_ID_MISMATCH" and (not direct_fs or exact):errors.append({"code":"FALSE_FORMULA_ID_MISMATCH","location":loc})
  if status=="MIXED_FORMULA_BINDINGS" and (not exact or not any(f!=p.get("formula_id") for f in direct_fs)):errors.append({"code":"FALSE_MIXED_FORMULA_BINDING","location":loc})
  if status=="SOURCE_LOCATED_FORMULA_UNBOUND" and (not direct or direct_fs):errors.append({"code":"FALSE_FORMULA_UNBOUND","location":loc})
  if status=="NO_EXACT_SOURCE_EVIDENCE" and direct:errors.append({"code":"FALSE_NO_EVIDENCE","location":loc})
  if status not in {"EXACT_FORMULA_BINDING_PRESENT","SOURCE_LOCATOR_FORMULA_ID_MISMATCH","SOURCE_LOCATED_FORMULA_UNBOUND","NO_EXACT_SOURCE_EVIDENCE","MIXED_FORMULA_BINDINGS"}:errors.append({"code":"UNSUPPORTED_BINDING_STATUS","location":loc})
  if status!="EXACT_FORMULA_BINDING_PRESENT":unknown.append({"code":"PARAMETER_SOURCE_BINDING_NOT_RESOLVED","location":loc,"status":status})
 declared_counts=x.get("status_counts",{})
 if any(declared_counts.get(k,0)!=v for k,v in counts.items()) or any(k not in counts and v!=0 for k,v in declared_counts.items()):errors.append({"code":"STATUS_COUNT_MISMATCH"})
 if x.get("status")!="BINDING_RECONCILIATION_ONLY":errors.append({"code":"FALSE_RESOLUTION_STATE"})
 return {"validator":"agent-omega.parameter-source-evidence-crosswalk-validation/0.3.52","ok":not errors,"error_count":len(errors),"unknown_count":len(unknown),"binding_count":len(rows),"evidence_record_count":len(evidence),"status_counts":counts,"filename_alias_binding_count":sum(bool(r.get("filename_alias_used")) for r in rows),"corroborating_binding_count":sum(bool(r.get("corroborating_evidence_ids")) for r in rows),"diagnostics":errors+unknown,"limitations":["Evidence links are curated by parameter/formula role; same-page presence alone does not attach every formula to every parameter.","Explicit filename aliases establish a documented locator equivalence only; they do not establish formula semantic identity.","Exact source/page/formula traceability does not establish mathematical or empirical validity."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.add_argument("--summary",action="store_true");a=p.parse_args()
 r=validate_parameter_source_evidence_crosswalk()
 print(json.dumps({k:v for k,v in r.items() if k!="diagnostics"} if a.summary else r,ensure_ascii=False,indent=2))
 raise SystemExit(0 if r["ok"] else 1)
if __name__=="__main__":main()
