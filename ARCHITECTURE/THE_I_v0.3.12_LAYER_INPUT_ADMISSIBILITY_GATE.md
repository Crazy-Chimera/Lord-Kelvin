# THE I v0.3.12 — Layer Input Admissibility Gate

**Date:** 2026-12-26  
**Status:** PROPOSED IMPLEMENTATION CONTRACT; documentation-only.  
**Compatibility:** No claim of compatibility with unrecovered v0.3.7.  
**Purpose:** Define when a layer record may be stored, inspected, compared, or passed to a numeric objective without inventing missing measurement semantics.

## 1. Decision

The eleven-layer registry is permitted as a **typed, provenance-bearing semantic registry**. It is not yet permitted as an eleven-number measurement vector.

v0.3.12 introduces two independent gates:

1. **Registry validity gate** — permits a source-backed layer record to be stored and queried even when measurement is incomplete.
2. **Numeric admissibility gate** — permits a value to enter a calculation only when its identity, domain, units, normalization, acquisition method, calibration, uncertainty, temporal/spatial support, and provenance are all sufficiently specified for that calculation.

A record can pass Gate 1 and fail Gate 2. That is the expected current state for all eleven source layers.

## 2. Typed record model

The following is a proposed software contract, not original terminology from the PDFs.

### 2.1 Required identity

Every record MUST include:
- `layer_id`: one of `PHI`, `OMEGA`, `OMEGA2`, `PHI_OMEGA2`, `GAMMA`, `PI`, `PSI`, `THETA`, `RHO`, `SIGMA`, `IOTA`;
- `source_glyph`: exact glyph as printed in the source;
- `source_document`: exact source filename/title;
- `source_pages`: one or more page references;
- `semantic_role`: source-grounded description;
- `provenance_status`: `PRIMARY_PDF`, `PROJECT_CHAT_SNAPSHOT`, `SECONDARY_SUMMARY`, or `PROPOSAL`.

The machine identifier `RHO` preserves the body glyph Ρ and the filename discrepancy. It does not normalize the source title.

### 2.2 Equation record

An equation record MUST keep separate:
- `source_text`: immutable transcription, including ambiguity;
- `normalized_text`: nullable; only populated after verified transcription;
- `equation_status`: `SOURCE_RECORDED`, `TYPOGRAPHY_UNRESOLVED`, `CONFLICTED`, `PARTIALLY_SPECIFIED`, or `PROPOSAL`;
- `interpretation_note`: explicitly labelled interpretation, never substituted for source text;
- `source_locator`: page/section and, where possible, exact visual evidence.

A source equation with unresolved superscript grouping must remain `TYPOGRAPHY_UNRESOLVED`. A pair of inconsistent source equations must remain `CONFLICTED`. The system MUST NOT auto-correct, algebraically simplify, infer parentheses, or select a preferred version.

### 2.3 Measurement contract

The measurement object MUST contain the following fields, each either a value with provenance or an explicit null plus an open issue:

| Field | Required meaning |
|---|---|
| `quantity_identity` | Fully qualified variable identity; no bare overloaded glyphs |
| `domain` | Allowed values and excluded/singular values |
| `unit` | Unit/dimension or explicit `DIMENSIONLESS` with evidence |
| `normalization` | Reference scale and transformation, or explicit `NONE` with rationale |
| `acquisition_method` | Reproducible procedure that obtains observations |
| `calibration` | Reference standard and calibration procedure |
| `uncertainty_model` | Measurement uncertainty and propagation policy |
| `support` | Spatial region, temporal window, sampling resolution, and reference population as applicable |
| `missingness_policy` | Rules for absent observations; no silent imputation |
| `provenance` | Source, version, page, instrument/data origin, and transformation chain |

The fields are not interchangeable. For example, a dimensionless formula does not establish a measurement method; a stated range does not establish calibration.

### 2.4 Dependency contract

Each record MUST identify:
- `input_dependencies[]`: fields directly used in its source formula;
- `derived_from[]`: upstream layers or quantities from which it is computed;
- `co_definition_edges[]`: mutual/relational definitions;
- `synthesis_role`: `BASE`, `DERIVED`, `SYNTHESIS`, `RELATIONAL`, `GROUND`, or `WHOLE_SYSTEM`.

Dependencies are not proof of causal direction. The graph records what the source formula/prose says and must preserve co-definition edges separately from directed computational dependencies.

## 3. Two-stage admissibility algorithm

### Gate 1 — Registry validity

A layer record passes registry validity only if:
1. its canonical ID is in the eleven-layer registry;
2. source glyph, source document, and page locator are present;
3. semantic role and provenance status are present;
4. source equation text is preserved verbatim or the record explicitly states that no equation was located;
5. unresolved conflicts and typography are represented as issues, not silently resolved;
6. every dependency points to a registered identifier or a fully qualified external quantity.

Passing Gate 1 allows storage, browsing, provenance queries, dependency visualization, and qualitative reasoning. It does **not** allow numeric evaluation.

### Gate 2 — Numeric admissibility

A quantity may enter a numerical operation only if all applicable conditions hold:
1. identity is unambiguous and namespace-qualified;
2. its source equation is transcription-verified or it is explicitly labelled as a proposal;
3. its mathematical domain is declared and the observed value is inside it;
4. units are known and dimensionally compatible with every operation;
5. normalization is explicit where heterogeneous values are combined;
6. acquisition and calibration methods are reproducible;
7. uncertainty is recorded or a justified deterministic-source exception is documented;
8. spatial/temporal support matches the operation's requirements;
9. missingness and non-finite handling are explicit;
10. all upstream dependencies required for the calculation are themselves admissible;
11. no unresolved source conflict affects the calculation;
12. the calculation has a versioned numerical policy (precision, tolerances, solver, and reproducibility).

If any applicable condition fails, return a structured BLOCKED result with reason codes. Never coerce, impute, clip, substitute, or drop a layer to force a result.

## 4. Status vocabulary

Use these statuses independently; do not compress them into one ambiguous boolean.

### 4.1 Source status
- `PRIMARY_SOURCE_LOCATED`
- `SECONDARY_CONTEXT_ONLY`
- `SOURCE_NOT_RECOVERED`
- `PROPOSAL_ONLY`

### 4.2 Equation status
- `SOURCE_RECORDED`
- `TYPOGRAPHY_UNRESOLVED`
- `CONFLICTED`
- `PARTIALLY_SPECIFIED`
- `PROPOSAL`

### 4.3 Measurement status
- `CONCEPT_ONLY`
- `FORMULA_ONLY`
- `MEASUREMENT_PARTIAL`
- `MEASUREMENT_READY`

### 4.4 Calculation status
- `NOT_REQUESTED`
- `ADMISSIBLE`
- `BLOCKED`
- `INVALID_INPUT`

A layer may simultaneously be `PRIMARY_SOURCE_LOCATED`, `SOURCE_RECORDED`, `FORMULA_ONLY`, and `BLOCKED` for numeric use. This is not contradictory.

## 5. Initial eleven-layer registry assessment

This table is a conservative summary of the reviewed source PDFs and existing v0.3.10/v0.3.11 audits. It is not an empirical assessment.

| ID | Role | Source/formula state | Measurement state | Numeric layer aggregation |
|---|---|---|---|---|
| PHI | Base relational structure | Source located; formula stated | MEASUREMENT_PARTIAL | BLOCKED |
| OMEGA | Dynamic process | Source located; formula stated; domain/units unresolved | MEASUREMENT_PARTIAL | BLOCKED |
| OMEGA2 | Accumulated history | Source located; integral/decay relation unresolved | MEASUREMENT_PARTIAL | BLOCKED |
| PHI_OMEGA2 | Derived resonance | Source located; dimensional normalization and function domain unresolved | FORMULA_ONLY | BLOCKED |
| GAMMA | Derived convergence | Source located; superscript typography unresolved | FORMULA_ONLY | BLOCKED |
| PI | Derived meaning | Source located; superscript typography and operational scale unresolved | FORMULA_ONLY | BLOCKED |
| PSI | Synthesis | Source located; superscript typography and operational scale unresolved | FORMULA_ONLY | BLOCKED |
| THETA | Reflexive synthesis | Source located; operational measurement unresolved | FORMULA_ONLY | BLOCKED |
| RHO | Relational co-definition | Source located; operator/indexing incomplete | MEASUREMENT_PARTIAL | BLOCKED |
| SIGMA | Ground/potential | Source located; integral and derivative conflict | CONCEPT_ONLY / FORMULA_ONLY | BLOCKED |
| IOTA | Whole-system unity | Source located; integral domain/measure unspecified | FORMULA_ONLY | BLOCKED |

**Important:** this table does not mean that no later source could supply additional definitions. It states only that the inspected primary PDFs do not currently satisfy Gate 2.

## 6. Special THE I objective gates

The original path objective remains recorded as:

`L[γ]=∫γ ds`  
`D[γ]=min_t R(γ(t))`  
`E_i[γ]=∫γ(C_i/K_i)ds`  
`E_total[γ]=(∏_{i=1}^{11}E_i[γ])^{1/11}`  
`J_I[γ]=L[γ]·(1/D[γ])·E_total[γ]`

The following constraints remain mandatory:

- Only the externally supplied recursive-depth basis may feed the original objective, per the recovered historical v0.3.7 behavior record.
- Θ, Ρ, and Σ depth ratios remain separate diagnostic bases; no averaging, conversion, or substitution.
- `D>0` is required for `1/D`; negative log-ratio values remain valid diagnostics but cannot be silently clamped.
- The eleven `C_i/K_i` cost terms are not established by similarly named consciousness constructs or convergence functions.
- The eleven-component geometric mean remains blocked until all components have admissible, commensurate definitions and the dependency/double-counting policy is justified.
- `L), `D), and `E_total` must have a dimensionally coherent objective contract before a numeric score is reported.

This document does not modify the objective or claim that its formulas were all present in the unrecovered original prompt.

## 7. Required reason codes

Implementations SHOULD use stable reason codes, including:

- `SOURCE_LOCATOR_MISSING`
- `SOURCE_EQUATION_UNVERIFIED`
- `EQUATION_TYPOGRAPHY_UNRESOLVED`
- `SOURCE_EQUATIONS_CONFLICT`
- `VARIABLE_NAMESPACE_AMBIGUOUS`
- `DOMAIN_UNDECLARED`
- `DOMAIN_VIOLATION`
- `UNIT_UNDECLARED`
- `UNIT_MISMATCH`
- `NORMALIZATION_MISSING`
- `ACQUISITION_METHOD_MISSING`
- `CALIBRATION_MISSING`
- `UNCERTAINTY_MODEL_MISSING`
- `SUPPORT_MISMATCH`
- `DEPENDENCY_NOT_ADMISSIBLE`
- `MISSINGNESS_POLICY_MISSING`
- `NONFINITE_VALUE`
- `OBJECTIVE_DEPTH_NOT_POSITIVE`
- `LAYER_COST_PAIR_UNDEFINED`
- `AGGREGATE_SCALE_INCOMPATIBLE`
- `DEPENDENCY_DOUBLE_COUNTING_UNRESOLVED`
- `LEGACY_BASELINE_NOT_RECOVERED`

A blocked result MUST report every applicable reason code, not just the first failure.

## 8. Acceptance test matrix (specification-level)

These are required future tests. They are not represented as executed tests.

| Test | Input condition | Expected result |
|---|---|---|
| A01 | Valid source metadata, missing calibration | Gate 1 PASS; Gate 2 BLOCKED |
| A02 | Source equation with unresolved exponent grouping | Gate 1 PASS; Gate 2 BLOCKED for dependent calculation |
| A03 | Conflicting Σ equations | Preserve both; Gate 2 BLOCKED for Σ-dependent calculation |
| A04 | Same bare symbol R used for depth and resonance | Reject unqualified binding; require namespace |
| A05 | Γ convergence function C mapped to THE I cost C_i | Reject namespace substitution |
| A06 | Derived layer with inadmissible upstream input | BLOCKED with dependency reason |
| A07 | Missing layer observation in eleven-way aggregate | BLOCKED; no omission or imputation |
| A08 | Heterogeneous units in aggregate | BLOCKED with UNIT_MISMATCH |
| A09 | All eleven records semantically valid but measurement incomplete | Registry PASS; numeric aggregate BLOCKED |
| A10 | External depth complete and positive; diagnostics incomplete | Original depth gate may pass; diagnostics do not substitute |
| A11 | External depth minimum is zero or negative | Objective depth BLOCKED |
| A12 | Complete numeric inputs but no uncertainty/provenance chain | BLOCKED unless a documented deterministic exception applies |

## 9. Implementation boundary and release decision

v0.3.12 is a contract specification only. No runtime code, source equation, objective formula, or v0.3.7 interface has been changed.

The next safe engineering increment is a validator that implements Gate 1 and emits Gate 2 reason codes without computing layer values. That validator can be tested using synthetic fixtures. A numerical layer evaluator must remain a later, separately gated increment.

**Release decision:** semantic registry permitted; numeric eleven-layer aggregation and production THE I score remain BLOCKED. The unrecovered v0.3.7 source baseline remains an independent compatibility blocker.
