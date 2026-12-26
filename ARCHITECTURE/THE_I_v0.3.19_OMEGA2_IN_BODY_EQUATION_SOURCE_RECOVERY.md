# THE I v0.3.19 — Ω² in-body equation source recovery

Date: 2026-12-26

## Scope and source length

This increment reviews the complete supplied PDF `3. Ω² – MEMORY (THE SELF-REFERENTIAL MEMORY OF REALITY)(1).pdf`. The PDF contains 49 physical pages: theory content and appendices occupy pp.1–48, followed by the author/signature page 49. Text extraction was inspected across the full document, with formula-bearing passages reviewed in their section context.

The unified equation registry grows from 194 to 211 records through 17 additional Ω²-layer source records.

## Implementation

- `reconstruction/the_i/appendix_b_omega2_source_rows.py` stores the 17 in-body records.
- `reconstruction/the_i/equation_registry.py` integrates the module.
- `reconstruction/tests/test_equation_registry.py` expects 210 records and verifies all 17 new IDs and their PDF page/section locators.

The module name follows the established supplemental source-row naming convention; these are main-text transcriptions, not additional Appendix B rows.

## Added source records

| ID | PDF page | Section | Expression family |
|---|---:|---|---|
| OMEGA2.BOOTSTRAP | 1 | Opening | Bootstrap condition |
| OMEGA2.REALITY_SYNTHESIS | 2 | §0.2.1 | Unified reality expression |
| OMEGA2.TIME_ARROW | 7 | §3.2.1 | Increasing-memory/time condition |
| OMEGA2.SUBSTRATE_LIMIT | 8 | §§3.4.1–3.4.2 | Substrate* boundary limit |
| OMEGA2.MEASUREMENT_COLLAPSE | 8 | §4.2.1 | Measurement/collapse criterion |
| OMEGA2.RICCI_CURVATURE | 10 | §5.2.1 | Ricci curvature relation |
| OMEGA2.BLACK_HOLE_INFORMATION | 12 | §6.2.1 | Information release function |
| OMEGA2.CYCLE_MEMORY | 17 | §9.2.1 | Cycle memory recurrence |
| OMEGA2.LIFE_ACCUMULATION | 18 | §10.2.1 | Life-specific memory accumulation |
| OMEGA2.CIVILIZATION_COLLAPSE | 20 | §11.2.1 | Civilization overload threshold |
| OMEGA2.OMEGA_EVOLUTION | 24 | §14.1.1 | Memory-coupled Ω evolution |
| OMEGA2.MEMORY_HORIZON | 28 | §17.1.1 | Memory horizon scale |
| OMEGA2.POWER_SPECTRUM_ECHO | 28 | §17.2.1 | CMB power-spectrum prediction |
| OMEGA2.BELL_CORRELATION | 29 | §18.1.1 | Bell-correlation prediction |
| OMEGA2.GRAVITATIONAL_WAVE_SPEED | 30 | §19.1.1 | Gravitational-wave speed prediction |
| OMEGA2.FINE_STRUCTURE_DRIFT | 31 | §20.1.1 | Fine-structure drift |
| OMEGA2.MEDITATION_MEMORY | 33 | §21.1.1 | Meditation/memory prediction |

## Deduplication and source provenance

The existing Appendix A/B records already cover the memory integral, memory ODE, memory flux, depth ratio, total recursive depth, extended master equation, gravity modification, dark energy, dark matter, and expansion. Their repetitions in the main text were not added again. The bootstrap condition is recorded as an Ω² source occurrence even though the same symbolic expression also appears in the Φ source; the provenance is distinct.

The life-specific law `dΩ²_life/dt = Φ_life·Ω_life` is retained separately from the general memory ODE `dΩ²/dt = Φ·Ω − λ·Ω²`. The source does not specify whether these describe different regimes, a simplification, or a contradiction.

## Interpretation boundaries

- All entries are literal source transcriptions, not empirical validation.
- The time-arrow equivalence `dΩ²/dt > 0 ⇔ dS/dt > 0` lacks a derivation and an operational definition of S in this passage.
- The quantum measurement/collapse criterion is a source proposal, not an established modification of quantum mechanics.
- The Ricci relation lacks tensor conventions, dimensional calibration, and a derivation.
- The black-hole information decay expression does not fully define its observables or time origin.
- The cycle, life, civilization, and Ω evolution laws lack complete parameter domains and measurement contracts.
- The CMB, Bell, gravitational-wave, fine-structure, and meditation expressions are source-stated predictions, not confirmed effects.
- The meditation prediction does not define a reproducible measurement of local Ω² or the R input.
- The finite Ω² maximum at Substrate* is asserted in prose; no proof of boundedness is supplied in this source passage.

## No runtime or objective change

This is an evidence-catalogue increment only. It does not alter THE I objective, external-R input boundary, layer aggregation, API, or runtime behavior. It does not validate the underlying physical claims.

## Validation status

Source extraction and the 16-record count were reviewed during authoring. The repository Python test suite, compileall, and CI were not run. The updated tests are committed assertions, not a reported passing test run.
