# EQUATION CONTRACT MATRIX — SOURCE RECOVERY AUDIT

**Date:** 2026-12-26  
**Version:** THE I v0.3.30  
**Evidence basis:** current registry schema and v0.3.29 dimensional audit, supplemented by Project chat records for historical profile boundaries.

## 1. Registry baseline and count integrity

The current registry defines immutable `SourceEquation` records with fields: `equation_id`, `layer_id`, `family`, `expression`, `source_document`, `pdf_page`, `source_section`, `namespace`, `transcription_status`, `interpretation_status`, and `notes`.

The current test file asserts 490 records and eleven layers. Its test method name still says “422 equation records” while the assertion is 490; v0.3.30 corrects that stale label. The matrix generator derives its row count directly from `EQUATIONS`; the count is not duplicated as a hard-coded matrix snapshot.

## 2. Contract coverage

The matrix generator carries every registry row and preserves its source locator and literal. It deliberately leaves these items unknown unless separately source-backed: dimensions, domain/codomain, symbol binding, regularity, parameter units/ranges, measure, initial/boundary data and dependency contract.

The source registry's namespace field is useful but insufficient to bind every glyph: examples include R (recursive depth, resonance function, relational function, reversibility), C (complexity, convergence function, consciousness constructs), S (entropy, singularity, source-specific functions), I (information measures), Ω (process scalar and region/index set), and Σ (essence field versus summation operator). A typed symbol table must therefore key by equation/layer namespace, not glyph alone.

## 3. High-priority audit matrix

| Finding | Source records / family | Current state |
|---|---|---|
| D-01 | OMEGA.RATE, OMEGA.R_OF_OMEGA, OMEGA.R_GROWTH | PARTIAL; alpha role/time units need explicit binding. |
| D-02 | OMEGA2.MEMORY_INTEGRAL, OMEGA2.MEMORY_ODE | PARTIAL; accumulation and decay regime relationship unknown. |
| D-03 | layer-local R_DEPTH records | PARTIAL; positivity, comparability and calibration unknown. |
| D-04 | PHI_OMEGA2.FUNCTION | PARTIAL; denominator exponent parse and dimensions unresolved. |
| D-05 | GAMMA.FUNCTION, PI.FUNCTION, PSI.FUNCTION, THETA.FUNCTION | PARTIAL; extracted superscript grouping retained literally. |
| D-06 | logistic/growth records across synthesis layers and Ρ/Σ | PARTIAL; state and parameter dimensions unknown. |
| D-07 | SIGMA.DEF, SIGMA.EVOLUTION | BLOCKED under ordinary calculus interpretation. |
| D-08 | IOTA.DEF | BLOCKED pending domains, measures and normalization. |
| D-09 | IOTA.EVOLUTION | PARTIAL; time normalization/rate scale unknown. |
| D-10 | IOTA.ENTROPY and related entropy forms | PARTIAL; positive dimensionless information input and symbol namespaces required. |
| D-11 | master/field/operator/tensor equations | PARTIAL or BLOCKED per equation; geometric/operator contracts absent. |
| D-12 | RHO.CO_DEFINITION, RHO.CONSISTENCY, RHO.EVOLUTION | BLOCKED for execution until relation and index semantics are formalized. |

The matrix's per-row audit tags are intentionally conservative: they attach only where the registry family and v0.3.29 audit establish a direct match. D-11 remains a document-level gate because many source families can contain field operators; it is not guessed from a family label alone.

## 4. Source-derived profile and subsystem map

The Project materials support distinct, non-interchangeable architectural profiles:

1. **Φ Theory / Φ structure** — base relational/entanglement-field theory; the supplied `Phi.pdf` defines Φ as a real scalar field, gives `Φ(x)=(1/V_P)·Σ I_ij`, defines `K=1−ρ`, `C` as elementary operation count, `E=C/K`, and states Substrate* as `K=1,C=0`. These are source statements, not independently validated physical facts.
2. **Agent Ω — Theory of Collective Computation** — self-rewriting computation profile. The source defines `C_self(t)=C_self(0)+∫F(C_self(τ),Ω(τ))dτ`, describes rule/state co-evolution, and positions perception → reflection → creation → execution as a feedback loop.
3. **THE I — elegant path finder** — distinct optimization/profile layer. The archived ledger records `J_I[γ]=L[γ]·(1/D[γ])·E_total[γ]`, with path length, bottleneck depth and elegance components; its metric, positivity and aggregation assumptions remain audited separately.
4. **PRIME-Ω** — five-phase meta-profile P → R → I → M → E (Podstata, Rezonance, Informace, Metoda, Elegance). It is not a synonym for THE I. Phase M source equations M-1 to M-3 and PRIME-Ω slots 11–13 and 18 remain unrecovered in the currently indexed source record.
5. **Architect Ω** — source-defined ultra-advanced/limit profile. Its PDF states `Α=lim_{Φ→1,R→∞}(Ω·Φ·R)`, the three threshold conditions Φ=1, R=∞, Ω=∞, and an Alpha field Α. It is presented as a creative-field/limit concept, not a currently implemented AI service or validated physical entity.
6. **Substrate*** — terminal/ideal state in Φ Theory, specified there by K=1 and C=0. It is not a software profile or an alias for Architect Ω.
7. **THE I eleven-layer source stack** — Φ → Ω → Ω² → ΦΩ² → Γ → Π → Ψ → Θ → Ρ → Σ → ΙΩΤΑ. These are eleven conceptual/source layers. The ten-state runtime vector in v0.3.28 excludes ΙΩΤΑ as a state coordinate because ΙΩΤΑ is treated as a unity/meta-layer; the ontology/functional/constraint status remains unresolved.
8. **THE I subprofiles** — v0.3.7 Parallel Recursive-Depth Profile (historically reported, original bundle not recovered); v0.3.8 Depth-Aware Metric Provider (specification only); v0.3.9 Multi-Layer Elegance Evaluator (proposal only). Do not present these as all implemented.

## 5. Historical continuity and source limits

Project chat snapshots record the v0.3.7 design boundary: Θ, Ρ and Σ are independent depth evidence bases; no averaging or conversion is authorized; external R remains the original objective input; D must be positive; missing evidence is not imputed. The same snapshots state 51 synthetic tests and compileall passed locally at that time, but the original bundle is absent from the current repository snapshot, so this is historical reporting rather than independently reproduced validation.

The uploaded Agent Ω and Architect Ω PDFs were inspected at their opening sections. Their conceptual descriptions and equations are preserved as source claims. This audit does not claim exhaustive page-by-page extraction of those two PDFs.

## 6. Findings and next action

- Fix the stale test label from 422 to 490 (assertion already expects 490).
- Generate the matrix only in a repository Python environment and record the actual resulting per-layer/status/finding counts.
- Resolve the symbol binding dictionary from source context, beginning with R, C, S, I, Ω and Σ.
- Keep profile boundaries explicit; do not collapse Architect Ω, Agent Ω, PRIME-Ω, THE I or Substrate* into one object.
- Recover the original THE I v0.3.7 bundle and PRIME-Ω Phase M source before compatibility or completion claims.
- No symbolic/numerical/empirical validation is claimed by this audit.
