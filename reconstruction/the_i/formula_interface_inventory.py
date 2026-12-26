"""Conservative formula-interface inventory (v0.3.82).

This inventory separates literal left/right expression positions and lexical
argument occurrences. It does NOT assert mathematical input/output types,
causality, executable signatures, or semantic dependency.
"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter

from .equation_registry import EQUATIONS

TOKENS = ("ΙΩΤΑ", "ΦΩ²", "Ω²", "Φ", "Ω", "Γ", "Π", "Ψ", "Θ", "Ρ", "Σ",
          "Α", "R", "C", "S", "I", "A", "M", "P", "D", "E", "K", "V",
          "U", "F", "J", "L", "T", "G", "c", "η", "λ", "α", "β", "γ")
TOKEN_RE = re.compile(r"(?<![\\w])(?:" + "|".join(re.escape(x) for x in sorted(TOKENS, key=len, reverse=True)) + r")(?![\\w])")
FUNCTION_RE = re.compile(r"([A-Za-zΑ-Ωα-ω_][\\wΑ-Ωα-ω²]*)\\s*\\(([^()]*)\\)")
DERIVATIVE_RE = re.compile(r"^(?:d|∂)\\s*\\(?\\s*([^()/]+?)\\s*\\)?\\s*/\\s*d[tτ]$")
RELATIONS = ("⟷", "⇔", "⇒", "≥", "≤", ">", "<", "=")


def split_relation(expression: str):
    for operator in RELATIONS:
        if operator in expression:
            left, right = expression.split(operator, 1)
            return operator, left.strip(), right.strip()
    return "UNKNOWN", "UNKNOWN", expression.strip()


def lhs_role(lhs: str) -> str:
    if DERIVATIVE_RE.fullmatch(lhs):
        return "DERIVATIVE_TARGET_CANDIDATE"
    if re.fullmatch(r"[A-Za-zΑ-Ωα-ω_][\\wΑ-Ωα-ω²]*\\s*\\([^()]*\\)", lhs):
        return "FUNCTION_DEFINITION_CANDIDATE"
    if lhs and any(op in lhs for op in ("⟷", "⇔", "⇒", "≥", "≤", ">", "<")):
        return "RELATIONAL_EXPRESSION"
    if re.fullmatch(r"[\\wΑ-Ωα-ω²]+", lhs):
        return "SCALAR_TARGET_CANDIDATE"
    return "UNRESOLVED_LEFT_EXPRESSION"


def _formula_row(eq):
    relation, lhs, rhs = split_relation(eq.expression)
    derivative = DERIVATIVE_RE.fullmatch(lhs)
    functions = [
        {"name": m.group(1), "literal_arguments": m.group(2),
         "argument_symbol_occurrences": TOKEN_RE.findall(m.group(2))}
        for m in FUNCTION_RE.finditer(rhs)
    ]
    return {
        "formula_id": eq.equation_id,
        "layer_id": eq.layer_id,
        "family": eq.family,
        "namespace": eq.namespace,
        "source": {"document": eq.source_document, "physical_pdf_page": eq.pdf_page,
                   "section": eq.source_section},
        "literal_expression": eq.expression,
        "interface_observation": {
            "relation_operator_candidate": relation,
            "left_expression_literal": lhs,
            "right_expression_literal": rhs,
            "left_expression_role_candidate": lhs_role(lhs),
            "derivative_state_glyph_candidate": derivative.group(1).strip() if derivative else "UNKNOWN",
            "right_side_symbol_occurrences": TOKEN_RE.findall(rhs),
            "right_side_function_applications": functions,
            "integral_sign_count": rhs.count("∫"),
            "differential_measure_tokens": re.findall(r"d\\s*([A-Za-zΑ-Ωα-ω²]+)", rhs),
        },
        "semantic_contract": {
            "inputs": "UNKNOWN",
            "outputs": "UNKNOWN",
            "input_types": "UNKNOWN",
            "output_types": "UNKNOWN",
            "units": "UNKNOWN",
            "domain": "UNKNOWN",
            "codomain": "UNKNOWN",
            "operator_contracts": "UNKNOWN",
            "mathematical_validity": "NOT_ASSESSED",
            "profile_compatibility": "NOT_ASSESSED",
        },
        "evidence_state": "LITERAL_INTERFACE_POSITIONS_ONLY",
    }


def build_formula_interface_inventory():
    rows = [_formula_row(eq) for eq in EQUATIONS]
    roles = Counter(r["interface_observation"]["left_expression_role_candidate"] for r in rows)
    layers = Counter(r["layer_id"] for r in rows)
    return {
        "schema_version": "agent-omega.formula-interface-inventory/0.3.82",
        "status": "AUDIT_PROJECTION_ONLY",
        "source_formula_count": len(EQUATIONS),
        "inventory_row_count": len(rows),
        "resolved_interface_contract_count": 0,
        "left_expression_role_counts": dict(sorted(roles.items())),
        "layer_formula_counts": dict(sorted(layers.items())),
        "rows": rows,
        "policy": "LHS/RHS positions and lexical occurrences are transcription observations only; no semantic input/output signature is inferred.",
        "special_case_preservation": {
            "OMEGA2": "Integral memory definition, general ODE and life-specific law remain distinct formula records.",
            "SIGMA": "Σ definition/evolution discrepancy remains uncorrected; no derivative is inferred from the integral.",
            "RELATIONAL": "Co-definition and constraint expressions are not forced into scalar input/output signatures.",
            "DEPTH": "Layer-local R symbols remain separate from THE I external R and PRIME target R.",
            "OVERLOADED": "R/C/S/A/Α/Ω/Σ are occurrence- and namespace-scoped.",
            "THE_I": "Θ/Ρ/Σ bases remain independent; no averaging, substitution or profile conversion.",
        },
        "limitations": [
            "The lexical scanner is shallow and not a complete mathematical grammar.",
            "A right-side symbol occurrence is not proof that the symbol is an operational input.",
            "A left-side expression is not proof of an executable output.",
            "No type inference, unit inference, symbolic calculus, dimensional analysis or empirical validation is performed.",
        ],
    }


def validate_formula_interface_inventory(inventory=None):
    data = inventory if inventory is not None else build_formula_interface_inventory()
    errors, unknowns = [], []
    rows = data.get("rows")
    if not isinstance(rows, list):
        return {"validator": "agent-omega-formula-interface-validation/0.3.82",
                "ok": False, "error_count": 1, "unknown_count": 0,
                "diagnostics": [{"code": "ROWS_NOT_LIST"}]}
    ids = [row.get("formula_id") for row in rows]
    if len(ids) != len(set(ids)):
        errors.append({"code": "DUPLICATE_FORMULA_ID"})
    expected = {eq.equation_id: eq for eq in EQUATIONS}
    if set(ids) != set(expected):
        errors.append({"code": "SOURCE_FORMULA_COVERAGE_MISMATCH"})
    for i, row in enumerate(rows):
        loc = f"rows[{i}]"
        eq = expected.get(row.get("formula_id"))
        if eq and (row.get("literal_expression") != eq.expression or
                   row.get("layer_id") != eq.layer_id or
                   row.get("source", {}).get("document") != eq.source_document or
                   row.get("source", {}).get("physical_pdf_page") != eq.pdf_page):
            errors.append({"code": "SOURCE_LITERAL_OR_LOCATOR_MISMATCH", "location": loc})
        obs = row.get("interface_observation", {})
        for key in ("relation_operator_candidate", "left_expression_literal",
                    "right_expression_literal", "left_expression_role_candidate",
                    "right_side_symbol_occurrences"):
            if key not in obs:
                errors.append({"code": "INTERFACE_OBSERVATION_MISSING", "location": loc + "." + key})
        contract = row.get("semantic_contract", {})
        for key in ("inputs", "outputs", "input_types", "output_types", "units",
                    "domain", "codomain", "operator_contracts"):
            if contract.get(key) != "UNKNOWN":
                errors.append({"code": "UNSUPPORTED_INTERFACE_ASSERTION", "location": loc + "." + key})
        for key in ("mathematical_validity", "profile_compatibility"):
            if contract.get(key) != "NOT_ASSESSED":
                errors.append({"code": "FALSE_VALIDATION_CLAIM", "location": loc + "." + key})
        if row.get("evidence_state") != "LITERAL_INTERFACE_POSITIONS_ONLY":
            errors.append({"code": "FALSE_EVIDENCE_STATE", "location": loc})
        unknowns.append({"code": "INTERFACE_SEMANTICS_UNKNOWN", "location": loc})
    if data.get("source_formula_count") != len(rows) or data.get("inventory_row_count") != len(rows):
        errors.append({"code": "INVENTORY_COUNT_MISMATCH"})
    return {
        "validator": "agent-omega-formula-interface-validation/0.3.82",
        "ok": not errors,
        "error_count": len(errors),
        "unknown_count": len(unknowns),
        "formula_count": len(rows),
        "resolved_interface_contract_count": 0,
        "diagnostics": errors + unknowns,
        "limitations": ["UNKNOWN is not PASS.", "NOT_ASSESSED is not a negative mathematical verdict."],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--summary", action="store_true")
    args = parser.parse_args()
    inventory = build_formula_interface_inventory()
    report = validate_formula_interface_inventory(inventory)
    output = {k: v for k, v in inventory.items() if k != "rows"} if args.summary else report
    print(json.dumps(output, ensure_ascii=False, indent=2))
    raise SystemExit(0 if report["ok"] else 1)


if __name__ == "__main__":
    main()
