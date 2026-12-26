"""Source-section and formula-family topology audit for literal collisions v0.3.58."""
from __future__ import annotations
import argparse,json
from .formula_collision_review import build_formula_collision_review
def _topology(values,total):
 known=[v for v in values if v]
 unique=set(known)
 if not known:return "NO_METADATA"
 if len(unique)>1:return "MULTIPLE_VALUES"
 if len(known)<total:return "PARTIAL_SINGLE_VALUE"
 return "SINGLE_VALUE"
def _section_topology(group):
 sections={m.get("source_section") for m in group["members"] if m.get("source_section")}
 docs={m["source_document"] for m in group["members"]}
 if not sections:return "NO_SECTION_LOCATOR"
 if len(docs)>1:return "MULTIPLE_DOCUMENTS"
 if len(sections)>1:return "MULTIPLE_SECTIONS_SAME_DOCUMENT"
 return "SAME_SECTION"
def _appendix_relation(group):
 sections=[m.get("source_section") for m in group["members"] if m.get("source_section")]
 if not sections:return "UNKNOWN"
 flags=["appendix" in s.casefold() for s in sections]
 if all(flags):return "APPENDIX_ONLY"
 if any(flags):return "APPENDIX_AND_NONAPPENDIX"
 return "NONAPPENDIX_ONLY"
def build_collision_section_audit():
 review=build_formula_collision_review();rows=[]
 for g in review["groups"]:
  members=g["members"]
  rows.append({"collision_id":g["collision_id"],"collision_scope":g["collision_scope"],
   "member_count":g["member_count"],"members":members,
   "source_sections":sorted({m["source_section"] for m in members if m.get("source_section")}),
   "section_topology":_section_topology(g),"appendix_relation":_appendix_relation(g),
   "family_topology":_topology([m.get("family") for m in members],len(members)),
   "namespace_topology":_topology([m.get("namespace") for m in members],len(members)),
   "review_status":"UNREVIEWED","semantic_equivalence":"UNKNOWN","merge_decision":"NO_MERGE"})
 def counts(field):
  out={}
  for r in rows:out[r[field]]=out.get(r[field],0)+1
  return dict(sorted(out.items()))
 return {"schema_version":"agent-omega.collision-section-audit/0.3.58","status":"SOURCE_SECTION_TOPOLOGY_ONLY",
  "collision_group_count":len(rows),"collision_record_count":sum(r["member_count"] for r in rows),
  "section_topology_counts":counts("section_topology"),"appendix_relation_counts":counts("appendix_relation"),
  "family_topology_counts":counts("family_topology"),"namespace_topology_counts":counts("namespace_topology"),
  "groups":rows,"policy":["Section/family/namespace values are read literally from source registry metadata.",
   "Appendix classification tests only whether the source_section label contains the word Appendix.",
   "Metadata topology does not establish semantic equivalence, duplicate error, derivation or mathematical validity.",
   "All collision groups remain UNREVIEWED / UNKNOWN / NO_MERGE."]}
def validate_collision_section_audit(data=None):
 x=data if data is not None else build_collision_section_audit()
 expected=build_collision_section_audit();errors=[];unknown=[];rows=x.get("groups",[])
 exp={r["collision_id"]:r for r in expected["groups"]}
 ids=[r.get("collision_id") for r in rows]
 if len(ids)!=len(set(ids)):errors.append({"code":"DUPLICATE_COLLISION_ID"})
 if set(ids)!=set(exp):errors.append({"code":"COLLISION_COVERAGE_MISMATCH"})
 for i,r in enumerate(rows):
  loc=f"groups[{i}]";src=exp.get(r.get("collision_id"))
  if not src:errors.append({"code":"UNKNOWN_COLLISION_GROUP","location":loc});continue
  for key in ("collision_scope","member_count","members","source_sections","section_topology","appendix_relation","family_topology","namespace_topology"):
   if r.get(key)!=src.get(key):errors.append({"code":"SOURCE_SECTION_TOPOLOGY_MISMATCH","location":loc,"field":key})
  if r.get("review_status")!="UNREVIEWED" or r.get("semantic_equivalence")!="UNKNOWN" or r.get("merge_decision")!="NO_MERGE":errors.append({"code":"SEMANTIC_OR_MERGE_OVERCLAIM","location":loc})
  unknown.append({"code":"SECTION_METADATA_NOT_SEMANTIC_VALIDATION","location":loc})
 def counts(field):
  out={}
  for r in rows:out[r[field]]=out.get(r[field],0)+1
  return dict(sorted(out.items()))
 for field,key in [("section_topology","section_topology_counts"),("appendix_relation","appendix_relation_counts"),("family_topology","family_topology_counts"),("namespace_topology","namespace_topology_counts")]:
  if x.get(key)!=counts(field):errors.append({"code":"TOPOLOGY_COUNT_MISMATCH","field":key})
 if x.get("collision_group_count")!=len(rows) or x.get("collision_record_count")!=sum(r.get("member_count",0) for r in rows):errors.append({"code":"COLLISION_SUMMARY_COUNT_MISMATCH"})
 if x.get("status")!="SOURCE_SECTION_TOPOLOGY_ONLY":errors.append({"code":"FALSE_SEMANTIC_RESOLUTION_STATE"})
 return {"validator":"agent-omega.collision-section-audit-validation/0.3.58","ok":not errors,
  "error_count":len(errors),"unknown_count":len(unknown),"collision_group_count":len(rows),
  "collision_record_count":sum(r.get("member_count",0) for r in rows),
  "section_topology_counts":counts("section_topology"),"appendix_relation_counts":counts("appendix_relation"),
  "family_topology_counts":counts("family_topology"),"namespace_topology_counts":counts("namespace_topology"),
  "diagnostics":errors+unknown,"limitations":["Source-section labels are metadata, not page-level semantic proof.","No source formula is merged or corrected.","No mathematical, dimensional or empirical validity is inferred."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.add_argument("--summary",action="store_true");a=p.parse_args()
 x=build_collision_section_audit();v=validate_collision_section_audit(x)
 print(json.dumps({**{k:v for k,v in x.items() if k!="groups"},"validation":v} if a.summary else {"audit":x,"validation":v},ensure_ascii=False,indent=2))
 raise SystemExit(0 if v["ok"] else 1)
if __name__=="__main__":main()
