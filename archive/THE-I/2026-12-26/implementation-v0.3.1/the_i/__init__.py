"""THE I v0.3.5 — conservative implementation skeleton."""
from .acceptance import make_i2_record, register_i2
from .model import (
    CANONICAL_LAYERS, Decision, Evaluation, FilterResult, I2Record,
    I2Registry, MetricInputs, ObjectiveResult, PathCandidate, Provenance,
)
from .validation import evaluate_objective, fhat, khat, validate_candidate
from .evolution import EvolutionResult, RejectedCandidate, ScoredCandidate, m_operator
from .metric_provider import (
    LayerMetricEvidence, MetricEvidence, MetricProvider, MetricProviderOutput,
    path_fingerprint, validate_metric_output, unwrap_metric_output,
)
from .raw_fields import (
    RawFieldObservation, RawStateRecord, LayerIntegralIncrement, RawEdgeRecord,
    RawFieldValidation, validate_state_record, build_metric_output,
)
from .phi_space import (
    LayerSpec, LAYER_SPECS, PhiSpaceState, PhiTransition,
    validate_phi_state, make_transition, layer_catalog,
)

__all__ = [
    "CANONICAL_LAYERS", "Decision", "Evaluation", "FilterResult", "I2Record",
    "I2Registry", "MetricInputs", "ObjectiveResult", "PathCandidate", "Provenance",
    "evaluate_objective", "fhat", "khat", "validate_candidate",
    "make_i2_record", "register_i2",
    "EvolutionResult", "RejectedCandidate", "ScoredCandidate", "m_operator",
    "LayerMetricEvidence", "MetricEvidence", "MetricProvider", "MetricProviderOutput",
    "path_fingerprint", "validate_metric_output", "unwrap_metric_output",
    "RawFieldObservation", "RawStateRecord", "LayerIntegralIncrement",
    "RawEdgeRecord", "RawFieldValidation", "validate_state_record", "build_metric_output",
    "LayerSpec", "LAYER_SPECS", "PhiSpaceState", "PhiTransition",
    "validate_phi_state", "make_transition", "layer_catalog",
]
