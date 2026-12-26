"""Module-collection membership and docstring/data audit for RHO Appendix B v0.3.64."""
from __future__ import annotations
import argparse,json
from . import appendix_b_extended_rows as extended_module
from . import appendix_b_rho_source_rows as rho_module
from .equation_registry import DOCS,EQUATIONS,EXTENDED_ROWS,RHO_SOURCE_ROWS

def _selected(rows):
 return [r for r in rows if r[0]=="RHO" and r[4]==22 and str(r[5]).startswith("Appendix B")]
def build_rho_module_collection_audit():
 ext=_selected(EXTENDED_ROWS);rho=_selected(RHO_SOURCE_ROWS)
 ext_by={r[3]:r for r in ext};rho_by={r[3]:r for r in rho}
 expressions=sorted(set(ext_by)&set(rho_by))
 rows=[]
 for expr in expressions:
  a,b=ext_by[expr],rho_by[expr]
  ea=f"RHO.{a[1]}";eb=f"RHO.{b[1]}"
  rows.append({
   "literal_expression":expr,"source_document":DOCS["RHO"],"physical_pdf_page":22,
   "source_page_occurrence_count":1,
   "extended_rows_formula_id":ea,"extended_rows_section":a[5],
   "extended_rows_family":a[2],"extended_rows_namespace":a[6],
   "rho_source_rows_formula_id":eb,"rho_source_rows_section":b[5],
   "rho_source_rows_family":b[2],"rho_source_rows_namespace":b[6],
   "formula_family_match":a[2]==b[2],"namespace_match":a[6]==b[6],
   "section_label_match":a[5]==b[5],
   "metadata_differences":[k for k,x,y in (("formula_family",a[2],b[2]),("namespace",a[6],b[6]),("source_section",a[5],b[5])) if x!=y],
   "ingestion_path":"EXTENDED_ROWS_PLUS_RHO_SOURCE_ROWS",
   "semantic_equivalence":"UNKNOWN","canonical_id":"UNKNOWN",
   "review_status":"UNREVIEWED","merge_decision":"NO_MERGE"})
 def counts(field):
  out={}
  for r in rows:out[r[field]]=out.get(r[field],0)+1
  return dict(sorted(out.items()))
 def difference_counts():
  out={}
  for r in rows:
   for field in r["metadata_differences"]:out[field]=out.get(field,0)+1
  return dict(sorted(out.items()))
 rho_doc=rho_module.__doc__ or ""
 ext_doc=extended_module.__doc__ or ""
 contradiction=("Appendix B duplicates are intentionally excluded" in rho_doc and len(rho)>0)
 return {
  "schema_version":"agent-omega.rho-module-collection-audit/0.3.64",
  "status":"MODULE_MEMBERSHIP_AND_DOCSTRING_AUDIT_ONLY",
  "primary_registry_count":len(EQUATIONS),
  "extended_rows_rho_appendix_b_count":len(ext),
  "rho_source_rows_rho_appendix_b_count":len(rho),
  "exact_expression_pair_count":len(rows),
  "unpaired_extended_expression_count":len(set(ext_by)-set(rho_by)),
  "unpaired_rho_source_expression_count":len(set(rho_by)-set(ext_by)),
  "formula_family_match_count":sum(r["formula_family_match"] for r in rows),
  "namespace_match_count":sum(r["namespace_match"] for r in rows),
  "section_label_match_count":sum(r["section_label_match"] for r in rows),
  "metadata_difference_counts":difference_counts(),
  "rho_source_module_docstring":" ".join(rho_doc.split()),
  "extended_rows_module_docstring":" ".join(ext_doc.split()),
  "rho_source_docstring_data_contradiction":contradiction,
  "records":rows,
  "policy":[
   "Rows are inspected as two imported module collections contributing to the primary registry.",
   "A same-page literal-expression pair is duplicate-ingestion evidence, not proof of semantic equivalence or author intent.",
   "The RHO source module docstring says Appendix B duplicates are excluded, but its collection contains ten Appendix B rows; this contradiction is preserved as an audit finding.",
   "The extended collection also contains ten RHO Appendix B rows, producing two registry records per one source-page occurrence.",
   "No source tuple, formula ID, profile binding or primary registry row is changed; all ten pairs remain UNKNOWN and NO_MERGE."
  ]}
def validate_rho_module_collection_audit(data=None):
 x=data if data is not None else build_rho_module_collection_audit()
 expected=build_rho_module_collection_audit();errors=[];unknown=[];rows=x.get("records",[])
 exp={r["literal_expression"]:r for r in expected["records"]}
 expressions=[r.get("literal_expression") for r in rows]
 if len(expressions)!=len(set(expressions)):errors.append({"code":"DUPLICATE_LITERAL_PAIR"})
 if set(expressions)!=set(exp):errors.append({"code":"MODULE_PAIR_COVERAGE_MISMATCH"})
 for i,r in enumerate(rows):
  loc=f"records[{i}]";src=exp.get(r.get("literal_expression"))
  if not src:errors.append({"code":"UNKNOWN_MODULE_PAIR","location":loc});continue
  for key in ("source_document","physical_pdf_page","source_page_occurrence_count",
   "extended_rows_formula_id","extended_rows_section","extended_rows_family","extended_rows_namespace",
   "rho_source_rows_formula_id","rho_source_rows_section","rho_source_rows_family","rho_source_rows_namespace",
   "formula_family_match","namespace_match","section_label_match","metadata_differences","ingestion_path"):
   if r.get(key)!=src.get(key):errors.append({"code":"MODULE_PAIR_EVIDENCE_MISMATCH","location":loc,"field":key})
  if r.get("semantic_equivalence")!="UNKNOWN" or r.get("canonical_id")!="UNKNOWN" or r.get("review_status")!="UNREVIEWED" or r.get("merge_decision")!="NO_MERGE":
   errors.append({"code":"PREMATURE_CANONICAL_OR_MERGE_DECISION","location":loc})
  unknown.append({"code":"AUTHOR_INTENT_AND_CANONICAL_ID_REQUIRE_HUMAN_REVIEW","location":loc})
 for key in ("primary_registry_count","extended_rows_rho_appendix_b_count","rho_source_rows_rho_appendix_b_count",
  "exact_expression_pair_count","unpaired_extended_expression_count","unpaired_rho_source_expression_count",
  "formula_family_match_count","namespace_match_count","section_label_match_count","metadata_difference_counts",
  "rho_source_module_docstring","extended_rows_module_docstring","rho_source_docstring_data_contradiction"):
  if x.get(key)!=expected.get(key):errors.append({"code":"MODULE_COLLECTION_SUMMARY_OR_DOCSTRING_MISMATCH","field":key})
 expected_diff_counts={}
 for r in expected["records"]:
  for field in r["metadata_differences"]:expected_diff_counts[field]=expected_diff_counts.get(field,0)+1
 expected_diff_counts=dict(sorted(expected_diff_counts.items()))
 if x.get("metadata_difference_counts")!=expected_diff_counts:errors.append({"code":"METADATA_DIFFERENCE_COUNTS_MISMATCH"})
 if x.get("primary_registry_count")!=490:errors.append({"code":"PRIMARY_REGISTRY_CARDINALITY_CHANGED"})
 if x.get("rho_source_docstring_data_contradiction") is not True:errors.append({"code":"DOCSTRING_DATA_CONTRADICTION_NOT_RECORDED"})
 return {"validator":"agent-omega.rho-module-collection-audit-validation/0.3.64",
  "ok":not errors,"error_count":len(errors),"unknown_count":len(unknown),
  "primary_registry_count":x.get("primary_registry_count"),
  "exact_expression_pair_count":len(rows),
  "formula_family_match_count":sum(r.get("formula_family_match",False) for r in rows),
  "namespace_match_count":sum(r.get("namespace_match",False) for r in rows),
  "section_label_match_count":sum(r.get("section_label_match",False) for r in rows),
  "diagnostics":errors+unknown,
  "limitations":["The validator checks imported module tuples and docstrings; it does not establish author intent.",
   "Source-page uniqueness is inherited from the source occurrence audit and is not a new PDF re-extraction.",
   "No semantic, mathematical, dimensional or empirical validity is inferred."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.add_argument("--summary",action="store_true");a=p.parse_args()
 x=build_rho_module_collection_audit();v=validate_rho_module_collection_audit(x)
 print(json.dumps({**{k:v for k,v in x.items() if k!="records"},"validation":v} if a.summary else {"audit":x,"validation":v},ensure_ascii=False,indent=2))
 raise SystemExit(0 if v["ok"] else 1)
if __name__=="__main__":main()
