import unittest
from the_i.candidate_reference_impact_audit import build_candidate_reference_impact_audit,validate_candidate_reference_impact_audit
class CandidateReferenceImpactAuditTests(unittest.TestCase):
 def test_all_22_candidate_formula_ids_are_covered(self):
  x=build_candidate_reference_impact_audit();r=validate_candidate_reference_impact_audit(x)
  self.assertTrue(r["ok"],r["diagnostics"])
  self.assertEqual(x["candidate_formula_count"],22)
  self.assertEqual(r["unknown_count"],22)
 def test_source_id_literals_are_not_invented_and_audit_references_are_classified(self):
  x=build_candidate_reference_impact_audit()
  self.assertEqual(x["category_occurrence_counts"].get("SOURCE_DEFINITION",0),0)
  self.assertGreater(x["category_occurrence_counts"].get("AUDIT_ARTIFACT",0),0)
  self.assertTrue(all(any(ref["category"]=="SOURCE_DEFINITION" for ref in r["references"]) for r in x["candidates"]))
 def test_no_candidate_is_marked_for_removal(self):
  x=build_candidate_reference_impact_audit()
  self.assertTrue(all(r["removal_impact"]=="NOT_DECIDED" for r in x["candidates"]))
 def test_validator_rejects_reference_snippet_mutation(self):
  x=build_candidate_reference_impact_audit();x["candidates"][0]["references"][0]["snippet"]="unrelated"
  self.assertFalse(validate_candidate_reference_impact_audit(x)["ok"])
 def test_validator_rejects_removal_decision(self):
  x=build_candidate_reference_impact_audit();x["candidates"][0]["removal_impact"]="SAFE_TO_DELETE"
  self.assertFalse(validate_candidate_reference_impact_audit(x)["ok"])
if __name__=="__main__":unittest.main()
