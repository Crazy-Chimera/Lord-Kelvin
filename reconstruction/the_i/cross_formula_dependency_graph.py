"""Conservative cross-formula dependency graph (v0.3.43).

Edges are lexical/source-evidence candidates only. They never establish semantic
identity, causality, derivation, equivalence, or profile conversion.
"""
from __future__ import annotations
import argparse, json, re
from collections import defaultdict
from .equation_registry import EQUATIONS

TOKENS = ("ΙΩΤΑ","ΦΩ²","Ω²","Φ","Ω","Γ","Π","Ψ","Θ","Ρ","Σ","Α","R","C","S","I","A","M","P","D","E","K","V","U","F","J","L","T","G","c","η","λ","α","β","γ")
TOKEN_RE = re.compile(r"(?<![\w])(?:" + "|".join(re.escape(x) for x in sorted(TOKENS,key=len,reverse=True)) + r")(?![\w])")
RELATION_KINDS = {"LITERAL_SYMBOL_REFERENCE","CANDIDATE_FUNCTION_INPUT","CANDIDATE_DERIVATIVE_RELATION","CANDIDATE_INTEGRAL_RELATION","SOURCE_NOTE_TENSION","UNSPECIFIED_CROSS_FORMULA_RELATION"}

def _parts(eq):
    text=eq.expression
    if "=" not in text: return "", text
    return tuple(x.strip() for x in text.split("=",1))

def _tokens(text):
    return set(TOKEN_RE.findall(text))

def _state_tokens(lhs):
    """Return only an explicit scalar/derivative state on a formula LHS."""
    derivative=re.fullmatch(r"d\s*\(?\s*([^()/]+?)\s*\)?\s*/\s*d[tτ]",lhs.strip())
    if derivative:
        return _tokens(derivative.group(1))
    if re.fullmatch(r"[A-Za-zΑ-Ωα-ω_][\wΑ-Ωα-ω²]*\s*\([^()]*\)",lhs.strip()):
        return set()
    stripped=lhs.strip()
    if re.fullmatch(r"[\wΑ-Ωα-ω²]+",stripped):
        return _tokens(stripped)
    return set()

def build_dependency_graph():
    nodes=[]
    parts={}
    for eq in EQUATIONS:
        lhs,rhs=_parts(eq)
        parts[eq.equation_id]=(lhs,rhs,eq)
        nodes.append({"formula_id":eq.equation_id,"layer_id":eq.layer_id,"family":eq.family,
          "namespace":eq.namespace,"formula_version":"source-unversioned",
          "source_document":eq.source_document,"physical_pdf_page":eq.pdf_page,
          "source_section":eq.source_section,"literal_expression":eq.expression})
    edges=[]
    edge_keys=set()
    def add(src,dst,kind,evidence,**extra):
        if src==dst: return
        edge={"source_formula_id":src,"target_formula_id":dst,"edge_kind":kind,
          "evidence":evidence,"semantic_status":"UNRESOLVED_CANDIDATE",**extra}
        key=json.dumps(edge,sort_keys=True,ensure_ascii=False)
        if key in edge_keys: return
        edge_keys.add(key)
        edges.append(edge)
    # Literal references are scoped to the same source layer and explicit
    # scalar/derivative LHS states; cross-layer glyph reuse creates no edge.
    lhs_index=defaultdict(list)
    for fid,(lhs,rhs,eq) in parts.items():
        for tok in _state_tokens(lhs):
            lhs_index[(eq.layer_id,tok)].append(fid)
    for src,(lhs,rhs,eq) in parts.items():
        for tok in sorted(_tokens(rhs)):
            for dst in lhs_index.get((eq.layer_id,tok),[]):
                add(src,dst,"LITERAL_SYMBOL_REFERENCE",tok,symbol=tok,scope=eq.layer_id)
    # Function-input candidates point only to explicit same-layer function
    # definitions, never to every formula whose LHS happens to contain R/C/etc.
    for src,(lhs,rhs,eq) in parts.items():
        for match in re.finditer(r"([A-Za-zΑ-Ωα-ω_][\wΑ-Ωα-ω²]*)\s*\(([^()]*)\)",eq.expression):
            name,args=match.group(1),match.group(2)
            for dst,(dlhs,drhs,deq) in parts.items():
                if dst!=src and deq.layer_id==eq.layer_id and re.match(r"^\s*"+re.escape(name)+r"\s*\(",dlhs):
                    add(src,dst,"CANDIDATE_FUNCTION_INPUT",name,function_name=name,
                        literal_argument_text=args,scope=eq.layer_id)
    # Derivative/integral candidates are narrowly matched to formulas whose
    # left-hand state glyph matches the differentiated/integrated state.
    # This avoids creating a dense all-pairs graph from generic shared tokens.
    for src,(lhs,rhs,eq) in parts.items():
        lhs_tokens=_tokens(lhs)
        derivative_match=re.search(r"(?:d|∂)\s*([\wΑ-Ωα-ω²]+)\s*/\s*d[tτ]",eq.expression)
        if derivative_match:
            state_tokens=_tokens(derivative_match.group(1))
            for dst,(dlhs,drhs,deq) in parts.items():
                if dst!=src and deq.layer_id==eq.layer_id and state_tokens and state_tokens & _state_tokens(dlhs):
                    add(src,dst,"CANDIDATE_DERIVATIVE_RELATION","differentiated glyph matches another formula left side",
                        shared_symbols=sorted(state_tokens & _tokens(dlhs)))
        if "∫" in eq.expression and lhs_tokens:
            for dst,(dlhs,drhs,deq) in parts.items():
                if dst!=src and deq.layer_id==eq.layer_id and lhs_tokens & _state_tokens(dlhs):
                    add(src,dst,"CANDIDATE_INTEGRAL_RELATION","integral-result glyph matches another formula left side",
                        shared_symbols=sorted(lhs_tokens & _tokens(dlhs)))
    # Shared state observations are limited to same literal left-side state
    # and same layer; they do not imply a common law or compatible contracts.
    evolution=[fid for fid,(_,_,eq) in parts.items() if eq.family in {"FIELD_DYNAMICS","FIELD_GROWTH","DEPTH_DYNAMICS","FUNCTION_FEEDBACK"}]
    for i,src in enumerate(evolution):
        for dst in evolution[i+1:]:
            es,ed=parts[src][2],parts[dst][2]
            shared=sorted(_tokens(parts[src][0]) & _tokens(parts[dst][0]))
            if shared and es.layer_id==ed.layer_id:
                add(src,dst,"UNSPECIFIED_CROSS_FORMULA_RELATION","same-layer formulae share a literal left-side glyph only",shared_symbols=shared)
                add(dst,src,"UNSPECIFIED_CROSS_FORMULA_RELATION","same-layer formulae share a literal left-side glyph only",shared_symbols=shared)
    # Source notes are preserved as their own edge class, not converted to a proof.
    note_pairs=[
      ("SIGMA.DEF","SIGMA.EVOLUTION","The registry source note flags a potential ordinary-calculus derivation tension."),
      ("OMEGA2.MEMORY_INTEGRAL","OMEGA2.MEMORY_ODE","Both forms coexist; source does not specify their regime/derivation relationship."),
      ("OMEGA2.MEMORY_ODE","OMEGA2.LIFE_ACCUMULATION","General memory ODE and life-specific law remain distinct; relationship unspecified."),
    ]
    present=set(parts)
    for a,b,note in note_pairs:
        if a in present and b in present:
            add(a,b,"SOURCE_NOTE_TENSION" if a=="SIGMA.DEF" else "UNSPECIFIED_CROSS_FORMULA_RELATION",note)
    edges.sort(key=lambda e:(e["source_formula_id"],e["target_formula_id"],e["edge_kind"],e["evidence"]))
    return {"schema_version":"agent-omega.cross-formula-dependency-graph/0.3.43",
      "status":"AUDIT_PROPOSAL_ONLY","source_equation_count":len(nodes),
      "node_count":len(nodes),"edge_count":len(edges),"nodes":nodes,"edges":edges,
      "edge_kinds":sorted(RELATION_KINDS),
      "policy":"Literal/syntactic evidence only. No semantic equivalence, causality, derivation, mathematical validity, or profile conversion is inferred.",
      "preserved_cases":{
       "OMEGA2_MEMORY_FORMS":["OMEGA2.MEMORY_INTEGRAL","OMEGA2.MEMORY_ODE","OMEGA2.LIFE_ACCUMULATION"],
       "LAYER_EVOLUTION_FAMILIES":["OMEGA2","PHI_OMEGA2","GAMMA","PI","PSI","THETA","RHO","SIGMA","IOTA"],
       "OVERLOADED_SYMBOLS":{"R":"layer depth/function/relational function/THE I external input/PRIME target","C":"Φ complexity/Γ convergence/Agent Ω self-state or consciousness usage","S":"ΙΩΤΑ singularity function/entropy or state uses","A_ALPHA":"Θ function A versus Architect Α","OMEGA":"Ω layer/process versus Agent Ω identifier","SIGMA":"Σ field/depth/evolution/summation glyph"},
       "DEPTH_BASES":["THETA","RHO","SIGMA"],
       "THE_I_EXTERNAL_R":"Not identified with any layer-local R occurrence."
      },
      "limitations":["Token matching is lexical and can produce false-positive candidates.",
       "Function argument parsing is shallow and not grammar-complete.",
       "No symbolic differentiation/integration, solver, type checker, dimensional analysis, or empirical validation is run.",
       "UNKNOWN and UNRESOLVED are not PASS or evidence of absence."]}
def validate_dependency_graph(graph=None):
    data=graph if graph is not None else build_dependency_graph()
    errors=[]; unknowns=[]
    nodes=data.get("nodes"); edges=data.get("edges")
    if not isinstance(nodes,list) or not isinstance(edges,list):
        return {"validator":"agent-omega-cross-formula-dependency-validation/0.3.43","ok":False,"error_count":1,"unknown_count":0,"diagnostics":[{"code":"NODES_OR_EDGES_NOT_LIST"}]}
    ids=[n.get("formula_id") for n in nodes]; known=set(ids)
    if len(ids)!=len(known): errors.append({"code":"DUPLICATE_NODE_ID"})
    allowed=RELATION_KINDS
    seen=set()
    for i,e in enumerate(edges):
        loc=f"edges[{i}]"; src=e.get("source_formula_id"); dst=e.get("target_formula_id")
        if src not in known or dst not in known: errors.append({"code":"DANGLING_EDGE","location":loc})
        if src==dst: errors.append({"code":"SELF_EDGE","location":loc})
        if e.get("edge_kind") not in allowed: errors.append({"code":"UNSUPPORTED_EDGE_KIND","location":loc})
        if e.get("semantic_status")!="UNRESOLVED_CANDIDATE": errors.append({"code":"FALSE_SEMANTIC_RESOLUTION","location":loc})
        if not e.get("evidence"): errors.append({"code":"EDGE_WITHOUT_EVIDENCE","location":loc})
        key=json.dumps(e,sort_keys=True,ensure_ascii=False)
        if key in seen: errors.append({"code":"DUPLICATE_EDGE","location":loc})
        seen.add(key)
        for forbidden in ("causal","equivalent","derived","compatible","validated","proven"):
            if forbidden in str(e.get("semantic_status","")).lower(): errors.append({"code":"UNSUPPORTED_SEMANTIC_CLAIM","location":loc})
        unknowns.append({"code":"EDGE_SEMANTICS_UNKNOWN","location":loc})
    if data.get("node_count")!=len(nodes) or data.get("edge_count")!=len(edges): errors.append({"code":"COUNT_MISMATCH"})
    if data.get("source_equation_count")!=len(nodes): errors.append({"code":"SOURCE_COUNT_MISMATCH"})
    return {"validator":"agent-omega-cross-formula-dependency-validation/0.3.43","ok":not errors,
      "error_count":len(errors),"unknown_count":len(unknowns),"node_count":len(nodes),
      "edge_count":len(edges),"diagnostics":errors+unknowns,
      "limitations":["Graph edges are candidates, not proven dependencies.","UNKNOWN is not PASS."]}
def main():
    p=argparse.ArgumentParser(); p.add_argument("--json",action="store_true"); p.add_argument("--summary",action="store_true"); a=p.parse_args()
    g=build_dependency_graph(); r=validate_dependency_graph(g)
    print(json.dumps({k:v for k,v in g.items() if k not in {"nodes","edges"}} if a.summary else r,ensure_ascii=False,indent=2))
    raise SystemExit(0 if r["ok"] else 1)
if __name__=="__main__": main()
