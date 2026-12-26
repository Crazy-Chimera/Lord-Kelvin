"""AST-based source tuple identity audit for duplicate formula candidates v0.3.64."""
from __future__ import annotations
import argparse,ast,json
from pathlib import Path
from .equation_registry import EQUATIONS
ROOT=Path(__file__).resolve().parents[2]
OVERLAP=ROOT/"reconstruction/the_i/formula_registry_input_overlap_audit_v0.3.59.json"
DEDUP=ROOT/"reconstruction/the_i/formula_registry_deduplication_proposal_v0.3.60.json"
def _extract_collection(module_path,collection):
 path=ROOT/module_path
 tree=ast.parse(path.read_text(encoding="utf-8"),filename=module_path)
 for node in tree.body:
  if isinstance(node,(ast.Assign,ast.AnnAssign)):
   targets=node.targets if isinstance(node,ast.Assign) else [node.target]
   if any(isinstance(t,ast.Name) and t.id==collection for t in targets):
    value=node.value
    rows=ast.literal_eval(value)
    if not isinstance(rows,tuple):raise ValueError(f"{module_path}:{collection} is not a tuple")
    elements=value.elts if isinstance(value,ast.Tuple) else []
    return [(tuple(row),elements[i].lineno if i<len(elements) else node.lineno) for i,row in enumerate(rows)]
 raise KeyError(f"{collection} not found in {module_path}")
def _origin_record(origin,cluster):
 module=origin["source_module"];collection=origin["module_collection"]
 rows=_extract_collection(module,collection)
 fid=origin["formula_id"]
 if "." not in fid:raise ValueError(f"invalid qualified formula ID: {fid}")
 layer,suffix=fid.split(".",1)
 matches=[]
 for row,line in rows:
  if len(row)<8:continue
  if (row[0],row[1],row[2],row[3],row[4],row[5],row[6])==(
   layer,suffix,origin["formula_family"],cluster["literal_expression"],
   cluster["physical_pdf_page"],origin["source_section"],origin["namespace"]):
   matches.append((row,line))
 if len(matches)!=1:
  return {"formula_id":fid,"source_module":module,"module_collection":collection,
   "match_count":len(matches),"source_row_match":False,"local_key":suffix,"source_row_line":None}
 row,line=matches[0]
 return {"formula_id":fid,"source_module":module,"module_collection":collection,
  "match_count":1,"source_row_match":True,"layer_key":row[0],"local_key":row[1],
  "formula_family":row[2],"literal_expression":row[3],"physical_pdf_page":row[4],
  "source_section":row[5],"namespace":row[6],"source_note":row[7],
  "source_row_line":line,"formula_id_matches_layer_and_local_key":fid==f"{row[0]}.{row[1]}"}
def build_candidate_source_row_identity_audit():
 overlap=json.loads(OVERLAP.read_text(encoding="utf-8"))
 dedup=json.loads(DEDUP.read_text(encoding="utf-8"))
 classes={r["cluster_id"]:r["classification"] for r in dedup["records"]}
 registry=(ROOT/"reconstruction/the_i/equation_registry.py").read_text(encoding="utf-8")
 rule='equation_id=f"{row[0]}.{row[1]}"'
 pairs=[]
 for c in overlap["records"]:
  origins=[_origin_record(o,c) for o in c["formula_origins"]]
  pairs.append({"cluster_id":c["cluster_id"],"source_document":c["source_document"],
   "physical_pdf_page":c["physical_pdf_page"],"literal_expression":c["literal_expression"],
   "deduplication_classification":classes[c["cluster_id"]],"source_page_occurrence_count":c["source_page_occurrence_count"],
   "origins":origins,"local_keys_differ":len({o["local_key"] for o in origins})==2,
   "source_modules_differ":len({o["source_module"] for o in origins})==2,
   "formula_id_construction_rule_present":rule in registry,
   "source_module_docstring_conflict":c["cluster_id"].startswith("RHO-P22-"),
   "canonical_id_decision":"UNKNOWN","migration_decision":"NOT_AUTHORIZED","review_status":"UNREVIEWED"})
 return {"schema_version":"agent-omega.candidate-source-row-identity-audit/0.3.64",
  "status":"SOURCE_TUPLE_IDENTITY_ONLY","primary_registry_count":len(EQUATIONS),
  "candidate_pair_count":len(pairs),"candidate_source_row_count":sum(len(p["origins"]) for p in pairs),
  "source_page_occurrence_count":sum(p["source_page_occurrence_count"] for p in pairs),
  "formula_id_construction_rule":rule,"formula_id_construction_rule_present":rule in registry,
  "local_key_difference_count":sum(p["local_keys_differ"] for p in pairs),
  "source_module_difference_count":sum(p["source_modules_differ"] for p in pairs),
  "deduplication_classification_counts":{k:sum(p["deduplication_classification"]==k for p in pairs) for k in sorted({p["deduplication_classification"] for p in pairs})},
  "pairs":pairs,"policy":["Each candidate origin is traced to one AST-literal tuple in its declared source module collection.",
   "The qualified formula ID is compared to the source tuple's layer/local-key composition.",
   "Distinct local keys and source notes remain intact; no canonical ID is selected.",
   "The source module docstring conflict is recorded but not treated as migration authority.",
   "No formula ID, source row, profile binding or registry entry is changed."]}
def validate_candidate_source_row_identity_audit(data=None):
 x=data if data is not None else build_candidate_source_row_identity_audit()
 expected=build_candidate_source_row_identity_audit();errors=[];unknown=[];pairs=x.get("pairs",[])
 exp={p["cluster_id"]:p for p in expected["pairs"]};ids=[p.get("cluster_id") for p in pairs]
 if len(ids)!=len(set(ids)):errors.append({"code":"DUPLICATE_CANDIDATE_PAIR"})
 if set(ids)!=set(exp):errors.append({"code":"CANDIDATE_PAIR_COVERAGE_MISMATCH"})
 for i,p in enumerate(pairs):
  loc=f"pairs[{i}]";src=exp.get(p.get("cluster_id"))
  if not src:errors.append({"code":"UNKNOWN_CANDIDATE_PAIR","location":loc});continue
  for key in ("source_document","physical_pdf_page","literal_expression","deduplication_classification",
              "source_page_occurrence_count","origins","local_keys_differ","source_modules_differ",
              "formula_id_construction_rule_present","source_module_docstring_conflict"):
   if p.get(key)!=src.get(key):errors.append({"code":"SOURCE_TUPLE_IDENTITY_MISMATCH","location":loc,"field":key})
  if len(p.get("origins",[]))!=2:errors.append({"code":"ORIGIN_PAIR_CARDINALITY_INVALID","location":loc})
  for j,o in enumerate(p.get("origins",[])):
   if o.get("match_count")!=1 or not o.get("source_row_match"):errors.append({"code":"SOURCE_TUPLE_NOT_UNIQUE","location":f"{loc}.origins[{j}]"})
   if not o.get("formula_id_matches_layer_and_local_key"):errors.append({"code":"FORMULA_ID_LOCAL_KEY_MISMATCH","location":f"{loc}.origins[{j}]"})
   if not isinstance(o.get("source_row_line"),int) or o["source_row_line"]<1:errors.append({"code":"SOURCE_ROW_LINE_INVALID","location":f"{loc}.origins[{j}]"})
  if p.get("source_page_occurrence_count")!=1:errors.append({"code":"SOURCE_PAGE_OCCURRENCE_NOT_SINGLE","location":loc})
  if p.get("canonical_id_decision")!="UNKNOWN" or p.get("migration_decision")!="NOT_AUTHORIZED" or p.get("review_status")!="UNREVIEWED":
   errors.append({"code":"PREMATURE_CANONICAL_OR_MIGRATION_DECISION","location":loc})
  unknown.append({"code":"SOURCE_ROW_CANONICAL_ID_REQUIRES_HUMAN_REVIEW","location":loc})
 def total(field):return sum(p[field] for p in pairs)
 def classes():
  out={}
  for p in pairs:out[p["deduplication_classification"]]=out.get(p["deduplication_classification"],0)+1
  return dict(sorted(out.items()))
 for key,actual in (("primary_registry_count",len(EQUATIONS)),("candidate_pair_count",len(pairs)),
  ("candidate_source_row_count",2*len(pairs)),("source_page_occurrence_count",total("source_page_occurrence_count")),
  ("local_key_difference_count",total("local_keys_differ")),("source_module_difference_count",total("source_modules_differ"))):
  if x.get(key)!=actual:errors.append({"code":"SOURCE_TUPLE_SUMMARY_MISMATCH","field":key})
 if x.get("formula_id_construction_rule")!=expected["formula_id_construction_rule"] or x.get("formula_id_construction_rule_present") is not True:
  errors.append({"code":"FORMULA_ID_CONSTRUCTION_RULE_MISMATCH"})
 if x.get("deduplication_classification_counts")!=classes():errors.append({"code":"CANDIDATE_CLASS_COUNTS_MISMATCH"})
 if x.get("status")!="SOURCE_TUPLE_IDENTITY_ONLY":errors.append({"code":"FALSE_MIGRATION_STATE"})
 return {"validator":"agent-omega.candidate-source-row-identity-validation/0.3.64","ok":not errors,
  "error_count":len(errors),"unknown_count":len(unknown),"candidate_pair_count":len(pairs),
  "candidate_source_row_count":2*len(pairs),"primary_registry_count":len(EQUATIONS),
  "local_key_difference_count":total("local_keys_differ"),"source_module_difference_count":total("source_modules_differ"),
  "deduplication_classification_counts":classes(),"diagnostics":errors+unknown,
  "limitations":["AST tuple identity confirms how current source rows generate IDs, not author intent or semantic equivalence.",
   "Source files are inspected as repository text; the PDF source bytes are not re-extracted by CI.",
   "No registry mutation or runtime migration is performed."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.add_argument("--summary",action="store_true");a=p.parse_args()
 x=build_candidate_source_row_identity_audit();v=validate_candidate_source_row_identity_audit(x)
 print(json.dumps({**{k:v for k,v in x.items() if k!="pairs"},"validation":v} if a.summary else {"audit":x,"validation":v},ensure_ascii=False,indent=2))
 raise SystemExit(0 if v["ok"] else 1)
if __name__=="__main__":main()
