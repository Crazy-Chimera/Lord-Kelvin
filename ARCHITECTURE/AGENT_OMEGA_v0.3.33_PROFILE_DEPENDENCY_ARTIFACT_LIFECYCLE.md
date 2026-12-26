# AGENT Ω v0.3.33 — PROFILE DEPENDENCY GRAPH & ARTIFACT LIFECYCLE

**Date:** 2026-12-26  
**Status:** proposal-only. No runtime, equation or source transcription changes.  
**Base HEAD:** `042e8417ae7763f695b1cfa6936fb2d7484d0c69`.

## 1. Goal

v0.3.33 describes evidence dependencies between the v0.3.32 profiles and defines an auditable artifact lifecycle. It is not an executable orchestration graph and does not authorize automatic profile-to-profile calls.

Machine-readable proposals:
- `reconstruction/the_i/profile_dependency_graph_proposal.json`
- `reconstruction/the_i/artifact_lifecycle_proposal.json`

## 2. Dependency graph semantics

Nodes distinguish profiles, source collections, evidence types and governance/evaluation artifacts. Edges are typed and record whether a dependency is required, optional or conditional. Every edge also records evidence status and explicitly prohibits implicit conversion.

Key relationships:
- Φ Theory → Substrate*: conceptual foundation only.
- Eleven layer source registries → eleven-layer stack: source evidence input.
- External R evidence → THE I: required objective input with provenance.
- Θ, Ρ and Σ evidence → THE I: optional, independent collections; never averaged.
- Evidence envelope → Agent Ω: event transport, not execution authorization.
- Approved rule version → Agent Ω: required before rule-change execution.
- THE I → qualified result → Agent Ω: optional evidence consumption only; not a direct executable command.
- PRIME-Ω → phase-transition artifact: an auditable record for each transition.
- Architect Ω has only a symbolic reference to Φ; no numerical dependency is asserted.

The graph does not claim that every provider is implemented. A dependency on evidence means that the operation requires that evidence, not that an automated producer exists.

## 3. Artifact lifecycle

Proposed states:

`DRAFT → CAPTURED → PROVENANCE_REVIEWED → CONTRACT_REVIEWED → SYNTHETICALLY_TESTED → QUALIFIED`

Exceptional states:
- `QUARANTINED`: blocked pending resolution;
- `REJECTED`: retained with reason;
- `SUPERSEDED`: historical artifact retained, no longer selected for new work.

Not every artifact needs synthetic testing; direct qualification is allowed only where the declared contract permits it. Every state transition requires an immutable transition record.

## 4. Provenance and immutability

An artifact has a stable ID, profile ID, kind, source locator/authority, content hash, creation time, payload schema, payload and uncertainty list. Once captured, source identity and payload are immutable. Corrections create a new artifact and point to the superseded one.

A content hash proves byte identity only. Schema validation proves structural conformity only. Neither proves truth, correct mathematics or empirical validity.

## 5. Agent Ω rule lifecycle

Rule proposals are separate artifacts from approved rules. Execution requires:
1. an approval decision;
2. an immutable approved rule version;
3. an authorization record;
4. an execution event recording the exact version used.

Rollback is a compensating event, not deletion of prior history. This is a governance proposal introduced by the architecture; it is not misattributed as a verbatim source equation.

## 6. PRIME-Ω lifecycle

Phase transitions are recorded with source reference, phase-from, phase-to, input/output artifact IDs and rationale. P → R → I → M → E is retained as the recorded sequence. Missing phase equations remain missing and cannot be synthesized from adjacent phases.

## 7. THE I lifecycle

Candidate evaluation requires D>0 and provenance-bearing external R. Θ, Ρ and Σ remain separate evidence sets. If optional evidence is absent, its absence is recorded. Missing required R provenance or D≤0 blocks evaluation; no repair, averaging or imputation is permitted.

A result is a qualified evaluation artifact, not proof that its underlying theory is empirically valid. Agent Ω may consume it only as labeled evidence under a separately reviewed interface.

## 8. Validation levels

The lifecycle distinguishes source transcription, source review, structural validation, synthetic tests and empirical validation. These are not interchangeable. In particular, successful CI or schema checks cannot promote a claim to empirically validated.

## 9. Invariants

- No implicit profile conversion or glyph-based binding.
- No inferred units, domains, codomains or operator semantics.
- No evidence imputation.
- No execution of unapproved Agent Ω rules.
- No overwrite of captured evidence.
- No PRIME phase shortcut without a source-backed amendment.
- No promotion based solely on a successful parser or workflow.

## 10. Validation boundary

These are data-only proposals. No runtime scheduler, event bus, rule executor, state machine or inter-profile API was implemented. JSON parsing/schema validation, graph cycle analysis, tests, compileall, solver, CI and empirical validation were not run in this iteration.
