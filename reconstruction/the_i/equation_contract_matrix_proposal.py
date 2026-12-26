"""Proposal-only, deterministic contract-matrix projection of the literal source registry.

This module does not modify source equations, infer units, parse/evaluate formulas,
or participate in runtime execution. Every absent contract field remains explicit.
"""
from __future__ import annotations

from typing import Dict, Tuple
from .equation_registry import EQUATIONS

UNKNOWN = "UNKNOWN_NOT_STATED_IN_REGISTRY"

_FAMILY_TYPES = {
    "FIELD_DEFINITION": "FIELD_OR_SCALAR_DEFINITION",
    "FIELD_DYNAMICS": "EVOLUTION_EQUATION",
    "FIELD_GROWTH": "EVOLUTION_EQUATION",
    "FIELD_EQUATION": "FIELD_EQUATION",
    "ACTION_FUNCTIONAL": "FUNCTIONAL",
    "VARIATIONAL_CONDITION": "FUNCTIONAL_DERIVATIVE_CONSTRAINT",
    "DEPTH_RATIO": "LOGARITHMIC_RATIO",
    "DEPTH_FUNCTION": "FUNCTION",
    "DEPTH_DYNAMICS": "EVOLUTION_EQUATION",
    "COMPOSITE_FUNCTION": "COMPOSITE_FUNCTION",
    "FUNCTION_FEEDBACK": "EVOLUTION_EQUATION",
    "RELATIONAL_CONSTRAINT": "RELATIONAL_CONSTRAINT",
    "INFORMATION_TENSOR": "TENSOR_OR_FUNCTIONAL_DERIVATIVE",
    "OPERATOR_DEFINITION": "OPERATOR",
    "EIGENVALUE_EQUATION": "SPECTRAL_EQUATION",
    "ENTROPY_FUNCTION": "FUNCTION",
    "ENTROPY_DYNAMICS": "EVOLUTION_EQUATION",
    "UNCERTAINTY_RELATION": "INEQUALITY_CONSTRAINT",
    "UNITY_CONDITION": "NORMALIZATION_CONSTRAINT",
    "INITIAL_STATE_RELATION": "INITIAL_STATE_RELATION",
    "BOUNDARY_CONDITION": "BOUNDARY_CONDITION",
}

# Audit IDs attach only where the v0.3.29 audit explicitly covers the record family.
_AUDIT_BY_FAMILY = {
    ("OMEGA", "PROCESS_RATE"): ("D-01",),
    ("OMEGA", "DEPTH_FUNCTION"): ("D-01",),
    ("OMEGA", "DEPTH_DYNAMICS"): ("D-01",),
    ("OMEGA2", "FIELD_DEFINITION"): ("D-02",),
    ("OMEGA2", "FIELD_DYNAMICS"): ("D-02",),
    ("OMEGA2", "DEPTH_RATIO"): ("D-03",),
    ("PHI_OMEGA2", "DEPTH_RATIO"): ("D-03",),
    ("GAMMA", "DEPTH_RATIO"): ("D-03",),
    ("PI", "DEPTH_RATIO"): ("D-03",),
    ("PSI", "DEPTH_RATIO"): ("D-03",),
    ("THETA", "DEPTH_RATIO"): ("D-03",),
    ("RHO", "DEPTH_RATIO"): ("D-03",),
    ("SIGMA", "DEPTH_RATIO"): ("D-03",),
    ("IOTA", "DEPTH_RATIO"): ("D-03",),
    ("PHI_OMEGA2", "COMPOSITE_FUNCTION"): ("D-04",),
    ("GAMMA", "COMPOSITE_FUNCTION"): ("D-05",),
    ("PI", "COMPOSITE_FUNCTION"): ("D-05",),
    ("PSI", "COMPOSITE_FUNCTION"): ("D-05",),
    ("THETA", "COMPOSITE_FUNCTION"): ("D-05",),
    ("PHI_OMEGA2", "FIELD_GROWTH"): ("D-06",),
    ("GAMMA", "FIELD_GROWTH"): ("D-06",),
    ("PI", "FIELD_GROWTH"): ("D-06",),
    ("PSI", "FIELD_GROWTH"): ("D-06",),
    ("THETA", "FIELD_GROWTH"): ("D-06",),
    ("RHO", "FIELD_GROWTH"): ("D-06",),
    ("SIGMA", "FIELD_GROWTH"): ("D-06",),
    ("SIGMA", "FIELD_DEFINITION"): ("D-07",),
    ("SIGMA", "FIELD_DYNAMICS"): ("D-07",),
    ("IOTA", "FIELD_DEFINITION"): ("D-08",),
    ("IOTA", "FIELD_DYNAMICS"): ("D-09",),
    ("IOTA", "ENTROPY_FUNCTION"): ("D-10",),
    ("RHO", "FIELD_DYNAMICS"): ("D-12",),
    ("RHO", "RELATIONAL_CONSTRAINT"): ("D-12",),
}

_BLOCKED_IDS = {
    "SIGMA.DEF", "SIGMA.EVOLUTION", "IOTA.DEF",
    "RHO.EVOLUTION",
}

def _status(equation_id: str, audit_ids: Tuple[str, ...]) -> str:
    if equation_id in _BLOCKED_IDS:
        return "BLOCKED"
    if audit_ids:
        return "PARTIAL_CONTRACT"
    return "SOURCE_ONLY"

def build_contract_matrix() -> Tuple[Dict[str, object], ...]:
    """Return one contract row for every registry record, preserving source literals."""
    rows = []
    for eq in EQUATIONS:
        audit_ids = _AUDIT_BY_FAMILY.get((eq.layer_id, eq.family), ())
        rows.append({
            "equation_id": eq.equation_id,
            "layer_id": eq.layer_id,
            "family": eq.family,
            "source_literal": eq.expression,
            "source_locator": {
                "document": eq.source_document,
                "pdf_page": eq.pdf_page,
                "section": eq.source_section,
            },
            "namespace": eq.namespace,
            "transcription_status": eq.transcription_status,
            "interpretation_status": eq.interpretation_status,
            "mathematical_type": _FAMILY_TYPES.get(eq.family, UNKNOWN),
            "domain": UNKNOWN,
            "codomain": UNKNOWN,
            "base_dimensions": UNKNOWN,
            "regularity": UNKNOWN,
            "symbol_bindings": UNKNOWN,
            "parameter_contract": UNKNOWN,
            "measure_contract": UNKNOWN,
            "initial_boundary_data": UNKNOWN,
            "dependency_contract": UNKNOWN,
            "audit_findings": audit_ids,
            "contract_status": _status(eq.equation_id, audit_ids),
            "notes": list(eq.notes),
        })
    return tuple(rows)

def matrix_summary() -> Dict[str, object]:
    rows = build_contract_matrix()
    by_layer: Dict[str, int] = {}
    by_status: Dict[str, int] = {}
    by_family: Dict[str, int] = {}
    for row in rows:
        by_layer[row["layer_id"]] = by_layer.get(row["layer_id"], 0) + 1
        by_status[row["contract_status"]] = by_status.get(row["contract_status"], 0) + 1
        by_family[row["family"]] = by_family.get(row["family"], 0) + 1
    return {
        "record_count": len(rows),
        "unique_equation_ids": len({row["equation_id"] for row in rows}),
        "layer_count": len(by_layer),
        "by_layer": dict(sorted(by_layer.items())),
        "by_status": dict(sorted(by_status.items())),
        "by_family": dict(sorted(by_family.items())),
        "audit_finding_counts": {
            finding: sum(finding in row["audit_findings"] for row in rows)
            for finding in ("D-01", "D-02", "D-03", "D-04", "D-05", "D-06",
                            "D-07", "D-08", "D-09", "D-10", "D-11", "D-12")
        },
    }

def export_json(path: str) -> None:
    """Write the full matrix as UTF-8 JSON when explicitly invoked by a maintainer."""
    import json
    with open(path, "w", encoding="utf-8") as handle:
        json.dump({"summary": matrix_summary(), "records": build_contract_matrix()},
                  handle, ensure_ascii=False, indent=2)
        handle.write("\\n")
