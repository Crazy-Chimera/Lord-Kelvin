"""Proposed discrete evolutionary operator M for THE I.

This is an engineering proposal, not a recovered definition from the original
THE I prompt. It operates on a caller-supplied directed state graph and requires
an external metric provider to recalculate every candidate path.
"""
from __future__ import annotations

import hashlib
from dataclasses import dataclass, replace
from typing import Callable, Mapping, Sequence

from .model import MetricInputs, ObjectiveResult, PathCandidate, Provenance
from .metric_provider import MetricProviderOutput, validate_metric_output
from .validation import evaluate_objective, fhat, khat


MetricProvider = Callable[[tuple[str, ...]], MetricInputs | MetricProviderOutput]
StateGraph = Mapping[str, Sequence[str]]


@dataclass(frozen=True)
class ScoredCandidate:
    candidate: PathCandidate
    objective: ObjectiveResult


@dataclass(frozen=True)
class RejectedCandidate:
    candidate_id: str
    parent_id: str | None
    reason_codes: tuple[str, ...]


@dataclass(frozen=True)
class EvolutionResult:
    generation: int
    survivors: tuple[ScoredCandidate, ...]
    rejected: tuple[RejectedCandidate, ...]
    best: ScoredCandidate | None


def _graph_path_is_valid(states: tuple[str, ...], graph: StateGraph) -> bool:
    return len(states) >= 2 and all(
        right in graph.get(left, ()) for left, right in zip(states, states[1:])
    )


def _candidate_id(parent_id: str, generation: int, states: tuple[str, ...]) -> str:
    payload = "\0".join((parent_id, str(generation), *states)).encode("utf-8")
    digest = hashlib.sha256(payload).hexdigest()[:16]
    return f"m{generation}-{digest}"


def _mutated_paths(states: tuple[str, ...], graph: StateGraph):
    """Yield deterministic one-edit shortcut and substitution paths."""
    seen: set[tuple[str, ...]] = set()

    # Shortcut: remove an interior state only when its neighbors are connected.
    for index in range(1, len(states) - 1):
        if states[index + 1] in graph.get(states[index - 1], ()):
            proposal = states[:index] + states[index + 1:]
            if proposal not in seen and _graph_path_is_valid(proposal, graph):
                seen.add(proposal)
                yield proposal

    # Substitution: replace an interior state by a graph-neighbor bridging
    # both adjacent states. Sorting makes output deterministic.
    for index in range(1, len(states) - 1):
        previous_state, next_state = states[index - 1], states[index + 1]
        replacements = sorted(set(graph.get(previous_state, ())))
        for replacement in replacements:
            if replacement in (states[index], next_state):
                continue
            if next_state not in graph.get(replacement, ()):
                continue
            proposal = states[:index] + (replacement,) + states[index + 1:]
            if proposal not in seen and _graph_path_is_valid(proposal, graph):
                seen.add(proposal)
                yield proposal


def _score_candidate(
    candidate: PathCandidate,
    metric_provider: MetricProvider,
    expected_start: str,
    expected_end: str,
    elegance_thresholds: Mapping[str, float],
) -> tuple[ScoredCandidate | None, tuple[str, ...]]:
    try:
        supplied = metric_provider(candidate.states)
        if isinstance(supplied, MetricProviderOutput):
            evidence_errors = validate_metric_output(supplied, candidate.states)
            if evidence_errors:
                return None, evidence_errors
            metrics = supplied.metrics
        elif isinstance(supplied, MetricInputs):
            # Legacy compatibility: these values carry no v0.3.3 audit envelope.
            metrics = supplied
        else:
            return None, ("METRIC_PROVIDER_RETURN_TYPE_INVALID",)
        objective = evaluate_objective(metrics)
    except (TypeError, ValueError, OverflowError) as exc:
        reason = str(exc) or "METRIC_RECALCULATION_FAILED"
        return None, (reason,)

    # Metrics are always recalculated from the proposed path; old costs are not
    # copied forward. The provider owns the actual geometry and path integrals.
    refreshed = replace(
        candidate,
        metric_ref=metrics.metric_version,
        layer_costs=dict(metrics.layer_costs),
    )
    admissibility = khat(refreshed, expected_start, expected_end)
    if admissibility.decision.value != "PASS":
        return None, admissibility.reason_codes
    elegance = fhat(refreshed, elegance_thresholds)
    if elegance.decision.value != "PASS":
        return None, elegance.reason_codes
    return ScoredCandidate(refreshed, objective), ()


def m_operator(
    population: Sequence[PathCandidate],
    graph: StateGraph,
    metric_provider: MetricProvider,
    *,
    generation: int,
    expected_start: str,
    expected_end: str,
    elegance_thresholds: Mapping[str, float],
    max_candidates: int = 100,
) -> EvolutionResult:
    """Run one deterministic M generation and return its scored survivors.

    M applies graph-valid one-state shortcuts and substitutions. Endpoints are
    invariant. Every changed path is re-evaluated by metric_provider; no path
    metric is estimated or inherited. The lowest product J_I among retained
    parents and valid children is selected as best. Ties use candidate_id.

    The graph, mutation neighborhood, and thresholded F-hat are PROPOSALS.
    This function does not establish mathematical convergence.
    """
    if generation < 1:
        raise ValueError("GENERATION_MUST_BE_POSITIVE")
    if max_candidates < 1:
        raise ValueError("MAX_CANDIDATES_MUST_BE_POSITIVE")
    if not population:
        return EvolutionResult(generation, (), (), None)

    survivors: list[ScoredCandidate] = []
    rejected: list[RejectedCandidate] = []
    seen_paths: set[tuple[str, ...]] = set()
    generated = 0

    for parent in population:
        if parent.start_state != expected_start or parent.end_state != expected_end:
            rejected.append(RejectedCandidate(parent.candidate_id, None, ("ENDPOINT_MISMATCH",)))
            continue
        if not _graph_path_is_valid(parent.states, graph):
            rejected.append(RejectedCandidate(parent.candidate_id, None, ("PARENT_PATH_NOT_IN_GRAPH",)))
            continue

        # Retain and rescore parents (elitist pool); M must not discard the
        # current best merely because every mutation is worse.
        parent_scored, parent_reasons = _score_candidate(
            parent, metric_provider, expected_start, expected_end,
            elegance_thresholds,
        )
        if parent_scored is None:
            rejected.append(RejectedCandidate(parent.candidate_id, None, parent_reasons))
        else:
            survivors.append(parent_scored)

        for states in _mutated_paths(parent.states, graph):
            if generated >= max_candidates:
                break
            if states in seen_paths:
                continue
            seen_paths.add(states)
            generated += 1
            new_id = _candidate_id(parent.candidate_id, generation, states)
            child = PathCandidate(
                candidate_id=new_id,
                start_state=parent.start_state,
                end_state=parent.end_state,
                states=states,
                metric_ref=parent.metric_ref,
                layer_costs=parent.layer_costs,
                model_version=parent.model_version,
                provenance=parent.provenance + (
                    Provenance(
                        "THE I v0.3.2 M operator", "PROPOSAL",
                        f"generation={generation}; parent={parent.candidate_id}",
                    ),
                ),
                parent_ids=(parent.candidate_id,),
            )
            scored, reasons = _score_candidate(
                child, metric_provider, expected_start, expected_end,
                elegance_thresholds,
            )
            if scored is None:
                rejected.append(RejectedCandidate(new_id, parent.candidate_id, reasons))
            else:
                survivors.append(scored)
        if generated >= max_candidates:
            break

    survivors.sort(key=lambda item: (item.objective.objective, item.candidate.candidate_id))
    best = survivors[0] if survivors else None
    return EvolutionResult(generation, tuple(survivors), tuple(rejected), best)
