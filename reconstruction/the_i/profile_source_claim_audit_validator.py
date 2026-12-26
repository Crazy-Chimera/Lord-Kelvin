"""Conservative source-claim integrity checks for v0.3.72."""
from __future__ import annotations
import json
from pathlib import Path

DEFAULT_PATH = Path(__file__).with_name("substrate_symbol_collision_audit_v0.3.72.json")

def validate_audit(path=DEFAULT_PATH):
    data=json.loads(Path(path).read_text(encoding="utf-8"))
    errors=[]
    claims=data.get("claims",[])
    ids=[c.get("id") for c in claims]
    if len(ids)!=len(set(ids)): errors.append("DUPLICATE_CLAIM_ID")
    if len(claims)!=9: errors.append("UNEXPECTED_CLAIM_COUNT")
    gamma_main=next((c for c in claims if c.get("id")=="GAMMA.SUBSTRATE.C_ONE"),None)
    gamma_gloss=next((c for c in claims if c.get("id")=="GAMMA.GLOSSARY.SUBSTRATE.C_ZERO"),None)
    if not gamma_main or gamma_main.get("binding")!="gamma.convergence_function.C":
        errors.append("GAMMA_MAIN_BINDING_NOT_PRESERVED")
    if not gamma_gloss or gamma_gloss.get("status")!="SOURCE_CONFIRMED_AMBIGUOUS_BINDING":
        errors.append("GAMMA_GLOSSARY_AMBIGUITY_NOT_PRESERVED")
    if gamma_main and gamma_gloss and gamma_main.get("literal_claim")==gamma_gloss.get("literal_claim"):
        errors.append("SOURCE_TENSION_COLLAPSED")
    required={"SC-01","SC-02","SC-03","SC-04","SC-05"}
    if {x.get("id") for x in data.get("findings",[])}!=required:
        errors.append("FINDING_SET_MISMATCH")
    policies=data.get("required_binding_policy",[])
    for phrase in ("never by glyph alone","C_self","unresolved"):
        if not any(phrase.casefold() in p.casefold() for p in policies):
            errors.append("MISSING_BINDING_POLICY:"+phrase)
    return {"ok":not errors,"error_count":len(errors),"errors":errors,
            "claim_count":len(claims),"finding_count":len(data.get("findings",[])),
            "status":data.get("status")}

if __name__=="__main__":
    print(json.dumps(validate_audit(),ensure_ascii=False,indent=2))
    raise SystemExit(0 if validate_audit()["ok"] else 1)
