"""Non-destructive registry deduplication proposal validator v0.3.60."""
from __future__ import annotations
import argparse,json
from pathlib import Path
from .equation_registry import EQUATIONS
BASE=Path(__file__).with_name("formula_registry_deduplication_proposal_v0.3.60.json")
SOURCE=Path(__file__).with_name("formula_registry_input_overlap_audit_v0.3.59.json")
def validate_formula_registry_deduplication_proposal(data=None):
 x=data if data is not None else json.loads(BASE.read_text(encoding="utf-8"))
 source=json.loads(SOURCE.read_text(encoding="utf-8"));source_by={r["cluster_id"]:r for r in source["records"]}
 rows=x.get("records",[]);errors=[];unknown=[];counts={}
 equations={e.equation_id:e for e in EQUATIONS}
 for i,r in enumerate(rows):
  loc=f"records[{i}]";counts[r.get("classification")]=counts.get(r.get("classification"),0)+1
  base=source_by.get(r.get("cluster_id"))
  if not base:errors.append({"code":"UNKNOWN_SOURCE_OVERLAP_CLUSTER","location":loc})
  elif [o["formula_id"] for o in r.get("formula_origins",[])]!=[o["formula_id"] for o in base["formula_origins"]]:
   errors.append({"code":"FORMULA_ORIGIN_PAIR_MISMATCH","location":loc})
  origins=r.get("formula_origins",[])
  if len(origins)!=2:errors.append({"code":"PAIR_CARDINALITY_INVALID","location":loc})
  else:
   a,b=origins;ea=equations.get(a["formula_id"]);eb=equations.get(b["formula_id"])
   if not ea or not eb:errors.append({"code":"FORMULA_ID_MISSING","location":loc})
   else:
    expected="EXACT_STRUCTURAL_DUPLICATE_CANDIDATE" if ea.family==eb.family and ea.namespace==eb.namespace else "SEMANTIC_ALIAS_CANDIDATE" if ea.family==eb.family or ea.namespace==eb.namespace else "LABEL_OR_CONSTRUCT_CONFLICT_CANDIDATE"
    if r.get("classification")!=expected:errors.append({"code":"CLASSIFICATION_MISMATCH","location":loc})
    if ea.expression!=eb.expression or ea.source_document!=eb.source_document or ea.pdf_page!=eb.pdf_page:errors.append({"code":"PAIR_NOT_SAME_LITERAL_SOURCE_LOCATOR","location":loc})
  if r.get("source_page_occurrence_count")!=1 or r.get("registry_record_count")!=2:errors.append({"code":"SOURCE_OCCURRENCE_EVIDENCE_MISMATCH","location":loc})
  if r.get("action_applied") is not False or r.get("decision_status")!="UNRESOLVED_NO_CHANGE":errors.append({"code":"DESTRUCTIVE_ACTION_OR_PREMATURE_DECISION","location":loc})
  unknown.append({"code":"DEDUPLICATION_REQUIRES_HUMAN_DECISION","location":loc,"classification":r.get("classification")})
 if x.get("primary_registry_count_before")!=len(EQUATIONS):errors.append({"code":"PRIMARY_REGISTRY_COUNT_CHANGED"})
 if x.get("candidate_pair_count")!=len(rows):errors.append({"code":"PAIR_COUNT_MISMATCH"})
 if x.get("classification_counts")!=counts:errors.append({"code":"CLASSIFICATION_COUNTS_MISMATCH"})
 exact=counts.get("EXACT_STRUCTURAL_DUPLICATE_CANDIDATE",0)
 alias=counts.get("SEMANTIC_ALIAS_CANDIDATE",0)
 conflict=counts.get("LABEL_OR_CONSTRUCT_CONFLICT_CANDIDATE",0)
 if x.get("exact_structural_candidate_count")!=exact or x.get("semantic_alias_candidate_count")!=alias or x.get("label_or_construct_conflict_candidate_count")!=conflict:errors.append({"code":"CLASSIFICATION_SUMMARY_MISMATCH"})
 if x.get("potential_reduction_if_exact_structural_only")!=exact or x.get("potential_reduction_if_all_pairs")!=len(rows):errors.append({"code":"POTENTIAL_REDUCTION_MISMATCH"})
 if x.get("projected_primary_count_exact_structural_only")!=len(EQUATIONS)-exact:errors.append({"code":"EXACT_ONLY_PROJECTION_MISMATCH"})
 if x.get("projected_primary_count_all_pairs")!=len(EQUATIONS)-len(rows):errors.append({"code":"ALL_PAIR_PROJECTION_MISMATCH"})
 if x.get("status")!="NON_DESTRUCTIVE_REVIEW_PROPOSAL":errors.append({"code":"FALSE_PROPOSAL_STATUS"})
 return {"validator":"agent-omega.formula-registry-deduplication-proposal-validation/0.3.60","ok":not errors,"error_count":len(errors),
  "unknown_count":len(unknown),"candidate_pair_count":len(rows),"classification_counts":counts,
  "primary_registry_count":len(EQUATIONS),"projected_primary_count_exact_structural_only":x.get("projected_primary_count_exact_structural_only"),
  "projected_primary_count_all_pairs":x.get("projected_primary_count_all_pairs"),"diagnostics":errors+unknown,
  "limitations":["Classification is a review heuristic, not a deletion decision.","All 490 primary registry rows remain unchanged."]}
def main():
 p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.parse_args()
 r=validate_formula_registry_deduplication_proposal();print(json.dumps(r,ensure_ascii=False,indent=2));raise SystemExit(0 if r["ok"] else 1)
if __name__=="__main__":main()
