"""Abstract Phi-space model for THE I v0.3.5.

SOURCE-backed layer catalog + conservative data contracts. This module does
not assign a metric, coordinates, distance, interpolation, or path integral.
"""
from __future__ import annotations
from dataclasses import dataclass
from math import isfinite
from typing import Mapping
from .model import CANONICAL_LAYERS

@dataclass(frozen=True)
class LayerSpec:
    symbol: str
    name: str
    source_role: str
    source_relation: str

LAYER_SPECS = (
    LayerSpec("Φ", "Structure", "local entanglement structure", "network of relationships; Φ is described as a real scalar field"),
    LayerSpec("Ω", "Process", "rate/dynamics of change", "relative change rates of Φ and recursive depth R"),
    LayerSpec("Ω²", "Memory", "accumulated record/persistence", "integral of Φ·Ω over time; memory influences future Φ and Ω"),
    LayerSpec("ΦΩ²", "Resonance", "coherence of Φ, Ω and Ω²", "emerges from/interrelates the first three aspects"),
    LayerSpec("Γ", "Convergence", "direction toward unity", "depends on Φ, Ω, Ω², ΦΩ² and convergence function C"),
    LayerSpec("Π", "Meaning", "significance/self-expression", "depends on Φ, Ω, Ω², ΦΩ², Γ and meaning function M"),
    LayerSpec("Ψ", "Unified Expression", "simultaneous harmony of prior aspects", "integrates Φ, Ω, Ω², ΦΩ², Γ, Π and unification function U"),
    LayerSpec("Θ", "Self-Knowledge", "autognostic/self-knowing aspect", "depends on the seven prior aspects and autognostic function A"),
    LayerSpec("Ρ", "Relational Co-definition", "network of mutual definitions", "Φ↔Ω↔Ω²↔ΦΩ²↔Γ↔Π↔Ψ↔Θ↔Ρ; no layer is prior"),
    LayerSpec("Σ", "Essence", "ground/potential of relations", "Σ = ∫ Ρ dΡ; source/ground from which relations emerge"),
    LayerSpec("ΙΩΤΑ", "Unity", "singularity/unity of ten aspects", "integrates Φ, Ω, Ω², ΦΩ², Γ, Π, Ψ, Θ, Ρ and Σ"),
)
if tuple(x.symbol for x in LAYER_SPECS) != CANONICAL_LAYERS:
    raise RuntimeError("Layer catalog does not match canonical THE I layer order")

@dataclass(frozen=True)
class PhiSpaceState:
    """Abstract state; values are not coordinates in a metric space."""
    state_id: str
    values: Mapping[str, float]
    source_refs: tuple[str, ...] = ()

@dataclass(frozen=True)
class PhiTransition:
    """Declared transition; no distance is implied."""
    transition_id: str
    start_state_id: str
    end_state_id: str
    changed_layers: tuple[str, ...]
    provenance: str = "PROPOSAL"

def validate_phi_state(state: PhiSpaceState) -> tuple[str, ...]:
    errors=[]
    if not state.state_id.strip(): errors.append("STATE_ID_EMPTY")
    missing=set(CANONICAL_LAYERS)-set(state.values)
    extra=set(state.values)-set(CANONICAL_LAYERS)
    if missing: errors.append("LAYER_VALUES_MISSING:"+",".join(sorted(missing)))
    if extra: errors.append("UNKNOWN_LAYERS:"+",".join(sorted(extra)))
    for layer,value in state.values.items():
        if layer not in CANONICAL_LAYERS: continue
        if isinstance(value,bool) or not isinstance(value,(int,float)) or not isfinite(float(value)):
            errors.append(f"NON_FINITE_OR_NON_NUMERIC:{layer}")
    phi=state.values.get("Φ")
    if isinstance(phi,(int,float)) and not isinstance(phi,bool) and isfinite(float(phi)):
        if not 0.0 <= float(phi) <= 1.0: errors.append("PHI_OUT_OF_SOURCE_RANGE")
    return tuple(errors)

def make_transition(transition_id: str, start: PhiSpaceState, end: PhiSpaceState,
                    provenance: str="PROPOSAL") -> PhiTransition:
    e1,e2=validate_phi_state(start),validate_phi_state(end)
    if e1 or e2: raise ValueError(f"Invalid transition endpoints: start={e1}; end={e2}")
    changed=tuple(k for k in CANONICAL_LAYERS if start.values[k] != end.values[k])
    return PhiTransition(transition_id,start.state_id,end.state_id,changed,provenance)

def layer_catalog() -> tuple[LayerSpec,...]:
    return LAYER_SPECS
