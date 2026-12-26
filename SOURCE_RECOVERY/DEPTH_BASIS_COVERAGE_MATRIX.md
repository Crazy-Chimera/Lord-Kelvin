# Recursive-depth basis coverage — source expansion audit

**Date:** 2026-12-26  
**Purpose:** distinguish the depth bases explicitly reported in the historical THE I v0.3.7 chat from additional log-ratio definitions found in the layer PDFs.

## 1. Historical v0.3.7 profile scope

The available v0.3.7 chat snapshot explicitly reports three independent layer-derived bases:
- Θ: \`R = log₂(Θ_local / Θ_background)\`;
- Ρ: \`R = log₂(Ρ_local / Ρ_background)\`;
- Σ: \`R = log₂(Σ_local / Σ_background)\`.

It separately states that externally supplied R is the only depth input for the original THE I objective. The reported module exposes \`DepthStateEvidence\`, \`BasisDepthResult\`, \`RecursiveDepthProfile\`, \`build_recursive_depth_profile()\`, and \`objective_depth()\`.

The included clean-room reconstruction deliberately implements this chat-recorded subset (EXTERNAL + THETA + RHO + SIGMA). It does not claim that this is the complete set of depth formulas across all layer documents.

## 2. Ω has a separate recursive-depth function and growth law

The Ω PDF defines generic recursive depth as a function of Ω:

- `R(Ω) = R₀ + α·ln(1 + Ω/Ω₀)`;
- `dR/dt = α·Ω·(R_max − R)`.

It also defines Ω itself using relative changes in Φ and R. This is an Ω-controlled recursive-depth model, not another local/background log-ratio basis. Its coupled dynamics and parameters require their own contract and must not be conflated with THE I's externally supplied objective R.

## 3. Additional layer-PDF log-ratio definitions found

A broader search of the layer PDFs identified five more field-specific depth formulas:

| Candidate basis | Source formula | Source context | In reported v0.3.7 chat profile? |
|---|---|---|---|
| Ω² | \`R = log₂(Ω²_local / Ω²_background)\` | Ω², Chapters 7.2.1 / 16.1.1 / Appendix B | No |
| ΦΩ² | \`R = log₂(ΦΩ²_local / ΦΩ²_background)\` | ΦΩ², §5.1.3 | No |
| Γ | \`R = log₂(Γ_local / Γ_background)\` | Γ, §5.1.3 | No |
| Π | \`R = log₂(Π_local / Π_background)\` | Π, §5.1.3 | No |
| Ψ | \`R = log₂(Ψ_local / Ψ_background)\` | Ψ, §5.1.3 | No |

Together with Θ, Ρ, and Σ, the inspected source set contains **nine distinct layer-specific log-ratio depth definitions**. The earlier five-candidate list omitted ΙΩΤΑ, whose PDF defines `R = log₂(ΙΩΤΑ_local / ΙΩΤΑ_background)` on physical p.18. The six additional local/background candidates beyond the three bases named in the historical v0.3.7 chat are Ω², ΦΩ², Γ, Π, Ψ, and ΙΩΤΑ. Including the separate Ω-controlled recursive-depth function/ODE, ten layer-local R contexts are documented, plus Φ's conceptual nested-self-model depth description.

## 4. Ω² has an additional recursive-memory construct

The Ω² source also states:

\`R_total = R + R_memory\`

and describes \`R_memory\` as the depth of self-reflection / memory of past recursive states. Its operational definition, units, relation to the Ω² local/background log-ratio, and relationship to THE I's external R are not specified in the recovered v0.3.7 chat report.

## 5. Decision — do not silently expand v0.3.7

The six additional formulas are **SOURCE-DISCOVERED CANDIDATES**, not evidence that the historical v0.3.7 implementation included them.

Do not add these five bases to the v0.3.7 reconstruction without a versioned design decision. Doing so would change the historical profile contract and could affect completeness, path minima, data requirements, and future aggregation.

A future extended profile should likely use explicit typed identifiers for log-ratio bases:
- \`OMEGA2\`
- \`PHI_OMEGA2\`
- \`GAMMA\`
- \`PI\`
- \`PSI\`
- \`THETA\`
- \`RHO\`
- \`SIGMA\`

All remain separate evidence streams. Their shared log-ratio shape does not establish semantic equivalence, independence, calibration, or permission to average them.

## 6. Common mathematical domain

Each log-ratio requires both local and background values to be finite and strictly positive. A ratio below one legitimately produces a negative logarithm; that result must not be clamped. Whether a negative value can feed a particular objective is a separate admissibility rule. The original THE I objective's reported \`D > 0\` requirement remains tied only to the external R basis.

## 7. Open source question

Why does the reported v0.3.7 profile include Θ, Ρ, and Σ but omit Ω², ΦΩ², Γ, Π, and Ψ even though their PDFs state similar depth formulas? The available chat snapshots do not answer this. Preserve the discrepancy as an explicit source gap until the original standalone THE I prompt or v0.3.7 archive is recovered.


## v0.3.77 correction — ΙΩΤΑ depth coverage

A reconciliation with `THE_I_ELEVEN_LAYER_DEPTH_MAP_2026-12-26.md` and `source_occurrence_locator_catalog_v0.3.38.json` found that the earlier count omitted ΙΩΤΑ's local/background log-ratio on physical p.18. The corrected count is nine log-ratio definitions (Ω², ΦΩ², Γ, Π, Ψ, Θ, Ρ, Σ, ΙΩΤΑ), six additional candidates beyond the three Θ/Ρ/Σ bases named by the historical v0.3.7 chat. This does not expand v0.3.7's historical runtime scope.
