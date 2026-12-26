import math
import unittest

from the_i.layer_admissibility import (
    EquationStatus,
    LayerRecord,
    MeasurementContract,
    ProvenanceStatus,
    validate_numeric_admissibility,
    validate_registry,
)


def record(**overrides):
    data = dict(
        layer_id="PHI",
        source_glyph="Φ",
        source_document="Phi.pdf",
        source_pages=("2-4",),
        semantic_role="relational structure",
        provenance_status=ProvenanceStatus.PRIMARY_PDF,
        source_equation="Φ(x) = ...",
        equation_status=EquationStatus.SOURCE_RECORDED,
    )
    data.update(overrides)
    return LayerRecord(**data)


def complete_measurement(**overrides):
    data = dict(
        quantity_identity="layer.PHI.field",
        domain="finite real values in [0, 1]",
        unit="dimensionless",
        normalization="source-defined [0,1] range",
        acquisition_method="documented reproducible protocol",
        calibration="documented reference calibration",
        uncertainty_model="reported measurement uncertainty",
        support="fixed spatial region and temporal window",
        missingness_policy="missing observations block evaluation",
        provenance="primary source and acquisition record",
        observed_value=0.5,
        allowed_min=0.0,
        allowed_max=1.0,
    )
    data.update(overrides)
    return MeasurementContract(**data)


class LayerAdmissibilityTests(unittest.TestCase):
    def test_valid_semantic_record_passes_registry_without_measurement(self):
        self.assertTrue(validate_registry(record()).passed)

    def test_missing_source_locator_fails_registry(self):
        result = validate_registry(record(source_pages=()))
        self.assertIn("SOURCE_LOCATOR_MISSING", result.reason_codes)

    def test_unknown_dependency_fails_registry(self):
        result = validate_registry(record(dependencies=("UNKNOWN",)))
        self.assertIn("DEPENDENCY_ID_UNKNOWN", result.reason_codes)

    def test_unresolved_typography_blocks_numeric_gate(self):
        r = record(equation_status=EquationStatus.TYPOGRAPHY_UNRESOLVED, measurement=complete_measurement())
        self.assertIn("EQUATION_TYPOGRAPHY_UNRESOLVED", validate_numeric_admissibility(r).reason_codes)

    def test_conflicting_equations_block_numeric_gate(self):
        r = record(equation_status=EquationStatus.CONFLICTED, measurement=complete_measurement())
        self.assertIn("SOURCE_EQUATIONS_CONFLICT", validate_numeric_admissibility(r).reason_codes)

    def test_invalid_registry_also_blocks_numeric_gate(self):
        r = record(source_pages=(), measurement=complete_measurement())
        self.assertIn("REGISTRY_INVALID", validate_numeric_admissibility(r).reason_codes)

    def test_missing_calibration_blocks_numeric_gate(self):
        r = record(measurement=complete_measurement(calibration=None))
        self.assertIn("CALIBRATION_MISSING", validate_numeric_admissibility(r).reason_codes)

    def test_complete_contract_passes_numeric_gate(self):
        result = validate_numeric_admissibility(record(measurement=complete_measurement()))
        self.assertTrue(result.passed, result.reason_codes)

    def test_nonfinite_value_is_rejected(self):
        r = record(measurement=complete_measurement(observed_value=math.inf))
        self.assertIn("NONFINITE_VALUE", validate_numeric_admissibility(r).reason_codes)

    def test_value_outside_declared_domain_is_rejected(self):
        r = record(measurement=complete_measurement(observed_value=1.5))
        self.assertIn("DOMAIN_VIOLATION", validate_numeric_admissibility(r).reason_codes)

    def test_inadmissible_dependency_blocks_numeric_gate(self):
        r = record(dependencies=("OMEGA",), measurement=complete_measurement())
        result = validate_numeric_admissibility(r, admissible_dependencies=())
        self.assertIn("DEPENDENCY_NOT_ADMISSIBLE", result.reason_codes)

    def test_deterministic_exception_is_explicit(self):
        r = record(measurement=complete_measurement(uncertainty_model=None))
        self.assertIn("UNCERTAINTY_MODEL_MISSING", validate_numeric_admissibility(r).reason_codes)
        self.assertTrue(validate_numeric_admissibility(r, deterministic_uncertainty_exception=True).passed)

    def test_multiple_failures_are_reported_together(self):
        r = record(equation_status=EquationStatus.CONFLICTED, measurement=MeasurementContract())
        reasons = set(validate_numeric_admissibility(r).reason_codes)
        self.assertIn("SOURCE_EQUATIONS_CONFLICT", reasons)
        self.assertIn("UNIT_UNDECLARED", reasons)
        self.assertIn("CALIBRATION_MISSING", reasons)
        self.assertGreater(len(reasons), 5)


if __name__ == "__main__":
    unittest.main()
