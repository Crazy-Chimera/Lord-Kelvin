# THE I v0.3.8 — DEPTH-AWARE METRIC PROVIDER
**Status:** Approved design specification; implementation pending source-tree recovery.  
**Date:** 2026-12-26

## 1. Purpose

Introduce a provenance-aware boundary between recursive-depth evidence and the original THE I path objective. The provider must report not only a numeric value, but also its origin, completeness, validity, and admissibility for objective evaluation.

This version does not redefine the source theory or change the original objective.

## 2. Preserved invariants

1. The original objective remains
   `J_I[γ] = L[γ] · (1 / D[γ]) · E_total[γ]`.
2. Externally supplied `R` remains the only depth input to this original objective, as recorded for v0.3.7.
3. Θ, Ρ, and Σ remain distinct evidence bases.
4. No automatic averaging, conversion, substitution, or imputation across bases.
5. Incomplete evidence must remain explicitly incomplete.
6. No clamping, absolute-value conversion, or artificial offset to force an invalid depth into the objective.
7. Software validation must not be described as empirical or physical validation.

## 3. Proposed interface model

The following are proposed implementation contracts, not source equations:

### Depth provenance
Each depth observation should carry:
- `value`: finite numeric value or explicit absence;
- `basis`: external objective R, Θ, Ρ, or Σ evidence;
- `source_id`: stable source/document reference or external-input identifier;
- `definition_id`: exact definition/version used;
- `state_id`: path state to which the observation belongs.

### Metric evaluation record
A result should carry:
- path length `L`;
- selected depth basis;
- computed minimum depth `D`, if complete;
- evidence completeness;
- finite/domain checks;
- `D > 0` check;
- objective admissibility;
- objective value only when admissible;
- machine-readable rejection reasons.

Names and concrete Python types should be aligned with the actual v0.3.7 code when that source tree is recovered.

## 4. Admissibility contract

The provider may mark the original objective admissible only when all conditions hold:

- every required path state has the selected external R observation;
- all observations are finite;
- the path is non-empty and the path-length input is valid under the established THE I contract;
- the resulting `D = min(R_i)` is finite and strictly positive;
- the elegance input is present and satisfies its already-established contract.

If any condition fails, return a structured invalid/incomplete evaluation with no objective value. Do not silently substitute another depth basis.

The precise policy for `L = 0`, negative path length, and the domain of `E_total` must be checked against the existing source code and source documents before finalizing implementation. This specification intentionally does not invent those contracts.

## 5. Formula boundary

For complete external R evidence:
`D_R(γ) = min { R(s_i) : s_i ∈ γ }`

When admissible:
`J_I[γ] = L[γ] · E_total[γ] / D_R[γ]`

When `D_R ≤ 0`, missing, or non-finite, the original objective is not evaluated. This is a conservative software guard, not a resolution of the underlying theoretical question about the sign/domain of R.

## 6. Required tests

- complete positive external R evidence;
- missing observation at first, middle, and final path state;
- empty path;
- non-finite R (NaN, +∞, -∞);
- zero and negative minimum R;
- Θ/Ρ/Σ evidence present while external R is absent — must not be substituted;
- multiple basis records — no cross-basis aggregation;
- provenance and definition identifiers survive evaluation;
- invalid input produces explicit reasons and no numeric objective;
- regression tests preserve v0.3.7 behavior.

## 7. Validation report requirements

Record exact commands, environment, test count, pass/fail status, and commit SHA. A test report must not claim physical validation. Do not reuse the previous v0.3.7 count as evidence for v0.3.8.

## 8. Implementation dependency

The v0.3.7 source tree and tests must be recovered or supplied before implementation. The previous chat record describes the module and reported test outcome, but does not contain the actual Python source files. Reconstructing the implementation from names alone would risk breaking compatibility.

## 9. Next stage

v0.3.9 — MULTI-LAYER ELEGANCE EVALUATOR:
- independently evaluate all eleven elegance components;
- audit scale compatibility and aggregation assumptions;
- determine whether a geometric mean is defined for the actual component domains;
- explicitly handle missing, zero, negative, and non-finite values;
- retain per-component provenance;
- never silently normalize unlike constructs.
