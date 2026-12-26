"""In-body equation transcriptions from the Ω process source PDF.

Rows preserve the extracted source expressions and page/section locators.
Repeated statements are consolidated where the same source equation is printed
again; repetition locations are noted rather than counted as new equations.
No physical or mathematical validation is implied.
"""
OMEGA_SOURCE_ROWS = (
    ("OMEGA", "PHI_FIELD", "FIELD_DEFINITION", "Φ(x) = (1 / V_P) · Σ_{i,j ∈ Ω(x)} I_ij", 3, "§1.1", "OMEGA_PHI_FIELD", "The source's Ω(x) denotes a region/indexed domain here, not necessarily the process scalar Ω."),
    ("OMEGA", "PHI_MASTER", "FIELD_EQUATION", "□Φ + Λ(Φ) = (8πG(Φ)/c⁴)·T(C)_μν·g^μν + γ·C(Φ) + η·P̂ (Φ)", 4, "§1.3", "Repeated in §4.1 and §4.2; retained as one equation record."),
    ("OMEGA", "EXTENDED_MASTER", "EXTENDED_FIELD_EQUATION", "□Φ + Λ(Φ, Ω) = (8πG(Φ, Ω)/c⁴)·T(C, Ω)_μν·g^μν + γ(Ω)·C(Φ) + η(Ω)·P̂ (Φ)", 7, "§4.2", ""),
    ("OMEGA", "LAMBDA_OMEGA", "COSMOLOGICAL_TERM", "Λ(Φ, Ω) = Λ₀ · exp(-α·Ω)", 7, "§4.2.1", "Repeated in §10.1 p.16 as Λ(Ω); the distinct printed argument list is preserved."),
    ("OMEGA", "GRAVITY_OMEGA", "GRAVITATIONAL_COUPLING", "G(Φ, Ω) = G₀ · f(Φ/Φ₀) · g(Ω/Ω₀)", 7, "§4.2.2", "Repeated in §7.1 p.12."),
    ("OMEGA", "GRAVITY_MODULATOR", "AUXILIARY_FUNCTION", "g(Ω/Ω₀) = 1 / (1 + β·Ω/Ω₀)", 7, "§4.2.2", "Repeated in §7.1 p.12."),
    ("OMEGA", "INFORMATION_TENSOR", "INFORMATION_TENSOR", "T(C, Ω)_μν = (ħ/c) · (δC(Ω)/δg^μν)", 8, "§4.2.3", ""),
    ("OMEGA", "COMPLEXITY_OMEGA", "COMPLEXITY_FUNCTION", "C(Ω) = C₀ · (1 - μ·Ω)", 8, "§4.2.3", ""),
    ("OMEGA", "GAMMA_OMEGA", "COUPLING_FUNCTION", "γ(Ω) = γ₀ · (1 + δ·Ω)", 8, "§4.2.4", ""),
    ("OMEGA", "ETA_OMEGA", "COUPLING_FUNCTION", "η(Ω) = η₀ · (1 + ε·Ω)", 8, "§4.2.4", ""),
    ("OMEGA", "HAMILTONIAN", "OPERATOR_DEFINITION", "Ĥ_Ω = Ĥ_Φ + iℏ·(∂/∂t)ln(Ω)", 9, "§5.1", ""),
    ("OMEGA", "COMMUTATOR", "COMMUTATION_RELATION", "[Ĥ_Ω, Φ̂] = iℏ·(∂Φ̂/∂t)·Ω", 9, "§5.1", ""),
    ("OMEGA", "EIGENVALUE_EQUATION", "EIGENVALUE_EQUATION", "Ĥ_Ω |ψ_n⟩ = E_n(Ω) |ψ_n⟩", 9, "§5.2", ""),
    ("OMEGA", "ENERGY_SPECTRUM", "SPECTRAL_FUNCTION", "E_n(Ω) = E_n⁰ · (1 + Ω/Ω₀)", 9, "§5.2", ""),
    ("OMEGA", "OMEGA_VARIANCE", "QUANTUM_VARIANCE", "⟨δΩ²⟩ = ⟨Ω̂²⟩ - ⟨Ω̂⟩²", 10, "§5.3", ""),
    ("OMEGA", "ENTROPY_OMEGA", "ENTROPY_FUNCTION", "S(Ω) = S₀ · (1 - γ·Ω)", 10, "§6.1", "Repeated in §9.1 p.14."),
    ("OMEGA", "ENTROPY_PRODUCTION", "ENTROPY_DYNAMICS", "dS/dt = -Ω · (dC/dΩ) + σ", 10, "§6.1", "Repeated in §9.1 p.15."),
    ("OMEGA", "LANDAUER_EXTENDED", "INFORMATION_THERMODYNAMICS", "ΔS ≥ k_B · ΔC(Ω)", 10, "§6.2", ""),
    ("OMEGA", "COMPUTATIONAL_WORK", "COMPUTATIONAL_COST", "W(Ω) = W₀ / (1 + Ω/Ω₀)", 11, "§6.2", ""),
    ("OMEGA", "INFORMATION_FLOW", "INFORMATION_DYNAMICS", "dI/dt = Ω · (I_max - I)", 11, "§6.3", ""),
    ("OMEGA", "CHANNEL_CAPACITY", "CHANNEL_CAPACITY", "C_chan(Ω) = C_chan⁰ · (1 + Ω/Ω₀)", 11, "§6.3", ""),
    ("OMEGA", "RICCI_MODULATION", "CURVATURE_MODULATION", "R_μν(Ω) = R_μν⁰ + α·(∇_μ∇_νΩ - ½g_μν□Ω)", 12, "§7.2", ""),
    ("OMEGA", "GRAVITATIONAL_WAVE_AMPLITUDE", "WAVE_AMPLITUDE", "h_μν(Ω) = h_μν⁰ · (1 + Ω/Ω₀)", 12, "§7.3", ""),
    ("OMEGA", "GRAVITATIONAL_WAVE_SPECTRUM", "SPECTRAL_FUNCTION", "P(f, Ω) ∝ 1/f^α(Ω)", 13, "§7.3", ""),
    ("OMEGA", "SPECTRAL_INDEX", "SPECTRAL_FUNCTION", "α(Ω) = α₀ - β·Ω", 13, "§7.3", ""),
    ("OMEGA", "EXTENDED_UNCERTAINTY", "UNCERTAINTY_RELATION", "Δx·Δp ≥ ħ/2 + β·C(Ω)", 13, "§8.1", "Source-stated extension; not an experimentally established replacement for the Heisenberg relation."),
    ("OMEGA", "COHERENCE_TIME", "COHERENCE_FUNCTION", "τ_coh(Ω) = τ_coh⁰ · exp(Ω/Ω₀)", 13, "§8.2", ""),
    ("OMEGA", "DECOHERENCE_DYNAMICS", "DENSITY_MATRIX_DYNAMICS", "dρ/dt = -(1/τ_coh(Ω))·[Ĥ, ρ]", 14, "§8.2", "The source labels this expression Decoherence; the commutator form is transcribed literally."),
    ("OMEGA", "QUANTUM_COMPUTING_POWER", "COMPUTATIONAL_POWER", "V_qc(Ω) = V_classical · N_qubits · (1 + Ω/Ω₀)", 14, "§8.3", ""),
    ("OMEGA", "QUANTUM_ERROR_RATE", "ERROR_RATE", "P_err(Ω) = P_err⁰ · exp(-Ω/Ω₀)", 14, "§8.3", ""),
    ("OMEGA", "ARROW_OF_TIME", "THERMODYNAMIC_CONDITION", "dS/dt > 0 ⇔ dΩ/dt > 0", 15, "§9.2", ""),
    ("OMEGA", "REVERSIBILITY", "REVERSIBILITY_FUNCTION", "R_ev(Ω) = R_ev⁰ · (1 - exp(-Ω/Ω₀))", 15, "§9.3", "R_ev is source-specific reversibility notation, not recursive depth R."),
    ("OMEGA", "HUBBLE_EXPANSION", "COSMOLOGICAL_EXPANSION", "(ȧ/a) = H₀ · √( Ω/Ω₀ + (1 - Ω/Ω₀)·(a₀/a)³ )", 16, "§10.2", ""),
    ("OMEGA", "STRUCTURE_GROWTH", "COSMOLOGICAL_PERTURBATION", "δ(k, Ω) = δ₀(k) · (1 + Ω/Ω₀)^γ", 16, "§10.3", ""),
    ("OMEGA", "CMB_FLUCTUATION", "COSMOLOGICAL_PERTURBATION", "ΔT/T(Ω) = ΔT/T₀ · (1 + Ω/Ω₀)", 16, "§10.3", ""),
    ("OMEGA", "SUBSTRATE_TIME", "ASYMPTOTIC_TIME_INTEGRAL", "t_Substrate = ∫₀^∞ (1/Ω(t)) dt", 17, "§10.4", "The prose asserts convergence/finite arrival but supplies no Ω(t) growth law sufficient to establish it."),
    ("OMEGA", "OMEGA_CRITICAL", "THRESHOLD_VALUE", "Ω_crit ≈ 0.5", 18, "§11.3", "Source-stated consciousness threshold; not an empirically validated critical constant."),
    ("OMEGA", "OMEGA_NET", "COLLECTIVE_PROCESS_RATE", "Ω_net = (1/Φ_net)·dΦ_net/dt · (1/R_avg)·dR_avg/dt", 20, "§13.1", ""),
    ("OMEGA", "OMEGA_GLOBAL", "GLOBAL_PROCESS_RATE", "Ω_global = (1/Φ_global)·dΦ_global/dt · (1/R_global)·dR_global/dt", 21, "§13.2", ""),
    ("OMEGA", "OMEGA_NOOSPHERE", "COLLECTIVE_FUNCTION", "Ω_noos = Ω_net · Φ_net · R_avg", 21, "§13.3", ""),
)
