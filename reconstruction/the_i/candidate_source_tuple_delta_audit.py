"""Field-by-field source tuple delta audit for duplicate formula candidates v0.3.65."""
from __future__ import annotations
import argparse,json
from .candidate_source_row_identity_audit import build_candidate_source_row_identity_audit
FIELDS=("layer_key","local_key","formula_family","literal_expression","physical_pdf_page","source_section","namespace","source_note")
def build_candidate_source_tuple_delta_audit():
 identity=build_candidate_source_row_identity_audit()
 pairs=[]
 for pair in identity["pairs"]:
  a,b=pair["origins"]
  deltas={field:{"left":a.get(field),"right":b.get(field),"different":a.get(field)!=b.get(field)} for field in FIELDS}
  pairs.append({"cluster_id":pair["cluster_id"],"formula_ids":[a["formula_id"],b["formula_id"]],
   "source_modules":[a["source_module"],b["source_module"]],
   "module_collections":[a["module_collection"],b["module_collection"]],
   "deduplication_classification":pair["deduplication_classification"],
   "field_deltas":deltas,
   "different_field_count":sum(v["different"] for v in deltas.values()),
   "different_fields":[k for k,v in deltas.items() if v["different"]],
   "source_row_lines":[a["source_row_line"],b["source_row_line"]],
   "semantic_equivalence":"UNKNOWN","canonical_id":"UNKNOWN",
   "migration_decision":"NOT_AUTHORIZED","review_status":"UNREVIEWED"})
 counts={field:sum(p["field_deltas"][field]["different"] for p in pairs) for field in FIELDS}
 return {"schema_version":"agent-omega.candidate-source-tuple-delta-audit/0.3.65",
  "status":"SOURCE_TUPLE_FIELD_DIFFERENCE_ONLY","primary_registry_count":identity["primary_registry_count"],
  "candidate_pair_count":len(pairs),"candidate_source_row_count":2*len(pairs),
  "tuple_field_count":len(FIELDS),"field_difference_counts":counts,
  "pairwise_difference_count_distribution":{str(n):sum(p["different_field_count"]==n for p in pairs) for n in sorted({p["different_field_count"] for p in pairs})},
  "pairs":pairs,
  "policy":["Each field delta is a literal comparison of two AST-extracted source tuples already resolved by v0.3.64.",
   "Different tuple fields establish source-record distinction, not semantic distinction or equivalence.",
   "The qualified formula IDs, local keys, module origins and source notes remain unchanged.",
   "No canonical ID, alias, merge, deletion or migration decision is made.",
   "All semantic equivalence and author-intent questions remain UNKNOWN."]}
def validate_candidate_source_tuple_delta_audit(data=None):
 x=data if data is not None else build_candidate_source_tuple_delta_audit()
 expected=build_candidate_source_tuple_delta_audit();errors=[];unknown=[];pairs=x.get("pairs",[])
 exp={p["cluster_id"]:p for p in expected["pairs"]};ids=[p.get("cluster_id") for p in pairs]
 if len(ids)!=len(set(ids)):errors.append({"code":"DUPLICATE_CANDIDATE_PAIR"})
 if set(ids)!=set(exp):errors.append({"code":"CANDIDATE_PAIR_COVERAGE_MISMATCH"})
 for i,p in enumerate(pairs):
  loc=f"pairs[{i}]";src=exp.get(p.get("cluster_id"))
  if not src:errors.append({"code":"UNKNOWN_CANDIDATE_PAIR","location":loc});continue
  for key in ("formula_ids","source_modules","module_collections","deduplication_classification","field_deltas",
              "different_field_count","different_fields","source_row_lines"):
   if p.get(key)!=src.get(key):errors.append({"code":"SOURCE_TUPLE_DELTA_MISMATCH","location":loc,"field":key})
  if p.get("semantic_equivalence")!="UNKNOWN" or p.get("canonical_id")!="UNKNOWN" or p.get("migration_decision")!="NOT_AUTHORIZED" or p.get("review_status")!="UNREVIEWED":
   errors.append({"code":"PREMATURE_SEMANTIC_OR_MIGRATION_DECISION","location":loc})
  unknown.append({"code":"SEMANTIC_EQUIVALENCE_AND_AUTHOR_INTENT_UNKNOWN","location":loc})
 counts={field:sum(p["field_deltas"][field]["different"] for p in pairs) for field in FIELDS}
 distribution={str(n):sum(p["different_field_count"]==n for p in pairs) for n in sorted({p["different_field_count"] for p in pairs})}
 for key,actual in (("primary_registry_count",expected["primary_registry_count"]),("candidate_pair_count",len(pairs)),
  ("candidate_source_row_count",2*len(pairs)),("tuple_field_count",len(FIELDS))):
  if x.get(key)!=actual:errors.append({"code":"SUMMARY_COUNT_MISMATCH","field":key})
 if x.get("field_difference_counts")!=counts:errors.append({"code":"FIELD_DIFFERENCE_COUNTS_MISMATCH"})
 if x.get("pairwise_difference_count_distribution")!=distribution:errors.append({"code":"PAIRWISE_DIFFERENCE_DISTRIBUTION_MISMATCH"})
 if x.get("status")!="SOURCE_TUPLE_FIELD_DIFFERENCE_ONLY":errors.append({"code":"FALSE_SEMANTIC_RESOLUTION_STATE"})
 if x.get("primary_registry_count")!=490:errors.append({"code":"PRIMARY_REGISTRY_CARDINALITY_CHANGED"})
 return {"validator":"agent-omega.candidate-source-tuple-delta-validation/0.3.65","ok":not errors,
  "error_count":len(errors),"unknown_count":len(unknown),"candidate_pair_count":len(pairs),
  "candidate_source_row_count":2*len(pairs),"field_difference_counts":counts,
  "pairwise_difference_count_distribution":distribution,"diagnostics":errors+unknown,
  "limitations":["This is exact tuple-field comparison, not semantic analysis.",
   "No field is normalized or inferred; differences preserve literal source metadata.",
   "No source equation, formula ID, registry record or runtime behavior is modified."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.add_argument("--summary",action="store_true");a=p.parse_args()
 x=build_candidate_source_tuple_delta_audit();v=validate_candidate_source_tuple_delta_audit(x)
 print(json.dumps({**{k:v for k,v in x.items() if k!="pairs"},"validation":v} if a.summary else {"audit":x,"validation":v},ensure_ascii=False,indent=2))
 raise SystemExit(0 if v["ok"] else 1)
if __name__=="__main__":main()
