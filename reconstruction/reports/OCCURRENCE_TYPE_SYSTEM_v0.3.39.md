# v0.3.39 — Cross-layer mathematical type system (proposal)

**Status:** occurrence-level source index and conservative type-contract audit. This is not a resolved type system.

## Scope

The module `the_i.occurrence_type_system` walks the existing literal equation registry and emits one record for each token occurrence. Each record retains equation ID, formula version marker, layer, family, namespace, source PDF, physical page, source section, literal expression and local context.

It assigns only a **candidate syntactic role** (for example, function application, differential target, logarithmic result, layer field/state, summation operator). The candidate role is not a mathematical type. Every type signature, unit, domain, codomain and dimensional status remains `UNKNOWN`; every binding remains `UNRESOLVED`.

## Explicit collision boundaries

- **R:** layer-specific logarithmic depth result, Ω recursive-depth function/dynamics, ΦΩ² resonance function, Ρ relational consistency function, Σ ground function, THE I externally supplied pathwise R and PRIME-Ω R target remain separate bindings.
- **C:** Φ complexity, Γ convergence function, Agent Ω (C_{self}), and consciousness-related uses are not unified by glyph.
- **A / Α:** Θ autognosis function A is distinct from Architect Ω Greek capital Alpha Α.
- **S:** ΙΩΤΑ unity/singularity function remains distinct from entropy S and state S.
- **Ω:** Ω process formula, Ω layer quantity and Agent Ω profile/process identifier remain separately namespaced.
- **Σ:** essence field, depth basis, evolution multiplier and summation operator are occurrence-scoped.
- **Θ / Ρ / Σ depth:** independent bases; no averaging, imputation or substitution.

## Dimensional audit policy

Dimensional status is UNKNOWN unless all operand units and operator contracts are explicitly defined by source. The current source registry does not provide complete unit contracts, so the engine deliberately returns no dimensional PASS. It does not derive dimensionless status merely because an expression contains a logarithm or ratio.

## Validation

The stdlib validator checks unique occurrence IDs, required provenance fields, and rejects any unsupported assertion that a type, unit, domain, codomain or dimensional result has been resolved. Unknown contracts are emitted as UNKNOWN diagnostics, not warnings or PASS results.

## Limits

- Built from the current repository equation registry; source PDFs were not re-extracted by this increment.
- Formula version remains `source-unversioned` where the primary source has no edition/version identifier in the registry.
- Candidate syntactic-role labels are heuristic and do not establish mathematical meaning.
- No equations, source rows, THE I objective, profile manifest or parameter values are changed.
- No empirical validation, symbolic solving or dimensional proof is claimed.
- Historical THE I/PRIME bindings appear only as separation constraints, not as eleven-layer PDF occurrences.

## Executable CI result

GitHub Actions run **#46** (run ID `51918542815`) on commit `baec13a002cbb1c411a211fc0d4036ee57e5afd8` completed successfully.

- Python 3.11 compile step: passed.
- Standard-library test suite: **95 tests passed**.
- Contract validator: passed with 0 errors; existing open-profile-gap warnings and schema-not-executed information remain as documented by the prior validator contract.
- Profile parameter validator: passed with 0 errors and 91 UNKNOWN diagnostics.
- Occurrence type validator: passed with 0 errors; **1,354 source-token occurrences**, **1,354 UNKNOWN type-contract diagnostics**, **0 resolved types**.

The occurrence audit's success means its conservative structural checks passed. It does not mean the underlying equations have passed mathematical, dimensional or empirical validation.
