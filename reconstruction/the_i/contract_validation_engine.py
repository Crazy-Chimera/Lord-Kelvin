"""Deterministic structural contract validator for Agent Omega proposals.

This is a gate/reporting layer, not a formula evaluator or authority engine.
It uses only the Python standard library and never executes payload expressions.
"""
from __future__ import annotations

import argparse
import json
import math
import re
from dataclasses import asdict, dataclass
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Optional, Sequence, Tuple

SEVERITIES = {"ERROR", "WARNING", "INFO"}
_HASH_RE = re.compile(r"^[0-9a-fA-F]{64}$")
_PROFILE_ID_RE = re.compile(r"^[a-z0-9_]+$")


@dataclass(frozen=True)
class Diagnostic:
    code: str
    severity: str
    location: str
    message: str
    evidence_refs: Tuple[str, ...] = ()


class ValidationReport:
    def __init__(self, strict: bool = False) -> None:
        self.strict = strict
        self.diagnostics: List[Diagnostic] = []

    def add(self, code: str, severity: str, location: str, message: str,
            evidence_refs: Iterable[str] = ()) -> None:
        if severity not in SEVERITIES:
            raise ValueError("Unsupported diagnostic severity: " + severity)
        self.diagnostics.append(Diagnostic(code, severity, location, message,
                                            tuple(evidence_refs)))

    @property
    def errors(self) -> int:
        return sum(d.severity == "ERROR" for d in self.diagnostics)

    @property
    def warnings(self) -> int:
        return sum(d.severity == "WARNING" for d in self.diagnostics)

    @property
    def ok(self) -> bool:
        return self.errors == 0

    def to_dict(self) -> Dict[str, Any]:
        return {
            "validator": "agent-omega-contract-validation/0.3.34",
            "mode": "strict" if self.strict else "standard",
            "ok": self.ok,
            "error_count": self.errors,
            "warning_count": self.warnings,
            "diagnostics": [asdict(d) for d in self.diagnostics],
            "limitations": [
                "Structural validation does not establish source truth or mathematical validity.",
                "No JSON Schema implementation, symbolic parser, formula evaluator or empirical test is invoked.",
                "Unknown semantics remain warnings; strict mode does not promote them to errors.",
            ],
        }


def _is_mapping(value: Any) -> bool:
    return isinstance(value, Mapping)


def _nonempty_string(value: Any) -> bool:
    return isinstance(value, str) and bool(value.strip())


def _check_datetime(value: Any) -> bool:
    if not _nonempty_string(value):
        return False
    try:
        datetime.fromisoformat(value.replace("Z", "+00:00"))
        return True
    except ValueError:
        return False


def _check_source_ref(source_ref: Any, report: ValidationReport, location: str) -> None:
    if not _is_mapping(source_ref):
        report.add("ENV_SOURCE_REF_TYPE", "ERROR", location, "source_ref must be an object.")
        return
    for key in ("source_id", "locator", "authority"):
        if key not in source_ref:
            report.add("ENV_SOURCE_REF_FIELD", "ERROR", location, "source_ref is missing " + key + ".")
    if not _nonempty_string(source_ref.get("source_id")):
        report.add("ENV_SOURCE_ID", "ERROR", location, "source_ref.source_id must be non-empty.")
    if source_ref.get("locator") is not None and not isinstance(source_ref.get("locator"), str):
        report.add("ENV_LOCATOR_TYPE", "ERROR", location, "source_ref.locator must be a string or null.")
    authorities = {"PRIMARY_PROJECT_SOURCE", "PROJECT_CHAT_SNAPSHOT", "REPOSITORY_ARTIFACT",
                   "MODEL_INTERPRETATION", "PROPOSAL"}
    if source_ref.get("authority") not in authorities:
        report.add("ENV_SOURCE_AUTHORITY", "ERROR", location, "source_ref.authority is not in the declared authority set.")


def validate_evidence_envelope(envelope: Any, report: ValidationReport,
                               location: str = "artifact_envelope") -> None:
    if not _is_mapping(envelope):
        report.add("ENV_TYPE", "ERROR", location, "Evidence envelope must be an object.")
        return
    required = ("artifact_id", "profile_id", "source_ref", "content_hash", "created_at",
                "validation_state", "payload_schema", "payload", "uncertainties")
    for key in required:
        if key not in envelope:
            report.add("ENV_REQUIRED_FIELD", "ERROR", location, "Missing required field: " + key + ".")
    for key in ("artifact_id", "profile_id", "content_hash", "payload_schema"):
        if key in envelope and not _nonempty_string(envelope[key]):
            report.add("ENV_STRING_FIELD", "ERROR", location + "." + key, key + " must be a non-empty string.")
    if "profile_id" in envelope and _nonempty_string(envelope["profile_id"]) and not _PROFILE_ID_RE.fullmatch(envelope["profile_id"]):
        report.add("ENV_PROFILE_ID_FORMAT", "ERROR", location + ".profile_id", "profile_id must use lowercase letters, digits and underscores.")
    if "created_at" in envelope and not _check_datetime(envelope["created_at"]):
        report.add("ENV_TIMESTAMP", "ERROR", location + ".created_at", "created_at must be an ISO-8601 date/time.")
    states = {"UNREVIEWED", "SOURCE_TRANSCRIBED", "SOURCE_REVIEWED", "SYNTHETICALLY_TESTED",
              "EMPIRICALLY_VALIDATED", "REJECTED", "UNKNOWN"}
    if "validation_state" in envelope and envelope["validation_state"] not in states:
        report.add("ENV_VALIDATION_STATE", "ERROR", location + ".validation_state", "Unknown validation_state.")
    if "payload" in envelope and not _is_mapping(envelope["payload"]):
        report.add("ENV_PAYLOAD_TYPE", "ERROR", location + ".payload", "payload must be an object.")
    if "uncertainties" in envelope and (not isinstance(envelope["uncertainties"], list)
            or not all(isinstance(item, str) for item in envelope["uncertainties"])):
        report.add("ENV_UNCERTAINTIES", "ERROR", location + ".uncertainties", "uncertainties must be an array of strings.")
    if "source_ref" in envelope:
        _check_source_ref(envelope["source_ref"], report, location + ".source_ref")
    if isinstance(envelope.get("content_hash"), str) and envelope["content_hash"] and not _HASH_RE.fullmatch(envelope["content_hash"]):
        report.add("ENV_HASH_FORMAT_UNRESOLVED", "WARNING", location + ".content_hash",
                   "Hash is non-empty but not a 64-character hexadecimal SHA-256 digest; algorithm/format is not declared by the interface proposal.")
    if isinstance(envelope.get("source_ref"), Mapping) and envelope["source_ref"].get("content_hash") is None:
        report.add("ENV_SOURCE_HASH_UNKNOWN", "WARNING", location + ".source_ref.content_hash",
                   "Source-reference content hash is absent; the schema permits null.")


def validate_profile_manifest(manifest: Any, report: ValidationReport) -> None:
    if not _is_mapping(manifest) or not isinstance(manifest.get("profiles"), list):
        report.add("MANIFEST_SHAPE", "ERROR", "profile_manifest", "Manifest must contain a profiles array.")
        return
    seen = set()
    for i, profile in enumerate(manifest["profiles"]):
        loc = "profile_manifest.profiles[" + str(i) + "]"
        if not _is_mapping(profile):
            report.add("PROFILE_TYPE", "ERROR", loc, "Profile must be an object.")
            continue
        pid = profile.get("profile_id")
        if not _nonempty_string(pid) or not _PROFILE_ID_RE.fullmatch(str(pid)):
            report.add("PROFILE_ID", "ERROR", loc, "profile_id must be a non-empty lowercase identifier.")
        elif pid in seen:
            report.add("PROFILE_DUPLICATE", "ERROR", loc, "Duplicate profile_id: " + pid + ".")
        else:
            seen.add(pid)
        required = ("display_name", "profile_kind", "source_authority", "purpose_source",
                    "inputs", "outputs", "dependencies", "interface_contract",
                    "prohibited_conversions", "implementation_status", "open_gaps")
        for key in required:
            if key not in profile:
                report.add("PROFILE_REQUIRED_FIELD", "ERROR", loc, "Missing profile field: " + key + ".")
        contract = profile.get("interface_contract")
        if not _is_mapping(contract):
            report.add("PROFILE_CONTRACT_TYPE", "ERROR", loc + ".interface_contract", "interface_contract must be an object.")
        else:
            for key in ("input_schema", "output_schema", "preconditions", "postconditions", "approval_required"):
                if key not in contract:
                    report.add("PROFILE_CONTRACT_FIELD", "ERROR", loc + ".interface_contract", "Missing contract field: " + key + ".")
            if not isinstance(contract.get("approval_required"), bool):
                report.add("PROFILE_APPROVAL_TYPE", "ERROR", loc + ".interface_contract.approval_required", "approval_required must be boolean.")
        for collection in ("inputs", "outputs", "dependencies", "source_authority",
                           "prohibited_conversions", "open_gaps"):
            if collection in profile and not isinstance(profile[collection], list):
                report.add("PROFILE_COLLECTION_TYPE", "ERROR", loc + "." + collection, collection + " must be an array.")
        for collection in ("inputs", "outputs"):
            for j, item in enumerate(profile.get(collection, []) if isinstance(profile.get(collection), list) else []):
                if not _is_mapping(item) or not all(_nonempty_string(item.get(k)) for k in ("name", "status", "type")):
                    report.add("PROFILE_IO_SHAPE", "ERROR", loc + "." + collection + "[" + str(j) + "]",
                               "Each input/output requires non-empty name, status and type.")
        if isinstance(profile.get("open_gaps"), list) and profile["open_gaps"]:
            report.add("PROFILE_OPEN_GAPS", "WARNING", loc + ".open_gaps",
                       "Profile declares unresolved gaps; this is expected for proposal-only profiles.")
    if manifest.get("status") != "PROPOSAL_ONLY":
        report.add("MANIFEST_STATUS_UNEXPECTED", "WARNING", "profile_manifest.status",
                   "Manifest status is not PROPOSAL_ONLY; review authority before relying on it.")


def validate_dependency_graph(graph: Any, profile_manifest: Any,
                              report: ValidationReport) -> None:
    if not _is_mapping(graph) or not isinstance(graph.get("nodes"), list) or not isinstance(graph.get("edges"), list):
        report.add("GRAPH_SHAPE", "ERROR", "dependency_graph", "Graph must contain nodes and edges arrays.")
        return
    node_ids = set()
    for i, node in enumerate(graph["nodes"]):
        loc = "dependency_graph.nodes[" + str(i) + "]"
        if not _is_mapping(node) or not _nonempty_string(node.get("node_id")):
            report.add("GRAPH_NODE_ID", "ERROR", loc, "Each graph node requires a non-empty node_id.")
            continue
        nid = node["node_id"]
        if nid in node_ids:
            report.add("GRAPH_DUPLICATE_NODE", "ERROR", loc, "Duplicate node_id: " + nid + ".")
        node_ids.add(nid)
    edge_keys = set()
    for i, edge in enumerate(graph["edges"]):
        loc = "dependency_graph.edges[" + str(i) + "]"
        if not _is_mapping(edge):
            report.add("GRAPH_EDGE_TYPE", "ERROR", loc, "Edge must be an object.")
            continue
        source, target = edge.get("from"), edge.get("to")
        if source not in node_ids or target not in node_ids:
            report.add("GRAPH_EDGE_REFERENCE", "ERROR", loc, "Edge references a node absent from graph.")
        if not _nonempty_string(edge.get("relation")):
            report.add("GRAPH_EDGE_RELATION", "ERROR", loc, "Edge relation must be non-empty.")
        key = (source, target, edge.get("relation"))
        if key in edge_keys:
            report.add("GRAPH_DUPLICATE_EDGE", "ERROR", loc, "Duplicate (from, to, relation) edge.")
        edge_keys.add(key)
        if edge.get("conversion_allowed") is not False:
            report.add("GRAPH_CONVERSION_POLICY", "WARNING", loc + ".conversion_allowed",
                       "Edge does not explicitly prohibit conversion; no conversion is inferred or authorized.")
    manifest_ids = {p.get("profile_id") for p in profile_manifest.get("profiles", [])
                    if _is_mapping(p)} if _is_mapping(profile_manifest) else set()
    for nid in node_ids:
        # Non-profile nodes are artifact/evidence types and intentionally need not appear in manifest.
        node = next((n for n in graph["nodes"] if _is_mapping(n) and n.get("node_id") == nid), {})
        if node.get("node_kind") == "profile" and nid not in manifest_ids:
            report.add("GRAPH_PROFILE_UNDECLARED", "ERROR", "dependency_graph.nodes." + nid,
                       "Profile node is absent from the profile manifest.")


def validate_lifecycle(lifecycle: Any, report: ValidationReport) -> None:
    if not _is_mapping(lifecycle) or not isinstance(lifecycle.get("states"), list):
        report.add("LIFECYCLE_SHAPE", "ERROR", "artifact_lifecycle", "Lifecycle must contain a states array.")
        return
    allowed = set()
    transitions = {}
    for i, item in enumerate(lifecycle["states"]):
        loc = "artifact_lifecycle.states[" + str(i) + "]"
        if not _is_mapping(item) or not _nonempty_string(item.get("state")):
            report.add("LIFECYCLE_STATE_ID", "ERROR", loc, "Each state requires a state identifier.")
            continue
        state = item["state"]
        if state in allowed:
            report.add("LIFECYCLE_DUPLICATE_STATE", "ERROR", loc, "Duplicate lifecycle state: " + state + ".")
        allowed.add(state)
        targets = item.get("may_transition_to")
        if not isinstance(targets, list):
            report.add("LIFECYCLE_TARGETS", "ERROR", loc, "may_transition_to must be an array.")
        else:
            transitions[state] = targets
    for state, targets in transitions.items():
        for target in targets:
            if target not in allowed:
                report.add("LIFECYCLE_UNKNOWN_TARGET", "ERROR", "artifact_lifecycle.states." + state,
                           "Transition target is undeclared: " + str(target) + ".")
    for key in ("artifact_identity", "transition_record_required", "validation_levels", "special_lifecycles"):
        if key not in lifecycle:
            report.add("LIFECYCLE_REQUIRED_FIELD", "ERROR", "artifact_lifecycle", "Missing lifecycle field: " + key + ".")
    if lifecycle.get("status") != "PROPOSAL_ONLY":
        report.add("LIFECYCLE_STATUS", "WARNING", "artifact_lifecycle.status", "Lifecycle is not marked PROPOSAL_ONLY.")


def validate_the_i_candidate(candidate: Any, report: ValidationReport,
                              location: str = "the_i_candidate_path_input") -> None:
    if not _is_mapping(candidate):
        report.add("THEI_INPUT_TYPE", "ERROR", location, "Candidate input must be an object.")
        return
    for key in ("path_id", "L", "D", "E_total", "R_evidence", "depth_basis_evidence"):
        if key not in candidate:
            report.add("THEI_REQUIRED_FIELD", "ERROR", location, "Missing required candidate field: " + key + ".")
    d = candidate.get("D")
    if isinstance(d, bool) or not isinstance(d, (int, float)) or not math.isfinite(float(d)):
        report.add("THEI_D_TYPE", "ERROR", location + ".D", "D must be a finite number.")
    elif d <= 0:
        report.add("THEI_D_NONPOSITIVE", "ERROR", location + ".D", "Candidate evaluation requires D > 0.")
    r = candidate.get("R_evidence")
    if not _is_mapping(r):
        report.add("THEI_R_EVIDENCE_TYPE", "ERROR", location + ".R_evidence", "R_evidence must be an object.")
    else:
        if "value" not in r:
            report.add("THEI_R_VALUE_MISSING", "ERROR", location + ".R_evidence.value", "External R value is missing.")
        if "source_ref" not in r:
            report.add("THEI_R_PROVENANCE_MISSING", "ERROR", location + ".R_evidence.source_ref",
                       "External R provenance is required.")
        else:
            _check_source_ref(r.get("source_ref"), report, location + ".R_evidence.source_ref")
    bases = candidate.get("depth_basis_evidence")
    if not _is_mapping(bases):
        report.add("THEI_DEPTH_BASES_TYPE", "ERROR", location + ".depth_basis_evidence",
                   "depth_basis_evidence must be an object with separate Θ/Ρ/Σ collections.")
        return
    for key in ("theta", "rho", "sigma"):
        if key not in bases or not isinstance(bases.get(key), list):
            report.add("THEI_DEPTH_COLLECTION", "ERROR", location + ".depth_basis_evidence." + key,
                       "Each independent depth basis must be present as its own array (empty is allowed).")
        else:
            for i, envelope in enumerate(bases[key]):
                validate_evidence_envelope(envelope, report,
                    location + ".depth_basis_evidence." + key + "[" + str(i) + "]")
    forbidden = {"average", "averaged", "mean", "impute", "imputed", "convert", "conversion"}
    if any(isinstance(v, str) and any(word in v.lower() for word in forbidden)
           for v in candidate.values()):
        report.add("THEI_REVIEW_TRANSFORM_POLICY", "WARNING", location,
                   "Input contains transformation language; this validator never averages, imputes or converts depth bases.")


def validate_agent_event(event: Any, report: ValidationReport,
                         location: str = "agent_event") -> None:
    if not _is_mapping(event):
        report.add("AGENT_EVENT_TYPE", "ERROR", location, "Agent event must be an object.")
        return
    required = ("event_id", "profile_id", "event_type", "occurred_at",
                "input_artifact_ids", "payload", "provenance", "approval_state")
    for key in required:
        if key not in event:
            report.add("AGENT_EVENT_REQUIRED", "ERROR", location, "Missing event field: " + key + ".")
    if event.get("profile_id") != "agent_omega":
        report.add("AGENT_EVENT_PROFILE", "ERROR", location + ".profile_id", "Agent event profile_id must be agent_omega.")
    event_types = {"observation", "reflection", "rule_proposal", "rule_approval", "execution_record", "feedback"}
    if event.get("event_type") not in event_types:
        report.add("AGENT_EVENT_KIND", "ERROR", location + ".event_type", "Unknown Agent Ω event_type.")
    if not _check_datetime(event.get("occurred_at")):
        report.add("AGENT_EVENT_TIMESTAMP", "ERROR", location + ".occurred_at", "occurred_at must be ISO-8601.")
    if not isinstance(event.get("input_artifact_ids"), list) or not all(_nonempty_string(x) for x in event.get("input_artifact_ids", [])):
        report.add("AGENT_EVENT_INPUTS", "ERROR", location + ".input_artifact_ids", "input_artifact_ids must be an array of non-empty strings.")
    if not _is_mapping(event.get("payload")) or not _is_mapping(event.get("provenance")):
        report.add("AGENT_EVENT_OBJECTS", "ERROR", location, "payload and provenance must be objects.")
    if event.get("approval_state") not in {"NOT_APPLICABLE", "PENDING", "APPROVED", "REJECTED"}:
        report.add("AGENT_EVENT_APPROVAL_STATE", "ERROR", location + ".approval_state", "Unknown approval_state.")
    if event.get("event_type") == "execution_record":
        if event.get("approval_state") != "APPROVED":
            report.add("AGENT_EXECUTION_NOT_APPROVED", "ERROR", location,
                       "Execution record requires approval_state=APPROVED.")
        if not _nonempty_string(event.get("approved_rule_version")):
            report.add("AGENT_EXECUTION_VERSION", "ERROR", location + ".approved_rule_version",
                       "Execution requires immutable approved_rule_version.")
        provenance = event.get("provenance", {})
        auth = provenance.get("authorization_record_id") or provenance.get("authorization_record")
        if not _nonempty_string(auth):
            report.add("AGENT_EXECUTION_AUTHORIZATION", "ERROR", location + ".provenance",
                       "Execution requires a provenance authorization record; approval state alone is insufficient.")
    if event.get("event_type") == "rule_proposal" and event.get("approval_state") not in {"PENDING", "APPROVED", "REJECTED"}:
        report.add("AGENT_PROPOSAL_STATE", "ERROR", location + ".approval_state", "Rule proposal must be pending, approved or rejected.")


def validate_prime_transition(transition: Any, report: ValidationReport,
                              location: str = "prime_phase_transition") -> None:
    if not _is_mapping(transition):
        report.add("PRIME_TRANSITION_TYPE", "ERROR", location, "Phase transition must be an object.")
        return
    order = ("P", "R", "I", "M", "E")
    source, target = transition.get("phase_from"), transition.get("phase_to")
    if source not in order or target not in order:
        report.add("PRIME_PHASE_UNKNOWN", "ERROR", location, "phase_from and phase_to must be declared PRIME phases P/R/I/M/E.")
    elif order.index(target) != order.index(source) + 1:
        report.add("PRIME_PHASE_ORDER", "ERROR", location,
                   "Transition must advance exactly one step in P → R → I → M → E.")
    for key in ("input_artifact_ids", "output_artifact_ids"):
        if not isinstance(transition.get(key), list) or not transition[key]:
            report.add("PRIME_ARTIFACT_LINKS", "ERROR", location + "." + key, key + " must be a non-empty array.")
    if not _is_mapping(transition.get("source_ref")):
        report.add("PRIME_SOURCE_REF", "ERROR", location + ".source_ref", "Transition must retain source_ref.")
    if not _nonempty_string(transition.get("transition_reason")):
        report.add("PRIME_REASON", "ERROR", location + ".transition_reason", "Transition reason must be non-empty.")


def validate_repository(root: Path, strict: bool = False) -> ValidationReport:
    report = ValidationReport(strict=strict)
    base = root / "reconstruction" / "the_i"
    files = {
        "manifest": base / "profile_manifest_proposal.json",
        "schema": base / "interface_schema_proposal.json",
        "graph": base / "profile_dependency_graph_proposal.json",
        "lifecycle": base / "artifact_lifecycle_proposal.json",
    }
    loaded: Dict[str, Any] = {}
    for key, path in files.items():
        try:
            loaded[key] = json.loads(path.read_text(encoding="utf-8"))
        except FileNotFoundError:
            report.add("INPUT_FILE_MISSING", "ERROR", str(path), "Required proposal input file is missing.")
        except (json.JSONDecodeError, UnicodeDecodeError) as exc:
            report.add("INPUT_FILE_INVALID", "ERROR", str(path), "Cannot parse JSON: " + str(exc))
    if "manifest" in loaded:
        validate_profile_manifest(loaded["manifest"], report)
    if "graph" in loaded and "manifest" in loaded:
        validate_dependency_graph(loaded["graph"], loaded["manifest"], report)
    if "lifecycle" in loaded:
        validate_lifecycle(loaded["lifecycle"], report)
    if "schema" in loaded:
        schema = loaded["schema"]
        if not _is_mapping(schema) or schema.get("$schema") != "https://json-schema.org/draft/2020-12/schema":
            report.add("SCHEMA_DRAFT", "WARNING", str(files["schema"]),
                       "Schema draft marker is absent or not Draft 2020-12.")
        else:
            report.add("SCHEMA_NOT_EXECUTED", "INFO", str(files["schema"]),
                       "Draft 2020-12 schema was parsed as JSON only; no external JSON Schema engine is bundled.")
    return report


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(description="Validate Agent Omega profile, graph and lifecycle contracts.")
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[2],
                        help="Repository root (defaults to the Lord-Kelvin repository root).")
    parser.add_argument("--strict", action="store_true", help="Record strict mode in the report; unresolved proposal semantics remain warnings.")
    parser.add_argument("--json", action="store_true", help="Print machine-readable JSON report.")
    args = parser.parse_args(argv)
    report = validate_repository(args.root, strict=args.strict)
    if args.json:
        print(json.dumps(report.to_dict(), ensure_ascii=False, indent=2))
    else:
        print("Agent Omega contract validation: " + ("PASS" if report.ok else "FAIL"))
        print("Errors: {0}; warnings: {1}".format(report.errors, report.warnings))
        for diagnostic in report.diagnostics:
            print("[{0}] {1} {2}: {3}".format(diagnostic.severity, diagnostic.code,
                                               diagnostic.location, diagnostic.message))
    return 0 if report.ok else 1


if __name__ == "__main__":
    raise SystemExit(main())
