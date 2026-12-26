# v0.3.79 — Depth parameter source binding and THE I scope

## Documentary result

The primary layer source set contains nine local/background logarithmic depth definitions. The historical THE I v0.3.7 snapshot names exactly three parallel diagnostic bases (Θ, Ρ, Σ), while explicitly retaining externally supplied R as the only depth input to the original objective.

The six additional source-defined candidates are Ω², ΦΩ², Γ, Π, Ψ and ΙΩΤΑ. Their existence in source PDFs does not add them retroactively to the historical v0.3.7 diagnostic profile.

## Parameter registry reconciliation

The profile parameter registry now contains one distinct record for each of the nine layer-local ratios. Each record:
- is owned by `the_i_eleven_layer_stack`;
- has its own layer namespace and parameter ID;
- points to its own primary PDF and physical-page locator;
- remains `SOURCE_REVIEWED` / `PARTIAL`, not a fully typed or calibrated measurement;
- has no inferred units, calibration, value, or cross-layer conversion.

Consumer boundaries:
- Θ, Ρ and Σ are allowed as separate diagnostic evidence in THE I, as recorded by the v0.3.7 snapshot.
- Ω², ΦΩ², Γ, Π, Ψ and ΙΩΤΑ remain source-layer candidates only; they are not authorized THE I v0.3.7 consumers.
- `R_external` remains a separate THE I objective parameter, owned by `the_i`, with `THE_I.J_I` as its formula binding.

## Exact historical boundary

The curated source chat states:
1. Θ, Ρ and Σ are evaluated separately.
2. Each basis has its own path minimum.
3. Incomplete evidence is not imputed.
4. No averaging or automatic conversion between bases.
5. The objective requires D>0.
6. Externally supplied R remains the sole depth input to the original objective.

This is not a claim that the original v0.3.7 bundle is present: the chat snapshot reports a local implementation and a downloadable ZIP, but that ZIP is not recovered in the current repository evidence. The snapshot is curated, not a complete verbatim conversation transcript.

## Validator and tests

Added:
- `reconstruction/the_i/depth_parameter_source_scope_validator.py`
- `reconstruction/tests/test_depth_parameter_source_scope.py`
- CI invocation in `.github/workflows/reconstruction-ci.yml`

The validator checks exact nine-row coverage, unique parameter IDs, layer ownership, namespaces, glyphs, source document and formula locator, partial status, the three historical THE I diagnostic consumers, the six unpromoted candidates, and the independent external objective R binding.

Mutation tests ensure that a candidate cannot be promoted into v0.3.7 scope, Θ/Ρ/Σ cannot be silently removed from the historical diagnostic set, external R cannot be replaced by a layer-local R, and source locators cannot be cross-bound between layers.

## Limits

This is provenance and scope validation. It does not establish common calibration, dimensional compatibility, semantic equivalence, mathematical validity, numerical values, or empirical validity. The nine ratios remain separate constructs despite sharing a logarithmic form.
