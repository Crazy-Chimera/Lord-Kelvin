# v0.3.89 — Profile-Aware Method Decision Gate

**Status:** conservative decision gate / analytical routing only  
**Baseline:** v0.3.88 eligibility register  
**Execution status:** NOT VERIFIED; no method is executed by this component.

## Purpose

Add a deterministic decision boundary between the source-aware eligibility register and a task-specific method choice. The gate does not infer semantic task/method compatibility from names, descriptions, shared symbols, or profile labels.

## Required caller inputs

- explicit `task_type`;
- explicit `active_profile_id`;
- exact registered `method_id`;
- `task_method_fit`: `SUPPORTED`, `NOT_ESTABLISHED`, or `INCOMPATIBLE`;
- a traceable `fit_evidence_ref` whenever the fit is asserted as `SUPPORTED`.

## Decision statuses

- `PROFILE_METHOD_ANALYTICALLY_ELIGIBLE`: the caller supplied a supported fit assertion and the registered source evidence is sufficient for analytical consideration.
- `NOT_APPLICABLE`: caller explicitly marks the method incompatible.
- `UNKNOWN`: required evidence or a registered profile/method is missing.
- `EXECUTION_NOT_VERIFIED`: execution was requested, but the register does not establish a verified executable runtime.
- `FALLBACK_TO_PHI_R3`: explicit fallback routing was authorized; this status does not execute Φ-Ř³.
- `CALLER_SUPPLIED_NOT_OPTIMIZED`: recursion depth mode was supplied by the caller and was not derived from original R.

## Safety and semantic boundaries

- Source-described does not mean implemented; partial reconstruction does not mean executable.
- Analytic eligibility is not execution permission, execution capability, or empirical validation.
- No semantic method matching, automatic task classification, or autonomous fallback is claimed.
- Φ-Ř³ fallback requires explicit authorization and is only a routing status.
- `Ř_depth_mode` is separate from original R; accepted labels are CLASSICAL, ADVANCED, SUPER. This component does not assign numeric depth or optimize the mode.
- No equations, parameters, profile identities, namespaces, or runtime objectives are changed.

## Validation

Ten unit tests cover missing inputs, evidence requirements, supported analytical eligibility, unknown methods, partial implementation, explicit Φ-Ř³ fallback, caller-supplied depth mode, invalid depth labels, and the exclusion of lifecycle milestones and terminal-state concepts from active method selection. CI is the authoritative execution result; no test result is claimed until the workflow completes.


## v0.3.89.1 boundary correction
Lifecycle milestones are rejected as active method profiles even when their evidence status is historical/specification/plan-only. Substrate* is rejected as a terminal-state concept without an agent method. This closes a false-positive path in the initial gate.
