"""Conservative source-aware method eligibility audit (v0.3.88)."""
from __future__ import annotations
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TAXONOMY = ROOT / "canonical_profile_object_taxonomy_v0.3.74.json"
REGISTER = ROOT / "profile_method_eligibility_v0.3.88.json"

ALLOWED_EVIDENCE = {"SOURCE_DESCRIBED", "PARTIAL_SPECIFICATION", "HISTORICAL_REPORT_ONLY", "SPECIFICATION_ONLY", "PLAN_ONLY", "SYMBOLIC_ONLY", "SOURCE_REGISTRY_ONLY", "NOT_APPLICABLE"}
ALLOWED_IMPLEMENTATION = {"NOT_VERIFIED", "PARTIAL_RECONSTRUCTION_ONLY", "NOT_IMPLEMENTED", "NOT_APPLICABLE"}
ALLOWED_VALIDATION = {"NOT_ASSESSED", "STRUCTURAL_REGISTER_VALIDATION_ONLY"}
NON_PROFILE_KINDS = {"LIFECYCLE_MILESTONE", "IDEAL_TERMINAL_STATE_CONCEPT", "SOURCE_LAYER_CATALOGUE"}

def _load(path):
    return json.loads(Path(path).read_text(encoding="utf-8"))

def validate_profile_method_eligibility(taxonomy_path=TAXONOMY, register_path=REGISTER):
    taxonomy = _load(taxonomy_path)
    register = _load(register_path)
    expected = {r["legacy_id"]: r for r in taxonomy.get("records", [])}
    records = register.get("records", [])
    errors = []
    ids = [r.get("profile_id") for r in records]
    if len(ids) != len(set(ids)):
        errors.append("DUPLICATE_PROFILE_METHOD_RECORD")
    if set(ids) != set(expected):
        errors.append("TAXONOMY_COVERAGE_MISMATCH")
    for record in records:
        pid = record.get("profile_id")
        source = expected.get(pid)
        if source is None:
            continue
        if record.get("canonical_id") != source.get("canonical_id"):
            errors.append(f"CANONICAL_ID_MISMATCH:{pid}")
        if record.get("object_kind") != source.get("object_kind"):
            errors.append(f"OBJECT_KIND_MISMATCH:{pid}")
        claims = record.get("method_claims")
        if not isinstance(claims, list) or not claims:
            errors.append(f"METHOD_CLAIMS_REQUIRED:{pid}")
            continue
        for claim in claims:
            mid = claim.get("method_id", "<missing>")
            if claim.get("evidence_status") not in ALLOWED_EVIDENCE:
                errors.append(f"INVALID_EVIDENCE_STATUS:{pid}:{mid}")
            if claim.get("implementation_status") not in ALLOWED_IMPLEMENTATION:
                errors.append(f"INVALID_IMPLEMENTATION_STATUS:{pid}:{mid}")
            if claim.get("validation_status") not in ALLOWED_VALIDATION:
                errors.append(f"INVALID_VALIDATION_STATUS:{pid}:{mid}")
            if not claim.get("description") or not claim.get("scope_limit"):
                errors.append(f"INCOMPLETE_METHOD_CLAIM:{pid}:{mid}")
            if not claim.get("evidence_refs"):
                errors.append(f"MISSING_EVIDENCE_REFERENCE:{pid}:{mid}")
            if claim.get("implementation_status") == "PARTIAL_RECONSTRUCTION_ONLY" and claim.get("evidence_status") != "PARTIAL_SPECIFICATION":
                errors.append(f"RECONSTRUCTION_WITHOUT_PARTIAL_SPECIFICATION:{pid}:{mid}")
            if record.get("object_kind") in NON_PROFILE_KINDS and claim.get("implementation_status") not in {"NOT_IMPLEMENTED", "NOT_APPLICABLE", "NOT_VERIFIED"}:
                errors.append(f"NON_PROFILE_EXECUTION_PROMOTION:{pid}:{mid}")
            if claim.get("validation_status") == "STRUCTURAL_REGISTER_VALIDATION_ONLY" and claim.get("implementation_status") == "NOT_VERIFIED":
                errors.append(f"REGISTER_VALIDATION_MISUSED_AS_RUNTIME_VALIDATION:{pid}:{mid}")
    return {
        "validator": "agent-omega-profile-method-eligibility/0.3.88",
        "ok": not errors,
        "error_count": len(errors),
        "errors": errors,
        "taxonomy_record_count": len(expected),
        "method_record_count": len(records),
        "method_claim_count": sum(len(r.get("method_claims", [])) for r in records),
        "active_runtime_profile_claims": 0,
        "runtime_validation_claims": 0,
        "status": "SOURCE_AWARE_ELIGIBILITY_REGISTER_ONLY",
    }

if __name__ == "__main__":
    result = validate_profile_method_eligibility()
    print(json.dumps(result, ensure_ascii=False, indent=2))
    raise SystemExit(0 if result["ok"] else 1)
