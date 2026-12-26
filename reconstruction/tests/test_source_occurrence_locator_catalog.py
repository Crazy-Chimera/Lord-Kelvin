import json
import unittest
from pathlib import Path

class SourceOccurrenceLocatorCatalogTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        root=Path(__file__).resolve().parents[1]
        cls.catalog=json.loads((root/"the_i"/"source_occurrence_locator_catalog_v0.3.38.json").read_text(encoding="utf-8"))

    def test_catalog_covers_eleven_distinct_layers(self):
        rows=self.catalog["source_documents"]
        self.assertEqual(len(rows),11)
        self.assertEqual(len({row["layer"] for row in rows}),11)

    def test_every_layer_has_primary_source_and_physical_page_locators(self):
        for row in self.catalog["source_documents"]:
            self.assertTrue(row["source_id"])
            self.assertGreater(row["physical_pdf_pages"],0)
            self.assertRegex(row["definition_locator"],r"p\.\d+")
            self.assertRegex(row["evolution_locator"],r"p\.\d+")

    def test_cross_document_cautions_are_preserved(self):
        notes=" ".join(self.catalog["cross_document_findings"])
        self.assertIn("not normalized or proven equivalent",notes)
        self.assertIn("overloaded",notes)

    def test_catalog_declares_extraction_method_and_limits(self):
        self.assertIn("pdftotext",self.catalog["extraction_method"])
        self.assertEqual(self.catalog["status"],"SOURCE_TEXT_LOCATOR_AUDIT")

if __name__=="__main__":
    unittest.main()
