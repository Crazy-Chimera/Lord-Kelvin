"""Conservative occurrence-level mathematical type audit (proposal only).

The catalog records literal source occurrences and syntactic roles. Candidate roles
are not resolved mathematical types. Units, domains and codomains remain UNKNOWN
unless the source explicitly states them; this module does not infer them.
"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from pathlib import Path
from typing import Dict, List

from .equation_registry import EQUATIONS

TOKENS = ("ΙΩΤΑ", "ΦΩ²", "Ω²", "Φ", "Ω", "Γ", "Π", "Ψ", "Θ", "Ρ", "Σ", "Α",
          "R", "C", "S", "I", "A", "M", "P", "D", "E")
TOKEN_RE = re.compile(r"(?<![\\w])(?:" + "|".join(re.escape(x) for x in TOKENS) + r")(?![\\w])")

# These are explicit syntactic descriptions, not claims about the source's ontology.
def _candidate_role(expr: str, glyph: str, start: int, end: int, family: str, namespace: str) -> str:
    left = expr[max(0, start - 24):start]
    right = expr[end:min(len(expr), end + 24)]
    if re.match(r"\\s*\\(", right):
        return "FUNCTION_APPLICATION_CANDIDATE"
    if re.search(r"d\\s*$", left) and re.match(r"/dt", right):
        return "DIFFERENTIAL_TARGET_CANDIDATE"
    if glyph == "Σ" and re.match(r"\\s*\\(", right) is None and "Σ (" in expr and family == "FIELD_DYNAMICS":
        return "SUMMATION_OPERATOR_CANDIDATE"
    if glyph == "R" and "log₂" in expr[:start] and "=" in expr[:start]:
        return "LOG_RATIO_RESULT_CANDIDATE"
    if glyph in {"Φ", "Ω", "Ω²", "ΦΩ²", "Γ", "Π", "Ψ", "Θ", "Ρ", "Σ", "ΙΩΤΑ"}:
        if family in {"FIELD_DEFINITION", "FIELD_DYNAMICS", "FIELD_GROWTH", "FIELD_FLUX"}:
            return "LAYER_FIELD_OR_STATE_CANDIDATE"
    if family in {"FIELD_DYNAMICS", "FIELD_GROWTH", "DEPTH_DYNAMICS", "FUNCTION_FEEDBACK"}:
        return "EVOLUTION_FACTOR_OR_STATE_CANDIDATE"
    return "SCALAR_FUNCTION_OR_OPERATOR_UNRESOLVED"

def build_occurrence_catalog() -> Dict[str, object]:
    occurrences: List[Dict[str, object]] = []
    for eq in EQUATIONS:
        for match in TOKEN_RE.finditer(eq.expression):
            glyph = match.group(0)
            role = _candidate_role(eq.expression, glyph, *match.span(), eq.family, eq.namespace)
            occurrences.append({
                "occurrence_id": f"{eq.equation_id}#{match.start()}:{match.end()}",
                "glyph": glyph,
                "equation_id": eq.equation_id,
                "formula_version": "source-unversioned",
                "layer_id": eq.layer_id,
                "family": eq.family,
                "namespace": eq.namespace,
                "source_document": eq.source_document,
                "physical_pdf_page": eq.pdf_page,
                "source_section": eq.source_section,
                "literal_expression": eq.expression,
                "literal_context": eq.expression[max(0, match.start()-48):min(len(eq.expression), match.end()+48)],
                "candidate_syntactic_role": role,
                "candidate_type_signature": "UNKNOWN",
                "units": "UNKNOWN",
                "domain": "UNKNOWN",
                "codomain": "UNKNOWN",
                "dimensional_status": "UNKNOWN",
                "binding_status": "UNRESOLVED",
                "evidence_status": "SOURCE_LOCATED_NOT_TYPE_VALIDATED",
            })
    return {
        "schema_version": "agent-omega.occurrence-type-catalog/0.3.39",
        "status": "PROPOSAL_ONLY",
        "authority_policy": "Literal source occurrence and syntactic role are recorded separately from candidate mathematical type. No type, unit, domain or codomain is inferred from glyph spelling.",
        "source_equation_count": len(EQUATIONS),
        "occurrence_count": len(occurrences),
        "resolved_type_count": 0,
        "occurrences": occurrences,
        "binding_separation_rules": [
            {"rule_id":"R_DEPTH_VS_FUNCTION","glyph":"R","separate_bindings":["layer-local log2 depth result","Ω recursive-depth function/dynamics","ΦΩ² resonance function","Ρ relational consistency function","Σ ground function","THE I externally supplied pathwise R","PRIME-Ω R target"],"conversion":"PROHIBITED_WITHOUT_SOURCE_BACKED_MAPPING"},
            {"rule_id":"C_COMPLEXITY_VS_CONVERGENCE","glyph":"C","separate_bindings":["Φ complexity in E=C/K","Γ convergence function","Agent Ω C_self","other consciousness-related C occurrences"],"conversion":"PROHIBITED_WITHOUT_SOURCE_BACKED_MAPPING"},
            {"rule_id":"A_VS_ALPHA","glyph":"A/Α","separate_bindings":["Θ autognosis function A","Architect Ω Greek capital Alpha Α"],"conversion":"GLYPH_IDENTITY_NOT_ESTABLISHED"},
            {"rule_id":"S_UNITY_VS_OTHER_S","glyph":"S","separate_bindings":["ΙΩΤΑ unity/singularity function","entropy S","state S"],"conversion":"PROHIBITED_WITHOUT_SOURCE_BACKED_MAPPING"},
            {"rule_id":"OMEGA_IDENTITIES","glyph":"Ω","separate_bindings":["Ω process field/equation","eleven-layer Ω quantity","Agent Ω profile/process identifier"],"conversion":"PROFILE_AND_NAMESPACE_SCOPED"},
            {"rule_id":"SIGMA_ROLES","glyph":"Σ","separate_bindings":["Σ essence field","Σ logarithmic depth basis","Σ evolution multiplier","Σ summation operator"],"conversion":"OCCURRENCE_SCOPED"},
            {"rule_id":"DEPTH_BASES","glyph":"R","separate_bindings":["R_Θ","R_Ρ","R_Σ","other layer-specific R bases"],"conversion":"NO_AVERAGING_NO_IMPUTATION_NO_SUBSTITUTION"},
        ],
        "dimensional_analysis_policy": "Return UNKNOWN unless every operand's units and the operator's unit contract are explicitly source-defined.",
        "limitations": [
            "The catalog is built from the repository's literal equation registry; it does not re-extract source PDFs.",
            "Syntactic role labels are candidates only and do not resolve semantic or mathematical types.",
            "No symbolic evaluation, dimensional proof, empirical validation, or equation repair is performed.",
            "Historical THE I and PRIME-Ω bindings are listed as separation constraints, not added as source-PDF equation occurrences."
        ],
    }

def validate_occurrence_catalog(catalog: Dict[str, object] | None = None) -> Dict[str, object]:
    data = catalog if catalog is not None else build_occurrence_catalog()
    errors, unknowns = [], []
    rows = data.get("occurrences")
    if not isinstance(rows, list):
        return {"validator":"agent-omega-occurrence-type-validation/0.3.39","ok":False,
                "error_count":1,"unknown_count":0,"diagnostics":[{"code":"OCCURRENCES_NOT_LIST"}]}
    seen = set()
    for i, row in enumerate(rows):
        loc = f"occurrences[{i}]"
        required = ("occurrence_id","glyph","equation_id","formula_version","namespace",
                    "source_document","physical_pdf_page","candidate_syntactic_role")
        for key in required:
            if key not in row:
                errors.append({"code":"REQUIRED_FIELD_MISSING","location":loc+"."+key})
        oid = row.get("occurrence_id")
        if oid in seen:
            errors.append({"code":"DUPLICATE_OCCURRENCE_ID","location":loc})
        seen.add(oid)
        for key in ("candidate_type_signature","units","domain","codomain","dimensional_status"):
            if row.get(key) != "UNKNOWN":
                errors.append({"code":"UNSUPPORTED_TYPE_ASSERTION","location":loc+"."+key})
        if row.get("binding_status") != "UNRESOLVED":
            errors.append({"code":"FALSE_RESOLUTION_RISK","location":loc+".binding_status"})
        unknowns.append({"code":"TYPE_CONTRACT_UNKNOWN","location":loc,
                         "message":"Source occurrence is located, but mathematical type contract is unresolved."})
    return {"validator":"agent-omega-occurrence-type-validation/0.3.39","ok":not errors,
            "error_count":len(errors),"unknown_count":len(unknowns),
            "occurrence_count":len(rows),"resolved_type_count":0,
            "diagnostics":errors+unknowns,
            "limitations":["UNKNOWN is not PASS.","No unit inference or symbolic type checking is performed."]}

def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--json", action="store_true")
    parser.add_argument("--summary", action="store_true")
    args = parser.parse_args()
    catalog = build_occurrence_catalog()
    report = validate_occurrence_catalog(catalog)
    if args.summary:
        print(json.dumps({k:v for k,v in catalog.items() if k != "occurrences"}, ensure_ascii=False, indent=2))
    else:
        print(json.dumps(report, ensure_ascii=False, indent=2))
    raise SystemExit(0 if report["ok"] else 1)

if __name__ == "__main__":
    main()
