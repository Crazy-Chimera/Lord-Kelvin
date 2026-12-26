"""Primary-layer PDF locator concordance for selected canonical equations (v0.3.70).

This audit checks token presence on declared physical pages. It is not a full
490-row verbatim transcription comparison and never normalizes equation meaning.
"""
from __future__ import annotations
import argparse, json, re, subprocess
from pathlib import Path

CHECKS = [
 ("PHI","1. Φ – STRUCTURE (THE LANGUAGE OF REALITY)(1).pdf",10,["Φ","V","Σ","I(A:B)"],"FIELD_DEFINITION"),
 ("PHI","1. Φ – STRUCTURE (THE LANGUAGE OF REALITY)(1).pdf",12,["E","C","K"],"ELEGANCE_RATIO"),
 ("OMEGA","2. Ω – PROCESS (THE STORY OF REALITY)(1).pdf",2,["Ω","Φ","dΦ","R","dR"],"PROCESS_EQUATION"),
 ("OMEGA","2. Ω – PROCESS (THE STORY OF REALITY)(1).pdf",17,["R","Ω","ln"],"DEPTH_EVOLUTION"),
 ("OMEGA2","3. Ω² – MEMORY (THE SELF-REFERENTIAL MEMORY OF REALITY)(1).pdf",13,["R","log","Ω²_local","Ω²_background"],"DEPTH_DEFINITION"),
 ("OMEGA2","3. Ω² – MEMORY (THE SELF-REFERENTIAL MEMORY OF REALITY)(1).pdf",22,["dΩ²","Φ","Ω","λ"],"GENERAL_MEMORY_ODE"),
 ("OMEGA2","3. Ω² – MEMORY (THE SELF-REFERENTIAL MEMORY OF REALITY)(1).pdf",18,["dΩ²","Φ_life","Ω_life"],"LIFE_MEMORY_LAW"),
 ("PHI_OMEGA2","4. ΦΩ² - RESONANCE (RECURSIVE RESONANCE)(1).pdf",19,["R","log","ΦΩ²_local","ΦΩ²_background"],"DEPTH_DEFINITION"),
 ("PHI_OMEGA2","4. ΦΩ² - RESONANCE (RECURSIVE RESONANCE)(1).pdf",27,["dΩ²","Φ","Ω","R(Φ, Ω, Ω²)"],"RESONANCE_MEMORY_LAW"),
 ("PHI_OMEGA2","4. ΦΩ² - RESONANCE (RECURSIVE RESONANCE)(1).pdf",32,["dΩ²","Φ_life","Ω_life","R"],"LIFE_RESONANCE_LAW"),
 ("GAMMA","5. Γ - CONVERGENCE (CONVERGENT RESONANCE)(1).pdf",18,["R","log","Γ_local","Γ_background"],"DEPTH_DEFINITION"),
 ("GAMMA","5. Γ - CONVERGENCE (CONVERGENT RESONANCE)(1).pdf",27,["dΩ²","Φ","Ω","C(Φ, Ω, Ω², ΦΩ²)"],"CONVERGENCE_MEMORY_LAW"),
 ("GAMMA","5. Γ - CONVERGENCE (CONVERGENT RESONANCE)(1).pdf",33,["dΩ²","Φ_life","Ω_life","C"],"LIFE_CONVERGENCE_LAW"),
 ("PI","6. Π - MEANING (AUTO-POETIC REALITY)(1).pdf",8,["R","log","Π_local","Π_background"],"DEPTH_DEFINITION"),
 ("PI","6. Π - MEANING (AUTO-POETIC REALITY)(1).pdf",12,["dΩ²","Φ","Ω","M(Φ, Ω, Ω², ΦΩ², Γ)"],"MEANING_MEMORY_LAW"),
 ("PI","6. Π - MEANING (AUTO-POETIC REALITY)(1).pdf",14,["dΩ²","Φ_life","Ω_life","M"],"LIFE_MEANING_LAW"),
 ("PSI","7. Ψ - EXPRESSION (UNIFIED EXPRESSION)(1).pdf",9,["R","log","Ψ_local","Ψ_background"],"DEPTH_DEFINITION"),
 ("PSI","7. Ψ - EXPRESSION (UNIFIED EXPRESSION)(1).pdf",13,["dΩ²","Φ","Ω","U(Φ, Ω, Ω², ΦΩ², Γ, Π)"],"EXPRESSION_MEMORY_LAW"),
 ("PSI","7. Ψ - EXPRESSION (UNIFIED EXPRESSION)(1).pdf",15,["dΩ²","Φ_life","Ω_life","U"],"LIFE_EXPRESSION_LAW"),
 ("THETA","8. Θ - SELF-KNOWLEGE (AUTOGNOSIS).pdf",13,["R","log","Θ_local","Θ_background"],"DEPTH_DEFINITION"),
 ("THETA","8. Θ - SELF-KNOWLEGE (AUTOGNOSIS).pdf",19,["dΩ²","Φ","Ω","A(Φ, Ω, Ω², ΦΩ², Γ, Π, Ψ)"],"AUTOGNOSIS_MEMORY_LAW"),
 ("THETA","8. Θ - SELF-KNOWLEGE (AUTOGNOSIS).pdf",23,["dΩ²","Φ_life","Ω_life","A"],"LIFE_AUTOGNOSIS_LAW"),
 ("RHO","9. P -  RELATIONAL CO-DEFINITION (1).pdf",8,["R","log","Ρ_local","Ρ_background"],"DEPTH_DEFINITION"),
 ("RHO","9. P -  RELATIONAL CO-DEFINITION (1).pdf",11,["dΩ²","Φ","Ω","R"],"RELATIONAL_MEMORY_LAW"),
 ("RHO","9. P -  RELATIONAL CO-DEFINITION (1).pdf",13,["dΩ²","Φ_life","Ω_life","R"],"LIFE_RELATIONAL_LAW"),
 ("SIGMA","10. Σ - ESSENCE (THE GROUND OF ALL RELATIONS)(1).pdf",8,["R","log","Σ_local","Σ_background"],"DEPTH_DEFINITION"),
 ("SIGMA","10. Σ - ESSENCE (THE GROUND OF ALL RELATIONS)(1).pdf",11,["dΩ²","Φ","Ω","Σ"],"ESSENCE_MEMORY_LAW"),
 ("SIGMA","10. Σ - ESSENCE (THE GROUND OF ALL RELATIONS)(1).pdf",13,["dΩ²","Φ_life","Ω_life","Σ"],"LIFE_ESSENCE_LAW"),
 ("IOTA","11. ΙΩΤΑ - UNITY (THE SINGULARITY OF ALL RELATIONS) (1).pdf",18,["R","log","ΙΩΤΑ_local","ΙΩΤΑ_background"],"DEPTH_DEFINITION"),
 ("IOTA","11. ΙΩΤΑ - UNITY (THE SINGULARITY OF ALL RELATIONS) (1).pdf",27,["dΩ²","Φ","Ω","S(Φ, Ω, Ω², ΦΩ², Γ, Π, Ψ, Θ, Ρ, Σ)"],"UNITY_MEMORY_LAW"),
 ("IOTA","11. ΙΩΤΑ - UNITY (THE SINGULARITY OF ALL RELATIONS) (1).pdf",33,["dΩ²","Φ_life","Ω_life","S"],"LIFE_UNITY_LAW"),
]

def _norm(value: str) -> str:
    value = value.replace("−","-").replace("–","-").replace("·","*")
    return re.sub(r"\s+"," ",value).casefold()

def _extract(path: Path, page: int) -> str:
    return subprocess.run(
        ["pdftotext","-f",str(page),"-l",str(page),"-layout",str(path),"-"],
        check=True,capture_output=True,text=True
    ).stdout

def run_concordance(pdf_dir: str | Path) -> dict:
    root=Path(pdf_dir); results=[]
    for doc,filename,page,tokens,formula_role in CHECKS:
        path=root/filename
        if not path.is_file():
            results.append({"document_id":doc,"filename":filename,"physical_page":page,
                "formula_role":formula_role,"status":"SOURCE_FILE_MISSING","missing_tokens":tokens})
            continue
        text=_norm(_extract(path,page))
        missing=[token for token in tokens if _norm(token) not in text]
        results.append({"document_id":doc,"filename":filename,"physical_page":page,
            "formula_role":formula_role,"required_token_count":len(tokens),
            "matched_token_count":len(tokens)-len(missing),"missing_tokens":missing,
            "status":"TOKEN_PRESENCE_MATCH" if not missing else "TOKEN_PRESENCE_INCOMPLETE"})
    counts={status:sum(r["status"]==status for r in results) for status in
        ("TOKEN_PRESENCE_MATCH","TOKEN_PRESENCE_INCOMPLETE","SOURCE_FILE_MISSING")}
    return {"schema_version":"agent-omega.primary-layer-pdf-locator-concordance/0.3.70",
        "status":"TOKEN_PRESENCE_COMPLETE" if counts["TOKEN_PRESENCE_MATCH"]==len(CHECKS) else "INCOMPLETE",
        "check_count":len(CHECKS),"document_count":len({c[0] for c in CHECKS}),
        "counts":counts,"results":results,
        "scope":["31 selected primary-layer definition/evolution locator groups, not all 490 registry rows.",
        "Checks literal token presence on declared physical PDF pages after whitespace/layout normalization.",
        "Does not verify exact equation transcription, operator order, superscripts/subscripts in every case, mathematical validity or empirical validity."]}

def main():
    p=argparse.ArgumentParser();p.add_argument("--pdf-dir",required=True);a=p.parse_args()
    result=run_concordance(a.pdf_dir);print(json.dumps(result,ensure_ascii=False,indent=2))
    raise SystemExit(0 if result["status"]=="TOKEN_PRESENCE_COMPLETE" else 1)
if __name__=="__main__":main()
