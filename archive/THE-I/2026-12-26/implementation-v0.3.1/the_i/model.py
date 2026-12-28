"""Typed data model for THE I v0.3.1 implementation skeleton.

This module encodes the PROPOSAL contract only. It does not define the
underlying Phi-field geometry or calculate path integrals from raw states.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Mapping


CANONICAL_LAYERS: tuple[str, ...] = (
    "Φ", "Ω", "Ω²", "ΦΩ²", "Γ", "Π", "Ψ", "Θ", "Ρ", "Σ", "ΙΩΤΑ"
)


class Decision(str, Enum):
    PASS = "PASS"
    REJECT = "REJECT"


@dataclass(frozen=True)
class Provenance:
    source: str
    kind: str  # SOURCE, INTERPRETATION, PROPOSAL, or IMPLEMENTATION
    detail: str = ""


@dataclass(frozen=True)
class PathCandidate:
    candidate_id: str
    start_state: str
    end_state: str
    states: tuple[str, ...]
    metric_ref: str
    layer_costs: Mapping[str, float]
    model_version: str
    provenance: tuple[Provenance, ...] = ()
    parent_ids: tuple[str, ...] = ()


@dataclass(frozen=True)
class MetricInputs:
    """Explicit metric values; integrals/geometry remain upstream concerns."""
    path_length: float
    depth: float
    layer_costs: Mapping[str, float]
    metric_version: str


@dataclass(frozen=True)
class ObjectiveResult:
    path_length: float
    depth: float
    layer_costs: tuple[float, ...]
    total_cost: float
    objective: float
    metric_version: str
    diagnostics: tuple[str, ...] = ()


@dataclass(frozen=True)
class FilterResult:
    decision: Decision
    reason_codes: tuple[str, ...] = ()


@dataclass(frozen=True)
class Evaluation:
    candidate_id: str
    admissibility: FilterResult
    elegance: FilterResult | None
    objective: ObjectiveResult | None


@dataclass(frozen=True)
class I2Record:
    candidate_id: str
    start_state: str
    end_state: str
    objective: ObjectiveResult
    epsilon_j: float
    model_version: str
    provenance: tuple[Provenance, ...]


@dataclass
class I2Registry:
    """In-memory registry; persistence/ontology of I² is not specified."""
    records: list[I2Record] = field(default_factory=list)

    def add(self, record: I2Record) -> None:
        self.records.append(record)
