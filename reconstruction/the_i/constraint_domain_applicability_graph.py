"""Constraint-to-domain applicability evidence graph, v0.3.87.

Source-literal review queue only. Candidate overlap is not a mathematical
binding, proof of satisfiability, or evidence that a domain is satisfied.
"""
from __future__ import annotations
import argparse
import json
import re
from collections import Counter
from .equation_registry import EQUATIONS
from .operator_wellposedness_audit import _operator_observations

TOKENS = ("ΙΩΤΑ", "ΦΩ²", "Ω²", "Φ", "Ω", "Γ", "Π", "Ψ", "Θ", "Ρ", "Σ",
          "Α", "R", "C", "S", "I", "A", "M", "P", "D", "E", "K", "V",
          "U", "F", "J", "L", "T", "G", "c", "η", "λ", "α", "β", "γ")
TOKEN_RE = re.compile(r"(?<![\w])(?:" + "|".join(re.escape(x) for x in sorted(TOKENS, key=len, reverse=True)) + r")(?![\w])")
CONSTRAINT_RE = re.compile(r"≥|≤|≠|(?<![<>=])>(?!=)|(?<![<>=])<(?!=)")
OBLIGATION_FAMILIES = {"LOGARITHM", "DIVISION", "ROOT", "INTEGRAL",
                       "DERIVATIVE", "PARTIAL_DERIVATIVE", "POWER"}


def _source(eq):
    return {"document": eq.source_document, "physical_pdf_page": eq.pdf_page,
            "section": eq.source_section, "transcription_status": eq.transcription_status}


def build_constraint_domain_applicability_graph():
    source = {eq.equation_id: eq for eq in EQUATIONS}
    constraints = {}
    obligations = {}
    for eq in EQUATIONS:
        matches = list(CONSTRAINT_RE.finditer(eq.expression))
        if matches:
            constraints[eq.equation_id] = {
                "formula_id": eq.equation_id, "layer_id": eq.layer_id,
                "namespace": eq.namespace, "source": _source(eq),
                "literal_expression": eq.expression,
                "constraint_operator_literals": [m.group(0) for m in matches],
                "symbol_occurrences": sorted(set(TOKEN_RE.findall(eq.expression))),
            }
        obs = _operator_observations(eq.expression)
        families = sorted({x["operator_family_candidate"] for x in obs["operator_occurrences"]}
                          & OBLIGATION_FAMILIES)
        if families:
            obligations[eq.equation_id] = {
                "formula_id": eq.equation_id, "layer_id": eq.layer_id,
                "namespace": eq.namespace, "source": _source(eq),
                "literal_expression": eq.expression,
                "operator_obligation_candidates": families,
                "symbol_occurrences": sorted(set(TOKEN_RE.findall(eq.expression))),
            }

    edges = []
    for formula_id, target in obligations.items():
        target_eq = source[formula_id]
        for constraint_id, condition in constraints.items():
            condition_eq = source[constraint_id]
            shared = sorted(set(target["symbol_occurrences"]) &
                            set(condition["symbol_occurrences"]))
            if formula_id == constraint_id:
                relation = "EXPLICIT_SAME_FORMULA_CONSTRAINT"
            elif not shared:
                continue
            elif target_eq.namespace == condition_eq.namespace:
                relation = "SAME_NAMESPACE_SYMBOL_OVERLAP_CANDIDATE"
            elif target_eq.layer_id == condition_eq.layer_id:
                relation = "SAME_LAYER_SYMBOL_OVERLAP_CANDIDATE"
            else:
                continue
            edges.append({
                "constraint_formula_id": constraint_id,
                "target_formula_id": formula_id,
                "relationship": relation,
                "shared_symbol_candidates": shared,
                "constraint_literal": condition["literal_expression"],
                "target_literal": target["literal_expression"],
                "constraint_source": condition["source"],
                "target_source": target["source"],
                "applicability": "UNKNOWN",
                "mathematical_binding": "NOT_ESTABLISHED",
                "satisfiability": "NOT_ASSESSED",
                "domain_satisfaction": "NOT_ASSESSED",
            })

    by_target = {key: [] for key in obligations}
    for edge in edges:
        by_target[edge["target_formula_id"]].append(edge)
    records = []
    for formula_id, target in obligations.items():
        candidates = sorted(by_target[formula_id],
                            key=lambda e: (e["relationship"], e["constraint_formula_id"]))
        records.append({
            **target,
            "constraint_candidates": candidates,
            "constraint_evidence_state": (
                "EXPLICIT_CONSTRAINT_IN_SAME_FORMULA"
                if any(e["relationship"] == "EXPLICIT_SAME_FORMULA_CONSTRAINT" for e in candidates)
                else "CANDIDATES_REQUIRE_REVIEW" if candidates
                else "NO_EVIDENCE_IN_490_ROW_REGISTRY"
            ),
            "domain_applicability": "UNKNOWN",
        })
    relation_counts = Counter(e["relationship"] for e in edges)
    return {
        "schema_version": "agent-omega.constraint-domain-applicability/0.3.87",
        "status": "SOURCE_LITERAL_CONSTRAINT_OVERLAP_CANDIDATES_ONLY",
        "source_formula_count": len(EQUATIONS),
        "constraint_formula_count": len(constraints),
        "operator_obligation_formula_count": len(obligations),
        "candidate_edge_count": len(edges),
        "relationship_counts": dict(sorted(relation_counts.items())),
        "constraint_catalogue": list(constraints.values()),
        "records": records,
        "resolved_applicability_count": 0,
        "resolved_mathematical_binding_count": 0,
        "policy": {
            "matching": "Only literal inequality operators, same-layer or same-namespace scope, and exact lexical symbol overlap produce candidate edges.",
            "same_formula": "An inequality and an operator obligation in the same literal are recorded as explicit same-formula evidence, not proof of a valid domain condition.",
            "no_evidence": "NO_EVIDENCE_IN_490_ROW_REGISTRY is limited to the canonical 490-row equation registry; it does not assert absence elsewhere in the PDFs or conversations.",
            "semantics": "Applicability, satisfiability, domain satisfaction, mathematical validity and profile compatibility are not assessed.",
            "namespaces": "Layer-local R, THE I external R, PRIME target R, Agent Ω Ω and layer Ω remain distinct; shared glyphs alone never cross namespace or layer scope.",
        },
        "special_case_preservation": {
            "IOTA": "ΙΩΤΑ remains a ten-input unifying meta-aspect, not an eleventh peer input.",
            "RHO_SIGMA": "Σ summation glyph in Ρ formulas is not identified with the Σ essence layer.",
            "DEPTH": "Depth R namespaces are not merged with THE I external R or PRIME target R.",
            "SIGMA": "Σ source definition/evolution discrepancy remains unmodified.",
            "OMEGA2": "Accumulation integral and decay ODE remain distinct source formula records.",
        },
        "limitations": [
            "The 490-row registry is not a complete transcription of every mathematical statement in every source PDF.",
            "Lexical token overlap is not semantic variable identity.",
            "Inequality-like text may express a relation other than an operator-domain condition.",
            "The scanner is not a full mathematical parser or constraint solver.",
        ],
    }


def validate_constraint_domain_applicability_graph(data=None):
    data = data if data is not None else build_constraint_domain_applicability_graph()
    errors = []
    if data.get("source_formula_count") != len(EQUATIONS):
        errors.append({"code": "SOURCE_FORMULA_COUNT_MISMATCH"})
    ids = {e.equation_id: e for e in EQUATIONS}
    constraints = {x["formula_id"]: x for x in data.get("constraint_catalogue", [])}
    records = data.get("records", [])
    record_ids = [r.get("formula_id") for r in records]
    if len(record_ids) != len(set(record_ids)):
        errors.append({"code": "DUPLICATE_TARGET_FORMULA"})
    for record in records:
        eq = ids.get(record.get("formula_id"))
        if not eq or record.get("literal_expression") != eq.expression:
            errors.append({"code": "TARGET_SOURCE_LITERAL_MISMATCH", "formula_id": record.get("formula_id")})
        if record.get("domain_applicability") != "UNKNOWN":
            errors.append({"code": "UNSUPPORTED_DOMAIN_APPLICABILITY", "formula_id": record.get("formula_id")})
        for edge in record.get("constraint_candidates", []):
            cid = edge.get("constraint_formula_id")
            target_id = edge.get("target_formula_id")
            if cid not in constraints or target_id != record.get("formula_id"):
                errors.append({"code": "INVALID_EDGE_ENDPOINT", "formula_id": target_id})
                continue
            ceq, teq = ids[cid], ids[target_id]
            if edge.get("constraint_literal") != ceq.expression or edge.get("target_literal") != teq.expression:
                errors.append({"code": "EDGE_LITERAL_MISMATCH", "formula_id": target_id})
            if edge.get("relationship") == "SAME_NAMESPACE_SYMBOL_OVERLAP_CANDIDATE":
                if ceq.namespace != teq.namespace or cid == target_id:
                    errors.append({"code": "FALSE_NAMESPACE_EDGE", "formula_id": target_id})
            elif edge.get("relationship") == "SAME_LAYER_SYMBOL_OVERLAP_CANDIDATE":
                if ceq.layer_id != teq.layer_id or ceq.namespace == teq.namespace or cid == target_id:
                    errors.append({"code": "FALSE_LAYER_EDGE", "formula_id": target_id})
            elif edge.get("relationship") == "EXPLICIT_SAME_FORMULA_CONSTRAINT":
                if cid != target_id or not CONSTRAINT_RE.search(teq.expression):
                    errors.append({"code": "FALSE_EXPLICIT_EDGE", "formula_id": target_id})
            else:
                errors.append({"code": "UNKNOWN_EDGE_CLASS", "formula_id": target_id})
            for key, expected in (("applicability", "UNKNOWN"),
                                  ("mathematical_binding", "NOT_ESTABLISHED"),
                                  ("satisfiability", "NOT_ASSESSED"),
                                  ("domain_satisfaction", "NOT_ASSESSED")):
                if edge.get(key) != expected:
                    errors.append({"code": "UNSUPPORTED_EDGE_ASSERTION", "field": key, "formula_id": target_id})
    if data.get("resolved_applicability_count") != 0 or data.get("resolved_mathematical_binding_count") != 0:
        errors.append({"code": "FALSE_RESOLUTION_COUNT"})
    return {"validator": "agent-omega-constraint-domain-validation/0.3.87",
            "ok": not errors, "error_count": len(errors),
            "target_formula_count": len(records),
            "candidate_edge_count": sum(len(r.get("constraint_candidates", [])) for r in records),
            "resolved_applicability_count": 0,
            "diagnostics": errors}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--summary", action="store_true")
    args = parser.parse_args()
    data = build_constraint_domain_applicability_graph()
    result = validate_constraint_domain_applicability_graph(data)
    output = {k: v for k, v in data.items() if k not in {"records", "constraint_catalogue"}} if args.summary else result
    print(json.dumps(output, ensure_ascii=False, indent=2))
    raise SystemExit(0 if result["ok"] else 1)


if __name__ == "__main__":
    main()
