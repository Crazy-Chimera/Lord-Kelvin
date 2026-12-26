"""Import-order and row-assembly provenance audit for the unified equation registry v0.3.67."""
from __future__ import annotations
import argparse,ast,hashlib,json
from collections import Counter,defaultdict
from pathlib import Path
from . import equation_registry as registry
COLLECTIONS=(
 ("_ROWS","equation_registry._ROWS",registry._ROWS),
 ("EXTENDED_ROWS","appendix_b_extended_rows.EXTENDED_ROWS",registry.EXTENDED_ROWS),
 ("OMEGA2_APPENDIX_ROWS","appendix_b_omega2_rows.OMEGA2_APPENDIX_ROWS",registry.OMEGA2_APPENDIX_ROWS),
 ("PHI_SOURCE_ROWS","appendix_b_phi_rows.PHI_SOURCE_ROWS",registry.PHI_SOURCE_ROWS),
 ("OMEGA_SOURCE_ROWS","appendix_b_omega_source_rows.OMEGA_SOURCE_ROWS",registry.OMEGA_SOURCE_ROWS),
 ("OMEGA2_SOURCE_ROWS","appendix_b_omega2_source_rows.OMEGA2_SOURCE_ROWS",registry.OMEGA2_SOURCE_ROWS),
 ("PHI_OMEGA2_SOURCE_ROWS","appendix_b_phi_omega2_source_rows.PHI_OMEGA2_SOURCE_ROWS",registry.PHI_OMEGA2_SOURCE_ROWS),
 ("GAMMA_SOURCE_ROWS","appendix_b_gamma_source_rows.GAMMA_SOURCE_ROWS",registry.GAMMA_SOURCE_ROWS),
 ("PI_SOURCE_ROWS","appendix_b_pi_source_rows.PI_SOURCE_ROWS",registry.PI_SOURCE_ROWS),
 ("PSI_SOURCE_ROWS","appendix_b_psi_source_rows.PSI_SOURCE_ROWS",registry.PSI_SOURCE_ROWS),
 ("THETA_SOURCE_ROWS","appendix_b_theta_source_rows.THETA_SOURCE_ROWS",registry.THETA_SOURCE_ROWS),
 ("RHO_SOURCE_ROWS","appendix_b_rho_source_rows.RHO_SOURCE_ROWS",registry.RHO_SOURCE_ROWS),
 ("SIGMA_SOURCE_ROWS","appendix_b_sigma_source_rows.SIGMA_SOURCE_ROWS",registry.SIGMA_SOURCE_ROWS),
 ("IOTA_SOURCE_ROWS","appendix_b_iota_source_rows.IOTA_SOURCE_ROWS",registry.IOTA_SOURCE_ROWS),
)
ROOT=Path(__file__).resolve().parents[2]
REGISTRY_PATH=ROOT/"reconstruction/the_i/equation_registry.py"
def _row_dict(row,index,collection,module):
 if len(row)<7:raise ValueError(f"{collection}[{index}] has fewer than 7 fields")
 return {"collection":collection,"module":module,"collection_index":index,
  "layer_key":row[0],"local_key":row[1],"formula_id":f"{row[0]}.{row[1]}",
  "formula_family":row[2],"literal_expression":row[3],"physical_pdf_page":row[4],
  "source_section":row[5],"namespace":row[6],"source_note":row[7] if len(row)>7 else None,
  "tuple_field_count":len(row)}
def _assembly_expression():
 tree=ast.parse(REGISTRY_PATH.read_text(encoding="utf-8"))
 for node in tree.body:
  if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=="_ALL_ROWS" for t in node.targets):
   names=[]
   def visit(n):
    if isinstance(n,ast.Name):names.append(n.id)
    elif isinstance(n,ast.BinOp) and isinstance(n.op,ast.Add):visit(n.left);visit(n.right)
    else:raise ValueError("Unsupported _ALL_ROWS expression node")
   visit(node.value);return names
 raise KeyError("_ALL_ROWS assignment not found")
def _groups(rows,keyfn):
 groups=defaultdict(list)
 for r in rows:groups[keyfn(r)].append(r)
 return [{ "key":list(k) if isinstance(k,tuple) else k,
  "count":len(v),"origins":[{"collection":r["collection"],"module":r["module"],
   "formula_id":r["formula_id"],"collection_index":r["collection_index"]} for r in v]}
  for k,v in sorted(groups.items(),key=lambda x:str(x[0])) if len(v)>1]
def _compact_groups(groups):
 return [{"key":g["key"],"count":g["count"],"collections":sorted({o["collection"] for o in g["origins"]}),
  "formula_ids":sorted({o["formula_id"] for o in g["origins"]})} for g in groups]
def build_registry_import_assembly_audit():
 rows=[];collections=[]
 for name,module,values in COLLECTIONS:
  start=len(rows);local=[_row_dict(tuple(r),i,name,module) for i,r in enumerate(values)]
  rows.extend(local)
  collections.append({"collection":name,"module":module,"row_count":len(local),
   "start_offset":start,"end_offset_exclusive":len(rows),
   "layer_counts":dict(sorted(Counter(r["layer_key"] for r in local).items())),
   "formula_id_count":len({r["formula_id"] for r in local}),
   "exact_tuple_sha256":hashlib.sha256(json.dumps([list(r) for r in values],ensure_ascii=False,separators=(",",":")).encode()).hexdigest()})
 id_groups=_groups(rows,lambda r:r["formula_id"])
 tuple_groups=_groups(rows,lambda r:(r["layer_key"],r["local_key"],r["formula_family"],r["literal_expression"],r["physical_pdf_page"],r["source_section"],r["namespace"],r["source_note"]))
 occurrence_groups=_groups(rows,lambda r:(r["layer_key"],r["literal_expression"],r["physical_pdf_page"]))
 source_signature_groups=_groups(rows,lambda r:(r["layer_key"],r["literal_expression"],r["physical_pdf_page"],r["source_section"]))
 assembly=_assembly_expression()
 return {"schema_version":"agent-omega.registry-import-assembly-audit/0.3.67",
  "status":"IMPORT_AND_LITERAL_ROW_ASSEMBLY_ONLY",
  "registry_source_order":assembly,"expected_collection_order":[x[0] for x in COLLECTIONS],
  "assembly_order_matches_expected":assembly==[x[0] for x in COLLECTIONS],
  "collection_count":len(collections),"collection_membership":collections,
  "assembled_row_count":len(rows),"runtime_equation_count":len(registry.EQUATIONS),
  "runtime_equation_id_count":len(registry.EQUATIONS_BY_ID),
  "registry_validator_issues":list(registry.validate_equation_registry()),
  "duplicate_formula_id_group_count":len(id_groups),"duplicate_formula_id_groups":id_groups,
  "exact_tuple_duplicate_group_count":len(tuple_groups),"exact_tuple_duplicate_groups":tuple_groups,
  "source_occurrence_multi_collection_group_count":len(occurrence_groups),
  "source_occurrence_multi_collection_groups":occurrence_groups,
  "source_occurrence_multi_collection_summaries":_compact_groups(occurrence_groups),
  "source_signature_multi_collection_group_count":len(source_signature_groups),
  "source_signature_multi_collection_groups":source_signature_groups,
  "source_signature_multi_collection_summaries":_compact_groups(source_signature_groups),
  "primary_registry_expected_count":490,
  "policy":["Collection order is extracted from the literal _ALL_ROWS concatenation in equation_registry.py.",
   "Counts and collision groups are computed from currently imported Python tuple objects.",
   "A repeated formula ID or source signature is an assembly fact, not a semantic-equivalence or duplicate-error verdict.",
   "Exact tuple equality is literal equality of all stored tuple fields; it does not prove source intent.",
   "The runtime EQUATIONS_BY_ID dictionary cardinality is reported separately because dictionary construction can overwrite duplicate IDs.",
   "No collection, source row, formula ID, equation or registry entry is modified."]}
def validate_registry_import_assembly_audit(data=None):
 x=data if data is not None else build_registry_import_assembly_audit()
 expected=build_registry_import_assembly_audit();errors=[];unknown=[]
 scalar=("registry_source_order","expected_collection_order","assembly_order_matches_expected","collection_count",
  "collection_membership","assembled_row_count","runtime_equation_count","runtime_equation_id_count",
  "registry_validator_issues","duplicate_formula_id_group_count","duplicate_formula_id_groups",
  "exact_tuple_duplicate_group_count","exact_tuple_duplicate_groups",
  "source_occurrence_multi_collection_group_count","source_occurrence_multi_collection_groups",
  "source_signature_multi_collection_group_count","source_signature_multi_collection_groups",
  "source_occurrence_multi_collection_summaries","source_signature_multi_collection_summaries",
  "primary_registry_expected_count")
 for field in scalar:
  if x.get(field)!=expected.get(field):errors.append({"code":"ASSEMBLY_AUDIT_RECOMPUTATION_MISMATCH","field":field})
 if x.get("status")!="IMPORT_AND_LITERAL_ROW_ASSEMBLY_ONLY":errors.append({"code":"FALSE_SEMANTIC_STATUS"})
 if x.get("assembled_row_count")!=x.get("runtime_equation_count"):errors.append({"code":"ASSEMBLED_RUNTIME_COUNT_MISMATCH"})
 if x.get("runtime_equation_count")!=490:errors.append({"code":"PRIMARY_REGISTRY_CARDINALITY_CHANGED"})
 if x.get("runtime_equation_id_count")!=x.get("runtime_equation_count"):errors.append({"code":"FORMULA_ID_INDEX_CARDINALITY_MISMATCH"})
 if not x.get("assembly_order_matches_expected"):errors.append({"code":"IMPORT_ORDER_MISMATCH"})
 for group in x.get("source_occurrence_multi_collection_groups",[]):
  unknown.append({"code":"SOURCE_OCCURRENCE_COLLECTION_ROLE_REQUIRES_REVIEW","key":group["key"]})
 for group in x.get("duplicate_formula_id_groups",[]):
  unknown.append({"code":"DUPLICATE_FORMULA_ID_ROLE_REQUIRES_REVIEW","key":group["key"]})
 return {"validator":"agent-omega.registry-import-assembly-validation/0.3.67","ok":not errors,
  "error_count":len(errors),"unknown_count":len(unknown),"collection_count":x.get("collection_count"),
  "assembled_row_count":x.get("assembled_row_count"),"runtime_equation_count":x.get("runtime_equation_count"),
  "runtime_equation_id_count":x.get("runtime_equation_id_count"),
  "duplicate_formula_id_group_count":x.get("duplicate_formula_id_group_count"),
  "exact_tuple_duplicate_group_count":x.get("exact_tuple_duplicate_group_count"),
  "source_occurrence_multi_collection_group_count":x.get("source_occurrence_multi_collection_group_count"),
  "diagnostics":errors+unknown,
  "limitations":["This is repository import and literal tuple assembly inspection, not semantic deduplication.",
   "It does not prove runtime consumers, execution reachability, author intent or PDF byte-level identity.",
   "No mathematical, dimensional or empirical validity is inferred."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.add_argument("--summary",action="store_true");a=p.parse_args()
 x=build_registry_import_assembly_audit();v=validate_registry_import_assembly_audit(x)
 print(json.dumps({**{k:z for k,z in x.items() if not k.endswith("_groups")},"validation":v} if a.summary else {"audit":x,"validation":v},ensure_ascii=False,indent=2))
 raise SystemExit(0 if v["ok"] else 1)
if __name__=="__main__":main()
