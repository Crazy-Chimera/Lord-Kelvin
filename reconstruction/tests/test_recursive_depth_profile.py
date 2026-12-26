import math
import unittest

from the_i.recursive_depth_profile import (
    DepthBasis,
    DepthStateEvidence,
    build_recursive_depth_profile,
    objective_depth,
)


def ext(state, value):
    return DepthStateEvidence(state, DepthBasis.EXTERNAL, "external-feed", "external-r-v1", value=value)


def ratio(state, basis, local, background):
    return DepthStateEvidence(
        state, basis, f"{basis.value.lower()}-pdf",
        f"{basis.value.lower()}-log-ratio-v1",
        local_value=local, background_value=background,
    )


class RecursiveDepthProfileTests(unittest.TestCase):
    def test_external_minimum_is_objective_depth(self):
        profile = build_recursive_depth_profile(["a", "b", "c"], [ext("a", 4), ext("b", 2), ext("c", 3)])
        result = objective_depth(profile)
        self.assertTrue(result.admissible)
        self.assertEqual(result.depth, 2)

    def test_external_missing_state_blocks_objective_even_if_other_bases_complete(self):
        evidence = [ext("a", 3), ratio("a", DepthBasis.THETA, 8, 1), ratio("b", DepthBasis.THETA, 4, 1)]
        profile = build_recursive_depth_profile(["a", "b"], evidence)
        result = objective_depth(profile)
        self.assertFalse(result.admissible)
        self.assertIsNone(result.depth)

    def test_theta_rho_sigma_remain_separate(self):
        evidence = [
            ratio("s", DepthBasis.THETA, 8, 1),
            ratio("s", DepthBasis.RHO, 4, 1),
            ratio("s", DepthBasis.SIGMA, 2, 1),
        ]
        profile = build_recursive_depth_profile(["s"], evidence)
        self.assertEqual(profile.for_basis(DepthBasis.THETA).minimum, 3)
        self.assertEqual(profile.for_basis(DepthBasis.RHO).minimum, 2)
        self.assertEqual(profile.for_basis(DepthBasis.SIGMA).minimum, 1)

    def test_log_ratio_can_be_negative_and_is_not_clamped(self):
        profile = build_recursive_depth_profile(["s"], [ratio("s", DepthBasis.THETA, 1, 4)])
        self.assertEqual(profile.for_basis(DepthBasis.THETA).minimum, -2)

    def test_zero_external_minimum_is_rejected(self):
        profile = build_recursive_depth_profile(["a", "b"], [ext("a", 2), ext("b", 0)])
        result = objective_depth(profile)
        self.assertFalse(result.admissible)
        self.assertEqual(result.issues[0].code, "OBJECTIVE_DEPTH_NOT_POSITIVE")

    def test_negative_external_minimum_is_rejected(self):
        profile = build_recursive_depth_profile(["a", "b"], [ext("a", 2), ext("b", -1)])
        self.assertFalse(objective_depth(profile).admissible)

    def test_incomplete_basis_has_no_minimum(self):
        profile = build_recursive_depth_profile(["a", "b"], [ext("a", 3)])
        result = profile.for_basis(DepthBasis.EXTERNAL)
        self.assertFalse(result.complete)
        self.assertIsNone(result.minimum)
        self.assertEqual(result.missing_state_ids, ("b",))

    def test_duplicate_observation_blocks_basis(self):
        profile = build_recursive_depth_profile(["a"], [ext("a", 2), ext("a", 3)])
        result = profile.for_basis(DepthBasis.EXTERNAL)
        self.assertFalse(result.complete)
        self.assertIsNone(result.minimum)
        self.assertIn("EVIDENCE_DUPLICATE", {i.code for i in result.issues})

    def test_nonpositive_log_ratio_inputs_are_rejected(self):
        for local, background in [(0, 1), (1, 0), (-1, 2), (2, -1)]:
            profile = build_recursive_depth_profile(["s"], [ratio("s", DepthBasis.THETA, local, background)])
            self.assertFalse(profile.for_basis(DepthBasis.THETA).complete)

    def test_nonfinite_values_are_rejected(self):
        profile = build_recursive_depth_profile(["s"], [ext("s", math.inf)])
        self.assertFalse(profile.for_basis(DepthBasis.EXTERNAL).complete)

    def test_provenance_is_required(self):
        item = DepthStateEvidence("s", DepthBasis.EXTERNAL, "", "", value=2)
        profile = build_recursive_depth_profile(["s"], [item])
        result = profile.for_basis(DepthBasis.EXTERNAL)
        self.assertFalse(result.complete)
        self.assertEqual({i.code for i in result.issues}, {"SOURCE_REF_MISSING", "DEFINITION_ID_MISSING"})

    def test_path_order_is_preserved(self):
        profile = build_recursive_depth_profile(["b", "a"], [ext("a", 1), ext("b", 2)])
        self.assertEqual([v.state_id for v in profile.for_basis(DepthBasis.EXTERNAL).values], ["b", "a"])

    def test_unknown_evidence_state_is_reported(self):
        profile = build_recursive_depth_profile(["a"], [ext("a", 2), ext("outside", 5)])
        self.assertIn("EVIDENCE_STATE_NOT_IN_PATH", {i.code for i in profile.issues})

    def test_invalid_path_is_rejected(self):
        with self.assertRaises(ValueError):
            build_recursive_depth_profile([], [])
        with self.assertRaises(ValueError):
            build_recursive_depth_profile(["a", "a"], [])


if __name__ == "__main__":
    unittest.main()
