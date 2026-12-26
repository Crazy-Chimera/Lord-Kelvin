"""Conservative profile-aware method decision gate (v0.3.89).

This module does not infer task/method fit. The caller must provide an explicit
fit assertion and its evidence reference. Analytic eligibility never implies
permission or capability to execute a method.
"""
from __future__ import annotations

import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
REGISTER = ROOT / "profile_method_eligibility_v0.3.88.json"

FIT_STATES = {"SUPPORTED", "NOT_ESTABLISHED", "INCOMPATIBLE"}
ANALYTIC_EVIDENCE = {
    "SOURCE_DESCRIBED", "PARTIAL_SPECIFICATION", "HISTORICAL_REPORT_ONLY",
    "SPECIFICATION_ONLY", "PLAN_ONLY", "SYMBOLIC_ONLY", "SOURCE_REGISTRY_ONLY",
}
DEPTH_MODES = {"CLASSICAL", "ADVANCED", "SUPER"}

def _load_register(path: str | Path = REGISTER) -> dict[str, Any]:
    return json.loads(Path(path).read_text(encoding="utf-8"))

def decide_profile_method(
    *,
    task_type: str | None,
    active_profile_id: str | None,
    method_id: str | None,
    task_method_fit: str | None,
    fit_evidence_ref: str | None = None,
    execution_requested: bool = False,
    phi_r3_authorized: bool = False,
    depth_mode: str | None = None,
    register_path: str | Path = REGISTER,
) -> dict[str, Any]:
    """Return a conservative decision; no task/method semantic matching is inferred."""
    result = {
        "decision_engine": "agent-omega.profile-method-decision-gate/0.3.89",
        "task_type": task_type,
        "active_profile_id": active_profile_id,
        "method_id": method_id,
        "analytic_status": "UNKNOWN",
        "execution_status": "NOT_REQUESTED" if not execution_requested else "EXECUTION_NOT_VERIFIED",
        "fallback_status": "NOT_REQUESTED",
        "depth_mode_status": "UNKNOWN",
        "depth_mode": None,
        "reasons": [],
        "claims": {
            "task_method_fit_inferred": False,
            "execution_authorized": False,
            "runtime_capability_verified": False,
            "profile_identity_changed": False,
            "profile_parameters_changed": False,
        },
    }

    if not task_type or not active_profile_id or not method_id:
        result["reasons"].append("EXPLICIT_TASK_PROFILE_AND_METHOD_REQUIRED")
        return result

    if depth_mode is not None:
        if depth_mode not in DEPTH_MODES:
            result["reasons"].append("INVALID_RECURSION_DEPTH_MODE")
        else:
            result["depth_mode"] = depth_mode
            result["depth_mode_status"] = "CALLER_SUPPLIED_NOT_OPTIMIZED"
    else:
        result["reasons"].append("RECURSION_DEPTH_MODE_NOT_SELECTED")

    if task_method_fit not in FIT_STATES:
        result["reasons"].append("EXPLICIT_TASK_METHOD_FIT_REQUIRED")
        return result
    if task_method_fit == "SUPPORTED" and not fit_evidence_ref:
        result["reasons"].append("FIT_EVIDENCE_REFERENCE_REQUIRED")
        return result

    register = _load_register(register_path)
    profile = next(
        (row for row in register.get("records", [])
         if row.get("profile_id") == active_profile_id),
        None,
    )
    if profile is None:
        result["reasons"].append("ACTIVE_PROFILE_NOT_IN_ELIGIBILITY_REGISTER")
        return result
    claim = next(
        (item for item in profile.get("method_claims", [])
         if item.get("method_id") == method_id),
        None,
    )
    if claim is None:
        result["reasons"].append("METHOD_NOT_REGISTERED_FOR_ACTIVE_PROFILE")
        return result

    evidence = claim.get("evidence_status")
    implementation = claim.get("implementation_status")
    if task_method_fit == "SUPPORTED" and evidence in ANALYTIC_EVIDENCE:
        result["analytic_status"] = "PROFILE_METHOD_ANALYTICALLY_ELIGIBLE"
        result["reasons"].append("FIT_ASSERTION_ACCEPTED_WITH_CALLER_SUPPLIED_EVIDENCE")
    elif task_method_fit == "INCOMPATIBLE":
        result["analytic_status"] = "NOT_APPLICABLE"
        result["reasons"].append("CALLER_MARKED_METHOD_INCOMPATIBLE_WITH_TASK")
    else:
        result["analytic_status"] = "UNKNOWN"
        result["reasons"].append("TASK_METHOD_FIT_NOT_ESTABLISHED")

    # The v0.3.88 register contains no verified executable implementation status.
    if execution_requested:
        result["execution_status"] = "EXECUTION_NOT_VERIFIED"
        result["reasons"].append("REGISTER_DOES_NOT_VERIFY_EXECUTABLE_RUNTIME")
    if task_method_fit in {"NOT_ESTABLISHED", "INCOMPATIBLE"} and phi_r3_authorized:
        result["fallback_status"] = "FALLBACK_TO_PHI_R3"
        result["reasons"].append("FALLBACK_AUTHORIZED_BUT_NOT_EXECUTED")
    elif task_method_fit in {"NOT_ESTABLISHED", "INCOMPATIBLE"}:
        result["fallback_status"] = "UNKNOWN"
        result["reasons"].append("PHI_R3_FALLBACK_NOT_AUTHORIZED")
    else:
        result["fallback_status"] = "NOT_REQUIRED"

    result["source_evidence_status"] = evidence
    result["implementation_status"] = implementation
    result["validation_status"] = claim.get("validation_status")
    result["fit_evidence_ref"] = fit_evidence_ref
    return result

if __name__ == "__main__":
    print(json.dumps({
        "engine": "agent-omega.profile-method-decision-gate/0.3.89",
        "status": "LIBRARY_ONLY_EXPLICIT_INPUT_REQUIRED",
        "automatic_task_method_matching": False,
        "execution_authorization": False,
    }, ensure_ascii=False, indent=2))
