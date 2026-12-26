# v0.3.36 — Profile parameter compatibility and origin-chat audit

**Date:** 2026-12-26  
**Audited base:** v0.3.35 HEAD 7a1d294acf8ffdc63396877e60abfda8a321fa0a  
**Status:** source-aware architecture audit; not mathematical or empirical qualification.

## 1. Evidence scope

Compared the 10 records in reconstruction/the_i/profile_manifest_proposal.json, the interface schema, dependency graph and lifecycle proposals, BACKUPS/2026-12-26/CHAT_CONTEXT_AND_STATE.md, and the two early Project snapshots:
- Připojení k repozitáři (1).txt
- Větev · Připojení k repozitáři (1).txt

Important limitation: CHAT_CONTEXT_AND_STATE.md is a curated conversation/state backup, not a verbatim export of every message in the first two chats. The two TXT files preserve particular turns, not complete transcripts. This is the deepest comparison supported by available artifacts; it is not a complete word-for-word audit of unavailable chat history.

## 2. Inventory of all ten profile records

The manifest's ten records are not ten equivalent executable profiles. Six are conceptual/system profiles, one is the eleven-layer theory stack, and three are THE I version milestones.

| Profile | Role | Parameters / defining relations | Compatibility result |
|---|---|---|---|
| Φ Theory (phi_theory) | Foundational field/relationship theory | Φ field; K, C, E; master equation; PRIME's Φ=1.00 target appears in the early backup but is not a universal Φ field value | PARTIAL. Φ=1.00 is a target, not a typed runtime value. K/C/E domains, units and master-equation operators remain unresolved. Do not bind PRIME's target Φ to every Φ-theory field. |
| Agent Ω (agent_omega) | Collective-computation architecture | C_self(t)=C_self(0)+∫F(C_self(τ),Ω(τ))dτ; perception→reflection→rule proposal→approval/execution→feedback | PARTIAL. The state-dependent rule cycle matches the profile purpose. C_self, F, Ω argument types, time units, governance and rollback remain unformalized. Ω=.88 is a PRIME design target, not automatically Agent Ω runtime input. |
| THE I (the_i) | Candidate-path evaluator | L[γ], D[γ]=min_t R(γ(t)), E[γ]=∫γ(C/K)ds, J_I=L·(1/D)·E_total; external R; D>0 | CONDITIONAL. The earliest backup also describes an eleven-component elegance vector and proposed geometric-mean aggregate. The later v0.3.7 chat explicitly keeps externally supplied R as the sole objective depth input and Θ/Ρ/Σ as independent optional evidence. The exact relationship between integral E, the eleven E_i components, geometric mean and E_total is not specified. |
| PRIME-Ω 2.0 (prime_omega) | Five-phase meta-method P→R→I→M→E | Targets: Φ=1.00, Ω=.88, R=12, E=.85, Θ=8, ν_target=.10, ν_crit=.30, prose complexity≤20, formula complexity≤5, score target≥.85. P formulas: Ess(Q)=argmin…, Type(Ess), Keywords(Q) | PARTIAL. These are design targets, not validated constants. P needs operational definitions of C, K, token/span sets and keyword policy. R/I/M/E contracts incomplete; M-1…M-3 and slots 11–13,18 remain unrecovered. |
| Architect Ω (architect_omega) | Symbolic limit profile | Α=lim_{Φ→1,R→∞}(Ω·Φ·R); constraints Φ=1, R=∞, Ω=∞ | SYMBOLIC ONLY. Φ=1 aligns with one limiting coordinate, but finite Ω=.88 and R=12 cannot be substituted into Architect Ω's infinite-limit regime. Limit path/topology/metric and existence are unspecified. |
| Substrate* (substrate_star) | Ideal/terminal state target | K=1, C=0, E=C/K | ALGEBRAICALLY CONSISTENT under ordinary finite scalar arithmetic: E=0. Source semantics/domain still need review. E=.85 (PRIME target) is a different profile context, not a contradiction. |
| THE I eleven-layer stack (the_i_eleven_layer_stack) | Eleven source layers | Φ, Ω, Ω², ΦΩ², Γ, Π, Ψ, Θ, Ρ, Σ, ΙΩΤΑ; per-layer evidence/registry; proposed eleven-component aggregate | PARTIAL. Layer list matches the source registry. Cross-layer typing, normalization, operator compatibility and ΙΩΤΑ's role remain open. Shared vector placement does not prove commensurability or justify a geometric mean. |
| THE I v0.3.7 (the_i_v037) | Historical implementation milestone | Independent EXTERNAL, Θ, Ρ, Σ bases; per-basis path minimum; external R for original objective; no averaging/imputation; D>0 | MATCHES the early chat snapshot. Historical 51 tests/compileall are reports only; original ZIP is absent and compatibility is not established. |
| THE I v0.3.8 (the_i_v038) | Historical specification milestone | R provenance, depth-definition identity, completeness, D>0 and admissibility | CONSISTENT AS SPECIFICATION ONLY. No deployed provider or validated calculation is established. |
| THE I v0.3.9 (the_i_v039) | Planned milestone | Qualified metric evidence → multi-layer elegance evaluation | PLAN ONLY. Depends on v0.3.8 and lacks recovered implementation/formal aggregate contract. |

## 3. Parameter and version compatibility

| Parameter / rule | Origin and correct scope | Result |
|---|---|---|
| Φ=1.00 | PRIME-Ω design target; also one Architect Ω limit coordinate | Not a universal Φ Theory state value. |
| Ω=.88 | PRIME-Ω heuristic target | Must not be substituted for Ω(t) in Agent Ω or the Ω theory layer without a declared mapping. |
| R=12 | PRIME-Ω design target | Not interchangeable with THE I's pathwise external R or layer-specific log-ratio R without explicit binding, domain and provenance. |
| E=.85 | PRIME-Ω design target | Not interchangeable with THE I path integral E, E_total, eleven E_i values or Substrate* E=C/K=0. |
| Θ=8 | PRIME-Ω design target | A lone Θ value cannot determine source depth R_Θ=log₂(Θ_local/Θ_background). |
| ν_target=.10, ν_crit=.30 | PRIME ambiguity/trap thresholds | Manifest/schema do not yet type, normalize or bind ν; remain design thresholds. |
| prose≤20, formula≤5, score≥.85 | PRIME complexity/elegance targets | Scales, scoring function and calibration absent; not validated cutoffs. |
| D>0 | THE I objective admissibility rule | Consistent across historical v0.3.7 boundary and current candidate contract. Does not resolve source meaning of R≤0. |
| R_b=log₂(b_local/b_background) | Θ, Ρ, Σ source definitions as captured in early chat | Same algebraic form does not establish same construct, scale, calibration or interchangeability. |
| Ω=(1/Φ)(dΦ/dt)(1/R)(dR/dt) | Ω source formula recorded in early chat | Requires nonzero Φ and R; units depend on time and dimensions. Not Agent Ω identifier or PRIME target Ω absent explicit binding. |
| E=C/K; K=1,C=0 | Substrate* target | E=0 under ordinary scalar arithmetic, subject to source-domain caveat. |
| Α=lim_{Φ→1,R→∞}(ΩΦR) | Architect Ω | Symbolic limit, not a numeric parameter formula. No arbitrary finite approximation. |
| J_I=L·(1/D)·E_total | THE I only | D>0 gate retained. Units of L, D and E_total remain open. |
| Eleven-component geometric mean | Early THE I context; proposal | Requires nonnegative compatible components, normalization and explicit zero/missing policies. Not qualified by current contracts. |

## 4. Dependency and conversion audit

1. PRIME-Ω → THE I: no automatic transfer of PRIME target R=12, Θ=8, E=.85 or Ω=.88 into THE I. Transfer requires a provenance-bearing artifact and reviewed mapping.
2. Φ Theory → Substrate*: dependency is recorded, but K/C/E must have matching definitions and domains before computing E=C/K.
3. THE I → eleven-layer stack: distinct profiles. Layer evidence cannot redefine THE I's external R.
4. Θ/Ρ/Σ → THE I: keep basis results independent. The v0.3.7 boundary correctly forbids averaging, imputation and automatic substitution.
5. Agent Ω ↔ Ω theory layer: same glyph does not imply same type. Agent Ω identifier, Ω(t) in a process equation and Ω-layer evidence require separate namespaces.
6. Architect Ω ↔ PRIME-Ω: Φ→1 appears in both contexts, but one is a heuristic target and the other a symbolic limit. Ω and R regimes differ.
7. Substrate* ↔ PRIME E target: E=0 at the stated Substrate* target is not a contradiction with PRIME E=.85; the profile and meaning differ.
8. Version milestones: v0.3.7 is historically reported local code, v0.3.8 a specification and v0.3.9 a plan. The clean-room reconstruction must not inherit original-bundle compatibility.

## 5. Gaps in the current manifest/schema

The manifest is a profile catalogue, not a machine-readable parameter registry. It lacks:
- parameter identity and namespace distinct from glyph;
- owning profile and allowed consumer profiles;
- source equation ID, locator and authority per parameter;
- formula/version identifier and effective version range;
- value status (source value, target, observation, derived result, placeholder);
- units, domain, codomain, normalization and calibration;
- derivation graph and dependency constraints;
- missing/zero/negative/non-finite behavior;
- cross-profile conversion approval and evidence;
- validation state and exact test/evidence reference.

The current schema can describe profile records and evidence envelopes, but cannot decide whether a specific value is correct for a profile, formula version or dependency edge. This is a semantic contract gap; it must not be hidden by guessed types.

## 6. Findings

- F-01 Profile class mixing: ten records mix six conceptual profiles, one theory stack and three version milestones. Add explicit record classes/lifecycle labels before treating all ten as peers.
- F-02 Parameter namespace absent: introduce a registry keyed by (profile_id, namespace, parameter_id, formula_id, source_ref, version), not glyph alone.
- F-03 Target-value misbinding risk: PRIME targets are not global constants.
- F-04 THE I aggregate unresolved: preserve the distinction between path-integral E, E_total and the eleven-component geometric-mean proposal.
- F-05 Depth bases distinct: keep EXTERNAL, THETA, RHO and SIGMA separate; do not silently add other layer log-ratio formulas to the v0.3.7 objective interface.
- F-06 First/second-chat evidence incomplete: the available backup is curated, not a full transcript. Unrepresented prompts remain unavailable.
- F-07 Formula versions missing: no value can be declared version-correct until formula version, units/domain and source locator are bound.
- F-08 PRIME phase gaps: M-1…M-3 and slots 11–13,18 remain unrecovered.
- F-09 Architect limit not executable: keep symbolic; no arbitrary finite approximation.
- F-10 Substrate* E is profile-local: E=0 follows only under ordinary arithmetic at K=1,C=0; retain source-domain caveat.

## 7. Recommended next increment

Build a proposal-only parameter registry and validator that checks ownership, source/formula version, value class, domain/unit compatibility, dependency-edge authorization and unresolved conversions. It must report UNKNOWN rather than pass a value when the source has not defined the necessary contract. Do not alter source equations or current objective behavior.

## 8. Validation boundary

This is a source-aware consistency audit based on available artifacts. It does not claim that all first/second-chat messages were recovered, that target values are empirically calibrated, that formulas are physically valid, or that all cross-profile mappings are executable.


## 9. Registry metadata correction discovered by executable CI

The first CI runs exposed a registry-construction defect: some source-row tuples had no dedicated namespace field, and seven RHO Appendix B rows reused suffixes already used by RHO in-body rows. The registry also assumed every row had an optional note at index 7.

Corrections applied before the successful run:
- optional notes are now handled safely;
- missing namespace metadata on affected PHI and OMEGA rows is filled with deterministic code taxonomy labels derived from layer and equation family. These are repository classification labels, not source-defined namespaces;
- seven colliding RHO Appendix B suffixes are disambiguated with _APPENDIX_B, preserving both source records and their locators;
- no mathematical expression or source formula was rewritten.

Successful CI run #6 then compiled the package and ran all 74 tests successfully. See SOURCE_RECOVERY/RECONSTRUCTION_CI_EXECUTION_2026-12-26.md. This verifies software structural behavior only.
