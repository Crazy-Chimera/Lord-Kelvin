import pytest

from the_i import (
    CANONICAL_LAYERS, MetricInputs, PathCandidate, Provenance,
)
from the_i.evolution import m_operator

P = (Provenance("fixture", "PROPOSAL"),)


def make_candidate(states=("A", "B", "C")):
    return PathCandidate(
        candidate_id="parent-1",
        start_state="A",
        end_state="C",
        states=states,
        metric_ref="fixture-v1",
        layer_costs={layer: 1.0 for layer in CANONICAL_LAYERS},
        model_version="0.3.2",
        provenance=P,
    )


def provider(states):
    # Test fixture only: illustrative metrics, not THE I's actual geometry.
    return MetricInputs(
        path_length=float(len(states) - 1),
        depth=1.0,
        layer_costs={layer: 1.0 for layer in CANONICAL_LAYERS},
        metric_version="fixture-v1",
    )


def thresholds():
    return {layer: 2.0 for layer in CANONICAL_LAYERS}


def test_m_operator_shortcuts_and_retains_parent_elitistically():
    parent = make_candidate()
    graph = {"A": ("B", "C"), "B": ("C",), "C": ()}
    result = m_operator(
        [parent], graph, provider, generation=1,
        expected_start="A", expected_end="C",
        elegance_thresholds=thresholds(),
    )

    assert result.best is not None
    assert result.best.candidate.states == ("A", "C")
    assert result.best.objective.objective == pytest.approx(1.0)
    assert any(item.candidate.candidate_id == parent.candidate_id for item in result.survivors)
    child = result.best.candidate
    assert child.start_state == "A" and child.end_state == "C"
    assert child.parent_ids == (parent.candidate_id,)
    assert child.provenance[-1].kind == "PROPOSAL"


def test_m_operator_requires_graph_valid_parent():
    parent = make_candidate()
    result = m_operator(
        [parent], {"A": ("B",), "B": (), "C": ()}, provider,
        generation=1, expected_start="A", expected_end="C",
        elegance_thresholds=thresholds(),
    )
    assert not result.survivors
    assert result.rejected[0].reason_codes == ("PARENT_PATH_NOT_IN_GRAPH",)


def test_m_operator_records_metric_recalculation_failure():
    parent = make_candidate()
    graph = {"A": ("B", "C"), "B": ("C",), "C": ()}

    def bad_provider(states):
        raise ValueError("METRIC_UNDEFINED")

    result = m_operator(
        [parent], graph, bad_provider, generation=2,
        expected_start="A", expected_end="C",
        elegance_thresholds=thresholds(),
    )
    assert not result.survivors
    assert any("METRIC_UNDEFINED" in r.reason_codes for r in result.rejected)


def test_m_operator_candidate_limit_is_respected():
    parent = make_candidate()
    graph = {
        "A": ("B", "X", "C"),
        "B": ("C",),
        "X": ("C",),
        "C": (),
    }
    result = m_operator(
        [parent], graph, provider, generation=3,
        expected_start="A", expected_end="C",
        elegance_thresholds=thresholds(), max_candidates=1,
    )
    child_count = sum(item.candidate.parent_ids == (parent.candidate_id,) for item in result.survivors) - 1
    assert child_count <= 1


def test_m_operator_rejects_bad_generation_and_limit():
    with pytest.raises(ValueError, match="GENERATION_MUST_BE_POSITIVE"):
        m_operator([], {}, provider, generation=0, expected_start="A", expected_end="C", elegance_thresholds=thresholds())
    with pytest.raises(ValueError, match="MAX_CANDIDATES_MUST_BE_POSITIVE"):
        m_operator([], {}, provider, generation=1, expected_start="A", expected_end="C", elegance_thresholds=thresholds(), max_candidates=0)
