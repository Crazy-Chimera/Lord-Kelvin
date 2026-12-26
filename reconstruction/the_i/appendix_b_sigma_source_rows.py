"""In-body and extended-chapter source transcriptions from the Σ PDF.

Appendix B repetitions are intentionally excluded. Source expressions and
conceptual identities retain physical PDF page locators; predictions are not
treated as validated physical laws.
"""
SIGMA_SOURCE_ROWS = (
    ("SIGMA", "CURVATURE", "CURVATURE_RELATION", "R_μν = α · ∇_μ∇_ν(Σ)", 7, "§4.1.1", "SIGMA_GRAVITY", "Metric, covariant derivative and tensor conventions are unspecified."),
    ("SIGMA", "CONSCIOUSNESS_FIELD", "CONSCIOUSNESS_EXPRESSION", "C_Σ = Σ · R(Φ, Ω, Ω², ΦΩ², Γ, Π, Ψ, Θ, Ρ)", 8, "§5.1.1", "SIGMA_SOURCE", "Expanded in-body ground-function form; Appendix B gives C_Σ=Σ·R."),
    ("SIGMA", "GROUND_THRESHOLD", "GROUND_THRESHOLD", "R ≥ 3 ⇔ Σ > Σ_critical", 9, "§5.3.2", "SIGMA_SOURCE", "Threshold is stated without an operational definition of Σ_critical."),
    ("SIGMA", "FIELD_EQUATION", "MASTER_FIELD_EQUATION", "□(Σ) + Λ(Σ) = (8πG(Σ)/c⁴)·T(Ground)_μν·g^μν + γ·R(Φ, Ω, Ω², ΦΩ², Γ, Π, Ψ, Θ, Ρ) + η·P̂(Σ)", 9, "§6.1.1", "SIGMA_SOURCE", "Operator, tensor contraction, metric conventions, action and dimensions are unspecified."),
    ("SIGMA", "SOURCE_TENSOR", "FIELD_SOURCE_TENSOR", "T(Ground)_μν = (ħ/c) · (δR/δg^μν)", 10, "§6.1.2", "SIGMA_SOURCE", "No action or variational conventions are supplied; R denotes the ground function here."),
    ("SIGMA", "COUPLING", "GROUND_COUPLING", "η(Σ) = η₀ · (1 + Σ/Σ₀)", 10, "§6.1.3", "SIGMA_SOURCE", "Source-stated coupling relation; units and normalization are unspecified."),
    ("SIGMA", "INFORMATION_FEEDBACK", "INFORMATION_DYNAMICS", "dI/dt = Ω · (I_max - I) · Σ", 11, "§7.1.3", "SIGMA_SOURCE", "Source-stated information evolution."),
    ("SIGMA", "MEMORY_INTEGRAL", "MEMORY_DEFINITION", "Ω² = ∫ Σ(τ) · dτ", 11, "§7.2.1", "SIGMA_SOURCE", "Integration bounds and measure are unspecified."),
    ("SIGMA", "MEMORY_FEEDBACK", "MEMORY_DYNAMICS", "dΩ²/dt = Φ · Ω · Σ", 11, "§7.2.3", "SIGMA_SOURCE", "Layer-specific memory relation; relationship to general Ω² laws is unspecified."),
    ("SIGMA", "INFORMATION_CONSCIOUSNESS", "CONSCIOUSNESS_EXPRESSION", "C_Σ = I · Σ", 12, "§7.3.1", "SIGMA_SOURCE", "Distinct from C_Σ=Σ·R(…); no equivalence is supplied."),
    ("SIGMA", "CONSCIOUSNESS_FEEDBACK", "CONSCIOUSNESS_DYNAMICS", "dC_Σ/dt = η · C_Σ · (1 - C_Σ/C_max) · Σ", 12, "§7.3.2", "SIGMA_SOURCE", "Source-stated feedback equation."),
    ("SIGMA", "SELF_AWARENESS_CONDITION", "SELF_AWARENESS_THRESHOLD", "C_Σ > C_Σ_critical ⇔ Self-Awareness", 12, "§7.3.3", "SIGMA_SOURCE", "Qualitative right-hand side; no operational criterion for self-awareness is provided."),
    ("SIGMA", "INITIAL_SINGULARITY", "INITIAL_CONDITION", "Σ(t=0) = 0, R(t=0) = ∞", 12, "§8.1.2", "SIGMA_SOURCE", "Singular initial condition; no limiting prescription is provided."),
    ("SIGMA", "CYCLE", "GROUND_CYCLE", "Σ_cycle(n) = Σ_cycle(n-1) · (1 + ε·R)", 13, "§8.3.1", "SIGMA_SOURCE", "Discrete cycle index and R evaluation point are not defined."),
    ("SIGMA", "LIFE_MEMORY", "LIFE_MEMORY_DYNAMICS", "dΩ²_life/dt = Φ_life · Ω_life · Σ", 13, "§9.1.3", "SIGMA_SOURCE", "Layer-specific life relation; relation to general memory dynamics is unspecified."),
    ("SIGMA", "CULTURE", "COLLECTIVE_GROUND", "Σ_culture = Σ Σ_individual · R_individual", 14, "§9.3.1", "SIGMA_SOURCE", "Summation population and weighting/normalization are not specified; Σ is overloaded as field and sum."),
    ("SIGMA", "AMPLIFICATION", "GROUND_AMPLIFICATION", "Σ_amp = Σ · (1 + γ·R)", 14, "§10.1.1", "SIGMA_SOURCE", "Source-stated amplification expression; operational meaning of amplifier is absent."),
    ("SIGMA", "COMMUNICATION_INFORMATION", "INFORMATION_IDENTITY", "I_ground = Σ", 15, "§11.1.1", "SIGMA_SOURCE", "Source-stated identity between information and essence."),
    ("SIGMA", "REALITY_ONTOLOGY", "ONTOLOGICAL_IDENTITY", "Reality = Ground", 16, "§12.1.1", "SIGMA_SOURCE", "Philosophical identity statement, not an operational quantitative law."),
    ("SIGMA", "KNOWLEDGE", "EPISTEMIC_IDENTITY", "Knowledge = Connection to the ground", 16, "§12.1.2", "SIGMA_SOURCE", "Philosophical identity statement."),
    ("SIGMA", "ETHICS", "ETHICAL_DEFINITION", "Good = Ground amplification; Evil = Ground disconnection", 17, "§12.1.3", "SIGMA_SOURCE", "Normative definitions, not empirically calibrated quantities."),
    ("SIGMA", "IDENTITY", "IDENTITY_DEFINITION", "Identity = Ground pattern in the field", 17, "§12.2.1", "SIGMA_SOURCE", "Conceptual identity statement."),
    ("SIGMA", "PURPOSE", "PURPOSE_DEFINITION", "Purpose = The drive to connect to the ground", 17, "§12.3.1", "SIGMA_SOURCE", "Conceptual definition."),
    ("SIGMA", "EXISTENCE_PURPOSE", "TELEOLOGY", "Existence exists to be grounded", 17, "§12.3.2", "SIGMA_SOURCE", "Teleological statement."),
    ("SIGMA", "ULTIMATE_PURPOSE", "ULTIMATE_TELEOLOGY", "Infinite ground = Perfect groundedness in the field", 17, "§12.3.3", "SIGMA_SOURCE", "Philosophical limiting statement."),
    ("SIGMA", "GRAVITY_VARIATION_PREDICTION", "GRAVITY_PREDICTION", "ΔG/G ≈ 10⁻¹⁰ · Σ", 19, "§14.2.1", "SIGMA_SOURCE", "Source prediction; no calibration protocol or empirical validation established here."),
    ("SIGMA", "GRAVITY_WAVE_SIGNATURE", "GRAVITATIONAL_WAVE_PREDICTION", "h_μν(Σ) = h_μν⁰ · (1 + Σ/Σ₀)", 19, "§14.2.2", "SIGMA_SOURCE", "Source prediction; detector observable and parameter calibration unspecified."),
    ("SIGMA", "LENSING_PREDICTION", "LENSING_PREDICTION", "θ_lens(Σ) = θ_lens⁰ · (1 + Σ/Σ₀)", 19, "§14.2.3", "SIGMA_SOURCE", "Source prediction; no empirical validation implied."),
    ("SIGMA", "MEDITATION", "CONSCIOUSNESS_EFFECT", "ΔΣ_med = η·C_Σ·Δt", 19, "§14.3.1", "SIGMA_SOURCE", "Source-stated meditation relation; C_Σ and the measurement protocol are not specified."),
    ("SIGMA", "HEALING", "HEALING_EFFECT", "ΔΣ_heal = γ·C_Σ·t_heal", 20, "§14.3.2", "SIGMA_SOURCE", "Source-stated healing relation; not clinical evidence."),
    ("SIGMA", "CREATIVITY", "CREATIVITY_EFFECT", "ΔΣ_creat = δ·C_Σ·t_creat", 20, "§14.3.3", "SIGMA_SOURCE", "Source-stated creativity relation; operational measures are unspecified."),
    ("SIGMA", "WHOLE_REALITY", "REALITY_SYNTHESIS", "Reality = Σ → Φ ⟷ Ω ⟷ Ω² ⟷ ΦΩ² ⟷ Γ ⟷ Π ⟷ Ψ ⟷ Θ ⟷ Ρ → Σ", 20, "§15.1.3", "SIGMA_SOURCE", "Source's synthesis cycle; relation between directed ground arrows and mutual co-definition arrows is not formalized."),
    ("SIGMA", "QUANTUM_STATE", "GROUND_SUPERPOSITION", "|ψ⟩ = Σ c_i |ground_i⟩", 24, "Extended §3.1.1", "SIGMA_SOURCE", "Hilbert space, basis, normalization and measurement map are unspecified."),
    ("SIGMA", "COLLAPSE_THRESHOLD", "QUANTUM_COLLAPSE_CONDITION", "Collapse ⇔ Σ = actualized", 25, "Extended §3.2.1", "SIGMA_SOURCE", "'Actualized' is not defined as a mathematical state or criterion."),
)
