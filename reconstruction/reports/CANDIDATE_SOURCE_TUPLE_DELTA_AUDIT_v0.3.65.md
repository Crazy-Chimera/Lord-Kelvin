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
