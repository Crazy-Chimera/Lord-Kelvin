import unittest
from the_i.formula_registry_batch_audit import formula_input_records,self_check,validate_formula_registry_batch_result,profile_formula
class FormulaRegistryBatchAuditTests(unittest.TestCase):
 def test_all_490_registry_rows_are_processed_in_order(self):
  r=self_check();self.assertTrue(r["ok"],r["checks"])
  self.assertEqual((r["input_count"],r["output_count"],r["resume_index"]),(490,490,490))
 def test_chunking_is_deterministic_across_pause_boundaries(self):
  r=self_check();self.assertTrue(r["checks"]["pause_resume_equivalent"])
  self.assertTrue(r["checks"]["checkpoint_hash_deterministic"])
  self.assertEqual((r["pause_index"],r["completed_chunks"]),(175,20))
 def test_profiles_are_lexical_only(self):
  record=formula_input_records()[0];out=profile_formula(record)
  self.assertEqual(out["interpretation_status"],"LEXICAL_ONLY")
  self.assertEqual(out["mathematical_validity"],"NOT_ASSESSED")
 def test_validator_rejects_incomplete_batch(self):
  r=self_check();r["resume_index"]=489
  self.assertFalse(validate_formula_registry_batch_result(r)["ok"])
 def test_validator_rejects_chunk_count_mismatch(self):
  r=self_check();r["completed_chunks"]=19
  self.assertFalse(validate_formula_registry_batch_result(r)["ok"])
if __name__=="__main__":unittest.main()
