"""Validator for v0.3.77 depth-basis count and THE I scope reconciliation."""
from __future__ import annotations
import json
from pathlib import Path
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
 counts=d.get("counts",{})
 if counts.get("canonical_aspects")!=11:errors.append("CANONICAL_ASPECT_COUNT_MISMATCH")
 if counts.get("local_background_log_ratio_definitions")!=9:errors.append("LOG_RATIO_COUNT_MUST_BE_NINE")
 if counts.get("v037_reported_parallel_diagnostic_bases")!=3:errors.append("V037_SCOPE_COUNT_MUST_BE_THREE")
 if counts.get("additional_local_background_candidates_not_in_v037_report")!=6:errors.append("ADDITIONAL_CANDIDATE_COUNT_MUST_BE_SIX")
 hist=d.get("historical_the_i_boundary",{})
 if hist.get("objective_depth_input")!="EXTERNAL_R_ONLY":errors.append("EXTERNAL_R_OBJECTIVE_BOUNDARY_CHANGED")
 if set(hist.get("separate_diagnostic_bases",[]))!={"Θ","Ρ","Σ"}:errors.append("V037_DIAGNOSTIC_BASES_CHANGED")
 if hist.get("admissibility")!="D>0":errors.append("OBJECTIVE_ADMISSIBILITY_CHANGED")
 findings={x.get("id") for x in d.get("findings",[])}
 if findings!={"DR-01","DR-02","DR-03","DR-04","DR-05","DR-06"}:errors.append("FINDING_SET_MISMATCH")
 policy=" ".join(d.get("required_policy",[])).casefold()
 for term in ("do not promote the six additional candidates","do not describe its defining integral as eleven peer inputs"):
  if term not in policy:errors.append("POLICY_MISSING:"+term)
 return {"ok":not errors,"error_count":len(errors),"errors":errors,"aspect_count":len(layers),"log_ratio_count":len(ratios),"finding_count":len(findings),"status":d.get("status")}
if __name__=="__main__":
 r=validate_reconciliation();print(json.dumps(r,ensure_ascii=False,indent=2));raise SystemExit(0 if r["ok"] else 1)
