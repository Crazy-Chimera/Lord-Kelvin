"""Supplemental in-body Φ equations transcribed from the primary Φ PDF.

These rows are source evidence only. They preserve the printed expressions and
do not assert mathematical derivation, dimensional consistency, or empirical validity.
"""
PHI_SOURCE_ROWS = (
    ("PHI", "ACTION", "ACTION_FUNCTIONAL", "S[Φ] = ∫ d⁴x √(-g) · [(1/2) g^μν ∇_μ Φ ∇_ν Φ - V(Φ) + λ·C(Φ)]", 17, "§5.1", "PHI_ACTION", ""),
    ("PHI", "STATIONARY_ACTION", "VARIATIONAL_CONDITION", "δS[Φ] / δΦ = 0", 18, "§5.2", "PHI_ACTION", "The source describes this as the stationary-action condition."),
    ("PHI", "EXTENDED_UNCERTAINTY", "UNCERTAINTY_RELATION", "Δx · Δp ≥ ħ/2 + β · C(x, p)", 18, "§5.3", "Source claim is transcribed, not endorsed as a modification of the experimentally established uncertainty relation."),
    ("PHI", "ENTROPY_COMPLEXITY", "ENTROPY_RELATION", "ΔS ≥ k_B · ΔC", 19, "§5.4", "The same expression is repeated on physical PDF p.47."),
    ("PHI", "MASS", "MASS_RELATION", "m = (ħ/c²) · ⟨dC/dt⟩", 21, "§6.3", ""),
    ("PHI", "DISTANCE", "EMERGENT_DISTANCE", "d = ℓ_P / I", 22, "§7.2", "The source uses I as an entanglement measure; operational calibration is not specified here."),
    ("PHI", "SUBJECTIVE_TIME", "TIME_RELATION", "τ = 1 / (dC/dt)", 24, "§7.4", "Singular when dC/dt = 0; no regularization is specified in the source."),
    ("PHI", "INFORMATION_FORCE", "FORCE_RELATION", "F_info = -γ · ∇C(x)", 25, "§8.1", ""),
    ("PHI", "BOOTSTRAP", "INITIAL_STATE_RELATION", "S₀ = E⁻¹(S*)", 31, "§9.4", "The inverse Compute operator's domain and existence conditions are not specified."),
    ("PHI", "SUBSTRATE_BOUNDARY", "BOUNDARY_CONDITION", "K = 1; C = 0", 31, "§10.1", "Paired defining conditions for Substrate*; recorded as one source record."),
)
