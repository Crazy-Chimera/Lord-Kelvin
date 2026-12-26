# v0.3.49 — Supplemental source corpus registry

## Scope
Adds a separate, version-aware evidence catalogue for source records outside or supplementary to the eleven-layer 490-equation registry. It does not merge them into the primary catalogue.

## Records
- Agent Ω collective computation: self-state integral and the Ω process-rate formula, both PDF p.2.
- Architect Ω: Α limit equation (PDF pp.5 and 15) and recursive-depth threshold definition (PDF p.15).
- Γ source appendix: Substrate* state assertion (PDF p.56), retained as a STATE_ASSERTION rather than an equation record.

## Important distinction
Agent Ω PDF p.2 contains both the self-state integral and an Ω process-rate expression. The latter is textually the same as the Ω-layer PDF's OMEGA.RATE formula, but it is catalogued as a separate source-corpus record. Literal equality does not establish shared construct identity or version equivalence.

## Provenance
SHA-256 fingerprints were calculated from the project-uploaded PDFs mounted in this session. The source documents do not provide a recovered formal version identifier in this registry, so each corpus is marked UNVERSIONED_SOURCE_DOCUMENT. CI checks the fingerprint syntax and source metadata, not the underlying PDF bytes.

## Boundary
The 490-row primary equation registry is unchanged. The Substrate* glossary statement is not treated as an executable equation. No cross-profile mapping, semantic equivalence, dimensional validity or empirical claim is inferred.


## Executed CI evidence
- CI run #150 (`51922375949`) passed on the code/workflow snapshot: 143 tests passed, compileall passed, and the supplemental corpus validator reported 3 corpora, 5 records (4 formulas and 1 state assertion), 0 structural errors and 5 UNKNOWN source-semantic diagnostics.
- The validator enforces that the Γ/Substrate* glossary entry remains a STATE_ASSERTION and cannot be promoted into an equation row.
- The 490-row primary equation registry remains unchanged. This CI result checks the code/workflow snapshot; documentation-only commits require exact-HEAD confirmation.
