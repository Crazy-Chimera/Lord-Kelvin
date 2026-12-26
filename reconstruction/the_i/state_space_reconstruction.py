"""Conservative source-aspect/state-space projection, v0.3.83."""
from __future__ import annotations
import argparse, json
from collections import Counter
from .equation_registry import EQUATIONS
from .layer_registry import LAYER_REGISTRY
from .formula_interface_inventory import build_formula_interface_inventory
from .substrate_ontology_audit_validator import validate_audit as validate_ontology
from .canonical_profile_object_taxonomy_validator import validate_taxonomy

FAMILY_CLASS = {
 "FIELD_DEFINITION":"STATE_OR_FIELD_DEFINITION_CANDIDATE",
 "FIELD_EQUATION":"STATE_OR_FIELD_DEFINITION_CANDIDATE",
 "COST_CONSISTENCY":"FUNCTIONAL_RELATION_CANDIDATE",
 "DEPTH_FUNCTION":"FUNCTIONAL_RELATION_CANDIDATE",
 "COMPOSITE_FUNCTION":"FUNCTIONAL_RELATION_CANDIDATE",
 "PROCESS_RATE":"EVOLUTION_OR_RATE_EXPRESSION_CANDIDATE",
 "DEPTH_DYNAMICS":"EVOLUTION_OR_RATE_EXPRESSION_CANDIDATE",
 "FIELD_DYNAMICS":"EVOLUTION_OR_RATE_EXPRESSION_CANDIDATE",
 "FIELD_GROWTH":"EVOLUTION_OR_RATE_EXPRESSION_CANDIDATE",
 "FUNCTION_FEEDBACK":"EVOLUTION_OR_RATE_EXPRESSION_CANDIDATE",
 "FIELD_FLUX":"OPERATOR_OR_RELATIONAL_EXPRESSION_CANDIDATE",
 "RELATIONAL_CONSTRAINT":"OPERATOR_OR_RELATIONAL_EXPRESSION_CANDIDATE",
 "UNITY_CONDITION":"CONDITION_OR_IDENTITY_CANDIDATE",
 "DEPTH_COMPOSITION":"EVIDENCE_OR_AGGREGATION_EXPRESSION_CANDIDATE",
 "DEPTH_RATIO":"EVIDENCE_COORDINATE_CANDIDATE",
}
PROFILE_OBJECTS = {
 "phi_theory":"FOUNDATIONAL_THEORY",
 "agent_omega":"COLLECTIVE_COMPUTATION_ARCHITECTURE",
 "the_i":"CANDIDATE_PATH_EVALUATOR",
 "prime_omega":"FIVE_PHASE_META_METHOD",
 "architect_omega":"SYMBOLIC_LIMIT_CONCEPT",
 "substrate_star":"IDEAL_TERMINAL_STATE_CONCEPT",
 "the_i_eleven_layer_stack":"SOURCE_LAYER_CATALOGUE",
 "the_i_v037":"LIFECYCLE_MILESTONE",
 "the_i_v038":"LIFECYCLE_MILESTONE",
 "the_i_v039":"LIFECYCLE_MILESTONE",
}
LAYER_ORDER=("PHI","OMEGA","OMEGA2","PHI_OMEGA2","GAMMA","PI","PSI","THETA","RHO","SIGMA","IOTA")

def build_state_space_reconstruction():
 interface=build_formula_interface_inventory()
 formula_rows=[]
 for eq,obs in zip(EQUATIONS,interface["rows"]):
  formula_rows.append({
   "formula_id":eq.equation_id,"layer_id":eq.layer_id,"family":eq.family,
   "source":{"document":eq.source_document,"physical_pdf_page":eq.pdf_page,"section":eq.source_section,"namespace":eq.namespace},
   "literal_expression":eq.expression,
   "ontology_candidate":FAMILY_CLASS.get(eq.family,"UNCLASSIFIED_SOURCE_OCCURRENCE"),
   "lhs_role_candidate":obs["interface_observation"]["left_expression_role_candidate"],
   "semantic_state_variable":"UNKNOWN","mathematical_inputs":"UNKNOWN","mathematical_outputs":"UNKNOWN",
   "type_units_domain_codomain":"UNKNOWN","causal_status":"NOT_ESTABLISHED",
   "independence_status":"NOT_ESTABLISHED","profile_compatibility":"NOT_ASSESSED"})
 aspects=[]
 for entry in LAYER_REGISTRY:
  r=entry.record
  aspects.append({"layer_id":r.layer_id,"glyph":r.source_glyph,"source_document":r.source_document,
   "source_pages":list(r.source_pages),"source_role":r.semantic_role,
   "source_input_candidates":list(entry.source_inputs),"co_definition_candidates":list(entry.co_definition_edges),
   "measurement_status":entry.measurement_status,
   "ontology_status":"UNIFYING_META_ASPECT" if r.layer_id=="IOTA" else "NAMED_ASPECT_NOT_PROVEN_INDEPENDENT_COORDINATE",
   "independent_state_coordinate":"UNKNOWN","numeric_domain":"UNKNOWN","units":"UNKNOWN"})
 return {
  "schema_version":"agent-omega.source-aspect-state-space-reconstruction/0.3.83",
  "status":"CONSERVATIVE_CANDIDATE_MODEL_ONLY",
  "source_formula_count":len(EQUATIONS),"reconstructed_formula_count":len(formula_rows),
  "resolved_state_variable_count":0,"resolved_independent_coordinate_count":0,"resolved_causal_edge_count":0,
  "formula_category_counts":dict(sorted(Counter(x["ontology_candidate"] for x in formula_rows).items())),
  "layer_formula_counts":dict(sorted(Counter(x["layer_id"] for x in formula_rows).items())),
  "source_aspects":aspects,"formula_records":formula_rows,
  "catalogue_ontology":{"source_order":list(LAYER_ORDER),"named_aspect_count":11,
   "foundational_input_aspects_before_iota":10,"iota_role":"UNIFYING_META_ASPECT_OR_WHOLE",
   "iota_integral_input_glyphs":["Φ","Ω","Ω²","ΦΩ²","Γ","Π","Ψ","Θ","Ρ","Σ"],
   "state_vector":"NOT_INSTANTIATED","independent_dimensions":"UNKNOWN",
   "sigma_source_tension":"PRESERVED","rho_sigma_relationship":"DISTINCT_SOURCE_ASPECTS; INDEPENDENCE_UNKNOWN"},
  "profile_object_classes":dict(PROFILE_OBJECTS),
  "profile_policy":"Six conceptual/system objects, one source-aspect catalogue and three THE I lifecycle milestones; none is silently promoted to an executable peer profile.",
  "special_case_guards":{
   "OMEGA2":"Accumulation integral and ODE remain separate source occurrences.",
   "SIGMA":"Σ=∫Ρ dΡ and dΣ/dt=(1/Ρ)dΡ/dt retained without repair.",
   "RHO":"Mutual co-definition is not converted into a directed causal graph.",
   "IOTA":"Ten integration inputs; ΙΩΤΑ is not inserted as an eleventh input.",
   "THE_I":"External R and independent Θ/Ρ/Σ diagnostic bases remain profile-scoped.",
   "SUBSTRATE":"Typed local terminal claims; Ω=0/Ω=∞ and C namespace tensions remain open."},
  "limitations":[
   "Family labels classify source-registry occurrences, not mathematical semantics.",
   "An equation LHS is not proof of a state variable or executable output.",
   "A right-side symbol occurrence is not proof of operational input or causal influence.",
   "Registry input/co-definition candidates are not promoted to causal edges.",
   "No dimensional analysis, symbolic solving, unit inference or empirical validation is performed.",
   "The original THE I v0.3.7 bundle and full first/second chat transcripts are unavailable in the audited repository snapshot."
  ]}

def validate_state_space_reconstruction(data=None):
 data=data if data is not None else build_state_space_reconstruction()
 errors=[]; rows=data.get("formula_records")
 if not isinstance(rows,list) or len(rows)!=len(EQUATIONS): errors.append("FORMULA_COVERAGE_MISMATCH"); rows=rows if isinstance(rows,list) else []
 expected={e.equation_id:e for e in EQUATIONS}; ids=[r.get("formula_id") for r in rows]
 if len(ids)!=len(set(ids)): errors.append("DUPLICATE_FORMULA_ID")
 if set(ids)!=set(expected): errors.append("FORMULA_ID_SET_MISMATCH")
 for r in rows:
  eq=expected.get(r.get("formula_id"))
  if eq and (r.get("literal_expression")!=eq.expression or r.get("layer_id")!=eq.layer_id or r.get("family")!=eq.family): errors.append("SOURCE_LITERAL_OR_METADATA_MISMATCH:"+str(r.get("formula_id")))
  if r.get("semantic_state_variable")!="UNKNOWN": errors.append("UNSUPPORTED_STATE_VARIABLE_ASSERTION:"+str(r.get("formula_id")))
  if r.get("causal_status")!="NOT_ESTABLISHED": errors.append("UNSUPPORTED_CAUSAL_ASSERTION:"+str(r.get("formula_id")))
  if r.get("independence_status")!="NOT_ESTABLISHED": errors.append("UNSUPPORTED_INDEPENDENCE_ASSERTION:"+str(r.get("formula_id")))
  if r.get("ontology_candidate")!=FAMILY_CLASS.get(r.get("family"),"UNCLASSIFIED_SOURCE_OCCURRENCE"): errors.append("FAMILY_CLASSIFICATION_DRIFT:"+str(r.get("formula_id")))
 if data.get("resolved_state_variable_count")!=0: errors.append("RESOLVED_STATE_COUNT_MUST_REMAIN_ZERO")
 if data.get("resolved_independent_coordinate_count")!=0: errors.append("INDEPENDENT_COORDINATE_COUNT_MUST_REMAIN_ZERO")
 if data.get("resolved_causal_edge_count")!=0: errors.append("CAUSAL_EDGE_COUNT_MUST_REMAIN_ZERO")
 o=data.get("catalogue_ontology",{})
 if o.get("named_aspect_count")!=11: errors.append("ELEVEN_NAME_CATALOGUE_MUST_REMAIN")
 if o.get("foundational_input_aspects_before_iota")!=10: errors.append("IOTA_INPUT_COUNT_MUST_REMAIN_TEN")
 if o.get("iota_role")!="UNIFYING_META_ASPECT_OR_WHOLE": errors.append("IOTA_META_ROLE_COLLAPSED")
 if o.get("state_vector")!="NOT_INSTANTIATED": errors.append("UNSUPPORTED_STATE_VECTOR_INSTANTIATION")
 if o.get("independent_dimensions")!="UNKNOWN": errors.append("UNSUPPORTED_DIMENSIONALITY_ASSERTION")
 if data.get("profile_object_classes")!=PROFILE_OBJECTS: errors.append("PROFILE_OBJECT_CLASS_DRIFT")
 upstream=validate_ontology(); taxonomy=validate_taxonomy()
 if not upstream.get("ok"): errors.append("UPSTREAM_ONTOLOGY_AUDIT_INVALID")
 if not taxonomy.get("ok"): errors.append("UPSTREAM_PROFILE_TAXONOMY_INVALID")
 return {"validator":"agent-omega-state-space-reconstruction-validator/0.3.83","ok":not errors,
  "error_count":len(errors),"errors":errors,"formula_count":len(rows),"layer_count":len(data.get("source_aspects",[])),
  "resolved_state_variables":data.get("resolved_state_variable_count"),
  "resolved_independent_coordinates":data.get("resolved_independent_coordinate_count"),
  "resolved_causal_edges":data.get("resolved_causal_edge_count"),
  "ontology_prerequisite_ok":upstream.get("ok"),"profile_taxonomy_prerequisite_ok":taxonomy.get("ok")}

def main():
 p=argparse.ArgumentParser(); p.add_argument("--json",action="store_true"); a=p.parse_args()
 d=build_state_space_reconstruction(); v=validate_state_space_reconstruction(d)
 print(json.dumps({"audit":d,"validation":v} if a.json else v,ensure_ascii=False,indent=2))
 raise SystemExit(0 if v["ok"] else 1)
if __name__=="__main__": main()
