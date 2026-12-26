# v0.3.62 — Candidate formula-ID reference impact audit

## Scope
Scans repository text files for all 22 formula IDs in the 11 duplicate-registry candidate clusters. Every occurrence is indexed with file path, line number, snippet, file SHA-256 and a coarse category.

## Reference categories
- SOURCE_DEFINITION — equation registry and source row modules.
- PROFILE_OR_RUNTIME_BINDING — profile parameter registries and runtime-named paths.
- TEST_FIXTURE — tests.
- AUDIT_ARTIFACT — reports, audit/proposal/matrix/crosswalk files.
- DOCUMENTATION — Markdown and other explanatory docs.
- OTHER — remaining tracked text sources.

## Source-definition resolution
The row modules store local formula identifiers (for example, RHO row keys) rather than the fully qualified LAYER.ID string. The audit therefore resolves each candidate's recorded source_module and searches its local formula-ID component to record SOURCE_DEFINITION references. Full formula-ID literal references elsewhere are separately marked FULL_FORMULA_ID_LITERAL.

## Decision boundary
The scan counts literal text references, not executable dependency reachability. It helps identify where a candidate ID is mentioned before a human chooses canonical IDs or aliases, but it does not prove that a file loads that ID at runtime. All 22 candidate IDs remain NOT_DECIDED for removal; no formula, alias, profile binding or registry row is changed.
