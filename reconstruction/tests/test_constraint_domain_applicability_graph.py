import unittest

from the_i.equation_registry import EQUATIONS
from the_i.constraint_domain_applicability_graph import (
    build_constraint_domain_applicability_graph,
    validate_constraint_domain_applicability_graph,
)


class ConstraintDomainApplicabilityTests(unittest.TestCase):
    def test_complete_source_scope_and_validates(self):
        data = build_constraint_domain_applicability_graph()
        self.assertEqual(len(EQUATIONS), data["source_formula_count"])
        self.assertTrue(validate_constraint_domain_applicability_graph(data)["ok"])

    def test_every_target_preserves_literal_and_unknown_applicability(self):
        expected = {e.equation_id: e for e in EQUATIONS}
        data = build_constraint_domain_applicability_graph()
        for row in data["records"]:
            self.assertEqual(expected[row["formula_id"]].expression, row["literal_expression"])
            self.assertEqual("UNKNOWN", row["domain_applicability"])
            for edge in row["constraint_candidates"]:
                self.assertEqual("UNKNOWN", edge["applicability"])
                self.assertEqual("NOT_ESTABLISHED", edge["mathematical_binding"])
                self.assertEqual("NOT_ASSESSED", edge["domain_satisfaction"])

    def test_explicit_same_formula_constraint_is_only_evidence(self):
        data = build_constraint_domain_applicability_graph()
        found = [edge for row in data["records"] for edge in row["constraint_candidates"]
                 if edge["relationship"] == "EXPLICIT_SAME_FORMULA_CONSTRAINT"]
        for edge in found:
            self.assertEqual(edge["constraint_formula_id"], edge["target_formula_id"])
            self.assertEqual("NOT_ESTABLISHED", edge["mathematical_binding"])

    def test_no_cross_layer_or_namespace_glyph_only_edges(self):
        by_id = {e.equation_id: e for e in EQUATIONS}
        data = build_constraint_domain_applicability_graph()
        for row in data["records"]:
            for edge in row["constraint_candidates"]:
                a, b = by_id[edge["constraint_formula_id"]], by_id[edge["target_formula_id"]]
                if edge["relationship"] == "SAME_LAYER_SYMBOL_OVERLAP_CANDIDATE":
                    self.assertEqual(a.layer_id, b.layer_id)
                    self.assertNotEqual(a.namespace, b.namespace)
                elif edge["relationship"] == "SAME_NAMESPACE_SYMBOL_OVERLAP_CANDIDATE":
                    self.assertEqual(a.namespace, b.namespace)

    def test_validator_rejects_promoted_applicability(self):
        data = build_constraint_domain_applicability_graph()
        data["records"][0]["domain_applicability"] = "SATISFIED"
        result = validate_constraint_domain_applicability_graph(data)
        self.assertFalse(result["ok"])
        self.assertIn("UNSUPPORTED_DOMAIN_APPLICABILITY",
                      {x["code"] for x in result["diagnostics"]})

    def test_validator_rejects_cross_namespace_edge_mutation(self):
        data = build_constraint_domain_applicability_graph()
        edge = next((e for r in data["records"] for e in r["constraint_candidates"]
                     if e["relationship"] == "SAME_NAMESPACE_SYMBOL_OVERLAP_CANDIDATE"), None)
        if edge:
            edge["relationship"] = "SAME_LAYER_SYMBOL_OVERLAP_CANDIDATE"
            result = validate_constraint_domain_applicability_graph(data)
            self.assertFalse(result["ok"])
            self.assertIn("FALSE_LAYER_EDGE", {x["code"] for x in result["diagnostics"]})


if __name__ == "__main__":
    unittest.main()
