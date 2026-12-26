"""Cross-artifact profile manifest ↔ canonical taxonomy concordance (v0.3.78).

This validator checks identifiers and object classes only. It does not infer
runtime deployment, semantic equivalence, or profile compatibility.
"""
from __future__ import annotations
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent
MANIFEST=ROOT/"profile_manifest_proposal.json"
TAXONOMY=ROOT/"canonical_profile_object_taxonomy_v0.3.74.json"
PROFILE_KIND_TO_OBJECT_KIND={
 "foundational_theory":"FOUNDATIONAL_THEORY",
 "collective_computation_architecture":"COLLECTIVE_COMPUTATION_ARCHITECTURE",
 "candidate_path_evaluator":"CANDIDATE_PATH_EVALUATOR",
 "five_phase_meta_method":"FIVE_PHASE_META_METHOD",
 "symbolic_limit_profile":"SYMBOLIC_LIMIT_CONCEPT",
 "ideal_state_target":"IDEAL_TERMINAL_STATE_CONCEPT",
 "layered_theory_stack":"SOURCE_LAYER_CATALOGUE",
 "historical_implementation_milestone":"LIFECYCLE_MILESTONE",
 "historical_specification_milestone":"LIFECYCLE_MILESTONE",
 "planned_milestone":"LIFECYCLE_MILESTONE",
}
EXPECTED_CANONICAL={
 "the_i_eleven_layer_stack":"source_layer_catalogue_11_aspects",
}
EXPECTED_LAYER_ORDER=["Φ","Ω","Ω²","ΦΩ²","Γ","Π","Ψ","Θ","Ρ","Σ","ΙΩΤΑ"]

def validate_profile_manifest_taxonomy(manifest_path=MANIFEST,taxonomy_path=TAXONOMY):
 m=json.loads(Path(manifest_path).read_text(encoding="utf-8"))
 t=json.loads(Path(taxonomy_path).read_text(encoding="utf-8"))
 errors=[];unknown=[]
 profiles=m.get("profiles",[]);records=t.get("records",[])
 pids=[p.get("profile_id") for p in profiles]
 legacy=[r.get("legacy_id") for r in records]
 if len(pids)!=len(set(pids)):errors.append("DUPLICATE_MANIFEST_PROFILE_ID")
 if len(legacy)!=len(set(legacy)):errors.append("DUPLICATE_TAXONOMY_LEGACY_ID")
 if set(pids)!=set(legacy):errors.append("MANIFEST_TAXONOMY_ID_SET_MISMATCH")
 pby={p.get("profile_id"):p for p in profiles};tby={r.get("legacy_id"):r for r in records}
 for pid in sorted(set(pby)&set(tby)):
  p=pby[pid];r=tby[pid]
  expected=PROFILE_KIND_TO_OBJECT_KIND.get(p.get("profile_kind"))
  if expected is None:errors.append("UNKNOWN_MANIFEST_PROFILE_KIND:"+pid)
  elif r.get("object_kind")!=expected:errors.append("OBJECT_KIND_DISAGREEMENT:"+pid)
  if pid in EXPECTED_CANONICAL and r.get("canonical_id")!=EXPECTED_CANONICAL[pid]:
   errors.append("CANONICAL_ALIAS_DISAGREEMENT:"+pid)
  if r.get("object_kind")=="LIFECYCLE_MILESTONE":
   if p.get("profile_kind") not in {"historical_implementation_milestone","historical_specification_milestone","planned_milestone"}:
    errors.append("MILESTONE_TYPED_AS_PEER_PROFILE:"+pid)
  if r.get("object_kind")!="LIFECYCLE_MILESTONE" and p.get("profile_kind") in {"historical_implementation_milestone","historical_specification_milestone","planned_milestone"}:
   errors.append("PROFILE_TYPED_AS_MILESTONE:"+pid)
 stack=pby.get("the_i_eleven_layer_stack",{})
 if stack.get("layers")!=EXPECTED_LAYER_ORDER:errors.append("ELEVEN_LAYER_ORDER_OR_MEMBERSHIP_MISMATCH")
 for p in profiles:
  if p.get("profile_id")!="the_i_eleven_layer_stack" and "layers" in p:
   errors.append("LAYER_CATALOGUE_MEMBERSHIP_LEAK:"+str(p.get("profile_id")))
 if len(profiles)!=10 or len(records)!=10:errors.append("PROFILE_OBJECT_COUNT_NOT_TEN")
 if t.get("record_count")!=len(records):errors.append("TAXONOMY_DECLARED_COUNT_MISMATCH")
 # Runtime state is intentionally not promoted from a label or milestone.
 for pid in ("the_i_v037","the_i_v038","the_i_v039"):
  if pid in tby and tby[pid].get("object_kind")!="LIFECYCLE_MILESTONE":
   errors.append("THE_I_VERSION_NOT_A_MILESTONE:"+pid)
  if pid in pby and pby[pid].get("implementation_status","").find("implemented")>=0 and pid!="the_i_v037":
   unknown.append("HISTORICAL_MILESTONE_IMPLEMENTATION_CLAIM_REQUIRES_BUNDLE:"+pid)
 return {"validator":"agent-omega-profile-manifest-taxonomy-concordance/0.3.78","ok":not errors,
         "error_count":len(errors),"errors":errors,"unknown_count":len(unknown),
         "unknown":unknown,"manifest_profile_count":len(profiles),
         "taxonomy_record_count":len(records),"layer_count":len(stack.get("layers",[])),
         "status":"STRUCTURAL_CONCORDANCE_ONLY"}
if __name__=="__main__":
 r=validate_profile_manifest_taxonomy()
 print(json.dumps(r,ensure_ascii=False,indent=2))
 raise SystemExit(0 if r["ok"] else 1)
