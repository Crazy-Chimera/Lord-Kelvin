"""Raw field adapters for THE I v0.3.4."""
from __future__ import annotations
import math
from dataclasses import dataclass
from typing import Mapping, Sequence
from .metric_provider import LayerMetricEvidence, MetricEvidence, MetricProviderOutput, path_fingerprint
from .model import CANONICAL_LAYERS, MetricInputs

@dataclass(frozen=True)
class RawFieldObservation:
    symbol: str
    value: float
    method: str
    units: str
    source_refs: tuple[str, ...] = ()

@dataclass(frozen=True)
class RawStateRecord:
    state_id: str
    recursive_depth: int
    observations: Mapping[str, RawFieldObservation]

@dataclass(frozen=True)
class LayerIntegralIncrement:
    value: float
    method: str
    units: str
    source_refs: tuple[str, ...] = ()

@dataclass(frozen=True)
class RawEdgeRecord:
    source_state: str
    target_state: str
    path_length_increment: float
    path_length_method: str
    path_length_units: str
    layer_integrals: Mapping[str, LayerIntegralIncrement]

@dataclass(frozen=True)
class RawFieldValidation:
    errors: tuple[str, ...]

def validate_state_record(record: RawStateRecord) -> RawFieldValidation:
    errors: list[str] = []
    if not record.state_id:
        errors.append("STATE_ID_MISSING")
    if not isinstance(record.recursive_depth, int) or isinstance(record.recursive_depth, bool) or record.recursive_depth < 0:
        errors.append("RECURSIVE_DEPTH_INVALID")
    for symbol, obs in record.observations.items():
        if symbol != obs.symbol:
            errors.append(f"OBSERVATION_SYMBOL_KEY_MISMATCH:{symbol}")
        if not math.isfinite(float(obs.value)):
            errors.append(f"OBSERVATION_NON_FINITE:{symbol}")
        if not obs.method or not obs.units:
            errors.append(f"OBSERVATION_METHOD_OR_UNITS_MISSING:{symbol}")
        if symbol == "Φ" and not (0.0 <= obs.value <= 1.0):
            errors.append("PHI_OUT_OF_SOURCE_RANGE")
        if symbol == "C" and obs.value < 0:
            errors.append("COMPLEXITY_C_NEGATIVE")
        if symbol == "K" and obs.value <= 0:
            errors.append("CONSISTENCY_K_NON_POSITIVE")
    return RawFieldValidation(tuple(dict.fromkeys(errors)))

def build_metric_output(states: Sequence[str], state_records: Mapping[str, RawStateRecord],
                        edge_records: Mapping[tuple[str, str], RawEdgeRecord], *,
                        provider_id: str, provider_version: str,
                        metric_version: str) -> MetricProviderOutput:
    """Aggregate supplied discrete measurements; do not infer missing physics."""
    path = tuple(states)
    if len(path) < 2:
        raise ValueError("PATH_REQUIRES_AT_LEAST_TWO_STATES")
    if not provider_id or not provider_version or not metric_version:
        raise ValueError("PROVIDER_IDENTITY_MISSING")
    state_rows: list[RawStateRecord] = []
    for state_id in path:
        row = state_records.get(state_id)
        if row is None:
            raise ValueError(f"STATE_RECORD_MISSING:{state_id}")
        validation = validate_state_record(row)
        if validation.errors:
            raise ValueError("|".join(validation.errors))
        if row.state_id != state_id:
            raise ValueError(f"STATE_ID_MISMATCH:{state_id}")
        state_rows.append(row)

    length_total = 0.0
    length_methods: set[str] = set()
    length_units: set[str] = set()
    layer_totals = {layer: 0.0 for layer in CANONICAL_LAYERS}
    layer_methods = {layer: set() for layer in CANONICAL_LAYERS}
    layer_units = {layer: set() for layer in CANONICAL_LAYERS}
    layer_sources = {layer: set() for layer in CANONICAL_LAYERS}

    for left, right in zip(path, path[1:]):
        edge = edge_records.get((left, right))
        if edge is None:
            raise ValueError(f"EDGE_RECORD_MISSING:{left}->{right}")
        if edge.source_state != left or edge.target_state != right:
            raise ValueError(f"EDGE_ID_MISMATCH:{left}->{right}")
        if not math.isfinite(float(edge.path_length_increment)) or edge.path_length_increment < 0:
            raise ValueError(f"EDGE_LENGTH_INVALID:{left}->{right}")
        if not edge.path_length_method or not edge.path_length_units:
            raise ValueError(f"EDGE_LENGTH_EVIDENCE_MISSING:{left}->{right}")
        if tuple(edge.layer_integrals.keys()) != CANONICAL_LAYERS:
            raise ValueError(f"EDGE_LAYER_INTEGRALS_INCOMPLETE:{left}->{right}")
        length_total += float(edge.path_length_increment)
        length_methods.add(edge.path_length_method)
        length_units.add(edge.path_length_units)
        for layer in CANONICAL_LAYERS:
            item = edge.layer_integrals[layer]
            if not math.isfinite(float(item.value)) or item.value < 0:
                raise ValueError(f"EDGE_LAYER_INTEGRAL_INVALID:{layer}:{left}->{right}")
            if not item.method or not item.units:
                raise ValueError(f"EDGE_LAYER_EVIDENCE_MISSING:{layer}:{left}->{right}")
            layer_totals[layer] += float(item.value)
            layer_methods[layer].add(item.method)
            layer_units[layer].add(item.units)
            layer_sources[layer].update(item.source_refs)

    if len(length_units) != 1:
        raise ValueError("PATH_LENGTH_UNIT_MISMATCH")
    for layer in CANONICAL_LAYERS:
        if len(layer_units[layer]) != 1:
            raise ValueError(f"LAYER_UNIT_MISMATCH:{layer}")

    depth = float(min(row.recursive_depth for row in state_rows))
    evidence = MetricEvidence(
        provider_id=provider_id, provider_version=provider_version,
        path_length_method="sum supplied discrete edge increments [" + "; ".join(sorted(length_methods)) + "]",
        path_length_units=next(iter(length_units)),
        depth_method="minimum recursive depth R across visited states",
        depth_units="recursion-level",
        layer_evidence={
            layer: LayerMetricEvidence(
                value=layer_totals[layer],
                method="sum supplied segment-integral contributions [" + "; ".join(sorted(layer_methods[layer])) + "]",
                units=next(iter(layer_units[layer])),
                source_refs=tuple(sorted(layer_sources[layer])),
                raw_integral_definition="E_i = integral_gamma (C_i/K_i) ds; segment contribution supplied upstream",
            ) for layer in CANONICAL_LAYERS
        },
        input_fingerprint=path_fingerprint(path),
        source_refs=tuple(sorted({ref for row in state_rows for obs in row.observations.values() for ref in obs.source_refs})),
        notes=(
            "Discrete aggregation is a PROPOSAL, not an original source equation.",
            "C_i/K_i fields and quadrature are not inferred by this adapter.",
            "The original Phi source defines global C and K; per-layer C_i/K_i require separate provenance.",
        ),
    )
    metrics = MetricInputs(length_total, depth, layer_totals, metric_version)
    return MetricProviderOutput(metrics, evidence)
