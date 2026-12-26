# v0.3.56 — Exact literal collision review

## Scope
Classifies the 24 exact-literal collision groups produced by the v0.3.55 fingerprint index. The review distinguishes within-layer, cross-layer, supplemental-corpus and cross-corpus scope without merging any formula records.

## Classification
The classifier uses only corpus IDs and layer IDs attached to the fingerprint members:
- CROSS_CORPUS: multiple source corpora.
- CROSS_LAYER: one primary corpus, more than one layer.
- WITHIN_LAYER: one primary layer.
- SUPPLEMENTAL_CORPUS: one supplemental corpus.

## Known cross-corpus group
The Agent Ω process-rate formula and the Ω-layer OMEGA.RATE formula are a single literal fingerprint group with two distinct source records. Their source IDs and corpora remain separate. This does not resolve the Omega_process parameter binding.

## Review boundary
Every group is UNREVIEWED, semantic equivalence is UNKNOWN, and merge decision is NO_MERGE. The register is a review queue, not a finding that the source contains duplicate errors. Mathematical, dimensional and empirical validity are not assessed.


## Executed classification and CI
- 24 collision groups contain 49 formula records.
- Scope: 17 WITHIN_LAYER, 6 CROSS_LAYER, 1 CROSS_CORPUS, 0 SUPPLEMENTAL_CORPUS-only groups.
- CI #320 (`51924267046`) passed with 210 tests; collision review validator: 0 errors, 24 UNKNOWN semantic groups.
- The 6 cross-layer groups and 17 within-layer groups are literal duplicate candidates only; they may reflect repeated definitions, shared notation or source structure. No merge is performed.
