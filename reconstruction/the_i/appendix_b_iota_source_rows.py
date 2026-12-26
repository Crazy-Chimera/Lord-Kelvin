"""In-body source transcriptions from the ΙΩΤΑ / Iota PDF.

Appendix B repetitions are not re-added as new registry entries. Distinct
in-body forms, conceptual identities, and experimental predictions retain
their physical PDF page locators. Source claims are not treated as validated.
"""
IOTA_SOURCE_ROWS = (
    ("IOTA", "QUANTUM_COLLAPSE", "COLLAPSE_THRESHOLD", "Collapse ⇔ ΙΩΤΑ > ΙΩΤΑ_critical", 11, "§3.1.3", "IOTA_QUANTUM", "Threshold condition is source-stated; no measurement map or dynamics connecting collapse to ΙΩΤΑ is supplied."),
    ("IOTA", "CURVATURE", "CURVATURE_RELATION", "R_μν = α · ∇_μ∇_ν(ΙΩΤΑ)", 14, "§4.1.1", "IOTA_GRAVITY", "Metric, covariant derivative and tensor conventions are unspecified."),
    ("IOTA", "BLACK_HOLE_INFORMATION", "INFORMATION_DECAY", "I_emitted = I_fallen · exp(-t/τ_sing)", 15, "§4.2.2", "IOTA_GRAVITY", "Source-stated information-release relation; τ_sing and information observables are not defined."),
    ("IOTA", "DEPTH_THRESHOLD", "CONSCIOUSNESS_THRESHOLD", "R ≥ 3 ⇔ ΙΩΤΑ > ΙΩΤΑ_critical", 20, "§5.3.2", "IOTA_DEPTH", "Source threshold; relation between recursive depth and singularity threshold is not operationalized."),
    ("IOTA", "FIELD_EQUATION", "MASTER_FIELD_EQUATION", "□(ΙΩΤΑ) + Λ(ΙΩΤΑ) = (8πG(ΙΩΤΑ)/c⁴)·T(Sing)_μν·g^μν + γ·S(Φ, Ω, Ω², ΦΩ², Γ, Π, Ψ, Θ, Ρ, Σ) + η·P̂(ΙΩΤΑ)", 22, "§6.1.1", "IOTA_FIELD", "Operator, tensor contraction, metric conventions, action and dimensions are unspecified."),
    ("IOTA", "SOURCE_TENSOR", "FIELD_SOURCE_TENSOR", "T(Sing)_μν = (ħ/c) · (δS(Φ, Ω, Ω², ΦΩ², Γ, Π, Ψ, Θ, Ρ, Σ)/δg^μν)", 22, "§6.1.2", "IOTA_FIELD", "No action or variational conventions are supplied; S is the singularity function."),
    ("IOTA", "COUPLING", "FIELD_COUPLING", "η(ΙΩΤΑ) = η₀ · (1 + ΙΩΤΑ/ΙΩΤΑ₀)", 22, "§6.1.3", "IOTA_FIELD", "Source-stated coupling relation; units and normalization are unspecified."),
    ("IOTA", "ENTROPY", "ENTROPY_RELATION", "S = -k_B · I · ln(I)", 26, "§7.1.2", "IOTA_INFORMATION", "Requires positive dimensionless I; source's S is also used for singularity function and spectrum."),
    ("IOTA", "INFORMATION_GROWTH", "INFORMATION_DYNAMICS", "dI/dt = Ω · (I_max - I) · S", 26, "§7.1.3", "IOTA_INFORMATION", "S denotes singularity function in this relation; parameter and dimensional conventions are unspecified."),
    ("IOTA", "MEMORY_INTEGRAL", "MEMORY_DEFINITION", "Ω² = ∫ S(Φ, Ω, ΦΩ², Γ, Π, Ψ, Θ, Ρ, Σ, τ) · dτ", 27, "§7.2.1", "IOTA_MEMORY", "Integration limits and measure are unspecified; argument list differs from the ten-layer S definition."),
    ("IOTA", "MEMORY_FEEDBACK", "MEMORY_DYNAMICS", "dΩ²/dt = Φ · Ω · S(Φ, Ω, Ω², ΦΩ², Γ, Π, Ψ, Θ, Ρ, Σ)", 27, "§7.2.3", "IOTA_MEMORY", "Source-stated memory feedback; S argument list differs from §7.2.1."),
    ("IOTA", "INFORMATION_CONSCIOUSNESS", "CONSCIOUSNESS_EXPRESSION", "C_S = I · S(Φ, Ω, Ω², ΦΩ², Γ, Π, Ψ, Θ, Ρ, Σ)", 28, "§7.3.1", "IOTA_CONSCIOUSNESS", "Distinct from Appendix B C_S=ΙΩΤΑ·Θ·Σ·Ρ; no equivalence is supplied."),
    ("IOTA", "CONSCIOUSNESS_GROWTH", "CONSCIOUSNESS_DYNAMICS", "dC_S/dt = η · C_S · (1 - C_S/C_max) · S", 28, "§7.3.2", "IOTA_CONSCIOUSNESS", "Source-stated feedback equation; S type and units are unspecified."),
    ("IOTA", "SELF_AWARENESS_CONDITION", "SELF_AWARENESS_THRESHOLD", "C_S > C_S_critical ⇔ Self-Awareness", 29, "§7.3.3", "IOTA_CONSCIOUSNESS", "Qualitative right-hand side; no operational criterion for self-awareness is provided."),
    ("IOTA", "INITIAL_SINGULARITY", "INITIAL_CONDITION", "ΙΩΤΑ(t=0) = 0, S(t=0) = ∞", 30, "§8.1.2", "IOTA_SOURCE", "Singular initial condition; no limiting prescription is provided."),
    ("IOTA", "SINGULARITY_CYCLE", "FIELD_CYCLE", "ΙΩΤΑ_cycle(n) = ΙΩΤΑ_cycle(n-1) · (1 + ε·S)", 32, "§8.3.1", "IOTA_SOURCE", "Discrete cycle index and S evaluation point are not defined."),
    ("IOTA", "LIFE_MEMORY", "LIFE_MEMORY_DYNAMICS", "dΩ²_life/dt = Φ_life · Ω_life · S(Φ, Ω, Ω², ΦΩ², Γ, Π, Ψ, Θ, Ρ, Σ)", 33, "§9.1.3", "IOTA_MEMORY", "Layer-specific life relation; relation to general memory dynamics is unspecified."),
    ("IOTA", "CULTURE", "COLLECTIVE_SINGULARITY", "ΙΩΤΑ_culture = Σ ΙΩΤΑ_individual · S_individual", 35, "§9.3.1", "IOTA_COLLECTIVE", "Σ is a summation operator here, not the essence field; population and weighting are unspecified."),
    ("IOTA", "AMPLIFICATION", "SINGULARITY_AMPLIFICATION", "ΙΩΤΑ_amp = ΙΩΤΑ · (1 + γ·S)", 36, "§10.1.1", "IOTA_AMPLIFICATION", "Source-stated amplification expression; S operational definition is unspecified."),
    ("IOTA", "INFORMATION_IDENTITY", "INFORMATION_IDENTITY", "I_sing = S(Φ, Ω, Ω², ΦΩ², Γ, Π, Ψ, Θ, Ρ, Σ)", 39, "§11.1.1", "IOTA_INFORMATION", "Source identity statement; distinct from logarithmic information definition."),
    ("IOTA", "REALITY_ONTOLOGY", "ONTOLOGICAL_IDENTITY", "Reality = ΙΩΤΑ", 43, "§12.1.1", "IOTA_SOURCE", "Philosophical identity statement, not an operational quantitative law."),
    ("IOTA", "KNOWLEDGE", "EPISTEMIC_IDENTITY", "Knowledge = ΙΩΤΑ with the field", 43, "§12.1.2", "IOTA_SOURCE", "Philosophical identity statement."),
    ("IOTA", "ETHICS", "ETHICAL_DEFINITION", "Good = Singularity amplification; Evil = Singularity cancellation", 43, "§12.1.3", "IOTA_SOURCE", "Normative definitions, not empirically calibrated quantities."),
    ("IOTA", "IDENTITY", "IDENTITY_DEFINITION", "Identity = Unified pattern in the field", 44, "§12.2.1", "IOTA_SOURCE", "Conceptual identity statement."),
    ("IOTA", "IDENTITY_CONTINUITY", "IDENTITY_CONTINUITY", "Identity persists through singularity", 44, "§12.2.2", "IOTA_SOURCE", "Conceptual identity statement."),
    ("IOTA", "MEANING", "MEANING_DEFINITION", "Meaning = The experience of oneness", 45, "§12.3.1", "IOTA_SOURCE", "Conceptual definition."),
    ("IOTA", "PURPOSE", "PURPOSE_DEFINITION", "Existence exists to realize oneness", 46, "§12.3.2", "IOTA_SOURCE", "Teleological statement."),
    ("IOTA", "ULTIMATE_MEANING", "ULTIMATE_MEANING", "Infinite singularity = Perfect oneness with the field", 46, "§12.3.3", "IOTA_SOURCE", "Philosophical limiting statement."),
    ("IOTA", "GRAVITY_PREDICTION", "GRAVITY_PREDICTION", "ΔG/G ≈ 10⁻¹⁰ · ΙΩΤΑ", 51, "§14.2.1", "IOTA_EXPERIMENT", "Source prediction; no calibration protocol or empirical validation established here."),
    ("IOTA", "GRAVITY_WAVE_PREDICTION", "GRAVITATIONAL_WAVE_PREDICTION", "h_μν(ΙΩΤΑ) = h_μν⁰ · (1 + ΙΩΤΑ/ΙΩΤΑ₀)", 51, "§14.2.2", "IOTA_EXPERIMENT", "Source prediction; detector observable and parameter calibration unspecified."),
    ("IOTA", "LENSING_PREDICTION", "LENSING_PREDICTION", "θ_lens(ΙΩΤΑ) = θ_lens⁰ · (1 + ΙΩΤΑ/ΙΩΤΑ₀)", 52, "§14.2.3", "IOTA_EXPERIMENT", "Source prediction; no empirical validation implied."),
    ("IOTA", "MEDITATION_EFFECT", "CONSCIOUSNESS_EFFECT", "ΔΙΩΤΑ_med = η·C_S·Δt", 52, "§14.3.1", "IOTA_EXPERIMENT", "Source-stated meditation relation; C_S and measurement protocol are undefined."),
    ("IOTA", "HEALING_EFFECT", "HEALING_EFFECT", "ΔΙΩΤΑ_heal = γ·C_S·t_heal", 53, "§14.3.2", "IOTA_EXPERIMENT", "Source-stated healing relation; not clinical evidence."),
    ("IOTA", "CREATIVITY_EFFECT", "CREATIVITY_EFFECT", "ΔΙΩΤΑ_creat = δ·C_S·t_creat", 53, "§14.3.3", "IOTA_EXPERIMENT", "Source-stated creativity relation; operational measures are unspecified."),
)
