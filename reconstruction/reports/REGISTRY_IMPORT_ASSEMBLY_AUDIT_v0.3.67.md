# v0.3.67 — Registry import and assembly audit

## Scope
Reconstruct the literal import/assembly path used by `reconstruction/the_i/equation_registry.py` to build `_ALL_ROWS`, `EQUATIONS`, and `EQUATIONS_BY_ID`.

## Method
- Read the live Python tuple objects imported by the registry for each source collection.
- Extract the exact concatenation order of `_ALL_ROWS` from the registry AST.
- Record each collection's row count, offset interval, layer distribution and deterministic tuple digest.
- Compare qualified formula IDs, exact eight-field source tuples, source-occurrence signatures (layer + literal expression + physical page), and source signatures that also include section labels.
- Report `len(EQUATIONS)` separately from `len(EQUATIONS_BY_ID)`, since a dictionary can hide repeated IDs by overwriting earlier entries.
- Recompute the full audit in the validator and test collection ordering, contiguous offsets, count agreement and rejection of semantic-resolution claims.

## Interpretation boundary
A repeated formula ID is an identifier collision in the current assembly, not proof that the underlying statements are mathematically equivalent. A repeated source signature is evidence that multiple collections contribute the same literal layer/expression/page signature, not proof that either record is erroneous. Exact tuple equality is limited to stored metadata. Different section labels may represent repetition, expanded context or a transcription decision; intent is UNKNOWN.

The audit does not infer execution reachability, runtime consumer behavior, canonical identity, author intent, semantic equivalence, mathematical derivation, dimensional validity or empirical validity. No source collection, row, formula ID, equation or registry content is modified.

## Expected invariant
The primary registry remains 490 rows. If the current source composition or identifier index fails this invariant, CI must surface the discrepancy rather than silently normalize or repair it.
