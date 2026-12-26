# v0.3.65 — Candidate source tuple field-delta audit

## Purpose
Extend the v0.3.64 AST source-row identity audit by comparing both literal source tuples field by field for all 11 duplicate-registry candidate pairs.

## Compared tuple fields
1. layer key;
2. local key;
3. formula family;
4. literal expression;
5. physical PDF page;
6. source-section label;
7. namespace;
8. source note.

The audit retains the left and right literal values, a per-field difference flag, the list and count of differing fields, the two qualified formula IDs, source modules, collections, and source tuple line numbers.

## Interpretation boundary
A field difference proves only that the stored source tuples are not identical in that field. A field match proves only literal equality of that field. Neither establishes semantic equivalence, author intent, duplicate error, mathematical identity, or permission to merge.

The v0.3.60 candidate class is carried forward as a review label only. Every pair remains UNREVIEWED, semantic equivalence UNKNOWN, canonical ID UNKNOWN, and migration NOT_AUTHORIZED. No source tuple, formula ID, profile binding, registry row, or runtime behavior is modified.

## Validation
The stdlib validator rebuilds the field-delta matrix from the AST-resolved tuples, checks exact pair coverage, every field value and difference flag, summary counts, and the no-canonicalization/no-migration boundary. Tests include mutation rejection.

The audit does not parse equations mathematically, normalize source labels, infer alias relationships, or establish empirical validity.


## Observed field-delta totals
Across 11 pairs / 22 source tuples:
- `layer_key`: 0 differences
- `local_key`: 11 differences
- `formula_family`: 6 differences
- `literal_expression`: 0 differences
- `physical_pdf_page`: 0 differences
- `source_section`: 10 differences
- `namespace`: 5 differences
- `source_note`: 11 differences

Pairwise field-difference distribution: one pair differs in 2 fields (the ΦΩ² depth pair); two pairs differ in 3 fields; five pairs differ in 4 fields; three pairs differ in 5 fields. These counts describe tuple metadata only and do not establish semantic equivalence.

## Executed CI evidence
- CI run #535 (`51927815387`) passed with 295 tests; source tuple delta validator: 0 structural errors / 11 UNKNOWN semantic decisions.
- Field difference counts and pairwise distribution matched the source tuples. The 490-row registry and all formula IDs remain unchanged.
