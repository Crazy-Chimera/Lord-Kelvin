"""Source-to-parameter coverage and formula interface audit (v0.3.81).

Coverage is documentary and syntactic. A candidate alias is not an approved binding;
absence of a binding record is not proof that a source formula lacks parameters.
"""
from __future__ import annotations
import json
from collections import Counter,defaultdict
from pathlib import Path
from .equation_registry import EQUATIONS,validate_equation_registry

ROOT=Path(__file__).resolve().parent
PARAMETERS=ROOT/"profile_parameter_registry_proposal.json"
BINDINGS=ROOT/"formula_binding_reconciliation_proposal.json"
MANIFEST=ROOT/"source_document_manifest_v0.3.50.json"
LAYER_REGISTRY=ROOT/"layer_registry.py"

def _load(path):
 return json.loads(Path(path).read_text(encoding="utf-8"))

def _key(row):
 return ":".join(str(row.get(k,"")) for k in ("profile_id","namespace","parameter_id"))

def build_source_parameter_coverage(parameter_data=None,binding_data=None,manifest_data=None,equations=None):
 params=parameter_data if parameter_data is not None else _load(PARAMETERS)
 bindings=binding_data if binding_data is not None else _load(BINDINGS)
 manifest=manifest_data if manifest_data is not None else _load(MANIFEST)
 eqs=list(EQUATIONS if equations is None else equations)
 eq_by_id={e.equation_id:e for e in eqs}
 errors=[];unknown=[]
 if len(eq_by_id)!=len(eqs):errors.append("DUPLICATE_SOURCE_EQUATION_ID")
 registry_issues=list(validate_equation_registry()) if equations is None else []
 errors.extend("EQUATION_REGISTRY:"+x for x in registry_issues)
 layer_ids={e.layer_id for e in eqs}
 expected_layers={"PHI","OMEGA","OMEGA2","PHI_OMEGA2","GAMMA","PI","PSI","THETA","RHO","SIGMA","IOTA"}
 if layer_ids!=expected_layers:errors.append("SOURCE_EQUATION_LAYER_SET_MISMATCH")
 docs={d.get("document_id"):d for d in manifest.get("documents",[])}
 primary={k:v for k,v in docs.items() if k in expected_layers and v.get("corpus_role")=="PRIMARY_LAYER_SOURCE"}
 if set(primary)!=expected_layers:errors.append("PRIMARY_DOCUMENT_MANIFEST_LAYER_COVERAGE_MISMATCH")
 for layer in expected_layers:
  doc=docs.get(layer,{})
  allowed_names={doc.get("filename"),*doc.get("source_filename_aliases",[])}
  rows=[e for e in eqs if e.layer_id==layer]
  if any(e.source_document not in allowed_names for e in rows):
   errors.append("EQUATION_DOCUMENT_BINDING_MISMATCH:"+layer)
  if any(e.pdf_page<1 or e.pdf_page>doc.get("page_count",0) for e in rows):
   errors.append("EQUATION_PAGE_OUT_OF_MANIFEST_RANGE:"+layer)
 p_rows=params.get("records",[])
 b_rows=bindings.get("records",[])
 p_keys=[_key(r) for r in p_rows]
 b_keys=[r.get("parameter_key") for r in b_rows]
 if len(p_keys)!=len(set(p_keys)):errors.append("DUPLICATE_PARAMETER_COMPOSITE_KEY")
 if set(p_keys)!=set(b_keys) or len(b_keys)!=len(set(b_keys)):errors.append("PARAMETER_BINDING_PROPOSAL_COVERAGE_MISMATCH")
 b_by_key={r.get("parameter_key"):r for r in b_rows}
 parameter_audit=[]
 formula_refs=defaultdict(list)
 status_counts=Counter()
 for row in p_rows:
  key=_key(row);binding=b_by_key.get(key,{})
  status=binding.get("status","MISSING_BINDING_REVIEW_RECORD")
  if binding.get("approved") is True:errors.append("UNSUPPORTED_APPROVED_PARAMETER_FORMULA_BINDING:"+key)
  candidate=binding.get("candidate_formula_id")
  target=eq_by_id.get(candidate) if candidate else None
  if status=="CANDIDATE_ALIAS_REQUIRES_REVIEW":
   if target is None:errors.append("CANDIDATE_FORMULA_NOT_IN_SOURCE_REGISTRY:"+key)
   else:
    if target.source_document!=binding.get("source_document") or target.pdf_page!=binding.get("physical_pdf_page"):
     errors.append("CANDIDATE_FORMULA_SOURCE_LOCATOR_MISMATCH:"+key)
    formula_refs[candidate].append(key)
  elif candidate is not None:
   errors.append("UNRESOLVED_PARAMETER_HAS_CANDIDATE_FORMULA:"+key)
  status_counts[status]+=1
  parameter_audit.append({
   "parameter_key":key,"owner":row.get("profile_id"),"namespace":row.get("namespace"),
   "parameter_id":row.get("parameter_id"),"declared_formula_id":row.get("formula_id"),
   "candidate_formula_id":candidate,"binding_status":status,
   "candidate_target_exists":target is not None,
   "approved":binding.get("approved",False) is True,
   "source_document":row.get("source_ref",{}).get("source_id"),
   "source_locator":row.get("source_ref",{}).get("locator"),
  })
  if status!="CANDIDATE_ALIAS_REQUIRES_REVIEW":
   unknown.append({"code":"PARAMETER_FORMULA_BINDING_UNRESOLVED","parameter_key":key,"status":status})
 # Exact parameter formula IDs are counted separately from candidate aliases.
 exact_formula_refs=defaultdict(list)
 for row in p_rows:
  fid=row.get("formula_id")
  if fid in eq_by_id:exact_formula_refs[fid].append(_key(row))
 # Formula inventory coverage: no inferred parameter is assigned to an equation.
 formula_audit=[]
 layer_counts=Counter()
 formula_status_counts=Counter()
 for eq in eqs:
  exact=exact_formula_refs.get(eq.equation_id,[])
  candidates=formula_refs.get(eq.equation_id,[])
  if exact and candidates:state="EXACT_AND_CANDIDATE_REFERENCES"
  elif exact:state="EXACT_PARAMETER_FORMULA_REFERENCE"
  elif candidates:state="UNAPPROVED_CANDIDATE_ALIAS_REFERENCE"
  else:state="NO_EXPLICIT_PARAMETER_BINDING_EVIDENCE"
  formula_status_counts[state]+=1;layer_counts[eq.layer_id]+=1
  formula_audit.append({
   "formula_id":eq.equation_id,"layer_id":eq.layer_id,"family":eq.family,
   "source_document":eq.source_document,"physical_pdf_page":eq.pdf_page,
   "namespace":eq.namespace,"parameter_binding_state":state,
   "exact_parameter_keys":exact,"candidate_parameter_keys":candidates,
   "interpretation":"NO_SEMANTIC_OR_CAUSAL_INFERENCE",
  })
 # The source document count and equation counts are descriptive, not coverage scores.
 unresolved_formula_rows=[r["formula_id"] for r in formula_audit if r["parameter_binding_state"]=="NO_EXPLICIT_PARAMETER_BINDING_EVIDENCE"]
 return {
  "validator":"agent-omega-source-parameter-coverage/0.3.81",
  "ok":not errors,"error_count":len(errors),"errors":errors,
  "source_equation_count":len(eqs),"unique_formula_id_count":len(eq_by_id),
  "primary_layer_count":len(primary),"primary_document_count":len(docs),
  "parameter_binding_count":len(p_rows),"parameter_review_record_count":len(b_rows),
  "parameter_binding_status_counts":dict(sorted(status_counts.items())),
  "candidate_aliases_unapproved":sum(1 for r in b_rows if r.get("status")=="CANDIDATE_ALIAS_REQUIRES_REVIEW"),
  "approved_parameter_formula_bindings":sum(1 for r in b_rows if r.get("approved") is True),
  "formula_parameter_reference_state_counts":dict(sorted(formula_status_counts.items())),
  "layer_formula_counts":dict(sorted(layer_counts.items())),
  "no_explicit_parameter_binding_formula_count":len(unresolved_formula_rows),
  "unknown_count":len(unknown),
  "unknown_examples":unknown[:30],
  "status":"SOURCE_LOCATOR_AND_EXPLICIT_BINDING_COVERAGE_ONLY",
  "policies":[
   "A candidate alias remains unapproved and is not an executable interface.",
   "No explicit binding is not interpreted as a missing semantic parameter.",
   "Shared glyphs and lexical co-occurrence do not establish type, role, direction, dependency or causality.",
   "All input/output signatures, units, domains, codomains and operator contracts remain UNKNOWN unless independently established.",
   "The equation inventory is not modified."
  ],
  "parameter_bindings":parameter_audit,
  "formula_inventory":formula_audit,
 }

def validate_source_parameter_coverage(**kwargs):
 result=build_source_parameter_coverage(**kwargs)
 return {k:v for k,v in result.items() if k not in ("parameter_bindings","formula_inventory")}

if __name__=="__main__":
 print(json.dumps(validate_source_parameter_coverage(),ensure_ascii=False,indent=2))
 raise SystemExit(0 if validate_source_parameter_coverage()["ok"] else 1)
