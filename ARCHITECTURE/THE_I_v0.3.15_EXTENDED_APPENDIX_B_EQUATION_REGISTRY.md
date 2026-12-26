# THE I v0.3.15 — Extended Appendix B equation registry

Date: 2026-12-26  
Baseline: v0.3.14 cross-layer coverage audit  
Scope: source transcription and catalogue coverage for Appendix B Core Equations 1–15 in eight later-layer PDFs.

## 1. Result

The unified equation registry now contains **139 literal source records**. This includes the original 59 records and 80 additional transcriptions: Appendix B item 5 and items 7–15 for each of eight layer documents:

- ΦΩ² — Resonance
- Γ — Convergence
- Π — Meaning
- Ψ — Unified Expression
- Θ — Autognosis
- Ρ — Relational Co-definition
- Σ — Essence
- ΙΩΤΑ — Unity

For each of these eight PDFs, the registry now covers the numbered Core Equations 1–15. This statement is limited to the Appendix B sequences in those eight documents. It does **not** mean all mathematical material in all eleven PDFs has been transcribed.

## 2. Record structure

The existing `SourceEquation` record remains unchanged:
- stable equation ID (`LAYER.SUFFIX`);
- layer ID and family;
- literal extracted expression;
- exact source PDF filename;
- one-based physical PDF page;
- source section locator;
- qualified symbol namespace;
- transcription and interpretation status;
- notes.

The extension is stored in `reconstruction/the_i/appendix_b_extended_rows.py` and merged into the public catalogue in `reconstruction/the_i/equation_registry.py`. Existing record IDs and fields are preserved.

## 3. Added equation families

For each of the eight layer PDFs, the new records cover:
- item 5 — field damping;
- item 7 — spectrum;
- item 8 — fundamental frequency;
- item 9 — information expression;
- item 10 — consciousness expression;
- item 11 — dark-energy expression;
- item 12 — expansion expression;
- item 13 — Bell-violation expression;
- item 14 — coherence-time expression;
- item 15 — consciousness-effect expression.

The source's numbering gap at item 6 is intentional: item 6 (feedback) was already present in the v0.3.13 registry.

## 4. Updated catalogue counts

| Layer | Records |
|---|---:|
| Φ — Structure | 3 |
| Ω — Process | 3 |
| Ω² — Memory | 5 |
| ΦΩ² — Resonance | 16 |
| Γ — Convergence | 16 |
| Π — Meaning | 16 |
| Ψ — Expression | 16 |
| Θ — Self-knowledge | 16 |
| Ρ — Relational co-definition | 16 |
| Σ — Essence | 16 |
| ΙΩΤΑ — Unity | 16 |
| **Total** | **139** |

These counts are catalogue records, not a count of every equation-like statement or formula in the full PDFs.

## 5. Source locator map for the new records

| Layer | New items | Physical PDF pages |
|---|---|---|
| ΦΩ² | 5, 7–10 | 54 |
| ΦΩ² | 11–15 | 55 |
| Γ | 5, 7–15 | 57 |
| Π | 5, 7 | 24 |
| Π | 8–15 | 25 |
| Ψ | 5, 7–12 | 25 |
| Ψ | 13–15 | 26 |
| Θ | 5, 7–15 | 39 |
| Ρ | 5, 7–15 | 22 |
| Σ | 5, 7–15 | 22 |
| ΙΩΤΑ | 5, 7–15 | 58 |

Each new record carries its individual page and Appendix B item locator. The exact source filenames remain in the canonical `DOCS` mapping.

## 6. Source interpretation boundaries

This increment adds transcriptions only. It does not choose between, combine, or repair:
- evolution, growth, and damping equations that independently state derivatives of the same field;
- the source's different uses of (R), (C), (S), and (Sigma);
- unresolved dimensional and normalization requirements;
- source claims about consciousness, Bell violation, dark energy, expansion, or coherence time.

The new rows use separate namespaces for spectrum, frequency, information, consciousness, dark energy, expansion, Bell, coherence, and consciousness-effect expressions. Shared glyphs do not imply shared mathematical types.

The equations are recorded as source statements, not accepted as empirically established physical laws.

## 7. Validation performed

- Re-opened the eight primary PDFs and extracted the relevant Appendix B pages directly.
- Checked the extension data structurally: 80 rows; 10 unique IDs per layer; all eight expected layers; exact item set `{5, 7, 8, 9, 10, 11, 12, 13, 14, 15}` for every layer; unique IDs; all rows have the expected tuple structure.
- Updated the unit-test source to assert 139 total records, all ten new equation families for each of the eight layers, and source locator presence.
- A Python test suite was **not run in this increment**. Structural inspection of the connector-returned source is not represented as a passing Python test run.
- No full repository test suite or CI run was performed.

## 8. Remaining source-recovery work

The next source-completeness pass must inspect mathematical summaries and in-body equations in Φ, Ω, and Ω², plus any equation-like material outside the Appendix B sequences already catalogued. The current count of 139 is not a claim of exhaustive transcription of all eleven PDFs.

## 9. THE I implementation boundary

No layer-value evaluator, objective formula, public API, or historical v0.3.7 compatibility contract changed. The historical EXTERNAL/THETA/RHO/SIGMA profile remains unchanged. This registry is an evidence catalogue and does not authorize eleven-layer numerical aggregation.
