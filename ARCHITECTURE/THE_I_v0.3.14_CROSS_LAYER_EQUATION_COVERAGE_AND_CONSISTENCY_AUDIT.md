# THE I v0.3.14 — Cross-layer equation coverage and consistency audit

Date: 2026-12-26  
Baseline: `main` at `3776d84ddbc9f0c9388d810e560750f610bf62c5`  
Scope: documentary audit of the eight later-layer Appendix B mathematical summaries against the v0.3.13 literal equation registry. This is not a physical or empirical validation.

## 1. Executive result

The v0.3.13 registry is a selected equation catalogue, not a complete transcription of the mathematical summaries. Direct inspection of the supplied PDFs confirms that the eight layer summaries for ΦΩ², Γ, Π, Ψ, Θ, Ρ, Σ, and ΙΩΤΑ each present a numbered Core Equations sequence through item 15. The registry currently records, for each of those layers, the depth-ratio statement plus Appendix B items 1–4 and 6. It does not record Appendix B item 5 (damping) or items 7–15 (spectrum, frequency, information, consciousness, dark-energy, expansion, Bell, coherence-time, and consciousness-effect statements).

This is a coverage gap, not evidence that the registry's existing transcriptions are wrong. The v0.3.13 scope statement already says the 59 rows are selected definitions/functions/evolution/growth/feedback/depth statements. The present audit makes that selection boundary explicit and identifies the next source-verification work.

## 2. Source coverage checked directly

| Layer | Primary PDF | Appendix B locator inspected | Core-equation range visible in source | Registry coverage |
|---|---|---:|---:|---|
| ΦΩ² | `4. ΦΩ² - RESONANCE (RECURSIVE RESONANCE)(1).pdf` | pp. 54–55 | 1–15 | depth ratio + 1–4 + 6 |
| Γ | `5. Γ - CONVERGENCE (CONVERGENT RESONANCE)(1).pdf` | p. 57 | 1–15 | depth ratio + 1–4 + 6 |
| Π | `6. Π - MEANING (AUTO-POETIC REALITY)(1).pdf` | pp. 24–25 | 1–15 | depth ratio + 1–4 + 6 |
| Ψ | `7. Ψ - EXPRESSION (UNIFIED EXPRESSION)(1).pdf` | pp. 25–26 | 1–15 | depth ratio + 1–4 + 6 |
| Θ | `8. Θ - SELF-KNOWLEGE (AUTOGNOSIS).pdf` | p. 39 onward | 1–15 | depth ratio + 1–4 + 6 |
| Ρ | `9. P - RELATIONAL CO-DEFINITION (1).pdf` | p. 22 onward | 1–15 | depth ratio + 1–4 + 6 |
| Σ | `10. Σ - ESSENCE (THE GROUND OF ALL RELATIONS)(1).pdf` | p. 22 onward | 1–15 | depth ratio + 1–4 + 6 |
| ΙΩΤΑ | `11. ΙΩΤΑ - UNITY (THE SINGULARITY OF ALL RELATIONS) (1).pdf` | p. 58 onward | 1–15 | depth ratio + 1–4 + 6 |

The page locators above are physical PDF pages (one-based). Where the numbered sequence continues onto the following page, the range is stated accordingly. Source text extraction was checked against the uploaded PDFs; equations have not been algebraically normalized.

## 3. Repeated Appendix B structure and omitted families

For the eight rows above, the source summaries use a recurring numbered structure:

1. Layer definition.
2. Layer-specific composite/relational function.
3. Evolution equation.
4. Growth equation.
5. Damping equation.
6. Feedback equation for the associated function.
7. Spectrum.
8. Fundamental frequency.
9. Information expression.
10. Consciousness expression.
11. Dark-energy expression.
12. Expansion expression.
13. Bell-violation expression.
14. Coherence-time expression.
15. Consciousness-effect expression.

The current registry captures items 1–4 and 6, plus each layer's depth-ratio statement. It does not currently capture items 5 and 7–15. The missing entries must be transcribed literally, with their own PDF page and symbol namespace, before the registry can be described as a full Appendix B catalogue.

## 4. Consistency findings

### 4.1 Three distinct derivative laws are printed for the same layer field

For ΦΩ², Γ, Π, Ψ, Θ, Ρ, Σ, and ΙΩΤΑ, Appendix B items 3, 4, and 5 all state a time derivative of the same layer field:

- item 3: an evolution/relaxation-style expression;
- item 4: a growth expression;
- item 5: a damping expression.

The documents do not specify whether these are alternative regimes, separate model variants, terms to be combined, or equations with different conditions of validity. They must therefore remain three separate source statements. Do not add them together, select one as canonical, or infer a switching rule without further source evidence.

### 4.2 Similar recursive layer templates do not establish shared calibration

The later-layer definitions repeatedly multiply preceding layer symbols by a layer-specific function. Their composite functions use powered sums in denominators. The source does not provide a common unit/normalization contract proving that all factors and powered terms are commensurate. Repeated algebraic shape is not sufficient to infer common dimensions, numerical scale, or a validated computational implementation.

### 4.3 Definition arguments are not automatically runtime dependencies

The displayed arguments in a layer definition or function are evidence of an explicit mathematical reference in that source expression. They do not, by themselves, specify execution order, causal direction, update scheduling, data provenance, or a deployable dependency graph. Preserve these as **source-expression references**, not as a directed runtime graph.

In particular:
- ΦΩ² explicitly references Φ, Ω, and Ω² in its definition/function.
- Γ explicitly references Φ, Ω, Ω², and ΦΩ².
- Π explicitly references the preceding listed fields through Γ.
- Ψ explicitly references the preceding listed fields through Π.
- Θ explicitly references the preceding listed fields through Ψ.
- Ρ's defining statement uses the mutual co-definition symbol ⟷ and must not be reduced to a one-way chain.
- Σ is defined by an integral over Ρ.
- ΙΩΤΑ's displayed multiple integral includes the ten preceding layer symbols.

These are source-level mathematical references. They do not resolve the operational or causal semantics.

### 4.4 Symbol namespaces remain non-interchangeable

The audit preserves the distinctions already recorded in v0.3.13:
- (R) as recursive depth;
- (R(\cdot)) as a layer-specific relational/resonance/ground function;
- (C(\cdot)) as the Γ convergence function versus (C_X) consciousness labels;
- (Σ) as the Essence layer versus the summation operator in the Ρ evolution expression;
- (S(\cdot)) as the ΙΩΤΑ singularity function, not an entropy variable.

A shared glyph is not sufficient evidence of shared type, units, domain, or calibration.

## 5. Existing conflicts retained

This audit does not repair or merge previously identified source conflicts:

1. **Ω² accumulation vs decay:** the plain accumulation integral on p.2 and decay ODE on p.47 coexist; their relationship is unspecified.
2. **Σ integral vs derivative:** `Σ = ∫ Ρ dΡ` and `dΣ/dt = (1/Ρ)·dΡ/dt` appear together on p.22. Under ordinary differentiation the first expression gives `Ρ·dΡ/dt`; the source does not state a nonstandard integral convention that would reconcile them.
3. **Ρ co-definition:** the source explicitly uses ⟷ for mutual co-definition; no directed computational graph is inferred.
4. **R and C collisions:** similarly printed symbols are namespaced by their documented roles, not unified.
5. **Ψ/Θ superscript strings:** the PDF text-extraction forms `ΦΩ²⁶` and `ΦΩ²⁷` remain literal; their intended grouping is not guessed.
6. **ΙΩΤΑ integral:** integration bounds and measure conventions remain unspecified.

## 6. Impact on THE I

No runtime code, objective, public API, layer admissibility policy, or historical v0.3.7 contract is changed by this audit.

The existing boundary remains:
- the recovered historical v0.3.7 profile reports EXTERNAL, Θ, Ρ, and Σ bases;
- Θ, Ρ, and Σ remain independent diagnostic bases;
- external R alone feeds the historical objective;
- no automatic substitution, averaging, or cross-basis conversion is authorized;
- the broader layer-PDF equations are source records, not authorization for eleven-layer numeric aggregation.

The original standalone THE I prompt and original v0.3.7 source bundle remain unrecovered. This audit therefore makes no compatibility claim.

## 7. Recommended next increment

**v0.3.15 — Complete Appendix B transcription and typed source-reference map**

1. Add literal, page-located records for Appendix B items 5 and 7–15 in the eight later-layer PDFs.
2. Inspect and separately catalogue the equation material in the Φ, Ω, and Ω² PDFs rather than assuming the same 15-item template.
3. Add source-expression reference metadata distinct from runtime dependency metadata.
4. Add tests for source coverage, unique equation IDs, valid page locators, and symbol namespace separation.
5. Keep all source alternatives and conflicts visible; do not infer a canonical ODE or numerical evaluator.

## 8. Validation boundary

- Directly inspected uploaded source PDFs for the eight Appendix B summaries listed in §2.
- Cross-checked the existing v0.3.13 registry and its scope.
- No new executable code was changed in this increment.
- No numerical evaluation, empirical test, physical validation, or full repository test suite was run.
- This document is a source-coverage and consistency audit only.
