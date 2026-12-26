# v0.3.63 — Pairwise duplicate-candidate reference-impact matrix

## Scope
Joins the v0.3.59 pair provenance, v0.3.60 candidate class and v0.3.62 per-ID reference scan into one record per same-page pair. For each ID it shows reference occurrences by category and reference kind, files, source-definition paths and shared file paths.

## Interpretation
This matrix distinguishes source-module-local-ID occurrences from fully qualified ID literals. Shared paths are only co-occurrence evidence; they do not prove both IDs are loaded by the same runtime process. The candidate class remains a proposal, not a canonical-ID decision.

## Decision boundary
Every pair remains UNREVIEWED / canonical UNKNOWN / migration NOT_AUTHORIZED. No formula ID, alias, profile binding, registry row or runtime behavior is changed.


## Executed CI evidence
- CI run #493 (`51927161314`) passed on exact main HEAD `599ef3a0e10ae8a7e628a76a96e3c7bdd2c233ca`: 275 tests, compileall and all configured validators succeeded.
- Pairwise reference matrix: 11 pairs / 22 formula IDs / 189 reference occurrences; 69 SOURCE_DEFINITION and 120 non-source-definition occurrences; 0 structural errors / 11 UNKNOWN canonical-ID decisions.
- Candidate classes preserved: 3 exact structural, 5 semantic-alias, 3 label/construct conflicts. No migration or registry mutation occurred.
