# v0.3.82 — Formula interface inventory

## Purpose
Adds a conservative per-formula inventory of literal left/right expression positions, candidate left-side roles, derivative-state notation, right-side symbol occurrences, function-call argument text, integral signs and differential-measure tokens.

## Coverage
The inventory is generated directly from the repository's 490-row `EQUATIONS` source registry. Every row retains its formula ID, layer, family, namespace, literal expression, source document, physical PDF page and section. The validator requires exact formula-ID coverage and checks literal expression and source-locator fidelity.

## Interpretation boundary
This is not a semantic input/output signature. The left side is recorded as a candidate target/role; right-side glyphs and function arguments are literal occurrences only. All semantic interface fields remain `UNKNOWN`; mathematical validity and profile compatibility remain `NOT_ASSESSED`.

## Preserved distinctions
- Ω² integral memory definition, general memory ODE and life-specific law remain separate.
- The Σ definition/evolution source discrepancy is not repaired.
- Relational/co-definition equations are not forced into scalar signatures.
- Layer-local depth symbols remain distinct from THE I external R and PRIME target R.
- Θ/Ρ/Σ depth bases remain independent.
- R/C/S/A/Α/Ω/Σ remain namespace- and occurrence-sensitive.

## Validation
The stdlib validator checks exact coverage, unique IDs, literal source expression and locator consistency, mandatory UNKNOWN/NOT_ASSESSED states, and rejects invented input/output contracts. Synthetic tests cover missing formulas, changed literals and unauthorized interface resolution.

## Non-goals
No equation changes, type inference, unit inference, symbolic calculus, dimensional analysis, mathematical proof, empirical validation, objective/runtime changes or profile conversion.

CI execution is tracked on the exact commit that includes this module and workflow step; no CI success is claimed until that run completes.
