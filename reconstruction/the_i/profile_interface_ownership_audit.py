"""Cross-profile parameter ownership and interface boundary audit (v0.3.80).

Checks declared ownership, namespace isolation and explicit consumer permissions.
It does not infer semantic equivalence, runtime capability, or conversion.
"""
from __future__ import annotations
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent
MANIFEST=ROOT/"profile_manifest_proposal.json"
TAXONOMY=ROOT/"canonical_profile_object_taxonomy_v0.3.74.json"
PARAMETERS=ROOT/"profile_parameter_registry_proposal.json"
LAYER_REGISTRY=ROOT/"layer_registry.py"

# These are explicit architectural boundaries, not inferred conversions.
PROFILE_LAYER_RELATIONS={
 "phi_theory":{"PHI":"SOURCE_THEORY_OWNER"},
 "agent_omega":{"OMEGA":"GLYPH_REFERENCE_ONLY_DISTINCT_PROFILE"},
 "the_i":{"THETA":"HISTORICAL_DIAGNOSTIC_EVIDENCE","RHO":"HISTORICAL_DIAGNOSTIC_EVIDENCE","SIGMA":"HISTORICAL_DIAGNOSTIC_EVIDENCE"},
 "prime_omega":{"PHI":"TARGET_GLYPH_ONLY","OMEGA":"TARGET_GLYPH_ONLY"},
 "architect_omega":{"PHI":"SYMBOLIC_LIMIT_COORDINATE","OMEGA":"SYMBOLIC_LIMIT_COORDINATE"},
 "substrate_star":{"PHI":"SOURCE_CONCEPT_REFERENCE"},
 "the_i_eleven_layer_stack":{
  "PHI":"SOURCE_LAYER","OMEGA":"SOURCE_LAYER","OMEGA2":"SOURCE_LAYER",
  "PHI_OMEGA2":"SOURCE_LAYER","GAMMA":"SOURCE_LAYER","PI":"SOURCE_LAYER",
  "PSI":"SOURCE_LAYER","THETA":"SOURCE_LAYER","RHO":"SOURCE_LAYER",
  "SIGMA":"SOURCE_LAYER","IOTA":"SOURCE_LAYER"
 },
 "the_i_v037":{"THETA":"HISTORICAL_IMPLEMENTATION_EVIDENCE","RHO":"HISTORICAL_IMPLEMENTATION_EVIDENCE","SIGMA":"HISTORICAL_IMPLEMENTATION_EVIDENCE"},
 "the_i_v038":{"THETA":"SPECIFICATION_REFERENCE","RHO":"SPECIFICATION_REFERENCE","SIGMA":"SPECIFICATION_REFERENCE"},
 "the_i_v039":{"THETA":"PLAN_REFERENCE","RHO":"PLAN_REFERENCE","SIGMA":"PLAN_REFERENCE"},
}
EXPECTED_DEPTH_OWNERS={
 "R_omega2":"the_i_eleven_layer_stack","R_phi_omega2":"the_i_eleven_layer_stack",
 "R_gamma":"the_i_eleven_layer_stack","R_pi":"the_i_eleven_layer_stack",
 "R_psi":"the_i_eleven_layer_stack","R_theta":"the_i_eleven_layer_stack",
 "R_rho":"the_i_eleven_layer_stack","R_sigma":"the_i_eleven_layer_stack",
 "R_iota":"the_i_eleven_layer_stack",
}
HISTORICAL_DIAGNOSTICS={"R_theta","R_rho","R_sigma"}
EXPECTED_SPECIAL_OWNERS={
 ("phi_field","phi_theory"),("K","phi_theory"),("C","phi_theory"),("E","phi_theory"),
 ("C_self","agent_omega"),("Omega_process","agent_omega"),
 ("R_external","the_i"),("D","the_i"),("E_total","the_i"),
 ("phi_target","prime_omega"),("omega_target","prime_omega"),("R_target","prime_omega"),("E_target","prime_omega"),
 ("K","substrate_star"),("C","substrate_star"),("Alpha_limit","architect_omega"),
}
def _load(path):
 return json.loads(Path(path).read_text(encoding="utf-8"))

def validate_profile_interface_ownership(manifest_path=MANIFEST,taxonomy_path=TAXONOMY,
                                         parameter_path=PARAMETERS,layer_registry_path=LAYER_REGISTRY):
 m=_load(manifest_path);t=_load(taxonomy_path);p=_load(parameter_path)
 profiles=m.get("profiles",[]);taxonomy=t.get("records",[]);rows=p.get("records",[])
 ids={x.get("profile_id") for x in profiles}
 errors=[];unknown=[]
 if len(ids)!=len(profiles):errors.append("DUPLICATE_PROFILE_ID")
 if {x.get("legacy_id") for x in taxonomy}!=ids:errors.append("PROFILE_TAXONOMY_ID_COVERAGE_MISMATCH")
 by_profile={x.get("profile_id"):x for x in profiles}
 keys=[]
 by_parameter={}
 for row in rows:
  owner=row.get("profile_id");pid=row.get("parameter_id")
  key=(owner,row.get("namespace"),pid,row.get("formula_id"),row.get("version"))
  keys.append(key);by_parameter.setdefault(pid,[]).append(row)
  if owner not in ids:errors.append("PARAMETER_OWNER_NOT_IN_MANIFEST:"+str(pid))
  if owner not in row.get("allowed_consumer_profiles",[]):errors.append("OWNER_NOT_AUTHORIZED_CONSUMER:"+str(pid))
  for consumer in row.get("allowed_consumer_profiles",[]):
   if consumer not in ids:errors.append("UNKNOWN_CONSUMER_PROFILE:"+str(pid)+":"+str(consumer))
 if len(keys)!=len(set(keys)):errors.append("DUPLICATE_PROFILE_PARAMETER_BINDING")
 for pid,owner in EXPECTED_DEPTH_OWNERS.items():
  matches=[r for r in rows if r.get("parameter_id")==pid]
  if len(matches)!=1:errors.append("DEPTH_PARAMETER_CARDINALITY:"+pid);continue
  r=matches[0]
  if r.get("profile_id")!=owner:errors.append("DEPTH_PARAMETER_WRONG_OWNER:"+pid)
  expected={"the_i_eleven_layer_stack","the_i"} if pid in HISTORICAL_DIAGNOSTICS else {"the_i_eleven_layer_stack"}
  if set(r.get("allowed_consumer_profiles",[]))!=expected:errors.append("DEPTH_PARAMETER_CONSUMER_SCOPE:"+pid)
 for pid,owner in EXPECTED_SPECIAL_OWNERS:
  matches=[r for r in by_parameter.get(pid,[]) if r.get("profile_id")==owner]
  if len(matches)!=1:errors.append("SPECIAL_PARAMETER_CARDINALITY:"+owner+":"+pid);continue
  if set(matches[0].get("allowed_consumer_profiles",[]))!={owner}:
   errors.append("SPECIAL_PARAMETER_CONSUMER_SCOPE:"+owner+":"+pid)
 # Same glyphs in different profiles/namespaces must remain separate bindings.
 glyph_groups={}
 for row in rows:
  glyph_groups.setdefault(row.get("glyph"),[]).append(row)
 for glyph,group in glyph_groups.items():
  identities={(r.get("profile_id"),r.get("namespace"),r.get("parameter_id")) for r in group}
  if len(group)>1 and len(identities)!=len(group):errors.append("GLYPH_BINDING_COLLISION:"+str(glyph))
 # No cross-profile conversion is currently approved in the registry.
 for row in rows:
  conversion=row.get("conversion",{})
  if conversion.get("approved") is True and not conversion.get("evidence_refs"):
   errors.append("APPROVED_CONVERSION_WITHOUT_EVIDENCE:"+str(row.get("parameter_id")))
 # Profile/layer relation declarations must cover all profiles and only known layer IDs.
 expected_profiles=set(ids)
 if set(PROFILE_LAYER_RELATIONS)!=expected_profiles:errors.append("PROFILE_LAYER_RELATION_COVERAGE_MISMATCH")
 known_layers={"PHI","OMEGA","OMEGA2","PHI_OMEGA2","GAMMA","PI","PSI","THETA","RHO","SIGMA","IOTA"}
 for profile,relations in PROFILE_LAYER_RELATIONS.items():
  for layer,kind in relations.items():
   if layer not in known_layers:errors.append("UNKNOWN_LAYER_RELATION:"+profile+":"+layer)
 # Guard the crucial non-equivalences.
 if PROFILE_LAYER_RELATIONS["agent_omega"].get("OMEGA")!="GLYPH_REFERENCE_ONLY_DISTINCT_PROFILE":
  errors.append("AGENT_OMEGA_LAYER_OMEGA_COLLAPSE")
 if PROFILE_LAYER_RELATIONS["the_i_eleven_layer_stack"].get("IOTA")!="SOURCE_LAYER":
  errors.append("IOTA_SOURCE_LAYER_MEMBERSHIP_LOST")
 if "IOTA" in PROFILE_LAYER_RELATIONS["the_i"]:
  errors.append("IOTA_PROMOTED_TO_HISTORICAL_THE_I_DIAGNOSTIC")
 if PROFILE_LAYER_RELATIONS["prime_omega"].get("OMEGA")!="TARGET_GLYPH_ONLY":
  errors.append("PRIME_OMEGA_TARGET_SCOPE_CHANGED")
 # Layer registry is a Python source file: verify stable IDs are present, without importing or executing it.
 source=Path(layer_registry_path).read_text(encoding="utf-8")
 for layer_id in known_layers:
  if '"'+layer_id+'"' not in source:errors.append("LAYER_REGISTRY_ID_MISSING:"+layer_id)
 return {"validator":"agent-omega-profile-interface-ownership/0.3.80","ok":not errors,
         "error_count":len(errors),"errors":errors,"profile_count":len(ids),
         "taxonomy_count":len(taxonomy),"parameter_binding_count":len(rows),
         "unique_binding_count":len(set(keys)),"depth_binding_count":sum(r.get("formula_id")=="LAYER_DEPTH.LOG_RATIO" for r in rows),
         "profile_layer_relation_count":sum(len(v) for v in PROFILE_LAYER_RELATIONS.values()),
         "approved_conversions":sum(1 for r in rows if r.get("conversion",{}).get("approved") is True),
         "unknown_count":len(unknown),"status":"STRUCTURAL_OWNERSHIP_AND_INTERFACE_BOUNDARIES_ONLY"}
if __name__=="__main__":
 result=validate_profile_interface_ownership()
 print(json.dumps(result,ensure_ascii=False,indent=2))
 raise SystemExit(0 if result["ok"] else 1)
