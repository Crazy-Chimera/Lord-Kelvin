"""Literal, page-located equation transcriptions from the eleven layer PDFs.

Evidence catalogue only: no equation solving, normalization, mathematical repair,
or claim of empirical validity. Expressions preserve PDF text-extraction spelling.
"""
from __future__ import annotations
from dataclasses import dataclass
from typing import Tuple

@dataclass(frozen=True)
class SourceEquation:
    equation_id: str
    layer_id: str
    family: str
    expression: str
    source_document: str
    pdf_page: int
    source_section: str
    namespace: str
    transcription_status: str = "PDF_TEXT_VERBATIM"
    interpretation_status: str = "SOURCE_STATEMENT_NOT_VALIDATED"
    notes: Tuple[str, ...] = ()

DOCS = {
 "PHI":"1. Φ – STRUCTURE (THE LANGUAGE OF REALITY)(1).pdf",
 "OMEGA":"2. Ω – PROCESS (THE STORY OF REALITY)(1).pdf",
 "OMEGA2":"3. Ω² – MEMORY (THE SELF-REFERENTIAL MEMORY OF REALITY)(1).pdf",
 "PHI_OMEGA2":"4. ΦΩ² - RESONANCE (RECURSIVE RESONANCE)(1).pdf",
 "GAMMA":"5. Γ - CONVERGENCE (CONVERGENT RESONANCE)(1).pdf",
 "PI":"6. Π - MEANING (AUTO-POETIC REALITY)(1).pdf",
 "PSI":"7. Ψ - EXPRESSION (UNIFIED EXPRESSION)(1).pdf",
 "THETA":"8. Θ - SELF-KNOWLEGE (AUTOGNOSIS).pdf",
 "RHO":"9. P -  RELATIONAL CO-DEFINITION (1).pdf",
 "SIGMA":"10. Σ - ESSENCE (THE GROUND OF ALL RELATIONS)(1).pdf",
 "IOTA":"11. ΙΩΤΑ - UNITY (THE SINGULARITY OF ALL RELATIONS) (1).pdf",
}

# Rows: layer, suffix, family, literal expression, PDF page, section, namespace, note.
_ROWS = (
("PHI","DEF","FIELD_DEFINITION","Φ = (1/V) · Σ I(A:B)",10,"§2.4","PHI_FIELD",""),
("PHI","ELEGANCE","COST_CONSISTENCY","E = C / K",13,"§3.4","ELEGANCE_E","The prose calls C/K a measure of in-elegance to be minimized."),
("PHI","MASTER","FIELD_EQUATION","□Φ + Λ(Φ) = (8πG(Φ)/c⁴)·T(C)_μν·g^μν + γ·C(Φ) + η·P̂ (Φ)",14,"§4.2","PHI_FIELD",""),
("OMEGA","RATE","PROCESS_RATE","Ω = (1/Φ)·dΦ/dt · (1/R)·dR/dt",2,"§0 / The First Formula","OMEGA_PROCESS","Product of two relative time derivatives as printed."),
("OMEGA","R_OF_OMEGA","DEPTH_FUNCTION","R(Ω) = R₀ + α·ln(1 + Ω/Ω₀)",17,"§11.1","OMEGA_DEPTH_FUNCTION",""),
("OMEGA","R_GROWTH","DEPTH_DYNAMICS","dR/dt = α·Ω·(R_max - R)",17,"§11.2","OMEGA_DEPTH_DYNAMICS",""),
("OMEGA2","MEMORY_INTEGRAL","FIELD_DEFINITION","Ω²(x,t) = ∫₀ᵗ Φ(x,τ) · Ω(x,τ) · dτ",2,"§0.1.4","OMEGA2_MEMORY",""),
("OMEGA2","MEMORY_ODE","FIELD_DYNAMICS","dΩ²/dt = Φ·Ω − λ·Ω²",47,"Appendix A / Memory Equation","OMEGA2_MEMORY","Coexists with the plain accumulation integral; regime relationship unspecified."),
("OMEGA2","FLUX","FIELD_FLUX","J_μ = ∇_μ Ω²",47,"Appendix B / 3","OMEGA2_MEMORY",""),
("OMEGA2","R_DEPTH","DEPTH_RATIO","R = log₂(Ω²_local / Ω²_background)",48,"Appendix B / 6","OMEGA2_DEPTH",""),
("OMEGA2","R_TOTAL","DEPTH_COMPOSITION","R_total = R + R_memory",48,"Appendix B / 7","OMEGA2_DEPTH","No operational R_memory contract specified in this source passage."),
("PHI_OMEGA2","R_DEPTH","DEPTH_RATIO","R = log₂(ΦΩ²_local / ΦΩ²_background)",19,"§5.1.3","PHI_OMEGA2_DEPTH",""),
("PHI_OMEGA2","DEF","FIELD_DEFINITION","ΦΩ² = Φ · Ω · Ω² · R(Φ, Ω, Ω²)",54,"Appendix B / 1","PHI_OMEGA2_FIELD",""),
("PHI_OMEGA2","FUNCTION","COMPOSITE_FUNCTION","R(Φ, Ω, Ω²) = (Φ·Ω·Ω²) / (Φ² + Ω² + Ω⁴)",54,"Appendix B / 2","PHI_OMEGA2_RESONANCE_FUNCTION",""),
("PHI_OMEGA2","EVOLUTION","FIELD_DYNAMICS","d(ΦΩ²)/dt = (Φ·Ω² - Ω·ΦΩ²) + η·Ω·R(Φ, Ω, Ω²)",54,"Appendix B / 3","PHI_OMEGA2_FIELD",""),
("PHI_OMEGA2","GROWTH","FIELD_GROWTH","d(ΦΩ²)/dt = α·(ΦΩ²)·(ΦΩ²_max - ΦΩ²) + β·R(Φ, Ω, Ω²)",54,"Appendix B / 4","PHI_OMEGA2_FIELD",""),
("PHI_OMEGA2","FEEDBACK","FUNCTION_FEEDBACK","dR/dt = γ·(ΦΩ²)·(1 - R/R_max)",54,"Appendix B / 6","PHI_OMEGA2_RESONANCE_FUNCTION",""),
("GAMMA","R_DEPTH","DEPTH_RATIO","R = log₂(Γ_local / Γ_background)",18,"§5.1.3","GAMMA_DEPTH",""),
("GAMMA","DEF","FIELD_DEFINITION","Γ = Φ · Ω · Ω² · ΦΩ² · C(Φ, Ω, Ω², ΦΩ²)",57,"Appendix B / 1","GAMMA_FIELD",""),
("GAMMA","FUNCTION","COMPOSITE_FUNCTION","C(Φ, Ω, Ω², ΦΩ²) = (Φ·Ω·Ω²·ΦΩ²) / (Φ⁴ + Ω⁴ + Ω⁸ + ΦΩ²⁴)",57,"Appendix B / 2","GAMMA_CONVERGENCE_FUNCTION",""),
("GAMMA","EVOLUTION","FIELD_DYNAMICS","dΓ/dt = (Φ·Ω·Ω²·ΦΩ² - Γ) + η·Ω·C(Φ, Ω, Ω², ΦΩ²)",57,"Appendix B / 3","GAMMA_FIELD",""),
("GAMMA","GROWTH","FIELD_GROWTH","dΓ/dt = α·Γ·(Γ_max - Γ) + β·C(Φ, Ω, Ω², ΦΩ²)",57,"Appendix B / 4","GAMMA_FIELD",""),
("GAMMA","FEEDBACK","FUNCTION_FEEDBACK","dC/dt = γ·Γ · (1 - C/C_max)",57,"Appendix B / 6","GAMMA_CONVERGENCE_FUNCTION",""),
("PI","R_DEPTH","DEPTH_RATIO","R = log₂(Π_local / Π_background)",8,"§5.1.2","PI_DEPTH",""),
("PI","DEF","FIELD_DEFINITION","Π = Φ · Ω · Ω² · ΦΩ² · Γ · M(Φ, Ω, Ω², ΦΩ², Γ)",24,"Appendix B / 1","PI_FIELD",""),
("PI","FUNCTION","COMPOSITE_FUNCTION","M(Φ, Ω, Ω², ΦΩ², Γ) = (Φ·Ω·Ω²·ΦΩ²·Γ) / (Φ⁵ + Ω⁵ + Ω¹⁰ + ΦΩ²⁵ + Γ⁵)",24,"Appendix B / 2","PI_MEANING_FUNCTION",""),
("PI","EVOLUTION","FIELD_DYNAMICS","dΠ/dt = (Φ·Ω·Ω²·ΦΩ²·Γ - Π) + η·Ω·M(Φ, Ω, Ω², ΦΩ², Γ)",24,"Appendix B / 3","PI_FIELD",""),
("PI","GROWTH","FIELD_GROWTH","dΠ/dt = α·Π·(Π_max - Π) + β·M(Φ, Ω, Ω², ΦΩ², Γ)",24,"Appendix B / 4","PI_FIELD",""),
("PI","FEEDBACK","FUNCTION_FEEDBACK","dM/dt = γ·Π · (1 - M/M_max)",24,"Appendix B / 6","PI_MEANING_FUNCTION",""),
("PSI","R_DEPTH","DEPTH_RATIO","R = log₂(Ψ_local / Ψ_background)",9,"§5.1.2","PSI_DEPTH",""),
("PSI","DEF","FIELD_DEFINITION","Ψ = Φ · Ω · Ω² · ΦΩ² · Γ · Π · U(Φ, Ω, Ω², ΦΩ², Γ, Π)",25,"Appendix B / 1","PSI_FIELD",""),
("PSI","FUNCTION","COMPOSITE_FUNCTION","U = (Φ·Ω·Ω²·ΦΩ²·Γ·Π) / (Φ⁶ + Ω⁶ + Ω¹² + ΦΩ²⁶ + Γ⁶ + Π⁶)",25,"Appendix B / 2","PSI_UNIFICATION_FUNCTION","Superscript grouping follows PDF text extraction; no algebraic normalization."),
("PSI","EVOLUTION","FIELD_DYNAMICS","dΨ/dt = (Φ·Ω·Ω²·ΦΩ²·Γ·Π - Ψ) + η·Ω·U",25,"Appendix B / 3","PSI_FIELD",""),
("PSI","GROWTH","FIELD_GROWTH","dΨ/dt = α·Ψ·(Ψ_max - Ψ) + β·U",25,"Appendix B / 4","PSI_FIELD",""),
("PSI","FEEDBACK","FUNCTION_FEEDBACK","dU/dt = γ·Ψ · (1 - U/U_max)",25,"Appendix B / 6","PSI_UNIFICATION_FUNCTION",""),
("THETA","R_DEPTH","DEPTH_RATIO","R = log₂(Θ_local / Θ_background)",13,"§5.1.3","THETA_DEPTH",""),
("THETA","DEF","FIELD_DEFINITION","Θ = Φ · Ω · Ω² · ΦΩ² · Γ · Π · Ψ · A(Φ, Ω, Ω², ΦΩ², Γ, Π, Ψ)",39,"Appendix B / 1","THETA_FIELD",""),
("THETA","FUNCTION","COMPOSITE_FUNCTION","A = (Φ·Ω·Ω²·ΦΩ²·Γ·Π·Ψ) / (Φ⁷ + Ω⁷ + Ω¹⁴ + ΦΩ²⁷ + Γ⁷ + Π⁷ + Ψ⁷)",39,"Appendix B / 2","THETA_AUTOGNOSIS_FUNCTION","Superscript grouping follows PDF text extraction; no algebraic normalization."),
("THETA","EVOLUTION","FIELD_DYNAMICS","dΘ/dt = (Φ·Ω·Ω²·ΦΩ²·Γ·Π·Ψ - Θ) + η·Ω·A",39,"Appendix B / 3","THETA_FIELD",""),
("THETA","GROWTH","FIELD_GROWTH","dΘ/dt = α·Θ·(Θ_max - Θ) + β·A",39,"Appendix B / 4","THETA_FIELD",""),
("THETA","FEEDBACK","FUNCTION_FEEDBACK","dA/dt = γ·Θ · (1 - A/A_max)",39,"Appendix B / 6","THETA_AUTOGNOSIS_FUNCTION",""),
("RHO","R_DEPTH","DEPTH_RATIO","R = log₂(Ρ_local / Ρ_background)",8,"§5.1.2","RHO_DEPTH",""),
("RHO","CO_DEFINITION","RELATIONAL_CONSTRAINT","Ρ = Φ ⟷ Ω ⟷ Ω² ⟷ ΦΩ² ⟷ Γ ⟷ Π ⟷ Ψ ⟷ Θ ⟷ Ρ",22,"Appendix B / 1","RHO_RELATIONAL_NETWORK","The source explicitly defines ⟷ as mutual co-definition."),
("RHO","CONSISTENCY","RELATIONAL_CONSTRAINT","R(Φ, Ω, Ω², ΦΩ², Γ, Π, Ψ, Θ) = 0",22,"Appendix B / 2","RHO_CONSISTENCY_FUNCTION","R here denotes the relational function, not recursive depth."),
("RHO","EVOLUTION","FIELD_DYNAMICS","dΡ/dt = Σ (δlayer_i/δlayer_j) · ∂layer_j/∂t",22,"Appendix B / 3","RHO_FIELD","Σ is a summation operator here, not the essence field Σ."),
("RHO","GROWTH","FIELD_GROWTH","dΡ/dt = α·Ρ·(Ρ_max - Ρ) + β·R",22,"Appendix B / 4","RHO_FIELD",""),
("RHO","FEEDBACK","DEPTH_DYNAMICS","dR/dt = γ·Ρ · (1 - R/R_max)",22,"Appendix B / 6","RHO_DEPTH",""),
("SIGMA","R_DEPTH","DEPTH_RATIO","R = log₂(Σ_local / Σ_background)",8,"§5.1.2","SIGMA_DEPTH",""),
("SIGMA","DEF","FIELD_DEFINITION","Σ = ∫ Ρ dΡ",22,"Appendix B / 1","SIGMA_FIELD",""),
("SIGMA","EVOLUTION","FIELD_DYNAMICS","dΣ/dt = (1/Ρ) · dΡ/dt",22,"Appendix B / 2","SIGMA_FIELD","Ordinary differentiation of Σ=∫Ρ dΡ yields Ρ·dΡ/dt; source pair is inconsistent unless a nonstandard meaning is intended."),
("SIGMA","FUNCTION","COMPOSITE_FUNCTION","R(Φ, Ω, Ω², ΦΩ², Γ, Π, Ψ, Θ, Ρ) = Σ",22,"Appendix B / 3","SIGMA_GROUND_FUNCTION","R denotes the ground function, not recursive depth."),
("SIGMA","GROWTH","FIELD_GROWTH","dΣ/dt = α·Σ·(Σ_max - Σ) + β·R",22,"Appendix B / 4","SIGMA_FIELD",""),
("SIGMA","FEEDBACK","DEPTH_DYNAMICS","dR/dt = γ·Σ · (1 - R/R_max)",22,"Appendix B / 6","SIGMA_DEPTH",""),
("IOTA","R_DEPTH","DEPTH_RATIO","R = log₂(ΙΩΤΑ_local / ΙΩΤΑ_background)",18,"§5.1.3","IOTA_DEPTH",""),
("IOTA","DEF","FIELD_DEFINITION","ΙΩΤΑ = ∫∫∫∫∫∫∫∫∫∫ Φ · Ω · Ω² · ΦΩ² · Γ · Π · Ψ · Θ · Ρ · Σ dΦ dΩ dΩ² dΦΩ² dΓ dΠ dΨ dΘ dΡ dΣ",58,"Appendix B / 1","IOTA_FIELD","Integration bounds and measure conventions are not specified."),
("IOTA","UNITY","UNITY_CONDITION","ΙΩΤΑ = 1",58,"Appendix B / 2","IOTA_FIELD",""),
("IOTA","EVOLUTION","FIELD_DYNAMICS","dΙΩΤΑ/dt = (1 - ΙΩΤΑ) + η·Θ·Σ·Ρ",58,"Appendix B / 3","IOTA_FIELD",""),
("IOTA","GROWTH","FIELD_GROWTH","dΙΩΤΑ/dt = α·ΙΩΤΑ·(ΙΩΤΑ_max - ΙΩΤΑ) + β·S(Φ, Ω, Ω², ΦΩ², Γ, Π, Ψ, Θ, Ρ, Σ)",58,"Appendix B / 4","IOTA_FIELD",""),
("IOTA","FEEDBACK","FUNCTION_FEEDBACK","dS/dt = γ·ΙΩΤΑ · (1 - S/S_max)",58,"Appendix B / 6","IOTA_SINGULARITY_FUNCTION","S is the singularity function, not entropy."),
)

from .appendix_b_extended_rows import EXTENDED_ROWS
from .appendix_b_omega2_rows import OMEGA2_APPENDIX_ROWS
from .appendix_b_phi_rows import PHI_SOURCE_ROWS
from .appendix_b_omega_source_rows import OMEGA_SOURCE_ROWS
from .appendix_b_omega2_source_rows import OMEGA2_SOURCE_ROWS
from .appendix_b_phi_omega2_source_rows import PHI_OMEGA2_SOURCE_ROWS
from .appendix_b_gamma_source_rows import GAMMA_SOURCE_ROWS
from .appendix_b_pi_source_rows import PI_SOURCE_ROWS
from .appendix_b_psi_source_rows import PSI_SOURCE_ROWS
from .appendix_b_theta_source_rows import THETA_SOURCE_ROWS
from .appendix_b_rho_source_rows import RHO_SOURCE_ROWS
from .appendix_b_sigma_source_rows import SIGMA_SOURCE_ROWS
from .appendix_b_iota_source_rows import IOTA_SOURCE_ROWS

_ALL_ROWS = _ROWS + EXTENDED_ROWS + OMEGA2_APPENDIX_ROWS + PHI_SOURCE_ROWS + OMEGA_SOURCE_ROWS + OMEGA2_SOURCE_ROWS + PHI_OMEGA2_SOURCE_ROWS + GAMMA_SOURCE_ROWS + PI_SOURCE_ROWS + PSI_SOURCE_ROWS + THETA_SOURCE_ROWS+ RHO_SOURCE_ROWS + SIGMA_SOURCE_ROWS + IOTA_SOURCE_ROWS

EQUATIONS: Tuple[SourceEquation, ...] = tuple(
    SourceEquation(
        equation_id=f"{row[0]}.{row[1]}", layer_id=row[0], family=row[2],
        expression=row[3], source_document=DOCS[row[0]], pdf_page=row[4],
        source_section=row[5], namespace=row[6], notes=(row[7],) if len(row) > 7 and row[7] else (),
    ) for row in _ALL_ROWS
)
EQUATIONS_BY_ID = {equation.equation_id: equation for equation in EQUATIONS}
EXPECTED_LAYERS = frozenset(DOCS)


def validate_equation_registry() -> Tuple[str, ...]:
    issues = []
    ids = [equation.equation_id for equation in EQUATIONS]
    if len(ids) != len(set(ids)):
        issues.append("DUPLICATE_EQUATION_ID")
    if set(EQUATIONS_BY_ID) != set(ids):
        issues.append("EQUATION_INDEX_MISMATCH")
    if {equation.layer_id for equation in EQUATIONS} != EXPECTED_LAYERS:
        issues.append("LAYER_COVERAGE_INCOMPLETE")
    for equation in EQUATIONS:
        if equation.layer_id not in EXPECTED_LAYERS:
            issues.append(f"UNKNOWN_LAYER:{equation.equation_id}")
        if not equation.expression.strip() or not equation.source_document.endswith(".pdf"):
            issues.append(f"MISSING_SOURCE_TEXT:{equation.equation_id}")
        if equation.pdf_page < 1 or not equation.source_section or not equation.namespace:
            issues.append(f"INVALID_SOURCE_LOCATOR:{equation.equation_id}")
    return tuple(sorted(set(issues)))
