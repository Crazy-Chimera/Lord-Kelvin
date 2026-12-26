# v0.3.52 — Manifest-alias-aware parameter/source evidence reconciliation

## Scope
Rebuilds the 19-row parameter/source evidence crosswalk against the expanded 27-row evidence index and the canonical 14-document source manifest. Only explicit source_filename_aliases in the manifest are accepted. No fuzzy filename matching or formula-ID aliasing is used.

## Results
- SOURCE_LOCATOR_FORMULA_ID_MISMATCH: 8
- MIXED_FORMULA_BINDINGS: 0
- NO_EXACT_SOURCE_EVIDENCE: 3
- SOURCE_LOCATED_FORMULA_UNBOUND: 6
- EXACT_FORMULA_BINDING_PRESENT: 2
- Parameter bindings: 19.
- Evidence records: 27.
- Explicit filename-alias bindings: 1.

## Reconciliation changes
- The Ρ-depth parameter's source identifier uses the single-space filename alias; the evidence page is indexed under the canonical double-space PDF filename. The manifest explicitly records this alias, so the page can now be matched without fuzzy guessing. The formula identifier still differs (registry LAYER_DEPTH.LOG_RATIO vs evidence RHO.R_DEPTH); this remains a formula-ID mismatch, not a PASS.
- The Agent Ω process-rate occurrence is now separately indexed in the Agent Ω PDF. This corroborates that the process-rate expression occurs in both Ω-layer and Agent Ω documents, but does not repair the parameter registry row's formula-ID binding.
- The evidence index expanded from 26 to 27 records. THE I historical chat locators remain incomplete; PRIME targets and Substrate* source assertions remain formula-unbound.

## Interpretation
A source filename alias resolves a locator spelling discrepancy only. A matching source document and page still do not establish formula semantic identity. Generic layer-depth formula IDs and layer-specific depth IDs remain distinct until an explicit reviewed alias contract exists.

## Limitations
- Chat snapshots remain curated, not complete verbatim transcripts.
- Formula type, units, domain/codomain, calibration, derivation and empirical validity remain UNKNOWN or NOT_ASSESSED.
- No parameter value, source equation, objective or runtime behavior was changed.
