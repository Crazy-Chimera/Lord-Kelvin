"""Layer-level source-transition evidence audit (v0.3.84)."""
from __future__ import annotations
import argparse, json
from collections import Counter, defaultdict
from .cross_formula_dependency_graph import build_dependency_graph, validate_dependency_graph
from .equation_registry import EQUATIONS
from .evolution_contrast_register import build_evolution_contrast_register, validate_evolution_contrast_register
from .layer_registry import LAYER_REGISTRY
from .substrate_ontology_audit_validator import validate_audit as validate_ontology

LAYER_IDS=tuple(x.record.layer_id for x in LAYER_REGISTRY)
IOTA_INPUTS=("PHI","OMEGA","OMEGA2","PHI_OMEGA2","GAMMA","PI","PSI","THETA","RHO","SIGMA")
TRANSITION_FAMILIES={"PROCESS_RATE","FIELD_DYNAMICS","FIELD_GROWTH","DEPTH_DYNAMICS","FUNCTION_FEEDBACK"}

def build_layer_transition_evidence_audit():
 graph=build_dependency_graph(); nodes={n["formula_id"]:n for n in graph["nodes"]}
 formula_edges=defaultdict(list)
 for edge in graph["edges"]:
  a=nodes[edge["source_formula_id"]]["layer_id"]; b=nodes[edge["target_formula_id"]]["layer_id"]
  formula_edges[(a,b)].append(edge)
 evolution=build_evolution_contrast_register(); by_layer=defaultdict(list)
 for row in evolution["records"]:
  if row["family"] in TRANSITION_FAMILIES: by_layer[row["layer_id"]].append(row)
 input_pairs=set(); co_pairs=set(); layer_rows=[]
 for entry in LAYER_REGISTRY:
  rec=entry.record
  input_pairs.update((x,rec.layer_id) for x in entry.source_inputs)
  co_pairs.update(tuple(sorted((rec.layer_id,x))) for x in entry.co_definition_edges)
  layer_rows.append({
   "layer_id":rec.layer_id,"glyph":rec.source_glyph,"source_document":rec.source_document,
   "source_pages":list(rec.source_pages),"source_role":rec.semantic_role,
   "registry_input_candidates":list(entry.source_inputs),"co_definition_candidates":list(entry.co_definition_edges),
   "transition_formula_ids":sorted(x["formula_id"] for x in by_layer[rec.layer_id]),
   "transition_formula_families":dict(sorted(Counter(x["family"] for x in by_layer[rec.layer_id]).items())),
   "transition_expression_status":"SOURCE_EVOLUTION_OCCURRENCES_ONLY" if by_layer[rec.layer_id] else "NO_MATCHING_REGISTRY_FAMILY",
   "state_variable":"UNKNOWN","causal_role":"NOT_ESTABLISHED"})
 input_pairs.update((x,"IOTA") for x in IOTA_INPUTS)
 matrix=[]
 for a in LAYER_IDS:
  for b in LAYER_IDS:
   matrix.append({"source_aspect_candidate":a,"dependent_aspect_candidate":b,
    "registry_input_candidate":(a,b) in input_pairs,
    "co_definition_pair_candidate":tuple(sorted((a,b))) in co_pairs if a!=b else False,
    "formula_candidate_edge_count":len(formula_edges[(a,b)]),
    "cross_layer_formula_candidate_edge_count":len(formula_edges[(a,b)]) if a!=b else 0,
    "causal_dependency":"UNKNOWN","transition_semantics":"NOT_ESTABLISHED"})
 inputs=[]
 for a,b in sorted(input_pairs):
  dep=next(x for x in LAYER_REGISTRY if x.record.layer_id==b)
  inputs.append({"source_aspect":a,"dependent_aspect":b,
   "relation_kind":"UNIFYING_INTEGRAL_INPUT_CANDIDATE" if b=="IOTA" else "REGISTRY_SOURCE_INPUT_CANDIDATE",
   "evidence_document":dep.record.source_document,"evidence_pages":list(dep.record.source_pages),
   "evidence_basis":"IOTA_TEN_INPUT_SOURCE_ROLE" if b=="IOTA" else "LAYER_REGISTRY_SOURCE_INPUTS",
   "directionality":"INPUT_ROLE_ONLY_NOT_CAUSAL_DIRECTION","causal_status":"NOT_ESTABLISHED"})
 rho=next(x for x in LAYER_REGISTRY if x.record.layer_id=="RHO")
 co_defs=[{"owner_registry_layer":"RHO","related_aspect_pair":[a,b],
  "evidence_document":rho.record.source_document,"evidence_pages":list(rho.record.source_pages),
  "relation_kind":"MUTUAL_CO_DEFINITION_CANDIDATE",
  "directionality":"MUTUAL_RELATIONAL_NOT_DIRECTED_CAUSAL","causal_status":"NOT_ESTABLISHED"}
  for a,b in sorted(co_pairs)]
 cross=sum(len(v) for (a,b),v in formula_edges.items() if a!=b)
 return {"schema_version":"agent-omega.layer-transition-evidence-audit/0.3.84",
  "status":"SOURCE_RELATIONSHIP_EVIDENCE_AUDIT_ONLY","layer_count":len(LAYER_IDS),
  "pair_matrix_row_count":len(matrix),"registry_input_candidate_count":len(inputs),
  "mutual_co_definition_pair_count":len(co_defs),
  "evolution_formula_count":sum(len(v) for v in by_layer.values()),
  "cross_layer_formula_candidate_edge_count":cross,
  "resolved_causal_edge_count":0,"resolved_state_transition_count":0,
  "layer_rows":layer_rows,"pair_matrix":matrix,
  "registry_input_candidates":inputs,"mutual_co_definition_candidates":co_defs,
  "formula_graph_scope":{"source_formula_count":len(EQUATIONS),"candidate_edge_count":len(graph["edges"]),
   "cross_layer_candidate_edge_count":cross,
   "scope_note":"The lexical/function/derivative/integral candidate rules are layer-scoped; zero cross-layer edges is a graph-scope fact, not evidence that cross-layer relations do not exist."},
  "iota_integration":{"input_aspects":list(IOTA_INPUTS),"input_count":10,
   "iota_is_input_to_own_integral":False,"status":"SOURCE_ROLE_OBSERVATION_NOT_EXECUTABLE_INTERFACE"},
  "interpretation_rules":{
   "registry_input_candidates":"Registry input-role notation is not converted into causal edges.",
   "rho_co_definition":"Mutual co-definition remains relational evidence, not directed causality.",
   "evolution_records":"Derivative/evolution expressions are not proof of state transitions or valid ODEs.",
   "formula_graph":"Existing edges remain lexical/source-note candidates with unresolved semantics.",
   "missing_relation":"No recorded relation is not proof of absence."},
  "limitations":[
   "Layer-registry input fields are candidates, not independently proven computational inputs.",
   "IOTA integration domain, measure, bounds, types and units remain unspecified.",
   "Evolution formula occurrence does not establish a state variable or executable transition.",
   "No cross-layer causal, temporal, computational or information-flow graph is inferred.",
   "No symbolic calculus, dimensional analysis, solver, empirical validation or profile conversion is performed."]}

def validate_layer_transition_evidence_audit(data=None):
 d=data if data is not None else build_layer_transition_evidence_audit(); errors=[]
 if d.get("layer_count")!=11: errors.append("LAYER_COUNT_MISMATCH")
 matrix=d.get("pair_matrix")
 if not isinstance(matrix,list) or len(matrix)!=121:
  errors.append("PAIR_MATRIX_MUST_CONTAIN_121_ROWS"); matrix=matrix if isinstance(matrix,list) else []
 expected={(a,b) for a in LAYER_IDS for b in LAYER_IDS}
 actual=[(x.get("source_aspect_candidate"),x.get("dependent_aspect_candidate")) for x in matrix]
 if len(actual)!=len(set(actual)) or set(actual)!=expected: errors.append("PAIR_MATRIX_COVERAGE_OR_UNIQUENESS_FAILURE")
 for i,x in enumerate(matrix):
  if x.get("causal_dependency")!="UNKNOWN": errors.append(f"UNSUPPORTED_CAUSAL_RESOLUTION:{i}")
  if x.get("transition_semantics")!="NOT_ESTABLISHED": errors.append(f"UNSUPPORTED_TRANSITION_RESOLUTION:{i}")
 expected_inputs={(s,e.record.layer_id) for e in LAYER_REGISTRY for s in e.source_inputs}
 expected_inputs.update((s,"IOTA") for s in IOTA_INPUTS)
 inputs=d.get("registry_input_candidates",[])
 actual_inputs={(x.get("source_aspect"),x.get("dependent_aspect")) for x in inputs}
 if actual_inputs!=expected_inputs: errors.append("SOURCE_INPUT_CANDIDATE_SET_MISMATCH")
 if any(x.get("causal_status")!="NOT_ESTABLISHED" for x in inputs): errors.append("INPUT_CANDIDATE_PROMOTED_TO_CAUSAL")
 expected_co={tuple(sorted(("RHO",x))) for x in ("PHI","OMEGA","OMEGA2","PHI_OMEGA2","GAMMA","PI","PSI","THETA")}
 co=d.get("mutual_co_definition_candidates",[])
 actual_co={tuple(x.get("related_aspect_pair",[])) for x in co}
 if actual_co!=expected_co: errors.append("RHO_CO_DEFINITION_SET_MISMATCH")
 if any(x.get("directionality")!="MUTUAL_RELATIONAL_NOT_DIRECTED_CAUSAL" or x.get("causal_status")!="NOT_ESTABLISHED" for x in co):
  errors.append("CO_DEFINITION_PROMOTED_TO_DIRECTED_CAUSAL")
 iota=d.get("iota_integration",{})
 if iota.get("input_count")!=10 or iota.get("input_aspects")!=list(IOTA_INPUTS): errors.append("IOTA_TEN_INPUT_BOUNDARY_MISMATCH")
 if iota.get("iota_is_input_to_own_integral") is not False: errors.append("IOTA_SELF_INPUT_INSERTED")
 if d.get("resolved_causal_edge_count")!=0: errors.append("RESOLVED_CAUSAL_EDGE_COUNT_MUST_REMAIN_ZERO")
 if d.get("resolved_state_transition_count")!=0: errors.append("RESOLVED_STATE_TRANSITION_COUNT_MUST_REMAIN_ZERO")
 if not validate_dependency_graph().get("ok"): errors.append("UPSTREAM_FORMULA_GRAPH_INVALID")
 if not validate_evolution_contrast_register().get("ok"): errors.append("UPSTREAM_EVOLUTION_REGISTER_INVALID")
 if not validate_ontology().get("ok"): errors.append("UPSTREAM_ONTOLOGY_AUDIT_INVALID")
 return {"validator":"agent-omega.layer-transition-evidence-validation/0.3.84","ok":not errors,
  "error_count":len(errors),"errors":errors,"layer_count":d.get("layer_count"),
  "pair_matrix_rows":len(matrix),"input_candidate_count":len(inputs),"co_definition_pair_count":len(co),
  "evolution_formula_count":d.get("evolution_formula_count"),
  "cross_layer_formula_candidate_edge_count":d.get("cross_layer_formula_candidate_edge_count"),
  "resolved_causal_edges":d.get("resolved_causal_edge_count"),
  "resolved_state_transitions":d.get("resolved_state_transition_count"),
  "upstream_formula_graph_ok":True if not "UPSTREAM_FORMULA_GRAPH_INVALID" in errors else False,
  "upstream_evolution_register_ok":True if not "UPSTREAM_EVOLUTION_REGISTER_INVALID" in errors else False,
  "upstream_ontology_ok":True if not "UPSTREAM_ONTOLOGY_AUDIT_INVALID" in errors else False}

def main():
 p=argparse.ArgumentParser(); p.add_argument("--json",action="store_true"); p.add_argument("--summary",action="store_true"); a=p.parse_args()
 d=build_layer_transition_evidence_audit(); v=validate_layer_transition_evidence_audit(d)
 out={k:x for k,x in d.items() if k not in {"pair_matrix","layer_rows","registry_input_candidates","mutual_co_definition_candidates"}} if a.summary else {"audit":d,"validation":v}
 print(json.dumps(out,ensure_ascii=False,indent=2)); raise SystemExit(0 if v["ok"] else 1)
if __name__=="__main__": main()
