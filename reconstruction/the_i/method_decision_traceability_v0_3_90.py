"""Structural traceability validator for profile-aware method decisions (v0.3.90).

Validates provenance completeness only. It does not validate truth, mathematical
correctness, task/method fit, execution, or runtime behavior.
"""
from __future__ import annotations
from typing import Any

SCHEMA_VERSION = "agent-omega.method-decision-trace/0.3.90"
EVENT_TYPES = {"DECISION_RECORDED", "ANALYSIS_RECORDED", "EXECUTION_ATTEMPT_RECORDED",
               "VALIDATION_RECORDED", "FALLBACK_ROUTED"}
DECISION_STATUSES = {"PROFILE_METHOD_ANALYTICALLY_ELIGIBLE", "EXECUTION_NOT_VERIFIED",
                     "FALLBACK_TO_PHI_R3", "NOT_APPLICABLE", "UNKNOWN"}
FIT_STATES = {"SUPPORTED", "NOT_ESTABLISHED", "INCOMPATIBLE"}
EXECUTION_STATUSES = {"NOT_ATTEMPTED", "ATTEMPTED", "NOT_RUN", "SUCCEEDED", "FAILED", "UNKNOWN", "VERIFIED"}
REQUIRED = {"trace_id", "event_type", "timestamp", "task_type", "active_profile_id",
            "method_id", "task_method_fit", "fit_evidence_ref", "decision_status",
            "decision_evidence_refs", "execution_status", "execution_evidence_refs",
            "fallback_status", "depth_mode", "depth_mode_basis", "validation_status",
            "validation_evidence_refs", "prior_trace_id"}

def validate_trace_records(records: Any) -> dict[str, Any]:
    errors: list[str] = []
    warnings: list[str] = []
    if not isinstance(records, list):
        return {"ok": False, "record_count": 0, "errors": ["RECORDS_MUST_BE_A_LIST"], "warnings": []}
    seen: set[str] = set()
    for i, row in enumerate(records):
        prefix = f"RECORD_{i}"
        if not isinstance(row, dict):
            errors.append(f"{prefix}:MUST_BE_OBJECT")
            continue
        missing = sorted(REQUIRED - set(row))
        for key in missing:
            errors.append(f"{prefix}:MISSING:{key}")
        tid = row.get("trace_id")
        if isinstance(tid, str) and tid:
            if tid in seen:
                errors.append(f"{prefix}:DUPLICATE_TRACE_ID:{tid}")
            seen.add(tid)
        else:
            errors.append(f"{prefix}:INVALID_TRACE_ID")
        if row.get("event_type") not in EVENT_TYPES:
            errors.append(f"{prefix}:INVALID_EVENT_TYPE")
        if row.get("task_method_fit") not in FIT_STATES:
            errors.append(f"{prefix}:INVALID_TASK_METHOD_FIT")
        if row.get("decision_status") not in DECISION_STATUSES:
            errors.append(f"{prefix}:INVALID_DECISION_STATUS")
        if row.get("execution_status") not in EXECUTION_STATUSES:
            errors.append(f"{prefix}:INVALID_EXECUTION_STATUS")
        for field in ("decision_evidence_refs", "execution_evidence_refs", "validation_evidence_refs"):
            if field in row and (not isinstance(row[field], list) or any(not isinstance(x, str) or not x for x in row[field])):
                errors.append(f"{prefix}:INVALID_EVIDENCE_LIST:{field}")
        if row.get("task_method_fit") == "SUPPORTED" and not row.get("fit_evidence_ref"):
            errors.append(f"{prefix}:SUPPORTED_FIT_REQUIRES_EVIDENCE")
        if row.get("decision_status") == "PROFILE_METHOD_ANALYTICALLY_ELIGIBLE" and not row.get("decision_evidence_refs"):
            errors.append(f"{prefix}:ELIGIBILITY_REQUIRES_DECISION_EVIDENCE")
        if row.get("execution_status") in {"SUCCEEDED", "FAILED"} and not row.get("execution_evidence_refs"):
            errors.append(f"{prefix}:EXECUTION_OUTCOME_REQUIRES_EVIDENCE")
        if row.get("event_type") == "EXECUTION_ATTEMPT_RECORDED" and row.get("execution_status") == "NOT_ATTEMPTED":
            errors.append(f"{prefix}:EXECUTION_ATTEMPT_CONTRADICTS_STATUS")
        if row.get("depth_mode") is not None and row.get("depth_mode") not in {"CLASSICAL", "ADVANCED", "SUPER"}:
            errors.append(f"{prefix}:INVALID_DEPTH_MODE")
        if row.get("depth_mode") is not None and not row.get("depth_mode_basis"):
            errors.append(f"{prefix}:DEPTH_MODE_BASIS_REQUIRED")
        if row.get("validation_status") in {"PASSED", "FAILED"} and not row.get("validation_evidence_refs"):
            errors.append(f"{prefix}:VALIDATION_OUTCOME_REQUIRES_EVIDENCE")
        if row.get("prior_trace_id") and row["prior_trace_id"] not in seen:
            warnings.append(f"{prefix}:PRIOR_TRACE_NOT_YET_SEEN_OR_EXTERNAL")
        # A trace record is evidence bookkeeping, never proof of runtime capability.
        if row.get("execution_status") == "VERIFIED":
            warnings.append(f"{prefix}:EXECUTION_VERIFIED_CLAIM_REQUIRES_INDEPENDENT_REVIEW")
    return {"ok": not errors, "schema_version": SCHEMA_VERSION, "record_count": len(records),
            "errors": errors, "warnings": warnings,
            "validation_scope": "STRUCTURAL_TRACEABILITY_ONLY"}

if __name__ == "__main__":
    print({"schema_version": SCHEMA_VERSION, "status": "STRUCTURAL_VALIDATOR_READY",
           "automatic_execution": False, "runtime_claim_validation": False})
