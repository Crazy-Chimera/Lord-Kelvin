"""Supplemental external source corpus registry validator v0.3.49."""
from __future__ import annotations
import argparse,json,re
from pathlib import Path
BASE=Path(__file__).with_name("supplemental_source_corpus_registry_v0.3.49.json")
ALLOWED_KINDS={"FORMULA","STATE_ASSERTION"}
def validate_supplemental_source_corpus(data=None):
 x=data if data is not None else json.loads(BASE.read_text(encoding="utf-8"))
 rows=x.get("records",[]);corpora=x.get("corpora",[]);errors=[];unknown=[]
 ids=[(r.get("corpus_id"),r.get("source_record_id")) for r in rows]
 if len(ids)!=len(set(ids)):errors.append({"code":"DUPLICATE_CORPUS_RECORD_ID"})
 corpus_ids={c.get("corpus_id") for c in corpora}
 if len(corpus_ids)!=len(corpora):errors.append({"code":"DUPLICATE_CORPUS_ID"})
 for i,r in enumerate(rows):
  loc=f"records[{i}]"
  if r.get("corpus_id") not in corpus_ids:errors.append({"code":"UNKNOWN_CORPUS","location":loc})
  if r.get("record_kind") not in ALLOWED_KINDS:errors.append({"code":"INVALID_RECORD_KIND","location":loc})
  if r.get("source_record_id")=="GAMMA.SUBSTRATE_STAR_STATE" and r.get("record_kind")!="STATE_ASSERTION":errors.append({"code":"STATE_ASSERTION_PROMOTED_TO_FORMULA","location":loc})
  if not r.get("source_document") or not r.get("literal_expression"):errors.append({"code":"SOURCE_TEXT_OR_DOCUMENT_MISSING","location":loc})
  if not r.get("physical_pdf_pages") or any(not isinstance(p,int) or p<1 for p in r["physical_pdf_pages"]):errors.append({"code":"INVALID_PHYSICAL_PAGE","location":loc})
  if not re.fullmatch(r"[0-9a-f]{64}",r.get("pdf_sha256","")):errors.append({"code":"INVALID_PDF_SHA256","location":loc})
  if r.get("primary_layer_registry_member") is not False:errors.append({"code":"SUPPLEMENTAL_RECORD_MERGED_INTO_PRIMARY_REGISTRY","location":loc})
  if r.get("version_status")!="UNVERSIONED_SOURCE_DOCUMENT":errors.append({"code":"UNSUPPORTED_SOURCE_VERSION_ASSERTION","location":loc})
  if not r.get("semantic_status") or not r.get("notes"):errors.append({"code":"SEMANTIC_STATUS_OR_NOTES_MISSING","location":loc})
  for rel in r.get("related_records",[]):
   if rel.get("identity_established") is not False:errors.append({"code":"CROSS_CORPUS_IDENTITY_OVERCLAIM","location":loc})
  unknown.append({"code":"SOURCE_SEMANTICS_NOT_VALIDATED","location":loc})
 if x.get("record_count")!=len(rows):errors.append({"code":"RECORD_COUNT_MISMATCH"})
 if x.get("formula_record_count")!=sum(r.get("record_kind")=="FORMULA" for r in rows):errors.append({"code":"FORMULA_COUNT_MISMATCH"})
 if x.get("state_assertion_count")!=sum(r.get("record_kind")=="STATE_ASSERTION" for r in rows):errors.append({"code":"STATE_ASSERTION_COUNT_MISMATCH"})
 if x.get("corpus_count")!=len(corpora):errors.append({"code":"CORPUS_COUNT_MISMATCH"})
 if x.get("primary_layer_equation_registry_count")!=490:errors.append({"code":"PRIMARY_REGISTRY_SCOPE_CHANGED"})
 if x.get("status")!="SEPARATE_SOURCE_CORPORA_NOT_MERGED":errors.append({"code":"FALSE_MERGE_STATUS"})
 return {"validator":"agent-omega.supplemental-source-corpus-validation/0.3.49","ok":not errors,
  "error_count":len(errors),"unknown_count":len(unknown),"corpus_count":len(corpora),
  "record_count":len(rows),"formula_record_count":x.get("formula_record_count"),
  "state_assertion_count":x.get("state_assertion_count"),"diagnostics":errors+unknown,
  "limitations":["Registry structure and page metadata are checked; PDF bytes are not re-hashed in CI.",
   "Supplemental corpus inclusion does not establish mathematical validity or cross-corpus equivalence."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.parse_args()
 r=validate_supplemental_source_corpus();print(json.dumps(r,ensure_ascii=False,indent=2));raise SystemExit(0 if r["ok"] else 1)
if __name__=="__main__":main()
