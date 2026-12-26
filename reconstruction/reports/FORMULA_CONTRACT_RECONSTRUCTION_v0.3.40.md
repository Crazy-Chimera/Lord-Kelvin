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


## Executed CI result

GitHub Actions Reconstruction CI run **#53** (ID `51919195320`) passed on commit `df8ed1af4d6c0fc519dea84e2f00e0dc2120e9c0`.
- Python 3.11 compileall: passed.
- Standard-library unittest suite: **101 tests passed**.
- Contract validator: 0 errors.
- Profile parameter validator: 0 errors, 91 UNKNOWN.
- Occurrence type validator: 0 errors, 1,354 UNKNOWN.
- Formula contract validator: 0 errors, **490 formula contracts**, 490 UNKNOWN, 0 resolved formula types.

The successful run includes the correction from the provisional `OMEGA2.LIFE` identifier to the actual registry ID `OMEGA2.LIFE_ACCUMULATION`. All results are structural/software checks only.
