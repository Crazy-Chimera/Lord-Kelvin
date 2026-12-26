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

## Observed import assembly

The runtime audit found 14 tuple collections assembled in this exact order. The contribution sizes were:

| Order | Collection | Rows | Registry offsets |
|---:|---|---:|---:|
| 1 | `_ROWS` | 59 | 0–58 |
| 2 | `EXTENDED_ROWS` | 80 | 59–138 |
| 3 | `OMEGA2_APPENDIX_ROWS` | 5 | 139–143 |
| 4 | `PHI_SOURCE_ROWS` | 10 | 144–153 |
| 5 | `OMEGA_SOURCE_ROWS` | 40 | 154–193 |
| 6 | `OMEGA2_SOURCE_ROWS` | 17 | 194–210 |
| 7 | `PHI_OMEGA2_SOURCE_ROWS` | 28 | 211–238 |
| 8 | `GAMMA_SOURCE_ROWS` | 27 | 239–265 |
| 9 | `PI_SOURCE_ROWS` | 33 | 266–298 |
| 10 | `PSI_SOURCE_ROWS` | 39 | 299–337 |
| 11 | `THETA_SOURCE_ROWS` | 41 | 338–378 |
| 12 | `RHO_SOURCE_ROWS` | 43 | 379–421 |
| 13 | `SIGMA_SOURCE_ROWS` | 34 | 422–455 |
| 14 | `IOTA_SOURCE_ROWS` | 34 | 456–489 |
| | **Total** | **490** | **0–489** |

The 490 assembled rows equal the runtime `EQUATIONS` count and the `EQUATIONS_BY_ID` dictionary count. `validate_equation_registry()` returned no issues. There are zero repeated qualified formula-ID groups and zero exact full-tuple duplicate groups.

## Cross-collection source-occurrence overlaps

There are 11 layer + literal-expression + physical-page signatures represented in more than one collection:

- **10 Ρ Appendix B occurrences** appear in both `EXTENDED_ROWS` and `RHO_SOURCE_ROWS`. Their qualified IDs are distinct (for example, `RHO.EXPANSION` vs `RHO.EXPANSION_APPENDIX_B`, `RHO.CONSCIOUSNESS` vs `RHO.CONSCIOUSNESS_APPENDIX_B`, and analogous pairs for information, spectrum, Bell, damping, consciousness/measurement effect, dark energy, coherence time and frequency). These ten are the same set examined by the v0.3.64 RHO module-collection audit.
- **One ΦΩ² depth-ratio occurrence** appears in `_ROWS` and `PHI_OMEGA2_SOURCE_ROWS`, with IDs `PHI_OMEGA2.R_DEPTH` and `PHI_OMEGA2.RESONANCE_DEPTH`.

Only one of these 11 groups also has the same source-section label across both collections: the ΦΩ² depth-ratio pair (`§5.1.3`). The ten Ρ pairs have source-section metadata differences. The exact local keys, source notes and other tuple fields remain distinct as recorded in v0.3.65.

This gives a more precise description of the apparent duplicates: **they are repeated source-occurrence signatures under distinct qualified formula IDs, not duplicate IDs or exact duplicate registry tuples.** The audit does not decide whether the repeated rows are intentional alternate catalog bindings, redundant imports, or source transcription duplication.

## CI result for the measured snapshot

CI #581 (`51930173198`) executed on commit `52ccd4aabe1290966297036d5ab3f2f48ac10f28` and passed: compileall and 308 standard-library tests succeeded. The v0.3.67 validator reported 0 errors and 11 UNKNOWN source-occurrence review diagnostics. This is structural assembly validation, not semantic or mathematical validation.
