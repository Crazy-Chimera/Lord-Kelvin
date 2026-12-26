import unittest

from the_i.layer_admissibility import validate_numeric_admissibility
from the_i.layer_registry import (
    LAYER_REGISTRY,
    LAYER_REGISTRY_BY_ID,
    validate_layer_registry,
)


class LayerRegistryTests(unittest.TestCase):
    def test_registry_contains_exactly_eleven_unique_layers(self):
        ids = [entry.record.layer_id for entry in LAYER_REGISTRY]
        self.assertEqual(len(ids), 11)
        self.assertEqual(len(set(ids)), 11)
        self.assertEqual(set(ids), {
            "PHI", "OMEGA", "OMEGA2", "PHI_OMEGA2", "GAMMA", "PI",
            "PSI", "THETA", "RHO", "SIGMA", "IOTA",
        })

    def test_every_record_passes_registry_gate(self):
        self.assertEqual(validate_layer_registry(), ())

    def test_every_entry_has_primary_pdf_locator(self):
        for entry in LAYER_REGISTRY:
            with self.subTest(layer=entry.record.layer_id):
                self.assertTrue(entry.record.source_document)
                self.assertTrue(entry.record.source_pages)
                self.assertEqual(entry.record.provenance_status.value, "PRIMARY_PDF")
                self.assertTrue(entry.record.source_equation)

    def test_source_reference_edges_are_registered(self):
        known = set(LAYER_REGISTRY_BY_ID)
        for entry in LAYER_REGISTRY:
            self.assertTrue(set(entry.source_inputs).issubset(known))
            self.assertTrue(set(entry.co_definition_edges).issubset(known))

    def test_no_layer_is_numeric_ready_by_default(self):
        for entry in LAYER_REGISTRY:
            with self.subTest(layer=entry.record.layer_id):
                result = validate_numeric_admissibility(entry.record)
                self.assertFalse(result.passed)
                self.assertEqual(result.status, "BLOCKED")

    def test_rho_co_definition_is_not_encoded_as_directed_dependencies(self):
        rho = LAYER_REGISTRY_BY_ID["RHO"]
        self.assertEqual(rho.record.dependencies, ())
        self.assertIn("THETA", rho.co_definition_edges)
        self.assertIn("PHI", rho.co_definition_edges)


if __name__ == "__main__":
    unittest.main()
