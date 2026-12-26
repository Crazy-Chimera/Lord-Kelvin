# v0.3.41 — Cross-formula dependency and consistency audit

## Purpose
This increment adds a source-aware graph over the 490-entry equation registry. It records literal symbol references, candidate function-input references, candidate derivative/integral relationships, shared-state observations, and source-note tensions as distinct edge classes.

## Evidence boundary
Every edge is `UNRESOLVED_CANDIDATE`. The graph does not establish semantic identity, causal influence, derivation, equivalence, mathematical validity, profile compatibility, or conversion. Lexical matching may create false-positive candidates. Formula contracts, units, domains, codomains and dimensional status remain UNKNOWN.

## Preserved source cases
- Ω² integral definition, general memory ODE and life-specific accumulation law remain three separate formula records. Their relationship is not inferred.
- The layer evolution families Ω², ΦΩ², Γ, Π, Ψ, Θ, Ρ, Σ and ΙΩΤΑ remain separate; their distinct functions and multipliers are preserved in the underlying literal expressions.
- Σ definition `Σ = ∫ Ρ dΡ` and evolution `dΣ/dt = (1/Ρ) · dΡ/dt` retain the registry's source-note tension. No correction is applied. Under ordinary calculus, differentiating the displayed integral with respect to time would conditionally produce `Ρ · dΡ/dt`; this is a conditional mathematical comparison, not a replacement source formula.
- R, C, S, A/Α, Ω and Σ remain overloaded and namespace-sensitive.
- THE I externally supplied pathwise R is not equated with layer-local R symbols.
- Θ, Ρ and Σ depth bases remain independent; no averaging, imputation or substitution is introduced.

## Validation
The stdlib validator checks node/edge counts, unique IDs, endpoints, allowed edge kinds, evidence presence, unresolved semantic status and duplicate edges. Synthetic tests reject dangling edges, invented edge kinds and false derivation claims. CI execution is reported separately; code presence is not test success.

## Non-goals
No source PDF re-extraction, equation rewrite, objective/runtime modification, symbolic calculus, unit inference, dimensional proof, empirical validation, or profile conversion.


## v0.3.43 refinement — edge sparsity and namespace scope
The lexical graph was tightened after CI exposed a dense candidate graph. Literal-symbol edges now require an explicit scalar/derivative left-hand state and are restricted to the same source layer. Function-input edges target only same-layer function-definition left sides. Derivative/integral candidates are similarly layer-scoped. Identical edge records are deduplicated. This is a conservative false-positive reduction, not a proof of dependency. The graph remains source-literal and all edge semantics remain unresolved.


## v0.3.43 executable result
Reconstruction CI run #82 (`51920766991`) passed on commit `35319f4280b36bf09eff8aba7e513f1cea22166e`: 113 tests passed, compileall passed, graph validator returned 490 nodes, 1,704 candidate edges, 0 errors and 1,704 UNKNOWN edge semantics. This is structural validation only; candidate relations remain unresolved.
