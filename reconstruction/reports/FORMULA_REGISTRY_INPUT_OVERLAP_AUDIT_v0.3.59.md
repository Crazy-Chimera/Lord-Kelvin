# v0.3.59 — Formula registry source-module overlap audit

## Confirmed source-code composition
The 11 same-page duplicate-entry candidates from v0.3.58 are not merely identical fingerprints. Their formula IDs are present in multiple modules that are concatenated into the primary registry:
- Ten Ρ/Rho pairs: Appendix B rows from appendix_b_extended_rows.py and parallel Appendix B rows from appendix_b_rho_source_rows.py.
- One ΦΩ² depth pair: PHI_OMEGA2.R_DEPTH in equation_registry.py base _ROWS and PHI_OMEGA2.RESONANCE_DEPTH in appendix_b_phi_omega2_source_rows.py.

The equation registry's _ALL_ROWS composition includes both EXTENDED_ROWS and RHO_SOURCE_ROWS, as well as PHI_OMEGA2_SOURCE_ROWS, so both sides enter the 490-row primary catalogue.

## Explicit documentation contradiction
The RHO source module docstring says: "Appendix B duplicates are intentionally excluded." However, the same module contains ten Appendix B entries whose literal expressions, document and physical page match rows in EXTENDED_ROWS. The source PDF p.22 contains one normalized occurrence for each of these expressions.

## Remediation candidates
- RHO: review removing the ten duplicated Appendix B entries from RHO_SOURCE_ROWS, consistent with its own docstring, while retaining the Appendix B rows in EXTENDED_ROWS and the RHO module's in-body/extended-chapter rows.
- ΦΩ² depth: review whether the base _ROWS entry or PHI_OMEGA2_SOURCE_ROWS entry should be the canonical source record, or whether one should be retained as an explicit alias/reference.

These are proposals only. No source row is removed, merged, re-keyed or rewritten. If all eleven candidates were resolved by removing one registry row per cluster, the primary registry would hypothetically decrease from 490 to 479; this is a projection, not an applied change.

## Validation
The validator checks formula IDs, literal expressions, source document/page, source-module file contents, source-section locators, the registry composition path and correspondence to the v0.3.58 page-occurrence audit.

## Interpretation boundary
A source-module overlap and one physical page occurrence provide strong evidence of duplicated registry ingestion, but do not determine the intended conceptual catalogue. Manual approval is required before changing the 490-row baseline.


## Executed CI evidence
- CI #398 (`51925578833`) passed with 246 tests; input-overlap validator: 0 structural errors, 11 UNKNOWN manual-review findings, 11 overlap clusters, 22 registry records, 11 source-page occurrences, primary registry count unchanged at 490.
- The validator confirmed the RHO module docstring conflict and exact formula/source-module matches for all 22 IDs.
- This confirms code provenance and overlap; it does not authorize removal or merging.
