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


## Executed CI evidence
- CI run #471 (`51926722550`) passed on exact commit `fd8eb918996240b42af3042ae4eefe7018ccce91`: 269 tests, compileall and all configured validators succeeded.
- Candidate reference validator: 22 candidate formula IDs, 189 literal/local-ID occurrences across 11 referenced files; 232 repository text files scanned. Category counts: 100 AUDIT_ARTIFACT, 69 SOURCE_DEFINITION, 20 TEST_FIXTURE. No PROFILE_OR_RUNTIME_BINDING or DOCUMENTATION occurrence was observed in this scan.
- Validator: 0 errors / 22 UNKNOWN removal decisions. The absence of profile/runtime literal hits does not prove there are no dynamic or indirect runtime dependencies.


### Exact-HEAD CI #486
- CI #486 (`51927028405`) passed on exact main commit `4fbf46aac97f24deaac145ab9b7a70e8783a037e`: 275 tests; candidate-reference validator 0 errors / 22 UNKNOWN.
- The current scan covers 235 text files, 11 referenced files and 189 occurrences across 22 candidate IDs (100 audit-artifact, 69 source-definition, 20 test-fixture).
