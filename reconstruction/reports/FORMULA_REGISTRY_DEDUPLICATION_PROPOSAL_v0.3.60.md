# v0.3.60 — Non-destructive registry deduplication proposal

## Classification of 11 same-page pairs
- 3 EXACT_STRUCTURAL_DUPLICATE_CANDIDATE: same literal, source document/page, formula family and namespace.
- 5 SEMANTIC_ALIAS_CANDIDATE: same literal/source locator and either family or namespace, but not both.
- 3 LABEL_OR_CONSTRUCT_CONFLICT_CANDIDATE: same literal/source locator but both family and namespace differ.

## Hypothetical impact
- Primary registry today: 490 records.
- If only the 3 exact structural candidates were resolved by retaining one record per pair: 487.
- If all 11 pairs were resolved as one record per pair: 479.

These are projections only. No source or registry row has been changed. Even exact family/namespace matches may have intentional alias or provenance purposes.

## Review guidance
- Exact structural candidates: decide whether one formula ID should become a documented alias of the other.
- Semantic alias candidates: decide whether namespace/family differences represent alternate naming or distinct constructs.
- Label/construct conflicts: retain both until source meaning and naming intent are explicitly reviewed.

## Non-goals
No deduplication is applied, no formula IDs are re-keyed, and no mathematical or empirical claim is validated. The 490-row baseline remains the authoritative unmodified catalogue.


## Executed CI evidence
- CI #418 (`51925865489`) passed with 257 tests; deduplication proposal validator: 0 structural errors, 11 UNKNOWN decisions, 11 candidate pairs.
- Classification counts: 3 exact structural duplicate candidates, 5 semantic-alias candidates, 3 label/construct conflicts.
- The 490-row primary registry remains unchanged. Projected counts 487/479 remain hypothetical only.
