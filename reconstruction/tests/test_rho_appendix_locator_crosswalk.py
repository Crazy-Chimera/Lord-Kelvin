import unittest
from the_i.rho_appendix_locator_crosswalk import build_rho_appendix_locator_crosswalk,validate_rho_appendix_locator_crosswalk
class RhoAppendixLocatorCrosswalkTests(unittest.TestCase):
 def test_ten_numeric_to_named_locator_pairs(self):
  x=build_rho_appendix_locator_crosswalk();r=validate_rho_appendix_locator_crosswalk(x)
  self.assertTrue(r["ok"],r["diagnostics"])
  self.assertEqual((r["crosswalk_count"],r["source_registry_record_count"],r["source_page_occurrence_count"]),(10,20,10))
 def test_appendix_item_numbers_match_source_page_index(self):
  x=build_rho_appendix_locator_crosswalk()
  self.assertEqual([r["appendix_item_number"] for r in x["records"]],[5,7,8,9,10,11,12,13,14,15])
 def test_nine_topic_labels_match_and_measurement_effect_is_variant(self):
  x=build_rho_appendix_locator_crosswalk()
  self.assertEqual(x["topic_label_status_counts"],{"TOPIC_LABEL_MATCH":9,"TOPIC_LABEL_VARIANT":1})
  r=next(r for r in x["records"] if r["appendix_item_number"]==15)
  self.assertEqual(r["named_source_section"],"Appendix B / MEASUREMENT_EFFECT")
  self.assertEqual(r["appendix_item_heading"],"Consciousness Effect")
 def test_all_pairs_remain_unmerged_and_semantically_unknown(self):
  x=build_rho_appendix_locator_crosswalk()
  self.assertTrue(all(r["semantic_equivalence"]=="UNKNOWN" and r["merge_decision"]=="NO_MERGE" for r in x["records"]))
 def test_validator_rejects_item_number_mutation(self):
  x=build_rho_appendix_locator_crosswalk();x["records"][0]["appendix_item_number"]=999
  self.assertFalse(validate_rho_appendix_locator_crosswalk(x)["ok"])
 def test_validator_rejects_semantic_promotion(self):
  x=build_rho_appendix_locator_crosswalk();x["records"][0]["semantic_equivalence"]="EQUIVALENT"
  self.assertFalse(validate_rho_appendix_locator_crosswalk(x)["ok"])
if __name__=="__main__":unittest.main()
