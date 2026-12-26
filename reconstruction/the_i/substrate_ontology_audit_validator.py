"""Conservative validator for the v0.3.73 Substrate ontology audit."""
from __future__ import annotations
import json
from pathlib import Path
DEFAULT_PATH=Path(__file__).with_name("substrate_ontology_layer_status_audit_v0.3.73.json")

def validate_audit(path=DEFAULT_PATH):
 data=json.loads(Path(path).read_text(encoding="utf-8"))
 errors=[]
 claims=data.get("claims",[])
 ids=[x.get("id") for x in claims]
 if len(ids)!=len(set(ids)): errors.append("DUPLICATE_CLAIM_ID")
 if len(claims)!=16: errors.append("UNEXPECTED_CLAIM_COUNT")
 required={
  "IOTA.INTEGRATES_TEN_COMPONENTS","IOTA.NOT_ADDITIONAL_LAYER",
  "OMEGA.SUBSTRATE_DUAL_VALUE","OMEGA.SUBSTRATE_OMEGA_INFINITY",
  "OMEGA.SUBSTRATE_OMEGA_ZERO","GAMMA.SUBSTRATE_C_ONE",
  "GLOBAL_GLOSSARY.C_ZERO"
 }
 if not required.issubset(set(ids)): errors.append("REQUIRED_SOURCE_CLAIM_MISSING")
 findings={x.get("id") for x in data.get("findings",[])}
 if findings!={"LO-01","LO-02","LO-03","LO-04","LO-05","LO-06","LO-07"}:
  errors.append("FINDING_SET_MISMATCH")
 model=data.get("proposed_model",{})
 if model.get("iota_input_count")!=10: errors.append("IOTA_INPUT_COUNT_MUST_REMAIN_TEN")
 if model.get("ontology")!="ASPECTS_NOT_ASSUMED_INDEPENDENT_DIMENSIONS":
  errors.append("ONTOLOGY_OVERCLAIM")
 if model.get("iota_role")!="UNIFYING_META_ASPECT_OR_WHOLE":
  errors.append("IOTA_ROLE_COLLAPSED")
 if model.get("state_vector_policy","").find("Do not instantiate")<0:
  errors.append("STATE_VECTOR_GUARD_MISSING")
 prohibited=data.get("prohibited_inferences",[])
 for token in ("Do not resolve Ω=∞ and Ω=0","Do not bind Γ convergence C=1 to complexity C=0"):
  if not any(token in x for x in prohibited): errors.append("PROHIBITION_MISSING:"+token)
 return {"ok":not errors,"error_count":len(errors),"errors":errors,
         "claim_count":len(claims),"finding_count":len(findings),
         "layer_catalogue_count":data.get("primary_layer_count"),
         "status":data.get("status")}
if __name__=="__main__":
 result=validate_audit()
 print(json.dumps(result,ensure_ascii=False,indent=2))
 raise SystemExit(0 if result["ok"] else 1)
