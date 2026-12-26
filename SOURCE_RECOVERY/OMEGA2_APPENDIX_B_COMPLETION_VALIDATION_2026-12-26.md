# Ω² Appendix B completion — source and registry validation

Date: 2026-12-26  
Increment: THE I v0.3.16

## Source evidence

Primary source: `3. Ω² – MEMORY (THE SELF-REFERENTIAL MEMORY OF REALITY)(1).pdf`.

Direct PDF text extraction confirmed:
- Appendix B item 4, extended master equation: physical PDF p.47. The same complete expression appears in Chapter 13.1.1, p.22.
- Appendix B item 5, gravity modification and auxiliary h definition: p.48.
- Appendix B item 8, dark energy: p.48.
- Appendix B item 9, dark matter: p.48.
- Appendix B item 10, expansion: p.48.

The prior registry already held Appendix B items 1–3 and 6–7. The five new records therefore close the numbered Ω² Appendix B sequence 1–10.

## Change set

- Added `reconstruction/the_i/appendix_b_omega2_rows.py` with five records.
- Integrated `OMEGA2_APPENDIX_ROWS` into `reconstruction/the_i/equation_registry.py`.
- Updated `reconstruction/tests/test_equation_registry.py` from 139 to 144 expected records and added a locator/ID test for the five new rows.
- Added `ARCHITECTURE/THE_I_v0.3.16_OMEGA2_APPENDIX_B_COMPLETION_AND_CORE_LAYER_AUDIT.md`.

## Structural checks made during editing

- New extension module contains exactly five row tuples.
- IDs are distinct and follow the existing `LAYER.SUFFIX` convention.
- All five rows use layer ID `OMEGA2`, physical PDF pages 47 or 48, and Appendix B item locators 4, 5, 8, 9, and 10.
- Combined expected registry size: 144 (139 + 5).

These are source/data-structure reviews, **not** a runtime test result. Python unit tests, full repository tests, and CI were not run.

## Source survey boundary

The first three layer PDFs were also inspected for equation-bearing pages. Φ has further formulas on pp.17–18, 21–22, 24–25, 31, and 55 (among others); Ω has extensive equation families on pp.3–16 and 20–21; Ω² has additional in-body formulas on pp.7, 10, 12–14, 17–18, 20, and 24–31. These were not bulk-added. They need separate transcription, duplicate checking, namespace assignment, and locator validation.

## Non-changes

No equation was mathematically repaired or validated as a physical law. No conflicts were reconciled. No THE I objective, API, numerical aggregation, or historical v0.3.7 behavior was changed.
