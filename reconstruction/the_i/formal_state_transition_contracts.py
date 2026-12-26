"""Source-literal evolution contract candidates, v0.3.85.

This is a documentary audit, not an ODE compiler or mathematical validator.
"""
from __future__ import annotations
import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

from .equation_registry import EQUATIONS
from .formula_interface_inventory import build_formula_interface_inventory
from .profile_parameter_registry_proposal import REGISTRY_PATH if False else None

PARAMETER_REGISTRY_PATH = Path(__file__).with_name("profile_parameter_registry_proposal.json")
DERIVATIVE_RE = re.compile(
    r"^(?:d|∂)\\s*\\(?\\s*(.+?)\\s*\\)?\\s*/\\s*(?:d|∂)\\s*([tτ])$"
)
INITIAL_CONDITION_RE = re.compile(
    r"(?:\\bt\\s*=\\s*0\\b|\\bt₀\\b|\\bt_0\\b|"
    r"\\b\\w+\\s*\\|\\s*t\\s*=\\s*0|"
    r"\\b(?:initial|boundary)\\s+condition\\b|"
    r"\\b\\w+\\s*\\(\\s*0\\s*\\))",
    re.IGNORECASE,
)
TOKEN_RE = re.compile(
    r"(?<![\\w])(?:ΙΩΤΑ|ΦΩ²|Ω²|Φ|Ω|Γ|Π|Ψ|Θ|Ρ|Σ|Α|R|C|S|I|A|M|P|D|E|K|V|U|F|J|L|T|G|c|η|λ|α|β|γ)(?![\\w])"
)
EVOLUTION_FAMILIES = {
    "PROCESS_RATE", "FIELD_DYNAMICS", "FIELD_GROWTH", "DEPTH_DYNAMICS",
    "FUNCTION_FEEDBACK",
}


def _split(expression):
    for op in ("=", "⇔", "⟷", "⇒"):
        if op in expression:
            left, right = expression.split(op, 1)
            return op, left.strip(), right.strip()
    return "UNKNOWN", "UNKNOWN", expression.strip()


def _derivative(lhs):
    match = DERIVATIVE_RE.fullmatch(lhs.strip())
    if not match:
        return None
    return {"differentiated_quantity_literal": match.group(1).strip(),
            "differentiation_variable_literal": match.group(2),
            "derivative_order_candidate": 1,
            "notation_literal": lhs.strip()}


def _classify(eq, lhs, derivative):
    if derivative:
        return "DERIVATIVE_EVOLUTION_CANDIDATE"
    if "∫" in eq.expression:
        return "INTEGRAL_OR_BALANCE_CANDIDATE"
    if eq.family in {"FIELD_DEFINITION", "COMPOSITE_FUNCTION", "DEPTH_FUNCTION"}:
        return "DEFINITION_OR_FUNCTION_CANDIDATE"
    if eq.family in EVOLUTION_FAMILIES:
        return "EVOLUTION_FAMILY_WITHOUT_PARSED_DERIVATIVE"
    return "OTHER_SOURCE_RELATION"


def _glyphs(text):
    return sorted(set(TOKEN_RE.findall(text)))


def build_formal_state_transition_contracts():
    interface = build_formula_interface_inventory()
    interface_by_id = {r["formula_id"]: r for r in interface["rows"]}
    parameter_data = json.loads(PARAMETER_REGISTRY_PATH.read_text(encoding="utf-8"))
    parameter_rows = parameter_data.get("records", [])
    parameters_by_formula = defaultdict(list)
    for row in parameter_rows:
        if row.get("formula_id"):
            parameters_by_formula[row["formula_id"]].append(row)

    condition_rows = []
    for eq in EQUATIONS:
        if INITIAL_CONDITION_RE.search(eq.expression):
            condition_rows.append(eq)

    records = []
    for eq in EQUATIONS:
        _, lhs, rhs = _split(eq.expression)
        derivative = _derivative(lhs)
        classification = _classify(eq, lhs, derivative)
        if not derivative and classification not in {
            "INTEGRAL_OR_BALANCE_CANDIDATE",
            "EVOLUTION_FAMILY_WITHOUT_PARSED_DERIVATIVE",
        }:
            continue
        state_glyphs = _glyphs(derivative["differentiated_quantity_literal"]) if derivative else []
        # Conditions are only surfaced when the same-layer literal contains a
        # shared candidate glyph. This is a lexical review queue, not a binding.
        candidates = []
        for candidate in condition_rows:
            if candidate.layer_id != eq.layer_id or candidate.equation_id == eq.equation_id:
                continue
            shared = sorted(set(state_glyphs) & set(_glyphs(candidate.expression)))
            if shared:
                candidates.append({
                    "formula_id": candidate.equation_id,
                    "source_document": candidate.source_document,
                    "physical_pdf_page": candidate.pdf_page,
                    "source_section": candidate.source_section,
                    "literal_expression": candidate.expression,
                    "shared_glyph_candidates": shared,
                    "relationship": "SAME_LAYER_LITERAL_CONDITION_CANDIDATE_ONLY",
                    "initial_or_boundary_semantics": "UNKNOWN",
                })
        bound_parameters = []
        for p in parameters_by_formula.get(eq.equation_id, []):
            bound_parameters.append({
                "profile_id": p.get("profile_id"),
                "namespace": p.get("namespace"),
                "parameter_id": p.get("parameter_id"),
                "glyph": p.get("glyph"),
                "formula_id": p.get("formula_id"),
                "binding_basis": "EXACT_FORMULA_ID_FROM_EXISTING_PROPOSAL_REGISTRY",
                "namespace_matches_formula_namespace": p.get("namespace") == eq.namespace,
                "semantic_binding": "NOT_ESTABLISHED",
                "profile_compatibility": "NOT_ASSESSED",
            })
        obs = interface_by_id[eq.equation_id]["interface_observation"]
        records.append({
            "formula_id": eq.equation_id,
            "layer_id": eq.layer_id,
            "family": eq.family,
            "namespace": eq.namespace,
            "source": {"document": eq.source_document,
                       "physical_pdf_page": eq.pdf_page,
                       "section": eq.source_section,
                       "transcription_status": eq.transcription_status},
            "literal_expression": eq.expression,
            "literal_sides": {"left": lhs, "right": rhs},
            "classification_candidate": classification,
            "derivative_observation": derivative or "NOT_EXPLICITLY_PARSED",
            "rhs_symbol_occurrences": list(obs["right_side_symbol_occurrences"]),
            "rhs_function_applications": list(obs["right_side_function_applications"]),
            "integral_sign_count": obs["integral_sign_count"],
            "differential_measure_tokens": list(obs["differential_measure_tokens"]),
            "candidate_parameter_bindings": bound_parameters,
            "initial_boundary_condition_candidates": candidates,
            "contract_status": {
                "state_variable": "UNKNOWN",
                "state_type": "UNKNOWN",
                "differentiation_variable_type_and_units": "UNKNOWN",
                "rhs_input_types": "UNKNOWN",
                "units_and_dimensional_consistency": "UNKNOWN",
                "domain": "UNKNOWN",
                "codomain": "UNKNOWN",
                "initial_conditions": "NOT_LOCATED" if not candidates else "CANDIDATES_REQUIRE_REVIEW",
                "boundary_conditions": "NOT_LOCATED" if not candidates else "CANDIDATES_REQUIRE_REVIEW",
                "mathematical_well_posedness": "NOT_ASSESSED",
                "executable_transition": "NOT_ESTABLISHED",
                "profile_compatibility": "NOT_ASSESSED",
            },
        })

    counts = Counter(r["classification_candidate"] for r in records)
    by_layer = Counter(r["layer_id"] for r in records)
    derivative_count = sum(r["derivative_observation"] != "NOT_EXPLICITLY_PARSED" for r in records)
    return {
        "schema_version": "agent-omega.formal-state-transition-contracts/0.3.85",
        "status": "SOURCE_LITERAL_CONTRACT_CANDIDATES_ONLY",
        "source_formula_count": len(EQUATIONS),
        "audited_candidate_record_count": len(records),
        "explicit_derivative_candidate_count": derivative_count,
        "resolved_executable_transition_count": 0,
        "classification_counts": dict(sorted(counts.items())),
        "layer_record_counts": dict(sorted(by_layer.items())),
        "records": records,
        "special_case_preservation": {
            "OMEGA2": "Accumulation integral, general ODE and life-specific laws remain distinct source formula records.",
            "SIGMA": "Σ=∫Ρ dΡ and dΣ/dt=(1/Ρ)dΡ/dt remain separate literals; no calculus-based correction is performed.",
            "RHO": "The summation glyph Σ in the Ρ evolution expression is not assumed to be the Σ essence field.",
            "R_NAMESPACES": "THE I external R, layer-local depth R and PRIME target R remain separate.",
            "IOTA": "The ten-input unifying meta-aspect is not expanded into an eleventh peer state.",
        },
        "policy": {
            "derivative": "A parsed derivative is notation evidence, not proof of a state variable or valid ODE.",
            "conditions": "Only same-layer formula literals with conservative condition-like syntax and shared candidate glyphs enter the review queue; no condition is inferred.",
            "parameters": "Only exact formula-ID matches in the existing proposal registry are listed; namespace equality is reported, not used to approve semantics.",
            "semantics": "Types, units, domains, codomains, well-posedness and executable transition contracts remain UNKNOWN or NOT_ASSESSED.",
        },
        "limitations": [
            "The derivative and condition scanners are conservative lexical recognizers, not a mathematical grammar.",
            "The parameter registry is proposal evidence; exact formula-ID overlap is not semantic binding approval.",
            "No symbolic differentiation, integration, dimensional analysis, numerical solving or empirical validation is performed.",
            "A missing explicit condition in the scanned formula registry does not prove that no condition exists elsewhere in the source documents.",
        ],
    }


def validate_formal_state_transition_contracts(data=None):
    x = data if data is not None else build_formal_state_transition_contracts()
    errors, unknowns = [], []
    rows = x.get("records")
    if not isinstance(rows, list):
        return {"validator": "agent-omega-formal-state-transition-validation/0.3.85",
                "ok": False, "error_count": 1, "unknown_count": 0,
                "diagnostics": [{"code": "RECORDS_NOT_LIST"}]}
    expected = {e.equation_id: e for e in EQUATIONS}
    ids = [r.get("formula_id") for r in rows]
    if len(ids) != len(set(ids)):
        errors.append({"code": "DUPLICATE_FORMULA_ID"})
    for i, row in enumerate(rows):
        loc = f"records[{i}]"
        eq = expected.get(row.get("formula_id"))
        if eq is None:
            errors.append({"code": "UNKNOWN_FORMULA_ID", "location": loc})
            continue
        if (row.get("literal_expression") != eq.expression or
            row.get("layer_id") != eq.layer_id or
            row.get("namespace") != eq.namespace or
            row.get("source", {}).get("document") != eq.source_document or
            row.get("source", {}).get("physical_pdf_page") != eq.pdf_page or
            row.get("source", {}).get("section") != eq.source_section):
            errors.append({"code": "SOURCE_LITERAL_OR_LOCATOR_MISMATCH", "location": loc})
        derivative = row.get("derivative_observation")
        if derivative != "NOT_EXPLICITLY_PARSED":
            if not isinstance(derivative, dict) or derivative.get("derivative_order_candidate") != 1:
                errors.append({"code": "INVALID_DERIVATIVE_OBSERVATION", "location": loc})
        contract = row.get("contract_status", {})
        for key in ("state_variable", "state_type", "differentiation_variable_type_and_units",
                    "rhs_input_types", "units_and_dimensional_consistency", "domain", "codomain"):
            if contract.get(key) != "UNKNOWN":
                errors.append({"code": "UNSUPPORTED_CONTRACT_RESOLUTION", "location": loc + "." + key})
        for key in ("mathematical_well_posedness", "profile_compatibility"):
            if contract.get(key) != "NOT_ASSESSED":
                errors.append({"code": "UNSUPPORTED_VALIDATION_CLAIM", "location": loc + "." + key})
        if contract.get("executable_transition") != "NOT_ESTABLISHED":
            errors.append({"code": "EXECUTABLE_TRANSITION_PROMOTION", "location": loc})
        for p in row.get("candidate_parameter_bindings", []):
            if p.get("semantic_binding") != "NOT_ESTABLISHED" or p.get("profile_compatibility") != "NOT_ASSESSED":
                errors.append({"code": "PARAMETER_BINDING_OVERCLAIM", "location": loc})
        for c in row.get("initial_boundary_condition_candidates", []):
            if c.get("relationship") != "SAME_LAYER_LITERAL_CONDITION_CANDIDATE_ONLY" or c.get("initial_or_boundary_semantics") != "UNKNOWN":
                errors.append({"code": "CONDITION_CANDIDATE_OVERCLAIM", "location": loc})
        unknowns.append({"code": "TRANSITION_CONTRACT_UNKNOWN", "location": loc})
    if x.get("source_formula_count") != len(EQUATIONS):
        errors.append({"code": "SOURCE_FORMULA_COUNT_MISMATCH"})
    if x.get("audited_candidate_record_count") != len(rows):
        errors.append({"code": "AUDIT_COUNT_MISMATCH"})
    if x.get("resolved_executable_transition_count") != 0:
        errors.append({"code": "EXECUTABLE_TRANSITION_COUNT_MUST_REMAIN_ZERO"})
    return {
        "validator": "agent-omega-formal-state-transition-validation/0.3.85",
        "ok": not errors, "error_count": len(errors), "unknown_count": len(unknowns),
        "audited_candidate_record_count": len(rows),
        "explicit_derivative_candidate_count": x.get("explicit_derivative_candidate_count"),
        "resolved_executable_transition_count": 0,
        "diagnostics": errors + unknowns,
        "limitations": ["UNKNOWN is not PASS.", "NOT_ASSESSED is not a negative mathematical verdict."],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--summary", action="store_true")
    args = parser.parse_args()
    data = build_formal_state_transition_contracts()
    result = validate_formal_state_transition_contracts(data)
    output = {k: v for k, v in data.items() if k != "records"} if args.summary else result
    print(json.dumps(output, ensure_ascii=False, indent=2))
    raise SystemExit(0 if result["ok"] else 1)


if __name__ == "__main__":
    main()
