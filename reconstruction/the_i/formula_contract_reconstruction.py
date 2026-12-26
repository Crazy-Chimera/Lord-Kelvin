"""Formula-level contract reconstruction from the literal source equation registry.

This is an audit catalogue, not a symbolic parser or mathematical proof engine.
It preserves each expression verbatim and labels syntactic observations as candidates.
Types, units, domains, codomains and dimensional validity remain UNKNOWN unless
explicitly established by source evidence (none are inferred here).
"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from typing import Dict, List

from .equation_registry import EQUATIONS

GLYPHS = ("ΙΩΤΑ", "ΦΩ²", "Ω²", "Φ", "Ω", "Γ", "Π", "Ψ", "Θ", "Ρ", "Σ",
          "Α", "R", "C", "S", "I", "A", "M", "P", "D", "E", "K", "V",
          "U", "F", "J", "L", "T", "G", "c", "η", "λ", "α", "β", "γ")
GLYPH_RE = re.compile(r"(?<![\w])(?:" + "|".join(re.escape(x) for x in sorted(GLYPHS, key=len, reverse=True)) + r")(?![\w])")
FUNCTION_RE = re.compile(r"([A-Za-zΑ-Ωα-ω_][\wΑ-Ωα-ω²]*)\s*\(")
DERIVATIVE_RE = re.compile(r"(?:d|∂)\s*[^=/]+\s*/\s*d[tτ]|(?:d|∂)[A-Za-zΑ-Ωα-ω²]+\s*/\s*d[tτ]")
INTEGRAL_RE = re.compile(r"∫")
RELATIONS = ("⟷", "⇔", "⇒", "≥", "≤", ">", "<", "=")
ARITHMETIC = ("+", "−", "-", "·", "×", "/", "^")

def _split_relation(expression: str):
    for operator in RELATIONS:
        if operator in expression:
            left, right = expression.split(operator, 1)
            return operator, left.strip(), right.strip()
    return "UNKNOWN", "UNKNOWN", "UNKNOWN"

def _formula_contract(eq) -> Dict[str, object]:
    expr = eq.expression
    relation, lhs, rhs = _split_relation(expr)
    functions = sorted(set(m.group(1) for m in FUNCTION_RE.finditer(expr)))
    symbols = [m.group(0) for m in GLYPH_RE.finditer(expr)]
    derivatives = DERIVATIVE_RE.findall(expr)
    integral_count = len(INTEGRAL_RE.findall(expr))
    operators = [op for op in ARITHMETIC if op in expr]
    return {
        "formula_id": eq.equation_id,
        "formula_version": "source-unversioned",
        "layer_id": eq.layer_id,
        "family": eq.family,
        "namespace": eq.namespace,
        "source_document": eq.source_document,
        "physical_pdf_page": eq.pdf_page,
        "source_section": eq.source_section,
        "transcription_status": eq.transcription_status,
        "interpretation_status": eq.interpretation_status,
        "literal_expression": expr,
        "source_notes": list(eq.notes),
        "syntactic_structure": {
            "relation_operator_candidate": relation,
            "left_expression_candidate": lhs,
            "right_expression_candidate": rhs,
            "function_application_candidates": functions,
            "symbol_occurrence_sequence": symbols,
            "derivative_notation_candidates": derivatives,
            "integral_sign_count": integral_count,
            "arithmetic_operator_presence": operators,
        },
        "contract": {
            "left_type": "UNKNOWN",
            "right_type": "UNKNOWN",
            "input_signature": "UNKNOWN",
            "output_signature": "UNKNOWN",
            "units": "UNKNOWN",
            "domain": "UNKNOWN",
            "codomain": "UNKNOWN",
            "operator_contracts": "UNKNOWN",
            "admissibility_conditions": "UNKNOWN",
            "dimensional_status": "UNKNOWN",
            "mathematical_validity": "NOT_ASSESSED",
        },
        "evidence_state": "SOURCE_LOCATED_SYNTACTICALLY_PROFILED_NOT_TYPE_VALIDATED",
    }

def build_formula_contract_catalog() -> Dict[str, object]:
    formulas = [_formula_contract(eq) for eq in EQUATIONS]
    by_id = {row["formula_id"]: row for row in formulas}
    relations = []
    if "OMEGA2.MEMORY_INTEGRAL" in by_id and "OMEGA2.MEMORY_ODE" in by_id:
        relations.append({
            "relation_id": "OMEGA2_INTEGRAL_VS_ODE",
            "formula_ids": ["OMEGA2.MEMORY_INTEGRAL", "OMEGA2.MEMORY_ODE"],
            "status": "COEXISTENCE_RELATION_UNSPECIFIED",
            "note": "The source registry records both forms; no regime or derivation relation is established."
        })
    if "OMEGA2.MEMORY_ODE" in by_id and "OMEGA2.LIFE_ACCUMULATION" in by_id:
        relations.append({
            "relation_id": "OMEGA2_GENERAL_VS_LIFE_LAW",
            "formula_ids": ["OMEGA2.MEMORY_ODE", "OMEGA2.LIFE_ACCUMULATION"],
            "status": "RELATION_UNSPECIFIED",
            "note": "General memory and life-specific laws are retained separately."
        })
    if "SIGMA.DEF" in by_id and "SIGMA.EVOLUTION" in by_id:
        relations.append({
            "relation_id": "SIGMA_DEFINITION_VS_EVOLUTION",
            "formula_ids": ["SIGMA.DEF", "SIGMA.EVOLUTION"],
            "status": "SOURCE_NOTE_FLAGS_DERIVATION_TENSION",
            "note": "The equation registry's source note flags a potential mismatch under ordinary differentiation; no correction is applied here."
        })
    relation_counts = Counter(row["syntactic_structure"]["relation_operator_candidate"] for row in formulas)
    return {
        "schema_version": "agent-omega.formula-contract-catalog/0.3.40",
        "status": "AUDIT_PROPOSAL_ONLY",
        "authority_policy": "Source expressions remain literal. Syntactic observations are candidates, not semantic interpretation. No formula is repaired, normalized, solved or declared valid.",
        "source_equation_count": len(EQUATIONS),
        "formula_contract_count": len(formulas),
        "resolved_formula_type_count": 0,
        "dimensional_pass_count": 0,
        "formula_contracts": formulas,
        "cross_formula_relations": relations,
        "summary": {
            "relation_operator_counts": dict(sorted(relation_counts.items())),
            "function_application_formula_count": sum(bool(r["syntactic_structure"]["function_application_candidates"]) for r in formulas),
            "derivative_notation_formula_count": sum(bool(r["syntactic_structure"]["derivative_notation_candidates"]) for r in formulas),
            "integral_notation_formula_count": sum(r["syntactic_structure"]["integral_sign_count"] > 0 for r in formulas),
        },
        "dimensional_analysis_policy": "A dimensional result is UNKNOWN unless source evidence supplies units for every relevant operand and the operator/time/measure contract.",
        "limitations": [
            "The catalogue consumes the repository equation registry; it does not re-extract PDFs.",
            "The parser performs shallow lexical profiling only; it is not a grammar-complete mathematical parser.",
            "A left/right split around a relation symbol is a syntactic candidate, not an asserted function signature.",
            "No unit inference, symbolic evaluation, dimensional proof, empirical validation or equation repair is performed."
        ],
    }

def validate_formula_contract_catalog(catalog=None) -> Dict[str, object]:
    data = catalog if catalog is not None else build_formula_contract_catalog()
    errors, unknowns = [], []
    rows = data.get("formula_contracts")
    if not isinstance(rows, list):
        return {"validator": "agent-omega-formula-contract-validation/0.3.40", "ok": False,
                "error_count": 1, "unknown_count": 0, "diagnostics": [{"code": "FORMULA_CONTRACTS_NOT_LIST"}]}
    seen = set()
    for i, row in enumerate(rows):
        loc = f"formula_contracts[{i}]"
        fid = row.get("formula_id")
        if not fid or fid in seen:
            errors.append({"code": "MISSING_OR_DUPLICATE_FORMULA_ID", "location": loc})
        seen.add(fid)
        for key in ("literal_expression", "layer_id", "namespace", "source_document", "physical_pdf_page", "source_section"):
            if row.get(key) in (None, "", 0):
                errors.append({"code": "SOURCE_LOCATOR_OR_EXPRESSION_MISSING", "location": loc + "." + key})
        contract = row.get("contract", {})
        for key in ("left_type", "right_type", "input_signature", "output_signature", "units",
                    "domain", "codomain", "operator_contracts", "admissibility_conditions", "dimensional_status"):
            if contract.get(key) != "UNKNOWN":
                errors.append({"code": "UNSUPPORTED_CONTRACT_ASSERTION", "location": loc + ".contract." + key})
        if contract.get("mathematical_validity") != "NOT_ASSESSED":
            errors.append({"code": "FALSE_VALIDITY_ASSERTION", "location": loc + ".contract.mathematical_validity"})
        if row.get("evidence_state") != "SOURCE_LOCATED_SYNTACTICALLY_PROFILED_NOT_TYPE_VALIDATED":
            errors.append({"code": "FALSE_EVIDENCE_STATE", "location": loc + ".evidence_state"})
        unknowns.append({"code": "FORMULA_CONTRACT_UNKNOWN", "location": loc,
                         "message": "Formula is source-located; full mathematical contract remains unresolved."})
    if len(rows) != data.get("source_equation_count") or len(rows) != data.get("formula_contract_count"):
        errors.append({"code": "FORMULA_COUNT_MISMATCH"})
    return {
        "validator": "agent-omega-formula-contract-validation/0.3.40",
        "ok": not errors,
        "error_count": len(errors),
        "unknown_count": len(unknowns),
        "formula_count": len(rows),
        "resolved_formula_type_count": 0,
        "dimensional_pass_count": 0,
        "diagnostics": errors + unknowns,
        "limitations": ["UNKNOWN is not PASS.", "NOT_ASSESSED is not a negative mathematical verdict."]
    }

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--summary", action="store_true")
    args = parser.parse_args()
    catalog = build_formula_contract_catalog()
    report = validate_formula_contract_catalog(catalog)
    if args.summary:
        print(json.dumps({k: v for k, v in catalog.items() if k != "formula_contracts"}, ensure_ascii=False, indent=2))
    else:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    raise SystemExit(0 if report["ok"] else 1)

if __name__ == "__main__":
    main()
