"""Conservative parameter provenance and formula-binding audit v0.3.45."""
from __future__ import annotations
import argparse,json,re
from collections import defaultdict,Counter
from pathlib import Path
from .equation_registry import EQUATIONS
REGISTRY_PATH=Path(__file__).with_name("profile_parameter_registry_proposal.json")
TOKEN_RE=re.compile(r"(?<![\\w])(?:ΙΩΤΑ|ΦΩ²|Ω²|Φ|Ω|Γ|Π|Ψ|Θ|Ρ|Σ|Α|R|C|S|I|A|M|P|D|E|K|V|U|F|J|L|T|G|c|η|λ|α|β|γ)(?![\\w])")
def _key(r): return ":".join(str(r.get(k,"")) for k in ("profile_id","namespace","parameter_id"))
def _locator_quality(loc):
 if not loc:return "UNAVAILABLE"
 low=loc.lower()
 if "unavailable" in low:return "PARTIAL_OR_UNAVAILABLE"
 if re.search(r"pdf p{1,2}\\.?\\s*\\d+",low):return "PAGE_LOCATED"
 if "§" in loc or "chapter" in low:return "SECTION_LOCATED"
 return "COARSE_OR_UNVERIFIED"
def build_parameter_provenance_audit(registry=None):
 data=registry if registry is not None else json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
 formulas={e.equation_id:e for e in EQUATIONS};raw=data.get("records",[]);keys={_key(r) for r in raw}
 rows=[];glyphs=defaultdict(list)
 for r in raw:
  key=_key(r);src=r.get("source_ref") or {};eq=formulas.get(r.get("formula_id"));glyph=r.get("glyph","")
  hits=[m.group(0) for m in TOKEN_RE.finditer(eq.expression)] if eq else []
  hits=[h for h in hits if h==glyph]
  deps=[]
  for dep in r.get("derivation_dependencies",[]):
   deps.append({"declared_reference":dep,"target_exists":dep in keys,
    "relationship_status":"DECLARED_DEPENDENCY_UNVERIFIED" if dep in keys else "DANGLING_DECLARED_REFERENCE"})
  item={"parameter_key":key,"profile_id":r.get("profile_id"),"namespace":r.get("namespace"),
   "parameter_id":r.get("parameter_id"),"glyph":glyph,"formula_id":r.get("formula_id"),
   "formula_binding":{"status":"RESOLVED_TO_EQUATION_REGISTRY" if eq else "UNRESOLVED_IN_EQUATION_REGISTRY",
    "source_document":eq.source_document if eq else None,"physical_pdf_page":eq.pdf_page if eq else None,
    "literal_expression":eq.expression if eq else None},
   "source_provenance":{"source_id":src.get("source_id"),"authority":src.get("authority"),
    "locator":src.get("locator"),"locator_quality":_locator_quality(src.get("locator"))},
   "value_evidence":{"value_class":r.get("value_class"),"value":r.get("value"),
    "semantic_status":r.get("semantic_status"),"validation_state":r.get("validation_state")},
   "literal_glyph_occurrence":{"matched_in_bound_formula":bool(hits),"match_count":len(hits),"interpretation":"LEXICAL_MATCH_ONLY"},
   "declared_derivation_dependencies":deps,
   "contract_completeness":{f:("SPECIFIED" if r.get(f) is not None else "UNKNOWN") for f in ("units","domain","codomain","normalization","calibration")},
   "policies":{f:r.get(f) for f in ("missing_policy","zero_policy","negative_policy","non_finite_policy")},
   "conversion":{"approved":bool((r.get("conversion") or {}).get("approved")),
    "evidence_refs":(r.get("conversion") or {}).get("evidence_refs",[]),"status":"NOT_APPROVED"}}
  rows.append(item);glyphs.setdefault(glyph,[]).append(item)
 collisions=[]
 for glyph,items in sorted(glyphs.items()):
  identities={(x["profile_id"],x["namespace"],x["parameter_id"]) for x in items}
  if len(identities)>1:collisions.append({"glyph":glyph,"parameter_keys":[x["parameter_key"] for x in items],
   "distinct_profile_namespace_identities":len(identities),"identity_status":"NOT_ESTABLISHED_BY_GLYPH",
   "conversion_status":"PROHIBITED_WITHOUT_EXPLICIT_EVIDENCE"})
 return {"schema_version":"agent-omega.parameter-provenance-audit/0.3.45","status":"PROVENANCE_AND_BINDING_AUDIT_ONLY",
  "registry_record_count":len(raw),"audit_row_count":len(rows),"equation_registry_count":len(EQUATIONS),
  "formula_binding_counts":dict(sorted(Counter(x["formula_binding"]["status"] for x in rows).items())),
  "source_locator_quality_counts":dict(sorted(Counter(x["source_provenance"]["locator_quality"] for x in rows).items())),
  "value_class_counts":dict(sorted(Counter(x["value_evidence"]["value_class"] for x in rows).items())),
  "explicit_dependency_reference_count":sum(len(x["declared_derivation_dependencies"]) for x in rows),
  "unresolved_dependency_reference_count":sum(not d["target_exists"] for x in rows for d in x["declared_derivation_dependencies"]),
  "glyph_collision_group_count":len(collisions),"glyph_collision_groups":collisions,"records":rows,
  "policies":{"formula_binding":"Exact formula ID only; no fuzzy binding.",
   "glyph_identity":"Same glyph across profile/namespace does not establish same parameter or compatible units.",
   "dependency":"Declared dependencies remain unverified declarations, not proven derivations.",
   "targets":"TARGET values are design targets, not source state values.",
   "authority":"Primary PDFs, repository artifacts and chat snapshots remain distinct evidence classes.",
   "conversion":"No cross-profile conversion is approved by lexical coincidence."},
  "limitations":["Consumes existing registries; no PDF or complete-chat re-extraction.",
   "Locator quality is syntactic classification, not independent source verification.",
   "Glyph match is not semantic binding or proof of function input.",
   "No unit algebra, symbolic derivation, numerical evaluation, empirical validation or profile conversion."]}
def validate_parameter_provenance_audit(data=None):
 x=data if data is not None else build_parameter_provenance_audit();errors=[];unknown=[];rows=x.get("records")
 if not isinstance(rows,list):return {"validator":"agent-omega-parameter-provenance-validation/0.3.45","ok":False,"error_count":1,"unknown_count":0,"diagnostics":[{"code":"RECORDS_NOT_LIST"}]}
 expected=json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))["records"];keys={_key(r) for r in expected};actual=[r.get("parameter_key") for r in rows]
 if len(actual)!=len(set(actual)):errors.append({"code":"DUPLICATE_PARAMETER_KEY"})
 if set(actual)!=keys:errors.append({"code":"PARAMETER_REGISTRY_COVERAGE_MISMATCH"})
 for i,r in enumerate(rows):
  loc=f"records[{i}]"
  if r.get("formula_binding",{}).get("status") not in {"RESOLVED_TO_EQUATION_REGISTRY","UNRESOLVED_IN_EQUATION_REGISTRY"}:errors.append({"code":"INVALID_FORMULA_BINDING_STATUS","location":loc})
  if r.get("literal_glyph_occurrence",{}).get("interpretation")!="LEXICAL_MATCH_ONLY":errors.append({"code":"GLYPH_MATCH_OVERCLAIM","location":loc})
  if r.get("conversion",{}).get("approved") or r.get("conversion",{}).get("status")!="NOT_APPROVED":errors.append({"code":"UNSUPPORTED_CONVERSION_APPROVAL","location":loc})
  for f,v in r.get("contract_completeness",{}).items():
   if v=="UNKNOWN":unknown.append({"code":"PARAMETER_CONTRACT_UNKNOWN","location":loc+"."+f})
  for dep in r.get("declared_derivation_dependencies",[]):
   if dep.get("relationship_status")!="DECLARED_DEPENDENCY_UNVERIFIED":errors.append({"code":"DEPENDENCY_OVERCLAIM","location":loc})
 if x.get("registry_record_count")!=len(rows) or x.get("audit_row_count")!=len(rows):errors.append({"code":"AUDIT_COUNT_MISMATCH"})
 if x.get("unresolved_dependency_reference_count",0):errors.append({"code":"DANGLING_DEPENDENCY_REFERENCE"})
 return {"validator":"agent-omega-parameter-provenance-validation/0.3.45","ok":not errors,
  "error_count":len(errors),"unknown_count":len(unknown),"audit_row_count":len(rows),
  "formula_binding_counts":x.get("formula_binding_counts"),"glyph_collision_group_count":x.get("glyph_collision_group_count"),
  "diagnostics":errors+unknown,"limitations":["UNKNOWN is not PASS.","Unresolved formula binding is an audit finding, not validation success."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.add_argument("--summary",action="store_true");a=p.parse_args()
 x=build_parameter_provenance_audit();v=validate_parameter_provenance_audit(x)
 print(json.dumps({k:v for k,v in x.items() if k!="records"} if a.summary else v,ensure_ascii=False,indent=2))
 raise SystemExit(0 if v["ok"] else 1)
if __name__=="__main__":main()
