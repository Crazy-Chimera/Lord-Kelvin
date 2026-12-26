# v0.3.47 — Source-page binding evidence audit

## Scope
This increment corroborates the eight candidate parameter-to-formula aliases from v0.3.46 against excerpts extracted from the exact physical PDF pages. It covers six formula records: PHI.DEF, PHI.ELEGANCE, OMEGA.RATE, THETA.R_DEPTH, RHO.R_DEPTH and SIGMA.R_DEPTH.

## Evidence results
- 6 formula excerpts cover 8 candidate parameter records.
- Φ field definition: PDF p.10.
- Φ elegance E=C/K: PDF p.13; nearby prose identifies K as consistency and C as complexity, and explicitly calls C/K a measure of in-elegance to be minimized.
- Ω process rate: PDF p.2.
- Θ, Ρ and Σ depth ratios: their respective source pages p.13, p.8 and p.8. The local/background bases remain distinct.
- Each excerpt corresponds to the literal equation-registry expression after whitespace-insensitive comparison; each candidate parameter glyph appears in its candidate expression.

## Important discrepancy retained
The Agent Ω parameter record's original formula_id refers to the Agent Ω self-state integral, while its source locator points to the Ω process rate formula in the Ω layer PDF. This source-page audit corroborates the locator and candidate OMEGA.RATE excerpt, but does not rewrite the original ID or approve the alias.

## Provenance integrity
SHA-256 fingerprints were calculated from the uploaded source PDFs mounted in this session. The fingerprints are stored with each evidence row. The repository CI does not possess the PDFs and therefore validates hash formatting and evidence metadata, not the underlying PDF bytes. The source-page extraction was performed with `pdftotext -layout`.

## Validation boundary
The validator checks candidate coverage, formula ID, exact source document/page agreement, whitespace-insensitive excerpt correspondence, parameter glyph presence, fingerprint format and strict non-approval. These checks do not prove semantic equivalence, units, domains, codomains, calibration, derivation, profile compatibility or empirical truth.

All eight candidate aliases remain review-required; no binding is promoted.


## Source-level semantic tension retained
The Φ source calls E the elegance ratio, states that elegance is high when consistency is high and complexity is low, then prints E=C/K with K=consistency and C=complexity. The same source subsequently characterizes C/K as a measure of in-elegance to be minimized. These statements create a naming/optimization-direction tension. The audit preserves the literal equation and prose; it does not rename E, invert the ratio or choose an interpretation.

## Executed CI evidence
- Intermediate runs failed because the whitespace-compaction regex was over-escaped. The regex was corrected; the regression test was improved to surface validator diagnostics.
- CI run #124 (`51921911721`) passed on the code/test snapshot: 134 tests passed, compileall passed, and the source-page binding validator reported 6 evidence records, 8 parameter records covered, 0 errors and 6 UNKNOWN semantic bindings.
- Earlier failed runs are retained in Actions history; the passing run is the corrected snapshot. Later documentation-only commits still require exact-HEAD CI confirmation.
