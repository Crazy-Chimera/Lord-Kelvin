# v0.3.61 — Duplicate registry candidate review-readiness matrix

## Scope and evidence
This matrix expands the 11 physical-page clusters already cross-checked by v0.3.58–v0.3.60. Each cluster has two registry IDs, one exact normalized literal expression and one extracted source-page occurrence. The two rows enter the primary registry through separate source-module collections.

The source PDFs were inspected directly in this session:
- Ρ PDF, physical page 22: Appendix B lists the relevant formulas once in its numbered mathematical summary.
- ΦΩ² PDF, physical page 19: §5.1.3 lists the depth-ratio expression once.

## Pairwise distinction

### Ten Ρ / Appendix B candidates
The ten pairs are loaded from `EXTENDED_ROWS` and `RHO_SOURCE_ROWS`. The RHO source module docstring explicitly says Appendix B duplicates are intentionally excluded, yet ten Appendix B rows are present in `RHO_SOURCE_ROWS` and enter `_ALL_ROWS`.

All ten pairs have exact expression and same PDF/page matches, but the source-section labels differ: numbered labels such as `Appendix B / 11` versus named labels such as `Appendix B / DARK_ENERGY`. Some pairs also differ in formula-family and/or namespace metadata. These differences are preserved; they may reflect intended classification, not just accidental duplication.

### One ΦΩ² depth candidate
`PHI_OMEGA2.R_DEPTH` in the base `_ROWS` collection and `PHI_OMEGA2.RESONANCE_DEPTH` in `PHI_OMEGA2_SOURCE_ROWS` have the same literal expression, source PDF/page, family, namespace and section label (§5.1.3). Their formula IDs and ingestion origins differ. This is the closest match in metadata, but the correct canonical ID or alias policy is still not established.

## Deduplication candidate classes carried forward from v0.3.60
The pairwise matrix preserves the prior non-destructive classification:
- 3 EXACT_STRUCTURAL_DUPLICATE_CANDIDATE (RHO damping, RHO consciousness, ΦΩ² depth): same literal/source locator and matching formula family plus namespace.
- 5 SEMANTIC_ALIAS_CANDIDATE (RHO dark energy, spectrum, information, frequency, expansion): one of family or namespace matches, but not both.
- 3 LABEL_OR_CONSTRUCT_CONFLICT_CANDIDATE (RHO Bell, coherence, consciousness effect): both family and namespace differ.

These are metadata-based review classes, not decisions that the formulas have equal meaning. The RHO section labels differ across the ten pairs even where family/namespace match; the ΦΩ² pair also matches the section label.

## Review recommendation
Treat all eleven as high-priority human review candidates. Review whether one row should be canonical and the other retained as an explicit alias/reference, or whether the distinct IDs encode intentionally different catalogue roles. Do not delete, merge, re-key, or alter profile bindings automatically.

The hypothetical 490→479 count is only the arithmetic projection if exactly one row per cluster were removed; it is not an approved target or an implemented change. The primary registry remains 490.

## Validation boundary
The validator checks exact pair metadata, source occurrence counts, source-module provenance, review state and anti-merge constraints. It does not infer author intent, semantic equivalence, mathematical validity, dimensional consistency or empirical truth.
\n\n## Executed CI evidence\n- CI run #431 (`51926024361`) passed on exact main commit `c202cedd1ee9c77d10b33ba198d4fc1b8dee7005`: 258 tests passed, compileall and all configured validators succeeded.\n- v0.3.61 review-matrix validator: 0 structural errors, 11 UNKNOWN manual-review findings, 11 clusters / 22 registry records; the 490-row primary registry remains unchanged.\n- Deduplication classes: 3 exact structural candidates, 5 semantic-alias candidates, 3 label/construct conflicts.\n- CI validates repository metadata and code; source PDF page text was separately inspected in this session. No registry rows were deleted, merged or re-keyed.\n