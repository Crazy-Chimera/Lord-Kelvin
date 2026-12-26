"""Structural validator for canonical profile/object taxonomy v0.3.74."""
from __future__ import annotations
import json
from pathlib import Path
DEFAULT_PATH=Path(__file__).with_name("canonical_profile_object_taxonomy_v0.3.74.json")
EXPECTED={
 "phi_theory":"FOUNDATIONAL_THEORY",
 "agent_omega":"COLLECTIVE_COMPUTATION_ARCHITECTURE",
 "the_i":"CANDIDATE_PATH_EVALUATOR",
 "prime_omega":"FIVE_PHASE_META_METHOD",
 "architect_omega":"SYMBOLIC_LIMIT_CONCEPT",
 "substrate_star":"IDEAL_TERMINAL_STATE_CONCEPT",
 "the_i_eleven_layer_stack":"SOURCE_LAYER_CATALOGUE",
 "the_i_v037":"LIFECYCLE_MILESTONE",
 "the_i_v038":"LIFECYCLE_MILESTONE",
 "the_i_v039":"LIFECYCLE_MILESTONE",
}
def validate_taxonomy(path=DEFAULT_PATH):
 d=json.loads(Path(path).read_text(encoding="utf-8"));errors=[]
 rows=d.get("records",[]);ids=[r.get("legacy_id") for r in rows]
 if len(rows)!=10:errors.append("RECORD_COUNT_NOT_TEN")
 if len(ids)!=len(set(ids)):errors.append("DUPLICATE_LEGACY_ID")
 by={r.get("legacy_id"):r for r in rows}
 if set(by)!=set(EXPECTED):errors.append("LEGACY_ID_SET_MISMATCH")
 for key,kind in EXPECTED.items():
  if key in by and by[key].get("object_kind")!=kind:errors.append("OBJECT_KIND_MISMATCH:"+key)
 if by.get("the_i_eleven_layer_stack",{}).get("canonical_id")!="source_layer_catalogue_11_aspects":
  errors.append("LAYER_STACK_ALIAS_NOT_NORMALIZED")
 for key in ("the_i_v037","the_i_v038","the_i_v039"):
  if key in by and by[key].get("object_kind")!="LIFECYCLE_MILESTONE":errors.append("MILESTONE_AS_PROFILE:"+key)
 if by.get("substrate_star",{}).get("object_kind")!="IDEAL_TERMINAL_STATE_CONCEPT":
  errors.append("SUBSTRATE_NOT_TERMINAL_CONCEPT")
 if d.get("record_count")!=len(rows):errors.append("DECLARED_COUNT_MISMATCH")
 return {"ok":not errors,"error_count":len(errors),"errors":errors,
         "record_count":len(rows),"lifecycle_milestone_count":sum(r.get("object_kind")=="LIFECYCLE_MILESTONE" for r in rows),
         "status":d.get("status")}
if __name__=="__main__":
 r=validate_taxonomy();print(json.dumps(r,ensure_ascii=False,indent=2));raise SystemExit(0 if r["ok"] else 1)
