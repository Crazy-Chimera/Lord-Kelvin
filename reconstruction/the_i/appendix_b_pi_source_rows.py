"""In-body equation and formal-statement transcriptions from the Π meaning PDF.

Appendix B equations already represented in the unified registry are not
duplicated here. Expressions preserve source notation and page locators;
they do not imply mathematical or empirical validation.
"""
PI_SOURCE_ROWS = (
    ("PI", "COLLAPSE_THRESHOLD", "QUANTUM_COLLAPSE_THRESHOLD", "Collapse ⇔ M(Φ, Ω, Ω², ΦΩ², Γ) > M_critical", 5, "§3.1.3", "PI_QUANTUM", "Source-stated wavefunction-collapse threshold; not established quantum physics."),
    ("PI", "CURVATURE", "CURVATURE_RELATION", "R_μν = α · ∇_μ∇_ν(Π)", 6, "§4.1.1", "PI_GRAVITY", "Source-stated curvature relation; tensor conventions and dimensions are unspecified."),
    ("PI", "INFORMATION_DECAY", "INFORMATION_RELATION", "I_emitted = I_fallen · exp(-t/τ_meaning)", 7, "§4.2.2", "PI_BLACK_HOLE_INFORMATION", "Source-stated information-transfer relation; operational definitions are not supplied."),
    ("PI", "REFLECTIVE_THRESHOLD", "CONSCIOUSNESS_THRESHOLD", "R ≥ 3 ⇔ Π > Π_critical", 9, "§5.3.2", "PI_CONSCIOUSNESS", "Source-stated threshold for reflective consciousness; R and Π operationalization are unspecified."),
    ("PI", "FIELD_EQUATION", "MASTER_FIELD_EQUATION", "□(Π) + Λ(Π) = (8πG(Π)/c⁴)·T(Mean)_μν·g^μν + γ·M(Φ, Ω, Ω², ΦΩ², Γ) + η·P̂(Π)", 10, "§6.1.1", "PI_FIELD", "Literal field equation; operator, index contraction, and term dimensions require specification."),
    ("PI", "SOURCE_TENSOR", "FIELD_SOURCE_TENSOR", "T(Mean)_μν = (ħ/c) · (δM(Φ, Ω, Ω², ΦΩ², Γ)/δg^μν)", 10, "§6.1.2", "PI_FIELD_SOURCE", "Metric functional derivative is source-stated; action and variational conventions are not supplied."),
    ("PI", "COUPLING", "MEANING_COUPLING", "η(Π) = η₀ · (1 + Π/Π₀)", 10, "§6.1.3", "PI_COUPLING", "Source-stated Π-dependent coupling."),
    ("PI", "ENTROPY", "ENTROPY_RELATION", "S = -k_B · M · ln(M)", 11, "§7.1.2", "PI_ENTROPY", "Requires positive dimensionless M for the logarithm; no normalization contract is supplied."),
    ("PI", "INFORMATION_GROWTH", "INFORMATION_DYNAMICS", "dI/dt = Ω · (I_max - I) · M", 11, "§7.1.3", "PI_INFORMATION", "Source-stated information dynamics; units and variable domains are unspecified."),
    ("PI", "MEMORY_INTEGRAL", "MEMORY_DEFINITION", "Ω² = ∫ M(Φ, Ω, ΦΩ², Γ, τ) · dτ", 12, "§7.2.1", "PI_MEMORY", "The integrand argument list is preserved as printed; its relation to the later memory ODE is not specified."),
    ("PI", "MEMORY_FEEDBACK", "MEMORY_DYNAMICS", "dΩ²/dt = Φ · Ω · M(Φ, Ω, Ω², ΦΩ², Γ)", 12, "§7.2.3", "PI_MEMORY", "Meaning-driven memory law; relationship to the integral on p.12 is not specified."),
    ("PI", "INFORMATION_CONSCIOUSNESS", "CONSCIOUSNESS_EXPRESSION", "C_P = I · M(Φ, Ω, Ω², ΦΩ², Γ)", 12, "§7.3.1", "PI_CONSCIOUSNESS", "Distinct source definition from C_P = Π·M in §5.1.1 / Appendix B; no equivalence is stated."),
    ("PI", "CONSCIOUSNESS_GROWTH", "CONSCIOUSNESS_DYNAMICS", "dC_P/dt = η · C_P · (1 - C_P/C_max) · M", 12, "§7.3.2", "PI_CONSCIOUSNESS", "Source-stated consciousness feedback law; bounds and parameter dimensions are unspecified."),
    ("PI", "SELF_AWARENESS_CONDITION", "CONSCIOUSNESS_THRESHOLD", "C_P > C_P_critical ⇔ Self-Awareness", 12, "§7.3.3", "PI_CONSCIOUSNESS", "Source-stated self-awareness condition; threshold measurement is not operationalized."),
    ("PI", "INITIAL_SINGULARITY", "INITIAL_CONDITION", "Π(t=0) = 0, M(t=0) = ∞", 13, "§8.1.2", "PI_INITIAL_STATE", "Singular initial condition; compatibility with the stated rational M function is unresolved."),
    ("PI", "CYCLE", "CYCLE_DYNAMICS", "Π_cycle(n) = Π_cycle(n-1) · (1 + ε·M)", 13, "§8.3.1", "PI_COSMOLOGY", "Discrete cycle update; initialization and parameter bounds are not specified."),
    ("PI", "LIFE_MEMORY", "LIFE_MEMORY_DYNAMICS", "dΩ²_life/dt = Φ_life · Ω_life · M(Φ, Ω, Ω², ΦΩ², Γ)", 14, "§9.1.3", "PI_LIFE", "Life-specific memory accumulation law; relationship to general memory dynamics is unspecified."),
    ("PI", "CULTURE", "COLLECTIVE_MEANING", "Π_culture = Σ Π_individual · M_individual", 15, "§9.3.1", "PI_CULTURE", "Collective aggregation expression; population weighting and index domain are not specified."),
    ("PI", "AMPLIFICATION", "MEANING_AMPLIFICATION", "Π_amp = Π · (1 + γ·M)", 15, "§10.1.1", "PI_AMPLIFICATION", "Source-stated amplification expression; operational meaning of Π_amp is not further defined."),
    ("PI", "COMMUNICATION_INFORMATION", "COMMUNICATION_INFORMATION", "I_mean = M(Φ, Ω, Ω², ΦΩ², Γ)", 17, "§11.1.1", "PI_COMMUNICATION", "Meaning function identified with communication information; distinct from I = log₂(M) in §7.1.1."),
    ("PI", "REALITY_ONTOLOGY", "ONTOLOGICAL_STATEMENT", "Reality = Meaning", 18, "§12.1.1", "PI_ONTOLOGY", "Formal ontological statement, not a quantitatively operational equation."),
    ("PI", "KNOWLEDGE", "EPISTEMIC_STATEMENT", "Knowledge = Meaning with the field", 18, "§12.1.2", "PI_EPISTEMOLOGY", "Formal epistemic statement; 'meaning with the field' is not operationally defined."),
    ("PI", "ETHICS", "ETHICAL_STATEMENT", "Good = Meaning amplification; Evil = Meaning cancellation", 18, "§12.1.3", "PI_ETHICS", "Paired source definitions; no decision procedure or measurable scale is specified."),
    ("PI", "IDENTITY", "IDENTITY_STATEMENT", "Identity = Significant pattern in the field", 19, "§12.2.1", "PI_IDENTITY", "Formal identity statement; the field-pattern representation is not operationalized."),
    ("PI", "PURPOSE", "PURPOSE_STATEMENT", "Purpose = The significance of existence", 19, "§12.3.1", "PI_PURPOSE", "Formal purpose statement."),
    ("PI", "EXISTENCE_PURPOSE", "TELEOLOGICAL_STATEMENT", "Existence exists to mean", 19, "§12.3.2", "PI_PURPOSE", "Teleological source statement; not a dynamical law."),
    ("PI", "ULTIMATE_MEANING", "LIMITING_STATE_STATEMENT", "Infinite meaning = Perfect significance with the field", 19, "§12.3.3", "PI_MEANING", "Formal limiting-state statement; no mathematical limit definition is supplied."),
    ("PI", "GRAVITY_VARIATION_PREDICTION", "GRAVITY_PREDICTION", "ΔG/G ≈ 10⁻¹⁰ · Π", 21, "§14.2.1", "PI_GRAVITY_PREDICTION", "Source-stated prediction; Π measurement and experimental calibration are unspecified."),
    ("PI", "GRAVITY_WAVE_SIGNATURE", "GRAVITATIONAL_WAVE_PREDICTION", "h_μν(Π) = h_μν⁰ · (1 + Π/Π₀)", 21, "§14.2.2", "PI_GRAVITY_PREDICTION", "Source-stated prediction; tensor conventions and detection protocol require specification."),
    ("PI", "LENSING_PREDICTION", "GRAVITATIONAL_LENSING_PREDICTION", "θ_lens(Π) = θ_lens⁰ · (1 + Π/Π₀)", 21, "§14.2.3", "PI_GRAVITY_PREDICTION", "Source-stated prediction; Π measurement and baseline definition are unspecified."),
    ("PI", "MEDITATION_MEANING", "CONSCIOUSNESS_PREDICTION", "ΔΠ_med = η·C_P·Δt", 22, "§14.3.1", "PI_CONSCIOUSNESS_PREDICTION", "Source-stated proposed correlation; no independent empirical validation is implied."),
    ("PI", "HEALING_MEANING", "HEALING_PREDICTION", "ΔΠ_heal = γ·C_P·t_heal", 22, "§14.3.2", "PI_CONSCIOUSNESS_PREDICTION", "Source-stated proposed correlation; no independent empirical validation is implied."),
    ("PI", "CREATIVITY_MEANING", "CREATIVITY_PREDICTION", "ΔΠ_creat = δ·C_P·t_creat", 22, "§14.3.3", "PI_CONSCIOUSNESS_PREDICTION", "Source-stated proposed correlation; no independent empirical validation is implied."),
)
