"""Audited metric-provider contract for THE I v0.3.3."""
from __future__ import annotations
import hashlib, json, math
from dataclasses import dataclass
from typing import Mapping, Protocol, Sequence, runtime_checkable
from .model import CANONICAL_LAYERS, MetricInputs

@dataclass(frozen=True)
class LayerMetricEvidence:
    value: float
    method: str
    units: str
    source_refs: tuple[str, ...] = ()
    raw_integral_definition: str | None = None

@dataclass(frozen=True)
class MetricEvidence:
    provider_id: str
    provider_version: str
    path_length_method: str
    path_length_units: str
    depth_method: str
    depth_units: str
    layer_evidence: Mapping[str, LayerMetricEvidence]
    input_fingerprint: str
    source_refs: tuple[str, ...] = ()
    notes: tuple[str, ...] = ()

@dataclass(frozen=True)
class MetricProviderOutput:
    metrics: MetricInputs
    evidence: MetricEvidence

@runtime_checkable
class MetricProvider(Protocol):
    def __call__(self, states: tuple[str, ...]) -> MetricProviderOutput: ...

def path_fingerprint(states: Sequence[str]) -> str:
    payload = json.dumps(list(states), ensure_ascii=False, separators=(",", ":"))
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()

def _finite(value: object) -> bool:
    return isinstance(value, (int, float)) and math.isfinite(float(value))

def validate_metric_output(output: MetricProviderOutput, expected_states: Sequence[str]) -> tuple[str, ...]:
    errors: list[str] = []
    m, e = output.metrics, output.evidence
    if not e.provider_id or not e.provider_version or not m.metric_version:
        errors.append("METRIC_PROVIDER_IDENTITY_MISSING")
    if e.input_fingerprint != path_fingerprint(expected_states):
        errors.append("METRIC_INPUT_FINGERPRINT_MISMATCH")
    if not e.path_length_method or not e.depth_method or not e.path_length_units or not e.depth_units:
        errors.append("METRIC_METHOD_OR_UNITS_MISSING")
    if set(e.layer_evidence) != set(CANONICAL_LAYERS):
        errors.append("METRIC_LAYER_EVIDENCE_INCOMPLETE")
    else:
        if tuple(m.layer_costs.keys()) != CANONICAL_LAYERS:
            errors.append("INVALID_LAYER_ORDER")
        for layer in CANONICAL_LAYERS:
            item = e.layer_evidence[layer]
            if not item.method or not item.units:
                errors.append(f"LAYER_METHOD_OR_UNITS_MISSING:{layer}")
            if not _finite(item.value) or item.value < 0:
                errors.append(f"INVALID_LAYER_EVIDENCE_VALUE:{layer}")
            reported = m.layer_costs.get(layer, float("nan"))
            if not _finite(reported) or not math.isclose(float(reported), float(item.value), rel_tol=1e-12, abs_tol=1e-15):
                errors.append(f"LAYER_VALUE_EVIDENCE_MISMATCH:{layer}")
    if not _finite(m.path_length) or m.path_length < 0:
        errors.append("INVALID_PATH_LENGTH")
    if not _finite(m.depth) or m.depth <= 0:
        errors.append("D_NON_POSITIVE_OR_INVALID")
    return tuple(dict.fromkeys(errors))
