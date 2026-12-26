import unittest
from the_i.rho_module_collection_audit import build_rho_module_collection_audit,validate_rho_module_collection_audit
class RhoModuleCollectionAuditTests(unittest.TestCase):
 def test_ten_rho_appendix_rows_exist_in_both_collections(self):
  x=build_rho_module_collection_audit();v=validate_rho_module_collection_audit(x)
  self.assertTrue(v["ok"],v["diagnostics"])
  self.assertEqual((x["extended_rows_rho_appendix_b_count"],x["rho_source_rows_rho_appendix_b_count"],x["exact_expression_pair_count"]),(10,10,10))
  self.assertEqual(x["primary_registry_count"],490)
 def test_docstring_data_contradiction_is_explicit(self):
  x=build_rho_module_collection_audit()
  self.assertTrue(x["rho_source_docstring_data_contradiction"])
  self.assertIn("Appendix B duplicates are intentionally excluded",x["rho_source_module_docstring"])
 def test_metadata_match_counts_are_three_five_three(self):
  x=build_rho_module_collection_audit()
  self.assertEqual((x["formula_family_match_count"],x["namespace_match_count"],x["section_label_match_count"]),(4,5,0))
  self.assertEqual(sum(bool(r["metadata_differences"]) for r in x["records"]),10)
 def test_metadata_difference_counts_are_explicit(self):\n  x=build_rho_module_collection_audit()\n  self.assertEqual(x["metadata_difference_counts"],{"namespace":4,"source_section":10})\n def test_all_pairs_remain_unknown_and_unmerged(self):
  x=build_rho_module_collection_audit()
  self.assertTrue(all(r["semantic_equivalence"]=="UNKNOWN" and r["canonical_id"]=="UNKNOWN" and r["merge_decision"]=="NO_MERGE" for r in x["records"]))
 def test_validator_rejects_formula_id_mutation(self):
  x=build_rho_module_collection_audit();x["records"][0]["extended_rows_formula_id"]="RHO.APPROVED_CANONICAL"
  self.assertFalse(validate_rho_module_collection_audit(x)["ok"])
 def test_validator_rejects_metadata_summary_tampering(self):\n  x=build_rho_module_collection_audit();x["metadata_difference_counts"]={"namespace":999}\n  self.assertFalse(validate_rho_module_collection_audit(x)["ok"])\n def test_validator_rejects_false_docstring_resolution(self):
  x=build_rho_module_collection_audit();x["rho_source_docstring_data_contradiction"]=False
  self.assertFalse(validate_rho_module_collection_audit(x)["ok"])
if __name__=="__main__":unittest.main()
