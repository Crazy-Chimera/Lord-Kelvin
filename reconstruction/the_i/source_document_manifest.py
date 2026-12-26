"""Source document manifest and locator integrity validator v0.3.50."""
from __future__ import annotations
import argparse,json,re
from pathlib import Path
from .equation_registry import EQUATIONS,DOCS
from .supplemental_source_corpus_registry import BASE as SUPPLEMENTAL
BASE=Path(__file__).with_name("source_document_manifest_v0.3.50.json")
def validate_source_document_manifest(data=None):
 x=data if data is not None else json.loads(BASE.read_text(encoding="utf-8"))
 docs=x.get("documents",[]);errors=[];unknown=[]
 by_name={};canonical_names=[d.get("filename") for d in docs]
 ids=[d.get("document_id") for d in docs]
 if len(ids)!=len(set(ids)):errors.append({"code":"DUPLICATE_DOCUMENT_ID"})
 if len(canonical_names)!=len(set(canonical_names)):errors.append({"code":"DUPLICATE_SOURCE_FILENAME"})
 for d in docs:
  for name in [d.get("filename")]+d.get("source_filename_aliases",[]):
   if name in by_name and by_name[name] is not d:errors.append({"code":"DUPLICATE_SOURCE_FILENAME_ALIAS","filename":name})
   by_name[name]=d
 for i,d in enumerate(docs):
  loc=f"documents[{i}]";ex=d.get("extraction",{})
  if not re.fullmatch(r"[0-9a-f]{64}",d.get("sha256","")):errors.append({"code":"INVALID_SHA256","location":loc})
  if not isinstance(d.get("page_count"),int) or d["page_count"]<1:errors.append({"code":"INVALID_PAGE_COUNT","location":loc})
  if not isinstance(ex.get("nonempty_page_count"),int) or ex.get("nonempty_page_count",0)>d.get("page_count",0):errors.append({"code":"INVALID_NONEMPTY_PAGE_COUNT","location":loc})
  if ex.get("tool")!="pdftotext" or ex.get("layout") is not True:errors.append({"code":"UNSUPPORTED_EXTRACTION_METHOD","location":loc})
  if not isinstance(ex.get("extracted_character_count"),int) or ex.get("extracted_character_count",0)<=0:errors.append({"code":"EMPTY_TEXT_EXTRACTION","location":loc})
  if d.get("corpus_role") not in {"PRIMARY_LAYER_SOURCE","EXTERNAL_SUPPLEMENTAL_CORPUS","UNMAPPED_ADDITIONAL_REFERENCE"}:errors.append({"code":"INVALID_CORPUS_ROLE","location":loc})
 primary={d["filename"] for d in docs if d.get("corpus_role")=="PRIMARY_LAYER_SOURCE"}
 expected_primary=set(DOCS.values())
 if primary!=expected_primary:errors.append({"code":"PRIMARY_LAYER_DOCUMENT_COVERAGE_MISMATCH","missing":sorted(expected_primary-primary),"extra":sorted(primary-expected_primary)})
 for eq in EQUATIONS:
  d=by_name.get(eq.source_document)
  if not d:errors.append({"code":"EQUATION_SOURCE_DOCUMENT_MISSING","formula_id":eq.equation_id})
  elif not 1<=eq.pdf_page<=d["page_count"]:errors.append({"code":"EQUATION_PAGE_OUT_OF_RANGE","formula_id":eq.equation_id,"page":eq.pdf_page})
 supplemental=json.loads(SUPPLEMENTAL.read_text(encoding="utf-8"))
 for r in supplemental["records"]:
  d=by_name.get(r["source_document"])
  if not d:errors.append({"code":"SUPPLEMENTAL_SOURCE_DOCUMENT_MISSING","source_record_id":r["source_record_id"]})
  elif any(p<1 or p>d["page_count"] for p in r["physical_pdf_pages"]):errors.append({"code":"SUPPLEMENTAL_PAGE_OUT_OF_RANGE","source_record_id":r["source_record_id"]})
 if x.get("manifest_document_count")!=len(docs):errors.append({"code":"DOCUMENT_COUNT_MISMATCH"})
 if x.get("source_page_total")!=sum(d.get("page_count",0) for d in docs):errors.append({"code":"TOTAL_PAGE_COUNT_MISMATCH"})
 if sum(d.get("corpus_role")=="PRIMARY_LAYER_SOURCE" for d in docs)!=11:errors.append({"code":"PRIMARY_CORPUS_COUNT_MISMATCH"})
 if sum(d.get("corpus_role")=="EXTERNAL_SUPPLEMENTAL_CORPUS" for d in docs)!=2:errors.append({"code":"EXTERNAL_CORPUS_COUNT_MISMATCH"})
 if sum(d.get("corpus_role")=="UNMAPPED_ADDITIONAL_REFERENCE" for d in docs)!=1:errors.append({"code":"UNMAPPED_REFERENCE_COUNT_MISMATCH"})
 if x.get("source_files_available_to_ci") is not False or x.get("hashes_recomputed_in_ci") is not False:errors.append({"code":"CI_SOURCE_BYTES_CLAIM_OVERSTATED"})
 for i,d in enumerate(docs):unknown.append({"code":"SOURCE_BYTES_NOT_REHASHED_IN_CI","location":f"documents[{i}]"})
 return {"validator":"agent-omega.source-document-manifest-validation/0.3.50","ok":not errors,
  "error_count":len(errors),"unknown_count":len(unknown),"document_count":len(docs),
  "source_page_total":sum(d.get("page_count",0) for d in docs),"primary_layer_document_count":len(primary),
  "equation_registry_count":len(EQUATIONS),"supplemental_record_count":len(supplemental["records"]),
  "diagnostics":errors+unknown,"limitations":["CI validates manifest metadata and page references; source PDF bytes are not present in the repository."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.parse_args()
 r=validate_source_document_manifest();print(json.dumps(r,ensure_ascii=False,indent=2));raise SystemExit(0 if r["ok"] else 1)
if __name__=="__main__":main()
