# THE I — Source equation registry (v0.3.13 research increment)

**Date:** 2026-12-26  
**Status:** source transcription catalogue; not a numerical solver.  
**Primary evidence:** all eleven uploaded layer PDFs, with physical PDF page numbers (one-based).

## 1. Purpose and boundary

This increment adds a machine-readable catalogue of 59 equation statements across all eleven layer documents. Each record contains a stable ID, layer ID, equation family, literal extracted expression, source PDF filename, one-based PDF page, source section, and a symbol namespace. The catalogue preserves the text-extraction spelling and records selected source ambiguities.

It does not normalize algebra, infer missing operators, solve equations, assign units, validate physical claims, or feed new layer values into THE I. The historical v0.3.7 boundary remains unchanged: the source/chat-reported objective takes externally supplied R; the wider layer-PDF equations are not automatically promoted into that API.

## 2. Coverage

| Layer | Equations | Main source locations |
|---|---:|---|
| Φ — Structure | 3 | pp.10, 13–14 |
| Ω — Process | 3 | pp.2, 17 |
| Ω² — Memory | 5 | pp.2, 47–48 |
| ΦΩ² — Resonance | 6 | pp.19, 54 |
| Γ — Convergence | 6 | pp.18, 57 |
| Π — Meaning | 6 | pp.8, 24 |
| Ψ — Unified Expression | 6 | pp.9, 25 |
| Θ — Autognosis | 6 | pp.13, 39 |
| Ρ — Relational Co-definition | 6 | pp.8, 22 |
| Σ — Essence | 6 | pp.8, 22 |
| ΙΩΤΑ — Unity | 6 | pp.18, 58 |
| **Total** | **59** | **11 primary PDFs** |

The 59 records focus on field definitions, composite functions, evolution/growth/feedback laws, recursive-depth definitions, and the Φ elegance expression. They are not an exhaustive transcription of every equation, prediction, or experimental proposal in the PDFs.

## 3. Source and symbol distinctions

### R is not one universal variable

The registry gives distinct namespaces to:
- Ω's function R(Ω);
- layer-specific local/background depth ratios;
- ΦΩ²'s resonance function R(Φ, Ω, Ω²);
- Ρ's relational consistency function R(Φ, Ω, Ω², ΦΩ², Γ, Π, Ψ, Θ);
- Σ's ground function R(…)=Σ.

Identical typography does not establish identical mathematical type, units, calibration, or operational meaning.

### C is overloaded

The Φ document uses C for complexity in E=C/K. Other documents use C(…) for convergence functions, and C_X for consciousness constructs. The registry does not equate these.

### Ρ and Σ

The Ρ document explicitly states that ⟷ means mutual co-definition. Its evolution equation also uses Σ as a summation operator; this is not the essence field Σ.

The Σ PDF states both:
- Σ = ∫ Ρ dΡ
- dΣ/dt = (1/Ρ)·dΡ/dt

Under ordinary calculus, differentiating the displayed integral with respect to time gives Ρ·dΡ/dt, not (1/Ρ)·dΡ/dt. Both source statements are preserved and the inconsistency is flagged; neither is silently corrected.

### Ω²

The source contains both the time-accumulation definition Ω²(x,t)=∫₀ᵗ ΦΩ and the decay equation dΩ²/dt=ΦΩ−λΩ². The registry preserves both. Their common regime, boundary condition, and interpretation are not specified by the transcribed statements alone.

### Extracted superscripts

The Ψ and Θ composite-function denominators contain expressions such as ΦΩ²⁶ and ΦΩ²⁷ in PDF text extraction. Their superscript grouping is preserved literally and is not normalized into a guessed product/power expression.

## 4. Implementation

- `reconstruction/the_i/equation_registry.py` — immutable `SourceEquation` records and 59 literal entries.
- `reconstruction/tests/test_equation_registry.py` — eight tests for coverage, unique IDs, locators, registry integrity, Ρ co-definition, symbol collisions, the Σ inconsistency, and R namespace separation.
- `reconstruction/the_i/layer_registry.py` remains the semantic layer inventory; this new module is the equation-level companion.

## 5. Validation result and scope

The local isolated source-equation catalogue validation completed with:
- 59 records across 11 layers;
- no duplicate equation IDs;
- no registry validation issues;
- 8/8 synthetic tests passed;
- compileall passed.

This is a local isolated test of the clean-room catalogue and test logic, not a full repository test suite or CI run. It does not validate the theory empirically or claim compatibility with the unrecovered original THE I v0.3.7 source.

## 6. Next source gate

The next increment should audit every remaining Appendix B item and every in-body equation, then reconcile any duplicate/conflicting equations across the layer volumes. In particular:
1. compare alternate evolution and growth equations within each layer;
2. record source equation IDs without conflating field dynamics with recursive-depth dynamics;
3. extract parameter and domain statements without inventing units;
4. compare the detailed layer PDFs with Agent Ω, Architect Ω, and Phi.pdf while keeping each document's provenance namespace separate;
5. preserve disagreements as conflicts requiring an explicit source decision.

No objective, v0.3.7 API, or numeric aggregation rule changes in this increment.
