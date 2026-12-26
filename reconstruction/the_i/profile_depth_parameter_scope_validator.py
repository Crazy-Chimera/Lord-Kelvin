"""Profile-depth parameter ownership and consumer-scope validator (v0.3.79)."""
from __future__ import annotations
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
REGISTRY=ROOT/"profile_parameter_registry_proposal.json"
DEPTH=ROOT/"depth_basis_profile_scope_reconciliation_v0.3.77.json"
HISTORICAL={"R_theta","R_rho","R_sigma"}
SOURCE_CANDIDATES={"R_omega2","R_phi_omega2","R_gamma","R_pi","R_psi","R_iota"}
EXPECTED_ALL=HISTORICAL|SOURCE_CANDIDATES
def validate_depth_parameter_scope(registry_path=REGISTRY,depth_path=DEPTH):
 reg=json.loads(Path(registry_path).read_text(encoding="utf-8"))
 depth=json.loads(Path(depth_path).read_text(encoding="utf-8"))
 errors=[];unknown=[]
 rows=[x for x in reg.get("records",[]) if x.get("formula_id")=="LAYER_DEPTH.LOG_RATIO"]
 by={x.get("parameter_id"):x for x in rows}
 if len(rows)!=9:errors.append("LAYER_DEPTH_PARAMETER_COUNT_NOT_NINE")
 if set(by)!=EXPECTED_ALL:errors.append("LAYER_DEPTH_PARAMETER_SET_MISMATCH")
 for pid in HISTORICAL:
  row=by.get(pid)
  if not row:continue
  if row.get("profile_id")!="the_i_eleven_layer_stack":errors.append("HISTORICAL_DEPTH_OWNER_MISMATCH:"+pid)
  consumers=set(row.get("allowed_consumer_profiles",[]))
  if consumers!={"the_i_eleven_layer_stack","the_i"}:errors.append("HISTORICAL_DEPTH_CONSUMER_SCOPE_MISMATCH:"+pid)
 for pid in SOURCE_CANDIDATES:
  row=by.get(pid)
  if not row:continue
  if row.get("profile_id")!="the_i_eleven_layer_stack":errors.append("SOURCE_DEPTH_OWNER_MISMATCH:"+pid)
  if set(row.get("allowed_consumer_profiles",[]))!={"the_i_eleven_layer_stack"}:
   errors.append("UNAPPROVED_SOURCE_DEPTH_CONSUMER:"+pid)
  if "not an approved THE I input" not in " ".join(row.get("notes",[])):
   errors.append("SOURCE_CANDIDATE_SCOPE_NOTE_MISSING:"+pid)
 for row in rows:
  if row.get("value_class")!="UNKNOWN":errors.append("DEPTH_VALUE_PREMATURELY_RESOLVED:"+str(row.get("parameter_id")))
  if row.get("conversion",{}).get("approved") is True:errors.append("DEPTH_CONVERSION_PREMATURELY_APPROVED:"+str(row.get("parameter_id")))
 # Distinguish the three R namespaces: source-layer diagnostics, THE I external R, PRIME target R.
 external=[x for x in reg.get("records",[]) if x.get("parameter_id")=="R_external"]
 target=[x for x in reg.get("records",[]) if x.get("parameter_id")=="R_target"]
 if len(external)!=1 or external[0].get("profile_id")!="the_i" or external[0].get("namespace")!="THE_I_OBJECTIVE":
  errors.append("THE_I_EXTERNAL_R_BINDING_MISMATCH")
 if len(target)!=1 or target[0].get("profile_id")!="prime_omega" or target[0].get("namespace")!="PRIME_OMEGA_TARGETS":
  errors.append("PRIME_R_TARGET_BINDING_MISMATCH")
 if external and set(external[0].get("allowed_consumer_profiles",[]))!={"the_i"}:
  errors.append("EXTERNAL_R_CONSUMER_SCOPE_MISMATCH")
 if target and set(target[0].get("allowed_consumer_profiles",[]))!={"prime_omega"}:
  errors.append("PRIME_R_TARGET_CONSUMER_SCOPE_MISMATCH")
 if depth.get("historical_the_i_boundary",{}).get("objective_depth_input")!="EXTERNAL_R_ONLY":
  errors.append("HISTORICAL_OBJECTIVE_DEPTH_BOUNDARY_CHANGED")
 if set(depth.get("historical_the_i_boundary",{}).get("separate_diagnostic_bases",[]))!={"Θ","Ρ","Σ"}:
  errors.append("HISTORICAL_DIAGNOSTIC_BASIS_SET_CHANGED")
 return {"validator":"agent-omega-depth-parameter-scope/0.3.79","ok":not errors,
         "error_count":len(errors),"errors":errors,"layer_depth_parameter_count":len(rows),
         "historical_the_i_diagnostics":sorted(HISTORICAL),"source_candidates_not_in_v037":sorted(SOURCE_CANDIDATES),
         "status":"OWNERSHIP_AND_CONSUMER_SCOPE_ONLY"}
if __name__=="__main__":
 r=validate_depth_parameter_scope();print(json.dumps(r,ensure_ascii=False,indent=2))
 raise SystemExit(0 if r["ok"] else 1)
