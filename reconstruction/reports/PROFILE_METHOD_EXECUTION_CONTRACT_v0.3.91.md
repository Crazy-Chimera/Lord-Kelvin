# v0.3.91 — Profile-Aware Method Execution Contract

## Purpose
Define a conservative, auditable record for a proposed profile/method execution. This is a contract registry and structural validator, not an execution engine.

## Independent state dimensions
The contract keeps these claims separate:
- `ANALYTICALLY_ELIGIBLE`: task/method fit is asserted by the caller and backed by evidence.
- `EXECUTION AUTHORIZED`: a caller-provided authorization record names the authorizer, scope and reference.
- `IMPLEMENTATION VERIFIED`: a separate verification reference exists.
- `EXECUTION ATTEMPTED`: an attempt is recorded only when explicit authorization and verified implementation are present.
- `EXECUTION SUCCEEDED`: an attempt outcome with evidence is recorded.
- `RESULT VALIDATED`: independent validation evidence records a pass/fail outcome.

No state implies the next. The validator checks structure and gate consistency; it does not verify that evidence is genuine or sufficient.

## Contract contents
Each record carries task/profile/method identity, fit decision and evidence, input references, preconditions, constraints, authorization, implementation verification, attempt/outcome, expected output schema, invariant checks, independent validation, failure/rollback record, fallback routing, original R and optional recursion-depth mode with caller-supplied basis.

## Safety and source boundaries
- No method is executed by this module.
- The validator never grants authorization or verifies implementation.
- Source-described or partially reconstructed methods are not promoted to executable capability.
- Φ-Ř³ fallback is a routing record only and requires a separate authorization reference.
- Original profile parameter `R` is preserved; `recursion_depth_mode` is a distinct caller-supplied field.
- No equations, parameters, profile identities, namespaces or runtime objectives are changed.
- Unknown and unverified states remain explicit.

## Validation scope
The tests cover required fields (including an explicitly present depth-mode basis), analytical-fit gating, evidence requirements, authorization/implementation gates, execution outcomes, independent validation, depth-mode separation and fallback routing. The validator and JSON Schema both reject unknown properties in nested state objects. Structural success is not mathematical, empirical, security or runtime validation.

Run:
```bash
python -m the_i.profile_method_execution_contract_v0_3_91
python -m unittest discover -s tests -v
```
