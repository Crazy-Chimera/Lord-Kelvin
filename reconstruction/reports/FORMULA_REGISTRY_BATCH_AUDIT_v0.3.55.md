# v0.3.55 — Formula registry batch audit

## Scope
Applies the deterministic resumable batch engine to all 490 source formula records. Each input record preserves formula ID, layer, family, namespace, source document, physical PDF page and literal expression.

## Processor
The stable processor ID is agent-omega.formula-registry-lexical-profile/0.3.55. It computes:
- SHA-256 of the literal expression.
- Character count.
- Integral, derivative-notation, logarithm and limit candidates.
- Presence of selected arithmetic/relation operators.

Every output is marked LEXICAL_ONLY and mathematical validity NOT_ASSESSED.

## Resume protocol
- Chunk size: 25.
- Total expected chunks: 20.
- Self-check pauses after 7 chunks (175 records), resumes from the committed cursor, and compares outputs and final checkpoint hash with a single-pass run.
- Checkpoint files are temporary self-check artifacts; no checkpoint is committed as a source artifact.

## Interpretation boundary
This validates deterministic batching, source-order preservation and checkpoint integrity over the full 490-row registry. It does not parse formulas completely, infer types or units, solve equations, validate derivations or assert empirical truth.
