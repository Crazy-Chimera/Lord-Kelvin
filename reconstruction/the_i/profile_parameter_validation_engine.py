"""Conservative validator for the proposal-only profile parameter registry."""
from __future__ import annotations
import argparse, json
from pathlib import Path
from typing import Any

REQUIRED=("profile_id","namespace","parameter_id","glyph","formula_id","version","source_ref","value","value_class","units","domain","codomain","normalization","calibration","allowed_consumer_profiles","derivation_dependencies","missing_policy","zero_policy","negative_policy","non_finite_policy","conversion","validation_state","semantic_status")
VALUE_CLASSES={"SOURCE_VALUE","TARGET","OBSERVATION","DERIVED","PLACEHOLDER","UNKNOWN"}

def validate_registry(data: Any) -> dict:
    errors=[]; warnings=[]; unknown=[]
    if not isinstance(data,dict) or not isinstance(data.get("records"),list):
        return {"validator":"agent-omega-parameter-validation/0.3.37","ok":False,"error_count":1,"warning_count":0,"unknown_count":0,"diagnostics":[{"code":"REGISTRY_SHAPE","severity":"ERROR","location":"registry","message":"Expected object with records array."}]}
    seen=set()
    for i,row in enumerate(data["records"]):
        loc=f"records[{i}]"
        if not isinstance(row,dict):
            errors.append({"code":"RECORD_TYPE","severity":"ERROR","location":loc,"message":"Record must be an object."}); continue
        for key in REQUIRED:
            if key not in row:
                errors.append({"code":"FIELD_MISSING","severity":"ERROR","location":loc,"message":f"Missing {key}."})
        if any(not isinstance(row.get(k),str) or not row[k].strip() for k in ("profile_id","namespace","parameter_id","formula_id","version","glyph")):
            errors.append({"code":"IDENTITY_INVALID","severity":"ERROR","location":loc,"message":"Identity fields must be non-empty strings."})
        key=tuple(row.get(k) for k in ("profile_id","namespace","parameter_id","formula_id","version"))
        if key in seen: errors.append({"code":"DUPLICATE_KEY","severity":"ERROR","location":loc,"message":"Duplicate composite registry key."})
        seen.add(key)
        if row.get("value_class") not in VALUE_CLASSES:
            errors.append({"code":"VALUE_CLASS_INVALID","severity":"ERROR","location":loc,"message":"Unsupported value_class."})
        src=row.get("source_ref")
        if not isinstance(src,dict) or not all(isinstance(src.get(k),str) and src[k].strip() for k in ("source_id","authority")):
            errors.append({"code":"SOURCE_REF_INVALID","severity":"ERROR","location":loc,"message":"source_ref requires source_id and authority."})
        elif not src.get("locator"):
            unknown.append({"code":"SOURCE_LOCATOR_UNKNOWN","severity":"UNKNOWN","location":loc,"message":"Exact source locator is not available; source traceability remains incomplete."})
        if row.get("value_class")=="UNKNOWN" or row.get("semantic_status") in ("UNKNOWN","PARTIAL","SYMBOLIC_ONLY"):
            unknown.append({"code":"PARAMETER_SEMANTICS_UNKNOWN","severity":"UNKNOWN","location":loc,"message":"Source does not define a complete executable parameter contract."})
        for field in ("units","domain","codomain","calibration"):
            if row.get(field) is None:
                unknown.append({"code":"CONTRACT_FIELD_UNKNOWN","severity":"UNKNOWN","location":loc+"."+field,"message":f"{field} is not specified; cannot return PASS."})
        conv=row.get("conversion")
        if isinstance(conv,dict) and conv.get("approved") is True and not conv.get("evidence_refs"):
            errors.append({"code":"CONVERSION_EVIDENCE_MISSING","severity":"ERROR","location":loc+".conversion","message":"Approved conversion requires evidence_refs."})
        if row.get("value_class")=="TARGET" and row.get("profile_id")!="prime_omega":
            warnings.append({"code":"TARGET_SCOPE_REVIEW","severity":"WARNING","location":loc,"message":"Target-valued record is outside the PRIME-Ω target profile; review scope."})
        consumers=row.get("allowed_consumer_profiles")
        if isinstance(consumers,list) and row.get("profile_id") not in consumers:
            warnings.append({"code":"OWNER_NOT_CONSUMER","severity":"WARNING","location":loc,"message":"Owning profile is not listed among allowed consumers."})
    return {"validator":"agent-omega-parameter-validation/0.3.37","mode":"conservative_structural","ok":not errors,"error_count":len(errors),"warning_count":len(warnings),"unknown_count":len(unknown),"diagnostics":errors+warnings+unknown,"limitations":["No equation evaluation, unit algebra, JSON Schema execution, source-PDF re-extraction or empirical validation is performed.","UNKNOWN is not PASS; missing contracts are deliberately not inferred.","The registry is proposal-only and does not change THE I objective or the source equation registry."]}

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--json",action="store_true")
    parser.add_argument("--registry",default=str(Path(__file__).with_name("profile_parameter_registry_proposal.json")))
    args=parser.parse_args()
    report=validate_registry(json.loads(Path(args.registry).read_text(encoding="utf-8")))
    print(json.dumps(report,ensure_ascii=False,indent=2))
    raise SystemExit(0 if report["ok"] else 1)

if __name__=="__main__": main()
