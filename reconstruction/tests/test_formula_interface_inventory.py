import unittest

from the_i.equation_registry import EQUATIONS
from the_i.formula_interface_inventory import (
    build_formula_interface_inventory,
    validate_formula_interface_inventory,
)


class FormulaInterfaceInventoryTests(unittest.TestCase):
    def test_exact_source_coverage(self):
        data = build_formula_interface_inventory()
        self.assertEqual(len(EQUATIONS), data["inventory_row_count"])
        self.assertEqual({e.equation_id for e in EQUATIONS},
                         {r["formula_id"] for r in data["rows"]})
        self.assertTrue(validate_formula_interface_inventory(data)["ok"])

    def test_contracts_remain_unknown(self):
        data = build_formula_interface_inventory()
        for row in data["rows"]:
            self.assertEqual("UNKNOWN", row["semantic_contract"]["inputs"])
            self.assertEqual("UNKNOWN", row["semantic_contract"]["outputs"])
            self.assertEqual("NOT_ASSESSED",
                             row["semantic_contract"]["mathematical_validity"])

    def test_rejects_invented_input_signature(self):
        data = build_formula_interface_inventory()
        data["rows"][0]["semantic_contract"]["inputs"] = ["Φ", "Ω"]
        report = validate_formula_interface_inventory(data)
        self.assertFalse(report["ok"])
        self.assertIn("UNSUPPORTED_INTERFACE_ASSERTION",
                      {d["code"] for d in report["diagnostics"]})

    def test_rejects_modified_literal(self):
        data = build_formula_interface_inventory()
        data["rows"][0]["literal_expression"] += " + 1"
        report = validate_formula_interface_inventory(data)
        self.assertFalse(report["ok"])
        self.assertIn("SOURCE_LITERAL_OR_LOCATOR_MISMATCH",
                      {d["code"] for d in report["diagnostics"]})

    def test_rejects_missing_formula(self):
        data = build_formula_interface_inventory()
        data["rows"].pop()
        report = validate_formula_interface_inventory(data)
        self.assertFalse(report["ok"])
        self.assertIn("SOURCE_FORMULA_COVERAGE_MISMATCH",
                      {d["code"] for d in report["diagnostics"]})


if __name__ == "__main__":
    unittest.main()
