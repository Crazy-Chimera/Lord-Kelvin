"""Validator for v0.3.77 depth-basis count and THE I scope reconciliation."""
from __future__ import annotations
import json
from pathlib import Path
from .layer_registry import LAYER_REGISTRY, validate_layer_registry
DEFAULT_PATH=Path(__file__).with_name("depth_basis_profile_scope_reconciliation_v0.3.77.json")
EXPECTED_LAYERS={"Φ","Ω","Ω²","ΦΩ²","Γ","Π","Ψ","Θ","Ρ","Σ","ΙΩΤΑ"}
LOG_RATIO_LAYERS={"Ω²","ΦΩ²","Γ","Π","Ψ","Θ","Ρ","Σ","ΙΩΤΑ"}
def validate_reconciliation(path=DEFAULT_PATH):
 d=json.loads(Path(path).read_text(encoding="utf-8"));errors=[]
 rows=d.get("depth_map",[])
 layers=[x.get("layer") for x in rows]
 if len(layers)!=11 or set(layers)!=EXPECTED_LAYERS:errors.append("ELEVEN_ASPECT_SET_MISMATCH")
 ratios={x.get("layer") for x in rows if x.get("kind")=="LOCAL_BACKGROUND_LOG_RATIO"}
 if ratios!=LOG_RATIO_LAYERS:errors.append("LOCAL_BACKGROUND_RATIO_SET_MISMATCH")
 layer_ids={entry.record.source_glyph:entry for entry in LAYER_REGISTRY}
 expected_glyphs={"Φ","Ω","Ω²","ΦΩ²","Γ","Π","Ψ","Θ","Ρ","Σ","ΙΩΤΑ"}
 if set(layer_ids)!=expected_glyphs:errors.append("LAYER_REGISTRY_GLYPH_SET_MISMATCH")
 if validate_layer_registry():errors.append("LAYER_REGISTRY_INTERNAL_VALIDATION_FAILED")
 for row in rows:
  glyph=row.get("layer")
  entry=layer_ids.get(glyph)
  if entry is None:continue
  if row.get("kind")=="LOCAL_BACKGROUND_LOG_RATIO":
   source_eq="".join(entry.record.source_equation.split())
   row_eq="".join(str(row.get("expression","")).split())
   if "log₂" not in source_eq or row_eq not in source_eq:
    errors.append("LAYER_REGISTRY_DEPTH_FORMULA_MISMATCH:"+glyph)
  if row.get("kind")=="CONCEPTUAL_RECURSIVE_DEPTH" and glyph=="Φ" and "nested self-model" not in entry.record.source_equation:
   errors.append("PHI_CONCEPTUAL_DEPTH_MISMATCH")
  if row.get("kind")=="PROCESS_CONTROLLED_DEPTH_FUNCTION_AND_ODE" and glyph=="Ω" and "R(Ω)" not in entry.record.source_equation:
   errors.append("OMEGA_PROCESS_DEPTH_MISMATCH")
 iota=layer_ids.get("ΙΩΤΑ")
 if iota and "ten named input aspects" not in iota.record.semantic_role:
  errors.append("IOTA_TEN_INPUT_META_ASPECT_ROLE_MISMATCH")
 counts=d.get("counts",{})
 if counts.get("canonical_aspects")!=11:errors.append("CANONICAL_ASPECT_COUNT_MISMATCH")
 if counts.get("local_background_log_ratio_definitions")!=9:errors.append("LOG_RATIO_COUNT_MUST_BE_NINE")
 if counts.get("v037_reported_parallel_diagnostic_bases")!=3:errors.append("V037_SCOPE_COUNT_MUST_BE_THREE")
 if counts.get("additional_local_background_candidates_not_in_v037_report")!=6:errors.append("ADDITIONAL_CANDIDATE_COUNT_MUST_BE_SIX")
 hist=d.get("historical_the_i_boundary",{})
 if hist.get("objective_depth_input")!="EXTERNAL_R_ONLY":errors.append("EXTERNAL_R_OBJECTIVE_BOUNDARY_CHANGED")
 if set(hist.get("separate_diagnostic_bases",[]))!={"Θ","Ρ","Σ"}:errors.append("V037_DIAGNOSTIC_BASES_CHANGED")
 if hist.get("admissibility")!="D>0":errors.append("OBJECTIVE_ADMISSIBILITY_CHANGED")
 required_prohibitions={"No averaging of Θ/Ρ/Σ","No imputation","No automatic conversion","No substitution of layer-specific R for external objective R","Do not silently expand v0.3.7 to all nine log-ratio definitions"}
 if set(hist.get("prohibitions",[]))!=required_prohibitions:errors.append("HISTORICAL_EVIDENCE_DISCIPLINE_CHANGED")
 findings={x.get("id") for x in d.get("findings",[])}
 if findings!={"DR-01","DR-02","DR-03","DR-04","DR-05","DR-06"}:errors.append("FINDING_SET_MISMATCH")
 policy=" ".join(d.get("required_policy",[])).casefold()
 for term in ("do not promote the six additional candidates","do not describe its defining integral as eleven peer inputs"):
  if term not in policy:errors.append("POLICY_MISSING:"+term)
 return {"ok":not errors,"error_count":len(errors),"errors":errors,"aspect_count":len(layers),"log_ratio_count":len(ratios),"finding_count":len(findings),"status":d.get("status")}
if __name__=="__main__":
 r=validate_reconciliation();print(json.dumps(r,ensure_ascii=False,indent=2));raise SystemExit(0 if r["ok"] else 1)
