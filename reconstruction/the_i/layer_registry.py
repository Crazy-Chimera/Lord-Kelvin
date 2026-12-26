"""Source-backed semantic registry for the eleven Architecture of Existence layers.

Clean-room registry assembled from the eleven uploaded primary PDFs and the
historical THE I v0.3.7 chat snapshot. It records source statements and
locators; it does not calculate field values or assert a directed causal graph.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Tuple

from .layer_admissibility import (
    EquationStatus,
    LayerRecord,
    ProvenanceStatus,
    validate_registry,
)


@dataclass(frozen=True)
class SourceLayerEntry:
    record: LayerRecord
    source_inputs: Tuple[str, ...] = ()
    co_definition_edges: Tuple[str, ...] = ()
    measurement_status: str = "MEASUREMENT_PARTIAL"
    open_issues: Tuple[str, ...] = ()


def _entry(layer_id, glyph, document, pages, role, equation, status, *,
           inputs=(), co_edges=(), measurement_status="MEASUREMENT_PARTIAL",
           issues=()):
    return SourceLayerEntry(
        record=LayerRecord(
            layer_id=layer_id,
            source_glyph=glyph,
            source_document=document,
            source_pages=pages,
            semantic_role=role,
            provenance_status=ProvenanceStatus.PRIMARY_PDF,
            source_equation=equation,
            equation_status=status,
        ),
        source_inputs=inputs,
        co_definition_edges=co_edges,
        measurement_status=measurement_status,
        open_issues=issues,
    )


_ENTRIES = (
    _entry(
        "PHI", "Φ",
        "1. Φ – STRUCTURE (THE LANGUAGE OF REALITY)(1).pdf", ("37",),
        "Relational structure; recursive depth is described as nested self-model layers.",
        "R = number of nested self-model layers (conceptual scale R = 0, 1, 2, 3+)",
        EquationStatus.PARTIALLY_SPECIFIED,
        measurement_status="CONCEPT_ONLY",
        issues=("No operational procedure for counting nested self-models is specified.",),
    ),
    _entry(
        "OMEGA", "Ω",
        "2. Ω – PROCESS (THE STORY OF REALITY)(1).pdf", ("3", "7", "17"),
        "Process / self-actualization; couples relative change in Φ and recursive depth.",
        "Ω = (1/Φ)·(dΦ/dt)·(1/R)·(dR/dt); "
        "R(Ω) = R₀ + α·ln(1 + Ω/Ω₀); "
        "dR/dt = α·Ω·(R_max − R)",
        EquationStatus.PARTIALLY_SPECIFIED,
        inputs=("PHI",),
        issues=(
            "Time and parameter units are not declared.",
            "The function R(Ω) and growth ODE imply a derived Ω evolution condition; that condition is not a source equation.",
            "The displayed product of relative derivatives has inverse-time-squared dimensions if t is dimensional.",
        ),
    ),
    _entry(
        "OMEGA2", "Ω²",
        "3. Ω² – MEMORY (THE SELF-REFERENTIAL MEMORY OF REALITY)(1).pdf",
        ("13", "22", "26", "48"),
        "Accumulated memory / historical record of process.",
        "Ω²(x,t) = ∫₀ᵗ Φ(x,τ)·Ω(x,τ)dτ; "
        "dΩ²/dt = Φ·Ω − λ·Ω²; "
        "R = log₂(Ω²_local/Ω²_background); "
        "R_total = R + R_memory",
        EquationStatus.PARTIALLY_SPECIFIED,
        inputs=("PHI", "OMEGA"),
        issues=(
            "The plain accumulation integral and decay ODE coexist; their regime or kernel relationship is unspecified.",
            "R_memory is described conceptually but has no recovered operational measurement contract.",
            "R_total is not authorized as a THE I objective input by the historical chat.",
        ),
    ),
    _entry(
        "PHI_OMEGA2", "ΦΩ²",
        "4. ΦΩ² - RESONANCE (RECURSIVE RESONANCE)(1).pdf", ("19", "24", "54"),
        "Resonance / recursive coherence of structure, process, and memory.",
        "R = log₂((ΦΩ²)_local/(ΦΩ²)_background); "
        "dR/dt = γ·(ΦΩ²)·(1 − R/R_max)",
        EquationStatus.PARTIALLY_SPECIFIED,
        inputs=("PHI", "OMEGA", "OMEGA2"),
        issues=(
            "The source's composite resonance function has unresolved normalization and dimensional requirements.",
            "Local/background acquisition and calibration are not specified.",
        ),
    ),
    _entry(
        "GAMMA", "Γ",
        "5. Γ - CONVERGENCE (CONVERGENT RESONANCE)(1).pdf", ("18",),
        "Convergence / movement toward unity.",
        "R = log₂(Γ_local/Γ_background)",
        EquationStatus.PARTIALLY_SPECIFIED,
        measurement_status="FORMULA_ONLY",
        issues=(
            "No matching R-growth ODE was located in the inspected source passages.",
            "Convergence function and measurement scale are not operationally calibrated.",
        ),
    ),
    _entry(
        "PI", "Π",
        "6. Π - MEANING (AUTO-POETIC REALITY)(1).pdf", ("8",),
        "Meaning / significance arising from the composition of layers.",
        "R = log₂(Π_local/Π_background)",
        EquationStatus.PARTIALLY_SPECIFIED,
        measurement_status="FORMULA_ONLY",
        issues=(
            "No matching R-growth ODE was located in the inspected source passages.",
            "Meaning has no recovered operational measurement or calibrated unit.",
        ),
    ),
    _entry(
        "PSI", "Ψ",
        "7. Ψ - EXPRESSION (UNIFIED EXPRESSION)(1).pdf", ("9",),
        "Unified expression / integration of the preceding layer system.",
        "R = log₂(Ψ_local/Ψ_background)",
        EquationStatus.PARTIALLY_SPECIFIED,
        measurement_status="FORMULA_ONLY",
        issues=(
            "No matching R-growth ODE was located in the inspected source passages.",
            "Expression has no recovered operational measurement or calibrated unit.",
        ),
    ),
    _entry(
        "THETA", "Θ",
        "8. Θ - SELF-KNOWLEGE (AUTOGNOSIS).pdf", ("13",),
        "Self-knowledge / autognosis.",
        "R = log₂(Θ_local/Θ_background)",
        EquationStatus.PARTIALLY_SPECIFIED,
        measurement_status="FORMULA_ONLY",
        issues=(
            "Θ has its own dynamics, but no matching local/background R-growth ODE was located.",
            "The ratio's acquisition, calibration, and uncertainty contract is missing.",
        ),
    ),
    _entry(
        "RHO", "Ρ",
        "9. P -  RELATIONAL CO-DEFINITION (1).pdf", ("8", "10", "22"),
        "Relational co-definition / mutual definition of the layer network.",
        "Ρ = Φ ⟷ Ω ⟷ Ω² ⟷ ΦΩ² ⟷ Γ ⟷ Π ⟷ Ψ ⟷ Θ ⟷ Ρ; "
        "R = log₂(Ρ_local/Ρ_background); "
        "dR/dt = γ·Ρ·(1 − R/R_max)",
        EquationStatus.PARTIALLY_SPECIFIED,
        inputs=("PHI", "OMEGA", "OMEGA2", "PHI_OMEGA2", "GAMMA", "PI", "PSI", "THETA"),
        co_edges=("PHI", "OMEGA", "OMEGA2", "PHI_OMEGA2", "GAMMA", "PI", "PSI", "THETA"),
        issues=(
            "The source defines a mutual/co-definition relation, not a fully specified directed computational dependency graph.",
            "The scalar acquisition and local/background split for Ρ are not operationally specified.",
        ),
    ),
    _entry(
        "SIGMA", "Σ",
        "10. Σ - ESSENCE (THE GROUND OF ALL RELATIONS)(1).pdf", ("8", "10", "22"),
        "Essence / ground of relations.",
        "Σ = ∫ Ρ dΡ; "
        "R = log₂(Σ_local/Σ_background); "
        "dR/dt = γ·Σ·(1 − R/R_max)",
        EquationStatus.PARTIALLY_SPECIFIED,
        inputs=("RHO",),
        issues=(
            "The integral domain, measure, bounds, and normalization are unspecified.",
            "The R growth law does not supply local/background field dynamics or calibration.",
        ),
    ),
    _entry(
        "IOTA", "ΙΩΤΑ",
        "11. ΙΩΤΑ - UNITY (THE SINGULARITY OF ALL RELATIONS) (1).pdf", ("18",),
        "Unity / unifying whole-meta-aspect over the ten named input aspects Φ through Σ; not an additional peer input.",
        "R = log₂(ΙΩΤΑ_local/ΙΩΤΑ_background)",
        EquationStatus.PARTIALLY_SPECIFIED,
        measurement_status="FORMULA_ONLY",
        issues=(
            "No matching R-growth ODE was located in the inspected source passages.",
            "The source's ten-fold integral lacks an operational integration domain, measure, and calibration contract.",
        ),
    ),
)

LAYER_REGISTRY: Tuple[SourceLayerEntry, ...] = _ENTRIES
LAYER_REGISTRY_BY_ID = {entry.record.layer_id: entry for entry in LAYER_REGISTRY}


def validate_layer_registry() -> Tuple[str, ...]:
    """Return registry-level issues; empty means all 11 records pass Gate 1."""
    issues = []
    expected = {
        "PHI", "OMEGA", "OMEGA2", "PHI_OMEGA2", "GAMMA", "PI",
        "PSI", "THETA", "RHO", "SIGMA", "IOTA",
    }
    actual = [entry.record.layer_id for entry in LAYER_REGISTRY]
    if len(actual) != len(set(actual)):
        issues.append("DUPLICATE_LAYER_ID")
    if set(actual) != expected:
        issues.append("LAYER_SET_INCOMPLETE_OR_UNEXPECTED")
    for entry in LAYER_REGISTRY:
        result = validate_registry(entry.record, registered_ids=expected)
        if not result.passed:
            issues.extend(f"{entry.record.layer_id}:{code}" for code in result.reason_codes)
        for reference in entry.source_inputs + entry.co_definition_edges:
            if reference not in expected:
                issues.append(f"{entry.record.layer_id}:UNKNOWN_SOURCE_REFERENCE:{reference}")
    return tuple(sorted(set(issues)))
