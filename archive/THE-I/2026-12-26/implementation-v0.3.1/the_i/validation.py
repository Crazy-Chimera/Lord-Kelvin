"""Validation and filter interfaces for THE I v0.3.1."""
from __future__ import annotations

import math
from typing import Mapping

from .model import (
    CANONICAL_LAYERS, Decision, FilterResult, MetricInputs, ObjectiveResult,
    PathCandidate,
)


def _finite(value: float) -> bool:
    return isinstance(value, (int, float)) and math.isfinite(float(value))


def validate_candidate(candidate: PathCandidate, expected_start: str, expected_end: str) -> tuple[str, ...]:
    errors: list[str] = []
    if not candidate.candidate_id or not candidate.start_state or not candidate.end_state:
        errors.append("INVALID_PATH_SCHEMA")
    if candidate.start_state != expected_start or candidate.end_state != expected_end:
        errors.append("ENDPOINT_MISMATCH")
    if not candidate.states:
        errors.append("INVALID_PATH_SCHEMA")
    elif candidate.states[0] != candidate.start_state or candidate.states[-1] != candidate.end_state:
        errors.append("ENDPOINT_MISMATCH")
    if not candidate.metric_ref or not candidate.model_version:
        errors.append("INVALID_PATH_SCHEMA")
    if tuple(candidate.layer_costs.keys()) != CANONICAL_LAYERS:
        errors.append("MISSING_LAYER" if set(candidate.layer_costs) != set(CANONICAL_LAYERS) else "INVALID_LAYER_ORDER")
    for value in candidate.layer_costs.values():
        if not _finite(value):
            errors.append("NON_FINITE_VALUE")
            break
        if value < 0:
            errors.append("NEGATIVE_LAYER_COST")
            break
    if not candidate.provenance:
        errors.append("PROVENANCE_MISSING")
    return tuple(dict.fromkeys(errors))


def evaluate_objective(metrics: MetricInputs) -> ObjectiveResult:
    """Evaluate J_I = L * (1/D) * geometric_mean(E_i).

    The inputs are already-computed metric values. This function intentionally
    does not infer a metric, geometry, normalization, or missing layer value.
    """
    if not metrics.metric_version:
        raise ValueError("METRIC_UNDEFINED")
    if not _finite(metrics.path_length) or not _finite(metrics.depth):
        raise ValueError("NON_FINITE_VALUE")
    if metrics.path_length < 0:
        raise ValueError("METRIC_UNDEFINED")
    if metrics.depth <= 0:
        raise ValueError("D_NON_POSITIVE")
    if tuple(metrics.layer_costs.keys()) != CANONICAL_LAYERS:
        raise ValueError("MISSING_LAYER" if set(metrics.layer_costs) != set(CANONICAL_LAYERS) else "INVALID_LAYER_ORDER")

    costs: list[float] = []
    for value in metrics.layer_costs.values():
        if not _finite(value):
            raise ValueError("NON_FINITE_VALUE")
        if value < 0:
            raise ValueError("NEGATIVE_LAYER_COST")
        costs.append(float(value))

    # Geometric mean evaluated in log space for numerical stability.
    if any(value == 0 for value in costs):
        total_cost = 0.0
        diagnostics = ("ZERO_LAYER_COST_PRESENT; geometric mean is zero by the recorded formula",)
    else:
        try:
            total_cost = math.exp(sum(math.log(value) for value in costs) / len(CANONICAL_LAYERS))
        except OverflowError as exc:
            raise ValueError("NON_FINITE_VALUE") from exc
        diagnostics = ()
    objective = float(metrics.path_length) * (1.0 / float(metrics.depth)) * total_cost
    if not _finite(objective):
        raise ValueError("NON_FINITE_VALUE")
    diagnostics += ("DIMENSIONAL_COMPATIBILITY_UNSPECIFIED",)
    return ObjectiveResult(
        path_length=float(metrics.path_length), depth=float(metrics.depth),
        layer_costs=tuple(costs), total_cost=total_cost, objective=objective,
        metric_version=metrics.metric_version, diagnostics=diagnostics,
    )


def khat(candidate: PathCandidate, expected_start: str, expected_end: str) -> FilterResult:
    """PROPOSAL implementation of K-hat admissibility checks."""
    reasons = validate_candidate(candidate, expected_start, expected_end)
    return FilterResult(Decision.REJECT if reasons else Decision.PASS, reasons)


def fhat(candidate: PathCandidate, thresholds: Mapping[str, float] | None = None) -> FilterResult:
    """PROPOSAL elegance filter. No implicit thresholds are supplied."""
    if thresholds is None:
        return FilterResult(Decision.REJECT, ("ELEGANCE_THRESHOLDS_NOT_CONFIGURED",))
    if tuple(thresholds.keys()) != CANONICAL_LAYERS:
        return FilterResult(Decision.REJECT, ("INVALID_THRESHOLD_LAYER_SET",))
    for layer in CANONICAL_LAYERS:
        threshold = thresholds[layer]
        cost = candidate.layer_costs.get(layer)
        if cost is None or not _finite(threshold) or not _finite(cost) or threshold < 0 or cost < 0:
            return FilterResult(Decision.REJECT, ("INVALID_ELEGANCE_THRESHOLD",))
        if cost > threshold:
            return FilterResult(Decision.REJECT, (f"LAYER_THRESHOLD_EXCEEDED:{layer}",))
    return FilterResult(Decision.PASS)
