"""Duplicate registry entry candidate matrix from physical source-page occurrences v0.3.60."""
from __future__ import annotations
import argparse,hashlib,json,re,unicodedata
from pathlib import Path
from .equation_registry import EQUATIONS
from .source_document_manifest import BASE as SOURCE_MANIFEST
from .collision_pairwise_provenance import build_collision_pairwise_provenance_matrix
BASE=Path(__file__).with_name("formula_source_occurrence_audit_v0.3.58.json")
def _norm(s):return unicodedata.normalize("NFC",re.sub(r"\s+","",s))
def _classify_sections(sections):
 numeric=[bool(re.search(r"/\s*\d+\s*$",s)) for s in sections]
 if len(sections)>1 and any(numeric) and not all(numeric):return "APPENDIX_NUMBER_VS_NAME_LABELS"
 if len(set(sections))==1:return "SAME_SECTION_LABEL"
 return "MULTIPLE_SECTION_LABELS"
def build_duplicate_registry_candidate_matrix():
 source=json.loads(BASE.read_text(encoding="utf-8"))
 manifest=json.loads(SOURCE_MANIFEST.read_text(encoding="utf-8"))
 docs={d["filename"]:d for d in manifest["documents"]}
 formulas={e.equation_id:e for e in EQUATIONS}
 pairs=build_collision_pairwise_provenance_matrix()
 pair_hashes={p["collision_id"] for p in pairs["pairs"]}
 rows=[]
 for cluster in source["records"]:
  members=[]
  for fid in cluster["formula_ids"]:
   e=formulas.get(fid)
   members.append({"formula_id":fid,"layer_id":e.layer_id if e else None,
    "family":e.family if e else None,"namespace":e.namespace if e else None,
    "source_document":e.source_document if e else None,"physical_pdf_page":e.pdf_page if e else None,
    "source_section":e.source_section if e else None,"expression":e.expression if e else None,
    "normalized_expression_sha256":hashlib.sha256(_norm(e.expression).encode("utf-8")).hexdigest() if e else None})
  sections=cluster["source_sections"]
  layers=sorted({m["layer_id"] for m in members if m["layer_id"]})
  doc=docs.get(cluster["source_document"],{})
  rows.append({"cluster_id":cluster["cluster_id"],"source_document":cluster["source_document"],
   "physical_pdf_page":cluster["physical_pdf_page"],"source_pdf_sha256":cluster["source_pdf_sha256"],
   "source_page_raw_sha256":cluster["source_page_raw_sha256"],
   "source_page_normalized_sha256":cluster["source_page_normalized_sha256"],
   "source_page_extracted_char_count":cluster["source_page_extracted_char_count"],
   "formula_ids":cluster["formula_ids"],"source_sections":sections,
   "literal_expression":cluster["literal_expression"],
   "normalized_expression_sha256":cluster["normalized_expression_sha256"],
   "registry_record_count":cluster["registry_record_count"],
   "source_page_occurrence_count":cluster["source_page_occurrence_count"],
   "members":members,"layer_scope":"SAME_LAYER" if len(layers)==1 else "MULTIPLE_LAYERS",
   "section_label_pattern":_classify_sections(sections),
   "source_document_manifest_match":bool(doc and doc.get("sha256")==cluster["source_pdf_sha256"]),
   "pairwise_collision_group_present":cluster["normalized_expression_sha256"] in pair_hashes,
   "candidate_class":"DUPLICATE_REGISTRY_ENTRY_CANDIDATE",
   "review_priority":"HIGH","review_status":"UNREVIEWED",
   "semantic_equivalence":"UNKNOWN","merge_decision":"NO_MERGE"})
 def counts(field):
  out={}
  for r in rows:out[r[field]]=out.get(r[field],0)+1
  return dict(sorted(out.items()))
 return {"schema_version":"agent-omega.duplicate-registry-entry-candidate-matrix/0.3.60",
  "status":"REVIEW_CANDIDATES_ONLY","cluster_count":len(rows),
  "registry_record_count":sum(r["registry_record_count"] for r in rows),
  "source_literal_occurrence_count":sum(r["source_page_occurrence_count"] for r in rows),
  "source_document_counts":counts("source_document"),"section_label_pattern_counts":counts("section_label_pattern"),
  "layer_scope_counts":counts("layer_scope"),"clusters":rows,
  "policy":["A cluster is a candidate when multiple registry IDs map to one normalized literal occurrence on one physical source page.",
   "Different source-section labels and formula IDs are preserved verbatim.",
   "Candidate status does not authorize deletion, merging, aliasing or re-keying.",
   "Semantic equivalence remains UNKNOWN; human source review is required."]}
def validate_duplicate_registry_candidate_matrix(data=None):
 x=data if data is not None else build_duplicate_registry_candidate_matrix()
 source=json.loads(BASE.read_text(encoding="utf-8"));manifest=json.loads(SOURCE_MANIFEST.read_text(encoding="utf-8"))
 docs={d["filename"]:d for d in manifest["documents"]};formulas={e.equation_id:e for e in EQUATIONS}
 expected_matrix=build_duplicate_registry_candidate_matrix()
 errors=[];unknown=[];rows=x.get("clusters",[]);expected={r["cluster_id"]:r for r in source["records"]};expected_matrix_rows={r["cluster_id"]:r for r in expected_matrix["clusters"]}
 ids=[r.get("cluster_id") for r in rows]
 if len(ids)!=len(set(ids)):errors.append({"code":"DUPLICATE_CLUSTER_ID"})
 if set(ids)!=set(expected):errors.append({"code":"SOURCE_CLUSTER_COVERAGE_MISMATCH"})
 for i,r in enumerate(rows):
  loc=f"clusters[{i}]";src=expected.get(r.get("cluster_id"))
  if not src:errors.append({"code":"UNKNOWN_SOURCE_CLUSTER","location":loc});continue
  if r.get("source_document")!=src["source_document"] or r.get("physical_pdf_page")!=src["physical_pdf_page"]:errors.append({"code":"SOURCE_LOCATOR_MUTATION","location":loc})
  doc=docs.get(r["source_document"])
  if not doc or doc.get("sha256")!=r.get("source_pdf_sha256") or not (1<=r["physical_pdf_page"]<=doc["page_count"]):errors.append({"code":"SOURCE_MANIFEST_OR_PAGE_MISMATCH","location":loc})
  if r.get("formula_ids")!=src["formula_ids"] or r.get("source_sections")!=src["source_sections"]:errors.append({"code":"FORMULA_ID_OR_SECTION_SET_MUTATION","location":loc})
  if r.get("registry_record_count")!=len(src["formula_ids"]) or r.get("source_page_occurrence_count")!=1:errors.append({"code":"DUPLICATE_CANDIDATE_COUNT_MISMATCH","location":loc})
  if r.get("normalized_expression_sha256")!=src["normalized_expression_sha256"]:errors.append({"code":"SOURCE_EXPRESSION_FINGERPRINT_MISMATCH","location":loc})
  expected_row=expected_matrix_rows.get(r.get("cluster_id"),{})
  for field in ("source_page_raw_sha256","source_page_normalized_sha256","source_page_extracted_char_count","literal_expression","members","layer_scope","section_label_pattern","source_document_manifest_match","pairwise_collision_group_present"):
   if r.get(field)!=expected_row.get(field):errors.append({"code":"SOURCE_OCCURRENCE_EVIDENCE_MISMATCH","location":loc,"field":field})
  if not r.get("source_document_manifest_match") or not r.get("pairwise_collision_group_present"):errors.append({"code":"SOURCE_OR_PAIRWISE_CROSSCHECK_FAILED","location":loc})
  for m in r.get("members",[]):
   e=formulas.get(m.get("formula_id"))
   if not e:errors.append({"code":"FORMULA_ID_NOT_IN_REGISTRY","location":loc})
   elif (m.get("source_document"),m.get("physical_pdf_page"),m.get("layer_id"),m.get("source_section"))!=(e.source_document,e.pdf_page,e.layer_id,e.source_section):errors.append({"code":"FORMULA_MEMBER_LOCATOR_MISMATCH","location":loc,"formula_id":m.get("formula_id")})
   elif hashlib.sha256(_norm(e.expression).encode("utf-8")).hexdigest()!=r["normalized_expression_sha256"]:errors.append({"code":"FORMULA_EXPRESSION_MISMATCH","location":loc,"formula_id":m.get("formula_id")})
  if r.get("candidate_class")!="DUPLICATE_REGISTRY_ENTRY_CANDIDATE" or r.get("review_priority")!="HIGH":errors.append({"code":"CANDIDATE_CLASS_OR_PRIORITY_MUTATION","location":loc})
  if r.get("review_status")!="UNREVIEWED" or r.get("semantic_equivalence")!="UNKNOWN" or r.get("merge_decision")!="NO_MERGE":errors.append({"code":"UNSUPPORTED_DECISION_OR_SEMANTIC_CLAIM","location":loc})
  unknown.append({"code":"DUPLICATE_REGISTRY_CANDIDATE_REQUIRES_HUMAN_REVIEW","location":loc})
 def counts(field):
  out={}
  for r in rows:out[r[field]]=out.get(r[field],0)+1
  return dict(sorted(out.items()))
 if x.get("cluster_count")!=len(rows) or x.get("registry_record_count")!=sum(r["registry_record_count"] for r in rows) or x.get("source_literal_occurrence_count")!=sum(r["source_page_occurrence_count"] for r in rows):errors.append({"code":"CANDIDATE_MATRIX_SUMMARY_MISMATCH"})
 if x.get("source_document_counts")!=counts("source_document") or x.get("section_label_pattern_counts")!=counts("section_label_pattern") or x.get("layer_scope_counts")!=counts("layer_scope"):errors.append({"code":"CANDIDATE_MATRIX_TOPOLOGY_COUNTS_MISMATCH"})
 if x.get("status")!="REVIEW_CANDIDATES_ONLY":errors.append({"code":"FALSE_DECISION_STATE"})
 return {"validator":"agent-omega.duplicate-registry-entry-candidate-validation/0.3.60","ok":not errors,
  "error_count":len(errors),"unknown_count":len(unknown),"cluster_count":len(rows),
  "registry_record_count":sum(r.get("registry_record_count",0) for r in rows),
  "source_literal_occurrence_count":sum(r.get("source_page_occurrence_count",0) for r in rows),
  "section_label_pattern_counts":counts("section_label_pattern"),
  "diagnostics":errors+unknown,
  "limitations":["Candidate classification is not a deletion or merge decision.","Source-page occurrence counts derive from local extracted text; CI validates recorded metadata and does not re-extract PDFs.","No mathematical or empirical validity is inferred."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.add_argument("--summary",action="store_true");a=p.parse_args()
 x=build_duplicate_registry_candidate_matrix();v=validate_duplicate_registry_candidate_matrix(x)
 print(json.dumps({**{k:v for k,v in x.items() if k!="clusters"},"validation":v} if a.summary else {"matrix":x,"validation":v},ensure_ascii=False,indent=2))
 raise SystemExit(0 if v["ok"] else 1)
if __name__=="__main__":main()
