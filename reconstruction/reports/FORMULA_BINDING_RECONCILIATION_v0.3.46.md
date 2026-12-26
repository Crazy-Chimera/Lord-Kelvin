# v0.3.46 — Formula binding reconciliation proposal

## Scope
A proposal-only alias map covers all 19 profile parameter records. It compares source document/page locators with the 490-row equation registry and preserves original parameter formula IDs.

## Results
- 8 source-locator-supported candidate aliases require human review.
- 11 records remain unresolved because they belong to an external corpus, historical chat contract, design-target artifact, or source formula not transcribed into the 490-row registry.
- 0 aliases are approved.

## Candidate aliases
- Φ field definition → PHI.DEF.
- Φ elegance K/C/E records → PHI.ELEGANCE.
- Ω process parameter → OMEGA.RATE. Its existing formula_id says Agent Ω self-state integral while the source locator points to the Ω process equation; explicit review is required.
- Θ/Ρ/Σ depth parameters → THETA.R_DEPTH, RHO.R_DEPTH, SIGMA.R_DEPTH respectively.

These are candidate source bindings, not semantic equivalence or profile conversion.

## Unresolved groups
- Agent Ω C_self: separate Agent Ω PDF, outside the eleven-layer equation registry.
- THE I R_external, D, E_total: historical chat-derived objective boundary; exact source line locator and full original transcript unavailable.
- PRIME-Ω Φ/Ω/R/E: design targets, not source state variables.
- Substrate* K/C: present in Γ PDF p.56, but Substrate* formula is absent from the current 490-row equation registry.
- Architect Ω Α limit: separate source corpus.

## Validation
Validator checks complete 19-record coverage, exact candidate target IDs, source document/page agreement, allowed unresolved classes and strict approved=false. No alias is executable or approved.

## Next gate
Review each candidate against the cited source page and original parameter record. External corpora require separate versioned source equation records without pretending they are part of the eleven-layer PDF registry.


## Executed CI evidence
- CI run #108 (`51921611363`) passed: 128 tests, compileall and all configured validators; the binding proposal validator reported 19 records, 0 errors, 8 candidate aliases, 11 unresolved records and 19 UNKNOWN review diagnostics.
- CI run #111 (`51921636238`) passed on the documentation-updated HEAD `41ec4c44cc6ea9dc468ddb8ab2597c9754df389b`.
- These checks establish structural integrity only. No candidate alias has been approved or promoted to an executable binding.
