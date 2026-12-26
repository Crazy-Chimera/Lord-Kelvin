"""Audit overlapping source-module inputs to the primary formula registry v0.3.59."""
from __future__ import annotations
import argparse,json
from pathlib import Path
from .equation_registry import EQUATIONS
ROOT=Path(__file__).parent
BASE=ROOT/"formula_registry_input_overlap_audit_v0.3.59.json"
OCC=ROOT/"formula_source_occurrence_audit_v0.3.58.json"
def validate_formula_registry_input_overlap(data=None):
 x=data if data is not None else json.loads(BASE.read_text(encoding="utf-8"))
 equations={e.equation_id:e for e in EQUATIONS};errors=[];unknown=[]
 occurrence={r["cluster_id"]:r for r in json.loads(OCC.read_text(encoding="utf-8"))["records"]}
 registry_text=(ROOT/"equation_registry.py").read_text(encoding="utf-8")
 for name in ("appendix_b_extended_rows.py","appendix_b_rho_source_rows.py","appendix_b_phi_omega2_source_rows.py"):
  if not (ROOT/name).exists():errors.append({"code":"SOURCE_MODULE_MISSING","module":name})
 if "EXTENDED_ROWS" not in registry_text or "RHO_SOURCE_ROWS" not in registry_text or "PHI_OMEGA2_SOURCE_ROWS" not in registry_text:
  errors.append({"code":"REGISTRY_COMPOSITION_PATH_MISSING"})
 rho_text=(ROOT/"appendix_b_rho_source_rows.py").read_text(encoding="utf-8")
 docstring_claim="Appendix B duplicates are intentionally excluded."
 if docstring_claim not in rho_text:errors.append({"code":"RHO_MODULE_DOCSTRING_CLAIM_MISSING"})
 for i,r in enumerate(x.get("records",[])):
  loc=f"records[{i}]";occ=occurrence.get(r.get("cluster_id"))
  if not occ:errors.append({"code":"SOURCE_OCCURRENCE_CLUSTER_MISSING","location":loc})
  elif occ.get("formula_ids")!=[o["formula_id"] for o in r.get("formula_origins",[])] or occ.get("source_page_occurrence_count")!=r.get("source_page_occurrence_count"):
   errors.append({"code":"SOURCE_OCCURRENCE_CLUSTER_MISMATCH","location":loc})
  for o in r.get("formula_origins",[]):
   eq=equations.get(o.get("formula_id"))
   if not eq:errors.append({"code":"FORMULA_ID_NOT_IN_PRIMARY_REGISTRY","location":loc,"formula_id":o.get("formula_id")});continue
   if eq.source_document!=r.get("source_document") or eq.pdf_page!=r.get("physical_pdf_page") or eq.expression!=r.get("literal_expression") or eq.family!=o.get("formula_family") or eq.namespace!=o.get("namespace") or eq.source_section!=o.get("source_section"):
    errors.append({"code":"FORMULA_SOURCE_RECORD_MISMATCH","location":loc,"formula_id":o["formula_id"]})
   module_path=ROOT/o["source_module"].split("/")[-1]
   if not module_path.exists():errors.append({"code":"FORMULA_ORIGIN_MODULE_MISSING","location":loc,"module":o["source_module"]})
   else:
    source=module_path.read_text(encoding="utf-8")
    if r["literal_expression"] not in source:errors.append({"code":"LITERAL_EXPRESSION_NOT_FOUND_IN_ORIGIN_MODULE","location":loc,"module":o["source_module"]})
    if o["source_section"] not in source:errors.append({"code":"SOURCE_SECTION_NOT_FOUND_IN_ORIGIN_MODULE","location":loc,"module":o["source_module"]})
    if o.get("module_collection") and o["module_collection"] not in source:errors.append({"code":"MODULE_COLLECTION_SYMBOL_NOT_FOUND","location":loc,"module":o["source_module"]})
  if r.get("review_status")!="UNRESOLVED_NO_CHANGE":errors.append({"code":"PREMATURE_REMEDIATION","location":loc})
  if r.get("registry_record_count")!=2 or r.get("source_page_occurrence_count")!=1:errors.append({"code":"OVERLAP_COUNT_MISMATCH","location":loc})
  unknown.append({"code":"SOURCE_MODULE_OVERLAP_REQUIRES_MANUAL_REVIEW","location":loc})
 if x.get("primary_equation_registry_count")!=len(EQUATIONS):errors.append({"code":"PRIMARY_REGISTRY_COUNT_CHANGED"})
 if x.get("overlap_cluster_count")!=len(x.get("records",[])):errors.append({"code":"OVERLAP_CLUSTER_COUNT_MISMATCH"})
 if x.get("overlapping_registry_record_count")!=sum(r["registry_record_count"] for r in x.get("records",[])):errors.append({"code":"OVERLAPPING_RECORD_COUNT_MISMATCH"})
 if x.get("source_page_occurrence_count")!=sum(r["source_page_occurrence_count"] for r in x.get("records",[])):errors.append({"code":"SOURCE_OCCURRENCE_COUNT_MISMATCH"})
 if not x.get("rho_module_docstring_conflict"):errors.append({"code":"RHO_DOCSTRING_CONFLICT_NOT_RECORDED"})
 if x.get("status")!="SOURCE_MODULE_OVERLAP_CONFIRMED_NO_MERGE":errors.append({"code":"FALSE_REMEDIATION_STATUS"})
 return {"validator":"agent-omega.formula-registry-input-overlap-validation/0.3.59","ok":not errors,"error_count":len(errors),
  "unknown_count":len(unknown),"overlap_cluster_count":len(x.get("records",[])),"overlapping_registry_record_count":x.get("overlapping_registry_record_count"),
  "source_page_occurrence_count":x.get("source_page_occurrence_count"),"primary_equation_registry_count":len(EQUATIONS),
  "rho_module_docstring_conflict":x.get("rho_module_docstring_conflict"),"diagnostics":errors+unknown,
  "limitations":["CI verifies module text and registry metadata, not PDF bytes or semantic intention.","No source rows are removed or merged."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.parse_args()
 r=validate_formula_registry_input_overlap();print(json.dumps(r,ensure_ascii=False,indent=2));raise SystemExit(0 if r["ok"] else 1)
if __name__=="__main__":main()
