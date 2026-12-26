import pytest
from the_i import CANONICAL_LAYERS
from the_i.raw_fields import LayerIntegralIncrement, RawEdgeRecord, RawFieldObservation, RawStateRecord, build_metric_output, validate_state_record
from the_i.metric_provider import validate_metric_output

def state(sid, r=2, phi=0.5):
    return RawStateRecord(sid, r, {
        "Φ": RawFieldObservation("Φ", phi, "source observation", "dimensionless", ("phi-doc",)),
        "C": RawFieldObservation("C", 2.0, "source observation", "compute-unit", ("complexity-doc",)),
        "K": RawFieldObservation("K", 0.8, "source observation", "consistency-scale", ("consistency-doc",)),
    })

def edge(a, b, ds=1.0, contribution=0.1):
    return RawEdgeRecord(a, b, ds, "fixture edge length", "length-unit", {
        layer: LayerIntegralIncrement(contribution, "fixture integrated contribution", "cost-unit", ("fixture",))
        for layer in CANONICAL_LAYERS
    })

def test_raw_adapter_aggregates_discrete_path_and_audits():
    states = ("A", "B", "C")
    output = build_metric_output(states, {s: state(s, r=i+2) for i,s in enumerate(states)},
        {("A","B"):edge("A","B"), ("B","C"):edge("B","C")},
        provider_id="test", provider_version="1", metric_version="fixture")
    assert output.metrics.path_length == pytest.approx(2.0)
    assert output.metrics.depth == 2.0
    assert output.metrics.layer_costs["Φ"] == pytest.approx(0.2)
    assert validate_metric_output(output, states) == ()

def test_phi_range_is_checked_from_source_definition():
    assert "PHI_OUT_OF_SOURCE_RANGE" in validate_state_record(state("A", phi=1.1)).errors

def test_negative_complexity_and_nonpositive_consistency_rejected():
    bad = RawStateRecord("A", 1, {
        "C": RawFieldObservation("C", -1, "m", "u"),
        "K": RawFieldObservation("K", 0, "m", "u"),
    })
    errors = validate_state_record(bad).errors
    assert "COMPLEXITY_C_NEGATIVE" in errors
    assert "CONSISTENCY_K_NON_POSITIVE" in errors

def test_missing_state_or_edge_is_not_imputed():
    with pytest.raises(ValueError, match="STATE_RECORD_MISSING"):
        build_metric_output(("A","B"), {"A":state("A")}, {}, provider_id="p", provider_version="1", metric_version="m")
    with pytest.raises(ValueError, match="EDGE_RECORD_MISSING"):
        build_metric_output(("A","B"), {"A":state("A"),"B":state("B")}, {}, provider_id="p", provider_version="1", metric_version="m")

def test_mixed_units_are_rejected():
    e1, e2 = edge("A","B"), edge("B","C")
    e2 = RawEdgeRecord("B","C",1.0,"other method","different-unit",e2.layer_integrals)
    with pytest.raises(ValueError, match="PATH_LENGTH_UNIT_MISMATCH"):
        build_metric_output(("A","B","C"), {s:state(s) for s in ("A","B","C")},
            {("A","B"):e1,("B","C"):e2}, provider_id="p", provider_version="1", metric_version="m")

def test_layer_unit_mismatch_rejected():
    e1, e2 = edge("A","B"), edge("B","C")
    increments = dict(e2.layer_integrals)
    increments["Ω"] = LayerIntegralIncrement(0.1, "m", "other-unit")
    e2 = RawEdgeRecord("B","C",1.0,"m","length-unit",increments)
    with pytest.raises(ValueError, match="LAYER_UNIT_MISMATCH:Ω"):
        build_metric_output(("A","B","C"), {"A":state("A"),"B":state("B"),"C":state("C")},
            {("A","B"):e1,("B","C"):e2}, provider_id="p", provider_version="1", metric_version="m")

def test_exact_eleven_layer_values_required():
    e = edge("A","B")
    increments = dict(e.layer_integrals); increments.pop("Ρ")
    e = RawEdgeRecord("A","B",1.0,"m","length-unit",increments)
    with pytest.raises(ValueError, match="EDGE_LAYER_INTEGRALS_INCOMPLETE"):
        build_metric_output(("A","B"), {"A":state("A"),"B":state("B")}, {("A","B"):e},
            provider_id="p", provider_version="1", metric_version="m")
