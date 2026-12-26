# v0.3.59 — Pairwise collision provenance matrix

## Scope
Expands the 24 exact-literal collision groups into pairwise provenance comparisons. Groups contain 49 formula records and produce 26 member pairs. Each pair is guaranteed to share the same normalized literal fingerprint; the matrix then records which provenance dimensions differ.

## Compared dimensions
- Corpus ID
- Layer
- Formula family
- Namespace
- Source document
- Physical PDF page list
- Source section

Pair patterns distinguish cross-corpus, cross-layer, cross-document/same-layer, same-document/different-page, same-page/different-section and same-source-context pairs.

## Review boundary
The matrix describes where records differ in provenance metadata, not how their mathematical meanings differ. All 26 pairs remain UNKNOWN / NO_MERGE. The Agent Ω process-rate / Ω-layer OMEGA.RATE pair remains two source records. No formula, parameter binding or profile conversion is changed.
