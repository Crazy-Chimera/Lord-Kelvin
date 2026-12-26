"""Pairwise source-record decision readiness for duplicate registry candidates v0.3.61."""
from __future__ import annotations
import argparse,json
from pathlib import Path
from .equation_registry import EQUATIONS
ROOT=Path(__file__).parent
OVERLAP=ROOT/"formula_registry_input_overlap_audit_v0.3.59.json"
DEDUP=ROOT/"formula_registry_deduplication_proposal_v0.3.60.json"
def build_duplicate_registry_review_matrix():
 data=json.loads(OVERLAP.read_text(encoding="utf-8"))
 dedup=json.loads(DEDUP.read_text(encoding="utf-8"))
 classes={r["cluster_id"]:r["classification"] for r in dedup["records"]}
 rows=[]
 for cluster in data["records"]:
  a,b=cluster["formula_origins"]
  fields=("formula_family","namespace","source_section")
  differences=[field for field in fields if a.get(field)!=b.get(field)]
  is_rho=cluster["source_document"].startswith("9. P")
  classification=classes[cluster["cluster_id"]]
  rows.append({
   "cluster_id":cluster["cluster_id"],"source_document":cluster["source_document"],
   "physical_pdf_page":cluster["physical_pdf_page"],"literal_expression":cluster["literal_expression"],
   "formula_ids":[a["formula_id"],b["formula_id"]],
   "source_modules":[a["source_module"],b["source_module"]],
   "module_collections":[a["module_collection"],b["module_collection"]],
   "source_page_occurrence_count":cluster["source_page_occurrence_count"],
   "literal_expression_exact_match":True,"same_source_document_and_page":True,
   "formula_family_match":a["formula_family"]==b["formula_family"],
   "namespace_match":a["namespace"]==b["namespace"],
   "source_section_match":a["source_section"]==b["source_section"],
   "metadata_differences":differences,
   "source_section_labels":[a["source_section"],b["source_section"]],
   "formula_families":[a["formula_family"],b["formula_family"]],
   "namespaces":[a["namespace"],b["namespace"]],
   "source_module_docstring_conflict":is_rho,
   "ingestion_pattern":"TWO_MODULE_COLLECTIONS_ONE_PRIMARY_REGISTRY",
   "review_signal":("RHO_APPENDIX_B_DUPLICATE_INGESTION_CANDIDATE_WITH_DOCSTRING_CONFLICT" if is_rho
                    else "PHI_OMEGA2_IDENTICAL_METADATA_DUPLICATE_INGESTION_CANDIDATE"),
   "deduplication_classification":classification,
   "recommended_review":("REVIEW_CANONICAL_ID_OR_ALIAS_POLICY; NO_AUTOMATIC_DELETE" if classification=="EXACT_STRUCTURAL_DUPLICATE_CANDIDATE" else "REVIEW_FAMILY_NAMESPACE_OR_CONSTRUCT_DISTINCTION; RETAIN_BOTH_PENDING_DECISION"),
   "decision_state":"HUMAN_REVIEW_REQUIRED","review_status":"UNREVIEWED",
   "semantic_equivalence":"UNKNOWN","merge_decision":"NO_MERGE"})
 def counts(field):
  out={}
  for r in rows:out[r[field]]=out.get(r[field],0)+1
  return dict(sorted(out.items()))
 return {"schema_version":"agent-omega.duplicate-registry-review-matrix/0.3.61",
  "status":"REVIEW_READINESS_ONLY","primary_registry_count":len(EQUATIONS),
  "candidate_cluster_count":len(rows),"candidate_registry_record_count":sum(len(r["formula_ids"]) for r in rows),
  "source_page_occurrence_count":sum(r["source_page_occurrence_count"] for r in rows),
  "review_signal_counts":counts("review_signal"),
  "deduplication_classification_counts":counts("deduplication_classification"),
  "formula_family_match_count":sum(r["formula_family_match"] for r in rows),
  "namespace_match_count":sum(r["namespace_match"] for r in rows),
  "source_section_match_count":sum(r["source_section_match"] for r in rows),
  "clusters":rows,
  "policy":["A candidate pair is evidence of duplicate registry ingestion, not a decision to delete or merge.",
   "Different IDs, module origins, family labels, namespaces and source-section labels remain visible.",
   "The RHO source-module docstring conflict is recorded as a review signal, not as authorization to remove rows.",
   "The v0.3.60 class (exact structural, semantic alias, or label/construct conflict) is retained as a proposal, not an approval.",
   "The primary 490-row registry is preserved unchanged; human review is required for every cluster.",
   "Semantic equivalence, canonical identity and intended catalogue cardinality remain UNKNOWN."]}
def validate_duplicate_registry_review_matrix(data=None):
 x=data if data is not None else build_duplicate_registry_review_matrix()
 expected=build_duplicate_registry_review_matrix();errors=[];unknown=[];rows=x.get("clusters",[])
 exp={r["cluster_id"]:r for r in expected["clusters"]}
 ids=[r.get("cluster_id") for r in rows]
 if len(ids)!=len(set(ids)):errors.append({"code":"DUPLICATE_CLUSTER_ID"})
 if set(ids)!=set(exp):errors.append({"code":"CANDIDATE_COVERAGE_MISMATCH"})
 for i,r in enumerate(rows):
  loc=f"clusters[{i}]";src=exp.get(r.get("cluster_id"))
  if not src:errors.append({"code":"UNKNOWN_CANDIDATE_CLUSTER","location":loc});continue
  for key in ("source_document","physical_pdf_page","literal_expression","formula_ids","source_modules","module_collections",
              "source_page_occurrence_count","literal_expression_exact_match","same_source_document_and_page",
              "formula_family_match","namespace_match","source_section_match","metadata_differences",
              "source_section_labels","formula_families","namespaces","source_module_docstring_conflict",
              "ingestion_pattern","review_signal","deduplication_classification","recommended_review","decision_state"):
   if r.get(key)!=src.get(key):errors.append({"code":"PAIRWISE_REVIEW_EVIDENCE_MISMATCH","location":loc,"field":key})
  if r.get("source_page_occurrence_count")!=1 or not r.get("literal_expression_exact_match") or not r.get("same_source_document_and_page"):
   errors.append({"code":"SOURCE_OCCURRENCE_NOT_SINGLE_EXACT_MATCH","location":loc})
  if r.get("review_status")!="UNREVIEWED" or r.get("semantic_equivalence")!="UNKNOWN" or r.get("merge_decision")!="NO_MERGE":
   errors.append({"code":"PREMATURE_REVIEW_OR_MERGE_DECISION","location":loc})
  unknown.append({"code":"CANONICAL_IDENTITY_REQUIRES_HUMAN_REVIEW","location":loc})
 def count(field):return sum(r[field] for r in rows)
 def counts(field):
  out={}
  for r in rows:out[r[field]]=out.get(r[field],0)+1
  return dict(sorted(out.items()))
 for key,actual in (("primary_registry_count",len(EQUATIONS)),("candidate_cluster_count",len(rows)),
                    ("candidate_registry_record_count",sum(len(r.get("formula_ids",[])) for r in rows)),
                    ("source_page_occurrence_count",sum(r.get("source_page_occurrence_count",0) for r in rows)),
                    ("formula_family_match_count",count("formula_family_match")),
                    ("namespace_match_count",count("namespace_match")),
                    ("source_section_match_count",count("source_section_match"))):
  if x.get(key)!=actual:errors.append({"code":"SUMMARY_COUNT_MISMATCH","field":key})
 if x.get("review_signal_counts")!=counts("review_signal"):errors.append({"code":"REVIEW_SIGNAL_COUNTS_MISMATCH"})
 if x.get("deduplication_classification_counts")!=counts("deduplication_classification"):errors.append({"code":"DEDUPLICATION_CLASSIFICATION_COUNTS_MISMATCH"})
 if x.get("status")!="REVIEW_READINESS_ONLY":errors.append({"code":"FALSE_DECISION_STATE"})
 return {"validator":"agent-omega.duplicate-registry-review-matrix-validation/0.3.61","ok":not errors,
  "error_count":len(errors),"unknown_count":len(unknown),"candidate_cluster_count":len(rows),
  "candidate_registry_record_count":sum(len(r.get("formula_ids",[])) for r in rows),
  "primary_registry_count":len(EQUATIONS),"formula_family_match_count":count("formula_family_match"),
  "namespace_match_count":count("namespace_match"),"source_section_match_count":count("source_section_match"),
  "review_signal_counts":counts("review_signal"),"deduplication_classification_counts":counts("deduplication_classification"),
  "diagnostics":errors+unknown,
  "limitations":["The validator checks source registry metadata and candidate provenance; it does not adjudicate author intent.",
   "A docstring contradiction is evidence of inconsistent implementation/documentation, not proof of the correct remedy.",
   "No source equation, formula ID, profile binding or registry row is changed."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.add_argument("--summary",action="store_true");a=p.parse_args()
 x=build_duplicate_registry_review_matrix();v=validate_duplicate_registry_review_matrix(x)
 print(json.dumps({**{k:v for k,v in x.items() if k!="clusters"},"validation":v} if a.summary else {"matrix":x,"validation":v},ensure_ascii=False,indent=2))
 raise SystemExit(0 if v["ok"] else 1)
if __name__=="__main__":main()
