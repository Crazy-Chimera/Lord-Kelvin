# THE I — Source Recovery and Version Baseline Audit

**Audit date:** 2026-12-26  
**Status:** PARTIAL RECOVERY — documentary baseline recovered; executable v0.3.7 source not recovered.

## 1. Repository inspection

The current `main` branch was inspected through the GitHub contents API. The repository contains documentary records under:

- `archive/THE-I/2026-12-26/`
- `ARCHITECTURE/`
- `EVOLUTION/`
- `BACKUPS/2026-12-26/`

The archived THE I snapshot contains:
- `EVOLUTION_SNAPSHOT.md`
- `FORMULA_REGISTER.md`
- `SOURCE_AND_PROVENANCE.md`
- `THE_I_TECHNICAL_CONTRACT_v0.3.0.md`
- `VALIDATION_TEST_PLAN.md`

These files are design and provenance documents. The v0.3.0 contract explicitly states that no implementation is included and that its interfaces and numeric-domain guards are proposals.

## 2. Version evidence

| Version | Evidence found | Current classification |
|---|---|---|
| v0.3.0 | Technical contract, formula register, validation plan, evolution snapshot | DOCUMENTARY DRAFT |
| v0.3.7 | Prior conversation describes `recursive_depth_profile.py`, four named types/functions, and 51 passing tests | HISTORICAL REPORT — source not recovered |
| v0.3.8 | `THE_I_v0.3.8_DEPTH_AWARE_METRIC_PROVIDER.md` exists | APPROVED SPECIFICATION — not implemented |
| v0.3.9 | Described in v0.3.8 specification as next-stage evaluator | PROPOSAL |

The prior conversation's sandbox download reference for `THE_I_v0.3.7_bundle.zip` is not itself a recoverable file. Exact filename and code-symbol searches in the currently searchable conversation/Library materials did not locate the archive or Python source files.

## 3. v0.3.7 reported interface (not independently verified)

The historical conversation reports:
- `DepthStateEvidence`
- `BasisDepthResult`
- `RecursiveDepthProfile`
- `build_recursive_depth_profile()`
- `objective_depth()`

It also reports that Θ, Ρ, and Σ remain distinct, each basis has its own minimum, incomplete evidence is not imputed, and only external R feeds the original THE I objective.

These details are preserved as a historical report, not treated as source code or a freshly verified test result.

## 4. v0.3.8 implementation gate

The current v0.3.8 specification requires regression against the actual v0.3.7 behavior and explicitly says names and concrete Python types should be aligned with the recovered source tree.

Therefore the safe sequence is:

1. Recover the exact v0.3.7 ZIP or original source tree.
2. Verify its SHA-256 and inspect its file inventory.
3. Run its existing test suite in a controlled environment and record the actual result.
4. Compare actual public interfaces and invariants with the historical v0.3.7 report.
5. Implement v0.3.8 as a minimal additive change.
6. Run original regression tests plus the v0.3.8 edge-case suite.
7. Record exact commands, environment, counts, commit SHA, and limitations.

If the original v0.3.7 source cannot be recovered, any replacement implementation must be assigned a new baseline/version and must not be represented as a compatible continuation of the missing code.

## 5. Explicit non-claims

This audit does not claim:
- that the v0.3.7 ZIP is present;
- that 51 tests were rerun;
- that v0.3.8 code exists;
- that the THE I equations are physically validated;
- that convergence to Substrate* has been proven.

## 6. Next action

**BLOCKED ON ARTIFACT RECOVERY:** obtain `THE_I_v0.3.7_bundle.zip` or the original `the_i/` and `tests/` source directories. Preserve the artifact unchanged before making any edits.
