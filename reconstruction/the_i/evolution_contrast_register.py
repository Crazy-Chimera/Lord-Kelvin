"""Evolution-law contrast register (v0.3.44).

Groups source records by declared registry family and literal differentiated
state. It inventories variation without deciding whether alternatives conflict.
"""
from __future__ import annotations
import argparse,json,re
from collections import defaultdict,Counter
from .equation_registry import EQUATIONS

DERIVATIVE=re.compile(r"(?:d|∂)\s*([^=/]+?)\s*/\s*d[tτ]")
def _lhs_rhs(expression):
    if "=" not in expression:return "",expression
    return tuple(x.strip() for x in expression.split("=",1))
def _state(expression):
    m=DERIVATIVE.search(expression)
    return m.group(1).strip() if m else None
def build_evolution_contrast_register():
    selected=[]
    for eq in EQUATIONS:
        if eq.family not in {"FIELD_DYNAMICS","FIELD_GROWTH","DEPTH_DYNAMICS","FUNCTION_FEEDBACK","PROCESS_RATE"}:continue
        lhs,rhs=_lhs_rhs(eq.expression)
        selected.append({"formula_id":eq.equation_id,"layer_id":eq.layer_id,"family":eq.family,
          "namespace":eq.namespace,"source_document":eq.source_document,"physical_pdf_page":eq.pdf_page,
          "source_section":eq.source_section,"literal_lhs":lhs,"literal_rhs":rhs,
          "differentiated_state_candidate":_state(eq.expression),"literal_expression":eq.expression})
    groups=defaultdict(list)
    for row in selected:
        key=(row["layer_id"],row["family"],row["differentiated_state_candidate"] or row["literal_lhs"])
        groups[key].append(row)
    contrasts=[]
    for (layer,family,state),rows in sorted(groups.items()):
        rhs_variants=sorted(set(r["literal_rhs"] for r in rows))
        contrasts.append({"layer_id":layer,"family":family,"state_key_literal":state,
          "formula_ids":[r["formula_id"] for r in rows],
          "source_pages":[{"formula_id":r["formula_id"],"document":r["source_document"],"physical_pdf_page":r["physical_pdf_page"]} for r in rows],
          "literal_rhs_variants":rhs_variants,"variant_count":len(rhs_variants),
          "variation_status":"MULTIPLE_LITERAL_FORMS" if len(rhs_variants)>1 else "SINGLE_LITERAL_FORM",
          "semantic_relationship":"UNKNOWN","consistency":"NOT_ASSESSED"})
    counts=Counter(r["family"] for r in selected)
    return {"schema_version":"agent-omega.evolution-law-contrast-register/0.3.44",
      "status":"SOURCE_VARIATION_INVENTORY_ONLY","source_formula_count":len(EQUATIONS),
      "selected_evolution_record_count":len(selected),"contrast_group_count":len(contrasts),
      "family_record_counts":dict(sorted(counts.items())),"contrasts":contrasts,"records":selected,
      "preservation_rules":{
       "same_layer_multiple_laws":"Multiple literal forms are catalogued, not assumed mutually exclusive or contradictory.",
       "cross_layer_same_shape":"Shared notation or algebraic shape does not establish common semantics or parameter calibration.",
       "function_symbols":"R/C/M/U/A/S and related symbols remain namespace-sensitive.",
       "source_transcription":"Literal source expressions are retained; no normalization or correction is performed.",
       "unknowns":"Semantic relationship and consistency remain UNKNOWN/NOT_ASSESSED."
      },
      "limitations":["Grouping uses declared family and literal differentiated state only.",
       "No symbolic simplification, calculus, dimensional analysis, solver, or empirical validation is performed."]}
def validate_evolution_contrast_register(data=None):
    x=data if data is not None else build_evolution_contrast_register()
    errors=[];unknowns=[]
    rows=x.get("records");groups=x.get("contrasts")
    if not isinstance(rows,list) or not isinstance(groups,list):
        return {"validator":"agent-omega-evolution-contrast-validation/0.3.44","ok":False,"error_count":1,"unknown_count":0,"diagnostics":[{"code":"RECORDS_OR_GROUPS_NOT_LIST"}]}
    ids=[r.get("formula_id") for r in rows]
    if len(ids)!=len(set(ids)):errors.append({"code":"DUPLICATE_FORMULA_ID"})
    for i,r in enumerate(rows):
        if not r.get("source_document") or not isinstance(r.get("physical_pdf_page"),int) or r["physical_pdf_page"]<=0:
            errors.append({"code":"SOURCE_LOCATOR_MISSING","location":f"records[{i}]"})
        if not r.get("literal_expression") or not r.get("literal_rhs"):
            errors.append({"code":"LITERAL_EXPRESSION_MISSING","location":f"records[{i}]"})
    for i,g in enumerate(groups):
        if g.get("semantic_relationship")!="UNKNOWN" or g.get("consistency")!="NOT_ASSESSED":
            errors.append({"code":"UNSUPPORTED_SEMANTIC_RESOLUTION","location":f"contrasts[{i}]"})
        if g.get("variant_count")!=len(g.get("literal_rhs_variants",[])):
            errors.append({"code":"VARIANT_COUNT_MISMATCH","location":f"contrasts[{i}]"})
        unknowns.append({"code":"CONTRAST_SEMANTICS_UNKNOWN","location":f"contrasts[{i}]"})
    if x.get("source_formula_count")!=len(EQUATIONS):errors.append({"code":"SOURCE_REGISTRY_COUNT_MISMATCH"})
    if x.get("selected_evolution_record_count")!=len(rows):errors.append({"code":"SELECTED_COUNT_MISMATCH"})
    if x.get("contrast_group_count")!=len(groups):errors.append({"code":"GROUP_COUNT_MISMATCH"})
    return {"validator":"agent-omega-evolution-contrast-validation/0.3.44","ok":not errors,
      "error_count":len(errors),"unknown_count":len(unknowns),"selected_record_count":len(rows),
      "contrast_group_count":len(groups),"diagnostics":errors+unknowns,
      "limitations":["Multiple literal forms do not prove inconsistency.","UNKNOWN is not PASS."]}
def main():
    p=argparse.ArgumentParser();p.add_argument("--json",action="store_true");p.add_argument("--summary",action="store_true");a=p.parse_args()
    data=build_evolution_contrast_register();result=validate_evolution_contrast_register(data)
    print(json.dumps({k:v for k,v in data.items() if k not in {"records","contrasts"}} if a.summary else result,ensure_ascii=False,indent=2))
    raise SystemExit(0 if result["ok"] else 1)
if __name__=="__main__":main()
