"""Cross-layer formula consistency matrix (v0.3.42).

A navigable audit projection over literal source formula records and unresolved
candidate edges. It does not infer mathematical consistency or compatibility.
"""
from __future__ import annotations
import argparse, json, re
from collections import Counter, defaultdict
from .cross_formula_dependency_graph import build_dependency_graph, validate_dependency_graph, TOKENS
from .equation_registry import EQUATIONS

TOKEN_RE = re.compile(r"(?<![\\w])(?:" + "|".join(re.escape(x) for x in sorted(TOKENS,key=len,reverse=True)) + r")(?![\\w])")
FUNCTION_RE = re.compile(r"([A-Za-zΑ-Ωα-ω_][\\wΑ-Ωα-ω²]*)\\s*\\(")
DERIVATIVE_RE = re.compile(r"(?:d|∂)\\s*([^=/]+?)\\s*/\\s*d[tτ]")

def build_consistency_matrix():
    graph=build_dependency_graph()
    incoming=defaultdict(list); outgoing=defaultdict(list)
    for edge in graph["edges"]:
        outgoing[edge["source_formula_id"]].append(edge)
        incoming[edge["target_formula_id"]].append(edge)
    rows=[]
    for eq in EQUATIONS:
        expr=eq.expression
        rows.append({
          "formula_id":eq.equation_id,"layer_id":eq.layer_id,"family":eq.family,
          "namespace":eq.namespace,"formula_version":"source-unversioned",
          "source":{"document":eq.source_document,"physical_pdf_page":eq.pdf_page,"section":eq.source_section},
          "literal_expression":expr,
          "syntactic_profile":{
            "literal_symbols":TOKEN_RE.findall(expr),
            "function_application_candidates":sorted(set(m.group(1) for m in FUNCTION_RE.finditer(expr))),
            "derivative_notation_candidates":DERIVATIVE_RE.findall(expr),
            "integral_sign_count":expr.count("∫"),
            "relation_operator_candidates":[op for op in ("⟷","⇔","⇒","≥","≤",">","<","=") if op in expr]
          },
          "candidate_relations":{
            "outgoing_edge_count":len(outgoing[eq.equation_id]),
            "incoming_edge_count":len(incoming[eq.equation_id]),
            "outgoing_edge_kinds":dict(sorted(Counter(e["edge_kind"] for e in outgoing[eq.equation_id]).items())),
            "incoming_edge_kinds":dict(sorted(Counter(e["edge_kind"] for e in incoming[eq.equation_id]).items())),
            "outgoing_formula_ids":sorted(set(e["target_formula_id"] for e in outgoing[eq.equation_id])),
            "incoming_formula_ids":sorted(set(e["source_formula_id"] for e in incoming[eq.equation_id]))
          },
          "mathematical_contract":{
            "input_types":"UNKNOWN","output_type":"UNKNOWN","units":"UNKNOWN",
            "domain":"UNKNOWN","codomain":"UNKNOWN","operator_contracts":"UNKNOWN",
            "dimensional_status":"UNKNOWN","mathematical_consistency":"NOT_ASSESSED",
            "profile_compatibility":"NOT_ASSESSED"
          },
          "evidence_state":"SOURCE_LOCATED_SYNTACTICALLY_PROFILED_NOT_MATHEMATICALLY_VALIDATED"
        })
    layer_counts=Counter(row["layer_id"] for row in rows)
    family_counts=Counter(row["family"] for row in rows)
    edge_counts=Counter(e["edge_kind"] for e in graph["edges"])
    return {
      "schema_version":"agent-omega.cross-layer-formula-consistency-matrix/0.3.42",
      "status":"AUDIT_PROJECTION_ONLY",
      "source_formula_count":len(EQUATIONS),"matrix_row_count":len(rows),
      "candidate_edge_count":len(graph["edges"]),
      "resolved_contract_count":0,"dimensional_pass_count":0,
      "layer_formula_counts":dict(sorted(layer_counts.items())),
      "formula_family_counts":dict(sorted(family_counts.items())),
      "candidate_edge_kind_counts":dict(sorted(edge_counts.items())),
      "rows":rows,
      "special_case_policies":{
        "OMEGA2_MEMORY_FORMS":"Integral definition, general memory ODE and life-specific law remain separate source formula records.",
        "LAYER_EVOLUTION":"Ω², ΦΩ², Γ, Π, Ψ, Θ, Ρ, Σ and ΙΩΤΑ laws retain their individual functions and multipliers.",
        "SIGMA_PAIR":"Σ definition/evolution source-note tension is preserved; no correction or reconciliation.",
        "OVERLOADED_GLYPHS":"R/C/S/A/Α/Ω/Σ remain namespace- and occurrence-scoped.",
        "THE_I_EXTERNAL_R":"External pathwise R is not equated with any layer-local R.",
        "DEPTH_BASES":"Θ/Ρ/Σ depth bases remain independent; no averaging, imputation or substitution."
      },
      "limitations":[
        "Candidate edges are lexical/source-note observations, not proven dependencies.",
        "Syntactic symbol/function extraction is shallow and may misclassify notation.",
        "Types, units, domains, codomains, dimensional consistency and mathematical validity remain UNKNOWN or NOT_ASSESSED.",
        "No symbolic calculus, solver, empirical test, profile conversion or equation repair is performed."
      ]
    }

def validate_consistency_matrix(matrix=None):
    data=matrix if matrix is not None else build_consistency_matrix()
    errors=[]; unknowns=[]
    rows=data.get("rows")
    if not isinstance(rows,list):
      return {"validator":"agent-omega-consistency-matrix-validation/0.3.42","ok":False,"error_count":1,"unknown_count":0,"diagnostics":[{"code":"ROWS_NOT_LIST"}]}
    ids=[r.get("formula_id") for r in rows]
    if len(ids)!=len(set(ids)): errors.append({"code":"DUPLICATE_FORMULA_ID"})
    expected={e.equation_id for e in EQUATIONS}
    if set(ids)!=expected: errors.append({"code":"SOURCE_FORMULA_COVERAGE_MISMATCH"})
    for i,row in enumerate(rows):
      loc=f"rows[{i}]"
      for key in ("source","syntactic_profile","candidate_relations","mathematical_contract"):
        if not isinstance(row.get(key),dict): errors.append({"code":"MATRIX_SECTION_MISSING","location":loc+"."+key})
      contract=row.get("mathematical_contract",{})
      for key in ("input_types","output_type","units","domain","codomain","operator_contracts","dimensional_status"):
        if contract.get(key)!="UNKNOWN": errors.append({"code":"UNSUPPORTED_CONTRACT_RESOLUTION","location":loc+"."+key})
      for key in ("mathematical_consistency","profile_compatibility"):
        if contract.get(key)!="NOT_ASSESSED": errors.append({"code":"FALSE_VALIDATION_CLAIM","location":loc+"."+key})
      if row.get("evidence_state")!="SOURCE_LOCATED_SYNTACTICALLY_PROFILED_NOT_MATHEMATICALLY_VALIDATED":
        errors.append({"code":"FALSE_EVIDENCE_STATE","location":loc})
      unknowns.append({"code":"MATHEMATICAL_CONTRACT_UNKNOWN","location":loc})
    if data.get("source_formula_count")!=len(rows) or data.get("matrix_row_count")!=len(rows):
      errors.append({"code":"MATRIX_COUNT_MISMATCH"})
    graph_report=validate_dependency_graph()
    if not graph_report["ok"]: errors.append({"code":"DEPENDENCY_GRAPH_INVALID"})
    return {"validator":"agent-omega-consistency-matrix-validation/0.3.42","ok":not errors,
      "error_count":len(errors),"unknown_count":len(unknowns),"matrix_row_count":len(rows),
      "candidate_edge_count":data.get("candidate_edge_count"),"diagnostics":errors+unknowns,
      "limitations":["UNKNOWN is not PASS.","NOT_ASSESSED is not a negative mathematical verdict."]}

def main():
    parser=argparse.ArgumentParser(); parser.add_argument("--json",action="store_true"); parser.add_argument("--summary",action="store_true"); args=parser.parse_args()
    matrix=build_consistency_matrix(); result=validate_consistency_matrix(matrix)
    print(json.dumps({k:v for k,v in matrix.items() if k!="rows"} if args.summary else result,ensure_ascii=False,indent=2))
    raise SystemExit(0 if result["ok"] else 1)
if __name__=="__main__": main()
