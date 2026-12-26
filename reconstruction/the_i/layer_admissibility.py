"""Two-stage layer input admissibility validator for THE I v0.3.12.

This is a clean-room proposed validator, not recovered v0.3.7 code.
It validates record metadata and readiness declarations; it does not calculate
or infer any of the eleven theory-layer values.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
import math
from typing import Iterable, Optional, Tuple


class LayerId(str, Enum):
    PHI = "PHI"
    OMEGA = "OMEGA"
    OMEGA2 = "OMEGA2"
    PHI_OMEGA2 = "PHI_OMEGA2"
    GAMMA = "GAMMA"
    PI = "PI"
    PSI = "PSI"
    THETA = "THETA"
    RHO = "RHO"
    SIGMA = "SIGMA"
    IOTA = "IOTA"


class ProvenanceStatus(str, Enum):
    PRIMARY_PDF = "PRIMARY_PDF"
    PROJECT_CHAT_SNAPSHOT = "PROJECT_CHAT_SNAPSHOT"
    SECONDARY_SUMMARY = "SECONDARY_SUMMARY"
    PROPOSAL = "PROPOSAL"


class EquationStatus(str, Enum):
    SOURCE_RECORDED = "SOURCE_RECORDED"
    TYPOGRAPHY_UNRESOLVED = "TYPOGRAPHY_UNRESOLVED"
    CONFLICTED = "CONFLICTED"
    PARTIALLY_SPECIFIED = "PARTIALLY_SPECIFIED"
    PROPOSAL = "PROPOSAL"


@dataclass(frozen=True)
class MeasurementContract:
    quantity_identity: Optional[str] = None
    domain: Optional[str] = None
    unit: Optional[str] = None
    normalization: Optional[str] = None
    acquisition_method: Optional[str] = None
    calibration: Optional[str] = None
    uncertainty_model: Optional[str] = None
    support: Optional[str] = None
    missingness_policy: Optional[str] = None
    provenance: Optional[str] = None
    observed_value: Optional[float] = None
    allowed_min: Optional[float] = None
    allowed_max: Optional[float] = None


@dataclass(frozen=True)
class LayerRecord:
    layer_id: str
    source_glyph: str
    source_document: str
    source_pages: Tuple[str, ...]
    semantic_role: str
    provenance_status: ProvenanceStatus
    source_equation: Optional[str]
    equation_status: EquationStatus
    dependencies: Tuple[str, ...] = ()
    measurement: MeasurementContract = field(default_factory=MeasurementContract)


@dataclass(frozen=True)
class GateResult:
    passed: bool
    status: str
    reason_codes: Tuple[str, ...]


def validate_registry(record: LayerRecord, registered_ids: Iterable[str] = tuple(x.value for x in LayerId)) -> GateResult:
    """Validate provenance-bearing registry metadata without requiring metrics."""
    known = set(registered_ids)
    reasons = []
    if record.layer_id not in known:
        reasons.append("LAYER_ID_UNKNOWN")
    if not record.source_glyph:
        reasons.append("SOURCE_GLYPH_MISSING")
    if not record.source_document:
        reasons.append("SOURCE_LOCATOR_MISSING")
    if not record.source_pages or any(not p for p in record.source_pages):
        reasons.append("SOURCE_LOCATOR_MISSING")
    if not record.semantic_role:
        reasons.append("SEMANTIC_ROLE_MISSING")
    if not isinstance(record.provenance_status, ProvenanceStatus):
        reasons.append("PROVENANCE_STATUS_INVALID")
    if record.source_equation is None or not record.source_equation.strip():
        reasons.append("SOURCE_EQUATION_UNRECORDED")
    for dependency in record.dependencies:
        if dependency not in known:
            reasons.append("DEPENDENCY_ID_UNKNOWN")
    # Conflicted or unresolved equations remain valid registry evidence.
    # Gate 2 blocks numerical use; Gate 1 never repairs source material.
    unique = tuple(sorted(set(reasons)))
    return GateResult(not unique, "PASS" if not unique else "INVALID", unique)


def validate_numeric_admissibility(
    record: LayerRecord,
    admissible_dependencies: Iterable[str] = (),
    deterministic_uncertainty_exception: bool = False,
) -> GateResult:
    """Check readiness declarations; never derive or transform layer values."""
    reasons = []
    registry = validate_registry(record)
    if not registry.passed:
        reasons.append("REGISTRY_INVALID")
        reasons.extend(registry.reason_codes)

    measurement = record.measurement
    if record.equation_status is EquationStatus.TYPOGRAPHY_UNRESOLVED:
        reasons.append("EQUATION_TYPOGRAPHY_UNRESOLVED")
    elif record.equation_status is EquationStatus.CONFLICTED:
        reasons.append("SOURCE_EQUATIONS_CONFLICT")
    elif record.equation_status is EquationStatus.PARTIALLY_SPECIFIED:
        reasons.append("SOURCE_EQUATION_UNVERIFIED")
    elif record.equation_status not in (EquationStatus.SOURCE_RECORDED, EquationStatus.PROPOSAL):
        reasons.append("SOURCE_EQUATION_UNVERIFIED")

    if not measurement.quantity_identity:
        reasons.append("VARIABLE_NAMESPACE_AMBIGUOUS")
    if not measurement.domain:
        reasons.append("DOMAIN_UNDECLARED")
    if not measurement.unit:
        reasons.append("UNIT_UNDECLARED")
    if not measurement.normalization:
        reasons.append("NORMALIZATION_MISSING")
    if not measurement.acquisition_method:
        reasons.append("ACQUISITION_METHOD_MISSING")
    if not measurement.calibration:
        reasons.append("CALIBRATION_MISSING")
    if not measurement.uncertainty_model and not deterministic_uncertainty_exception:
        reasons.append("UNCERTAINTY_MODEL_MISSING")
    if not measurement.support:
        reasons.append("SUPPORT_MISMATCH")
    if not measurement.missingness_policy:
        reasons.append("MISSINGNESS_POLICY_MISSING")
    if not measurement.provenance:
        reasons.append("PROVENANCE_MISSING")

    value = measurement.observed_value
    if value is not None and not math.isfinite(float(value)):
        reasons.append("NONFINITE_VALUE")
    elif value is not None:
        if measurement.allowed_min is not None and value < measurement.allowed_min:
            reasons.append("DOMAIN_VIOLATION")
        if measurement.allowed_max is not None and value > measurement.allowed_max:
            reasons.append("DOMAIN_VIOLATION")

    admissible = set(admissible_dependencies)
    if any(dep not in admissible for dep in record.dependencies):
        reasons.append("DEPENDENCY_NOT_ADMISSIBLE")

    unique = tuple(sorted(set(reasons)))
    return GateResult(not unique, "ADMISSIBLE" if not unique else "BLOCKED", unique)
