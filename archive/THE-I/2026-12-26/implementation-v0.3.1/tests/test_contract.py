import pytest
from the_i import (
    CANONICAL_LAYERS, Decision, I2Registry, MetricInputs, PathCandidate,
    Provenance, evaluate_objective, fhat, khat, make_i2_record, register_i2,
)

P = (Provenance("THE_I_TECHNICAL_CONTRACT_v0.3.0.md", "PROPOSAL"),)

def candidate(cost=1.0):
    return PathCandidate(
        candidate_id="c-1", start_state="A", end_state="B", states=("A", "B"),
        metric_ref="metric-v1", layer_costs={k: cost for k in CANONICAL_LAYERS},
        model_version="0.3.1", provenance=P,
    )

def metrics(cost=1.0, depth=2.0, length=4.0):
    return MetricInputs(length, depth, {k: cost for k in CANONICAL_LAYERS}, "metric-v1")

def test_canonical_layer_order_and_objective():
    result = evaluate_objective(metrics())
    assert result.total_cost == pytest.approx(1.0)
    assert result.objective == pytest.approx(2.0)
    assert len(result.layer_costs) == 11

def test_zero_layer_cost_is_preserved_and_reported():
    values = {k: 1.0 for k in CANONICAL_LAYERS}
    values["Φ"] = 0.0
    result = evaluate_objective(MetricInputs(2.0, 1.0, values, "m1"))
    assert result.total_cost == 0.0
    assert any("ZERO_LAYER_COST_PRESENT" in x for x in result.diagnostics)

def test_missing_or_reordered_layers_rejected():
    values = {k: 1.0 for k in CANONICAL_LAYERS}
    values.pop("Ρ")
    with pytest.raises(ValueError, match="MISSING_LAYER"):
        evaluate_objective(MetricInputs(1.0, 1.0, values, "m1"))
    reordered = dict(reversed(list({k: 1.0 for k in CANONICAL_LAYERS}.items())))
    with pytest.raises(ValueError, match="INVALID_LAYER_ORDER"):
        evaluate_objective(MetricInputs(1.0, 1.0, reordered, "m1"))

def test_invalid_depth_and_negative_layer_cost_rejected():
    with pytest.raises(ValueError, match="D_NON_POSITIVE"):
        evaluate_objective(metrics(depth=0))
    values = {k: 1.0 for k in CANONICAL_LAYERS}
    values["Ω"] = -0.1
    with pytest.raises(ValueError, match="NEGATIVE_LAYER_COST"):
        evaluate_objective(MetricInputs(1.0, 1.0, values, "m1"))

def test_non_finite_rejected():
    with pytest.raises(ValueError, match="NON_FINITE_VALUE"):
        evaluate_objective(metrics(cost=float("nan")))

def test_khat_endpoint_and_provenance_contract():
    assert khat(candidate(), "A", "B").decision is Decision.PASS
    assert "ENDPOINT_MISMATCH" in khat(candidate(), "X", "B").reason_codes

def test_fhat_requires_explicit_thresholds():
    assert fhat(candidate()).reason_codes == ("ELEGANCE_THRESHOLDS_NOT_CONFIGURED",)
    limits = {k: 1.0 for k in CANONICAL_LAYERS}
    assert fhat(candidate(), limits).decision is Decision.PASS
    limits["Σ"] = 0.5
    assert fhat(candidate(), limits).decision is Decision.REJECT

def test_i2_strict_threshold_and_registry():
    c = candidate()
    result = evaluate_objective(metrics())  # J=2
    with pytest.raises(ValueError, match="OBJECTIVE_THRESHOLD_NOT_MET"):
        make_i2_record(c, result, 2.0)
    record = make_i2_record(c, result, 2.1)
    registry = I2Registry()
    register_i2(registry, record)
    assert len(registry.records) == 1
    assert registry.records[0].candidate_id == "c-1"

def test_epsilon_must_be_explicit():
    with pytest.raises(ValueError, match="EPSILON_NOT_CONFIGURED"):
        make_i2_record(candidate(), evaluate_objective(metrics()), None)

def test_khat_checks_serialized_path_endpoints_and_negative_costs():
    c = candidate()
    bad_path = PathCandidate(
        candidate_id=c.candidate_id, start_state=c.start_state, end_state=c.end_state,
        states=("X", "B"), metric_ref=c.metric_ref, layer_costs=c.layer_costs,
        model_version=c.model_version, provenance=c.provenance,
    )
    assert "ENDPOINT_MISMATCH" in khat(bad_path, "A", "B").reason_codes
    negative = {k: 1.0 for k in CANONICAL_LAYERS}
    negative["Ρ"] = -1.0
    bad_cost = PathCandidate(
        candidate_id=c.candidate_id, start_state=c.start_state, end_state=c.end_state,
        states=c.states, metric_ref=c.metric_ref, layer_costs=negative,
        model_version=c.model_version, provenance=c.provenance,
    )
    assert "NEGATIVE_LAYER_COST" in khat(bad_cost, "A", "B").reason_codes
