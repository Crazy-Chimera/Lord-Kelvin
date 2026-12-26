"""Conservative profile-aware method decision gate (v0.3.89)."""
from __future__ import annotations
import json
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent
REGISTER = ROOT / "profile_method_eligibility_v0.3.88.json"
FIT_STATES = {"SUPPORTED", "NOT_ESTABLISHED", "INCOMPATIBLE"}
ANALYTIC_EVIDENCE = {"SOURCE_DESCRIBED", "PARTIAL_SPECIFICATION", "HISTORICAL_REPORT_ONLY", "SPECIFICATION_ONLY", "PLAN_ONLY", "SYMBOLIC_ONLY", "SOURCE_REGISTRY_ONLY"}
DEPTH_MODES = {"CLASSICAL", "ADVANCED", "SUPER"}

def decide_profile_method(*, task_type: str | None, active_profile_id: str | None,
    method_id: str | None, task_method_fit: str | None, fit_evidence_ref: str | None = None,
    execution_requested: bool = False, phi_r3_authorized: bool = False,
    depth_mode: str | None = None, register_path: str | Path = REGISTER) -> dict[str, Any]:
    """Return a conservative decision; task/method fit is never inferred."""
    out = {
        "decision_engine": "agent-omega.profile-method-decision-gate/0.3.89",
        "task_type": task_type, "active_profile_id": active_profile_id, "method_id": method_id,
        "analytic_status": "UNKNOWN",
        "execution_status": "EXECUTION_NOT_VERIFIED" if execution_requested else "NOT_REQUESTED",
        "fallback_status": "NOT_REQUESTED", "depth_mode_status": "UNKNOWN", "depth_mode": None,
        "reasons": [],
        "claims": {"task_method_fit_inferred": False, "execution_authorized": False,
                   "runtime_capability_verified": False, "profile_identity_changed": False,
                   "profile_parameters_changed": False},
    }
    if not task_type or not active_profile_id or not method_id:
        out["reasons"].append("EXPLICIT_TASK_PROFILE_AND_METHOD_REQUIRED")
        return out
    if depth_mode is not None:
        if depth_mode in DEPTH_MODES:
            out["depth_mode"] = depth_mode
            out["depth_mode_status"] = "CALLER_SUPPLIED_NOT_OPTIMIZED"
        else:
            out["reasons"].append("INVALID_RECURSION_DEPTH_MODE")
    else:
        out["reasons"].append("RECURSION_DEPTH_MODE_NOT_SELECTED")
    if task_method_fit not in FIT_STATES:
        out["reasons"].append("EXPLICIT_TASK_METHOD_FIT_REQUIRED")
        return out
    if task_method_fit == "SUPPORTED" and not fit_evidence_ref:
        out["reasons"].append("FIT_EVIDENCE_REFERENCE_REQUIRED")
        return out
    register = json.loads(Path(register_path).read_text(encoding="utf-8"))
    profile = next((p for p in register.get("records", []) if p.get("profile_id") == active_profile_id), None)
    if profile is None:
        out["reasons"].append("ACTIVE_PROFILE_NOT_IN_ELIGIBILITY_REGISTER")
        return out
    if profile.get("object_kind") == "LIFECYCLE_MILESTONE":
        out["analytic_status"] = "NOT_APPLICABLE"
        out["reasons"].append("LIFECYCLE_MILESTONE_IS_NOT_AN_ACTIVE_PROFILE")
        return out
    if profile.get("object_kind") == "IDEAL_TERMINAL_STATE_CONCEPT":
        out["analytic_status"] = "NOT_APPLICABLE"
        out["reasons"].append("TERMINAL_STATE_CONCEPT_HAS_NO_AGENT_METHOD")
        return out
    claim = next((m for m in profile.get("method_claims", []) if m.get("method_id") == method_id), None)
    if claim is None:
        out["reasons"].append("METHOD_NOT_REGISTERED_FOR_ACTIVE_PROFILE")
        return out
    evidence = claim.get("evidence_status")
    if evidence == "NOT_APPLICABLE":
        out["analytic_status"] = "NOT_APPLICABLE"
        out["reasons"].append("REGISTERED_METHOD_IS_NOT_APPLICABLE")
    elif task_method_fit == "SUPPORTED" and evidence in ANALYTIC_EVIDENCE:
        out["analytic_status"] = "PROFILE_METHOD_ANALYTICALLY_ELIGIBLE"
        out["reasons"].append("FIT_ASSERTION_ACCEPTED_WITH_CALLER_SUPPLIED_EVIDENCE")
    elif task_method_fit == "INCOMPATIBLE":
        out["analytic_status"] = "NOT_APPLICABLE"
        out["reasons"].append("CALLER_MARKED_METHOD_INCOMPATIBLE_WITH_TASK")
    else:
        out["reasons"].append("TASK_METHOD_FIT_NOT_ESTABLISHED")
    if execution_requested:
        out["reasons"].append("REGISTER_DOES_NOT_VERIFY_EXECUTABLE_RUNTIME")
    if task_method_fit in {"NOT_ESTABLISHED", "INCOMPATIBLE"} and phi_r3_authorized:
        out["fallback_status"] = "FALLBACK_TO_PHI_R3"
        out["reasons"].append("FALLBACK_AUTHORIZED_BUT_NOT_EXECUTED")
    elif task_method_fit in {"NOT_ESTABLISHED", "INCOMPATIBLE"}:
        out["fallback_status"] = "UNKNOWN"
        out["reasons"].append("PHI_R3_FALLBACK_NOT_AUTHORIZED")
    else:
        out["fallback_status"] = "NOT_REQUIRED"
    out["source_evidence_status"] = evidence
    out["implementation_status"] = claim.get("implementation_status")
    out["validation_status"] = claim.get("validation_status")
    out["fit_evidence_ref"] = fit_evidence_ref
    return out

if __name__ == "__main__":
    print(json.dumps({"engine": "agent-omega.profile-method-decision-gate/0.3.89",
        "status": "LIBRARY_ONLY_EXPLICIT_INPUT_REQUIRED", "automatic_task_method_matching": False,
        "execution_authorization": False}, indent=2))
