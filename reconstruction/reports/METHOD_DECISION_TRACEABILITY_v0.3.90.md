# v0.3.90 — Method Decision Traceability

**Status:** structural provenance validator  
**Scope:** decision trace completeness only; no runtime or semantic validation.

## Purpose

Record enough provenance to reconstruct why a profile method was considered for a task, what decision was recorded, whether execution was attempted, what evidence supports any reported outcome, and whether Φ-Ř³ fallback was routed.

## Trace record

Each event requires: trace ID, event type, timestamp, task type, active profile, method ID, caller-supplied fit state and evidence, decision status and evidence, execution status and evidence, fallback status, depth mode and its basis, validation status and evidence, and optional prior trace ID.

## Guardrails

- Structural completeness does not prove that a cited source is true or relevant.
- A supported task/method fit remains a caller assertion; the validator does not infer it.
- An execution outcome requires evidence references, but this validator does not execute or verify code.
- A claimed verified execution emits a review warning; it is not certified by this schema.
- Ř_depth_mode requires a stated basis and accepts only CLASSICAL, ADVANCED, SUPER; it is not derived from original R.
- The trace validator does not change profile identity, source equations, parameters, namespaces, or runtime behavior.

## Validation

Ten unit tests cover complete records, missing provenance, evidence requirements, duplicate IDs, execution-outcome evidence, event/status contradiction, depth basis, invalid depth labels, validation evidence and invalid top-level input.
