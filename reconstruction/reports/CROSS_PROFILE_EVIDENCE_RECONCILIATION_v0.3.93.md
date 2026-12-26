# v0.3.93 — Cross-Profile Evidence Reconciliation

## Purpose
Reconcile four explicitly supplied records: the source-aware profile/method eligibility registry (v0.3.88), method decision traces (v0.3.90), profile-aware execution contract (v0.3.91), and execution evidence package (v0.3.92).

## Checks
- Resolve exactly one active profile and exactly one method claim within that profile.
- Reject lifecycle milestones as active profiles and reject methods marked NOT_APPLICABLE.
- Require decision trace profile/method identity to match the execution contract.
- Require evidence package contract identity to match the execution contract.
- Compare the contract's explicitly declared evidence references with the corresponding evidence-package links.

## Explicit limits
This is structural identity/reference reconciliation only. It does not reassess analytical eligibility, validate semantic method fit, promote methods across profiles, grant authorization, verify implementation, execute a method, authenticate evidence producers, retrieve artifacts, recompute hashes, or establish evidence truth/sufficiency. Empty trace input is a warning, not a positive eligibility decision. Registry evidence/implementation labels remain source descriptions, not runtime proof.

## Validation
Eleven standard-library regression tests cover a consistent explicit chain, absent traces, unknown profiles, cross-profile method promotion, lifecycle/terminal exclusions, trace identity mismatches, contract/evidence identity and reference mismatches, and non-claims about capability or truth.
