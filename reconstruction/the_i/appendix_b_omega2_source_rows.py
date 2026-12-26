"""In-body equation transcriptions from the Ω² memory source PDF.

Appendix B and Appendix A formulas already represented in the unified registry
are not duplicated here. This module records additional expressions from the
main text, with literal source locators and no implied empirical validation.
"""
OMEGA2_SOURCE_ROWS = (
    ("OMEGA2", "REALITY_SYNTHESIS", "UNIFIED_REALITY_EXPRESSION", "Reality = Φ · Ω · Ω²", 2, "§0.2.1", "OMEGA2_UNIFIED_REALITY", "Repeated in §32.3 p.45; retained as one Ω² source record."),
    ("OMEGA2", "BOOTSTRAP", "BOOTSTRAP_CONDITION", "S₀ = E⁻¹(S*)", 1, "Opening / Bootstrap condition", "OMEGA2_BOOTSTRAP", "Repeated in §8.1 p.15; the same expression is also present in the Φ source, retained here as Ω² source provenance."),
    ("OMEGA2", "TIME_ARROW", "TIME_DIRECTION_CONDITION", "dΩ²/dt > 0 ⇔ dS/dt > 0", 7, "§3.2.1", "OMEGA2_TIME_ARROW", "Source-stated equivalence; no derivation or operational definition of S is supplied here."),
    ("OMEGA2", "SUBSTRATE_LIMIT", "ASYMPTOTIC_BOUNDARY", "Φ → 1; Ω → ∞; Ω² → Ω²_max", 8, "§3.4.1–3.4.2", "OMEGA2_SUBSTRATE_LIMIT", "The prose describes Ω² approaching a finite maximum; the limit is transcribed as a combined boundary statement."),
    ("OMEGA2", "MEASUREMENT_COLLAPSE", "QUANTUM_MEASUREMENT_CONDITION", "|ψ⟩ → |ψ_collapsed⟩ ⇔ Ω²_recorded > Ω²_critical", 8, "§4.2.1", "OMEGA2_QUANTUM_MEASUREMENT", "Source-stated collapse criterion; not an experimentally established modification of quantum mechanics."),
    ("OMEGA2", "RICCI_CURVATURE", "CURVATURE_RELATION", "R_μν = α · ∇_μ∇_νΩ²", 10, "§5.2.1", "OMEGA2_GRAVITY", "Source-stated proportionality; tensor conventions and dimensional coefficient are unspecified."),
    ("OMEGA2", "BLACK_HOLE_INFORMATION", "INFORMATION_DECAY", "I_emitted(t) = I_fallen · exp(-t/τ_memory)", 12, "§6.2.1", "OMEGA2_BLACK_HOLE_INFORMATION", "The source describes gradual release through Hawking radiation; the operational meaning of I_emitted and the time origin are unspecified."),
    ("OMEGA2", "CYCLE_MEMORY", "CYCLE_RECURRENCE", "Ω²_cycle(n) = Ω²_cycle(n-1) · (1 + ε)", 17, "§9.2.1", "OMEGA2_CYCLE_MEMORY", "The source states that each cycle adds memory; parameter domain and cycle indexing convention are unspecified."),
    ("OMEGA2", "LIFE_ACCUMULATION", "FIELD_DYNAMICS", "dΩ²_life/dt = Φ_life · Ω_life", 18, "§10.2.1", "OMEGA2_LIFE_MEMORY", "Distinct from the general memory ODE dΩ²/dt = Φ·Ω − λ·Ω²; the source gives no regime relation."),
    ("OMEGA2", "CIVILIZATION_COLLAPSE", "THRESHOLD_CONDITION", "collapse ⇔ Ω²_civilization > Φ_civilization · Ω_civilization · τ_critical", 20, "§11.2.1", "OMEGA2_CIVILIZATION", "Source-stated threshold; variables and critical-time calibration are not operationally defined."),
    ("OMEGA2", "OMEGA_EVOLUTION", "PROCESS_DYNAMICS", "dΩ/dt = α·Ω·(Ω_max - Ω) - β·Ω·(Φ - Φ_crit)² + γ·Ω²·(1 - Ω/Ω_max)", 24, "§14.1.1", "OMEGA2_PROCESS_FEEDBACK", "The final γ·Ω² term couples the memory field into Ω dynamics; parameter units and admissible domain are unspecified."),
    ("OMEGA2", "MEMORY_HORIZON", "COSMOLOGICAL_SCALE", "L_memory ≈ 10²⁸ m", 28, "§17.1.1", "OMEGA2_COSMOLOGY", "Source-stated characteristic scale, not a measured value established by this transcription."),
    ("OMEGA2", "POWER_SPECTRUM_ECHO", "COSMOLOGICAL_PERTURBATION", "P(k) = P_ΛCDM(k) + δP(k) · cos(k·L_memory)", 28, "§17.2.1", "OMEGA2_COSMOLOGY", "Source-stated observational prediction; units and functional form of δP(k) are not specified."),
    ("OMEGA2", "BELL_CORRELATION", "QUANTUM_CORRELATION_PREDICTION", "S_Bell(Ω²) = S_Bell⁰ · (1 + κ·Ω²)", 29, "§18.1.1", "OMEGA2_QUANTUM_CORRELATION", "Source-stated prediction; the Bell parameter convention and Ω² measurement protocol are unspecified."),
    ("OMEGA2", "GRAVITATIONAL_WAVE_SPEED", "WAVE_PROPAGATION", "v_gw(Ω²) = c · (1 - μ·Ω²)", 30, "§19.1.1", "OMEGA2_GRAVITY_WAVES", "Source-stated variable-speed prediction; μ units and compatibility with observational constraints are not evaluated."),
    ("OMEGA2", "FINE_STRUCTURE_DRIFT", "CONSTANT_VARIATION", "δα/α = -ν · ΔΩ²", 31, "§20.1.1", "OMEGA2_CONSTANTS", "Source-stated drift relation; ν units, baseline interval, and measurement protocol are unspecified."),
    ("OMEGA2", "MEDITATION_MEMORY", "MEMORY_GROWTH_PREDICTION", "ΔΩ²_meditation ∝ R · Δt", 33, "§21.1.1", "OMEGA2_CONSCIOUSNESS", "Source-stated prediction; R and local Ω² measurement procedures are not operationally defined."),
)
