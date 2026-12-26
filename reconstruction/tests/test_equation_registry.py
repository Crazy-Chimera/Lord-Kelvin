import unittest
from the_i.equation_registry import (
    EQUATIONS, EQUATIONS_BY_ID, EXPECTED_LAYERS, validate_equation_registry,
)


class SourceEquationRegistryTests(unittest.TestCase):
    def test_all_eleven_layers_are_covered(self):
        self.assertEqual({equation.layer_id for equation in EQUATIONS}, EXPECTED_LAYERS)

    def test_equation_ids_are_unique_and_indexed(self):
        ids = [equation.equation_id for equation in EQUATIONS]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(set(ids), set(EQUATIONS_BY_ID))

    def test_all_records_have_primary_pdf_locators(self):
        for equation in EQUATIONS:
            with self.subTest(equation=equation.equation_id):
                self.assertTrue(equation.source_document.endswith(".pdf"))
                self.assertGreater(equation.pdf_page, 0)
                self.assertTrue(equation.source_section)
                self.assertTrue(equation.expression)
                self.assertEqual(equation.transcription_status, "PDF_TEXT_VERBATIM")

    def test_catalogue_contains_154_equation_records(self):
        self.assertEqual(len(EQUATIONS), 154)


    def test_omega2_appendix_b_missing_items_are_now_catalogued(self):
        expected = {
            "OMEGA2.EXTENDED_MASTER": (47, "Appendix B / 4"),
            "OMEGA2.GRAVITY_MODIFICATION": (48, "Appendix B / 5"),
            "OMEGA2.DARK_ENERGY": (48, "Appendix B / 8"),
            "OMEGA2.DARK_MATTER": (48, "Appendix B / 9"),
            "OMEGA2.EXPANSION": (48, "Appendix B / 10"),
        }
        for equation_id, (page, section) in expected.items():
            with self.subTest(equation=equation_id):
                equation = EQUATIONS_BY_ID[equation_id]
                self.assertEqual(equation.layer_id, "OMEGA2")
                self.assertEqual(equation.pdf_page, page)
                self.assertEqual(equation.source_section, section)
                self.assertTrue(equation.expression)


    def test_phi_in_body_equations_have_source_locators(self):
        expected = {
            "PHI.ACTION": (17, "§5.1"),
            "PHI.STATIONARY_ACTION": (18, "§5.2"),
            "PHI.EXTENDED_UNCERTAINTY": (18, "§5.3"),
            "PHI.ENTROPY_COMPLEXITY": (19, "§5.4"),
            "PHI.MASS": (21, "§6.3"),
            "PHI.DISTANCE": (22, "§7.2"),
            "PHI.SUBJECTIVE_TIME": (24, "§7.4"),
            "PHI.INFORMATION_FORCE": (25, "§8.1"),
            "PHI.BOOTSTRAP": (31, "§9.4"),
            "PHI.SUBSTRATE_BOUNDARY": (31, "§10.1"),
        }
        for equation_id, (page, section) in expected.items():
            with self.subTest(equation=equation_id):
                equation = EQUATIONS_BY_ID[equation_id]
                self.assertEqual(equation.layer_id, "PHI")
                self.assertEqual(equation.pdf_page, page)
                self.assertEqual(equation.source_section, section)
                self.assertTrue(equation.expression)
                self.assertTrue(equation.namespace)

    def test_registry_validator_is_clean(self):
        self.assertEqual(validate_equation_registry(), ())

    def test_rho_co_definition_is_explicitly_mutual(self):
        eq = EQUATIONS_BY_ID["RHO.CO_DEFINITION"]
        self.assertIn("⟷", eq.expression)
        self.assertIn("mutual co-definition", " ".join(eq.notes))

    def test_rho_sigma_symbol_collision_is_documented(self):
        eq = EQUATIONS_BY_ID["RHO.EVOLUTION"]
        self.assertIn("Σ", eq.expression)
        self.assertIn("summation operator", " ".join(eq.notes))

    def test_sigma_source_pair_conflict_is_not_silently_repaired(self):
        definition = EQUATIONS_BY_ID["SIGMA.DEF"]
        evolution = EQUATIONS_BY_ID["SIGMA.EVOLUTION"]
        self.assertIn("∫ Ρ dΡ", definition.expression)
        self.assertIn("(1/Ρ) · dΡ/dt", evolution.expression)
        self.assertIn("Ordinary differentiation", " ".join(evolution.notes))

    def test_r_namespaces_are_kept_separate(self):
        namespaces = {
            EQUATIONS_BY_ID["OMEGA.R_OF_OMEGA"].namespace,
            EQUATIONS_BY_ID["OMEGA2.R_DEPTH"].namespace,
            EQUATIONS_BY_ID["RHO.CONSISTENCY"].namespace,
            EQUATIONS_BY_ID["SIGMA.FUNCTION"].namespace,
        }
        self.assertEqual(len(namespaces), 4)

    def test_extended_appendix_b_families_are_present_for_eight_layers(self):
        layers = {"PHI_OMEGA2", "GAMMA", "PI", "PSI", "THETA", "RHO", "SIGMA", "IOTA"}
        suffixes = {
            "DAMPING", "SPECTRUM", "FREQUENCY", "INFORMATION",
            "CONSCIOUSNESS", "DARK_ENERGY", "EXPANSION",
            "BELL_VIOLATION", "COHERENCE_TIME", "CONSCIOUSNESS_EFFECT",
        }
        for layer in layers:
            with self.subTest(layer=layer):
                records = [e for e in EQUATIONS if e.layer_id == layer]
                self.assertTrue({e.equation_id.split(".", 1)[1] for e in records} >= suffixes)

    def test_extended_appendix_b_records_keep_individual_source_locators(self):
        for equation in EQUATIONS:
            with self.subTest(equation=equation.equation_id):
                self.assertGreaterEqual(equation.pdf_page, 1)
                self.assertTrue(equation.source_section)
                self.assertTrue(equation.namespace)


