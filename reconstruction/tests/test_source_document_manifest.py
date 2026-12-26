import unittest,json
from the_i.source_document_manifest import validate_source_document_manifest,BASE
class SourceDocumentManifestTests(unittest.TestCase):
 def test_manifest_has_fourteen_documents_and_all_primary_sources(self):
  r=validate_source_document_manifest();self.assertTrue(r["ok"],r["diagnostics"])
  self.assertEqual((r["document_count"],r["source_page_total"],r["primary_layer_document_count"],r["equation_registry_count"]),(14,685,11,490))
 def test_hash_shape_is_validated(self):
  d=json.loads(BASE.read_text());d["documents"][0]["sha256"]="bad"
  self.assertFalse(validate_source_document_manifest(d)["ok"])
 def test_out_of_range_equation_page_is_rejected(self):
  d=json.loads(BASE.read_text());d["documents"][0]["page_count"]=1
  self.assertFalse(validate_source_document_manifest(d)["ok"])
 def test_phi_reference_is_not_promoted_to_primary_layer(self):
  d=json.loads(BASE.read_text());phi=next(x for x in d["documents"] if x["document_id"]=="PHI_REFERENCE")
  self.assertEqual(phi["corpus_role"],"UNMAPPED_ADDITIONAL_REFERENCE")
  phi["corpus_role"]="PRIMARY_LAYER_SOURCE"
  self.assertFalse(validate_source_document_manifest(d)["ok"])
 def test_rho_filename_alias_resolves_without_replacing_canonical_name(self):
  d=json.loads(BASE.read_text());rho=next(x for x in d["documents"] if x["document_id"]=="RHO")
  self.assertEqual(rho["filename"],"9. P -  RELATIONAL CO-DEFINITION (1).pdf")
  self.assertIn("9. P - RELATIONAL CO-DEFINITION (1).pdf",rho["source_filename_aliases"])
  self.assertTrue(validate_source_document_manifest(d)["ok"])
 def test_duplicate_filename_alias_rejected(self):
  d=json.loads(BASE.read_text());d["documents"][0]["source_filename_aliases"]=["9. P - RELATIONAL CO-DEFINITION (1).pdf"]
  self.assertFalse(validate_source_document_manifest(d)["ok"])
 def test_ci_does_not_claim_to_rehash_pdf_bytes(self):
  d=json.loads(BASE.read_text());d["hashes_recomputed_in_ci"]=True
  self.assertFalse(validate_source_document_manifest(d)["ok"])
if __name__=="__main__":unittest.main()
