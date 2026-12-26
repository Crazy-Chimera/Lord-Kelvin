"""Validate source-page occurrence counts for duplicate-registry candidates v0.3.58."""
from __future__ import annotations
import argparse,json,re
from pathlib import Path
from .source_document_manifest import BASE as MANIFEST
BASE=Path(__file__).with_name("formula_source_occurrence_audit_v0.3.58.json")
def validate_formula_source_occurrence_audit(data=None):
 x=data if data is not None else json.loads(BASE.read_text(encoding="utf-8"))
 manifest={d["filename"]:d for d in json.loads(MANIFEST.read_text(encoding="utf-8"))["documents"]}
 rows=x.get("records",[]);errors=[];unknown=[];ids=[r.get("cluster_id") for r in rows]
 if len(ids)!=len(set(ids)):errors.append({"code":"DUPLICATE_SOURCE_OCCURRENCE_CLUSTER"})
 for i,r in enumerate(rows):
  loc=f"records[{i}]";doc=manifest.get(r.get("source_document"))
  if not doc:errors.append({"code":"SOURCE_DOCUMENT_NOT_IN_MANIFEST","location":loc})
  else:
   if doc.get("sha256")!=r.get("source_pdf_sha256"):errors.append({"code":"SOURCE_PDF_HASH_MISMATCH","location":loc})
   if not 1<=r.get("physical_pdf_page",0)<=doc["page_count"]:errors.append({"code":"SOURCE_PAGE_OUT_OF_RANGE","location":loc})
  for field in ("source_pdf_sha256","source_page_raw_sha256","source_page_normalized_sha256","normalized_expression_sha256"):
   if not re.fullmatch(r"[0-9a-f]{64}",r.get(field,"")):errors.append({"code":"INVALID_SHA256","location":loc+"."+field})
  if len(r.get("formula_ids",[]))!=len(set(r.get("formula_ids",[]))) or len(r.get("formula_ids",[]))!=r.get("registry_record_count"):errors.append({"code":"REGISTRY_RECORD_COUNT_MISMATCH","location":loc})
  if r.get("registry_record_count",0)<=r.get("source_page_occurrence_count",0):errors.append({"code":"NOT_A_DUPLICATE_ENTRY_CANDIDATE","location":loc})
  if r.get("source_page_occurrence_count")!=1:errors.append({"code":"SOURCE_OCCURRENCE_COUNT_NOT_ONE","location":loc})
  if not r.get("literal_expression") or not r.get("source_sections"):errors.append({"code":"SOURCE_EXPRESSION_OR_SECTION_MISSING","location":loc})
  unknown.append({"code":"DUPLICATE_REGISTRY_ENTRY_REQUIRES_MANUAL_REVIEW","location":loc})
 if x.get("candidate_cluster_count")!=len(rows):errors.append({"code":"CLUSTER_COUNT_MISMATCH"})
 if x.get("total_registry_record_count")!=sum(r.get("registry_record_count",0) for r in rows):errors.append({"code":"TOTAL_REGISTRY_RECORD_COUNT_MISMATCH"})
 if x.get("total_source_literal_occurrences")!=sum(r.get("source_page_occurrence_count",0) for r in rows):errors.append({"code":"TOTAL_SOURCE_OCCURRENCE_COUNT_MISMATCH"})
 if x.get("status")!="DUPLICATE_REGISTRY_ENTRY_CANDIDATES_ONLY":errors.append({"code":"FALSE_RESOLUTION_STATE"})
 return {"validator":"agent-omega.formula-source-occurrence-validation/0.3.58","ok":not errors,"error_count":len(errors),
  "unknown_count":len(unknown),"candidate_cluster_count":len(rows),"registry_record_count":x.get("total_registry_record_count"),
  "source_literal_occurrence_count":x.get("total_source_literal_occurrences"),"diagnostics":errors+unknown,
  "limitations":["The recorded hashes and counts were produced from locally uploaded PDFs; CI validates metadata only.","One extracted occurrence does not authorize deleting or merging registry rows."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.parse_args()
 r=validate_formula_source_occurrence_audit();print(json.dumps(r,ensure_ascii=False,indent=2));raise SystemExit(0 if r["ok"] else 1)
if __name__=="__main__":main()
