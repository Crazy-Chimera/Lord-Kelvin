"""Proposal-only symbol occurrence and binding-candidate index.

This module indexes literal token occurrences in the source registry. It does not
resolve overloaded symbols, infer types/units, parse formulas, or alter source rows.
"""
from __future__ import annotations

import re
from typing import Dict, Tuple
from .equation_registry import EQUATIONS

UNKNOWN = "UNRESOLVED_SOURCE_SEMANTICS"

# Longest tokens first; matching is literal and case-sensitive.
SYMBOL_TOKENS = (
    "ΙΩΤΑ", "ΦΩ²", "Ω²", "Φ", "Ω", "Γ", "Π", "Ψ", "Θ", "Ρ", "Σ",
    "Α", "R", "C", "S", "I", "A", "M", "P", "D", "E",
)
_TOKEN_PATTERN = re.compile(
    r"(?<![\w])(?:" + "|".join(re.escape(token) for token in SYMBOL_TOKENS) + r")(?![\w])"
)

# Candidate meanings are keyed by both glyph and source namespace/profile.
# Evidence labels describe where the distinction is recorded, not a proof of type.
BINDING_CANDIDATES: Tuple[Dict[str, object], ...] = (
    {"glyph":"R","binding_id":"R.RECURSIVE_DEPTH","namespace_scope":"*_DEPTH","role":"logarithmic local/background depth measure","evidence":"THE I layer source rows; v0.3.7 Project chat","status":"DISTINCT_CANDIDATE"},
    {"glyph":"R","binding_id":"R.OMEGA_PROCESS_DEPTH","namespace_scope":"OMEGA_DEPTH_FUNCTION / OMEGA_DEPTH_DYNAMICS","role":"process-linked depth function and evolution","evidence":"Ω source rows; v0.3.7 Project chat","status":"DISTINCT_CANDIDATE"},
    {"glyph":"R","binding_id":"R.PHI_OMEGA2_RESONANCE","namespace_scope":"PHI_OMEGA2_RESONANCE_FUNCTION","role":"resonance function","evidence":"ΦΩ² Appendix B source rows","status":"DISTINCT_CANDIDATE"},
    {"glyph":"R","binding_id":"R.RHO_RELATIONAL_CONSISTENCY","namespace_scope":"RHO_CONSISTENCY_FUNCTION","role":"relational consistency function with zero constraint","evidence":"Ρ Appendix B source rows","status":"DISTINCT_CANDIDATE"},
    {"glyph":"R","binding_id":"R.SIGMA_GROUND_FUNCTION","namespace_scope":"SIGMA_GROUND_FUNCTION","role":"ground/essence function","evidence":"Σ Appendix B source rows","status":"DISTINCT_CANDIDATE"},
    {"glyph":"C","binding_id":"C.PHI_COMPLEXITY","namespace_scope":"PHI_*","role":"complexity / elementary operation count","evidence":"Phi.pdf; Φ Theory profile source","status":"DISTINCT_CANDIDATE"},
    {"glyph":"C","binding_id":"C.GAMMA_CONVERGENCE","namespace_scope":"GAMMA_CONVERGENCE_FUNCTION","role":"convergence function","evidence":"Γ Appendix B source rows","status":"DISTINCT_CANDIDATE"},
    {"glyph":"C","binding_id":"C.CONSCIOUSNESS","namespace_scope":"*_CONSCIOUSNESS*","role":"consciousness-related quantity in selected layer equations","evidence":"layer source rows; competing definitions retained","status":"CONTEXT_DEPENDENT"},
    {"glyph":"S","binding_id":"S.IOTA_SINGULARITY","namespace_scope":"IOTA_SINGULARITY_FUNCTION","role":"singularity function","evidence":"ΙΩΤΑ Appendix B source rows","status":"DISTINCT_CANDIDATE"},
    {"glyph":"S","binding_id":"S.ENTROPY","namespace_scope":"ENTROPY_*","role":"entropy quantity/function","evidence":"cross-layer source equations; v0.3.29 audit","status":"DISTINCT_CANDIDATE"},
    {"glyph":"I","binding_id":"I.INFORMATION_MEASURE","namespace_scope":"INFORMATION_* / ENTROPY_*","role":"information measure or entropy input; exact definition varies by equation","evidence":"cross-layer source equations; v0.3.29 audit","status":"CONTEXT_DEPENDENT"},
    {"glyph":"Ω","binding_id":"OMEGA.PROCESS_FIELD","namespace_scope":"OMEGA_PROCESS / layer field dependencies","role":"process field/quantity","evidence":"Ω source document and eleven-layer registry","status":"DISTINCT_CANDIDATE"},
    {"glyph":"Ω","binding_id":"OMEGA.INDEX_OR_REGION","namespace_scope":"integral/field contexts","role":"possible domain, index set, or region notation","evidence":"requires per-equation source review","status":"UNRESOLVED"},
    {"glyph":"Σ","binding_id":"SIGMA.ESSENCE_FIELD","namespace_scope":"SIGMA_FIELD / SIGMA_GROUND_FUNCTION","role":"essence/ground field","evidence":"Σ layer source document","status":"DISTINCT_CANDIDATE"},
    {"glyph":"Σ","binding_id":"SIGMA.SUMMATION_OPERATOR","namespace_scope":"summation contexts, e.g. RHO.EVOLUTION","role":"summation operator","evidence":"Ρ Appendix B / 3 source row note","status":"DISTINCT_CANDIDATE"},
    {"glyph":"A","binding_id":"A.THETA_AUTOGNOSIS_FUNCTION","namespace_scope":"THETA_AUTOGNOSIS_FUNCTION","role":"autognosis function","evidence":"Θ Appendix B source rows","status":"DISTINCT_CANDIDATE"},
    {"glyph":"Α","binding_id":"ALPHA.ARCHITECT_FIELD","namespace_scope":"ARCHITECT_OMEGA_PROFILE","role":"Architect Ω Alpha/creative field","evidence":"Architect Ω PDF","status":"DISTINCT_CANDIDATE"},
    {"glyph":"M","binding_id":"M.PI_MEANING_FUNCTION","namespace_scope":"PI_MEANING_FUNCTION","role":"meaning function","evidence":"Π Appendix B source rows","status":"DISTINCT_CANDIDATE"},
    {"glyph":"M","binding_id":"M.PRIME_METHOD_PHASE","namespace_scope":"PRIME_OMEGA_PHASE_M","role":"Method phase label, not presumed same as Π function M","evidence":"PRIME-Ω Project materials","status":"DISTINCT_CANDIDATE"},
    {"glyph":"P","binding_id":"P.PRIME_ESSENCE_PHASE","namespace_scope":"PRIME_OMEGA_PHASE_P","role":"Podstata/Essence phase label","evidence":"PRIME-Ω 2.0 Project chat","status":"DISTINCT_CANDIDATE"},
    {"glyph":"P","binding_id":"P.PHI_SOURCE_OPERATOR","namespace_scope":"PHI_MASTER","role":"source notation P-hat; exact operator contract unresolved","evidence":"Φ master equation source row","status":"UNRESOLVED"},
    {"glyph":"Θ","binding_id":"THETA.AUTOGNOSIS_LAYER","namespace_scope":"THETA_FIELD / THETA_DEPTH","role":"self-knowledge/autognosis layer field","evidence":"Θ source document","status":"DISTINCT_CANDIDATE"},
)

def build_occurrence_index() -> Tuple[Dict[str, object], ...]:
    """Return exact literal token occurrences with registry provenance and context."""
    out = []
    for eq in EQUATIONS:
        for match in _TOKEN_PATTERN.finditer(eq.expression):
            start, end = match.span()
            out.append({
                "glyph": match.group(0),
                "equation_id": eq.equation_id,
                "layer_id": eq.layer_id,
                "family": eq.family,
                "namespace": eq.namespace,
                "source_document": eq.source_document,
                "pdf_page": eq.pdf_page,
                "source_section": eq.source_section,
                "literal_context": eq.expression[max(0, start-48):min(len(eq.expression), end+48)],
                "binding_status": UNKNOWN,
            })
    return tuple(out)

def occurrence_summary() -> Dict[str, object]:
    occurrences = build_occurrence_index()
    by_glyph: Dict[str, int] = {}
    by_namespace: Dict[str, int] = {}
    for item in occurrences:
        by_glyph[item["glyph"]] = by_glyph.get(item["glyph"], 0) + 1
        by_namespace[item["namespace"]] = by_namespace.get(item["namespace"], 0) + 1
    return {
        "occurrence_count": len(occurrences),
        "distinct_glyphs": len(by_glyph),
        "by_glyph": dict(sorted(by_glyph.items())),
        "by_namespace": dict(sorted(by_namespace.items())),
        "binding_candidates": len(BINDING_CANDIDATES),
        "resolved_bindings": 0,
    }
