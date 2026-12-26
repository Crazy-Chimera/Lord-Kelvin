"""Conservative cross-profile reconciliation audit (v0.3.93).

Joins explicit profile/method registry records, decision traces, execution
contracts and evidence packages. It checks identity and reference consistency
only; it does not infer capability, eligibility, authorization or truth.
"""
from __future__ import annotations
from typing import Any

SCHEMA_VERSION = "agent-omega.cross-profile-evidence-reconciliation/0.3.93"
NOT_APPLICABLE = {"NOT_APPLICABLE"}
LIFECYCLE_KIND = "LIFECYCLE_MILESTONE"

def _text(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())

def _refs(value: Any) -> list[str] | None:
    if value is None:
        return []
    if isinstance(value, str) and value.strip():
        return [value]
    if isinstance(value, list) and all(_text(x) for x in value):
        return value
    return None

def audit_cross_profile_reconciliation(
    profile_registry: Any,
    decision_trace_records: Any,
    execution_contract: Any,
    evidence_package: Any,
) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    if not isinstance(profile_registry, dict) or not isinstance(profile_registry.get("records"), list):
        return {"ok": False, "schema_version": SCHEMA_VERSION,
                "errors": ["PROFILE_REGISTRY_RECORDS_REQUIRED"], "warnings": [],
                "scope": "STRUCTURAL_IDENTITY_AND_REFERENCE_RECONCILIATION_ONLY"}
    if not isinstance(decision_trace_records, list):
        errors.append("DECISION_TRACE_RECORDS_MUST_BE_LIST")
        decision_trace_records = []
    if not isinstance(execution_contract, dict):
        errors.append("EXECUTION_CONTRACT_MUST_BE_OBJECT")
        execution_contract = {}
    if not isinstance(evidence_package, dict):
        errors.append("EVIDENCE_PACKAGE_MUST_BE_OBJECT")
        evidence_package = {}

    profile_id = execution_contract.get("active_profile_id")
    method_id = execution_contract.get("method_id")
    contract_id = execution_contract.get("contract_id")
    if not _text(profile_id):
        errors.append("CONTRACT_ACTIVE_PROFILE_ID_REQUIRED")
    if not _text(method_id):
        errors.append("CONTRACT_METHOD_ID_REQUIRED")
    if not _text(contract_id):
        errors.append("CONTRACT_ID_REQUIRED")

    profiles = [p for p in profile_registry["records"]
                if isinstance(p, dict) and p.get("profile_id") == profile_id]
    if len(profiles) != 1:
        errors.append("ACTIVE_PROFILE_NOT_UNIQUELY_REGISTERED")
        profile = {}
    else:
        profile = profiles[0]
    if profile.get("object_kind") == LIFECYCLE_KIND:
        errors.append("LIFECYCLE_MILESTONE_CANNOT_BE_ACTIVE_PROFILE")
    claims = profile.get("method_claims", [])
    if not isinstance(claims, list):
        errors.append("PROFILE_METHOD_CLAIMS_MUST_BE_LIST")
        claims = []
    methods = [m for m in claims if isinstance(m, dict) and m.get("method_id") == method_id]
    if len(methods) != 1:
        errors.append("METHOD_NOT_UNIQUELY_REGISTERED_UNDER_ACTIVE_PROFILE")
        method = {}
    else:
        method = methods[0]
    if method.get("evidence_status") in NOT_APPLICABLE:
        errors.append("PROFILE_METHOD_IS_NOT_APPLICABLE")
    elif method and method.get("evidence_status") not in {
        "SOURCE_DESCRIBED", "PARTIAL_SPECIFICATION", "HISTORICAL_REPORT_ONLY",
        "SPECIFICATION_ONLY", "PLAN_ONLY", "SYMBOLIC_ONLY", "SOURCE_REGISTRY_ONLY"
    }:
        warnings.append("METHOD_EVIDENCE_STATUS_UNRECOGNIZED_OR_UNKNOWN")
    if method.get("implementation_status") not in (None, "NOT_VERIFIED"):
        warnings.append("IMPLEMENTATION_STATUS_IS_REGISTRY_DESCRIPTION_NOT_RUNTIME_PROOF")
    if not decision_trace_records:
        warnings.append("NO_DECISION_TRACE_RECORDS_SUPPLIED")
    for i, row in enumerate(decision_trace_records):
        if not isinstance(row, dict):
            errors.append(f"TRACE_RECORD_NOT_OBJECT:{i}")
            continue
        if row.get("active_profile_id") != profile_id:
            errors.append(f"TRACE_PROFILE_MISMATCH:{i}")
        if row.get("method_id") != method_id:
            errors.append(f"TRACE_METHOD_MISMATCH:{i}")

    if execution_contract.get("active_profile_id") != profile_id:
        errors.append("CONTRACT_PROFILE_IDENTITY_MISMATCH")
    if execution_contract.get("method_id") != method_id:
        errors.append("CONTRACT_METHOD_IDENTITY_MISMATCH")
    if evidence_package.get("contract_id") != contract_id:
        errors.append("EVIDENCE_PACKAGE_CONTRACT_ID_MISMATCH")

    links = evidence_package.get("contract_links")
    if not isinstance(links, dict):
        errors.append("EVIDENCE_CONTRACT_LINKS_REQUIRED")
        links = {}
    # Reconcile references only when the contract declares them. This does not
    # prove that linked artifacts exist or that the claims are true.
    checks = [
        ("fit_evidence_refs", execution_contract.get("fit_evidence_refs"), "FIT_EVIDENCE_REFERENCE_MISMATCH"),
        ("authorization_ref", (execution_contract.get("authorization") or {}).get("authorization_ref")
         if isinstance(execution_contract.get("authorization"), dict) else None, "AUTHORIZATION_REFERENCE_MISMATCH"),
        ("implementation_ref", (execution_contract.get("implementation") or {}).get("verification_ref")
         if isinstance(execution_contract.get("implementation"), dict) else None, "IMPLEMENTATION_REFERENCE_MISMATCH"),
        ("execution_evidence_ref", (execution_contract.get("execution") or {}).get("evidence_ref")
         if isinstance(execution_contract.get("execution"), dict) else None, "EXECUTION_REFERENCE_MISMATCH"),
        ("validation_evidence_ref", (execution_contract.get("independent_validation") or {}).get("evidence_ref")
         if isinstance(execution_contract.get("independent_validation"), dict) else None, "VALIDATION_REFERENCE_MISMATCH"),
        ("failure_evidence_ref", (execution_contract.get("failure_and_rollback") or {}).get("evidence_ref")
         if isinstance(execution_contract.get("failure_and_rollback"), dict) else None, "FAILURE_REFERENCE_MISMATCH"),
        ("fallback_authorization_ref", (execution_contract.get("fallback") or {}).get("authorization_ref")
         if isinstance(execution_contract.get("fallback"), dict) else None, "FALLBACK_REFERENCE_MISMATCH"),
    ]
    for field, contract_value, error_code in checks:
        contract_refs = _refs(contract_value)
        package_refs = _refs(links.get(field))
        if contract_refs is None or package_refs is None:
            errors.append(f"INVALID_REFERENCE_SHAPE:{field}")
        elif (contract_value is not None or links.get(field) is not None) and sorted(contract_refs) != sorted(package_refs):
            errors.append(error_code)

    return {
        "ok": not errors,
        "schema_version": SCHEMA_VERSION,
        "active_profile_id": profile_id,
        "method_id": method_id,
        "contract_id": contract_id,
        "profile_object_kind": profile.get("object_kind"),
        "method_evidence_status": method.get("evidence_status"),
        "trace_record_count": len(decision_trace_records),
        "errors": errors,
        "warnings": warnings,
        "scope": "STRUCTURAL_IDENTITY_AND_REFERENCE_RECONCILIATION_ONLY",
        "capability_validation": "NOT_PERFORMED",
        "analytical_eligibility_reassessment": "NOT_PERFORMED",
        "authorization_validation": "NOT_PERFORMED",
        "implementation_verification": "NOT_PERFORMED",
        "execution_validation": "NOT_PERFORMED",
        "evidence_truth_sufficiency_and_authenticity": "NOT_PERFORMED",
        "cross_profile_method_promotion": "PROHIBITED",
    }

if __name__ == "__main__":
    print({"schema_version": SCHEMA_VERSION, "status": "STRUCTURAL_AUDITOR_READY",
           "capability_validation": "NOT_PERFORMED"})
