"""Pairwise provenance-difference matrix for exact formula collision groups v0.3.59."""
from __future__ import annotations
import argparse,itertools,json
from .collision_section_audit import build_collision_section_audit
DIMENSIONS=("corpus_id","layer","family","namespace","source_document","physical_pdf_pages","source_section")
def _pair_pattern(a,b):
 if a.get("corpus_id")!=b.get("corpus_id"):return "CROSS_CORPUS"
 if a.get("layer")!=b.get("layer"):return "CROSS_LAYER"
 if a.get("source_document")!=b.get("source_document"):return "CROSS_DOCUMENT_SAME_LAYER"
 if a.get("physical_pdf_pages")!=b.get("physical_pdf_pages"):return "SAME_DOCUMENT_DIFFERENT_PAGE"
 if a.get("source_section")!=b.get("source_section"):return "SAME_PAGE_DIFFERENT_SECTION"
 return "SAME_SOURCE_CONTEXT"
def build_collision_pairwise_provenance_matrix():
 audit=build_collision_section_audit();pairs=[]
 for group in audit["groups"]:
  members=sorted(group["members"],key=lambda m:m["record_key"])
  for a,b in itertools.combinations(members,2):
   differences=[d for d in DIMENSIONS if a.get(d)!=b.get(d)]
   pairs.append({"pair_id":group["collision_id"]+":"+a["record_key"]+"::"+b["record_key"],
    "collision_id":group["collision_id"],"collision_scope":group["collision_scope"],
    "record_a":a,"record_b":b,"differing_dimensions":differences,
    "provenance_pattern":_pair_pattern(a,b),
    "literal_match_status":"EXACT_LITERAL_FINGERPRINT_MATCH",
    "semantic_identity":"UNKNOWN","merge_decision":"NO_MERGE"})
 def counts(field):
  out={}
  for p in pairs:out[p[field]]=out.get(p[field],0)+1
  return dict(sorted(out.items()))
 dim_counts={d:sum(d in p["differing_dimensions"] for p in pairs) for d in DIMENSIONS}
 return {"schema_version":"agent-omega.collision-pairwise-provenance-matrix/0.3.59",
  "status":"PAIRWISE_PROVENANCE_DIFFERENCES_ONLY","collision_group_count":len(audit["groups"]),
  "collision_record_count":audit["collision_record_count"],"pair_count":len(pairs),
  "provenance_pattern_counts":counts("provenance_pattern"),
  "dimension_difference_counts":dim_counts,"pairs":pairs,
  "policy":["Pairs are formed only within an exact normalized literal fingerprint group.",
   "Differing dimensions describe provenance metadata, not semantic or mathematical differences.",
   "All pairs remain semantic UNKNOWN and NO_MERGE.",
   "No source formula, parameter binding or profile conversion is changed."]}
def validate_collision_pairwise_provenance_matrix(data=None):
 x=data if data is not None else build_collision_pairwise_provenance_matrix()
 expected=build_collision_pairwise_provenance_matrix();errors=[];unknown=[];rows=x.get("pairs",[])
 exp={p["pair_id"]:p for p in expected["pairs"]};ids=[p.get("pair_id") for p in rows]
 if len(ids)!=len(set(ids)):errors.append({"code":"DUPLICATE_PAIR_ID"})
 if set(ids)!=set(exp):errors.append({"code":"PAIR_COVERAGE_MISMATCH"})
 for i,p in enumerate(rows):
  loc=f"pairs[{i}]";src=exp.get(p.get("pair_id"))
  if not src:errors.append({"code":"UNKNOWN_PAIR","location":loc});continue
  for key in ("collision_id","collision_scope","record_a","record_b","differing_dimensions","provenance_pattern","literal_match_status"):
   if p.get(key)!=src.get(key):errors.append({"code":"PAIR_PROVENANCE_MISMATCH","location":loc,"field":key})
  if p.get("semantic_identity")!="UNKNOWN" or p.get("merge_decision")!="NO_MERGE":errors.append({"code":"PAIR_SEMANTIC_OR_MERGE_OVERCLAIM","location":loc})
  unknown.append({"code":"PAIR_SEMANTICS_REMAIN_UNKNOWN","location":loc})
 def counts(field):
  out={}
  for p in rows:out[p[field]]=out.get(p[field],0)+1
  return dict(sorted(out.items()))
 dim_counts={d:sum(d in p.get("differing_dimensions",[]) for p in rows) for d in DIMENSIONS}
 if x.get("pair_count")!=len(rows) or x.get("collision_group_count")!=24 or x.get("collision_record_count")!=49:errors.append({"code":"PAIRWISE_SUMMARY_COUNT_MISMATCH"})
 if x.get("provenance_pattern_counts")!=counts("provenance_pattern"):errors.append({"code":"PAIR_PATTERN_COUNTS_MISMATCH"})
 if x.get("dimension_difference_counts")!=dim_counts:errors.append({"code":"PAIR_DIMENSION_COUNTS_MISMATCH"})
 if x.get("status")!="PAIRWISE_PROVENANCE_DIFFERENCES_ONLY":errors.append({"code":"FALSE_SEMANTIC_RESOLUTION_STATE"})
 return {"validator":"agent-omega.collision-pairwise-provenance-validation/0.3.59","ok":not errors,
  "error_count":len(errors),"unknown_count":len(unknown),"collision_group_count":x.get("collision_group_count"),
  "collision_record_count":x.get("collision_record_count"),"pair_count":len(rows),
  "provenance_pattern_counts":counts("provenance_pattern"),"dimension_difference_counts":dim_counts,
  "diagnostics":errors+unknown,"limitations":["Pairwise provenance differences are not semantic differences.","Exact literal fingerprints do not prove equivalence.","No mathematical, dimensional or empirical validity is inferred."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.add_argument("--summary",action="store_true");a=p.parse_args()
 x=build_collision_pairwise_provenance_matrix();v=validate_collision_pairwise_provenance_matrix(x)
 print(json.dumps({**{k:v for k,v in x.items() if k!="pairs"},"validation":v} if a.summary else {"matrix":x,"validation":v},ensure_ascii=False,indent=2))
 raise SystemExit(0 if v["ok"] else 1)
if __name__=="__main__":main()
