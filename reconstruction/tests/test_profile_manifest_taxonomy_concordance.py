import json,tempfile,unittest
from pathlib import Path
from the_i.profile_manifest_taxonomy_concordance_validator import (
 validate_profile_manifest_taxonomy,MANIFEST,TAXONOMY
)

class ProfileManifestTaxonomyConcordanceTests(unittest.TestCase):
 def test_manifest_and_taxonomy_have_same_ten_object_ids_and_kinds(self):
  r=validate_profile_manifest_taxonomy()
  self.assertTrue(r["ok"],r["errors"])
  self.assertEqual(r["manifest_profile_count"],10)
  self.assertEqual(r["taxonomy_record_count"],10)
  self.assertEqual(r["layer_count"],11)
 def _run_mutation(self,mutate_manifest=None,mutate_taxonomy=None):
  m=json.loads(MANIFEST.read_text(encoding="utf-8"))
  t=json.loads(TAXONOMY.read_text(encoding="utf-8"))
  if mutate_manifest:mutate_manifest(m)
  if mutate_taxonomy:mutate_taxonomy(t)
  with tempfile.TemporaryDirectory() as td:
   mp=Path(td)/"manifest.json";tp=Path(td)/"taxonomy.json"
   mp.write_text(json.dumps(m),encoding="utf-8")
   tp.write_text(json.dumps(t),encoding="utf-8")
   return validate_profile_manifest_taxonomy(mp,tp)
 def test_milestone_cannot_be_retyped_as_executable_profile(self):
  def change(t):
   next(x for x in t["records"] if x["legacy_id"]=="the_i_v039")["object_kind"]="CANDIDATE_PATH_EVALUATOR"
  r=self._run_mutation(mutate_taxonomy=change)
  self.assertFalse(r["ok"])
  self.assertIn("OBJECT_KIND_DISAGREEMENT:the_i_v039",r["errors"])
 def test_layer_catalogue_cannot_lose_iota(self):
  def change(m):
   next(x for x in m["profiles"] if x["profile_id"]=="the_i_eleven_layer_stack")["layers"].remove("ΙΩΤΑ")
  r=self._run_mutation(mutate_manifest=change)
  self.assertFalse(r["ok"])
  self.assertIn("ELEVEN_LAYER_ORDER_OR_MEMBERSHIP_MISMATCH",r["errors"])
 def test_legacy_layer_stack_alias_must_remain_catalogue(self):
  def change(t):
   next(x for x in t["records"] if x["legacy_id"]=="the_i_eleven_layer_stack")["canonical_id"]="the_i"
  r=self._run_mutation(mutate_taxonomy=change)
  self.assertFalse(r["ok"])
  self.assertIn("CANONICAL_ALIAS_DISAGREEMENT:the_i_eleven_layer_stack",r["errors"])
if __name__=="__main__":unittest.main()
