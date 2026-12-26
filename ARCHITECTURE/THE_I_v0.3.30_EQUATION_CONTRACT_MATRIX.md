# THE I v0.3.30 — EQUATION CONTRACT MATRIX & SYMBOLIC VALIDATION PLAN

**Date:** 2026-12-26  
**Baseline:** recorded v0.3.29; repository test contract expects 490 records across eleven layer IDs.  
**Status:** proposal-only contract projection; no equation, runtime, API, or source transcription changed.

## 1. Purpose and evidence boundary

v0.3.30 turns the v0.3.29 contract schema into a per-record matrix projection. It uses the literal registry as the sole row source. It does not infer physical units, domains, codomains, regularity, parameter ranges, integration measures, initial data, or cross-layer equivalences.

The generator is `reconstruction/the_i/equation_contract_matrix_proposal.py`. It reads `EQUATIONS` and creates exactly one contract record per registry record when called. Its fields preserve the original equation ID, layer, family, literal expression, PDF filename, page, section, namespace, transcription/interpretation status, and notes. Every unavailable contract value is explicitly `UNKNOWN_NOT_STATED_IN_REGISTRY`.

The generator is proposal-only and is not imported by the runtime package entry point. It does not evaluate formulas, use `eval`, normalize notation, call SymPy, or rewrite the source registry.

## 2. Contract matrix schema

| Field | Matrix rule |
|---|---|
| equation_id / layer_id / family | copied from registry |
| source_literal | copied byte-for-character from registry expression |
| source_locator | PDF filename, physical page, section |
| namespace | copied from registry; no glyph-based merging |
| transcription_status / interpretation_status | copied from registry |
| mathematical_type | family-level provisional label; UNKNOWN where no safe family mapping exists |
| domain / codomain | UNKNOWN unless a source-backed contract is later added |
| base_dimensions | UNKNOWN; never inferred from symbol names |
| regularity | UNKNOWN |
| symbol_bindings | UNKNOWN; namespace alone is not a full binding |
| parameter_contract | UNKNOWN |
| measure_contract | UNKNOWN |
| initial_boundary_data | UNKNOWN |
| dependency_contract | UNKNOWN |
| audit_findings | explicit D-01…D-12 references only |
| contract_status | BLOCKED for identified hard blockers; PARTIAL_CONTRACT for audited but incomplete families; otherwise SOURCE_ONLY |

The family-level mathematical type is a classification aid, not a proof of type correctness. The matrix intentionally distinguishes an unknown field from a dimensionless or empty field.

## 3. Status semantics

- **SOURCE_ONLY:** faithful transcription exists; required formal contract has not been established.
- **PARTIAL_CONTRACT:** an audit has identified relevant requirements or conditional constraints, but one or more required fields remain unknown.
- **BLOCKED:** the cited source pair or expression cannot pass the current mathematical gate under the stated ordinary interpretation. A source clarification or explicit alternative semantics is required.
- **DIMENSIONALLY_CONSISTENT_CONDITIONALLY / READY_FOR_SYMBOLIC_CHECK:** not assigned automatically by this projection. Promotion requires a reviewed, source-backed contract and reproducible checks.

The matrix marks `SIGMA.DEF`, `SIGMA.EVOLUTION`, `IOTA.DEF`, and `RHO.EVOLUTION` as BLOCKED under the specific v0.3.29 audit interpretation. This does not declare the underlying theory false; it identifies missing or conflicting formal semantics. Other rows remain SOURCE_ONLY or PARTIAL_CONTRACT.

## 4. Prioritized D-01…D-12 integration

| Finding | Scope | Validation requirement / blocker |
|---|---|---|
| D-01 | Ω process-rate, depth function and depth dynamics | Distinguish alpha roles; verify dimensions of relative-rate product and growth law; declare time scale. |
| D-02 | Ω² accumulation integral and damped ODE | Define x,t domains, initial data, λ units and whether integral/ODE describe one or different regimes. |
| D-03 | Local/background recursive-depth ratios | Same type and dimensions, strictly positive values, comparable calibration and domain. Keep layer namespaces separate. |
| D-04 | ΦΩ² resonance denominator | Explicitly resolve exponent grouping; homogeneous denominator terms; compatible numerator/denominator type. |
| D-05 | Γ, Π, Ψ, Θ composite functions | Preserve extracted superscript strings literally; establish grouping and homogeneous sums from source evidence. |
| D-06 | Logistic-like growth and feedback laws | Establish state dimensions, maxima, parameter units, and dimensions of every additive forcing term. |
| D-07 | Σ integral/evolution pair | Under ordinary calculus, `Σ=∫Ρ dΡ` differentiates to `Ρ·dΡ/dt`, not the printed reciprocal form. Source clarification required. |
| D-08 | Tenfold ΙΩΤΑ integral | Specify ten domains, measures, integrability, dependence assumptions, normalization and boundary data. |
| D-09 | ΙΩΤΑ evolution | If ΙΩΤΑ is dimensionless and t is physical time, provide a rate scale for the dimensionless `(1−ΙΩΤΑ)` term. |
| D-10 | Entropy `S=−k_B·I·ln(I)` | Define positive dimensionless I and distinguish information, entropy and singularity namespaces. |
| D-11 | Field/operator/tensor equations | Define metric, signature, dimension, index conventions, operators, tensor ranks, action and variation rules. |
| D-12 | Ρ co-definition and evolution | Formalize mutual relation arrow, index sets, derivative meanings, summation bounds, codomain and regularity. |

These are audit findings, not source rewrites. The source expressions remain unchanged in the registry.

## 5. Symbolic validation plan

### Gate A — structural registry checks
1. Unique `equation_id`; exact index equality between sequence and mapping.
2. Eleven expected layer IDs; nonempty literal, PDF, page, section and namespace.
3. No `undefined` placeholder; no missing source locator.
4. Matrix record count equals the registry count at generation time.
5. Every matrix `source_literal` and locator equals its registry counterpart exactly.

### Gate B — safe parsing
1. Parse only an explicit whitelist of unambiguous arithmetic expressions and approved function calls.
2. Treat extracted source strings with ambiguous superscripts, operators, indices, arrows, functional derivatives or field notation as opaque literals.
3. Never use Python `eval`, `exec`, dynamic imports from source text, or automatic algebraic simplification to reinterpret source notation.
4. Parser output is a separate derived artifact and must retain source text and parser version.

### Gate C — dimension algebra
Use a small immutable dimension vector (for example integer/rational exponents over explicitly declared base dimensions) or SymPy's dimensional system behind an adapter. No symbol receives a unit by guesswork. Addition requires equal dimensions; multiplication adds exponent vectors; division subtracts them; powers multiply them; derivatives subtract the independent-variable dimension; integrals add the measure dimension. Logarithms and exponentials require a positive dimensionless argument.

### Gate D — domain and regularity
Check positivity for logarithm arguments and denominators, nonzero divisors, finite ranges where source requires them, differentiability for derivatives, integrability for integrals, and compatibility of field/function domains. Unknown preconditions yield INDETERMINATE, not PASS.

### Gate E — calculus consistency
Compare source-declared integral/derivative pairs only after their interpretation is explicit. For Σ, keep the source pair unchanged and emit the conditional ordinary-calculus mismatch as an audit result. Do not silently substitute the derivative of the integral.

### Gate F — release decision
Only a human-reviewed contract with no unresolved ambiguity can be promoted to READY_FOR_SYMBOLIC_CHECK. A symbolic PASS is a formal consistency result under declared assumptions, not physical or empirical validation.

## 6. Reproducibility and acceptance

- Generator input: current `reconstruction/the_i/equation_registry.py` import graph.
- Output: deterministic tuple of dictionaries; optional UTF-8 JSON export via explicit `export_json(path)`.
- Environment: repository Python package context; record Python and parser/SymPy versions when parser work is added.
- Acceptance: one row per source record; exact locator/literal preservation; explicit UNKNOWN values; no duplicate IDs; eleven-layer coverage; no runtime import path; no formula rewrite.
- Validation not performed in this documentation commit: Python tests, compileall, matrix generation, symbolic parsing, numerical solving and empirical tests.

## 7. Next work

v0.3.31 should add a reviewed symbol-binding dictionary and a first whitelist parser for only the simplest unambiguous scalar forms. Start with a small, source-backed subset; do not parse all 490 records indiscriminately.
