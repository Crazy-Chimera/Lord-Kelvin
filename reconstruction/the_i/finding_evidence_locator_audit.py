"""Validate source evidence traceability for semantic discrepancy findings v0.3.49."""
from __future__ import annotations
import argparse,json,re
from pathlib import Path
from .equation_registry import EQUATIONS
from .supplemental_source_corpus_registry import BASE as SUPPLEMENTAL
from .source_document_manifest import BASE as SOURCE_MANIFEST
BASE=Path(__file__).with_name("finding_evidence_locator_audit_v0.3.49.json")
FINDINGS=Path(__file__).with_name("parameter_semantic_discrepancy_register_v0.3.48.json")
HEX64=re.compile(r"^[0-9a-f]{64}$")
def build_finding_evidence_locator_audit():
 return json.loads(BASE.read_text(encoding="utf-8"))
def validate_finding_evidence_locator_audit(data=None):
 x=data if data is not None else build_finding_evidence_locator_audit()
 findings=json.loads(FINDINGS.read_text(encoding="utf-8"))["findings"]
 finding_ids={f["finding_id"] for f in findings}
 inventory={r["document"]:r for r in x.get("source_inventory",[])}
 internal={e.equation_id for e in EQUATIONS}
 external={r["source_record_id"] for r in json.loads(SUPPLEMENTAL.read_text(encoding="utf-8"))["records"] if r.get("record_kind")=="FORMULA"}
 manifest={d["filename"]:d for d in json.loads(SOURCE_MANIFEST.read_text(encoding="utf-8"))["documents"]}
 records=x.get("records",[]);errors=[];unknown=[];ids=[r.get("evidence_id") for r in records]
 for source_name,src in inventory.items():
  md=manifest.get(source_name)
  if not md or md["page_count"]!=src["physical_page_count"] or md["sha256"]!=src["pdf_sha256"]:
   errors.append({"code":"SOURCE_INVENTORY_MANIFEST_MISMATCH","document":source_name})
 if len(ids)!=len(set(ids)):errors.append({"code":"DUPLICATE_EVIDENCE_ID"})
 counts={f:0 for f in finding_ids}
 for i,r in enumerate(records):
  loc=f"records[{i}]";fid=r.get("finding_id");counts[fid]=counts.get(fid,0)+1
  if fid not in finding_ids:errors.append({"code":"ORPHAN_FINDING_REFERENCE","location":loc})
  kind=r.get("source_kind")
  if kind=="PRIMARY_PDF":
   src=inventory.get(r.get("source_document"))
   if not src:errors.append({"code":"PDF_NOT_IN_SOURCE_INVENTORY","location":loc})
   else:
    page=r.get("physical_pdf_page")
    if not isinstance(page,int) or page<1 or page>src["physical_page_count"]:errors.append({"code":"PDF_PAGE_OUT_OF_RANGE","location":loc})
    if r.get("pdf_sha256")!=src["pdf_sha256"] or not HEX64.fullmatch(r.get("pdf_sha256","")):errors.append({"code":"PDF_FINGERPRINT_MISMATCH","location":loc})
    if not HEX64.fullmatch(r.get("page_text_sha256","")):errors.append({"code":"PAGE_TEXT_FINGERPRINT_MISSING","location":loc})
   if r.get("excerpt_kind") not in {"LITERAL_FORMULA","LITERAL_PROSE","PARAPHRASE"}:errors.append({"code":"UNSUPPORTED_PDF_EXCERPT_KIND","location":loc})
   if r.get("excerpt_review_status")!="LOCAL_SOURCE_PAGE_REVIEWED":errors.append({"code":"PDF_REVIEW_STATE_MISSING","location":loc})
  elif kind in {"PROJECT_CHAT_SNAPSHOT","REPOSITORY_AUDIT_ARTIFACT"}:
   if r.get("physical_pdf_page") is not None or r.get("pdf_sha256") is not None:errors.append({"code":"NON_PDF_HAS_PDF_LOCATOR","location":loc})
   if r.get("excerpt_kind")!="SUMMARY_OR_HISTORICAL_EXCERPT":errors.append({"code":"NON_PDF_MISCLASSIFIED_AS_LITERAL","location":loc})
   if r.get("excerpt_review_status")!="SOURCE_SUMMARY_NOT_PRIMARY_FORMULA":errors.append({"code":"NON_PDF_REVIEW_STATE_MISMATCH","location":loc})
  else:errors.append({"code":"UNSUPPORTED_SOURCE_KIND","location":loc})
  status=r.get("formula_registry_status")
  if status=="INTERNAL_FORMULA_REGISTRY":
   if not r.get("formula_id") or r["formula_id"] not in internal:errors.append({"code":"INTERNAL_FORMULA_ID_NOT_FOUND","location":loc})
  elif status in {"EXTERNAL_CORPUS_FORMULA","NO_FORMULA_ID","NOT_APPLICABLE"}:
   if status=="EXTERNAL_CORPUS_FORMULA":
    if not r.get("formula_id"):errors.append({"code":"EXTERNAL_FORMULA_ID_MISSING","location":loc})
    elif r["formula_id"] not in external:errors.append({"code":"EXTERNAL_FORMULA_ID_NOT_FOUND","location":loc})
  else:errors.append({"code":"UNSUPPORTED_FORMULA_REGISTRY_STATUS","location":loc})
  if not r.get("excerpt") or not r.get("note"):errors.append({"code":"EVIDENCE_TEXT_OR_NOTE_MISSING","location":loc})
  unknown.append({"code":"EVIDENCE_DOES_NOT_RESOLVE_SEMANTICS","location":loc,"finding_id":fid})
 missing=[f for f,n in counts.items() if n==0]
 if missing:errors.append({"code":"FINDINGS_WITHOUT_EVIDENCE","finding_ids":sorted(missing)})
 if x.get("evidence_record_count")!=len(records):errors.append({"code":"EVIDENCE_COUNT_MISMATCH"})
 if x.get("status")!="EVIDENCE_TRACEABILITY_ONLY":errors.append({"code":"FALSE_RESOLUTION_STATE"})
 return {"validator":"agent-omega.finding-evidence-locator-validation/0.3.49","ok":not errors,
  "error_count":len(errors),"unknown_count":len(unknown),"finding_count":len(finding_ids),
  "evidence_record_count":len(records),"findings_with_evidence_count":len(finding_ids)-len(missing),
  "primary_pdf_evidence_count":sum(r.get("source_kind")=="PRIMARY_PDF" for r in records),
  "non_primary_summary_count":sum(r.get("source_kind")!="PRIMARY_PDF" for r in records),
  "internal_formula_reference_count":sum(r.get("formula_registry_status")=="INTERNAL_FORMULA_REGISTRY" for r in records),
  "diagnostics":errors+unknown,
  "limitations":["PDF and page hashes are metadata fingerprints; repository CI does not contain source PDF bytes to recompute them.","Evidence locator validation is not semantic adjudication, mathematical validation or empirical verification."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.add_argument("--summary",action="store_true");a=p.parse_args()
 result=validate_finding_evidence_locator_audit()
 print(json.dumps({k:v for k,v in result.items() if k!="diagnostics"} if a.summary else result,ensure_ascii=False,indent=2))
 raise SystemExit(0 if result["ok"] else 1)
if __name__=="__main__":main()
