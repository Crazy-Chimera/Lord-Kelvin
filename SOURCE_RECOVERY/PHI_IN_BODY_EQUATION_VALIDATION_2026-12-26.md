# Φ in-body equation source recovery — validation

Date: 2026-12-26  
Increment: THE I v0.3.17

## Source
Primary PDF: `1. Φ – STRUCTURE (THE LANGUAGE OF REALITY)(1).pdf`.

The ten new statements were read from physical PDF pages 17–19, 21–22, 24–25, and 31. The entropy-complexity inequality appears again on p.47; the earliest occurrence (p.19) is the catalogue locator.

## New records
- `PHI.ACTION` — p.17, §5.1
- `PHI.STATIONARY_ACTION` — p.18, §5.2
- `PHI.EXTENDED_UNCERTAINTY` — p.18, §5.3
- `PHI.ENTROPY_COMPLEXITY` — p.19, §5.4
- `PHI.MASS` — p.21, §6.3
- `PHI.DISTANCE` — p.22, §7.2
- `PHI.SUBJECTIVE_TIME` — p.24, §7.4
- `PHI.INFORMATION_FORCE` — p.25, §8.1
- `PHI.BOOTSTRAP` — p.31, §9.4
- `PHI.SUBSTRATE_BOUNDARY` — p.31, §10.1

## Change set
- Added `reconstruction/the_i/appendix_b_phi_rows.py`.
- Integrated `PHI_SOURCE_ROWS` into `reconstruction/the_i/equation_registry.py`.
- Updated `reconstruction/tests/test_equation_registry.py` to expect 154 rows and validate the ten new records.
- Added architecture note `ARCHITECTURE/THE_I_v0.3.17_PHI_IN_BODY_EQUATION_SOURCE_RECOVERY.md`.

## Structural review
The new module contains ten distinct IDs, each with layer `PHI`, a literal expression, one-based page, section locator, and namespace. Expected total: 144 + 10 = 154.

Python tests, the full repository test suite, and CI were **not run**. This report does not claim runtime validation.

## Limits
Transcriptions preserve source claims. No proof, dimensional analysis, empirical validation, or algebraic repair was performed. The source's definitions and singular cases remain unresolved. The Φ document has additional formula-like passages and repetitions; this increment is not a completeness claim for every mathematical expression in the PDF.
