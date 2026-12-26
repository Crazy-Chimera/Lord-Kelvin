import json, tempfile, unittest
from pathlib import Path
from the_i.canonical_profile_object_taxonomy_validator import validate_taxonomy, DEFAULT_PATH

class CanonicalProfileTaxonomyTests(unittest.TestCase):
 def test_taxonomy_has_six_concepts_one_catalogue_three_milestones(self):
  r=validate_taxonomy()
  self.assertTrue(r["ok"],r["errors"])
  self.assertEqual(r["record_count"],10)
  self.assertEqual(r["lifecycle_milestone_count"],3)
 def test_legacy_layer_stack_cannot_be_mistaken_for_the_i_runtime(self):
  d=json.loads(DEFAULT_PATH.read_text(encoding="utf-8"))
  row=next(x for x in d["records"] if x["legacy_id"]=="the_i_eleven_layer_stack")
  row["canonical_id"]="the_i"
  with tempfile.TemporaryDirectory() as td:
   p=Path(td)/"taxonomy.json";p.write_text(json.dumps(d),encoding="utf-8")
   r=validate_taxonomy(p)
  self.assertFalse(r["ok"])
  self.assertIn("LAYER_STACK_ALIAS_NOT_NORMALIZED",r["errors"])
 def test_milestone_cannot_be_retyped_as_profile(self):
  d=json.loads(DEFAULT_PATH.read_text(encoding="utf-8"))
  row=next(x for x in d["records"] if x["legacy_id"]=="the_i_v039")
  row["object_kind"]="CANDIDATE_PATH_EVALUATOR"
  with tempfile.TemporaryDirectory() as td:
   p=Path(td)/"taxonomy.json";p.write_text(json.dumps(d),encoding="utf-8")
   r=validate_taxonomy(p)
  self.assertFalse(r["ok"])
  self.assertIn("OBJECT_KIND_MISMATCH:the_i_v039",r["errors"])
if __name__=="__main__":unittest.main()
