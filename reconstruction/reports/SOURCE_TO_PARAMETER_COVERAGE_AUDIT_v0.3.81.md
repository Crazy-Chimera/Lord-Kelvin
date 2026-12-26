# v0.3.81 — Source-to-parameter coverage and formula interface audit

## Purpose and authority boundary

This audit compares the current 490-row source equation registry with the 25 profile-parameter records, their 25 formula-binding review records, and the 11-primary-PDF source manifest.

It is a provenance and interface-evidence inventory. It does not infer a complete input/output signature from a glyph, approve a candidate alias, or interpret every equation as a parameter definition.

## Inventory

- Source equation registry: 490 records, across all 11 layer IDs.
- Primary layer PDFs: 11 documents, with page ranges checked against the source document manifest.
- Profile parameter registry: 25 records.
- Formula-binding review records: 25, with one review record per parameter binding.
- Candidate formula aliases: 14, all explicitly unapproved and requiring human review; these point to 12 distinct source formula rows.
- Parameters without a source-equation target: 11, kept unresolved because their provenance is a chat snapshot, design target, external corpus, or source expression not represented as a formula-registry row.
- Approved parameter-to-formula bindings: 0.
- Exact matches between a parameter record's declared formula ID and the 490-row source equation ID set: 0.

The formula registry count describes source transcription rows, not 490 distinct mathematical constructs. Duplicate/collision review remains a separate concern and this audit does not deduplicate the source catalogue.

## Coverage classification

Every source formula receives one of the following documentary states:
- `EXACT_PARAMETER_FORMULA_REFERENCE` — an existing parameter record's declared formula ID exactly matches the source formula ID.
- `UNAPPROVED_CANDIDATE_ALIAS_REFERENCE` — one or more review-only candidate aliases point to the source formula and page.
- `EXACT_AND_CANDIDATE_REFERENCES` — both forms of reference exist.
- `NO_EXPLICIT_PARAMETER_BINDING_EVIDENCE` — no parameter binding record explicitly references that formula.

The CI inventory currently classifies 12 formula rows as `UNAPPROVED_CANDIDATE_ALIAS_REFERENCE` and 478 as `NO_EXPLICIT_PARAMETER_BINDING_EVIDENCE`; no formula row currently has an exact parameter formula-ID match. The final state is not a defect verdict. Many source equations are evolution laws, identities, functions, constraints, or auxiliary expressions rather than standalone scalar parameters. A missing explicit binding must not be interpreted as a missing source parameter or as permission to invent one.

## Per-layer source equation inventory

| Layer | Registry rows |
|---|---:|
| Φ | 13 |
| Ω | 43 |
| Ω² | 27 |
| ΦΩ² | 44 |
| Γ | 43 |
| Π | 49 |
| Ψ | 55 |
| Θ | 57 |
| Ρ | 59 |
| Σ | 50 |
| ΙΩΤΑ | 50 |
| **Total** | **490** |

The manifest contains 14 documents in total: the eleven primary layer PDFs, two supplemental sources and one additional reference. Only the eleven primary PDFs participate in the layer equation page-bound checks.

## Parameter-side classification

The parameter-side inventory preserves:
- owner profile and namespace;
- parameter ID and declared formula ID;
- candidate formula ID, if any;
- candidate approval state;
- source document and locator;
- unresolved status where the original evidence is not an equation row in the 11-layer registry.

Candidate aliases are never silently promoted. A proposed binding must point to an existing equation ID and match its source document and physical PDF page. The audit rejects any record marked approved, because the current proposal has no reviewed approval evidence.

## Source page and layer interface checks

For every source equation, the audit checks:
- unique formula ID;
- known layer ID;
- source document equals the layer's manifest document;
- physical PDF page is within the manifest page count;
- complete coverage of the eleven primary layer documents.

The audit does not derive semantic input/output signatures from formula text. Lexical symbol overlap is not used as a substitute for types, direction, dependency or causality.

## Key findings

1. Source equation coverage and parameter coverage are different inventories. A 490-row formula registry cannot be expected to map one-to-one to 25 scalar/profile parameter records.
2. Fourteen parameter rows have candidate aliases to layer equations, but all remain review-only. These aliases identify plausible source locations; they do not prove semantic binding.
3. Eleven parameter rows remain unbound to a source equation in the layer registry. This includes THE I historical objective quantities, PRIME-Ω targets, Agent Ω self-state, Architect Ω limit and Substrate* values.
4. Parameter formula IDs and candidate formula IDs are deliberately reported separately. An identifier mismatch is not silently rewritten.
5. The current evidence does not establish a complete executable interface for any of the eleven layers. Input/output types, units, domains, codomains, admissibility and dimensional contracts remain UNKNOWN or outside this audit.

## Added artifacts

- `reconstruction/the_i/source_parameter_coverage_audit.py`
- `reconstruction/tests/test_source_parameter_coverage_audit.py`
- CI step: `python -m the_i.source_parameter_coverage_audit`

Regression tests cover source page bounds, duplicate formula IDs, candidate source-locator mismatch, unresolved parameters claiming a formula target, unapproved-alias enforcement and the distinction between an unbound formula and a missing parameter.

## Limits

No source equation, parameter formula ID, THE I objective, or runtime behavior is modified. No aliases are approved. No formulas are normalized, solved or repaired. No dimensional, semantic, causal, empirical or mathematical validity is asserted. The report does not claim exhaustive transcription accuracy beyond the existing equation registry and source-manifest evidence.
