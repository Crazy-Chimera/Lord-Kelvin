import pytest
from the_i.recursive_depth import (
    DepthBasis, RecursiveDepthObservation, RecursiveDepthGrowth,
    depth_from_ratio, validate_depth_observation, depth_growth_rate, path_depth
)
def test_theta_ratio_formula():
    assert depth_from_ratio(DepthBasis.THETA_RATIO,8,2,"Theta p.13").value == 2
def test_sigma_and_rho_remain_separate_bases():
    a=depth_from_ratio(DepthBasis.SIGMA_RATIO,8,2)
    b=depth_from_ratio(DepthBasis.RHO_RATIO,8,2)
    assert a.basis != b.basis
def test_ratio_mismatch_rejected():
    o=RecursiveDepthObservation(3,DepthBasis.THETA_RATIO,8,2)
    assert "R_VALUE_DOES_NOT_MATCH_LOG2_RATIO" in validate_depth_observation(o)
def test_zero_background_rejected():
    with pytest.raises(ValueError): depth_from_ratio(DepthBasis.RHO_RATIO,1,0)
def test_external_value_supported():
    o=RecursiveDepthObservation(2.5,DepthBasis.EXTERNAL,source_ref="provider:v1")
    assert validate_depth_observation(o) == ()
def test_source_growth_law():
    assert depth_growth_rate(RecursiveDepthGrowth(.5,2,2,6)) == 4
def test_path_depth_minimum_same_basis():
    xs=[depth_from_ratio(DepthBasis.THETA_RATIO,2,1),depth_from_ratio(DepthBasis.THETA_RATIO,8,1)]
    assert path_depth(xs) == 1
def test_mixed_bases_rejected():
    xs=[depth_from_ratio(DepthBasis.THETA_RATIO,2,1),depth_from_ratio(DepthBasis.SIGMA_RATIO,8,1)]
    with pytest.raises(ValueError,match="MIXED_RECURSIVE_DEPTH_BASES"): path_depth(xs)
def test_empty_path_rejected():
    with pytest.raises(ValueError): path_depth([])
def test_growth_max_below_current_rejected():
    with pytest.raises(ValueError): depth_growth_rate(RecursiveDepthGrowth(1,1,4,3))
