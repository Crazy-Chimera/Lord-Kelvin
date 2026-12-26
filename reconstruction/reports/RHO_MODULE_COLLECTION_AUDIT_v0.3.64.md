# v0.3.64 — Ρ module-collection membership and docstring/data audit

## Finding
The ten Ρ Appendix B expressions on physical PDF page 22 occur in two separately imported Python collections:
- `EXTENDED_ROWS` in `appendix_b_extended_rows.py`
- `RHO_SOURCE_ROWS` in `appendix_b_rho_source_rows.py`

The exact literal expressions match pairwise. The source-occurrence audit records one occurrence on the primary PDF page for each expression, while the registry contains two rows per expression.

## Important documentation contradiction
The module docstring of `appendix_b_rho_source_rows.py` states: “Appendix B duplicates are intentionally excluded.” However, the `RHO_SOURCE_ROWS` tuple itself contains ten Ρ Appendix B rows (items 5 and 7–15, page 22). The same ten rows are also present in `EXTENDED_ROWS`.

This is a source-code documentation/data contradiction. It does not reveal which collection was intended to be canonical, whether both IDs were intentional, or whether the duplicates are accidental. No row is removed or rewritten.

## Pairwise metadata
Across the ten expression pairs:
- formula family matches: 4 (6 differ);
- namespace matches: 5 (5 differ);
- source-section label matches: 0 (all ten use numeric labels in `EXTENDED_ROWS` versus named labels in `RHO_SOURCE_ROWS`).
- metadata difference counts: `formula_family=6`, `namespace=5`, `source_section=10`.
- all ten pairs have exact expression matches and same source document/page.
The detailed matrix retains both formula IDs, collection names, family, namespace and section label.

## Recommended next review
A human source-owner should decide whether the two collections have distinct intended roles, whether one ID should be retained as canonical with an explicit alias, or whether the documentation should be corrected while preserving both records. Until then, all pairs remain semantic UNKNOWN / canonical UNKNOWN / NO_MERGE.

## Validation boundary
The audit imports the actual tuple collections, checks exact expression-pair coverage, records module docstrings, and guards against premature canonicalization. It does not infer author intent, semantic equivalence, mathematical validity, dimensional consistency or empirical truth. The primary registry remains 490 rows.
