import unittest
from the_i.evolution_contrast_register import build_evolution_contrast_register,validate_evolution_contrast_register
class EvolutionContrastRegisterTests(unittest.TestCase):
 def test_source_located_evolution_records(self):
  data=build_evolution_contrast_register()
  self.assertGreater(data["selected_evolution_record_count"],0)
  self.assertTrue(validate_evolution_contrast_register(data)["ok"])
  self.assertEqual(data["source_formula_count"],490)
 def test_sigma_alternatives_remain_literal_and_unresolved(self):
  data=build_evolution_contrast_register()
  sigma=[g for g in data["contrasts"] if g["layer_id"]=="SIGMA" and g["family"]=="FIELD_DYNAMICS"]
  self.assertTrue(sigma)
  self.assertTrue(all(g["semantic_relationship"]=="UNKNOWN" for g in sigma))
 def test_no_semantic_consistency_is_claimed(self):
  data=build_evolution_contrast_register()
  self.assertTrue(all(g["consistency"]=="NOT_ASSESSED" for g in data["contrasts"]))
 def test_validator_rejects_resolved_consistency(self):
  data=build_evolution_contrast_register()
  data["contrasts"][0]["consistency"]="CONSISTENT"
  self.assertFalse(validate_evolution_contrast_register(data)["ok"])
 def test_validator_rejects_missing_source_page(self):
  data=build_evolution_contrast_register()
  data["records"][0]["physical_pdf_page"]=0
  self.assertFalse(validate_evolution_contrast_register(data)["ok"])
if __name__=="__main__":unittest.main()
