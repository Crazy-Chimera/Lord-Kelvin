"""Mechanical human-review queue for duplicate source tuple candidates v0.3.66."""
from __future__ import annotations
import argparse,json
from .candidate_source_tuple_delta_audit import build_candidate_source_tuple_delta_audit
CLASS_ORDER={"EXACT_STRUCTURAL_DUPLICATE_CANDIDATE":0,"SEMANTIC_ALIAS_CANDIDATE":1,"LABEL_OR_CONSTRUCT_CONFLICT_CANDIDATE":2}
TIER_BY_DELTA={2:"T1_MINIMAL_FIELD_DELTA",3:"T2_LOW_FIELD_DELTA",4:"T3_MEDIUM_FIELD_DELTA",5:"T4_HIGH_FIELD_DELTA"}
def build_candidate_review_queue():
 source=build_candidate_source_tuple_delta_audit()
 rows=[]
 for p in source["pairs"]:
  count=p["different_field_count"]
  rows.append({
   "cluster_id":p["cluster_id"],"formula_ids":p["formula_ids"],
   "source_modules":p["source_modules"],"module_collections":p["module_collections"],
   "source_row_lines":p["source_row_lines"],
   "deduplication_classification":p["deduplication_classification"],
   "different_field_count":count,"different_fields":p["different_fields"],
   "field_deltas":p["field_deltas"],"review_tier":TIER_BY_DELTA.get(count,"TIER_UNCLASSIFIED"),
   "review_order_basis":"ASCENDING_LITERAL_SOURCE_TUPLE_FIELD_DIFFERENCE_COUNT",
   "review_status":"UNREVIEWED","semantic_equivalence":"UNKNOWN",
   "canonical_id_decision":"UNKNOWN","migration_decision":"NOT_AUTHORIZED"})
 rows.sort(key=lambda r:(r["different_field_count"],CLASS_ORDER.get(r["deduplication_classification"],99),r["cluster_id"]))
 for i,r in enumerate(rows,1):r["review_sequence_rank"]=i
 def counts(field):
  out={}
  for r in rows:out[r[field]]=out.get(r[field],0)+1
  return dict(sorted(out.items()))
 distribution={}
 for r in rows:
  k=str(r["different_field_count"]);distribution[k]=distribution.get(k,0)+1
 return {"schema_version":"agent-omega.candidate-review-queue/0.3.66",
  "status":"MECHANICAL_REVIEW_ORDER_ONLY","primary_registry_count":source["primary_registry_count"],
  "candidate_pair_count":len(rows),"candidate_source_row_count":2*len(rows),
  "pairwise_difference_count_distribution":dict(sorted(distribution.items(),key=lambda x:int(x[0]))),
  "review_tier_counts":counts("review_tier"),
  "deduplication_classification_counts":counts("deduplication_classification"),
  "review_queue":rows,
  "policy":["Review order is based only on the count of literal source-tuple field differences; it is not a semantic confidence or risk score.",
   "Pairs with fewer field differences are listed first to make source review easier, not because they are more likely to be duplicates.",
   "The prior deduplication class is retained as a proposal label and does not determine the review outcome.",
   "All pairs remain UNREVIEWED / semantic UNKNOWN / canonical UNKNOWN / migration NOT_AUTHORIZED.",
   "No source tuple, formula ID, profile binding, registry record or runtime behavior is modified."]}
def validate_candidate_review_queue(data=None):
 x=data if data is not None else build_candidate_review_queue()
 expected=build_candidate_review_queue();errors=[];unknown=[];rows=x.get("review_queue",[])
 exp={r["cluster_id"]:r for r in expected["review_queue"]};ids=[r.get("cluster_id") for r in rows]
 if len(ids)!=len(set(ids)):errors.append({"code":"DUPLICATE_REVIEW_QUEUE_CLUSTER"})
 if ids!=[r["cluster_id"] for r in expected["review_queue"]]:errors.append({"code":"REVIEW_SEQUENCE_ORDER_MISMATCH"})
 if set(ids)!=set(exp):errors.append({"code":"REVIEW_QUEUE_COVERAGE_MISMATCH"})
 for i,r in enumerate(rows):
  loc=f"review_queue[{i}]";src=exp.get(r.get("cluster_id"))
  if not src:errors.append({"code":"UNKNOWN_REVIEW_QUEUE_CLUSTER","location":loc});continue
  if r!=src:errors.append({"code":"REVIEW_QUEUE_RECORD_MISMATCH","location":loc})
  if r.get("review_status")!="UNREVIEWED" or r.get("semantic_equivalence")!="UNKNOWN" or r.get("canonical_id_decision")!="UNKNOWN" or r.get("migration_decision")!="NOT_AUTHORIZED":
   errors.append({"code":"PREMATURE_REVIEW_OR_MIGRATION_DECISION","location":loc})
  unknown.append({"code":"SEMANTIC_DECISION_REQUIRES_HUMAN_REVIEW","location":loc})
 distribution={}
 for r in rows:
  k=str(r["different_field_count"]);distribution[k]=distribution.get(k,0)+1
 distribution=dict(sorted(distribution.items(),key=lambda x:int(x[0])))
 def counts(field):
  out={}
  for r in rows:out[r[field]]=out.get(r[field],0)+1
  return dict(sorted(out.items()))
 for key,actual in (("primary_registry_count",expected["primary_registry_count"]),("candidate_pair_count",len(rows)),
  ("candidate_source_row_count",2*len(rows)),("pairwise_difference_count_distribution",distribution),
  ("review_tier_counts",counts("review_tier")),("deduplication_classification_counts",counts("deduplication_classification"))):
  if x.get(key)!=actual:errors.append({"code":"REVIEW_QUEUE_SUMMARY_MISMATCH","field":key})
 if x.get("status")!="MECHANICAL_REVIEW_ORDER_ONLY":errors.append({"code":"FALSE_REVIEW_OR_MIGRATION_STATE"})
 if x.get("primary_registry_count")!=490:errors.append({"code":"PRIMARY_REGISTRY_CARDINALITY_CHANGED"})
 return {"validator":"agent-omega.candidate-review-queue-validation/0.3.66",
  "ok":not errors,"error_count":len(errors),"unknown_count":len(unknown),
  "candidate_pair_count":len(rows),"candidate_source_row_count":2*len(rows),
  "pairwise_difference_count_distribution":distribution,"review_tier_counts":counts("review_tier"),
  "diagnostics":errors+unknown,
  "limitations":["The queue orders source-record review; it does not rank semantic equivalence or deletion likelihood.",
   "All evidence is inherited from the AST source-row and tuple-delta audits.",
   "No merge, alias, deletion, canonicalization or migration is performed."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.add_argument("--summary",action="store_true");a=p.parse_args()
 x=build_candidate_review_queue();v=validate_candidate_review_queue(x)
 print(json.dumps({**{k:v for k,v in x.items() if k!="review_queue"},"validation":v} if a.summary else {"queue":x,"validation":v},ensure_ascii=False,indent=2))
 raise SystemExit(0 if v["ok"] else 1)
if __name__=="__main__":main()
