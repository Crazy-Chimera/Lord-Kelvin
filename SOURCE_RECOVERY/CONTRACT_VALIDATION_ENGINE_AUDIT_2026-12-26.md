# Contract Validation Engine — Source and Structural Audit

Date: 2026-12-26  
Increment: v0.3.34

## Inputs

- `reconstruction/the_i/profile_manifest_proposal.json` (v0.3.32)
- `reconstruction/the_i/interface_schema_proposal.json` (v0.3.32)
- `reconstruction/the_i/profile_dependency_graph_proposal.json` (v0.3.33)
- `reconstruction/the_i/artifact_lifecycle_proposal.json` (v0.3.33)

The validator consumes these repository artifacts as proposal inputs. Their proposal-only authority is retained.

## Implemented checks

1. Profile manifest structure and unique lowercase profile IDs.
2. Required profile/interface fields and input/output record shape.
3. Graph node uniqueness, endpoint existence, duplicate typed edges and profile-node membership in the manifest.
4. Lifecycle state uniqueness and declared transition targets.
5. Evidence envelope shape, ISO-8601 timestamp, source-reference authority label, content hash presence and uncertainty list.
6. THE I candidate: finite positive D; required external R value and provenance; independent theta/rho/sigma arrays. Empty optional arrays are valid and do not trigger imputation.
7. Agent Ω execution: `APPROVED`, non-empty approved rule version and a provenance authorization record.
8. PRIME-Ω transitions: only adjacent forward phase steps in P/R/I/M/E order, with artifact links and source reference.

## Severity policy

- Structural violations are errors.
- Explicitly unresolved source semantics and open profile gaps are warnings.
- The Draft 2020-12 schema is parsed as JSON; no full JSON Schema engine is included.
- Hash strings are checked for presence. A non-SHA-256-shaped value is a warning because the proposal does not formally mandate an algorithm.
- No symbol occurrence is assigned a semantic binding. No formula or arbitrary payload expression is executed.

## Non-goals

No source equation transcription, registry mutation, numerical evaluation, objective scoring, rule execution, phase-content reconstruction, symbol disambiguation or empirical test is performed. The engine is a structural gate and diagnostic producer only.

## Test plan

The synthetic unittest module covers the principal failure gates listed above. Record actual test execution and CI results in the evolution ledger after running them; the presence of test code alone is not a passing test result.


## v0.3.35 baseline update

A read-only structural audit of the four repository JSON inputs was recorded in `reconstruction/reports/contract_validation_baseline_v0.3.35.json`: 10 profiles, 19 graph nodes, 12 edges and 9 lifecycle states; zero structural errors; ten warnings, one per profile's declared open gaps; one informational note that JSON Schema was not executed. The report pins the exact Git blob SHAs. It explicitly states that this audit was not a Python-engine execution. A repository integration regression test was added to exercise `validate_repository` when the test suite is run.
