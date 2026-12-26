# v0.3.55 — Deterministic formula fingerprint index

## Scope
Indexes literal expression fingerprints for the 490 primary eleven-layer formulas and four supplemental formula records. Uses the v0.3.53/v0.3.54 resumable batch engine with a stable processor ID and chunk size 50.

## Method
- NFC-normalize and remove whitespace only; preserve all mathematical glyphs, operators, grouping and expression order.
- Store both raw-expression SHA-256 and normalized-expression SHA-256.
- Preserve formula ID, corpus ID, source document and physical page locator.
- Group identical normalized strings into exact-literal collision groups.
- Exclude the Γ Substrate* state assertion from formula records.
- Run the index in 10 deterministic chunks; the checkpoint is hash chained and validated by the batch engine.

## Known cross-corpus collision
The Agent Ω process-rate expression and the Ω-layer OMEGA.RATE expression produce the same normalized literal fingerprint. The source IDs and corpora remain distinct; this is a literal-string collision only. It does not establish semantic identity or repair the Omega_process parameter binding.

## Validation boundary
The validator reconstructs each fingerprint and collision group from current registries, checks record coverage and source locators, and requires the known Agent Ω/Ω literal match. It does not establish formula equivalence, units, derivation, mathematical validity or empirical truth. UNKNOWN semantic identity is retained for every record.


## Executed result
- Primary formulas: 490; supplemental formulas: 4; Substrate* state assertion excluded: 1.
- Indexed formula records: 494; unique normalized fingerprints: 469.
- Literal collision groups: 24 containing 49 records; 23 groups are primary-only and 1 is cross-corpus.
- The cross-corpus collision is the Agent Ω process-rate expression and the Ω-layer OMEGA.RATE expression. They remain separate source records with semantic identity UNKNOWN.
- Deterministic batch size 50, 10 chunks. CI #293 (`51923943650`) passed with 201 tests; fingerprint validator reported 0 errors and 494 UNKNOWN semantic identities.
