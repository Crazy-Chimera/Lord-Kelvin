import pytest
from the_i.model import CANONICAL_LAYERS
from the_i.phi_space import PhiSpaceState, make_transition, validate_phi_state, layer_catalog

def values():
    return {k: 0.5 for k in CANONICAL_LAYERS}

def test_catalog_order():
    assert tuple(x.symbol for x in layer_catalog()) == CANONICAL_LAYERS

def test_valid_state():
    assert validate_phi_state(PhiSpaceState("s0", values())) == ()

def test_phi_range():
    v=values(); v["Φ"]=1.1
    assert "PHI_OUT_OF_SOURCE_RANGE" in validate_phi_state(PhiSpaceState("s0",v))

def test_missing_layer():
    v=values(); del v["Σ"]
    assert any(x.startswith("LAYER_VALUES_MISSING") for x in validate_phi_state(PhiSpaceState("s0",v)))

def test_nan_rejected():
    v=values(); v["Ω"]=float("nan")
    assert "NON_FINITE_OR_NON_NUMERIC:Ω" in validate_phi_state(PhiSpaceState("s0",v))

def test_transition_only_reports_changed_layers():
    a=PhiSpaceState("a",values()); v=values(); v["Ω"]=0.8; v["Σ"]=0.2
    t=make_transition("t1",a,PhiSpaceState("b",v))
    assert t.changed_layers == ("Ω","Σ")
    assert not hasattr(t,"distance")

def test_invalid_endpoint_rejected():
    a=PhiSpaceState("a",values()); v=values(); v["Φ"]=-0.1
    with pytest.raises(ValueError): make_transition("t1",a,PhiSpaceState("b",v))
