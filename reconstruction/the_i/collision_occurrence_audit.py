"""Collision occurrence topology and literal expression audit v0.3.57."""
from __future__ import annotations
import argparse,hashlib,json
from .formula_collision_review import build_formula_collision_review
from .formula_fingerprint_index import normalize_expression
def _pattern(group):
 if group["collision_scope"]=="CROSS_CORPUS":return "CROSS_CORPUS"
 if len(group["source_documents"])>1:
  return "CROSS_LAYER_MULTI_DOCUMENT" if len(group["layers"])>1 else "MULTI_DOCUMENT_SAME_LAYER"
 pages={p for m in group["members"] for p in m["physical_pdf_pages"]}
 return "SAME_DOCUMENT_SAME_PAGE" if len(pages)==1 else "SAME_DOCUMENT_MULTIPLE_PAGES"
def build_collision_occurrence_audit():
 review=build_formula_collision_review();rows=[]
 for group in review["groups"]:
  expressions=[m["literal_expression"] for m in group["members"]]
  normalized={normalize_expression(x) for x in expressions}
  rows.append({"collision_id":group["collision_id"],"collision_scope":group["collision_scope"],
   "occurrence_pattern":_pattern(group),"member_count":group["member_count"],
   "normalized_expression":next(iter(normalized)),
   "normalized_expression_sha256":hashlib.sha256(next(iter(normalized)).encode("utf-8")).hexdigest(),
   "raw_expression_variant_count":len(set(expressions)),
   "source_documents":group["source_documents"],"layers":group["layers"],
   "members":group["members"],"literal_match_state":"EXACT_AFTER_NFC_WHITESPACE_REMOVAL",
   "review_status":"UNREVIEWED","semantic_equivalence":"UNKNOWN","merge_decision":"NO_MERGE"})
 counts={}
 for r in rows:counts[r["occurrence_pattern"]]=counts.get(r["occurrence_pattern"],0)+1
 return {"schema_version":"agent-omega.collision-occurrence-audit/0.3.57",
  "status":"LITERAL_OCCURRENCE_TOPOLOGY_ONLY","collision_group_count":len(rows),
  "collision_record_count":sum(r["member_count"] for r in rows),
  "occurrence_pattern_counts":dict(sorted(counts.items())),
  "groups":rows,"policy":["Literal expressions are compared after NFC and whitespace removal only.",
   "Occurrence pattern classifies source location topology, not meaning or validity.",
   "All source formula IDs and source locators remain separate; no merge is performed.",
   "Semantic equivalence remains UNKNOWN and review status remains UNREVIEWED."]}
def validate_collision_occurrence_audit(data=None):
 x=data if data is not None else build_collision_occurrence_audit()
 expected=build_collision_occurrence_audit();errors=[];unknown=[];rows=x.get("groups",[])
 exp={r["collision_id"]:r for r in expected["groups"]}
 ids=[r.get("collision_id") for r in rows]
 if len(ids)!=len(set(ids)):errors.append({"code":"DUPLICATE_COLLISION_ID"})
 if set(ids)!=set(exp):errors.append({"code":"COLLISION_COVERAGE_MISMATCH"})
 counts={}
 for i,r in enumerate(rows):
  loc=f"groups[{i}]";src=exp.get(r.get("collision_id"))
  if not src:errors.append({"code":"UNKNOWN_COLLISION_GROUP","location":loc});continue
  for key in ("collision_scope","occurrence_pattern","member_count","normalized_expression","normalized_expression_sha256","raw_expression_variant_count","source_documents","layers","members"):
   if r.get(key)!=src.get(key):errors.append({"code":"COLLISION_OCCURRENCE_FIELD_MISMATCH","location":loc,"field":key})
  normalized={normalize_expression(m["literal_expression"]) for m in r.get("members",[])}
  if len(normalized)!=1:errors.append({"code":"LITERAL_EXPRESSION_VARIANTS_NOT_EQUAL","location":loc})
  if r.get("literal_match_state")!="EXACT_AFTER_NFC_WHITESPACE_REMOVAL":errors.append({"code":"LITERAL_MATCH_STATE_OVERCLAIM","location":loc})
  if r.get("review_status")!="UNREVIEWED" or r.get("semantic_equivalence")!="UNKNOWN" or r.get("merge_decision")!="NO_MERGE":errors.append({"code":"SEMANTIC_OR_MERGE_OVERCLAIM","location":loc})
  counts[r["occurrence_pattern"]]=counts.get(r["occurrence_pattern"],0)+1
  unknown.append({"code":"COLLISION_SEMANTICS_REMAIN_UNKNOWN","location":loc})
 if x.get("collision_group_count")!=len(rows):errors.append({"code":"COLLISION_GROUP_COUNT_MISMATCH"})
 if x.get("collision_record_count")!=sum(r.get("member_count",0) for r in rows):errors.append({"code":"COLLISION_RECORD_COUNT_MISMATCH"})
 if x.get("occurrence_pattern_counts")!=dict(sorted(counts.items())):errors.append({"code":"OCCURRENCE_PATTERN_COUNTS_MISMATCH"})
 if x.get("status")!="LITERAL_OCCURRENCE_TOPOLOGY_ONLY":errors.append({"code":"FALSE_SEMANTIC_RESOLUTION_STATE"})
 return {"validator":"agent-omega.collision-occurrence-audit-validation/0.3.57","ok":not errors,
  "error_count":len(errors),"unknown_count":len(unknown),"collision_group_count":len(rows),
  "collision_record_count":sum(r.get("member_count",0) for r in rows),
  "occurrence_pattern_counts":dict(sorted(counts.items())),"diagnostics":errors+unknown,
  "limitations":["Exact literal matching is not semantic equivalence.","Source occurrence topology does not establish duplicate error or intended canonical formula.","No mathematical, dimensional or empirical validity is inferred."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.add_argument("--summary",action="store_true");a=p.parse_args()
 x=build_collision_occurrence_audit();v=validate_collision_occurrence_audit(x)
 print(json.dumps({**{k:v for k,v in x.items() if k!="groups"},"validation":v} if a.summary else {"audit":x,"validation":v},ensure_ascii=False,indent=2))
 raise SystemExit(0 if v["ok"] else 1)
if __name__=="__main__":main()
