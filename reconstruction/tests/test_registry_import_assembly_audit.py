import unittest
from the_i.registry_import_assembly_audit import build_registry_import_assembly_audit,validate_registry_import_assembly_audit
class RegistryImportAssemblyAuditTests(unittest.TestCase):
 def test_collection_order_matches_literal_registry_assembly(self):
  x=build_registry_import_assembly_audit()
  self.assertTrue(x["assembly_order_matches_expected"])
  self.assertEqual(x["registry_source_order"],x["expected_collection_order"])
  self.assertEqual(x["collection_count"],14)
 def test_assembled_rows_match_runtime_registry(self):
  x=build_registry_import_assembly_audit()
  self.assertEqual(x["assembled_row_count"],x["runtime_equation_count"])
  self.assertEqual(x["runtime_equation_count"],490)
  self.assertEqual(x["runtime_equation_id_count"],x["runtime_equation_count"])
 def test_collection_offsets_are_contiguous_and_cover_registry(self):
  x=build_registry_import_assembly_audit()
  cursor=0
  for c in x["collection_membership"]:
   self.assertEqual(c["start_offset"],cursor)
   cursor=c["end_offset_exclusive"]
   self.assertEqual(cursor-c["start_offset"],c["row_count"])
  self.assertEqual(cursor,x["assembled_row_count"])
 def test_collision_groups_preserve_all_origins(self):
  x=build_registry_import_assembly_audit()
  for field in ("duplicate_formula_id_groups","exact_tuple_duplicate_groups",
                "source_occurrence_multi_collection_groups","source_signature_multi_collection_groups"):
   for group in x[field]:
    self.assertGreater(group["count"],1)
    self.assertEqual(group["count"],len(group["origins"]))
    self.assertGreaterEqual(len({o["collection"] for o in group["origins"]}),1)
 def test_validator_recomputes_complete_audit(self):
  x=build_registry_import_assembly_audit()
  v=validate_registry_import_assembly_audit(x)
  self.assertTrue(v["ok"],v["diagnostics"])
 def test_validator_rejects_collection_reordering(self):
  x=build_registry_import_assembly_audit()
  x["registry_source_order"]=list(reversed(x["registry_source_order"]))
  self.assertFalse(validate_registry_import_assembly_audit(x)["ok"])
 def test_validator_rejects_synthetic_semantic_resolution(self):
  x=build_registry_import_assembly_audit()
  x["status"]="SEMANTICALLY_DEDUPLICATED"
  self.assertFalse(validate_registry_import_assembly_audit(x)["ok"])
if __name__=="__main__":unittest.main()
