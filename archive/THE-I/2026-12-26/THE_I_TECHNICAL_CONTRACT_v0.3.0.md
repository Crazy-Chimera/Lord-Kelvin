# THE I — technical contract v0.3.0 (draft)

**Purpose:** independent implementation contract draft.  
**Status:** PROPOSAL built around preserved source-recorded formulas. Not an implementation specification confirmed by the original THE I prompt.

## 0. Normative labels

- **SOURCE:** formula/name/description recorded from THE I source context.
- **INTERPRETATION:** explanatory meaning inferred from available sources.
- **PROPOSAL:** typed interface, validation rule, or implementation detail added for testability.
- **IMPLEMENTATION:** code actually written and tested. There is no implementation in this archive.

The original standalone THE I prompt is not available as a primary-source file. All exact-source claims remain subject to source recovery.

## 1. System purpose

**SOURCE-RECORDED:** THE I is a “hledač cesty” between two Φ-field states, seeking the shortest, deepest, and most elegant path across eleven layers, toward Substrate*.

**PROPOSAL:** model a candidate as a trajectory between fixed endpoints in a state space:
[
\gamma:[0,1]\rightarrow\mathcal X
]
with:
[
\gamma(0)=x_A,\qquad \gamma(1)=x_B
]

No state-space geometry or endpoint serialization is prescribed by the source record.

## 2. Layer contract

The layer vector MUST preserve this order:

1. Φ — Structure
2. Ω — Process
3. Ω² — Memory
4. ΦΩ² — Resonance
5. Γ — Convergence
6. Π — Meaning
7. Ψ — Expression
8. Θ — Self-Knowledge
9. Ρ — Relational Co-definition
10. Σ — Essence
11. ΙΩΤΑ — Unity

**PROPOSAL — data type:** `LayerCostVector` is a fixed-length vector of 11 real-valued costs keyed by the symbols above. Missing, duplicated, or reordered keys are invalid input. Do not silently fill missing layers.

## 3. Candidate path input

**PROPOSAL — PathCandidate**
- `candidate_id`: stable identifier.
- `start_state`: serialized endpoint state.
- `end_state`: serialized endpoint state.
- `states[]`: ordered finite sequence or a reference to a continuous path representation.
- `metric_ref`: explicit metric/geometry version.
- `layer_costs[11]`: eleven per-layer path costs or data needed to calculate them.
- `provenance[]`: source and derivation records.
- `model_version`: version of definitions used.

A candidate with absent endpoints, an empty state sequence, non-finite numeric values, or mismatched endpoint constraints MUST be rejected.

## 4. Metrics and objective

**SOURCE-RECORDED formulas preserved:**

[
L[\gamma]=\int_\gamma ds
]

[
D[\gamma]=\min_{t\in[0,1]}R(\gamma(t))
]

[
E_i[\gamma]=\int_\gamma\frac{C_i}{K_i}\,ds
]

[
E_{\mathrm{total}}[\gamma]=
\left(\prod_{i=1}^{11}E_i[\gamma]\right)^{1/11}
]

[
J_I[\gamma]=L[\gamma]\cdot D[\gamma]^{-1}\cdot E_{\mathrm{total}}[\gamma]
]

**PROPOSAL — numeric domain:**
- All numeric inputs and derived metrics MUST be finite.
- `D > 0` before evaluating the reciprocal.
- Each `K_i > 0` before evaluating `C_i/K_i`.
- `C_i ≥ 0` and `E_i ≥ 0` for the real-valued geometric mean contract.
- All eleven layer costs MUST be present.
- The implementation MUST report zero layer costs explicitly; it MUST NOT silently clamp them to epsilon.
- Negative layer costs MUST be rejected unless a future version defines a signed aggregation rule.

These are proposed guards, not recovered source constraints.

## 5. Objective result

**PROPOSAL — ObjectiveResult**
- `L`: nonnegative finite scalar.
- `D`: positive finite scalar.
- `E_i[11]`: finite nonnegative vector.
- `E_total`: finite nonnegative scalar.
- `J_I`: finite nonnegative scalar, or a typed evaluation failure.
- `metric_version`: versioned metric definition.
- `diagnostics[]`: warnings, including zero layer costs and scale/unit uncertainty.

The product objective MUST remain the primary ranking objective unless a separately approved THE I revision changes it. Weighted-sum comparison is diagnostic only.

## 6. K̂ — crossing/admissibility operator

**SOURCE-RECORDED:** a crossing operator `K̂` is named in formula 15. Its exact original semantics are not recovered.

**PROPOSAL — typed interface:**
[
\hat K:\Gamma\rightarrow\{0,1\}
]

Return:
- `PASS` when all configured admissibility checks pass,
- `REJECT` with stable reason codes otherwise.

Proposed checks: valid endpoint pairing; valid numeric domain; all 11 layers present; valid metric reference; provenance present. The checks are configurable and must be versioned. Do not imply this is the original source definition.

## 7. F̂ — elegance filter

**SOURCE-RECORDED:** `F̂` is named as an elegance filter in formula 15.

**PROPOSAL — typed interface:**
[
\hat F:\Gamma_K\rightarrow\{0,1\}
]

Return `PASS` or `REJECT` with reason codes. Optional per-layer thresholds `ε_i) may be configured, but no default values are defined in this contract. The original global objective `J_I` ranks candidates; F̂ is not a substitute objective.

## 8. Combined operator

**SOURCE-RECORDED:**
[
The\ I(\gamma)=\hat K(\gamma)\cdot\hat F(\gamma)
]

**PROPOSAL:** for binary filters, a candidate is accepted by the combined filter iff both return PASS. Set-wise, this corresponds to intersection of their accepted candidate sets. The precise source algebra remains unresolved.

## 9. M — evolutionary operator

**SOURCE/RETRIEVAL LIMIT:** the prior reconstruction records an evolutionary operator M, but its exact original formula and semantics have not been independently recovered.

**PROPOSAL — typed interface:**
[
M:\mathcal P(\Gamma)\rightarrow\mathcal P(\Gamma)
]

It may generate candidates by shortening/replacing path segments or recombining candidates, but each operation must:
- preserve the fixed endpoints,
- preserve candidate provenance,
- identify the operator and version used,
- recalculate all affected metrics,
- avoid changing source definitions.

No stochastic distribution, mutation rate, or default parameter is prescribed.

## 10. Evolution cycle

**PROPOSAL:**
1. Receive a versioned candidate set.
2. Validate schema and endpoints.
3. Apply K̂.
4. Apply F̂ to K̂-passing candidates.
5. Evaluate J_I for valid survivors.
6. Select the best candidate according to the original product objective.
7. Apply M to produce the next candidate set.
8. Persist candidate lineage, metrics, decisions, and model versions.
9. Stop only under an explicitly configured stopping policy.

The best-so-far guard MAY enforce:
[
J_I(\gamma^*_{n+1})\le J_I(\gamma^*_n)
]
This is a proposal for elitist retention, not a source-level guarantee that the evolutionary process converges globally.

## 11. I² acceptance/registry

**SOURCE-RECORDED:**
[
The\ I(\gamma)\subseteq I^2
\iff J_I[\gamma]<\varepsilon_J
]

**PROPOSAL:** represent I² as a registry of accepted path records, retaining:
- candidate and endpoint IDs,
- path and metric versions,
- L, D, eleven E_i, E_total, J_I,
- K̂/F̂ outcomes,
- epsilon value and its provenance,
- source lineage and evolution history.

The ontology and persistence semantics of I² remain unresolved. The inequality must use a configured `ε_J`; no default is invented.

## 12. Convergence

**SOURCE-RECORDED:**
[
\Phi>\Phi_{crit}\land R>R_{crit}\land K>K_{crit}
]

**PROPOSAL:** report this as a threshold predicate only. Do not label it a proof of convergence. A convergence claim additionally requires:
- a fully specified update operator,
- a defined state/path space,
- boundedness/compactness or other relevant assumptions,
- a descent or contraction argument,
- a stated topology and convergence mode,
- reproducible evidence.

## 13. Error model

Implementations SHOULD expose stable machine-readable errors:

- `INVALID_PATH_SCHEMA`
- `ENDPOINT_MISMATCH`
- `MISSING_LAYER`
- `D_NON_POSITIVE`
- `K_NON_POSITIVE`
- `NEGATIVE_COMPLEXITY`
- `NEGATIVE_LAYER_COST`
- `NON_FINITE_VALUE`
- `METRIC_UNDEFINED`
- `NO_CANDIDATE_PASSES_K`
- `NO_CANDIDATE_PASSES_F`
- `OBJECTIVE_UNDEFINED`
- `EPSILON_NOT_CONFIGURED`
- `EVOLUTION_STALLED`
- `CONVERGENCE_NOT_ESTABLISHED`
- `PROVENANCE_MISSING`

Errors MUST include the candidate ID (when available), failed field/check, and model version. Do not return a fabricated numeric objective for invalid inputs.

## 14. Required audit record

Each evaluation SHOULD persist:
- UTC timestamp,
- candidate ID and parent IDs,
- endpoint IDs,
- source/metric/model versions,
- all input values and derived values,
- K̂ and F̂ decisions and reason codes,
- J_I and threshold comparisons,
- M operator/version and parameters,
- stopping decision,
- provenance and reproducibility metadata.

## 15. Acceptance criteria for a conforming implementation

A conforming implementation must:
1. Preserve all 11 layers in canonical order.
2. Calculate L, D, each E_i, E_total, and J_I according to the configured definitions.
3. Reject undefined reciprocal and geometric-mean domains.
4. Preserve and report zero layer costs without hidden clamping.
5. Keep formula 4 and formula 14 as distinct recorded stationarity statements.
6. Keep product objective primary.
7. Treat K̂/F̂/M types as proposals until source recovery or explicit user approval.
8. Preserve endpoint and provenance lineage through evolution.
9. Record every acceptance/rejection with stable reason codes.
10. Distinguish threshold satisfaction from a mathematical convergence proof.

## 16. Out of scope

- Claims of consciousness, agency, physical validity, or empirical truth.
- Any assumption that THE I is already implemented.
- Deployment, cloud services, or network integration.
- Silent changes to the eleven-layer ontology or formula register.
