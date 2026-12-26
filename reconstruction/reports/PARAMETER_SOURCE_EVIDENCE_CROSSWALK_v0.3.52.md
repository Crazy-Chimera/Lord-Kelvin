# v0.3.52 — Manifest-alias-aware parameter/source evidence reconciliation

## Scope
Reconciles all 19 parameter-registry records against the 27-row finding-evidence index and the canonical 14-document PDF manifest. Direct evidence and corroborating cross-corpus evidence are separate. Only explicit filename aliases in the manifest are accepted.

## Results
- Exact formula bindings: 2.
- Source-locator/formula-ID mismatches: 8.
- Source-located but formula-unbound records: 6.
- Records without exact source evidence: 3.
- Explicit filename-alias bindings: 1.
- All 19 parameter records are represented; unresolved statuses remain UNKNOWN.

## Key distinctions
- C_self: the direct Agent Ω p.2 evidence is the self-state integral, matching the registry formula ID. The separate Ω process-rate expression on the same PDF page is not treated as direct evidence for C_self.
- Omega_process: direct evidence from the Ω-layer PDF p.2 identifies OMEGA.RATE, while the parameter registry row still carries AGENT_OMEGA.SELF_STATE_INTEGRAL. The Agent Ω PDF's process-rate occurrence is separately recorded as corroborating literal-match evidence only. The mismatch is not repaired automatically.
- R_rho: the parameter registry uses a one-space filename alias; the canonical source PDF uses two spaces. The manifest explicitly records the alias, resolving the locator spelling. The generic formula ID LAYER_DEPTH.LOG_RATIO still differs from the source-specific RHO.R_DEPTH.
- PRIME target records and Substrate* state assertions are source-located but do not have a directly bound formula ID in the evidence index.
- Historical THE I objective inputs remain without exact source evidence because the recovered chat snapshot is curated and incomplete.

## Interpretation
A filename alias resolves a documented spelling difference only. A source page match does not establish formula identity. Corroborating evidence does not replace the direct source locator. Generic layer-depth identifiers are not silently equated with Θ/Ρ/Σ-specific identifiers.

## Limitations
- Chat snapshots remain curated, not complete verbatim transcripts.
- Formula types, units, domains, codomains, calibration, derivation and empirical validity remain UNKNOWN or NOT_ASSESSED.
- No parameter value, source equation, objective or runtime behavior was changed.
