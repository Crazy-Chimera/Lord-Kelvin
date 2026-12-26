# v0.3.57 — Collision occurrence topology audit

## Scope
Adds source-location topology and literal expression visibility to the 24 groups / 49 records identified in v0.3.55 and classified in v0.3.56. It does not decide whether a repeated formula is intentional, erroneous or semantically equivalent.

## Location patterns
Each group is classified by the source document, page, layer and corpus locations of its members:
- SAME_DOCUMENT_SAME_PAGE
- SAME_DOCUMENT_MULTIPLE_PAGES
- MULTI_DOCUMENT_SAME_LAYER
- CROSS_LAYER_MULTI_DOCUMENT
- CROSS_CORPUS

The exact counts are emitted by the validator and are derived from the source locators; no hand-authored counts are treated as evidence.

## Literal expression check
The audit carries the literal expression for every collision member and verifies that all members normalize to the same string using NFC normalization and whitespace removal only. Raw expression variants remain visible, so whitespace-only formatting differences are not confused with different source formulas.

## Review boundary
Every group remains UNREVIEWED / UNKNOWN / NO_MERGE. The cross-corpus Agent Ω process-rate / Ω-layer OMEGA.RATE pair remains two separate records. Source-location topology and literal identity do not establish mathematical equivalence, dimensional consistency or empirical validity.
