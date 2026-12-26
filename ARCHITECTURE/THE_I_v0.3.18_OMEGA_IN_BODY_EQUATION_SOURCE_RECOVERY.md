# THE I v0.3.18 — Ω in-body equation source recovery

Date: 2026-12-26

## Scope

This increment surveys the complete 34-page supplied source PDF:

`2. Ω – PROCESS (THE STORY OF REALITY)(1).pdf`

The PDF text was extracted page by page. The source catalogue now includes 40 additional Ω-layer records from the body of this document. The unified equation registry grows from 154 to 194 records.

## Implementation

- `reconstruction/the_i/appendix_b_omega_source_rows.py` stores the 40 new source records.
- `reconstruction/the_i/equation_registry.py` appends these records to the unified registry.
- `reconstruction/tests/test_equation_registry.py` expects 194 records and checks representative Ω equations and page/section locators.

The file name retains the established `appendix_b_*` naming pattern for supplemental source rows, although this increment is specifically an in-body extraction and not an Appendix B transcription.

## Coverage by source pages

| PDF pages | Source sections | Coverage |
|---|---|---|
| 3–4 | §§1.1, 1.3 | Φ definition and static master equation as restated in the Ω document |
| 7–8 | §4.2 | Extended master equation, Ω-dependent cosmological/gravity terms, information tensor, complexity and couplings |
| 9–11 | §§5.1–6.3 | Operator, commutator, spectrum, variance, entropy, Landauer extension, work, information flow and channel capacity |
| 12–14 | §§7.2–8.3 | Curvature, gravitational-wave amplitude/spectrum, uncertainty, coherence, density-matrix dynamics, quantum computation and error |
| 15–16 | §§9.2–10.3 | Arrow-of-time condition, reversibility, Hubble expansion, structure growth and CMB fluctuation |
| 17–18 | §§10.4–11.3 | Substrate arrival-time integral and critical Ω threshold |
| 20–21 | §§13.1–13.3 | Network, global and noosphere expressions |

The Ω process-rate equation already in the registry (p.2), the depth function and its growth law (p.17), and the repeated growth law (p.18) were not added a second time. Repeated master, gravity, entropy and cosmological expressions were consolidated when they represented the same equation. Where the source prints a distinct argument list, as for Λ(Φ, Ω) and Λ(Ω), the records remain distinct.

## Source-fidelity and interpretation boundaries

- Expressions preserve the extracted source notation. No algebraic normalization or physical validation is implied.
- The Ω PDF restates the Φ-field definition and master equation. Their presence in the Ω layer is recorded as source provenance, not as proof that the two theories use identical operational definitions.
- The source calls Ω a process/self-actualization measure and presents numerous physics-like extensions. Their presence in the PDF does not establish empirical support.
- The extended uncertainty relation is transcribed as a source proposal, not as an experimentally established replacement for Heisenberg's relation.
- The density-matrix expression labelled “Decoherence” is preserved literally; its commutator form is not silently repaired.
- The arrow-of-time equivalence and reversibility function are recorded as stated. No proof is supplied in this increment.
- The Substrate arrival-time integral is recorded literally. The accompanying prose asserts convergence and finite arrival, but the document does not provide a sufficient Ω(t) growth law here to establish convergence.
- `R_ev` is kept in a reversibility namespace and is not conflated with recursive depth `R`.
- The source's numerical threshold `Ω_crit ≈ 0.5` is a source-stated threshold, not an empirically validated critical constant.
- The collective formulas on pp.20–21 are source statements; Φ_net, R_avg, and global quantities lack a reproducible measurement/calibration contract in this source passage.

## What this increment does not change

No THE I objective, public API, runtime behavior, layer aggregation, external-R contract, or v0.3.7 compatibility claim changes. The registry remains an evidence catalogue, not an executable physical model.

## Validation status

The source-page survey and structural record count were reviewed during authoring. The repository's Python unit tests and CI were not run in this increment. The new tests are committed as test source only.
