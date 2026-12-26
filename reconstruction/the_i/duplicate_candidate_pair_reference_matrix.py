"""Pairwise reference-impact matrix for duplicate formula-ID candidates v0.3.63."""
from __future__ import annotations
import argparse,json
from pathlib import Path
from .candidate_reference_impact_audit import build_candidate_reference_impact_audit
ROOT=Path(__file__).parent
OVERLAP=ROOT/"formula_registry_input_overlap_audit_v0.3.59.json"
DEDUP=ROOT/"formula_registry_deduplication_proposal_v0.3.60.json"
def build_duplicate_candidate_pair_reference_matrix():
 overlap=json.loads(OVERLAP.read_text(encoding="utf-8"))
 dedup=json.loads(DEDUP.read_text(encoding="utf-8"))
 classes={r["cluster_id"]:r["classification"] for r in dedup["records"]}
 audit=build_candidate_reference_impact_audit()
 by_id={r["formula_id"]:r for r in audit["candidates"]}
 pairs=[]
 for cluster in overlap["records"]:
  origins=cluster["formula_origins"]
  if len(origins)!=2:continue
  left,right=origins
  l=by_id[left["formula_id"]];r=by_id[right["formula_id"]]
  def project(record):
   kinds={}
   for ref in record["references"]:
    key=ref["reference_kind"];kinds[key]=kinds.get(key,0)+ref["occurrence_count"]
   return {"formula_id":record["formula_id"],"reference_occurrence_count":record["reference_occurrence_count"],
    "reference_file_count":record["reference_file_count"],"category_occurrence_counts":record["category_occurrence_counts"],
    "reference_kind_occurrence_counts":dict(sorted(kinds.items())),
    "referenced_paths":sorted({ref["path"] for ref in record["references"]}),
    "source_definition_paths":sorted({ref["path"] for ref in record["references"] if ref["category"]=="SOURCE_DEFINITION"})}
  lp,rp=project(l),project(r)
  shared=sorted(set(lp["referenced_paths"]) & set(rp["referenced_paths"]))
  pairs.append({"cluster_id":cluster["cluster_id"],"source_document":cluster["source_document"],
   "physical_pdf_page":cluster["physical_pdf_page"],"literal_expression":cluster["literal_expression"],
   "deduplication_classification":classes[cluster["cluster_id"]],
   "left":lp,"right":rp,"shared_reference_paths":shared,
   "distinct_reference_path_count":len(set(lp["referenced_paths"])|set(rp["referenced_paths"])),
   "combined_reference_occurrence_count":lp["reference_occurrence_count"]+rp["reference_occurrence_count"],
   "combined_source_definition_reference_count":lp["category_occurrence_counts"].get("SOURCE_DEFINITION",0)+rp["category_occurrence_counts"].get("SOURCE_DEFINITION",0),
   "combined_non_source_definition_reference_count":sum(v for k,v in lp["category_occurrence_counts"].items() if k!="SOURCE_DEFINITION")+sum(v for k,v in rp["category_occurrence_counts"].items() if k!="SOURCE_DEFINITION"),
   "canonical_id_decision":"UNKNOWN","migration_decision":"NOT_AUTHORIZED","review_status":"UNREVIEWED"})
 def counts(field):
  out={}
  for p in pairs:out[p[field]]=out.get(p[field],0)+1
  return dict(sorted(out.items()))
 return {"schema_version":"agent-omega.duplicate-candidate-pair-reference-matrix/0.3.63",
  "status":"PAIRWISE_REFERENCE_IMPACT_ONLY","candidate_pair_count":len(pairs),
  "candidate_formula_id_count":sum(2 for p in pairs),"reference_occurrence_count":sum(p["combined_reference_occurrence_count"] for p in pairs),
  "source_definition_reference_count":sum(p["combined_source_definition_reference_count"] for p in pairs),
  "non_source_definition_reference_count":sum(p["combined_non_source_definition_reference_count"] for p in pairs),
  "deduplication_classification_counts":counts("deduplication_classification"),
  "pairs":pairs,"policy":["Reference counts are literal full-ID or source-module-local-ID matches; they are not executable reachability.",
   "Shared file paths do not mean the same code path consumes both IDs.",
   "The v0.3.60 class is preserved as a proposal and does not decide canonical identity.",
   "No ID is renamed, aliased, removed, migrated or merged; all decisions remain human-review required."]}
def validate_duplicate_candidate_pair_reference_matrix(data=None):
 x=data if data is not None else build_duplicate_candidate_pair_reference_matrix()
 expected=build_duplicate_candidate_pair_reference_matrix();errors=[];unknown=[];rows=x.get("pairs",[])
 exp={p["cluster_id"]:p for p in expected["pairs"]};ids=[p.get("cluster_id") for p in rows]
 if len(ids)!=len(set(ids)):errors.append({"code":"DUPLICATE_PAIR_ID"})
 if set(ids)!=set(exp):errors.append({"code":"PAIR_COVERAGE_MISMATCH"})
 for i,p in enumerate(rows):
  loc=f"pairs[{i}]";src=exp.get(p.get("cluster_id"))
  if not src:errors.append({"code":"UNKNOWN_PAIR","location":loc});continue
  for key in ("source_document","physical_pdf_page","literal_expression","deduplication_classification","left","right",
              "shared_reference_paths","distinct_reference_path_count","combined_reference_occurrence_count",
              "combined_source_definition_reference_count","combined_non_source_definition_reference_count"):
   if p.get(key)!=src.get(key):errors.append({"code":"PAIR_REFERENCE_IMPACT_MISMATCH","location":loc,"field":key})
  if p.get("canonical_id_decision")!="UNKNOWN" or p.get("migration_decision")!="NOT_AUTHORIZED" or p.get("review_status")!="UNREVIEWED":
   errors.append({"code":"PREMATURE_CANONICAL_OR_MIGRATION_DECISION","location":loc})
  unknown.append({"code":"PAIR_CANONICAL_IDENTITY_REQUIRES_HUMAN_REVIEW","location":loc})
 def total(field):return sum(p[field] for p in rows)
 def counts(field):
  out={}
  for p in rows:out[p[field]]=out.get(p[field],0)+1
  return dict(sorted(out.items()))
 for key,actual in (("candidate_pair_count",len(rows)),("candidate_formula_id_count",2*len(rows)),
  ("reference_occurrence_count",total("combined_reference_occurrence_count")),
  ("source_definition_reference_count",total("combined_source_definition_reference_count")),
  ("non_source_definition_reference_count",total("combined_non_source_definition_reference_count"))):
  if x.get(key)!=actual:errors.append({"code":"PAIR_REFERENCE_SUMMARY_MISMATCH","field":key})
 if x.get("deduplication_classification_counts")!=counts("deduplication_classification"):errors.append({"code":"PAIR_CLASS_COUNT_MISMATCH"})
 if x.get("status")!="PAIRWISE_REFERENCE_IMPACT_ONLY":errors.append({"code":"FALSE_MIGRATION_STATE"})
 return {"validator":"agent-omega.duplicate-candidate-pair-reference-matrix-validation/0.3.63",
  "ok":not errors,"error_count":len(errors),"unknown_count":len(unknown),
  "candidate_pair_count":len(rows),"candidate_formula_id_count":2*len(rows),
  "reference_occurrence_count":total("combined_reference_occurrence_count"),
  "source_definition_reference_count":total("combined_source_definition_reference_count"),
  "non_source_definition_reference_count":total("combined_non_source_definition_reference_count"),
  "deduplication_classification_counts":counts("deduplication_classification"),
  "diagnostics":errors+unknown,
  "limitations":["Text references are not executable dependency edges or reachability proofs.",
   "This matrix does not decide canonical IDs or migration policy.","No formula registry mutation is performed."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.add_argument("--summary",action="store_true");a=p.parse_args()
 x=build_duplicate_candidate_pair_reference_matrix();v=validate_duplicate_candidate_pair_reference_matrix(x)
 print(json.dumps({**{k:v for k,v in x.items() if k!="pairs"},"validation":v} if a.summary else {"matrix":x,"validation":v},ensure_ascii=False,indent=2))
 raise SystemExit(0 if v["ok"] else 1)
if __name__=="__main__":main()
