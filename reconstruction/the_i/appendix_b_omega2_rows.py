"""Supplemental Appendix B items 4, 5, and 8–10 for the Ω² source PDF.

Expressions are literal PDF text transcriptions. Tuple schema matches
equation_registry._ROWS; no algebraic normalization or physical validation.
"""
OMEGA2_APPENDIX_ROWS = (
    ("OMEGA2", "EXTENDED_MASTER", "EXTENDED_FIELD_EQUATION", "□Φ + Λ(Φ,Ω) = (8πG(Φ,Ω,Ω²)/c⁴)·T(C,Ω,Ω²)_μν·g^μν + γ(Ω)·C(Φ) + η(Ω,Ω²)·P̂ (Φ)", 47, "Appendix B / 4", "OMEGA2_EXTENDED_MASTER", "Literal transcription; formula also appears in Chapter 13.1.1 on p.22."),
    ("OMEGA2", "GRAVITY_MODIFICATION", "GRAVITY_MODIFICATION", "G(Φ,Ω,Ω²) = G₀·f(Φ/Φ₀)·g(Ω/Ω₀)·h(Ω²/Ω²₀); h = 1/(1+ε·Ω²/Ω²₀)", 48, "Appendix B / 5", "OMEGA2_GRAVITY", "The semicolon-separated auxiliary definition is preserved as printed."),
    ("OMEGA2", "DARK_ENERGY", "DARK_ENERGY_EXPRESSION", "Λ(Ω²) = Λ₀·exp(−ξ·Ω²)", 48, "Appendix B / 8", "OMEGA2_DARK_ENERGY", ""),
    ("OMEGA2", "DARK_MATTER", "DARK_MATTER_EXPRESSION", "ρ_DM(x) = ρ₀·Ω²(x)·(1−exp(−Ω²(x)/Ω²_crit))", 48, "Appendix B / 9", "OMEGA2_DARK_MATTER", ""),
    ("OMEGA2", "EXPANSION", "EXPANSION_EXPRESSION", "(ȧ/a) = H₀·√(Ω/Ω₀ + (1−Ω/Ω₀)·(a₀/a)³ + (Ω²/Ω²₀)·(a₀/a)⁴)", 48, "Appendix B / 10", "OMEGA2_EXPANSION", ""),
)
