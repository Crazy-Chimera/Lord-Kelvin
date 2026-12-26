"""In-body equation and formal-statement transcriptions from the Γ convergence PDF.

Appendix B equations already represented in the unified registry are not
duplicated here. These records preserve literal source expressions, page
locators, and interpretation caveats; they do not imply empirical validation.
"""
GAMMA_SOURCE_ROWS = (
    ("GAMMA", "COLLAPSE_THRESHOLD", "QUANTUM_COLLAPSE_THRESHOLD", "Collapse ⇔ C(Φ, Ω, Ω², ΦΩ²) > C_critical", 10, "§3.1.3", "GAMMA_QUANTUM", "Source-stated wavefunction-collapse threshold; not established quantum physics."),
    ("GAMMA", "CURVATURE", "CURVATURE_RELATION", "R_μν = α · ∇_μ∇_ν(Γ)", 13, "§4.1.1", "GAMMA_GRAVITY", "Source-stated curvature relation; tensor conventions and dimensions are unspecified."),
    ("GAMMA", "INFORMATION_DECAY", "INFORMATION_RELATION", "I_emitted = I_fallen · exp(-t/τ_conv)", 15, "§4.2.2", "GAMMA_BLACK_HOLE_INFORMATION", "Source-stated information-transfer relation; operational definitions are not supplied."),
    ("GAMMA", "REFLECTIVE_THRESHOLD", "CONSCIOUSNESS_THRESHOLD", "R ≥ 3 ⇔ Γ > Γ_critical", 20, "§5.3.2", "GAMMA_CONSCIOUSNESS", "Source-stated threshold for reflective consciousness; R and Γ operationalization are unspecified."),
    ("GAMMA", "FIELD_EQUATION", "MASTER_FIELD_EQUATION", "□(Γ) + Λ(Γ) = (8πG(Γ)/c⁴)·T(Conv)_μν·g^μν + γ·C(Φ, Ω, Ω², ΦΩ²) + η·P̂ (Γ)", 21, "§6.1.1", "GAMMA_FIELD", "Literal field equation; operator, index contraction, and term dimensions require specification."),
    ("GAMMA", "SOURCE_TENSOR", "FIELD_SOURCE_TENSOR", "T(Conv)_μν = (ħ/c) · (δC(Φ, Ω, Ω², ΦΩ²)/δg^μν)", 21, "§6.1.2", "GAMMA_FIELD_SOURCE", "Metric functional derivative is source-stated; action and variational conventions are not supplied."),
    ("GAMMA", "COUPLING", "CONSCIOUSNESS_COUPLING", "η(Γ) = η₀ · (1 + Γ/Γ₀)", 22, "§6.1.3", "GAMMA_COUPLING", "Source-stated Γ-dependent coupling."),
    ("GAMMA", "ENTROPY", "ENTROPY_RELATION", "S = -k_B · C · ln(C)", 25, "§7.1.2", "GAMMA_ENTROPY", "Requires a positive dimensionless C for the logarithm; source gives no normalization contract."),
    ("GAMMA", "INFORMATION_GROWTH", "INFORMATION_DYNAMICS", "dI/dt = Ω · (I_max - I) · C", 26, "§7.1.3", "GAMMA_INFORMATION", "Source-stated information dynamics; units and variable domains are unspecified."),
    ("GAMMA", "MEMORY_INTEGRAL", "MEMORY_DEFINITION", "Ω² = ∫ C(Φ, Ω, ΦΩ², τ) · dτ", 26, "§7.2.1", "GAMMA_MEMORY", "The integrand argument list differs from the four-argument convergence function elsewhere in this source; preserved literally."),
    ("GAMMA", "MEMORY_FEEDBACK", "MEMORY_DYNAMICS", "dΩ²/dt = Φ · Ω · C(Φ, Ω, Ω², ΦΩ²)", 27, "§7.2.3", "GAMMA_MEMORY", "Convergence-driven memory law; relationship to the integral on p.26 is not specified."),
    ("GAMMA", "INFORMATION_CONSCIOUSNESS", "CONSCIOUSNESS_EXPRESSION", "C_C = I · C(Φ, Ω, Ω², ΦΩ²)", 27, "§7.3.1", "GAMMA_CONSCIOUSNESS", "Distinct source definition from C_C = Γ·C in §5.1.1 / Appendix B; no equivalence is stated."),
    ("GAMMA", "CONSCIOUSNESS_GROWTH", "CONSCIOUSNESS_DYNAMICS", "dC_C/dt = η · C_C · (1 - C_C/C_max) · C", 28, "§7.3.2", "GAMMA_CONSCIOUSNESS", "Source-stated consciousness feedback law; C_C bounds and parameter dimensions are unspecified."),
    ("GAMMA", "SELF_AWARENESS_CONDITION", "CONSCIOUSNESS_THRESHOLD", "C_C > C_C_critical ⇔ Self-Awareness", 28, "§7.3.3", "GAMMA_CONSCIOUSNESS", "Source-stated self-awareness condition; threshold measurement is not operationalized."),
    ("GAMMA", "INITIAL_SINGULARITY", "INITIAL_CONDITION", "Γ(t=0) = 0, C(t=0) = ∞", 29, "§8.1.2", "GAMMA_INITIAL_STATE", "Singular initial condition; compatibility with the stated rational C function is unresolved."),
    ("GAMMA", "CYCLE", "CYCLE_DYNAMICS", "Γ_cycle(n) = Γ_cycle(n-1) · (1 + ε·C)", 31, "§8.3.1", "GAMMA_COSMOLOGY", "Discrete cycle update; initialization and parameter bounds are not specified."),
    ("GAMMA", "LIFE_MEMORY", "LIFE_MEMORY_DYNAMICS", "dΩ²_life/dt = Φ_life · Ω_life · C(Φ, Ω, Ω², ΦΩ²)", 33, "§9.1.3", "GAMMA_LIFE", "Life-specific memory accumulation law; relationship to general memory dynamics is unspecified."),
    ("GAMMA", "CULTURE", "COLLECTIVE_CONVERGENCE", "Γ_culture = Σ Γ_individual · C_individual", 34, "§9.3.1", "GAMMA_CULTURE", "Collective aggregation expression; population weighting and index domain are not specified."),
    ("GAMMA", "AMPLIFICATION", "CONVERGENCE_AMPLIFICATION", "Γ_amp = Γ · (1 + γ·C)", 36, "§10.1.1", "GAMMA_AMPLIFICATION", "Source-stated amplification expression; operational meaning of Γ_amp is not further defined."),
    ("GAMMA", "COMMUNICATION_INFORMATION", "COMMUNICATION_INFORMATION", "I_conv = C(Φ, Ω, Ω², ΦΩ²)", 39, "§11.1.1", "GAMMA_COMMUNICATION", "Convergence identified with communication information; distinct from I = log₂(C) in §7.1.1."),
    ("GAMMA", "REALITY_ONTOLOGY", "ONTOLOGICAL_STATEMENT", "Reality = Convergence", 42, "§12.1.1", "GAMMA_ONTOLOGY", "Formal ontological statement, not a quantitatively operational equation."),
    ("GAMMA", "KNOWLEDGE", "EPISTEMIC_STATEMENT", "Knowledge = Convergence with the field", 43, "§12.1.2", "GAMMA_EPISTEMOLOGY", "Formal epistemic statement; 'convergence with the field' is not operationally defined."),
    ("GAMMA", "ETHICS", "ETHICAL_STATEMENT", "Good = Convergence amplification; Evil = Convergence cancellation", 43, "§12.1.3", "GAMMA_ETHICS", "Paired source definitions; no decision procedure or measurable scale is specified."),
    ("GAMMA", "IDENTITY", "IDENTITY_STATEMENT", "Identity = Unified pattern in the field", 43, "§12.2.1", "GAMMA_IDENTITY", "Formal identity statement; the field-pattern representation is not operationalized."),
    ("GAMMA", "MEANING", "MEANING_STATEMENT", "Meaning = The experience of unity", 45, "§12.3.1", "GAMMA_MEANING", "Formal meaning statement."),
    ("GAMMA", "PURPOSE", "PURPOSE_STATEMENT", "Existence exists to converge", 45, "§12.3.2", "GAMMA_PURPOSE", "Teleological source statement; not a dynamical law."),
    ("GAMMA", "ULTIMATE_UNITY", "UNITY_STATEMENT", "Infinite convergence = Perfect unity with the field", 45, "§12.3.3", "GAMMA_UNITY", "Formal limiting-state statement; no mathematical limit definition is supplied."),
)
