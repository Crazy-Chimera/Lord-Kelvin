import tempfile, unittest
from pathlib import Path
from unittest.mock import patch
from the_i.primary_layer_pdf_locator_concordance import CHECKS, run_concordance

class PrimaryLayerPdfLocatorConcordanceTests(unittest.TestCase):
 def test_catalog_has_31_checks_across_eleven_primary_layers(self):
  self.assertEqual(len(CHECKS),31)
  self.assertEqual(len({x[0] for x in CHECKS}),11)
 def test_all_required_tokens_present(self):
  with tempfile.TemporaryDirectory() as root:
   for _,filename,_,_,_ in CHECKS:
    (Path(root)/filename).touch()
   with patch("the_i.primary_layer_pdf_locator_concordance._extract",
              side_effect=lambda path,page:" ".join(token for row in CHECKS if row[1]==path.name and row[2]==page for token in row[3])):
    result=run_concordance(root)
   self.assertEqual(result["status"],"TOKEN_PRESENCE_COMPLETE")
   self.assertEqual(result["counts"]["TOKEN_PRESENCE_MATCH"],31)
 def test_missing_token_is_not_a_match(self):
  with tempfile.TemporaryDirectory() as root:
   for _,filename,_,_,_ in CHECKS:
    (Path(root)/filename).touch()
   with patch("the_i.primary_layer_pdf_locator_concordance._extract",return_value="only unrelated text"):
    result=run_concordance(root)
   self.assertEqual(result["status"],"INCOMPLETE")
   self.assertEqual(result["counts"]["TOKEN_PRESENCE_INCOMPLETE"],31)
 def test_missing_pdf_is_not_a_match(self):
  with tempfile.TemporaryDirectory() as root:
   result=run_concordance(root)
   self.assertEqual(result["counts"]["SOURCE_FILE_MISSING"],31)
   self.assertEqual(result["status"],"INCOMPLETE")
if __name__=="__main__":unittest.main()
