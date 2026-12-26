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
