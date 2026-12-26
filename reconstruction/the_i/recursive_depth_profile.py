"""Provenance-aware recursive-depth profile (clean-room reconstruction).

This module reconstructs the reported THE I v0.3.7 behavior from project
conversation snapshots and source PDFs. It is not the recovered original
v0.3.7 source code and makes no binary/API compatibility claim.
"""
from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
import math
from typing import Iterable, Optional, Sequence, Tuple


RECONSTRUCTION_VERSION = "0.3.7-reconstruction.1"


class DepthBasis(str, Enum):
    """Independent evidence bases; only EXTERNAL is objective-admissible."""

    EXTERNAL = "EXTERNAL"
    THETA = "THETA"
    RHO = "RHO"
    SIGMA = "SIGMA"


@dataclass(frozen=True)
class DepthStateEvidence:
    """One state/basis observation.

    EXTERNAL uses value as an externally supplied R.
    THETA/RHO/SIGMA derive log2(local/background) from their own source field pair.
    """

    state_id: str
    basis: DepthBasis
    source_ref: str
    definition_id: str
    value: Optional[float] = None
    local_value: Optional[float] = None
    background_value: Optional[float] = None


@dataclass(frozen=True)
class DepthIssue:
    code: str
    message: str
    state_id: Optional[str] = None


@dataclass(frozen=True)
class DepthValue:
    state_id: str
    basis: DepthBasis
    value: float
    source_ref: str
    definition_id: str


@dataclass(frozen=True)
class BasisDepthResult:
    basis: DepthBasis
    values: Tuple[DepthValue, ...]
    minimum: Optional[float]
    complete: bool
    missing_state_ids: Tuple[str, ...]
    issues: Tuple[DepthIssue, ...]


@dataclass(frozen=True)
class RecursiveDepthProfile:
    path_state_ids: Tuple[str, ...]
    basis_results: Tuple[BasisDepthResult, ...]
    issues: Tuple[DepthIssue, ...] = ()

    def for_basis(self, basis: DepthBasis) -> BasisDepthResult:
        for result in self.basis_results:
            if result.basis is basis:
                return result
        raise KeyError(f"Unknown depth basis: {basis!r}")


@dataclass(frozen=True)
class ObjectiveDepthResult:
    admissible: bool
    depth: Optional[float]
    issues: Tuple[DepthIssue, ...]


def _finite(value: Optional[float]) -> bool:
    return value is not None and math.isfinite(float(value))


def _derive_value(item: DepthStateEvidence):
    issues = []
    if not item.state_id:
        issues.append(DepthIssue("STATE_ID_MISSING", "state_id must be non-empty"))
    if not item.source_ref:
        issues.append(DepthIssue("SOURCE_REF_MISSING", "source_ref must be non-empty", item.state_id))
    if not item.definition_id:
        issues.append(DepthIssue("DEFINITION_ID_MISSING", "definition_id must be non-empty", item.state_id))

    if item.basis is DepthBasis.EXTERNAL:
        if item.value is None:
            issues.append(DepthIssue("EXTERNAL_R_MISSING", "External R value is required", item.state_id))
            return None, tuple(issues)
        if not _finite(item.value):
            issues.append(DepthIssue("VALUE_NONFINITE", "External R must be finite", item.state_id))
            return None, tuple(issues)
        if item.local_value is not None or item.background_value is not None:
            issues.append(DepthIssue("EXTERNAL_FIELDS_AMBIGUOUS", "External R must use value, not local/background fields", item.state_id))
            return None, tuple(issues)
        return float(item.value), tuple(issues)

    if item.value is not None:
        issues.append(DepthIssue("DERIVED_VALUE_MUST_NOT_BE_SUPPLIED", "THETA/RHO/SIGMA values are derived from local/background", item.state_id))
    if not _finite(item.local_value):
        issues.append(DepthIssue("LOCAL_VALUE_INVALID", "Local field value must be finite", item.state_id))
    elif float(item.local_value) <= 0:
        issues.append(DepthIssue("LOCAL_VALUE_NOT_POSITIVE", "Log-ratio requires local value > 0", item.state_id))
    if not _finite(item.background_value):
        issues.append(DepthIssue("BACKGROUND_VALUE_INVALID", "Background field value must be finite", item.state_id))
    elif float(item.background_value) <= 0:
        issues.append(DepthIssue("BACKGROUND_VALUE_NOT_POSITIVE", "Log-ratio requires background value > 0", item.state_id))
    if issues:
        return None, tuple(issues)
    ratio = float(item.local_value) / float(item.background_value)
    return math.log2(ratio), ()


def build_recursive_depth_profile(
    path_state_ids: Sequence[str],
    evidence: Iterable[DepthStateEvidence],
) -> RecursiveDepthProfile:
    """Build independent per-basis profiles in path order.

    Missing/invalid evidence is never imputed. A basis minimum is exposed only
    when every path state has exactly one valid observation for that basis.
    Extra/duplicate evidence is reported, not silently selected.
    """
    path = tuple(path_state_ids)
    if not path:
        raise ValueError("path_state_ids must contain at least one state")
    if any(not isinstance(s, str) or not s for s in path):
        raise ValueError("path_state_ids must contain non-empty strings")
    if len(set(path)) != len(path):
        raise ValueError("path_state_ids must be unique")

    items = tuple(evidence)
    path_set = set(path)
    global_issues = []
    for item in items:
        if item.state_id not in path_set:
            global_issues.append(DepthIssue("EVIDENCE_STATE_NOT_IN_PATH", "Evidence state is not part of this path", item.state_id))

    results = []
    for basis in DepthBasis:
        by_state = {}
        basis_issues = []
        for item in items:
            if item.basis is not basis or item.state_id not in path_set:
                continue
            by_state.setdefault(item.state_id, []).append(item)

        valid_values = []
        missing = []
        for state_id in path:
            candidates = by_state.get(state_id, [])
            if not candidates:
                missing.append(state_id)
                basis_issues.append(DepthIssue("EVIDENCE_MISSING", f"No {basis.value} evidence for path state", state_id))
                continue
            if len(candidates) != 1:
                basis_issues.append(DepthIssue("EVIDENCE_DUPLICATE", f"Expected one {basis.value} observation; found {len(candidates)}", state_id))
                continue
            item = candidates[0]
            value, item_issues = _derive_value(item)
            basis_issues.extend(item_issues)
            if value is not None and not item_issues:
                valid_values.append(DepthValue(state_id, basis, value, item.source_ref, item.definition_id))

        complete = len(valid_values) == len(path) and not basis_issues
        minimum = min(v.value for v in valid_values) if complete else None
        results.append(BasisDepthResult(
            basis=basis,
            values=tuple(valid_values),
            minimum=minimum,
            complete=complete,
            missing_state_ids=tuple(missing),
            issues=tuple(basis_issues),
        ))

    return RecursiveDepthProfile(path, tuple(results), tuple(global_issues))


def objective_depth(profile: RecursiveDepthProfile) -> ObjectiveDepthResult:
    """Return minimum external R only, if complete and strictly positive.

    THETA, RHO, and SIGMA are never substituted, averaged, or converted into
    the original THE I objective's R input.
    """
    external = profile.for_basis(DepthBasis.EXTERNAL)
    if not external.complete or external.minimum is None:
        return ObjectiveDepthResult(
            False,
            None,
            (DepthIssue("OBJECTIVE_EXTERNAL_R_INCOMPLETE", "Complete external R evidence is required"),) + external.issues,
        )
    if external.minimum <= 0:
        return ObjectiveDepthResult(
            False,
            None,
            (DepthIssue("OBJECTIVE_DEPTH_NOT_POSITIVE", "D must be > 0 before evaluating 1/D"),),
        )
    return ObjectiveDepthResult(True, external.minimum, ())
