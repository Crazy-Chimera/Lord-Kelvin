"""Cross-corpus literal formula concordance audit v0.3.51."""
from __future__ import annotations
import argparse,hashlib,json,re,unicodedata
from .equation_registry import EQUATIONS
from .supplemental_source_corpus_registry import BASE as SUPPLEMENTAL
from .source_document_manifest import BASE as SOURCE_MANIFEST
def normalize_literal(expression:str)->str:
 return unicodedata.normalize("NFC",re.sub(r"\s+","",expression))
def build_cross_corpus_formula_concordance():
 supplemental=json.loads(SUPPLEMENTAL.read_text(encoding="utf-8"))
 manifest=json.loads(SOURCE_MANIFEST.read_text(encoding="utf-8"))
 source_docs={d["filename"]:d for d in manifest["documents"]}
 primary=[{"formula_id":e.equation_id,"expression":e.expression,"source_document":e.source_document,"physical_pdf_page":e.pdf_page} for e in EQUATIONS]
 formulas=[];states=[]
 for row in supplemental["records"]:
  if row["record_kind"]=="STATE_ASSERTION":
   states.append({"source_record_id":row["source_record_id"],"corpus_id":row["corpus_id"],"source_document":row["source_document"],"physical_pdf_pages":row["physical_pdf_pages"],"classification":"STATE_ASSERTION_NOT_FORMULA","compared_to_primary_registry":False})
   continue
  normalized=normalize_literal(row["literal_expression"])
  matches=[p for p in primary if normalize_literal(p["expression"])==normalized]
  formulas.append({"source_record_id":row["source_record_id"],"corpus_id":row["corpus_id"],"source_document":row["source_document"],"physical_pdf_pages":row["physical_pdf_pages"],"source_expression":row["literal_expression"],"normalized_expression_sha256":hashlib.sha256(normalized.encode("utf-8")).hexdigest(),"primary_registry_member":False,"relation_status":"EXACT_LITERAL_MATCH_CANDIDATE" if matches else "NO_EXACT_LITERAL_MATCH","candidate_matches":matches,"semantic_identity":"UNKNOWN","declared_related_records":row.get("related_records",[]),"source_version_status":row["version_status"],"source_page_count":source_docs.get(row["source_document"],{}).get("page_count")})
 return {"schema_version":"agent-omega.cross-corpus-formula-concordance/0.3.51","status":"LITERAL_CONCORDANCE_ONLY","primary_registry_count":len(primary),"supplemental_formula_count":len(formulas),"state_assertion_count":len(states),"exact_match_pair_count":sum(len(r["candidate_matches"]) for r in formulas),"unmatched_formula_count":sum(not r["candidate_matches"] for r in formulas),"formula_records":formulas,"state_assertions":states,"policy":["Whitespace is removed; all other glyphs/operators/order are preserved for literal comparison.","An exact literal match is not semantic identity, formula ownership, derivation, or profile compatibility.","Unmatched means no exact literal match in the current primary registry, not absence of a mathematical relationship.","State assertions are excluded from formula concordance.","Primary and supplemental registries remain separate; no source record is merged."]}
def validate_cross_corpus_formula_concordance(data=None):
 x=data if data is not None else build_cross_corpus_formula_concordance()
 supplemental=json.loads(SUPPLEMENTAL.read_text(encoding="utf-8"))
 manifest=json.loads(SOURCE_MANIFEST.read_text(encoding="utf-8"))
 docs={d["filename"]:d for d in manifest["documents"]}
 primary={e.equation_id:e for e in EQUATIONS}
 source_rows={r["source_record_id"]:r for r in supplemental["records"]}
 errors=[];unknown=[];rows=x.get("formula_records",[]);states=x.get("state_assertions",[])
 ids=[r.get("source_record_id") for r in rows]
 if len(ids)!=len(set(ids)):errors.append({"code":"DUPLICATE_SUPPLEMENTAL_FORMULA_ID"})
 expected={k for k,v in source_rows.items() if v["record_kind"]=="FORMULA"}
 if set(ids)!=expected:errors.append({"code":"SUPPLEMENTAL_FORMULA_COVERAGE_MISMATCH"})
 expected_states={k for k,v in source_rows.items() if v["record_kind"]=="STATE_ASSERTION"}
 if {r.get("source_record_id") for r in states}!=expected_states:errors.append({"code":"STATE_ASSERTION_COVERAGE_MISMATCH"})
 pair_count=0;unmatched=0
 for i,r in enumerate(rows):
  loc=f"formula_records[{i}]";src=source_rows.get(r.get("source_record_id"))
  if not src:errors.append({"code":"UNKNOWN_SUPPLEMENTAL_SOURCE_RECORD","location":loc});continue
  if r.get("primary_registry_member") is not False:errors.append({"code":"SUPPLEMENTAL_RECORD_PROMOTED_TO_PRIMARY","location":loc})
  if r.get("corpus_id")!=src.get("corpus_id") or r.get("source_document")!=src.get("source_document") or r.get("physical_pdf_pages")!=src.get("physical_pdf_pages"):errors.append({"code":"SUPPLEMENTAL_SOURCE_LOCATOR_MISMATCH","location":loc})
  doc=docs.get(r.get("source_document"))
  if not doc or doc.get("sha256")!=src.get("pdf_sha256"):errors.append({"code":"SOURCE_DOCUMENT_MANIFEST_MISMATCH","location":loc})
  elif any(p<1 or p>doc["page_count"] for p in r.get("physical_pdf_pages",[])) or r.get("source_page_count")!=doc["page_count"]:errors.append({"code":"SOURCE_PAGE_OUT_OF_RANGE_OR_COUNT_MISMATCH","location":loc})
  normalized=normalize_literal(src["literal_expression"])
  expected_matches=[e for e in EQUATIONS if normalize_literal(e.expression)==normalized]
  actual=[(m.get("formula_id"),m.get("source_document"),m.get("physical_pdf_page")) for m in r.get("candidate_matches",[])]
  wanted=[(e.equation_id,e.source_document,e.pdf_page) for e in expected_matches]
  if actual!=wanted:errors.append({"code":"LITERAL_MATCH_SET_MISMATCH","location":loc,"expected":wanted,"actual":actual})
  if r.get("relation_status")!=("EXACT_LITERAL_MATCH_CANDIDATE" if wanted else "NO_EXACT_LITERAL_MATCH"):errors.append({"code":"RELATION_STATUS_MISMATCH","location":loc})
  if r.get("semantic_identity")!="UNKNOWN":errors.append({"code":"SEMANTIC_IDENTITY_OVERCLAIM","location":loc})
  if r.get("source_expression")!=src["literal_expression"]:errors.append({"code":"SOURCE_EXPRESSION_MUTATED","location":loc})
  if r.get("source_version_status")!="UNVERSIONED_SOURCE_DOCUMENT":errors.append({"code":"SOURCE_VERSION_OVERCLAIM","location":loc})
  if r.get("normalized_expression_sha256")!=hashlib.sha256(normalized.encode("utf-8")).hexdigest():errors.append({"code":"NORMALIZED_EXPRESSION_HASH_MISMATCH","location":loc})
  declared=src.get("related_records",[])
  for rel in declared:
   target=primary.get(rel.get("source_record_id"))
   if rel.get("corpus_id")!="ELEVEN_LAYER_PDFS" or not target:errors.append({"code":"DECLARED_RELATION_TARGET_MISSING","location":loc})
   elif normalize_literal(target.expression)!=normalized:errors.append({"code":"DECLARED_RELATION_NOT_LITERAL_MATCH","location":loc})
   if rel.get("identity_established") is not False or rel.get("relation")!="LITERAL_FORM_MATCH_CANDIDATE_ONLY":errors.append({"code":"DECLARED_RELATION_OVERCLAIMS_IDENTITY","location":loc})
  if len(declared)!=len(wanted):errors.append({"code":"DECLARED_RELATION_COUNT_MISMATCH","location":loc})
  pair_count+=len(wanted);unmatched+=not bool(wanted)
  unknown.append({"code":"CROSS_CORPUS_SEMANTIC_IDENTITY_UNKNOWN","location":loc})
 for i,r in enumerate(states):
  loc=f"state_assertions[{i}]"
  if r.get("classification")!="STATE_ASSERTION_NOT_FORMULA" or r.get("compared_to_primary_registry") is not False:errors.append({"code":"STATE_ASSERTION_PROMOTED_OR_COMPARED","location":loc})
 if x.get("primary_registry_count")!=len(EQUATIONS):errors.append({"code":"PRIMARY_REGISTRY_COUNT_MISMATCH"})
 if x.get("supplemental_formula_count")!=len(rows):errors.append({"code":"FORMULA_COUNT_MISMATCH"})
 if x.get("state_assertion_count")!=len(states):errors.append({"code":"STATE_ASSERTION_COUNT_MISMATCH"})
 if x.get("exact_match_pair_count")!=pair_count:errors.append({"code":"EXACT_MATCH_COUNT_MISMATCH"})
 if x.get("unmatched_formula_count")!=unmatched:errors.append({"code":"UNMATCHED_COUNT_MISMATCH"})
 if x.get("status")!="LITERAL_CONCORDANCE_ONLY":errors.append({"code":"FALSE_SEMANTIC_RESOLUTION_STATE"})
 return {"validator":"agent-omega.cross-corpus-formula-concordance-validation/0.3.51","ok":not errors,"error_count":len(errors),"unknown_count":len(unknown),"primary_registry_count":len(EQUATIONS),"supplemental_formula_count":len(rows),"state_assertion_count":len(states),"exact_match_pair_count":pair_count,"unmatched_formula_count":unmatched,"diagnostics":errors+unknown,"limitations":["Exact literal matching is not semantic equivalence or source identity.","The supplemental PDFs remain unversioned source documents.","No formula is added to or removed from the primary registry."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.add_argument("--summary",action="store_true");a=p.parse_args()
 result=validate_cross_corpus_formula_concordance()
 print(json.dumps({k:v for k,v in result.items() if k!="diagnostics"} if a.summary else result,ensure_ascii=False,indent=2))
 raise SystemExit(0 if result["ok"] else 1)
if __name__=="__main__":main()
