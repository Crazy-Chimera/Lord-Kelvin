# THE I v0.3.17 — Φ in-body equation source recovery

Date: 2026-12-26  
Baseline: v0.3.16 (144 records)  
Scope: ten additional equation-like source statements transcribed from the body of the primary Φ PDF.

## 1. Result

The unified source equation registry now contains **154 records**. This increment adds ten in-body Φ statements from the first primary layer document. The existing three Φ records (field definition, elegance relation, and master field equation) remain unchanged.

## 2. Added records

| ID | PDF page | Section | Source expression |
|---|---:|---|---|
| PHI.ACTION | 17 | §5.1 | Action functional S[Φ] |
| PHI.STATIONARY_ACTION | 18 | §5.2 | δS[Φ] / δΦ = 0 |
| PHI.EXTENDED_UNCERTAINTY | 18 | §5.3 | Δx · Δp ≥ ħ/2 + β · C(x, p) |
| PHI.ENTROPY_COMPLEXITY | 19 | §5.4 | ΔS ≥ k_B · ΔC |
| PHI.MASS | 21 | §6.3 | m = (ħ/c²) · ⟨dC/dt⟩ |
| PHI.DISTANCE | 22 | §7.2 | d = ℓ_P / I |
| PHI.SUBJECTIVE_TIME | 24 | §7.4 | τ = 1 / (dC/dt) |
| PHI.INFORMATION_FORCE | 25 | §8.1 | F_info = -γ · ∇C(x) |
| PHI.BOOTSTRAP | 31 | §9.4 | S₀ = E⁻¹(S*) |
| PHI.SUBSTRATE_BOUNDARY | 31 | §10.1 | K = 1; C = 0 |

The entropy-complexity expression is repeated on p.47; the registry uses p.19 as the first located occurrence and records the repetition in the row note.

## 3. Source and interpretation boundaries

These are literal source statements, not independently derived or empirically validated laws. In particular:

- The extended uncertainty expression is not presented as an experimentally established replacement for the Heisenberg uncertainty relation.
- The entropy-complexity inequality does not specify the operational definition or units of C.
- The distance relation does not specify calibration or the full operational domain of I.
- The subjective-time expression is singular at dC/dt = 0; no regularization is supplied by the source.
- The bootstrap expression uses an inverse Compute operator without specifying its domain or existence conditions.
- The paired K=1 and C=0 conditions are recorded together as the source's Substrate* boundary definition.

No source equation was normalized, algebraically repaired, or combined with another equation. Existing namespace and source-conflict cautions remain in force.

## 4. Updated catalogue counts

| Layer | Records |
|---|---:|
| Φ — Structure | 13 |
| Ω — Process | 3 |
| Ω² — Memory | 10 |
| ΦΩ² | 16 |
| Γ | 16 |
| Π | 16 |
| Ψ | 16 |
| Θ | 16 |
| Ρ | 16 |
| Σ | 16 |
| ΙΩΤΑ | 16 |
| **Total** | **154** |

## 5. Validation status

- Ten rows were added in a dedicated source module and integrated into the registry.
- Test source now asserts 154 total rows and checks all ten new IDs, page locators, and section locators.
- The test suite was **not executed** in this increment. Full repository tests and CI were not run.
- This is not exhaustive transcription of all mathematical content in Φ; narrative statements, repeated expressions, and potentially formula-bearing passages remain subject to a further page-by-page audit.

## 6. Implementation boundary

No THE I objective, runtime behavior, public API, numerical aggregation, or historical v0.3.7 compatibility claim changed.
