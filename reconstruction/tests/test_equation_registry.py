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

    def test_catalogue_contains_490_equation_records(self):
        self.assertEqual(len(EQUATIONS), 490)




    def test_iota_in_body_equations_have_source_locators(self):
        expected = {
            "IOTA.QUANTUM_COLLAPSE": (11, "§3.1.3"),
            "IOTA.CURVATURE": (14, "§4.1.1"),
            "IOTA.BLACK_HOLE_INFORMATION": (15, "§4.2.2"),
            "IOTA.DEPTH_THRESHOLD": (20, "§5.3.2"),
            "IOTA.FIELD_EQUATION": (22, "§6.1.1"),
            "IOTA.SOURCE_TENSOR": (22, "§6.1.2"),
            "IOTA.COUPLING": (22, "§6.1.3"),
            "IOTA.ENTROPY": (26, "§7.1.2"),
            "IOTA.INFORMATION_GROWTH": (26, "§7.1.3"),
            "IOTA.MEMORY_INTEGRAL": (27, "§7.2.1"),
            "IOTA.MEMORY_FEEDBACK": (27, "§7.2.3"),
            "IOTA.INFORMATION_CONSCIOUSNESS": (28, "§7.3.1"),
            "IOTA.CONSCIOUSNESS_GROWTH": (28, "§7.3.2"),
            "IOTA.SELF_AWARENESS_CONDITION": (29, "§7.3.3"),
            "IOTA.INITIAL_SINGULARITY": (30, "§8.1.2"),
            "IOTA.SINGULARITY_CYCLE": (32, "§8.3.1"),
            "IOTA.LIFE_MEMORY": (33, "§9.1.3"),
            "IOTA.CULTURE": (35, "§9.3.1"),
            "IOTA.AMPLIFICATION": (36, "§10.1.1"),
            "IOTA.INFORMATION_IDENTITY": (39, "§11.1.1"),
            "IOTA.REALITY_ONTOLOGY": (43, "§12.1.1"),
            "IOTA.KNOWLEDGE": (43, "§12.1.2"),
            "IOTA.ETHICS": (43, "§12.1.3"),
            "IOTA.IDENTITY": (44, "§12.2.1"),
            "IOTA.IDENTITY_CONTINUITY": (44, "§12.2.2"),
            "IOTA.MEANING": (45, "§12.3.1"),
            "IOTA.PURPOSE": (46, "§12.3.2"),
            "IOTA.ULTIMATE_MEANING": (46, "§12.3.3"),
            "IOTA.GRAVITY_PREDICTION": (51, "§14.2.1"),
            "IOTA.GRAVITY_WAVE_PREDICTION": (51, "§14.2.2"),
            "IOTA.LENSING_PREDICTION": (52, "§14.2.3"),
            "IOTA.MEDITATION_EFFECT": (52, "§14.3.1"),
            "IOTA.HEALING_EFFECT": (53, "§14.3.2"),
            "IOTA.CREATIVITY_EFFECT": (53, "§14.3.3"),
        }
        for equation_id, (page, section) in expected.items():
            with self.subTest(equation=equation_id):
                equation = EQUATIONS_BY_ID[equation_id]
                self.assertEqual(equation.layer_id, "IOTA")
                self.assertEqual(equation.pdf_page, page)
                self.assertEqual(equation.source_section, section)
                self.assertTrue(equation.expression)
                self.assertTrue(equation.namespace)

    def test_sigma_in_body_equations_have_source_locators(self):
        expected = {
            "SIGMA.CURVATURE": (7, "§4.1.1"),
            "SIGMA.CONSCIOUSNESS_FIELD": (8, "§5.1.1"),
            "SIGMA.GROUND_THRESHOLD": (9, "§5.3.2"),
            "SIGMA.FIELD_EQUATION": (9, "§6.1.1"),
            "SIGMA.SOURCE_TENSOR": (10, "§6.1.2"),
            "SIGMA.COUPLING": (10, "§6.1.3"),
            "SIGMA.INFORMATION_FEEDBACK": (11, "§7.1.3"),
            "SIGMA.MEMORY_INTEGRAL": (11, "§7.2.1"),
            "SIGMA.MEMORY_FEEDBACK": (11, "§7.2.3"),
            "SIGMA.INFORMATION_CONSCIOUSNESS": (12, "§7.3.1"),
            "SIGMA.CONSCIOUSNESS_FEEDBACK": (12, "§7.3.2"),
            "SIGMA.SELF_AWARENESS_CONDITION": (12, "§7.3.3"),
            "SIGMA.INITIAL_SINGULARITY": (12, "§8.1.2"),
            "SIGMA.CYCLE": (13, "§8.3.1"),
            "SIGMA.LIFE_MEMORY": (13, "§9.1.3"),
            "SIGMA.CULTURE": (14, "§9.3.1"),
            "SIGMA.AMPLIFICATION": (14, "§10.1.1"),
            "SIGMA.COMMUNICATION_INFORMATION": (15, "§11.1.1"),
            "SIGMA.REALITY_ONTOLOGY": (16, "§12.1.1"),
            "SIGMA.KNOWLEDGE": (16, "§12.1.2"),
            "SIGMA.ETHICS": (17, "§12.1.3"),
            "SIGMA.IDENTITY": (17, "§12.2.1"),
            "SIGMA.PURPOSE": (17, "§12.3.1"),
            "SIGMA.EXISTENCE_PURPOSE": (17, "§12.3.2"),
            "SIGMA.ULTIMATE_PURPOSE": (17, "§12.3.3"),
            "SIGMA.GRAVITY_VARIATION_PREDICTION": (19, "§14.2.1"),
            "SIGMA.GRAVITY_WAVE_SIGNATURE": (19, "§14.2.2"),
            "SIGMA.LENSING_PREDICTION": (19, "§14.2.3"),
            "SIGMA.MEDITATION": (19, "§14.3.1"),
            "SIGMA.HEALING": (19, "§14.3.2"),
            "SIGMA.CREATIVITY": (20, "§14.3.3"),
            "SIGMA.WHOLE_REALITY": (20, "§15.1.3"),
            "SIGMA.QUANTUM_STATE": (24, "Extended §3.1.1"),
            "SIGMA.COLLAPSE_THRESHOLD": (25, "Extended §3.2.1"),
        }
        for equation_id, (page, section) in expected.items():
            with self.subTest(equation=equation_id):
                equation = EQUATIONS_BY_ID[equation_id]
                self.assertEqual(equation.layer_id, "SIGMA")
                self.assertEqual(equation.pdf_page, page)
                self.assertEqual(equation.source_section, section)
                self.assertTrue(equation.expression)
                self.assertTrue(equation.namespace)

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




    def test_omega_in_body_equations_have_source_locators(self):
        expected = {
            "OMEGA.PHI_FIELD": (3, "§1.1"),
            "OMEGA.PHI_MASTER": (4, "§1.3"),
            "OMEGA.EXTENDED_MASTER": (7, "§4.2"),
            "OMEGA.LAMBDA_OMEGA": (7, "§4.2.1"),
            "OMEGA.HAMILTONIAN": (9, "§5.1"),
            "OMEGA.OMEGA_VARIANCE": (10, "§5.3"),
            "OMEGA.ENTROPY_OMEGA": (10, "§6.1"),
            "OMEGA.RICCI_MODULATION": (12, "§7.2"),
            "OMEGA.EXTENDED_UNCERTAINTY": (13, "§8.1"),
            "OMEGA.COHERENCE_TIME": (13, "§8.2"),
            "OMEGA.ARROW_OF_TIME": (15, "§9.2"),
            "OMEGA.HUBBLE_EXPANSION": (16, "§10.2"),
            "OMEGA.SUBSTRATE_TIME": (17, "§10.4"),
            "OMEGA.OMEGA_CRITICAL": (18, "§11.3"),
            "OMEGA.OMEGA_NET": (20, "§13.1"),
            "OMEGA.OMEGA_GLOBAL": (21, "§13.2"),
            "OMEGA.OMEGA_NOOSPHERE": (21, "§13.3"),
        }
        for equation_id, (page, section) in expected.items():
            with self.subTest(equation=equation_id):
                equation = EQUATIONS_BY_ID[equation_id]
                self.assertEqual(equation.layer_id, "OMEGA")
                self.assertEqual(equation.pdf_page, page)
                self.assertEqual(equation.source_section, section)
                self.assertTrue(equation.expression)
                self.assertTrue(equation.namespace)

    def test_omega_source_uncertainty_and_reversibility_namespaces_are_distinct(self):
        uncertainty = EQUATIONS_BY_ID["OMEGA.EXTENDED_UNCERTAINTY"]
        reversibility = EQUATIONS_BY_ID["OMEGA.REVERSIBILITY"]
        self.assertIn("β·C(Ω)", uncertainty.expression)
        self.assertIn("R_ev", reversibility.expression)
        self.assertIn("not recursive depth", " ".join(reversibility.notes))



    def test_omega2_in_body_equations_have_source_locators(self):
        expected = {
            "OMEGA2.BOOTSTRAP": (1, "Opening / Bootstrap condition"),
            "OMEGA2.REALITY_SYNTHESIS": (2, "§0.2.1"),
            "OMEGA2.TIME_ARROW": (7, "§3.2.1"),
            "OMEGA2.SUBSTRATE_LIMIT": (8, "§3.4.1–3.4.2"),
            "OMEGA2.MEASUREMENT_COLLAPSE": (8, "§4.2.1"),
            "OMEGA2.RICCI_CURVATURE": (10, "§5.2.1"),
            "OMEGA2.BLACK_HOLE_INFORMATION": (12, "§6.2.1"),
            "OMEGA2.CYCLE_MEMORY": (17, "§9.2.1"),
            "OMEGA2.LIFE_ACCUMULATION": (18, "§10.2.1"),
            "OMEGA2.CIVILIZATION_COLLAPSE": (20, "§11.2.1"),
            "OMEGA2.OMEGA_EVOLUTION": (24, "§14.1.1"),
            "OMEGA2.MEMORY_HORIZON": (28, "§17.1.1"),
            "OMEGA2.POWER_SPECTRUM_ECHO": (28, "§17.2.1"),
            "OMEGA2.BELL_CORRELATION": (29, "§18.1.1"),
            "OMEGA2.GRAVITATIONAL_WAVE_SPEED": (30, "§19.1.1"),
            "OMEGA2.FINE_STRUCTURE_DRIFT": (31, "§20.1.1"),
            "OMEGA2.MEDITATION_MEMORY": (33, "§21.1.1"),
        }
        for equation_id, (page, section) in expected.items():
            with self.subTest(equation=equation_id):
                equation = EQUATIONS_BY_ID[equation_id]
                self.assertEqual(equation.layer_id, "OMEGA2")
                self.assertEqual(equation.pdf_page, page)
                self.assertEqual(equation.source_section, section)
                self.assertTrue(equation.expression)
                self.assertTrue(equation.namespace)

    def test_omega2_distinguishes_general_and_life_memory_dynamics(self):
        general = EQUATIONS_BY_ID["OMEGA2.MEMORY_ODE"]
        life = EQUATIONS_BY_ID["OMEGA2.LIFE_ACCUMULATION"]
        self.assertIn("− λ·Ω²", general.expression)
        self.assertIn("Φ_life · Ω_life", life.expression)
        self.assertNotEqual(general.expression, life.expression)



    def test_phi_omega2_in_body_equations_have_source_locators(self):
        expected = {
            "PHI_OMEGA2.REALITY_SYNTHESIS": (51, "§15.1.3"),
            "PHI_OMEGA2.QUANTUM_COLLAPSE_THRESHOLD": (13, "§3.1.3"),
            "PHI_OMEGA2.RESONANCE_DEPTH": (19, "§5.1.3"),
            "PHI_OMEGA2.GRAVITY_CURVATURE": (15, "§4.1.1"),
            "PHI_OMEGA2.BLACK_HOLE_INFORMATION": (16, "§4.2.2"),
            "PHI_OMEGA2.SELF_AWARENESS_THRESHOLD": (21, "§5.3.2"),
            "PHI_OMEGA2.FIELD_EQUATION": (22, "§6.1.1"),
            "PHI_OMEGA2.RESONANCE_SOURCE_TENSOR": (22, "§6.1.2"),
            "PHI_OMEGA2.CONSCIOUSNESS_COUPLING": (22, "§6.1.3"),
            "PHI_OMEGA2.ENTROPY_RESONANCE": (25, "§7.1.2"),
            "PHI_OMEGA2.INFORMATION_GROWTH": (26, "§7.1.3"),
            "PHI_OMEGA2.MEMORY_RESONANCE_INTEGRAL": (27, "§7.2.1"),
            "PHI_OMEGA2.MEMORY_RESONANCE_FEEDBACK": (27, "§7.2.3"),
            "PHI_OMEGA2.CONSCIOUS_INFORMATION": (27, "§7.3.1"),
            "PHI_OMEGA2.CONSCIOUSNESS_GROWTH": (28, "§7.3.2"),
            "PHI_OMEGA2.CONSCIOUSNESS_THRESHOLD": (28, "§7.3.3"),
            "PHI_OMEGA2.RESONANCE_SINGULARITY": (29, "§8.1.2"),
            "PHI_OMEGA2.RESONANCE_CYCLE": (31, "§8.3.1"),
            "PHI_OMEGA2.LIFE_RESONANCE_GROWTH": (32, "§9.1.3"),
            "PHI_OMEGA2.CULTURE_RESONANCE": (34, "§9.3.1"),
            "PHI_OMEGA2.RESONANCE_AMPLIFICATION": (35, "§10.1.1"),
            "PHI_OMEGA2.RESONANCE_INFORMATION": (38, "§11.1.1"),
            "PHI_OMEGA2.GRAVITY_VARIATION_PREDICTION": (48, "§14.2.1"),
            "PHI_OMEGA2.GRAVITY_WAVE_SIGNATURE": (49, "§14.2.2"),
            "PHI_OMEGA2.LENSING_PREDICTION": (49, "§14.2.3"),
            "PHI_OMEGA2.MEDITATION_RESONANCE": (50, "§14.3.1"),
            "PHI_OMEGA2.HEALING_RESONANCE": (50, "§14.3.2"),
            "PHI_OMEGA2.CREATIVITY_RESONANCE": (50, "§14.3.3"),
        }
        for equation_id, (page, section) in expected.items():
            with self.subTest(equation=equation_id):
                equation = EQUATIONS_BY_ID[equation_id]
                self.assertEqual(equation.layer_id, "PHI_OMEGA2")
                self.assertEqual(equation.pdf_page, page)
                self.assertEqual(equation.source_section, section)
                self.assertTrue(equation.expression)
                self.assertTrue(equation.namespace)

    def test_phi_omega2_distinguishes_multiple_consciousness_definitions(self):
        field_definition = EQUATIONS_BY_ID["PHI_OMEGA2.CONSCIOUSNESS"]
        information_definition = EQUATIONS_BY_ID["PHI_OMEGA2.CONSCIOUS_INFORMATION"]
        self.assertIn("ΦΩ²", field_definition.expression)
        self.assertIn("I · R", information_definition.expression)
        self.assertNotEqual(field_definition.expression, information_definition.expression)


    def test_gamma_in_body_source_records_have_exact_locators(self):
        expected = {
            "GAMMA.COLLAPSE_THRESHOLD": (10, "§3.1.3"),
            "GAMMA.CURVATURE": (13, "§4.1.1"),
            "GAMMA.INFORMATION_DECAY": (15, "§4.2.2"),
            "GAMMA.REFLECTIVE_THRESHOLD": (20, "§5.3.2"),
            "GAMMA.FIELD_EQUATION": (21, "§6.1.1"),
            "GAMMA.SOURCE_TENSOR": (21, "§6.1.2"),
            "GAMMA.COUPLING": (22, "§6.1.3"),
            "GAMMA.ENTROPY": (25, "§7.1.2"),
            "GAMMA.INFORMATION_GROWTH": (26, "§7.1.3"),
            "GAMMA.MEMORY_INTEGRAL": (26, "§7.2.1"),
            "GAMMA.MEMORY_FEEDBACK": (27, "§7.2.3"),
            "GAMMA.INFORMATION_CONSCIOUSNESS": (27, "§7.3.1"),
            "GAMMA.CONSCIOUSNESS_GROWTH": (28, "§7.3.2"),
            "GAMMA.SELF_AWARENESS_CONDITION": (28, "§7.3.3"),
            "GAMMA.INITIAL_SINGULARITY": (29, "§8.1.2"),
            "GAMMA.CYCLE": (31, "§8.3.1"),
            "GAMMA.LIFE_MEMORY": (33, "§9.1.3"),
            "GAMMA.CULTURE": (34, "§9.3.1"),
            "GAMMA.AMPLIFICATION": (36, "§10.1.1"),
            "GAMMA.COMMUNICATION_INFORMATION": (39, "§11.1.1"),
            "GAMMA.REALITY_ONTOLOGY": (42, "§12.1.1"),
            "GAMMA.KNOWLEDGE": (43, "§12.1.2"),
            "GAMMA.ETHICS": (43, "§12.1.3"),
            "GAMMA.IDENTITY": (43, "§12.2.1"),
            "GAMMA.MEANING": (45, "§12.3.1"),
            "GAMMA.PURPOSE": (45, "§12.3.2"),
            "GAMMA.ULTIMATE_UNITY": (45, "§12.3.3"),
        }
        for equation_id, (page, section) in expected.items():
            with self.subTest(equation=equation_id):
                equation = EQUATIONS_BY_ID[equation_id]
                self.assertEqual(equation.layer_id, "GAMMA")
                self.assertEqual(equation.pdf_page, page)
                self.assertEqual(equation.source_section, section)
                self.assertTrue(equation.expression)
                self.assertTrue(equation.namespace)

    def test_gamma_keeps_competing_consciousness_definitions_distinct(self):
        field_definition = EQUATIONS_BY_ID["GAMMA.CONSCIOUSNESS"]
        information_definition = EQUATIONS_BY_ID["GAMMA.INFORMATION_CONSCIOUSNESS"]
        self.assertIn("Γ · C", field_definition.expression)
        self.assertIn("I · C", information_definition.expression)
        self.assertNotEqual(field_definition.expression, information_definition.expression)



    def test_pi_in_body_source_records_have_exact_locators(self):
        expected = {
            "PI.COLLAPSE_THRESHOLD": (5, "§3.1.3"),
            "PI.CURVATURE": (6, "§4.1.1"),
            "PI.INFORMATION_DECAY": (7, "§4.2.2"),
            "PI.REFLECTIVE_THRESHOLD": (9, "§5.3.2"),
            "PI.FIELD_EQUATION": (10, "§6.1.1"),
            "PI.SOURCE_TENSOR": (10, "§6.1.2"),
            "PI.COUPLING": (10, "§6.1.3"),
            "PI.ENTROPY": (11, "§7.1.2"),
            "PI.INFORMATION_GROWTH": (11, "§7.1.3"),
            "PI.MEMORY_INTEGRAL": (12, "§7.2.1"),
            "PI.MEMORY_FEEDBACK": (12, "§7.2.3"),
            "PI.INFORMATION_CONSCIOUSNESS": (12, "§7.3.1"),
            "PI.CONSCIOUSNESS_GROWTH": (12, "§7.3.2"),
            "PI.SELF_AWARENESS_CONDITION": (12, "§7.3.3"),
            "PI.INITIAL_SINGULARITY": (13, "§8.1.2"),
            "PI.CYCLE": (13, "§8.3.1"),
            "PI.LIFE_MEMORY": (14, "§9.1.3"),
            "PI.CULTURE": (15, "§9.3.1"),
            "PI.AMPLIFICATION": (15, "§10.1.1"),
            "PI.COMMUNICATION_INFORMATION": (17, "§11.1.1"),
            "PI.REALITY_ONTOLOGY": (18, "§12.1.1"),
            "PI.KNOWLEDGE": (18, "§12.1.2"),
            "PI.ETHICS": (18, "§12.1.3"),
            "PI.IDENTITY": (19, "§12.2.1"),
            "PI.PURPOSE": (19, "§12.3.1"),
            "PI.EXISTENCE_PURPOSE": (19, "§12.3.2"),
            "PI.ULTIMATE_MEANING": (19, "§12.3.3"),
            "PI.GRAVITY_VARIATION_PREDICTION": (21, "§14.2.1"),
            "PI.GRAVITY_WAVE_SIGNATURE": (21, "§14.2.2"),
            "PI.LENSING_PREDICTION": (21, "§14.2.3"),
            "PI.MEDITATION_MEANING": (22, "§14.3.1"),
            "PI.HEALING_MEANING": (22, "§14.3.2"),
            "PI.CREATIVITY_MEANING": (22, "§14.3.3"),
        }
        for equation_id, (page, section) in expected.items():
            with self.subTest(equation=equation_id):
                equation = EQUATIONS_BY_ID[equation_id]
                self.assertEqual(equation.layer_id, "PI")
                self.assertEqual(equation.pdf_page, page)
                self.assertEqual(equation.source_section, section)
                self.assertTrue(equation.expression)
                self.assertTrue(equation.namespace)

    def test_psi_in_body_equations_and_statements_have_source_locators(self):
        expected = {
            "PSI.COLLAPSE_THRESHOLD": (6, "§3.1.3"),
            "PSI.CURVATURE": (7, "§4.1.1"),
            "PSI.INFORMATION_DECAY": (8, "§4.2.2"),
            "PSI.DARK_ENERGY_BODY": (8, "§4.3.2"),
            "PSI.EXPANSION_BODY": (8, "§4.3.3"),
            "PSI.CONSCIOUSNESS_FIELD": (9, "§5.1.1"),
            "PSI.REFLECTIVE_THRESHOLD": (10, "§5.3.2"),
            "PSI.FIELD_EQUATION": (10, "§6.1.1"),
            "PSI.SOURCE_TENSOR": (11, "§6.1.2"),
            "PSI.COUPLING": (11, "§6.1.3"),
            "PSI.GROWTH_BODY": (11, "§6.2.1"),
            "PSI.SPECTRUM_BODY": (11, "§6.3.1"),
            "PSI.FREQUENCY_BODY": (12, "§6.3.2"),
            "PSI.INFORMATION_BODY": (12, "§7.1.1"),
            "PSI.ENTROPY": (12, "§7.1.2"),
            "PSI.INFORMATION_GROWTH": (12, "§7.1.3"),
            "PSI.MEMORY_INTEGRAL": (12, "§7.2.1"),
            "PSI.MEMORY_FEEDBACK": (13, "§7.2.3"),
            "PSI.INFORMATION_CONSCIOUSNESS": (13, "§7.3.1"),
            "PSI.CONSCIOUSNESS_GROWTH": (13, "§7.3.2"),
            "PSI.INITIAL_SINGULARITY": (14, "§8.1.2"),
            "PSI.CYCLE": (14, "§8.3.1"),
            "PSI.LIFE_MEMORY": (15, "§9.1.3"),
            "PSI.CULTURE": (16, "§9.3.1"),
            "PSI.AMPLIFICATION": (16, "§10.1.1"),
            "PSI.COMMUNICATION_INFORMATION": (18, "§11.1.1"),
            "PSI.REALITY_ONTOLOGY": (19, "§12.1.1"),
            "PSI.KNOWLEDGE": (19, "§12.1.2"),
            "PSI.ETHICS": (19, "§12.1.3"),
            "PSI.IDENTITY": (19, "§12.2.1"),
            "PSI.PURPOSE": (20, "§12.3.1"),
            "PSI.EXISTENCE_PURPOSE": (20, "§12.3.2"),
            "PSI.ULTIMATE_PURPOSE": (20, "§12.3.3"),
            "PSI.GRAVITY_VARIATION_PREDICTION": (22, "§14.2.1"),
            "PSI.GRAVITY_WAVE_SIGNATURE": (22, "§14.2.2"),
            "PSI.LENSING_PREDICTION": (22, "§14.2.3"),
            "PSI.MEDITATION": (23, "§14.3.1"),
            "PSI.HEALING": (23, "§14.3.2"),
            "PSI.CREATIVITY": (23, "§14.3.3"),
        }
        for equation_id, (page, section) in expected.items():
            with self.subTest(equation=equation_id):
                equation = EQUATIONS_BY_ID[equation_id]
                self.assertEqual(equation.layer_id, "PSI")
                self.assertEqual(equation.pdf_page, page)
                self.assertEqual(equation.source_section, section)
                self.assertTrue(equation.expression)
                self.assertTrue(equation.namespace)


    def test_theta_in_body_equations_and_statements_have_source_locators(self):
        expected = {
            "THETA.CORE_FORMULA": (3, "§1.1.1"),
            "THETA.AUTOGNOSIS_FUNCTION": (3, "§1.1.2"),
            "THETA.FIELD_EVOLUTION_EXPANDED": (5, "§1.3.1"),
            "THETA.COLLAPSE_THRESHOLD": (8, "§3.1.3"),
            "THETA.CURVATURE": (10, "§4.1.1"),
            "THETA.INFORMATION_DECAY": (11, "§4.2.2"),
            "THETA.CONSCIOUSNESS_FIELD": (13, "§5.1.1"),
            "THETA.REFLECTIVE_THRESHOLD": (14, "§5.3.2"),
            "THETA.FIELD_EQUATION": (15, "§6.1.1"),
            "THETA.SOURCE_TENSOR": (16, "§6.1.2"),
            "THETA.COUPLING": (16, "§6.1.3"),
            "THETA.GROWTH_BODY": (16, "§6.2.1"),
            "THETA.DAMPING_BODY": (16, "§6.2.2"),
            "THETA.FEEDBACK_BODY": (17, "§6.2.3"),
            "THETA.INFORMATION_BODY": (18, "§7.1.1"),
            "THETA.ENTROPY": (18, "§7.1.2"),
            "THETA.INFORMATION_GROWTH": (18, "§7.1.3"),
            "THETA.MEMORY_INTEGRAL": (19, "§7.2.1"),
            "THETA.MEMORY_FEEDBACK": (19, "§7.2.3"),
            "THETA.INFORMATION_CONSCIOUSNESS": (20, "§7.3.1"),
            "THETA.CONSCIOUSNESS_GROWTH": (20, "§7.3.2"),
            "THETA.SELF_AWARENESS_CONDITION": (20, "§7.3.3"),
            "THETA.INITIAL_SINGULARITY": (21, "§8.1.2"),
            "THETA.CYCLE": (22, "§8.3.1"),
            "THETA.LIFE_MEMORY": (23, "§9.1.3"),
            "THETA.CULTURE": (24, "§9.3.1"),
            "THETA.AMPLIFICATION": (25, "§10.1.1"),
            "THETA.COMMUNICATION_INFORMATION": (28, "§11.1.1"),
            "THETA.REALITY_ONTOLOGY": (29, "§12.1.1"),
            "THETA.KNOWLEDGE": (30, "§12.1.2"),
            "THETA.ETHICS": (30, "§12.1.3"),
            "THETA.IDENTITY": (30, "§12.2.1"),
            "THETA.PURPOSE": (31, "§12.3.1"),
            "THETA.EXISTENCE_PURPOSE": (31, "§12.3.2"),
            "THETA.ULTIMATE_PURPOSE": (31, "§12.3.3"),
            "THETA.GRAVITY_VARIATION_PREDICTION": (35, "§14.2.1"),
            "THETA.GRAVITY_WAVE_SIGNATURE": (35, "§14.2.2"),
            "THETA.LENSING_PREDICTION": (35, "§14.2.3"),
            "THETA.MEDITATION": (36, "§14.3.1"),
            "THETA.HEALING": (36, "§14.3.2"),
            "THETA.CREATIVITY": (36, "§14.3.3"),
        }
        for equation_id, (page, section) in expected.items():
            with self.subTest(equation=equation_id):
                equation = EQUATIONS_BY_ID[equation_id]
                self.assertEqual(equation.layer_id, "THETA")
                self.assertEqual(equation.pdf_page, page)
                self.assertEqual(equation.source_section, section)
                self.assertTrue(equation.expression)
                self.assertTrue(equation.namespace)


    def test_rho_in_body_equations_and_statements_have_source_locators(self):
        expected = {
            "RHO.CURVATURE": (7, "§4.1.1"),
            "RHO.CONSCIOUSNESS_FIELD": (8, "§5.1.1"),
            "RHO.REFLECTIVE_THRESHOLD": (9, "§5.3.2"),
            "RHO.FIELD_EQUATION": (10, "§6.1.1"),
            "RHO.SOURCE_TENSOR": (10, "§6.1.2"),
            "RHO.COUPLING": (10, "§6.1.3"),
            "RHO.ENTROPY": (11, "§7.1.2"),
            "RHO.INFORMATION_GROWTH": (11, "§7.1.3"),
            "RHO.MEMORY_INTEGRAL": (11, "§7.2.1"),
            "RHO.MEMORY_FEEDBACK": (11, "§7.2.3"),
            "RHO.INFORMATION_CONSCIOUSNESS": (12, "§7.3.1"),
            "RHO.CONSCIOUSNESS_GROWTH": (12, "§7.3.2"),
            "RHO.SELF_AWARENESS_CONDITION": (12, "§7.3.3"),
            "RHO.INITIAL_SINGULARITY": (12, "§8.1.2"),
            "RHO.CYCLE": (13, "§8.3.1"),
            "RHO.LIFE_MEMORY": (13, "§9.1.3"),
            "RHO.CULTURE": (14, "§9.3.1"),
            "RHO.AMPLIFICATION": (14, "§10.1.1"),
            "RHO.COMMUNICATION_INFORMATION": (15, "§11.1.1"),
            "RHO.REALITY_ONTOLOGY": (16, "§12.1.1"),
            "RHO.KNOWLEDGE": (16, "§12.1.2"),
            "RHO.ETHICS": (17, "§12.1.3"),
            "RHO.IDENTITY": (17, "§12.2.1"),
            "RHO.PURPOSE": (17, "§12.3.1"),
            "RHO.EXISTENCE_PURPOSE": (17, "§12.3.2"),
            "RHO.ULTIMATE_PURPOSE": (17, "§12.3.3"),
            "RHO.GRAVITY_VARIATION_PREDICTION": (19, "§14.2.1"),
            "RHO.GRAVITY_WAVE_SIGNATURE": (19, "§14.2.2"),
            "RHO.LENSING_PREDICTION": (19, "§14.2.3"),
            "RHO.MEDITATION": (19, "§14.3.1"),
            "RHO.HEALING": (19, "§14.3.2"),
            "RHO.CREATIVITY": (20, "§14.3.3"),
            "RHO.QUANTUM_STATE": (24, "Extended §3.1.1"),
        }
        for equation_id, (page, section) in expected.items():
            with self.subTest(equation=equation_id):
                equation = EQUATIONS_BY_ID[equation_id]
                self.assertEqual(equation.layer_id, "RHO")
                self.assertEqual(equation.pdf_page, page)
                self.assertEqual(equation.source_section, section)
                self.assertTrue(equation.expression)
                self.assertTrue(equation.namespace)


    def test_rho_appendix_b_missing_equations_have_source_locators(self):
        expected = {
            "RHO.DAMPING": (22, "Appendix B / DAMPING"),
            "RHO.SPECTRUM": (22, "Appendix B / SPECTRUM"),
            "RHO.FREQUENCY": (22, "Appendix B / FREQUENCY"),
            "RHO.INFORMATION": (22, "Appendix B / INFORMATION"),
            "RHO.CONSCIOUSNESS": (22, "Appendix B / CONSCIOUSNESS"),
            "RHO.DARK_ENERGY": (22, "Appendix B / DARK_ENERGY"),
            "RHO.EXPANSION": (22, "Appendix B / EXPANSION"),
            "RHO.BELL": (22, "Appendix B / BELL"),
            "RHO.COHERENCE": (22, "Appendix B / COHERENCE"),
            "RHO.MEASUREMENT_EFFECT": (22, "Appendix B / MEASUREMENT_EFFECT"),
        }
        for equation_id, (page, section) in expected.items():
            with self.subTest(equation=equation_id):
                equation = EQUATIONS_BY_ID[equation_id]
                self.assertEqual(equation.layer_id, "RHO")
                self.assertEqual(equation.pdf_page, page)
                self.assertEqual(equation.source_section, section)

    def test_rho_keeps_competing_consciousness_definitions_distinct(self):
        field_definition = EQUATIONS_BY_ID["RHO.CONSCIOUSNESS_FIELD"]
        information_definition = EQUATIONS_BY_ID["RHO.INFORMATION_CONSCIOUSNESS"]
        self.assertIn("Ρ · R", field_definition.expression)
        self.assertIn("I · R", information_definition.expression)
        self.assertNotEqual(field_definition.expression, information_definition.expression)

    def test_theta_keeps_competing_consciousness_definitions_distinct(self):
        field_definition = EQUATIONS_BY_ID["THETA.CONSCIOUSNESS_FIELD"]
        information_definition = EQUATIONS_BY_ID["THETA.INFORMATION_CONSCIOUSNESS"]
        self.assertIn("Θ · A", field_definition.expression)
        self.assertIn("I · A", information_definition.expression)
        self.assertNotEqual(field_definition.expression, information_definition.expression)

    def test_psi_keeps_competing_consciousness_definitions_distinct(self):
        field_definition = EQUATIONS_BY_ID["PSI.CONSCIOUSNESS_FIELD"]
        information_definition = EQUATIONS_BY_ID["PSI.INFORMATION_CONSCIOUSNESS"]
        self.assertIn("Ψ · U", field_definition.expression)
        self.assertIn("I · U", information_definition.expression)
        self.assertNotEqual(field_definition.expression, information_definition.expression)

    def test_pi_keeps_competing_consciousness_definitions_distinct(self):
        field_definition = EQUATIONS_BY_ID["PI.CONSCIOUSNESS"]
        information_definition = EQUATIONS_BY_ID["PI.INFORMATION_CONSCIOUSNESS"]
        self.assertIn("Π · M", field_definition.expression)
        self.assertIn("I · M", information_definition.expression)
        self.assertNotEqual(field_definition.expression, information_definition.expression)
