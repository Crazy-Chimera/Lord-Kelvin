import pytest
from the_i import CANONICAL_LAYERS, MetricInputs, PathCandidate, Provenance
from the_i.metric_provider import LayerMetricEvidence, MetricEvidence, MetricProviderOutput, path_fingerprint, validate_metric_output
from the_i.evolution import m_operator

def valid_output(states=("A", "B")):
    costs = {layer: 1.0 for layer in CANONICAL_LAYERS}
    evidence = MetricEvidence("fixture-provider", "1.0", "fixture edge count", "edge", "fixture min R", "R-unit",
        {layer: LayerMetricEvidence(1.0, "fixture sum", "cost-unit", ("fixture",), "illustrative") for layer in CANONICAL_LAYERS},
        path_fingerprint(states), ("fixture",))
    return MetricProviderOutput(MetricInputs(1.0, 1.0, costs, "fixture-v1"), evidence)

def test_valid_report():
    assert validate_metric_output(valid_output(), ("A", "B")) == ()

def test_fingerprint_mismatch():
    assert "METRIC_INPUT_FINGERPRINT_MISMATCH" in validate_metric_output(valid_output(), ("A", "C"))

def test_missing_layer_evidence():
    o = valid_output()
    e = MetricEvidence(**{**o.evidence.__dict__, "layer_evidence": {"Φ": o.evidence.layer_evidence["Φ"]}})
    assert "METRIC_LAYER_EVIDENCE_INCOMPLETE" in validate_metric_output(MetricProviderOutput(o.metrics, e), ("A", "B"))

def test_method_and_units_required():
    o = valid_output()
    e = MetricEvidence(**{**o.evidence.__dict__, "path_length_units": ""})
    assert "METRIC_METHOD_OR_UNITS_MISSING" in validate_metric_output(MetricProviderOutput(o.metrics, e), ("A", "B"))

def test_layer_value_evidence_must_match():
    o = valid_output()
    costs = dict(o.metrics.layer_costs); costs["Ω"] = 2.0
    m = MetricInputs(1.0, 1.0, costs, "fixture-v1")
    assert "LAYER_VALUE_EVIDENCE_MISMATCH:Ω" in validate_metric_output(MetricProviderOutput(m, o.evidence), ("A", "B"))

def test_depth_must_be_positive():
    o = valid_output()
    m = MetricInputs(1.0, 0.0, o.metrics.layer_costs, "fixture-v1")
    assert "D_NON_POSITIVE_OR_INVALID" in validate_metric_output(MetricProviderOutput(m, o.evidence), ("A", "B"))

def test_m_operator_accepts_audited_provider():
    o = valid_output()
    c = PathCandidate("audited", "A", "B", ("A", "B"), "fixture-v1", dict(o.metrics.layer_costs), "0.3.3", (Provenance("fixture", "PROPOSAL"),))
    r = m_operator([c], {"A": ("B",), "B": ()}, lambda states: o, generation=1, expected_start="A", expected_end="B", elegance_thresholds={x: 2.0 for x in CANONICAL_LAYERS})
    assert r.best is not None and r.best.objective.objective == pytest.approx(1.0)

def test_m_operator_rejects_stale_metrics():
    o = valid_output(("A", "C"))
    c = PathCandidate("stale", "A", "B", ("A", "B"), "fixture-v1", dict(o.metrics.layer_costs), "0.3.3", (Provenance("fixture", "PROPOSAL"),))
    r = m_operator([c], {"A": ("B",), "B": ()}, lambda states: o, generation=1, expected_start="A", expected_end="B", elegance_thresholds={x: 2.0 for x in CANONICAL_LAYERS})
    assert r.best is None
    assert any("METRIC_INPUT_FINGERPRINT_MISMATCH" in x.reason_codes for x in r.rejected)
