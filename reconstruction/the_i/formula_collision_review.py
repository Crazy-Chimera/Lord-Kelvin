"""Review exact literal collision groups without merging source records v0.3.56."""
from __future__ import annotations
import argparse,json
from .formula_fingerprint_index import build_formula_fingerprint_index,source_plan,normalize_expression
def _scope(group):
 corpora=set(group["corpora"])
 if len(corpora)>1:return "CROSS_CORPUS"
 if corpora=={"ELEVEN_LAYER_PDFS"}:
  layers={m.get("layer") for m in group["members"]}
  return "CROSS_LAYER" if len(layers)>1 else "WITHIN_LAYER"
 return "SUPPLEMENTAL_CORPUS"
def _occurrence_pattern(group):
 docs={m["source_document"] for m in group["members"]}
 locators={(m["source_document"],tuple(m["physical_pdf_pages"])) for m in group["members"]}
 if len(docs)>1:return "CROSS_DOCUMENT"
 if len(locators)>1:return "SAME_DOCUMENT_MULTI_PAGE"
 return "SAME_DOCUMENT_SAME_PAGE"
def build_formula_collision_review():
 index=build_formula_fingerprint_index()
 plan,_=source_plan();sources={r["record_key"]:r for r in plan}
 groups=[]
 for g in index["collision_groups"]:
  scope=_scope(g)
  groups.append({"collision_id":g["normalized_expression_sha256"],"normalized_expression_sha256":g["normalized_expression_sha256"],
   "collision_scope":scope,"source_occurrence_pattern":_occurrence_pattern(g),"member_count":g["member_count"],"corpora":g["corpora"],
   "layers":sorted({m.get("layer") for m in g["members"] if m.get("layer")}),
   "source_documents":sorted({m["source_document"] for m in g["members"]}),
   "source_sections":sorted({sources[m["record_key"]].get("source_section") for m in g["members"] if sources[m["record_key"]].get("source_section")}),
   "source_families":sorted({sources[m["record_key"]].get("family") for m in g["members"] if sources[m["record_key"]].get("family")}),
   "members":[{**m,"family":sources[m["record_key"]].get("family"),"namespace":sources[m["record_key"]].get("namespace"),"source_section":sources[m["record_key"]].get("source_section"),"literal_expression":sources[m["record_key"]]["expression"],"normalized_expression":normalize_expression(sources[m["record_key"]]["expression"])} for m in g["members"]],"review_status":"UNREVIEWED","semantic_equivalence":"UNKNOWN",
   "merge_decision":"NO_MERGE","interpretation":"EXACT_LITERAL_STRING_DUPLICATE_ONLY"})
 counts={};occurrence_counts={}
 for g in groups:
  counts[g["collision_scope"]]=counts.get(g["collision_scope"],0)+1
  occurrence_counts[g["source_occurrence_pattern"]]=occurrence_counts.get(g["source_occurrence_pattern"],0)+1
 return {"schema_version":"agent-omega.formula-literal-collision-review/0.3.56",
  "status":"COLLISION_INVENTORY_ONLY","fingerprint_index_version":"0.3.55",
  "indexed_formula_count":index["indexed_formula_count"],"unique_fingerprint_count":index["unique_fingerprint_count"],
  "collision_group_count":len(groups),"collision_record_count":sum(g["member_count"] for g in groups),
  "collision_scope_counts":dict(sorted(counts.items())),"source_occurrence_pattern_counts":dict(sorted(occurrence_counts.items())),"batch_checkpoint_sha256":index["batch_checkpoint_sha256"],
  "groups":groups,"policy":["Collision means exact normalized literal string after NFC and whitespace removal only.",
   "Collision scope is descriptive; it does not imply semantic equivalence, source duplication error or derivation.",
   "All records remain separate; no formula ID, source locator or corpus is merged.",
   "Review status remains UNREVIEWED and semantic equivalence remains UNKNOWN."]}
def validate_formula_collision_review(data=None):
 x=data if data is not None else build_formula_collision_review()
 index=build_formula_fingerprint_index();expected={g["normalized_expression_sha256"]:g for g in index["collision_groups"]};plan,_=source_plan();sources={r["record_key"]:r for r in plan}
 rows=x.get("groups",[]);errors=[];unknown=[];ids=[g.get("collision_id") for g in rows]
 if len(ids)!=len(set(ids)):errors.append({"code":"DUPLICATE_COLLISION_ID"})
 if set(ids)!=set(expected):errors.append({"code":"COLLISION_GROUP_COVERAGE_MISMATCH"})
 counts={}
 for i,g in enumerate(rows):
  loc=f"groups[{i}]";src=expected.get(g.get("collision_id"))
  if not src:errors.append({"code":"UNKNOWN_COLLISION_GROUP","location":loc});continue
  if g.get("normalized_expression_sha256")!=g.get("collision_id"):errors.append({"code":"COLLISION_HASH_ID_MISMATCH","location":loc})
  enriched=[{**m,"literal_expression":sources[m["record_key"]]["expression"],"normalized_expression":normalize_expression(sources[m["record_key"]]["expression"])} for m in src["members"]]
  if g.get("members")!=enriched or g.get("member_count")!=src["member_count"]:errors.append({"code":"COLLISION_MEMBER_SET_MISMATCH","location":loc})
  for m in g.get("members",[]):
   source=sources.get(m.get("record_key"))
   if not source or m.get("literal_expression")!=source["expression"] or m.get("normalized_expression")!=normalize_expression(source["expression"]):errors.append({"code":"COLLISION_LITERAL_SOURCE_CONTEXT_MISMATCH","location":loc,"record_key":m.get("record_key")})
  scope=_scope(src)
  if g.get("collision_scope")!=scope:errors.append({"code":"COLLISION_SCOPE_MISMATCH","location":loc})
  if g.get("corpora")!=src["corpora"]:errors.append({"code":"COLLISION_CORPUS_SET_MISMATCH","location":loc})
  layers=sorted({m.get("layer") for m in src["members"] if m.get("layer")})
  docs=sorted({m["source_document"] for m in src["members"]})
  sections=sorted({m.get("source_section") for m in src["members"] if m.get("source_section")})
  families=sorted({m.get("family") for m in src["members"] if m.get("family")})
  if g.get("layers")!=layers or g.get("source_documents")!=docs or g.get("source_sections")!=sections or g.get("source_families")!=families:errors.append({"code":"COLLISION_SOURCE_SUMMARY_MISMATCH","location":loc})
  if g.get("source_occurrence_pattern")!=_occurrence_pattern(src):errors.append({"code":"COLLISION_OCCURRENCE_PATTERN_MISMATCH","location":loc})
  if g.get("review_status")!="UNREVIEWED" or g.get("semantic_equivalence")!="UNKNOWN" or g.get("merge_decision")!="NO_MERGE":errors.append({"code":"COLLISION_OVERCLAIM_OR_MERGE","location":loc})
  if g.get("interpretation")!="EXACT_LITERAL_STRING_DUPLICATE_ONLY":errors.append({"code":"COLLISION_INTERPRETATION_OVERCLAIM","location":loc})
  counts[scope]=counts.get(scope,0)+1
  unknown.append({"code":"COLLISION_SEMANTICS_REMAIN_UNKNOWN","location":loc})
 if x.get("collision_group_count")!=len(rows):errors.append({"code":"COLLISION_GROUP_COUNT_MISMATCH"})
 if x.get("collision_record_count")!=sum(g.get("member_count",0) for g in rows):errors.append({"code":"COLLISION_RECORD_COUNT_MISMATCH"})
 if x.get("collision_scope_counts")!=dict(sorted(counts.items())):errors.append({"code":"COLLISION_SCOPE_COUNTS_MISMATCH"})
 occurrence_counts={}
 for g in rows:occurrence_counts[g["source_occurrence_pattern"]]=occurrence_counts.get(g["source_occurrence_pattern"],0)+1
 if x.get("source_occurrence_pattern_counts")!=dict(sorted(occurrence_counts.items())):errors.append({"code":"COLLISION_OCCURRENCE_COUNTS_MISMATCH"})
 if x.get("indexed_formula_count")!=index["indexed_formula_count"] or x.get("unique_fingerprint_count")!=index["unique_fingerprint_count"]:errors.append({"code":"FINGERPRINT_INDEX_SUMMARY_MISMATCH"})
 if x.get("batch_checkpoint_sha256")!=index["batch_checkpoint_sha256"]:errors.append({"code":"BATCH_CHECKPOINT_MISMATCH"})
 if x.get("status")!="COLLISION_INVENTORY_ONLY":errors.append({"code":"FALSE_RESOLUTION_STATE"})
 return {"validator":"agent-omega.formula-literal-collision-review-validation/0.3.56","ok":not errors,
  "error_count":len(errors),"unknown_count":len(unknown),"collision_group_count":len(rows),
  "collision_record_count":sum(g.get("member_count",0) for g in rows),
  "collision_scope_counts":dict(sorted(counts.items())),"source_occurrence_pattern_counts":dict(sorted(occurrence_counts.items())),"diagnostics":errors+unknown,
  "limitations":["Exact literal collision does not establish semantic or mathematical equivalence.","No formula is merged or corrected.","No dimensional or empirical validity is inferred."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.add_argument("--summary",action="store_true");a=p.parse_args()
 x=build_formula_collision_review();v=validate_formula_collision_review(x)
 print(json.dumps({**{k:v for k,v in x.items() if k!="groups"},"validation":v} if a.summary else {"review":x,"validation":v},ensure_ascii=False,indent=2))
 raise SystemExit(0 if v["ok"] else 1)
if __name__=="__main__":main()
