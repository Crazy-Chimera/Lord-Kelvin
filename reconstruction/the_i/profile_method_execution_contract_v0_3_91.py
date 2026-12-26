"""Conservative execution-contract validator (v0.3.91).

This module validates the shape and evidence gates of an execution request.
It does not execute methods, grant permissions, verify implementations, or
validate mathematical/empirical correctness.
"""
from __future__ import annotations
from typing import Any

SCHEMA_VERSION = "agent-omega.profile-method-execution-contract/0.3.91"
ANALYTICAL = {"NOT_ESTABLISHED", "ANALYTICALLY_ELIGIBLE", "INELIGIBLE", "UNKNOWN"}
AUTHORIZATION = {"NOT_REQUESTED", "AUTHORIZED", "DENIED", "UNKNOWN"}
IMPLEMENTATION = {"NOT_VERIFIED", "VERIFIED", "UNAVAILABLE", "UNKNOWN"}
ATTEMPT = {"NOT_ATTEMPTED", "ATTEMPTED", "UNKNOWN"}
EXECUTION = {"NOT_RUN", "SUCCEEDED", "FAILED", "UNKNOWN"}
VALIDATION = {"NOT_VALIDATED", "PASSED", "FAILED", "UNKNOWN"}
FALLBACK = {"NOT_REQUESTED", "ROUTED_WITH_AUTHORIZATION", "DENIED", "UNKNOWN"}
REQUIRED = {
    "contract_id", "task_type", "active_profile_id", "method_id",
    "fit_decision", "fit_evidence_refs", "input_data_refs", "preconditions",
    "constraints", "authorization", "implementation", "execution",
    "expected_output_schema_ref", "invariant_checks", "independent_validation",
    "failure_and_rollback", "fallback", "original_R", "recursion_depth_mode",
    "recursion_depth_mode_basis",
}

def _nonempty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())

def _string_list(value: Any) -> bool:
    return isinstance(value, list) and all(_nonempty_string(x) for x in value)

def validate_execution_contract(record: Any) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    if not isinstance(record, dict):
        return {"ok": False, "errors": ["CONTRACT_MUST_BE_OBJECT"], "warnings": [],
                "schema_version": SCHEMA_VERSION, "validation_scope": "STRUCTURAL_GATES_ONLY"}
    for key in sorted(REQUIRED - set(record)):
        errors.append(f"MISSING:{key}")
    if not _nonempty_string(record.get("contract_id")):
        errors.append("INVALID_CONTRACT_ID")
    for key in ("task_type", "active_profile_id", "method_id"):
        if not _nonempty_string(record.get(key)):
            errors.append(f"INVALID:{key}")
    for key in ("fit_evidence_refs", "input_data_refs", "preconditions", "constraints", "invariant_checks"):
        if not _string_list(record.get(key)):
            errors.append(f"INVALID_STRING_LIST:{key}")
    if record.get("fit_decision") not in ANALYTICAL:
        errors.append("INVALID_FIT_DECISION")
    elif record.get("fit_decision") == "ANALYTICALLY_ELIGIBLE" and not record.get("fit_evidence_refs"):
        errors.append("ANALYTICAL_ELIGIBILITY_REQUIRES_EVIDENCE")

    auth = record.get("authorization")
    if not isinstance(auth, dict):
        errors.append("AUTHORIZATION_MUST_BE_OBJECT")
        auth = {}
    if auth.get("status") not in AUTHORIZATION:
        errors.append("INVALID_AUTHORIZATION_STATUS")
    if auth.get("status") == "AUTHORIZED":
        if not _nonempty_string(auth.get("authorization_ref")):
            errors.append("AUTHORIZED_REQUIRES_AUTHORIZATION_REF")
        if not _nonempty_string(auth.get("authorized_by")):
            errors.append("AUTHORIZED_REQUIRES_AUTHORIZED_BY")
        if not _nonempty_string(auth.get("scope")):
            errors.append("AUTHORIZED_REQUIRES_SCOPE")

    impl = record.get("implementation")
    if not isinstance(impl, dict):
        errors.append("IMPLEMENTATION_MUST_BE_OBJECT")
        impl = {}
    if impl.get("status") not in IMPLEMENTATION:
        errors.append("INVALID_IMPLEMENTATION_STATUS")
    if impl.get("status") == "VERIFIED" and not _nonempty_string(impl.get("verification_ref")):
        errors.append("VERIFIED_IMPLEMENTATION_REQUIRES_VERIFICATION_REF")

    execution = record.get("execution")
    if not isinstance(execution, dict):
        errors.append("EXECUTION_MUST_BE_OBJECT")
        execution = {}
    if execution.get("attempt_status") not in ATTEMPT:
        errors.append("INVALID_ATTEMPT_STATUS")
    if execution.get("outcome") not in EXECUTION:
        errors.append("INVALID_EXECUTION_OUTCOME")
    if execution.get("outcome") in {"SUCCEEDED", "FAILED"}:
        if execution.get("attempt_status") != "ATTEMPTED":
            errors.append("EXECUTION_OUTCOME_REQUIRES_ATTEMPT")
        if not _nonempty_string(execution.get("evidence_ref")):
            errors.append("EXECUTION_OUTCOME_REQUIRES_EVIDENCE")
    if execution.get("attempt_status") == "ATTEMPTED":
        if record.get("fit_decision") != "ANALYTICALLY_ELIGIBLE":
            errors.append("ATTEMPT_REQUIRES_ANALYTICAL_ELIGIBILITY")
        if auth.get("status") != "AUTHORIZED":
            errors.append("ATTEMPT_REQUIRES_EXPLICIT_AUTHORIZATION")
        if impl.get("status") != "VERIFIED":
            errors.append("ATTEMPT_REQUIRES_VERIFIED_IMPLEMENTATION")

    if not _nonempty_string(record.get("expected_output_schema_ref")):
        errors.append("EXPECTED_OUTPUT_SCHEMA_REF_REQUIRED")
    validation = record.get("independent_validation")
    if not isinstance(validation, dict):
        errors.append("INDEPENDENT_VALIDATION_MUST_BE_OBJECT")
        validation = {}
    if validation.get("status") not in VALIDATION:
        errors.append("INVALID_VALIDATION_STATUS")
    if validation.get("status") in {"PASSED", "FAILED"} and not _nonempty_string(validation.get("evidence_ref")):
        errors.append("VALIDATION_OUTCOME_REQUIRES_EVIDENCE")
    if validation.get("status") == "PASSED" and execution.get("outcome") != "SUCCEEDED":
        errors.append("VALIDATION_PASS_REQUIRES_SUCCESSFUL_EXECUTION")

    failure = record.get("failure_and_rollback")
    if not isinstance(failure, dict):
        errors.append("FAILURE_AND_ROLLBACK_MUST_BE_OBJECT")
    else:
        if failure.get("status") not in {"NOT_APPLICABLE", "NOT_TRIGGERED", "RECORDED", "UNKNOWN"}:
            errors.append("INVALID_FAILURE_ROLLBACK_STATUS")
        if failure.get("status") == "RECORDED" and not _nonempty_string(failure.get("evidence_ref")):
            errors.append("FAILURE_ROLLBACK_RECORD_REQUIRES_EVIDENCE")

    fallback = record.get("fallback")
    if not isinstance(fallback, dict):
        errors.append("FALLBACK_MUST_BE_OBJECT")
        fallback = {}
    if fallback.get("status") not in FALLBACK:
        errors.append("INVALID_FALLBACK_STATUS")
    if fallback.get("status") == "ROUTED_WITH_AUTHORIZATION" and not _nonempty_string(fallback.get("authorization_ref")):
        errors.append("FALLBACK_ROUTING_REQUIRES_AUTHORIZATION_REF")

    if "original_R" in record and record.get("original_R") is not None:
        warnings.append("ORIGINAL_R_IS_PRESERVED_AS_PROFILE_DATA_NOT_RECURSION_DEPTH_MODE")
    if record.get("recursion_depth_mode") is not None and record.get("recursion_depth_mode") not in {"CLASSICAL", "ADVANCED", "SUPER"}:
        errors.append("INVALID_RECURSION_DEPTH_MODE")
    if record.get("recursion_depth_mode") is not None and not _nonempty_string(record.get("recursion_depth_mode_basis")):
        errors.append("RECURSION_DEPTH_MODE_REQUIRES_CALLER_BASIS")
    if execution.get("attempt_status") == "NOT_ATTEMPTED" and execution.get("outcome") == "SUCCEEDED":
        errors.append("SUCCESS_WITHOUT_ATTEMPT")
    return {
        "ok": not errors, "schema_version": SCHEMA_VERSION,
        "contract_id": record.get("contract_id"), "errors": errors, "warnings": warnings,
        "validation_scope": "STRUCTURAL_GATES_ONLY",
        "automatic_execution": False, "authorization_granted_by_validator": False,
        "implementation_verified_by_validator": False,
    }

if __name__ == "__main__":
    print({"schema_version": SCHEMA_VERSION, "status": "CONTRACT_VALIDATOR_READY",
           "automatic_execution": False, "authorization_granted": False})
