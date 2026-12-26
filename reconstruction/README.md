# THE I — recursive-depth profile reconstruction

**Package version:** 0.3.7-reconstruction.1  
**Status:** clean-room reconstruction from available project evidence  
**Compatibility:** not asserted against the missing original THE_I_v0.3.7_bundle.zip.

This package reconstructs the reported v0.3.7 recursive-depth profile boundary:

- independent depth bases: EXTERNAL, THETA, RHO, SIGMA;
- Θ/Ρ/Σ are derived from their source log-ratio formulas;
- each basis is evaluated independently along the ordered path;
- incomplete, duplicate, non-finite, or untraceable evidence is not imputed;
- only complete, strictly positive external R may feed the original THE I objective;
- no averaging, conversion, or substitution across depth bases occurs.

The original v0.3.7 code and ZIP were not recovered. API names are retained from the historical conversation report, but exact constructor signatures and behavior are reconstructed and require review before claiming compatibility.

## Run tests

From this directory:

    python -m unittest discover -s tests -v

Tests use synthetic fixtures. They validate this reconstruction only; they do not validate the underlying theory or physical claims.


## Scope warning

A broader search of the layer PDFs found additional log-ratio depth formulas for Ω², ΦΩ², Γ, Π, and Ψ. They are documented as source-discovered candidates in SOURCE_RECOVERY/DEPTH_BASIS_COVERAGE_MATRIX.md, but are not part of the chat-recorded v0.3.7 profile contract. This reconstruction intentionally keeps the reported v0.3.7 subset (EXTERNAL, THETA, RHO, SIGMA) and does not silently expand it.


## v0.3.83 source-aspect/state-space reconstruction

Run the conservative source projection and validator:

    python -m the_i.state_space_reconstruction --json

This composes the v0.3.73 ontology audit, v0.3.74 profile-object taxonomy and v0.3.82 literal formula-interface inventory. It classifies 490 formula occurrences by their registry family while leaving semantic state variables, independent coordinates, causal edges, types, units, domains and codomains unresolved. ΙΩΤΑ remains a ten-input unifying meta-aspect; no numeric state vector is instantiated. The audit does not change source equations or the THE I objective.


## v0.3.84 layer-transition evidence audit

Run the source-grounded layer relationship audit:

    python -m the_i.layer_transition_evidence_audit --json

This composes the existing formula dependency graph, layer registry, evolution contrast register and ontology audit. It builds a complete 11-by-11 ordered pair matrix, preserves registry input candidates and Rho mutual co-definition separately, and inventories same-layer evolution-expression records. It does not infer causality or executable state transitions.


## v0.3.88 profile method eligibility audit

Run the source-aware method eligibility register:

    python -m the_i.profile_method_eligibility_audit

This distinguishes source-described methods, partial specifications, historical milestones, repository reconstruction components and implementation/validation status across the ten canonical taxonomy objects. It does not claim that a source-described method is executable, and it does not change profile identity, equations, parameters or runtime behavior.


## v0.3.89 profile-aware method decision gate

The decision gate requires an explicit task type, active profile, registered method, caller-supplied task/method fit state, and evidence reference for a supported fit. It distinguishes analytical eligibility from execution, which remains NOT_VERIFIED. Φ-Ř³ fallback is an authorization/routing status only; recursion depth mode is caller-supplied and is never derived from original R.

Run the module self-description:

    python -m the_i.profile_method_decision_gate_v0_3_89

Run its tests with the standard unittest suite.


**v0.3.89 boundary correction:** lifecycle milestones are not eligible active profiles, and Substrate* remains a terminal-state concept rather than an agent method. Regression tests enforce both exclusions.


## v0.3.90 method decision traceability

`the_i.method_decision_traceability_v0_3_90` validates provenance completeness for task/profile/method decisions, execution attempts and outcomes, Φ-Ř³ routing, recursion-depth mode basis, and validation evidence. It is structural bookkeeping only; it does not establish semantic fit, truth, execution capability or runtime validity. Run tests with `python -m unittest discover -s tests -v`.


## v0.3.91 profile-aware method execution contract

## v0.3.92 execution evidence integrity audit

`the_i.execution_evidence_integrity_audit_v0_3_92` checks evidence IDs, metadata, digest syntax, contract references, evidence-kind matching and declared separation between execution and validation evidence. It does not retrieve artifacts, recompute hashes, authenticate issuers or establish truth/sufficiency. See `schemas/execution_evidence_package_v0_3_92.schema.json` and the v0.3.92 audit report.


`the_i.profile_method_execution_contract_v0_3_91` validates a conservative execution-contract record. Analytical fit, authorization, implementation verification, attempt, outcome and independent validation are separate states with separate evidence gates. It does not execute methods or grant/verify capabilities. Original R remains distinct from caller-supplied `recursion_depth_mode`. The JSON Schema is in `schemas/profile_method_execution_contract_v0_3_91.schema.json`.


## v0.3.93 cross-profile evidence reconciliation

Run `python -m the_i.cross_profile_evidence_reconciliation_v0_3_93` for the module self-description. The audit joins the explicit profile/method registry, decision traces, execution contract and evidence package. It checks identity and reference consistency, rejects lifecycle milestones and NOT_APPLICABLE methods as active agent methods, and does not infer eligibility, capability, authorization, implementation, execution or evidence truth. See `schemas/cross_profile_evidence_reconciliation_v0_3_93.schema.json` and `reports/CROSS_PROFILE_EVIDENCE_RECONCILIATION_v0.3.93.md`.
