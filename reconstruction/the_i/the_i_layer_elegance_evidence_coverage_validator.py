"""Structural validator for v0.3.76 layer-elegance source coverage."""
from __future__ import annotations
import json
from pathlib import Path
DEFAULT_PATH=Path(__file__).with_name("the_i_layer_elegance_evidence_coverage_v0.3.76.json")
EXPECTED={"E_PHI","E_OMEGA","E_OMEGA2","E_PHI_OMEGA2","E_GAMMA","E_PI","E_PSI","E_THETA","E_RHO","E_SIGMA","E_IOTA"}
def validate_coverage(path=DEFAULT_PATH):
 d=json.loads(Path(path).read_text(encoding="utf-8"));errors=[]
 comps=d.get("components",[]);ids=[x.get("component") for x in comps]
 if len(ids)!=len(set(ids)):errors.append("DUPLICATE_COMPONENT")
 if set(ids)!=EXPECTED:errors.append("COMPONENT_SET_MISMATCH")
 phi=next((x for x in comps if x.get("component")=="E_PHI"),None)
 if not phi or phi.get("binding_status")!="EXPLICIT_E_FORMULA; SUBSCRIPTED_E_PHI_BINDING_NOT_EXPLICIT":
  errors.append("PHI_E_BINDING_OVERCLAIMED_OR_LOST")
 for x in comps:
  if x.get("component")!="E_PHI" and x.get("binding_status")!="NO_E_"+x["layer"].upper().replace("Φ","PHI").replace("Ω","OMEGA").replace("²","2").replace("Γ","GAMMA").replace("Π","PI").replace("Ψ","PSI").replace("Θ","THETA").replace("Ρ","RHO").replace("Σ","SIGMA").replace("ΙΩΤΑ","IOTA")+"_BINDING_IN_CURRENT_LOCATOR_CATALOGUE":
   # Exact status strings are validated by catalogue membership, without assigning formulas.
   if "NOT_RECOVERED" not in x.get("binding_status","") and "NO_E_" not in x.get("binding_status",""):
    errors.append("UNSUPPORTED_COMPONENT_BINDING:"+x["component"])
 findings={x.get("id") for x in d.get("findings",[])}
 if findings!={"EC-01","EC-02","EC-03","EC-04","EC-05","EC-06"}:errors.append("FINDING_SET_MISMATCH")
 policy=" ".join(d.get("required_policy",[])).casefold()
 for term in ("do not fill missing e_i formulas","not as proven absent","do not compute the geometric mean"):
  if term not in policy:errors.append("POLICY_MISSING:"+term)
 return {"ok":not errors,"error_count":len(errors),"errors":errors,"component_count":len(comps),"finding_count":len(findings),"status":d.get("status")}
if __name__=="__main__":
 r=validate_coverage();print(json.dumps(r,ensure_ascii=False,indent=2));raise SystemExit(0 if r["ok"] else 1)
