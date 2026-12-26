import unittest
from the_i.collision_section_audit import build_collision_section_audit,validate_collision_section_audit
class CollisionSectionAuditTests(unittest.TestCase):
 def test_all_collision_groups_have_section_topology(self):
  x=build_collision_section_audit();r=validate_collision_section_audit(x)
  self.assertTrue(r["ok"],r["diagnostics"])
  self.assertEqual(r["collision_group_count"],24)
  self.assertEqual(r["collision_record_count"],49)
 def test_topology_count_maps_cover_all_groups(self):
  x=build_collision_section_audit()
  for field in ("section_topology_counts","appendix_relation_counts","family_topology_counts","namespace_topology_counts"):
   self.assertEqual(sum(x[field].values()),24)
 def test_source_metadata_remains_nonsemantic(self):
  x=build_collision_section_audit()
  self.assertTrue(all(g["semantic_equivalence"]=="UNKNOWN" and g["merge_decision"]=="NO_MERGE" for g in x["groups"]))
 def test_validator_rejects_section_tampering(self):
  x=build_collision_section_audit();x["groups"][0]["source_sections"].append("invented section")
  self.assertFalse(validate_collision_section_audit(x)["ok"])
 def test_validator_rejects_semantic_promotion(self):
  x=build_collision_section_audit();x["groups"][0]["semantic_equivalence"]="EQUIVALENT"
  self.assertFalse(validate_collision_section_audit(x)["ok"])
if __name__=="__main__":unittest.main()
