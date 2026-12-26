"""In-body and extended-chapter source transcriptions from the Ρ PDF.

Appendix B duplicates are intentionally excluded. Expanded formulas, relations
not represented in Appendix B, and the extended quantum-state expression are
recorded with exact physical PDF page locators. Conceptual and predictive
claims are not treated as validated physical laws.
"""
RHO_SOURCE_ROWS = (
    ("RHO", "CURVATURE", "CURVATURE_RELATION", "R_μν = α · ∇_μ∇_ν(Ρ)", 7, "§4.1.1", "RHO_GRAVITY", "Metric, covariant derivative and tensor conventions are unspecified."),
    ("RHO", "CONSCIOUSNESS_FIELD", "CONSCIOUSNESS_EXPRESSION", "C_Ρ = Ρ · R(Φ, Ω, Ω², ΦΩ², Γ, Π, Ψ, Θ)", 8, "§5.1.1", "Expanded in-body relational function; Appendix B abbreviates C_Ρ=Ρ·R.", "undefined"),
    ("RHO", "REFLECTIVE_THRESHOLD", "CONSCIOUSNESS_THRESHOLD", "R ≥ 3 ⇔ Ρ > Ρ_critical", 9, "§5.3.2", "Source threshold; relation to R=log₂(Ρ_local/Ρ_background) and Ρ_critical is not operationalized.", "undefined"),
    ("RHO", "FIELD_EQUATION", "MASTER_FIELD_EQUATION", "□(Ρ) + Λ(Ρ) = (8πG(Ρ)/c⁴)·T(Rel)_μν·g^μν + γ·R(Φ, Ω, Ω², ΦΩ², Γ, Π, Ψ, Θ) + η·P̂(Ρ)", 10, "§6.1.1", "Operator, tensor contraction, metric conventions, action and dimensions are unspecified.", "undefined"),
    ("RHO", "SOURCE_TENSOR", "FIELD_SOURCE_TENSOR", "T(Rel)_μν = (ħ/c) · (δR/δg^μν)", 10, "§6.1.2", "No action or variational conventions are supplied.", "undefined"),
    ("RHO", "COUPLING", "RELATIONAL_COUPLING", "η(Ρ) = η₀ · (1 + Ρ/Ρ₀)", 10, "§6.1.3", "Source-stated coupling relation.", "undefined"),
    ("RHO", "ENTROPY", "ENTROPY_RELATION", "S = -k_B · R · ln(R)", 11, "§7.1.2", "Requires positive dimensionless R; R is overloaded as relational function and recursive depth elsewhere.", "undefined"),
    ("RHO", "INFORMATION_GROWTH", "INFORMATION_DYNAMICS", "dI/dt = Ω · (I_max - I) · R", 11, "§7.1.3", "Source-stated information evolution; R denotes relational function.", "undefined"),
    ("RHO", "MEMORY_INTEGRAL", "MEMORY_DEFINITION", "Ω² = ∫ R(τ) · dτ", 11, "§7.2.1", "Integration bounds, measure and distinction of R as function vs depth are unspecified.", "undefined"),
    ("RHO", "MEMORY_FEEDBACK", "MEMORY_DYNAMICS", "dΩ²/dt = Φ · Ω · R", 11, "§7.2.3", "Distinct Ρ-layer memory relation; relationship to general Ω² source law is unspecified.", "undefined"),
    ("RHO", "INFORMATION_CONSCIOUSNESS", "CONSCIOUSNESS_EXPRESSION", "C_Ρ = I · R", 12, "§7.3.1", "Distinct from §5.1.1 C_Ρ=Ρ·R(…); no equivalence is supplied.", "undefined"),
    ("RHO", "CONSCIOUSNESS_GROWTH", "CONSCIOUSNESS_DYNAMICS", "dC_Ρ/dt = η · C_Ρ · (1 - C_Ρ/C_max) · R", 12, "§7.3.2", "Source-stated feedback equation.", "undefined"),
    ("RHO", "SELF_AWARENESS_CONDITION", "SELF_AWARENESS_THRESHOLD", "C_Ρ > C_Ρ_critical ⇔ Self-Awareness", 12, "§7.3.3", "Qualitative right-hand side; no operational criterion for self-awareness is provided.", "undefined"),
    ("RHO", "INITIAL_SINGULARITY", "INITIAL_CONDITION", "Ρ(t=0) = 0, R(t=0) = ∞", 12, "§8.1.2", "Singular initial condition; no limiting prescription is provided.", "undefined"),
    ("RHO", "CYCLE", "RELATIONAL_CYCLE", "Ρ_cycle(n) = Ρ_cycle(n-1) · (1 + ε·R)", 13, "§8.3.1", "Discrete cycle index and R evaluation point are not defined.", "undefined"),
    ("RHO", "LIFE_MEMORY", "LIFE_MEMORY_DYNAMICS", "dΩ²_life/dt = Φ_life · Ω_life · R", 13, "§9.1.3", "Layer-specific life relation; relation to general memory dynamics is unspecified.", "undefined"),
    ("RHO", "CULTURE", "COLLECTIVE_RELATIONS", "Ρ_culture = Σ Ρ_individual · R_individual", 14, "§9.3.1", "Summation population and weighting/normalization are not specified.", "undefined"),
    ("RHO", "AMPLIFICATION", "RELATIONAL_AMPLIFICATION", "Ρ_amp = Ρ · (1 + γ·R)", 14, "§10.1.1", "Source-stated amplification expression; operational meaning of amplifier is absent.", "undefined"),
    ("RHO", "COMMUNICATION_INFORMATION", "INFORMATION_IDENTITY", "I_rel = R", 15, "§11.1.1", "Source-stated identity; R denotes relational function in this section.", "undefined"),
    ("RHO", "REALITY_ONTOLOGY", "ONTOLOGICAL_IDENTITY", "Reality = Relations", 16, "§12.1.1", "Philosophical identity statement, not an operational quantitative law.", "undefined"),
    ("RHO", "KNOWLEDGE", "EPISTEMIC_IDENTITY", "Knowledge = Relations with the field", 16, "§12.1.2", "Philosophical identity statement.", "undefined"),
    ("RHO", "ETHICS", "ETHICAL_DEFINITION", "Good = Relational amplification; Evil = Relational cancellation", 17, "§12.1.3", "Normative definitions, not empirically calibrated quantities.", "undefined"),
    ("RHO", "IDENTITY", "IDENTITY_DEFINITION", "Identity = Relational pattern in the field", 17, "§12.2.1", "Conceptual identity statement.", "undefined"),
    ("RHO", "PURPOSE", "PURPOSE_DEFINITION", "Purpose = The drive to relate", 17, "§12.3.1", "Conceptual definition.", "undefined"),
    ("RHO", "EXISTENCE_PURPOSE", "TELEOLOGY", "Existence exists to relate", 17, "§12.3.2", "Teleological statement.", "undefined"),
    ("RHO", "ULTIMATE_PURPOSE", "ULTIMATE_TELEOLOGY", "Infinite relations = Perfect relationality with the field", 17, "§12.3.3", "Philosophical limiting statement.", "undefined"),
    ("RHO", "GRAVITY_VARIATION_PREDICTION", "GRAVITY_PREDICTION", "ΔG/G ≈ 10⁻¹⁰ · Ρ", 19, "§14.2.1", "Source prediction; no calibration protocol or empirical validation established here.", "undefined"),
    ("RHO", "GRAVITY_WAVE_SIGNATURE", "GRAVITATIONAL_WAVE_PREDICTION", "h_μν(Ρ) = h_μν⁰ · (1 + Ρ/Ρ₀)", 19, "§14.2.2", "Source prediction; detector observable and parameter calibration unspecified.", "undefined"),
    ("RHO", "LENSING_PREDICTION", "LENSING_PREDICTION", "θ_lens(Ρ) = θ_lens⁰ · (1 + Ρ/Ρ₀)", 19, "§14.2.3", "Source prediction; no empirical validation implied.", "undefined"),
    ("RHO", "MEDITATION", "CONSCIOUSNESS_EFFECT", "ΔΡ_med = η·C_Ρ·Δt", 19, "§14.3.1", "Source-stated meditation relation; C_Ρ and measurement protocol are undefined.", "undefined"),
    ("RHO", "HEALING", "HEALING_EFFECT", "ΔΡ_heal = γ·C_Ρ·t_heal", 19, "§14.3.2", "Source-stated healing relation; not clinical evidence.", "undefined"),
    ("RHO", "CREATIVITY", "CREATIVITY_EFFECT", "ΔΡ_creat = δ·C_Ρ·t_creat", 20, "§14.3.3", "Source-stated creativity relation; operational measures are unspecified.", "undefined"),
    ("RHO", "QUANTUM_STATE", "RELATIONAL_SUPERPOSITION", "|ψ⟩ = Σ c_i |rel_i⟩", 24, "Extended §3.1.1", "New formal expression in extended chapter; normalization and basis orthogonality are unspecified.", "undefined"),
)
