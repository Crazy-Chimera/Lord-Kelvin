# Agent Ω / Lord Kelvin

Repository for the Agent Ω architecture, source documents, formal specifications, implementation, validation reports, and versioned conversation/evolution records.

## Current recorded state
- **PRIME-Ω Phase P:** source equations 1, 2, and 19 transcribed and mathematically audited in ARCHITECTURE/PRIME_OMEGA_PHASE_P_FORMALIZATION_v1.0.md.
- **THE I profile:** user-supplied elegant-path design formalized and audited in ARCHITECTURE/THE_I_ELEGANT_PATH_FORMALIZATION_v1.0.md.
- **THE I v0.3.7:** prior conversation records a locally implemented recursive-depth evidence profile and 51 passing synthetic tests; the original source bundle is not in this repository snapshot.
- **THE I v0.3.8:** approved next implementation direction — Depth-Aware Metric Provider. Specification only; implementation and tests are not committed.
- **THE I v0.3.9:** proposed next stage — Multi-Layer Elegance Evaluator. Not implemented.
- **PRIME-Ω:** five-phase meta-profile P → R → I → M → E.
- **Architect Ω**, **Substrate***, **Agent Ω**, **PRIME-Ω**, and **THE I** remain distinct architectural concepts.

## Repository layout
- ARCHITECTURE/ — architecture and subsystem specifications.
- EVOLUTION/ — version history and prompt/conversation ledger.
- BACKUPS/ — dated snapshots of project state and decisions.
- SOURCE_INDEX/ — index of supplied source documents.
- archive/ — preserved historical prompt and technical snapshots.

## Evidence discipline
Every claim should be labelled source-derived, interpretation, proposal, implementation, or validation. Software tests do not establish empirical or physical validity. Do not silently reconcile source documents or merge Θ, Ρ, and Σ measurements without an explicit source-supported mapping.


## THE I source recovery

- Source dossier: [SOURCE_RECOVERY/THE_I_SOURCE_RECOVERY_DOSSIER_2026-12-26.md](SOURCE_RECOVERY/THE_I_SOURCE_RECOVERY_DOSSIER_2026-12-26.md)
- Depth-basis coverage: [SOURCE_RECOVERY/DEPTH_BASIS_COVERAGE_MATRIX.md](SOURCE_RECOVERY/DEPTH_BASIS_COVERAGE_MATRIX.md)
- Cross-layer R register: [ARCHITECTURE/RECURSIVE_DEPTH_CROSS_LAYER_SOURCE_REGISTER_2026-12-26.md](ARCHITECTURE/RECURSIVE_DEPTH_CROSS_LAYER_SOURCE_REGISTER_2026-12-26.md)
- v0.3.7 reconstruction blueprint: [SOURCE_RECOVERY/THE_I_v0.3.7_RECONSTRUCTION_BLUEPRINT.md](SOURCE_RECOVERY/THE_I_v0.3.7_RECONSTRUCTION_BLUEPRINT.md)
- Clean-room implementation: [reconstruction/README.md](reconstruction/README.md)

The original THE_I_v0.3.7_bundle.zip is still not recovered. The package under reconstruction/ is explicitly a clean-room reconstruction and does not claim original compatibility.


## Current reconstruction audit pipeline (2026-12-26)
- **v0.3.39:** occurrence-level mathematical type audit; 1,354 source-token occurrences remain unresolved type contracts.
- **v0.3.40:** formula-level contract reconstruction over 490 registry entries; source-located syntactic profiles are available, while mathematical types, units, domains, codomains and dimensional validity remain UNKNOWN.
- Latest verified CI: run #53, commit `df8ed1af4d6c0fc519dea84e2f00e0dc2120e9c0`; 101 tests passed and all five validation commands completed successfully. This is structural/software validation only, not mathematical or empirical validation.
- Latest reports: `reconstruction/reports/OCCURRENCE_TYPE_SYSTEM_v0.3.39.md` and `reconstruction/reports/FORMULA_CONTRACT_RECONSTRUCTION_v0.3.40.md`.


## v0.3.41 — Cross-formula dependency audit
- Added `reconstruction/the_i/cross_formula_dependency_graph.py` and tests; graph nodes cover the 490 source equation records.
- Edge classes distinguish literal symbol references, candidate function inputs, candidate derivative/integral relationships, source-note tensions and unspecified cross-formula relationships. All edges remain unresolved candidates.
- Added `reconstruction/reports/CROSS_FORMULA_DEPENDENCY_AUDIT_v0.3.41.md`. No semantic equivalence, causality, derivation, profile conversion, or mathematical/empirical validity is inferred.
- CI now executes the graph validator. Latest run must be checked before reporting validation success.


## v0.3.42 — Cross-layer formula consistency matrix
- Added `reconstruction/the_i/consistency_matrix.py` and tests, projecting all 490 source formula records into source-located audit rows with syntactic profiles and unresolved candidate-edge summaries.
- Added `reconstruction/reports/CROSS_LAYER_CONSISTENCY_MATRIX_v0.3.42.md`.
- Types, units, domains, codomains, dimensional status and mathematical consistency remain UNKNOWN/NOT_ASSESSED; no cross-profile compatibility is inferred.
- Corrected regex escaping in the v0.3.41 dependency graph and matrix so lexical token extraction uses word-boundary patterns rather than escaped literal backslashes.
- CI now runs both the dependency graph and matrix validators; latest commit's run must be checked before claiming validation success.


## v0.3.43 — Dependency graph sparsity refinement
- After regex correction exposed an overly dense candidate graph, the graph now scopes literal references to explicit scalar/derivative states within the same source layer and function-input edges to same-layer function definitions.
- Derivative/integral candidate edges are layer-scoped; exact duplicate edge records are removed.
- Regression coverage now enforces fewer than 5,000 candidate edges and prevents literal-reference edges from crossing layer namespaces. All remaining edges stay unresolved candidates.


## Latest verified reconstruction CI
- Reconstruction CI run #82 (`51920766991`) passed on exact main commit `35319f4280b36bf09eff8aba7e513f1cea22166e`.
- 113 unittest tests passed; compileall and all six validator commands passed. The v0.3.43 dependency graph contains 490 nodes and 1,704 unresolved candidate edges; graph validator reports 0 errors and 1,704 UNKNOWN edge semantics. The v0.3.42 matrix covers 490 rows, reports 0 errors and 490 UNKNOWN mathematical contracts.
- This confirms structural/software checks only. It does not establish mathematical consistency, dimensional validity, physical truth, or empirical validation.


## v0.3.44 — Evolution-law contrast register
- Added `reconstruction/the_i/evolution_contrast_register.py` and tests to group source evolution/dynamics/growth/feedback records by layer, declared family and literal differentiated state.
- Added `reconstruction/reports/EVOLUTION_LAW_CONTRAST_REGISTER_v0.3.44.md`.
- Multiple literal right-hand-side forms are recorded as variations only; semantic relationship remains UNKNOWN and consistency NOT_ASSESSED.
- CI now runs the evolution contrast validator. Latest exact commit's CI must be checked before claiming validation success.


## v0.3.45 — Parameter provenance and formula-binding audit
- Added `reconstruction/the_i/parameter_provenance_audit.py`, tests and report. It compares all 19 parameter records with the 490-row literal equation registry using exact formula IDs only.
- Formula binding, source authority/locator quality, value class, glyph occurrence, declared dependencies, contract completeness and conversion status remain separately reported.
- Preliminary finding: exact formula-ID matches are absent; several parameter records point to other source corpora or historical/chat artifacts, and this is recorded as unresolved binding rather than fuzzy-matched.
- No glyph-based equivalence, unit compatibility, derivation or cross-profile conversion is inferred. CI now runs the new validator.


## v0.3.46 — Formula binding reconciliation proposal
- Added `reconstruction/the_i/formula_binding_reconciliation_proposal.json`, validator, tests and report.
- Covers all 19 parameter records with 8 source-locator-supported candidate aliases and 11 explicitly unresolved records. No alias is approved; original parameter formula IDs remain unchanged.
- Candidate aliases are exact source-document/page matches only. External corpora, historical chat contracts, PRIME targets and Substrate* source formulas not in the 490-row registry remain separate.
- CI executes the proposal validator; this is structural review support, not semantic or mathematical validation.


## v0.3.47 — Source-page binding evidence audit
- Added `reconstruction/the_i/source_page_binding_evidence_v0.3.47.json`, `source_page_binding_audit.py`, tests and report.
- Corroborates 8 candidate parameter records across 6 source formula excerpts using exact physical PDF pages, SHA-256 fingerprints, formula excerpt correspondence and literal glyph presence.
- All aliases remain unapproved. The Ω Agent parameter formula-ID/source-locator discrepancy remains explicit; Θ/Ρ/Σ depth bases remain distinct.
- CI runs the source-page evidence validator. Evidence metadata is checked; source PDF bytes are not independently re-hashed in CI because PDFs are not stored in the repository.


### v0.3.47 validation update
- Corrected an over-escaped whitespace comparison after intermediate CI failures. CI #124 (`51921911721`) passed with 134 tests; source-page validator: 0 errors, 6 UNKNOWN, 6 evidence records and 8 candidate parameters covered.
- Source Φ retains a semantic tension: it calls E elegance and describes higher consistency/lower complexity as better, while E=C/K with K=consistency and C=complexity is later called in-elegance to be minimized. No interpretation is selected.


## v0.3.48 — Parameter semantic discrepancy register
- Added `reconstruction/the_i/parameter_semantic_discrepancy_register_v0.3.48.json`, validator, tests and report.
- Ten source-aware findings cover all 19 unique parameter records, including Φ E=C/K ambiguity, Agent Ω formula-ID/source-locator mismatch, R/C/E glyph collisions, PRIME target separation, Substrate* and Architect Ω corpus boundaries, and missing historical THE I locators.
- Findings remain unresolved; no formula repair, alias approval, conversion or profile compatibility is inferred. CI executes the discrepancy validator.


## v0.3.49 — Supplemental source corpus registry
- Added a separate supplemental registry for Agent Ω, Architect Ω and Γ/Substrate* source records: 4 formula records and 1 state assertion across 3 source corpora.
- Agent Ω's self-state integral and process-rate expression are separately catalogued; the process-rate text also appears in the Ω-layer PDF, but literal matching does not merge source identity.
- Architect Ω Α limit and recursive-depth threshold remain symbolic/source statements. Γ p.56 Substrate* remains a glossary state assertion, not an equation.
- The 490-row eleven-layer registry is unchanged. CI runs a validator that prevents accidental merging or promotion of the state assertion.


## v0.3.49 — Finding evidence locator and claim-traceability audit
- Added `reconstruction/the_i/finding_evidence_locator_audit_v0.3.49.json`, validator, tests and report.
- Maps all 10 v0.3.48 discrepancy findings to 26 evidence records: 21 primary-PDF page records and 5 curated-chat/repository-audit summary records.
- Records PDF and extracted-page SHA-256 fingerprints, physical page counts, source classes and internal formula-ID references.
- Distinguishes literal source excerpts from paraphrases and historical summaries. No finding is semantically resolved; CI cannot re-hash PDFs absent from the repository.
- CI executes the new evidence-locator validator.


## v0.3.50 — Source document integrity manifest
- Added a SHA-256/page-count/extraction manifest for 14 uploaded PDFs (685 pages): 11 primary layer sources, 2 external supplemental corpora and 1 unmapped additional reference (`Phi.pdf`).
- Added validation of all 490 equation source-page locators and all supplemental source-page locators against manifest page counts.
- `Phi.pdf` remains unmapped; it is not assumed identical to the primary Φ layer PDF. PDF bytes are not in the repository, so CI validates metadata and locators but does not recompute hashes.


### Finding evidence locator audit (v0.3.49)
- Added `finding_evidence_locator_audit_v0.3.49.json`, validator, tests and report to trace all 10 semantic discrepancy findings to 26 evidence records: 21 primary-PDF page excerpts and 5 chat/repository summaries.
- Architect Ω evidence now resolves to the supplemental corpus record `ARCHITECT_OMEGA.A_LIMIT`; Substrate* K/C prose is not misclassified as a formula.
- The validator cross-checks internal IDs, external corpus IDs and source-document metadata against the canonical manifest. Semantic conclusions remain UNKNOWN.


## v0.3.51 — Parameter-to-source evidence binding crosswalk
- Added `reconstruction/the_i/parameter_source_evidence_crosswalk_v0.3.51.json`, validator, tests and report.
- Reconciles all 19 parameter bindings against the 26 evidence records using exact source document, physical page and formula identifier as separate dimensions.
- Current classifications: 2 exact formula bindings, 7 formula-ID mismatches, 6 located-but-formula-unbound records, and 4 without exact source evidence. These are traceability statuses, not semantic verdicts.
- Exposes the Agent Ω `Omega_process` row's source-page/formula-ID mismatch without rewriting the parameter registry.
- CI executes the new crosswalk validator.


## v0.3.51 — Cross-corpus formula concordance audit
- Added `reconstruction/the_i/cross_corpus_formula_concordance.py`, tests and report.
- Compares four supplemental formula records against the 490-row primary layer registry using exact whitespace-insensitive literal matching; one exact match is found (Agent Ω process-rate expression ↔ Ω-layer OMEGA.RATE), while three have no exact literal match.
- Preserves separate source IDs, corpora and namespaces. The exact match is candidate-only and semantic identity remains UNKNOWN; the Γ Substrate* state assertion is excluded from formula matching.
- Clarifies PSEM-02: the Agent Ω PDF p.2 itself contains both the self-state integral and the Ω process-rate formula, so the intended Ω parameter binding remains ambiguous between the Agent Ω process-rate record and the Ω-layer OMEGA.RATE record. No parameter record is rewritten.
- CI executes the concordance validator.


## v0.3.52 — Source filename alias and crosswalk hardening
- Added an explicit one-space filename alias for the RHO PDF source ID while retaining the canonical two-space filename and original parameter record.
- Reconciled RHO depth evidence: its source page is now located and its generic formula ID remains explicitly mismatched with RHO.R_DEPTH.
- Strengthened the parameter-source crosswalk to validate evidence IDs/formula IDs, canonical filenames, explicit aliases and physical page ranges.
- The crosswalk status counts are now 8 formula-ID mismatches, 2 exact bindings, 3 without exact source evidence and 6 source-located but formula-unbound.


### v0.3.52 crosswalk refinement
- Added a manifest-alias-aware 19-parameter crosswalk against the expanded 27-record evidence index. It records 8 formula-ID mismatches, 1 mixed page-level formula binding, 1 exact binding, 6 source-located formula-unbound records and 3 without exact source evidence.
- Agent Ω C_self is now MIXED_FORMULA_BINDINGS because PDF p.2 contains both the self-state integral and Ω process-rate formula; the original ID matches one but page-level evidence contains both. No choice is made.
- CI now runs the v0.3.52 crosswalk validator separately from the earlier v0.3.51 snapshot.


## v0.3.52 — Manifest-alias-aware parameter/source evidence reconciliation
- Rebuilds the parameter crosswalk against 19 parameter records, 27 evidence rows and the canonical 14-PDF manifest.
- Uses only explicit source filename aliases in the manifest; the Ρ-depth source alias is resolved without fuzzy matching. Its formula ID still differs from the evidence ID and remains unresolved.
- Records the additional Agent Ω PDF occurrence of the Ω process-rate formula. C_self is directly bound to its self-state integral; the Agent Ω process-rate occurrence is corroborating evidence for Omega_process only, whose registry formula-ID mismatch remains unresolved.
- Current statuses: 8 formula-ID mismatches, 2 exact formula bindings, 6 source-located/formula-unbound records, and 3 without exact source evidence.
- Added validator, tests and report; CI executes the alias-aware crosswalk.


## v0.3.56 — Source byte integrity verification
- Added `reconstruction/the_i/source_byte_integrity_audit.py` and tests to compare locally available source PDFs against the SHA-256 values in the canonical 14-document manifest.
- Exact matches are reported as `MATCH`; mismatches fail; unavailable bytes remain `UNKNOWN` and do not become false passes.
- The 14 PDFs mounted in the 2026-12-26 project runtime were independently hashed: all 14 matched the recorded manifest digests. The PDFs are not committed, so CI can validate the verifier and report unavailable source bytes without claiming a byte-level check.
- Report: `reconstruction/reports/SOURCE_BYTE_INTEGRITY_AUDIT_v0.3.56.md`. This proves snapshot byte identity only, not authenticity or mathematical validity.


## v0.3.53 — Deterministic resumable batch processing
- Added `reconstruction/the_i/batch_processing.py`: deterministic input-plan fingerprints, processor identity, per-chunk input/output hashes, chained commits, full checkpoint validation and atomic checkpoint replacement.
- Added six tests for pause/resume equivalence, interrupted chunks, changed inputs, changed processor/chunk size, tampering and empty input.
- CI runs a pause/resume self-check. Processors must be pure or externally idempotent; checkpoint atomicity cannot roll back third-party side effects.


### v0.3.52 binding-status correction
- C_self is an exact binding to the Agent Ω self-state integral because the parameter locator quotes that specific formula; the other Ω process-rate formula on the same PDF page is separately indexed and does not contaminate this direct binding.
- The Ω process-rate occurrence in Agent Ω remains corroborating evidence for the separate Omega_process mismatch.
- Updated v0.3.52 counts: 8 formula-ID mismatches, 2 exact bindings, 6 source-located formula-unbound, 3 with no exact evidence, 0 mixed.


## v0.3.54 — Resumable batch edge-case hardening
- Fixed processed_this_call for zero-chunk and already-complete resume calls.
- Enforced exact chunk boundaries in checkpoint validation and rejected bool for integer sizing arguments.
- Added regression tests for zero work, tampered chunk boundaries and bool arguments.


## v0.3.55 — Formula registry batch audit
- Applied deterministic resumable batching to all 490 formula registry rows with chunk size 25 (20 expected chunks).
- The self-check pauses after 7 chunks / 175 records, resumes to 490, and compares outputs and final checkpoint hashes against a single-pass run.
- Outputs are lexical profiles only: expression SHA-256, character/operator/notation counts; mathematical validity remains NOT_ASSESSED.
- CI runs the full 490-row pause/resume self-check.


## v0.3.55 — Deterministic formula fingerprint index
- Added `reconstruction/the_i/formula_fingerprint_index.py`, tests and report.
- Fingerprints 490 primary and four supplemental formula records using NFC normalization and whitespace removal only; the Γ Substrate* state assertion is excluded.
- Uses the resumable batch engine with stable processor identity and 50-record chunks. Records raw/normalized SHA-256, source corpus, formula ID and physical page locator.
- Exact fingerprint collisions are literal-string matches only. The known Agent Ω process-rate / Ω-layer OMEGA.RATE pair remains two separate corpus records; no semantic identity or formula conversion is inferred.
- CI executes the deterministic fingerprint-index validator.


### v0.3.55 executed results
- CI #293 (`51923943650`) passed with 201 tests and all validators.
- Formula fingerprint index: 494 formulas (490 primary + 4 supplemental), 469 unique normalized strings, 24 literal collision groups / 49 records, including 1 cross-corpus collision. Semantic identity remains UNKNOWN.
- 490-row batch audit: 20 chunks of 25; paused at 175, resumed to 490; output and checkpoint hashes matched the single-pass run.


### v0.3.56 source integrity and collision review
- Added a structured review of 24 literal collision groups (49 formula records), with scope labels and no-merge/UNKNOWN safeguards.
- Added an opt-in source-byte verifier: local mounted PDFs matched the 14 manifest SHA-256 values; missing bytes in CI remain UNKNOWN, not a match.
- CI now runs the collision review validator and the source-byte verifier (which reports unavailable bytes without failing structural CI).


### v0.3.56 verified CI result
- CI #320 (`51924267046`) passed with 210 tests and all configured validators.
- Collision scope: 17 within-layer, 6 cross-layer, 1 cross-corpus (24 groups / 49 records); all 24 remain UNKNOWN and unmerged.
- Source-byte verifier in CI: 14 unavailable / UNKNOWN, 0 mismatches; local mounted PDF check separately matched 14/14 manifest hashes.


### v0.3.57 — Source-located literal collision context
- Collision-review members now include the exact registry expression and normalized fingerprint input alongside their corpus/formula/layer/source-page locators.
- Validator reconstructs the literal text from the source registries and rejects expression tampering. Existing collision scope and membership checks remain.
- Literal matches remain UNREVIEWED / semantic UNKNOWN / NO_MERGE; this is not semantic or mathematical validation.


## v0.3.57 — Source-occurrence collision detail
- Fingerprint members now preserve source family, namespace and source-section locators.
- Collision review distinguishes 10 same-document/same-page groups, 7 same-document/multi-page groups and 7 cross-document groups.
- Same-page collisions are review candidates, not assumed duplicate rows; body/Appendix B repetitions and cross-document literal matches remain distinct.


### v0.3.57 verified CI
- CI #349 (`51924688811`) passed with 220 tests; collision review validator 0 errors / 24 UNKNOWN groups.
- Occurrence patterns: 10 same-document/same-page, 7 same-document/multi-page and 7 cross-document.


## v0.3.58 — Collision source-section topology
- Added `reconstruction/the_i/collision_section_audit.py`, tests and report.
- Classifies the 24 exact-literal collision groups by source-section topology, appendix/non-appendix labels, family and namespace metadata.
- Labels are derived only from source metadata; they do not prove semantic equivalence, duplicate error or derivation. All groups remain UNREVIEWED / UNKNOWN / NO_MERGE.
- CI executes the source-section topology validator.


### v0.3.58 verified CI
- CI #358 (`51924953439`) passed with 225 tests and all configured validators.
- Section topology: 7 multiple documents, 16 multiple sections within one document, 1 same section. Appendix relation: 7 mixed, 10 appendix-only, 7 non-appendix-only.
- Family metadata: 10 multiple values, 1 partial, 13 single; namespace: 14 multiple, 10 single. All 24 groups remain semantic UNKNOWN.


## v0.3.58 — Source-page occurrence audit
- Verified 11 same-page clusters: 22 formula registry IDs point to 11 extracted literal occurrences (10 clusters on Rho p.22, 1 on ΦΩ² p.19).
- Each expression occurs once in the normalized extracted page text; records remain high-priority duplicate-entry candidates, not automatically deleted or merged.
- CI validates source hashes, page ranges and candidate metadata; PDF bytes are not in the runner, so local source-page occurrence counts remain provenance evidence rather than CI re-extraction.


### v0.3.58 verified CI
- CI #372 (`51925173647`) passed with 235 tests; source-occurrence validator 0 errors / 11 UNKNOWN manual-review findings.
- 11 clusters: 22 registry IDs map to 11 locally extracted source-page occurrences; no rows were merged or removed.


### v0.3.59 verified CI
- CI #371 (`51925168860`) passed with 235 tests and all validators.
- 26 pairwise provenance records: 1 cross-corpus, 7 cross-layer, 7 same-document/different-page, 10 same-page/different-section, 1 same-source-context. All remain semantic UNKNOWN / NO_MERGE.


## v0.3.60 — Duplicate registry-entry candidate matrix
- Added `reconstruction/the_i/duplicate_registry_candidate_matrix.py`, tests and report.
- Cross-checks 11 physical-page clusters: 22 registry formula IDs map to 11 extracted literal occurrences (10 clusters on Ρ p.22, one on ΦΩ² p.19).
- Verifies formula IDs, layer, source document/page/section, expression fingerprints, PDF manifest hashes and pairwise collision membership.
- These are high-priority review candidates only. All remain UNREVIEWED / UNKNOWN / NO_MERGE; no registry rows or IDs are removed or merged.
- CI executes the candidate-matrix validator.


## v0.3.59 — Registry source-module overlap audit
- Traced all 11 same-page duplicate candidates to their registry input modules: 10 RHO pairs across appendix_b_extended_rows.py and appendix_b_rho_source_rows.py, plus one ΦΩ² depth pair across base _ROWS and PHI_OMEGA2_SOURCE_ROWS.
- Found a direct docstring/data contradiction: the RHO source module says Appendix B duplicates are excluded, yet includes the same ten Appendix B formulas already in EXTENDED_ROWS.
- Proposed remediation only; no rows removed. A hypothetical one-row-per-cluster dedup would reduce the primary catalogue from 490 to 479, but this is not applied.


### v0.3.59 verified CI
- CI #398 (`51925578833`) passed with 246 tests; registry input-overlap validator 0 errors / 11 UNKNOWN review findings.
- All 22 formula IDs map to 11 source-page occurrences through 3 source-module inputs; the primary registry remains 490 rows.


## v0.3.60 — Non-destructive registry deduplication proposal
- Classified 11 same-page pairs as 3 exact structural duplicate candidates, 5 semantic-alias candidates and 3 label/construct conflicts.
- Hypothetical primary count would be 487 if only the 3 exact structural candidates were resolved, or 479 if all 11 pairs were collapsed. Neither change is applied; the actual registry remains 490.
- CI validates the proposal and rejects any premature merge or re-key.


## v0.3.61 — Duplicate registry review readiness
- Added `reconstruction/the_i/duplicate_registry_review_matrix.py`, tests and report.
- Preserves pairwise metadata for 11 same-page candidates and carries forward v0.3.60 classes: 3 exact structural, 5 semantic-alias and 3 label/construct conflicts.
- Records the RHO module docstring/data contradiction for ten Appendix B entries. All pairs remain HUMAN_REVIEW_REQUIRED / UNKNOWN / NO_MERGE; primary registry remains 490.
- CI executes the review-readiness validator.


### v0.3.60 verified CI
- CI #418 (`51925865489`) passed with 257 tests; dedup proposal validator 0 errors / 11 UNKNOWN decisions.
- Candidate classes: 3 exact structural, 5 semantic alias, 3 label/construct conflict. No rows were removed; primary registry remains 490.


### v0.3.61 verified CI
- CI #431 (`51926024361`) passed with 258 tests and all configured validators.
- Review matrix: 11 candidate clusters / 22 registry rows, 0 structural errors, 11 UNKNOWN manual-review findings; classes 3 exact structural, 5 semantic alias, 3 label/construct conflict.
- Primary registry remains 490; no rows merged, deleted or re-keyed.


## v0.3.61 — Duplicate registry review readiness
- The 11 candidate pairs are now compared by family, namespace, source section and source-module origin.
- 10 RHO pairs have a module docstring conflict; the ΦΩ² depth pair has matching family, namespace and section metadata.
- Pairwise counts: 5 family matches, 6 namespace matches, 1 source-section match; all 11 remain unreviewed and unmerged.
- CI #431 passed with 258 tests.


Latest exact-HEAD CI #441 (51926193663) passed with 258 tests and all configured validators; duplicate registry review remains 11 UNKNOWN / NO_MERGE.


## v0.3.62 — Candidate formula-ID reference impact audit
- Added `reconstruction/the_i/candidate_reference_impact_audit.py`, tests and report.
- Scans repository text files for all 22 formula IDs in the 11 duplicate-registry candidate clusters; records file, line, snippet, file hash and reference category.
- Separates source definitions, profile/runtime paths, tests, audit artifacts and documentation. Text references are not treated as executable dependency edges.
- All removal impacts remain NOT_DECIDED; no formula IDs or rows are changed.
- CI executes the reference-impact validator.


### v0.3.62 — RHO Appendix B locator crosswalk
- Ten numeric Appendix B labels are crosswalked to named source-section labels on Ρ PDF physical page 22, using the numbered heading and exact literal expression.
- Nine topic labels match; “Consciousness Effect” vs `MEASUREMENT_EFFECT` is a wording variant. This resolves locator correspondence only, not formula identity or intended canonical IDs.
- All candidate pairs remain unreviewed and unmerged; the 490-row registry is unchanged. CI runs both v0.3.62 audits.


### v0.3.62 verified CI
- CI #471 (`51926722550`) passed on `fd8eb918996240b42af3042ae4eefe7018ccce91`: 269 tests, compileall and all configured validators succeeded.
- Candidate reference scan: 232 text files scanned; 22 candidate IDs; 189 occurrences in 11 referenced files (100 audit-artifact, 69 source-definition, 20 test-fixture). 0 errors / 22 UNKNOWN removal decisions.
- RHO Appendix B crosswalk: 10 pairs / 20 registry records / 10 page occurrences; 9 topic-label matches and 1 wording variant; 0 errors / 10 semantic UNKNOWN.
- No deletion, aliasing or merge was performed; primary registry remains 490.


### v0.3.62 exact-HEAD verification
- CI #477 (`51926874674`) passed on exact main commit `a62900795fe9ff5104c2e0d46a26df3c49ed062b`: 269 tests, compileall and all configured validators succeeded.
- Both v0.3.62 audits report 0 structural errors; candidate-reference impact remains 22 UNKNOWN removal decisions and RHO locator crosswalk remains 10 UNKNOWN canonical-ID decisions.


## v0.3.63 — Pairwise duplicate-candidate reference impact
- Added `reconstruction/the_i/duplicate_candidate_pair_reference_matrix.py`, tests and report.
- Joins all 11 candidate pairs with the v0.3.60 3/5/3 class and v0.3.62 reference counts, source-definition paths, file overlap and reference kinds.
- Matrix preserves 189 occurrences: 69 source-definition and 120 non-source-definition references. Every pair remains canonical UNKNOWN / migration NOT_AUTHORIZED.
- CI executes the pairwise matrix validator. No registry rows or IDs are changed.


### v0.3.62 exact-HEAD CI #486
- CI #486 (`51927028405`) passed on exact main commit `4fbf46aac97f24deaac145ab9b7a70e8783a037e`: 275 tests and all configured validators succeeded.
- Candidate reference scan: 235 files scanned, 11 referenced, 189 occurrences / 22 IDs; 0 errors / 22 UNKNOWN removal decisions.
- RHO locator crosswalk: 10 pairs / 20 registry records / 10 source-page occurrences; 0 errors / 10 UNKNOWN; 9 topic matches / 1 wording variant.


### v0.3.62 latest exact-HEAD CI #493
- CI #493 (`51927161314`) passed on exact main commit `599ef3a0e10ae8a7e628a76a96e3c7bdd2c233ca`: 275 tests, compileall and all configured validators succeeded.
- Both v0.3.62 audits remain at 0 structural errors; candidate-reference impact 22 UNKNOWN, RHO locator crosswalk 10 UNKNOWN. The 490-row registry is unchanged.


### v0.3.63 verified CI
- CI #493 (`51927161314`) passed on exact main HEAD `599ef3a0e10ae8a7e628a76a96e3c7bdd2c233ca`: 275 tests, compileall and all configured validators succeeded.
- Pairwise reference matrix: 11 pairs / 22 IDs / 189 references; 69 source-definition and 120 non-source-definition references; 0 errors / 11 UNKNOWN canonical-ID decisions.
- 3/5/3 candidate classes preserved; no migration, alias, merge or deletion performed.


### v0.3.64 — RHO module-collection membership audit
- Added `reconstruction/the_i/rho_module_collection_audit.py`, tests and report.
- Directly inspects imported `EXTENDED_ROWS` and `RHO_SOURCE_ROWS`: ten identical literal Ρ Appendix B expressions occur in each collection, yielding 20 registry records for ten source-page occurrences.
- The RHO source module docstring says Appendix B duplicates are excluded, but its tuple contains ten such rows. This contradiction does not determine author intent or canonical IDs.
- Pairwise metadata: family match 4/10, namespace match 5/10, section-label match 0/10. All remain UNKNOWN / UNREVIEWED / NO_MERGE; primary registry 490.
- CI now runs the v0.3.64 audit.


## v0.3.64 — Candidate source-row identity audit
- Added `reconstruction/the_i/candidate_source_row_identity_audit.py`, tests and report.
- AST-maps all 22 candidate formula IDs to their literal source tuples and verifies the registry's `LAYER.LOCAL_KEY` ID construction.
- Preserves tuple line, local key, family, namespace, section and source note. All 11 pairs remain canonical UNKNOWN / migration NOT_AUTHORIZED; registry remains 490.
- CI executes the source-row identity validator.


### v0.3.65 — Candidate source tuple field-delta audit
- Added `reconstruction/the_i/candidate_source_tuple_delta_audit.py`, tests and report.
- Compares eight literal tuple fields across all 11 candidate pairs, preserving both values and exact difference flags.
- Source-field differences are not semantic judgments. All pairs remain UNREVIEWED / semantic UNKNOWN / canonical UNKNOWN / migration NOT_AUTHORIZED; registry remains 490.
- CI executes the delta validator.


### v0.3.65 verified CI
- CI #535 (`51927815387`) passed with 295 tests; source tuple delta validator 0 errors / 11 UNKNOWN.
- Field differences across 11 pairs: local key 11, family 6, section 10, namespace 5, source note 11; layer key, literal expression and PDF page 0.
- Pairwise difference distribution: 1 pair with 2 differing fields, 2 with 3, 5 with 4, 3 with 5. No semantic or migration decisions were made.


#### Observed v0.3.65 tuple deltas
- Across 11 pairs: layer key 0, local key 11, family 6, literal expression 0, physical page 0, source section 10, namespace 5, source note 11 differ.
- Per-pair differing-field distribution: 2 fields (1 pair), 3 (2), 4 (5), 5 (3). Every pair differs in local key and source note; literal expression and page match.
- These are tuple metadata distinctions, not semantic conclusions.


### v0.3.65 verified CI #543
- CI #543 (`51927954855`) passed on exact main HEAD `2ea4413117457fa46bc18202200fdfa84a6c2b23`.
- Python 3.11 compileall passed; 295 standard-library tests passed.
- Candidate source tuple delta validator: 0 errors / 11 UNKNOWN; 11 pairs / 22 rows. Field differences: local key 11, family 6, section 10, namespace 5, source note 11; expression/page/layer key 0. Pairwise difference distribution: 1 pair with 2 fields, 2 with 3, 5 with 4, 3 with 5.
- All configured validators passed; UNKNOWN diagnostics remain unresolved, not validation failures. Primary formula registry remains 490.


## v0.3.66 — Duplicate candidate mechanical review queue
- Added `reconstruction/the_i/candidate_review_queue.py`, tests and report.
- Orders all 11 candidate pairs by ascending count of differing source-tuple fields: 1 pair with 2 differences, 2 with 3, 5 with 4, and 3 with 5.
- The queue is a deterministic human-review sequence only; fewer field differences do not imply semantic equivalence or deletion likelihood. All pairs remain UNKNOWN / UNREVIEWED / NOT_AUTHORIZED; registry remains 490.
- CI executes the review-queue validator.


### v0.3.66 exact-HEAD CI verification
- CI #558 passed on main HEAD `6ea1067f2e069a74ba7e1649727e6196ef7ce577`: Python 3.11 compileall and 301 tests passed.
- Candidate source tuple delta and review queue validators: 0 structural errors each; 11 semantic decisions remain UNKNOWN in each audit.
- The 490-row primary registry is unchanged; no formula IDs or source rows were merged or migrated.


### v0.3.66 verified CI
- CI #558 (`51928136320`) passed on exact main commit `6ea1067f2e069a74ba7e1649727e6196ef7ce577`: 301 tests, compileall and all configured validators succeeded.
- Candidate review queue validator: 0 errors / 11 UNKNOWN. Review tiers: 2 field differences (1 pair), 3 (2), 4 (5), 5 (3). No canonicalization or migration.


### v0.3.66 verified CI #558
- CI #558 (`51928136320`) passed on exact main HEAD `6ea1067f2e069a74ba7e1649727e6196ef7ce577`.
- Python 3.11 compileall passed; 301 standard-library tests passed.
- Mechanical review queue validator: 0 errors / 11 UNKNOWN; 11 pairs / 22 rows. Tier distribution: T1 1, T2 2, T3 5, T4 3. The order is administrative only; no semantic/canonical/migration decision was made.
- All configured validators passed; primary registry remains 490.


### v0.3.66 exact latest HEAD CI #565
- CI #565 (`51928252926`) passed on exact main HEAD `85a216cd6e2aa5efaa68228a9ddafe6487f281a9`: Python 3.11 compileall, 301 tests and all configured validators passed.
- The mechanical review queue reports 0 structural errors / 11 UNKNOWN; T1=1, T2=2, T3=5, T4=3. No semantic/canonical/migration decision was made.


### v0.3.67 — Registry import and assembly audit
- Added `reconstruction/the_i/registry_import_assembly_audit.py`, tests and report.
- Reconstructs the 14-source-collection `_ALL_ROWS` concatenation order and compares imported row tuples with `EQUATIONS` and `EQUATIONS_BY_ID`.
- Reports collection counts/offsets/layer distributions and groups repeated formula IDs, exact tuples and source-occurrence signatures without inferring semantic equivalence or author intent.
- CI executes the conservative assembly validator. Primary registry is required to remain 490; no rows or IDs are modified.


#### v0.3.67 observed assembly findings
- The 14 collections contribute 490 rows in this order: `_ROWS` 59, `EXTENDED_ROWS` 80, `OMEGA2_APPENDIX_ROWS` 5, `PHI_SOURCE_ROWS` 10, `OMEGA_SOURCE_ROWS` 40, `OMEGA2_SOURCE_ROWS` 17, `PHI_OMEGA2_SOURCE_ROWS` 28, `GAMMA_SOURCE_ROWS` 27, `PI_SOURCE_ROWS` 33, `PSI_SOURCE_ROWS` 39, `THETA_SOURCE_ROWS` 41, `RHO_SOURCE_ROWS` 43, `SIGMA_SOURCE_ROWS` 34, `IOTA_SOURCE_ROWS` 34.
- `EQUATIONS` and `EQUATIONS_BY_ID` both contain 490 entries; registry validation issues 0; repeated formula-ID groups 0; exact tuple duplicate groups 0.
- 11 repeated layer/expression/page signatures exist: 10 Ρ Appendix B rows across `EXTENDED_ROWS` and `RHO_SOURCE_ROWS`, plus one ΦΩ² depth ratio across `_ROWS` and `PHI_OMEGA2_SOURCE_ROWS`. Only the ΦΩ² pair also shares its source-section label.
- These are distinct qualified IDs and distinct tuples, not duplicate-ID collisions. Semantic intent remains UNKNOWN.
- CI #581 (`51930173198`) passed on code snapshot `52ccd4aabe1290966297036d5ab3f2f48ac10f28`: 308 tests and compileall passed; validator 0 errors / 11 UNKNOWN.


#### v0.3.67 reference-count baseline refresh
- The repository-wide literal reference scan now reports 197 candidate-ID text occurrences: 69 source-definition, 108 audit-artifact and 20 test-fixture occurrences.
- The prior test baseline (189 total / 69 source / 120 non-source) became stale as new audit/report/test artifacts added eight literal references. The test baseline was refreshed to 197 / 69 / 128; no runtime binding or formula registry entry changed.
- CI #586 (`51930422573`) passed on exact code HEAD `b19834e963182c13a0cca1296eaa8402fb92dba8`: 308 tests and compileall passed; v0.3.67 validator 0 errors / 11 UNKNOWN.


### v0.3.68 — Row-level registry provenance manifest
- Added `reconstruction/the_i/registry_row_provenance_manifest.py`, tests and report.
- Produces 490 ordered row-level records linking each literal AST tuple to its collection, source module, tuple line, source PDF/page, qualified ID and runtime `SourceEquation` fields.
- Validates collection offsets, tuple hashes, source locators, unique IDs and exact tuple-to-runtime correspondence. Semantic/mathematical validity remains NOT_ASSESSED.
- CI executes the row-level provenance validator; no registry rows or IDs are modified.


#### v0.3.68 verified CI #596
- CI #596 (`51930714977`) passed on exact main HEAD `eb2530478a1da1ead214642406f5b66b170309cc`.
- 315 standard-library tests and Python 3.11 compileall passed.
- Row provenance validator: 490 records / 14 collections, 490 unique formula IDs, 490 runtime tuple matches, zero mismatch offsets; manifest SHA-256 `e2b29b4237bba7e4cbbb94f225b1d779715ebd4e9ce4a461f225c30828775b73`.
- The 490 UNKNOWN diagnostics are mathematical/semantic validity boundaries, not source-to-runtime mismatches.


### v0.3.69 — Source PDF snapshot verification
- Added a reusable verifier for mounted source PDFs: SHA-256, physical page count, `pdftotext -layout` character count and nonempty-page count.
- Session execution against all uploaded PDFs: 14/14 exact matches, 0 mismatches, 0 missing/ambiguous files; 685 pages and 1,030,481 extracted characters. Poppler 25.06.0.
- Added synthetic tests for exact matches, changed bytes and missing files. PDFs are not stored in the repository, so CI cannot reproduce the 14-file check from checkout.
- This confirms file-snapshot integrity and extraction metadata only; per-equation text-to-page reconciliation remains open.


#### v0.3.69 CI #607
- CI #607 (`51932250473`) passed on exact main HEAD `7b72739395e600c8ac438ee6e9c22e7c0b51ce77`: compileall and 318 tests passed.
- CI exercised synthetic PDF verifier tests only; the 14/14 uploaded-file check was performed in the session runtime, not on GitHub Actions.


### v0.3.70 — Primary-layer PDF locator concordance
- Added a token-presence checker for 31 selected physical-page groups across all eleven primary layer PDFs. Observed result: 31/31 groups complete, 11/11 PDFs present.
- Scope is selected layer definitions and evolution laws, not a verbatim audit of all 490 registry rows. CI tests the verifier synthetically because source PDFs are session uploads.
- The ninth PDF cover/file uses Latin `P`; the registry's relational layer identity is Greek `Ρ`, distinct from PRIME phase P.

### v0.3.71 — Layer/profile source reconciliation
- Re-read all five available `Připojení k repozitáři` TXT snapshots and the curated conversation backup, then cross-checked the 11 primary layer PDFs, profile manifest, parameter registry and source-document manifest.
- Confirmed 11 layers are not 11 executable profiles; ten manifest records mix six heterogeneous conceptual/system records, one source-theory stack and three THE I milestones.
- Clarified `Phi.pdf` as a supplemental 2024 reference; the 2026 56-page Φ PDF is the primary layer source. Clarified Latin P vs Greek Ρ vs PRIME phase P.
- Kept THE I external R separate from layer-local R and PRIME target R=12; retained Θ/Ρ/Σ as independent optional bases and the unresolved E/E_total/eleven-component aggregate relation.
- Added machine-readable crosswalk and full report. No source equations or runtime objective changed.


#### v0.3.71 verified CI #621
- CI #621 (`51933257594`) passed on commit `ba1fd2cbec1464c9e499029b8d1aa96ea2b14e2c`: Python 3.11 compileall and 322 tests passed, including v0.3.70 synthetic tests.
- CI did not access session-uploaded PDFs; the 31/31 primary-layer page-token check is a separate observed session result.


### v0.3.72 — Substrate* and C-symbol namespace audit
- Re-read supplemental Φ Theory, Agent Ω, Architect Ω and Γ source PDFs. Confirmed distinct C constructs: Γ convergence function C, complexity C in Φ/Agent Ω/Architect Ω, and Agent Ω C_self.
- Found a Γ source ambiguity: physical p.4 states C=1 at Substrate in the convergence-function context; glossary p.56 states unqualified C=0. Retained as unresolved source tension rather than choosing an interpretation.
- Added machine-readable claim ledger, conservative validator, tests and report. No source equation or runtime profile was changed.


### v0.3.73 — Primary-layer PDF live evidence
- Recorded the live 31/31 primary-layer PDF locator token-presence run as machine-readable evidence, including all 31 physical page locators, tool version and limitations.
- Direct execution used the 11 uploaded primary-layer PDFs in the session runtime. It is not a full transcription check of all 490 equations; GitHub CI only tests the verifier synthetically because uploaded PDFs are not repository assets.


### v0.3.73 — Substrate* state and layer-ontology audit
- Re-extracted the eleven primary layer PDFs and found multiple explicit statements that ΦΩ², Γ, Π, Θ, Ρ, Σ and ΙΩΤΑ are not separate entities/dimensions/additional layers. Keep the 11-name source catalogue, but do not assume 11 independent ontological coordinates.
- ΙΩΤΑ's defining integral has ten input variables Φ through Σ; ΙΩΤΑ is described as the unifying whole/meta-aspect. Treat catalogue as ten input aspects plus an ΙΩΤΑ unifying principle, pending formal semantics.
- Preserved Ω=∞ and Ω=0 as dual Substrate* claims in Ω Theory; no numeric resolution is imposed.
- Added typed terminal-condition distinctions for Γ convergence C=1, Π meaning M=1, Θ autognosis A=1 and global complexity C=0; Γ glossary C binding remains unresolved.
- Added JSON audit, validator, tests and CI step. No source equations or runtime objective changed.


### v0.3.74 — Canonical profile/object taxonomy
- Normalized the ten legacy manifest rows into six heterogeneous theory/architecture/method/target objects, one source-layer catalogue and three THE I lifecycle milestones.
- Preserved legacy IDs while mapping `the_i_eleven_layer_stack` to canonical `source_layer_catalogue_11_aspects`; it is not THE I path evaluator.
- Classified Substrate* as an ideal terminal-state concept, not a deployed agent profile. Clarified primary versus supplemental Φ source authority.
- Added JSON taxonomy, structural validator, regression tests and CI step; no source equations or runtime behavior changed.


### v0.3.75 — THE I elegance aggregate reconciliation
- Cross-checked the curated THE I chat backup, profile manifest and primary layer ontology. Kept six distinct representations separate: 11-aspect catalogue, 10-input ΙΩΤΑ integral, 11-component THE I elegance vector, proposed geometric mean, path integral E[γ], and E_total in J_I.
- Flagged possible nested/dependent weighting if E_ΙΩΤΑ is derived from the ten other components; this is unresolved, not automatically invalid.
- Confirmed no recovered mapping equates E[γ], E_total and the geometric mean. The historical v0.3.7 bundle remains absent.
- Added JSON crosswalk, validator, tests and CI step. No source equation or objective was changed.


### v0.3.76 — THE I layer-elegance evidence coverage
- Audited all eleven historical THE I vector components against the current source locator and parameter registries.
- Only Φ has a directly located E=C/K formula (pp.12–13); even the mapping to E_Φ is not explicit. The other ten E_i formulas were not recovered in the current audited catalogue; layer R/evolution/function equations are not substitutes.
- Added JSON coverage matrix, conservative validator, regression tests and CI step. No missing formula was inferred and no objective was computed.


### The append-only `BACKUPS/2026-12-26/CHAT_CONTEXT_AND_STATE_UPDATE_2026-12-26.md` now records the correction without rewriting the earlier historical eight/five count.
- Corrected the primary-source count from eight to **nine** local/background log-ratio depth definitions by including ΙΩΤΑ (PDF p.18). There are six source-discovered candidates beyond the three Θ/Ρ/Σ bases named by the historical v0.3.7 chat.
- Preserved the historical THE I boundary: Θ/Ρ/Σ remain separate diagnostics; externally supplied R alone feeds the original objective; D>0; no averaging, imputation or automatic conversion.
- Distinguished Φ conceptual depth and Ω process-controlled depth from the nine log-ratio definitions.
- Clarified ΙΩΤΑ as a ten-input unifying meta-aspect, not eleven peer integral inputs. Added a machine-readable reconciliation, validator, tests and CI step.


### v0.3.78 — Profile manifest and canonical taxonomy concordance
- Added cross-file validation between the ten legacy profile-manifest records and the ten canonical taxonomy objects.
- Locked profile-kind/object-kind mappings, lifecycle milestone separation, the canonical alias for the eleven-aspect source catalogue, and exact layer membership/order.
- Confirmed the ten records are not ten equivalent executable profiles: six conceptual/system objects, one source-layer catalogue and three THE I lifecycle milestones.
- Added regression tests and CI invocation. Structural concordance only; no runtime, mathematical or empirical claims.


### v0.3.79 — Layer-depth parameter ownership and THE I consumer scope
- Expanded the parameter registry from 19 to 25 records to include all nine primary-source layer-local log-ratio depth parameters.
- Kept source ownership in the eleven-aspect catalogue; allowed THE I to consume only the historical independent Θ/Ρ/Σ diagnostic bases.
- Kept six additional source-discovered bases catalogue-only; they are not retroactively promoted into THE I v0.3.7.
- Preserved external R as the sole objective depth input and PRIME-Ω R=12 as a separate target. All layer values remain UNKNOWN; no conversions approved.
- Added validator, regression tests and CI invocation. Integrated CI run #738 passed: 353 tests, Python 3.11 compilation, and all registered validators successful. Six new page-level evidence records were added; six source-specific formula aliases remain review-only.


### v0.3.79 — Depth parameter source binding and THE I scope
- Reconciled all nine primary-source local/background depth ratios with separate parameter IDs, namespaces, source PDFs and page locators.
- Preserved the historical THE I v0.3.7 boundary: Θ/Ρ/Σ are separate diagnostics; external R alone feeds the original objective; six other source candidates are not retroactively promoted.
- Added source/scope validator, mutation tests and CI invocation. No cross-layer calibration, conversion or mathematical validity inferred.


### v0.3.80 — Cross-profile parameter ownership and interface audit
- Added a structural audit across 10 profile objects, 11 source layers and 25 parameter bindings.
- Locked profile/namespace/parameter/formula/version ownership, consumer scopes, nine layer-depth bindings and non-equivalence of Agent Ω vs Ω, PRIME targets vs source values, and external THE I R vs layer-local R.
- Added regression tests and CI invocation. No runtime, conversion, mathematical or empirical validity inferred.


### v0.3.81 — Source-to-parameter coverage and formula interface audit
- Compared the 490-row source equation registry and 11 primary layer PDFs with 25 profile-parameter records and 25 binding-review records.
- Classified 14 candidate formula aliases as unapproved and 11 parameter bindings as unresolved; zero aliases approved. Formula rows without explicit parameter bindings remain unclassified semantically, not labelled missing.
- Added source page/layer manifest checks, regression tests and CI invocation. No formula, objective or runtime changed.## Formula interface inventory v0.3.82

A conservative inventory records literal LHS/RHS positions and lexical occurrences for all 490 source formula records. It does not infer semantic input/output signatures; interface contracts remain UNKNOWN and mathematical validity remains NOT_ASSESSED. See `reconstruction/reports/FORMULA_INTERFACE_INVENTORY_v0.3.82.md`.


### v0.3.82 — Candidate formula alias source-page review
- Physically reviewed all 14 candidate parameter-to-formula aliases against their cited primary PDF pages; all 14 source document/page/target IDs match.
- Preserved all aliases as unapproved: 0 semantic or executable bindings approved. Flagged the Φ E=C/K polarity ambiguity and Agent Ω process formula-ID/role ambiguity.
- Added source-page review JSON, validator, regression tests and CI step. This confirms locators only, not mathematical contracts or parameter equivalence.


## Formal state-transition contract reconstruction v0.3.85

The v0.3.85 audit records derivative notation, RHS occurrences, same-layer literal condition candidates and exact-formula-ID parameter proposal overlaps for source evolution/integral records. It preserves all source literals and keeps state types, units, domains, well-posedness and executable transition contracts UNKNOWN or NOT_ASSESSED. No source equation or runtime behavior is changed. See `reconstruction/reports/FORMAL_STATE_TRANSITION_CONTRACTS_v0.3.85.md`.


## Mathematical operator and well-posedness evidence audit v0.3.86

The v0.3.86 audit inventories literal operator occurrences across all canonical source formulas and records domain/regularity/well-posedness obligations without claiming they are satisfied. Denominator and logarithm arguments remain lexical candidates; existence, uniqueness, stability and mathematical validity are NOT_ASSESSED. See `reconstruction/reports/OPERATOR_WELLPOSEDNESS_AUDIT_v0.3.86.md`.


## v0.3.87 — Constraint-to-domain applicability graph
- Added `reconstruction/the_i/constraint_domain_applicability_graph.py`, tests, and `reconstruction/reports/CONSTRAINT_DOMAIN_APPLICABILITY_GRAPH_v0.3.87.md`.
- Maps explicit inequality-like source formula records to formulas with lexical operator-domain obligations, preserving exact formula IDs, literals, namespaces, PDF pages, and sections.
- Candidate classes are limited to same-formula evidence, same-namespace symbol overlap, and same-layer symbol overlap. Cross-scope glyph-only links are excluded.
- Applicability, satisfiability, domain satisfaction, and mathematical binding remain UNKNOWN / NOT_ASSESSED; no constraint is promoted to a valid mathematical condition.
- Scope is the 490-row canonical equation registry, not a claim of exhaustive mathematical extraction from all PDFs or chat history.


### v0.3.87 verification record
- Exact-main CI run #826 (`51951557456`) passed on `4253de4dd4e3edf403588c1d7ce1afc8479073a0`: compileall and 412 standard-library tests succeeded; all configured validators passed.
- Constraint/domain projection: 490 source rows, 29 constraint rows, 317 operator-obligation rows, 362 candidate edges, 0 resolved applicability or mathematical bindings. See the v0.3.87 report for scope and limitations.
