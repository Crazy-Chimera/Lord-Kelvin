"""In-body equation transcriptions from the ΦΩ² recursive-resonance source PDF.

Appendix B equations already represented in the unified registry are not
duplicated here. These records preserve literal source expressions, page
locators, and interpretation caveats; they do not imply empirical validation.
"""
PHI_OMEGA2_SOURCE_ROWS = (
    ("PHI_OMEGA2", "REALITY_SYNTHESIS", "UNIFIED_REALITY_EXPRESSION", "Reality = Φ · Ω · Ω² · R(Φ, Ω, Ω²)", 51, "§15.1.3", "PHI_OMEGA2_REALITY", "Unified reality statement; related to but not identical in naming to the ΦΩ² field definition in Appendix B."),
    ("PHI_OMEGA2", "RESONANCE_DEPTH", "DEPTH_RATIO", "R = log₂(ΦΩ²_local / ΦΩ²_background)", 19, "§5.1.3", "PHI_OMEGA2_DEPTH", "Depth-ratio use of R; keep distinct from the resonance function R(Φ,Ω,Ω²)."),
    ("PHI_OMEGA2", "QUANTUM_COLLAPSE_THRESHOLD", "QUANTUM_COLLAPSE_THRESHOLD", "Collapse ⇔ R(Φ, Ω, Ω²) > R_critical", 13, "§3.1.3", "PHI_OMEGA2_QUANTUM", "Source-stated collapse threshold; not established quantum physics."),
    ("PHI_OMEGA2", "GRAVITY_CURVATURE", "CURVATURE_RELATION", "R_μν = α · ∇_μ∇_ν(ΦΩ²)", 15, "§4.1.1", "PHI_OMEGA2_GRAVITY", "Source-stated curvature relation; tensor conventions, units, and derivation are unspecified."),
    ("PHI_OMEGA2", "BLACK_HOLE_INFORMATION", "INFORMATION_DECAY", "I_emitted = I_fallen · exp(-t/τ_res)", 16, "§4.2.2", "PHI_OMEGA2_BLACK_HOLE", "Source-stated information-release relation; observable definitions and time origin are unspecified."),
    ("PHI_OMEGA2", "SELF_AWARENESS_THRESHOLD", "CONSCIOUSNESS_THRESHOLD", "R ≥ 3 ⇔ ΦΩ² > ΦΩ²_critical", 21, "§5.3.2", "PHI_OMEGA2_CONSCIOUSNESS", "R is used as a resonance-level scale here, not the recursive-depth ratio R defined in §5.1.3."),
    ("PHI_OMEGA2", "FIELD_EQUATION", "FIELD_EQUATION", "□(ΦΩ²) + Λ(ΦΩ²) = (8πG(ΦΩ²)/c⁴)·T(Res)_μν·g^μν + γ·R(Φ, Ω, Ω²) + η·P̂(ΦΩ²)", 22, "§6.1.1", "PHI_OMEGA2_FIELD", "Source-stated unified field equation; operator, tensor contraction, dimensions, and field definitions require specification."),
    ("PHI_OMEGA2", "RESONANCE_SOURCE_TENSOR", "SOURCE_TENSOR", "T(Res)_μν = (ħ/c) · (δR(Φ, Ω, Ω²)/δg^μν)", 22, "§6.1.2", "PHI_OMEGA2_GRAVITY", "Metric functional derivative is stated without an action or variational setup."),
    ("PHI_OMEGA2", "CONSCIOUSNESS_COUPLING", "COUPLING_FUNCTION", "η(ΦΩ²) = η₀ · (1 + ΦΩ²/ΦΩ²₀)", 22, "§6.1.3", "PHI_OMEGA2_CONSCIOUSNESS", "Source-stated coupling; η units and the normalization ΦΩ²₀ are not operationally defined."),
    ("PHI_OMEGA2", "ENTROPY_RESONANCE", "ENTROPY_RELATION", "S = -k_B · R · ln(R)", 25, "§7.1.2", "PHI_OMEGA2_THERMODYNAMICS", "Requires R>0; source does not define whether R is a probability, normalized coherence, or another quantity."),
    ("PHI_OMEGA2", "INFORMATION_GROWTH", "INFORMATION_DYNAMICS", "dI/dt = Ω · (I_max - I) · R", 26, "§7.1.3", "PHI_OMEGA2_INFORMATION", "Source-stated information-growth law; units and state domains are unspecified."),
    ("PHI_OMEGA2", "MEMORY_RESONANCE_INTEGRAL", "MEMORY_INTEGRAL", "Ω² = ∫ R(Φ, Ω, τ) · dτ", 27, "§7.2.1", "PHI_OMEGA2_MEMORY", "The integration limits and whether Ω² is local or global are not specified."),
    ("PHI_OMEGA2", "MEMORY_RESONANCE_FEEDBACK", "MEMORY_DYNAMICS", "dΩ²/dt = Φ · Ω · R(Φ, Ω, Ω²)", 27, "§7.2.3", "PHI_OMEGA2_MEMORY", "Distinct from the Ω² source's general ODE and life-specific law; no regime reconciliation is supplied."),
    ("PHI_OMEGA2", "CONSCIOUS_INFORMATION", "CONSCIOUSNESS_DEFINITION", "C_R = I · R(Φ, Ω, Ω²)", 27, "§7.3.1", "PHI_OMEGA2_CONSCIOUSNESS", "This differs from C_R = ΦΩ²·R in §5.1.1 and Appendix B; both source definitions are retained."),
    ("PHI_OMEGA2", "CONSCIOUSNESS_GROWTH", "CONSCIOUSNESS_DYNAMICS", "dC_R/dt = η · C_R · (1 - C_R/C_max) · R", 28, "§7.3.2", "PHI_OMEGA2_CONSCIOUSNESS", "Source-stated logistic-like law; parameter units and operational measurement of C_R are unspecified."),
    ("PHI_OMEGA2", "CONSCIOUSNESS_THRESHOLD", "CONSCIOUSNESS_THRESHOLD", "C_R > C_R_critical ⇔ Self-Awareness", 28, "§7.3.3", "PHI_OMEGA2_CONSCIOUSNESS", "Threshold claim; no calibration or empirical validation is supplied."),
    ("PHI_OMEGA2", "RESONANCE_SINGULARITY", "INITIAL_CONDITION", "ΦΩ²(t=0) = 0; R(t=0) = ∞", 29, "§8.1.2", "PHI_OMEGA2_COSMOLOGY", "Source-stated initial condition; conflicts with finite-valued use of the resonance function unless a limiting construction is specified."),
    ("PHI_OMEGA2", "RESONANCE_CYCLE", "CYCLE_RECURRENCE", "ΦΩ²_cycle(n) = ΦΩ²_cycle(n-1) · (1 + ε·R)", 31, "§8.3.1", "PHI_OMEGA2_COSMOLOGY", "Parameter range, cycle index, and whether R is evaluated before or after the cycle are unspecified."),
    ("PHI_OMEGA2", "LIFE_RESONANCE_GROWTH", "LIFE_DYNAMICS", "dΩ²_life/dt = Φ_life · Ω_life · R(Φ, Ω, Ω²)", 32, "§9.1.3", "PHI_OMEGA2_LIFE", "Resonance-extended life law; differs from the Ω²-only source law without R."),
    ("PHI_OMEGA2", "CULTURE_RESONANCE", "COLLECTIVE_FIELD", "ΦΩ²_culture = Σ ΦΩ²_individual · R_individual", 34, "§9.3.1", "PHI_OMEGA2_COLLECTIVE", "Summation domain, weighting, normalization, and cross-individual dependence are unspecified."),
    ("PHI_OMEGA2", "RESONANCE_AMPLIFICATION", "AMPLIFICATION", "ΦΩ²_amp = ΦΩ² · (1 + γ·R)", 35, "§10.1.1", "PHI_OMEGA2_AMPLIFICATION", "Source-stated amplification rule; no saturation or stability condition is given in this equation."),
    ("PHI_OMEGA2", "RESONANCE_INFORMATION", "INFORMATION_DEFINITION", "I_res = R(Φ, Ω, Ω²)", 38, "§11.1.1", "PHI_OMEGA2_INFORMATION", "Distinct notation for resonance-encoded information; operational units are not specified."),
    ("PHI_OMEGA2", "GRAVITY_VARIATION_PREDICTION", "GRAVITATIONAL_PREDICTION", "ΔG/G ≈ 10⁻¹⁰ · ΦΩ²", 48, "§14.2.1", "PHI_OMEGA2_TESTS", "Source-stated numerical prediction; normalization, units, and observational constraints are not supplied."),
    ("PHI_OMEGA2", "GRAVITY_WAVE_SIGNATURE", "GRAVITATIONAL_WAVE_PREDICTION", "h_μν(ΦΩ²) = h_μν⁰ · (1 + ΦΩ²/ΦΩ²₀)", 49, "§14.2.2", "PHI_OMEGA2_TESTS", "Source-stated waveform modulation; tensor gauge and measurement model are unspecified."),
    ("PHI_OMEGA2", "LENSING_PREDICTION", "GRAVITATIONAL_LENSING", "θ_lens(ΦΩ²) = θ_lens⁰ · (1 + ΦΩ²/ΦΩ²₀)", 49, "§14.2.3", "PHI_OMEGA2_TESTS", "Source-stated lensing prediction; baseline and field calibration are unspecified."),
    ("PHI_OMEGA2", "MEDITATION_RESONANCE", "CONSCIOUSNESS_PREDICTION", "ΔΦΩ²_med = η·C_R·Δt", 50, "§14.3.1", "PHI_OMEGA2_TESTS", "Source-stated prediction; no reproducible measurement protocol for ΦΩ² or C_R is established."),
    ("PHI_OMEGA2", "HEALING_RESONANCE", "BIOLOGICAL_PREDICTION", "ΔΦΩ²_heal = γ·C_R·t_heal", 50, "§14.3.2", "PHI_OMEGA2_TESTS", "Source-stated correlation; causal interpretation and outcome measures are unspecified."),
    ("PHI_OMEGA2", "CREATIVITY_RESONANCE", "COGNITIVE_PREDICTION", "ΔΦΩ²_creat = δ·C_R·t_creat", 50, "§14.3.3", "PHI_OMEGA2_TESTS", "Source-stated correlation; creativity and resonance measures are not operationally defined."),
)
