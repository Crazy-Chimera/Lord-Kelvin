# v0.3.66 — Duplicate candidate mechanical review queue

## Purpose
Converts the v0.3.65 source tuple field-delta evidence into a deterministic human-review sequence. This is a queue for reviewing source records, not an automated deduplication decision.

## Queue order
Pairs are sorted by ascending number of literal tuple fields that differ:
- T1: 2 differing fields — 1 pair (ΦΩ² depth).
- T2: 3 differing fields — 2 pairs.
- T3: 4 differing fields — 5 pairs.
- T4: 5 differing fields — 3 pairs.

Within a tier, the existing v0.3.60 candidate class and then cluster ID provide deterministic tie-breaking. The class remains a proposal label only.

## Meaning of the ordering
Fewer differing fields means the two stored tuples are more alike as records. It does not mean they are more semantically equivalent, more likely accidental, or safer to merge. In fact, all eleven pairs have different local keys and source notes; all have identical literal expressions, layer keys and physical PDF pages.

## Review protocol
For each pair, a human source-owner should inspect:
1. the original source-page occurrence;
2. both module collection contexts and their docstrings;
3. formula family, namespace and source-section label differences;
4. source notes and intended role of each formula ID;
5. whether the two IDs should remain distinct, or whether an explicit alias/canonical-ID relation is intended.

The RHO Appendix B docstring/data contradiction remains a separate unresolved finding. No inference is made from the queue tier.

## Decision boundary
All pairs remain UNREVIEWED / semantic UNKNOWN / canonical UNKNOWN / migration NOT_AUTHORIZED. No formula IDs, aliases, source tuples, profile bindings or registry rows are changed. The primary registry remains 490.


## Executed CI evidence
- CI run #558 (`51928136320`) passed on exact main commit `6ea1067f2e069a74ba7e1649727e6196ef7ce577`: 301 tests, compileall and all configured validators succeeded.
- Candidate review-queue validator: 0 structural errors / 11 UNKNOWN semantic decisions. The queue retains 11 pairs / 22 source rows / primary registry 490.
- The 2/3/4/5-field difference distribution was reproduced; no canonical-ID or migration decision was made.
