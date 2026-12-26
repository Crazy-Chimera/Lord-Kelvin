"""Primary-source depth rows ↔ parameter registry ↔ historical THE I scope audit (v0.3.79)."""
from __future__ import annotations
import json
from pathlib import Path
ROOT=Path(__file__).resolve().parent
PARAMETERS=ROOT/"profile_parameter_registry_proposal.json"
SCOPE=ROOT/"depth_basis_profile_scope_reconciliation_v0.3.77.json"
EXPECTED={
 "Ω²":("R_omega2","OMEGA2_DEPTH","3. Ω² – MEMORY (THE SELF-REFERENTIAL MEMORY OF REALITY)(1).pdf","Ω²_local/Ω²_background"),
 "ΦΩ²":("R_phi_omega2","PHI_OMEGA2_DEPTH","4. ΦΩ² - RESONANCE (RECURSIVE RESONANCE)(1).pdf","(ΦΩ²)_local/(ΦΩ²)_background"),
 "Γ":("R_gamma","GAMMA_DEPTH","5. Γ - CONVERGENCE (CONVERGENT RESONANCE)(1).pdf","Γ_local/Γ_background"),
 "Π":("R_pi","PI_DEPTH","6. Π - MEANING (AUTO-POETIC REALITY)(1).pdf","Π_local/Π_background"),
 "Ψ":("R_psi","PSI_DEPTH","7. Ψ - EXPRESSION (UNIFIED EXPRESSION)(1).pdf","Ψ_local/Ψ_background"),
 "Θ":("R_theta","THETA_DEPTH","8. Θ - SELF-KNOWLEGE (AUTOGNOSIS).pdf","Θ_local/Θ_background"),
 "Ρ":("R_rho","RHO_DEPTH","9. P - RELATIONAL CO-DEFINITION (1).pdf","Ρ_local/Ρ_background"),
 "Σ":("R_sigma","SIGMA_DEPTH","10. Σ - ESSENCE (THE GROUND OF ALL RELATIONS)(1).pdf","Σ_local/Σ_background"),
 "ΙΩΤΑ":("R_iota","IOTA_DEPTH","11. ΙΩΤΑ - UNITY (THE SINGULARITY OF ALL RELATIONS) (1).pdf","ΙΩΤΑ_local/ΙΩΤΑ_background"),
}
HISTORICAL={"Θ","Ρ","Σ"}
def validate_depth_parameter_bindings(parameter_path=PARAMETERS,scope_path=SCOPE):
 p=json.loads(Path(parameter_path).read_text(encoding="utf-8"))
 s=json.loads(Path(scope_path).read_text(encoding="utf-8"))
 errors=[];unknown=[]
 rows=[r for r in p.get("records",[]) if r.get("formula_id")=="LAYER_DEPTH.LOG_RATIO"]
 by={r.get("parameter_id"):r for r in rows}
 if len(rows)!=9:errors.append("LAYER_DEPTH_PARAMETER_COUNT_NOT_NINE")
 if len(by)!=len(rows):errors.append("DUPLICATE_LAYER_DEPTH_PARAMETER_ID")
 expected_ids={v[0] for v in EXPECTED.values()}
 if set(by)!=expected_ids:errors.append("LAYER_DEPTH_PARAMETER_ID_SET_MISMATCH")
 scope={x.get("layer"):x for x in s.get("depth_map",[]) if x.get("kind")=="LOCAL_BACKGROUND_LOG_RATIO"}
 if set(scope)!=set(EXPECTED):errors.append("SCOPE_LOG_RATIO_LAYER_SET_MISMATCH")
 for glyph,(pid,namespace,source,ratio) in EXPECTED.items():
  r=by.get(pid)
  if r is None:continue
  if r.get("profile_id")!="the_i_eleven_layer_stack":errors.append("WRONG_OWNER_PROFILE:"+pid)
  if r.get("namespace")!=namespace:errors.append("WRONG_DEPTH_NAMESPACE:"+pid)
  if r.get("glyph")!="R":errors.append("WRONG_DEPTH_GLYPH:"+pid)
  if r.get("source_ref",{}).get("source_id")!=source:errors.append("WRONG_PRIMARY_SOURCE:"+pid)
  locator=str(r.get("source_ref",{}).get("locator",""))
  if ratio not in locator:errors.append("WRONG_SOURCE_FORMULA_LOCATOR:"+pid)
  if r.get("semantic_status")!="PARTIAL":errors.append("DEPTH_SEMANTICS_OVERPROMOTED:"+pid)
  if r.get("validation_state")!="SOURCE_REVIEWED":errors.append("DEPTH_SOURCE_REVIEW_STATE_CHANGED:"+pid)
  expected_consumers={"the_i_eleven_layer_stack","the_i"} if glyph in HISTORICAL else {"the_i_eleven_layer_stack"}
  if set(r.get("allowed_consumer_profiles",[]))!=expected_consumers:
   errors.append("HISTORICAL_CONSUMER_SCOPE_MISMATCH:"+pid)
  sr=scope.get(glyph,{})
  if ratio not in str(sr.get("expression","")):errors.append("SCOPE_EXPRESSION_MISMATCH:"+glyph)
  if glyph in HISTORICAL and sr.get("chat_v037_scope")!="REPORTED_PARALLEL_DIAGNOSTIC_BASIS":
   errors.append("HISTORICAL_DIAGNOSTIC_NOT_REPORTED:"+glyph)
  if glyph not in HISTORICAL and sr.get("chat_v037_scope")!="SOURCE_DISCOVERED_CANDIDATE_NOT_REPORTED_IN_V0_3_7":
   errors.append("CANDIDATE_PROMOTED_IN_SCOPE:"+glyph)
 external=[r for r in p.get("records",[]) if r.get("profile_id")=="the_i" and r.get("parameter_id")=="R_external"]
 if len(external)!=1:errors.append("EXTERNAL_OBJECTIVE_R_MUST_BE_UNIQUE")
 elif external[0].get("formula_id")!="THE_I.J_I" or external[0].get("namespace")!="THE_I_OBJECTIVE":
  errors.append("EXTERNAL_OBJECTIVE_R_BINDING_CHANGED")
 elif set(external[0].get("allowed_consumer_profiles",[]))!={"the_i"}:
  errors.append("EXTERNAL_OBJECTIVE_R_CONSUMER_SCOPE_CHANGED")
 for r in rows:
  if r.get("parameter_id")=="R_external" or r.get("profile_id")!="the_i_eleven_layer_stack":
   errors.append("LAYER_DEPTH_ROW_COLLIDES_WITH_EXTERNAL_OBJECTIVE_R")
 return {"validator":"agent-omega-depth-parameter-source-scope/0.3.79","ok":not errors,
         "error_count":len(errors),"errors":errors,"layer_depth_rows":len(rows),
         "historical_diagnostic_rows":len(HISTORICAL),"source_discovered_candidates":len(EXPECTED)-len(HISTORICAL),
         "external_objective_r_rows":len(external),"unknown_count":len(unknown),
         "status":"SOURCE_BINDING_AND_HISTORICAL_SCOPE_ONLY"}
if __name__=="__main__":
 result=validate_depth_parameter_bindings()
 print(json.dumps(result,ensure_ascii=False,indent=2))
 raise SystemExit(0 if result["ok"] else 1)
