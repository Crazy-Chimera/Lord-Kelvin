"""I² acceptance predicate and in-memory registry."""
from __future__ import annotations

import math
from .model import I2Record, I2Registry, ObjectiveResult, PathCandidate


def make_i2_record(
    candidate: PathCandidate,
    objective: ObjectiveResult,
    epsilon_j: float | None,
) -> I2Record:
    if epsilon_j is None:
        raise ValueError("EPSILON_NOT_CONFIGURED")
    if not isinstance(epsilon_j, (int, float)) or not math.isfinite(float(epsilon_j)) or epsilon_j < 0:
        raise ValueError("INVALID_EPSILON")
    # Preserve the source's strict inequality: equality does not pass.
    if not objective.objective < epsilon_j:
        raise ValueError("OBJECTIVE_THRESHOLD_NOT_MET")
    return I2Record(
        candidate_id=candidate.candidate_id,
        start_state=candidate.start_state,
        end_state=candidate.end_state,
        objective=objective,
        epsilon_j=float(epsilon_j),
        model_version=candidate.model_version,
        provenance=candidate.provenance,
    )


def register_i2(registry: I2Registry, record: I2Record) -> None:
    registry.add(record)
