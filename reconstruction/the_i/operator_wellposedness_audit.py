"""Source-literal mathematical operator and well-posedness evidence audit, v0.3.86.

Lexical evidence inventory only. It does not prove domains, existence,
uniqueness, stability, dimensional consistency, or mathematical validity.
"""
from __future__ import annotations
import argparse
import json
import re
from collections import Counter
from .equation_registry import EQUATIONS

TOKEN_PATTERNS = (
    ("INTEGRAL", re.compile(r"∫")),
    ("LOGARITHM", re.compile(r"log(?:_[0-9]+|₂|₁₀)?", re.IGNORECASE)),
    ("DERIVATIVE", re.compile(r"(?:d|∂)\s*[^=]+?/\s*(?:d|∂)\s*[tτ]")),
    ("PARTIAL_DERIVATIVE", re.compile(r"∂")),
    ("GRADIENT_OR_DIVERGENCE", re.compile(r"∇")),
    ("DALEMBERTIAN", re.compile(r"□")),
    ("SUMMATION_OR_SIGMA_GLYPH", re.compile(r"Σ")),
    ("ROOT", re.compile(r"√")),
    ("DIVISION", re.compile(r"/|÷")),
    ("POWER", re.compile(r"(?:\^\s*[-+]?\d+|[⁰¹²³⁴⁵⁶⁷⁸⁹]+)")),
    ("LIMIT", re.compile(r"lim\b", re.IGNORECASE)),
)
RELATION_RE = re.compile(r"(?:≥|≤|>|<|≠|=)")
DENOMINATOR_CANDIDATE_RE = re.compile(r"/\s*\(?\s*([^+−·*=,;]+)")
LOG_ARGUMENT_RE = re.compile(r"log(?:_[0-9]+|₂|₁₀)?\s*\(?\s*([^)]{1,100})", re.IGNORECASE)
INTEGRAL_BOUNDS_RE = re.compile(r"∫\s*([₀₁₂₃₄₅₆₇₈₉⁰¹²³⁴⁵⁶⁷⁸⁹a-zA-Z]*)\s*\^?\s*([₀₁₂₃₄₅₆₇₈₉⁰¹²³⁴⁵⁶⁷⁸⁹a-zA-Z]*)?")
TOKEN_CONTEXT = 36


def _operator_observations(expression):
    found = []
    for kind, pattern in TOKEN_PATTERNS:
        for match in pattern.finditer(expression):
            start, end = match.span()
            found.append({
                "operator_family_candidate": kind,
                "token_literal": match.group(0),
                "character_span": [start, end],
                "literal_context": expression[max(0, start-TOKEN_CONTEXT):min(len(expression), end+TOKEN_CONTEXT)],
                "operand_contract": "UNKNOWN",
            })
    found.sort(key=lambda x: (x["character_span"][0], x["operator_family_candidate"]))
    # Division candidates exclude slash tokens already inside a parsed d/dt or ∂/∂t derivative.
    derivative_spans = [m.span() for m in TOKEN_PATTERNS[2][1].finditer(expression)]
    for item in found:
        if item["operator_family_candidate"] == "DIVISION":
            pos = item["character_span"][0]
            if any(a <= pos < b for a, b in derivative_spans):
                item["operator_family_candidate"] = "DERIVATIVE_NOTATION_SLASH"
    denominator_candidates = []
    for match in DENOMINATOR_CANDIDATE_RE.finditer(expression):
        denominator_candidates.append({
            "literal_candidate": match.group(1).strip(),
            "evidence": "TEXT_AFTER_SLASH_UNTIL_NEXT_SIMPLE_OPERATOR",
            "domain_requirement": "UNKNOWN",
            "zero_exclusion": "NOT_ESTABLISHED",
        })
    log_candidates = [{
        "literal_argument_candidate": m.group(1).strip(),
        "base_literal": m.group(0).split("(", 1)[0].strip(),
        "positivity_and_real_domain": "UNKNOWN",
    } for m in LOG_ARGUMENT_RE.finditer(expression)]
    integrals = expression.count("∫")
    relation_tokens = RELATION_RE.findall(expression)
    return {
        "operator_occurrences": found,
        "operator_family_counts": dict(sorted(Counter(x["operator_family_candidate"] for x in found).items())),
        "denominator_candidates": denominator_candidates,
        "logarithm_argument_candidates": log_candidates,
        "integral_sign_count": integrals,
        "integral_bounds_literal_candidates": [m.group(0) for m in re.finditer(r"∫\s*[₀₁₂₃₄₅₆₇₈₉⁰¹²³⁴⁵⁶⁷⁸⁹a-zA-Z]+", expression)],
        "differential_measure_tokens": re.findall(r"\bd\s*([A-Za-zΑ-Ωα-ω²]+)", expression),
        "relation_operator_occurrences": relation_tokens,
        "explicit_constraint_expression_candidate": bool(any(x in expression for x in ("≥", "≤", ">", "<", "≠"))),
    }


def build_operator_wellposedness_audit():
    rows = []
    for eq in EQUATIONS:
        rows.append({
            "formula_id": eq.equation_id,
            "layer_id": eq.layer_id,
            "family": eq.family,
            "namespace": eq.namespace,
            "source": {
                "document": eq.source_document,
                "physical_pdf_page": eq.pdf_page,
                "section": eq.source_section,
                "transcription_status": eq.transcription_status,
            },
            "literal_expression": eq.expression,
            "operator_evidence": _operator_observations(eq.expression),
            "wellposedness_contract": {
                "operator_definitions": "UNKNOWN",
                "operand_types": "UNKNOWN",
                "domain": "UNKNOWN",
                "codomain": "UNKNOWN",
                "denominator_nonzero_conditions": "UNKNOWN",
                "logarithm_argument_domain": "UNKNOWN",
                "integral_measure_and_bounds": "UNKNOWN",
                "differentiability_and_regularity": "UNKNOWN",
                "existence": "NOT_ASSESSED",
                "uniqueness": "NOT_ASSESSED",
                "stability": "NOT_ASSESSED",
                "dimensional_consistency": "NOT_ASSESSED",
                "mathematical_validity": "NOT_ASSESSED",
            },
            "evidence_state": "SOURCE_LITERAL_OPERATOR_OCCURRENCES_ONLY",
        })
    family_counts = Counter(
        op["operator_family_candidate"]
        for row in rows for op in row["operator_evidence"]["operator_occurrences"]
    )
    return {
        "schema_version": "agent-omega.operator-wellposedness-audit/0.3.86",
        "status": "LEXICAL_OPERATOR_EVIDENCE_ONLY",
        "source_formula_count": len(EQUATIONS),
        "audited_formula_count": len(rows),
        "operator_occurrence_counts": dict(sorted(family_counts.items())),
        "resolved_operator_contract_count": 0,
        "resolved_wellposedness_count": 0,
        "records": rows,
        "special_case_preservation": {
            "OMEGA2": "Accumulation integral and decay ODE remain separate; no equivalence or shared regime is inferred.",
            "SIGMA": "The source definition/evolution discrepancy is preserved verbatim; no calculus-based repair is performed.",
            "RHO": "Σ in the Ρ evolution expression is a summation-glyph occurrence; semantic identity with the Σ layer is not asserted.",
            "IOTA": "The ten-fold integral's bounds and measures remain source-unknown; ΙΩΤΑ remains a unifying meta-aspect.",
            "R_NAMESPACES": "External THE I R, layer-local depth R, relational-function R and PRIME target R remain namespace-distinct.",
        },
        "policy": {
            "operator_occurrences": "Token detection is not operator interpretation; operands and operator definitions remain unknown.",
            "denominators": "Text fragments after slash are lexical candidates, not parsed denominators or proven nonzero conditions.",
            "logarithms": "Detected arguments are not proof of positive real-valued domains.",
            "constraints": "An inequality-like formula is not automatically bound to another formula or profile.",
            "wellposedness": "Existence, uniqueness, stability and validity are not assessed by this audit.",
        },
        "limitations": [
            "The scanner is lexical and does not implement a mathematical grammar or precedence parser.",
            "Superscript extraction and PDF transcription quirks are retained, not normalized.",
            "No symbolic simplification, differentiation, integration, type inference, unit inference or numerical analysis is performed.",
            "Absence of a detected condition in the 490-row registry does not prove absence elsewhere in the source PDFs or project history.",
        ],
    }


def validate_operator_wellposedness_audit(data=None):
    x = data if data is not None else build_operator_wellposedness_audit()
    errors, unknowns = [], []
    rows = x.get("records")
    expected = {e.equation_id: e for e in EQUATIONS}
    if not isinstance(rows, list):
        return {"validator": "agent-omega-operator-wellposedness-validation/0.3.86",
                "ok": False, "error_count": 1, "unknown_count": 0,
                "diagnostics": [{"code": "RECORDS_NOT_LIST"}]}
    ids = [r.get("formula_id") for r in rows]
    if len(ids) != len(set(ids)):
        errors.append({"code": "DUPLICATE_FORMULA_ID"})
    if set(ids) != set(expected):
        errors.append({"code": "SOURCE_FORMULA_COVERAGE_MISMATCH"})
    for i, row in enumerate(rows):
        loc = f"records[{i}]"
        eq = expected.get(row.get("formula_id"))
        if eq is None:
            errors.append({"code": "UNKNOWN_FORMULA_ID"})
            continue
        if (row.get("literal_expression") != eq.expression or
            row.get("layer_id") != eq.layer_id or
            row.get("namespace") != eq.namespace or
            row.get("source", {}).get("document") != eq.source_document or
            row.get("source", {}).get("physical_pdf_page") != eq.pdf_page or
            row.get("source", {}).get("section") != eq.source_section):
            errors.append({"code": "SOURCE_LITERAL_OR_LOCATOR_MISMATCH", "location": loc})
        contract = row.get("wellposedness_contract", {})
        for key in ("operator_definitions", "operand_types", "domain", "codomain",
                    "denominator_nonzero_conditions", "logarithm_argument_domain",
                    "integral_measure_and_bounds", "differentiability_and_regularity"):
            if contract.get(key) != "UNKNOWN":
                errors.append({"code": "UNSUPPORTED_CONTRACT_RESOLUTION", "location": loc+"."+key})
        for key in ("existence", "uniqueness", "stability", "dimensional_consistency", "mathematical_validity"):
            if contract.get(key) != "NOT_ASSESSED":
                errors.append({"code": "UNSUPPORTED_MATHEMATICAL_VERDICT", "location": loc+"."+key})
        if row.get("evidence_state") != "SOURCE_LITERAL_OPERATOR_OCCURRENCES_ONLY":
            errors.append({"code": "UNSUPPORTED_EVIDENCE_STATE", "location": loc})
        unknowns.append({"code": "WELLPOSEDNESS_UNKNOWN", "location": loc})
    if x.get("source_formula_count") != len(EQUATIONS) or x.get("audited_formula_count") != len(rows):
        errors.append({"code": "FORMULA_COUNT_MISMATCH"})
    if x.get("resolved_operator_contract_count") != 0 or x.get("resolved_wellposedness_count") != 0:
        errors.append({"code": "UNSUPPORTED_RESOLUTION_COUNT"})
    return {
        "validator": "agent-omega-operator-wellposedness-validation/0.3.86",
        "ok": not errors,
        "error_count": len(errors),
        "unknown_count": len(unknowns),
        "formula_count": len(rows),
        "operator_occurrence_counts": x.get("operator_occurrence_counts", {}),
        "resolved_operator_contract_count": 0,
        "resolved_wellposedness_count": 0,
        "diagnostics": errors + unknowns,
        "limitations": ["UNKNOWN is not PASS.", "NOT_ASSESSED is not a negative mathematical verdict."],
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--summary", action="store_true")
    args = parser.parse_args()
    data = build_operator_wellposedness_audit()
    result = validate_operator_wellposedness_audit(data)
    output = {k: v for k, v in data.items() if k != "records"} if args.summary else result
    print(json.dumps(output, ensure_ascii=False, indent=2))
    raise SystemExit(0 if result["ok"] else 1)


if __name__ == "__main__":
    main()
