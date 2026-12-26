import unittest
from the_i.registry_row_provenance_manifest import build_registry_row_provenance_manifest,validate_registry_row_provenance_manifest
class RegistryRowProvenanceManifestTests(unittest.TestCase):
 def test_manifest_covers_all_490_registry_rows(self):
  x=build_registry_row_provenance_manifest()
  self.assertEqual(x["record_count"],490)
  self.assertEqual(x["collection_count"],14)
  self.assertEqual(x["unique_formula_id_count"],490)
  self.assertEqual(x["runtime_equation_match_count"],490)
  self.assertEqual(x["runtime_equation_mismatch_offsets"],[])
 def test_offsets_are_contiguous_and_match_collection_intervals(self):
  x=build_registry_row_provenance_manifest()
  self.assertEqual([r["registry_offset"] for r in x["records"]],list(range(490)))
  cursor=0
  for c in x["collection_summaries"]:
   self.assertEqual(c["registry_start_offset"],cursor)
   self.assertEqual(c["row_count"],c["registry_end_offset_exclusive"]-cursor)
   cursor=c["registry_end_offset_exclusive"]
  self.assertEqual(cursor,490)
 def test_each_row_has_ast_source_and_pdf_locator(self):
  x=build_registry_row_provenance_manifest()
  for r in x["records"]:
   self.assertGreaterEqual(r["source_tuple_line"],1)
   self.assertTrue(r["source_module_path"])
   self.assertTrue(r["source_document"].endswith(".pdf"))
   self.assertGreaterEqual(r["physical_pdf_page"],1)
   self.assertEqual(len(r["source_tuple_sha256"]),64)
 def test_runtime_construction_fields_match_literal_tuple(self):
  x=build_registry_row_provenance_manifest()
  self.assertTrue(all(r["runtime_equation_matches_source_tuple"] for r in x["records"]))
 def test_validator_recomputes_complete_manifest(self):
  x=build_registry_row_provenance_manifest()
  v=validate_registry_row_provenance_manifest(x)
  self.assertTrue(v["ok"],v["diagnostics"])
  self.assertEqual(v["unknown_count"],490)
 def test_validator_rejects_offset_or_tuple_tampering(self):
  x=build_registry_row_provenance_manifest()
  x["records"][0]["registry_offset"]=1
  self.assertFalse(validate_registry_row_provenance_manifest(x)["ok"])
 def test_validator_rejects_semantic_overclaim(self):
  x=build_registry_row_provenance_manifest()
  x["status"]="MATHEMATICALLY_VALIDATED"
  self.assertFalse(validate_registry_row_provenance_manifest(x)["ok"])
if __name__=="__main__":unittest.main()
