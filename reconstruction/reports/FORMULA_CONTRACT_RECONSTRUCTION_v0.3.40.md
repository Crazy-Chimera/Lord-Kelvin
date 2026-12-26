# Formula-Level Contract Reconstruction — v0.3.40

**Status:** audit proposal; no source equation or runtime objective changed.

## Purpose

v0.3.39 recorded individual symbol occurrences. v0.3.40 adds a formula-level envelope for every entry in the existing literal equation registry. It records source identity, a shallow syntactic profile, and explicit unknowns for mathematical contracts.

## Contract fields

Each formula records:
- literal expression, layer, family, namespace, PDF filename, physical page and source section;
- candidate relation operator and left/right expression split;
- candidate function applications, symbol occurrence sequence, derivative notation, integral signs and arithmetic operator presence;
- left/right types, input/output signatures, units, domain, codomain, operator contracts, admissibility and dimensional status.

All mathematical contract fields remain `UNKNOWN`; mathematical validity remains `NOT_ASSESSED`. The lexical profile does not establish semantic types.

## Cross-formula relationships preserved

- `OMEGA2.MEMORY_INTEGRAL` and `OMEGA2.MEMORY_ODE`: coexistence recorded; regime/derivation relationship unspecified.
- `OMEGA2.MEMORY_ODE` and life-specific memory law (when present in the registry): retained as separate formulas.
- `SIGMA.DEF` and `SIGMA.EVOLUTION`: registry source note flags a potential derivation tension under ordinary differentiation. No correction is applied.

## Validation policy

The validator checks catalogue completeness, source locators, unique formula IDs, and prevents unsupported units/types or false mathematical-validity assertions. UNKNOWN is never promoted to PASS. Dimensional analysis runs only when source-defined units and operator contracts are available; this iteration does not have enough evidence to execute it.

## Limitations

- Reads the repository equation registry; does not re-extract PDFs.
- Shallow lexical profiling only; not a full mathematical grammar or CAS.
- No symbolic derivation, dimensional proof, empirical validation, formula repair or change to THE I objective.
- The result is a structured audit envelope, not proof that any formula is mathematically well-formed or physically true.
