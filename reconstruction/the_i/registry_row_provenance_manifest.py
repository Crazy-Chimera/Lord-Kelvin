"""Row-level source tuple to runtime registry provenance manifest v0.3.68."""
from __future__ import annotations
import argparse,ast,hashlib,json
from collections import Counter
from pathlib import Path
from . import equation_registry as registry
from .registry_import_assembly_audit import COLLECTIONS
ROOT=Path(__file__).resolve().parents[2]
def _module_path(collection,module):
 if collection=="_ROWS":return ROOT/"reconstruction/the_i/equation_registry.py"
 return ROOT/"reconstruction/the_i"/(module.split(".",1)[0]+".py")
def _extract_rows(collection,module,values):
 path=_module_path(collection,module)
 tree=ast.parse(path.read_text(encoding="utf-8"),filename=str(path))
 assignment=None
 for node in tree.body:
  if isinstance(node,ast.Assign):
   targets=node.targets
  elif isinstance(node,ast.AnnAssign):
   targets=[node.target]
  else:continue
  if any(isinstance(t,ast.Name) and t.id==collection for t in targets):
   assignment=node.value;break
 if assignment is None:raise KeyError(f"missing AST assignment: {collection}")
 literal=ast.literal_eval(assignment)
 if not isinstance(literal,tuple):raise TypeError(f"{collection} must be a literal tuple")
 elements=assignment.elts if isinstance(assignment,ast.Tuple) else []
 if len(elements)!=len(literal):raise ValueError(f"{collection} AST row count mismatch")
 rows=[]
 for index,(row,node) in enumerate(zip(literal,elements)):
  if not isinstance(row,tuple):raise TypeError(f"{collection}[{index}] is not a tuple")
  rows.append((row,node.lineno))
 if len(rows)!=len(values):raise ValueError(f"{collection} AST/runtime tuple count mismatch")
 return path,rows
def _json_hash(value):
 raw=json.dumps(value,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode("utf-8")
 return hashlib.sha256(raw).hexdigest()
def build_registry_row_provenance_manifest():
 records=[];collection_summaries=[];offset=0
 for collection,module,values in COLLECTIONS:
  path,rows=_extract_rows(collection,module,values);start=offset
  for index,(row,line) in enumerate(rows):
   if len(row)<7:raise ValueError(f"{collection}[{index}] has incomplete source tuple")
   runtime=registry.EQUATIONS[offset]
   notes=(row[7],) if len(row)>7 and row[7] else ()
   expected={"equation_id":f"{row[0]}.{row[1]}","layer_id":row[0],"family":row[2],
    "expression":row[3],"source_document":registry.DOCS[row[0]],"pdf_page":row[4],
    "source_section":row[5],"namespace":row[6],"notes":notes}
   actual={key:getattr(runtime,key) for key in expected}
   records.append({"registry_offset":offset,"formula_id":expected["equation_id"],
    "collection":collection,"source_module_path":path.relative_to(ROOT).as_posix(),
    "collection_index":index,"source_tuple_line":line,"source_tuple_field_count":len(row),
    "source_tuple_sha256":_json_hash(list(row)),
    "layer_id":row[0],"local_key":row[1],"formula_family":row[2],
    "literal_expression":row[3],"source_document":registry.DOCS[row[0]],
    "physical_pdf_page":row[4],"source_section":row[5],"namespace":row[6],
    "source_note":row[7] if len(row)>7 else None,
    "runtime_equation_matches_source_tuple":actual==expected,
    "runtime_equation_transcription_status":runtime.transcription_status,
    "runtime_equation_interpretation_status":runtime.interpretation_status})
   offset+=1
  subset=records[start:offset]
  collection_summaries.append({"collection":collection,"module_path":path.relative_to(ROOT).as_posix(),
   "registry_start_offset":start,"registry_end_offset_exclusive":offset,"row_count":len(subset),
   "layer_counts":dict(sorted(Counter(r["layer_id"] for r in subset).items())),
   "formula_id_count":len({r["formula_id"] for r in subset}),
   "collection_manifest_sha256":_json_hash(subset)})
 ids=[r["formula_id"] for r in records]
 return {"schema_version":"agent-omega.registry-row-provenance-manifest/0.3.68",
  "status":"ROW_LEVEL_SOURCE_PROVENANCE_ONLY","record_count":len(records),
  "collection_count":len(collection_summaries),"collection_summaries":collection_summaries,
  "layer_counts":dict(sorted(Counter(r["layer_id"] for r in records).items())),
  "unique_formula_id_count":len(set(ids)),"duplicate_formula_ids":sorted(k for k,v in Counter(ids).items() if v>1),
  "runtime_equation_match_count":sum(r["runtime_equation_matches_source_tuple"] for r in records),
  "runtime_equation_mismatch_offsets":[r["registry_offset"] for r in records if not r["runtime_equation_matches_source_tuple"]],
  "manifest_sha256":_json_hash(records),"records":records,
  "policy":["Each row is traced to its literal AST tuple, source module, collection index and physical source line.",
   "The registry offset records the actual _ALL_ROWS concatenation order.",
   "Runtime equality checks the fields used to construct the SourceEquation object, including source notes.",
   "Source PDF page locators are inherited from repository tuples; this is not a new PDF byte extraction.",
   "Provenance equality does not establish mathematical validity, semantic equivalence, author intent or empirical validity.",
   "No source row, formula ID, equation or registry content is modified."]}
def validate_registry_row_provenance_manifest(data=None):
 x=data if data is not None else build_registry_row_provenance_manifest()
 expected=build_registry_row_provenance_manifest();errors=[];unknown=[];records=x.get("records",[])
 if records!=expected["records"]:errors.append({"code":"ROW_PROVENANCE_RECORDS_MISMATCH"})
 for field in ("record_count","collection_count","collection_summaries","layer_counts","unique_formula_id_count",
  "duplicate_formula_ids","runtime_equation_match_count","runtime_equation_mismatch_offsets","manifest_sha256"):
  if x.get(field)!=expected.get(field):errors.append({"code":"ROW_PROVENANCE_SUMMARY_MISMATCH","field":field})
 if x.get("status")!="ROW_LEVEL_SOURCE_PROVENANCE_ONLY":errors.append({"code":"FALSE_SEMANTIC_STATUS"})
 if x.get("record_count")!=490 or len(records)!=490:errors.append({"code":"PRIMARY_REGISTRY_ROW_COUNT_CHANGED"})
 if x.get("unique_formula_id_count")!=490 or x.get("duplicate_formula_ids"):errors.append({"code":"FORMULA_ID_UNIQUENESS_FAILURE"})
 if x.get("runtime_equation_match_count")!=490 or x.get("runtime_equation_mismatch_offsets"):errors.append({"code":"RUNTIME_SOURCE_ROW_MISMATCH"})
 offsets=[r.get("registry_offset") for r in records]
 if offsets!=list(range(len(records))):errors.append({"code":"REGISTRY_OFFSET_SEQUENCE_INVALID"})
 for i,r in enumerate(records):
  if not isinstance(r.get("source_tuple_line"),int) or r["source_tuple_line"]<1:errors.append({"code":"SOURCE_TUPLE_LINE_INVALID","offset":i})
  if not r.get("source_module_path") or not r.get("source_document") or r.get("physical_pdf_page",0)<1:errors.append({"code":"SOURCE_LOCATOR_INCOMPLETE","offset":i})
  unknown.append({"code":"MATHEMATICAL_AND_SEMANTIC_VALIDITY_NOT_ASSESSED","offset":i})
 return {"validator":"agent-omega.registry-row-provenance-validation/0.3.68","ok":not errors,
  "error_count":len(errors),"unknown_count":len(unknown),"record_count":len(records),
  "collection_count":x.get("collection_count"),"unique_formula_id_count":x.get("unique_formula_id_count"),
  "runtime_equation_match_count":x.get("runtime_equation_match_count"),
  "manifest_sha256":x.get("manifest_sha256"),"diagnostics":errors+unknown,
  "limitations":["The manifest proves repository tuple-to-runtime construction correspondence only.",
   "It does not re-extract source PDFs or validate equation semantics, dimensions or empirical claims.",
   "No migration, normalization or canonicalization is performed."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.add_argument("--summary",action="store_true");a=p.parse_args()
 x=build_registry_row_provenance_manifest();v=validate_registry_row_provenance_manifest(x)
 if a.summary:
  output={k:z for k,z in x.items() if k!="records"};output["validation"]=v
 else:output={"manifest":x,"validation":v}
 print(json.dumps(output,ensure_ascii=False,indent=2));raise SystemExit(0 if v["ok"] else 1)
if __name__=="__main__":main()
