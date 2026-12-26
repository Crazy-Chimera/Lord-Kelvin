# THE I — Canonical eleven-layer semantic registry

**Date:** 2026-12-26  
**Status:** source-grounded registry; numeric evaluation remains blocked.  
**Evidence:** eleven uploaded layer PDFs, the three available conversation snapshots, and the existing v0.3.10–v0.3.12 audits.

## 1. Purpose

This registry turns the existing eleven-layer source map into a stable semantic inventory for code. It records source glyphs, exact PDF filenames, one-based page locators, source equations, semantic roles, explicitly named source inputs, co-definition edges, and unresolved measurement issues.

It is **not** a numerical model, a causal graph, or a reconstruction of the missing standalone THE I prompt.

## 2. Source and history findings

The available conversation history establishes the following implementation boundary:

- The v0.3.7 report names Θ, Ρ, and Σ as separate recursive-depth diagnostic bases.
- Each diagnostic basis has its own path minimum.
- Missing evidence is not imputed; no averaging or automatic conversion occurs.
- Externally supplied R alone feeds the historical THE I objective.
- The reported historical test result is 51 passed, but the original v0.3.7 source ZIP/Python tree is not recovered here; that result is a chat-reported historical result, not a test run repeated by this registry increment.

The wider PDF corpus contains more R definitions than the v0.3.7 profile: Φ conceptual nested-self-model depth; Ω process-coupled depth; and eight local/background log-ratio forms in Ω², ΦΩ², Γ, Π, Ψ, Θ, Ρ, and Σ, plus ΙΩΤΑ. This expanded source inventory does not authorize silently expanding the v0.3.7 API.

The three chat snapshots are partial snapshots, not a complete export of all Project conversations. The standalone THE I prompt remains unrecovered. IZO-Φ v6.0 is a separate prompt family and is not substituted for it.

## 3. Registry entries

| ID | Glyph | Primary PDF locator | Recorded depth statement | Measurement state |
|---|---|---|---|---|
| PHI | Φ | Structure, p.37 | R as number of nested self-model layers; conceptual scale 0, 1, 2, 3+ | CONCEPT_ONLY |
| OMEGA | Ω | Process, pp.3, 7, 17 | Ω relative-rate equation; R(Ω) logarithmic function; Ω-controlled R ODE | MEASUREMENT_PARTIAL |
| OMEGA2 | Ω² | Memory, pp.13, 22, 26, 48 | Local/background log ratio; memory accumulation/decay equations; R_total = R + R_memory | MEASUREMENT_PARTIAL |
| PHI_OMEGA2 | ΦΩ² | Resonance, pp.19, 24, 54 | Local/background log ratio and resonance-controlled R ODE | MEASUREMENT_PARTIAL |
| GAMMA | Γ | Convergence, p.18 | Local/background log ratio | FORMULA_ONLY |
| PI | Π | Meaning, p.8 | Local/background log ratio | FORMULA_ONLY |
| PSI | Ψ | Expression, p.9 | Local/background log ratio | FORMULA_ONLY |
| THETA | Θ | Self-Knowledge, p.13 | Local/background log ratio | FORMULA_ONLY |
| RHO | Ρ | Relational Co-definition, pp.8, 10, 22 | Co-definition relation; local/background log ratio; Ρ-controlled R ODE | MEASUREMENT_PARTIAL |
| SIGMA | Σ | Essence, pp.8, 10, 22 | Σ integral; local/background log ratio; Σ-controlled R ODE | MEASUREMENT_PARTIAL |
| IOTA | ΙΩΤΑ | Unity, p.18 | Local/background log ratio | FORMULA_ONLY |

The code preserves the filename beginning with Latin P for the relational document while storing the printed body glyph as Greek capital rho Ρ and the stable machine ID RHO.

## 4. Dependency semantics

source_inputs records variables explicitly appearing as inputs in a source expression. co_definition_edges records the mutual relation stated by the Ρ document. Neither field is silently converted into a directed causal or execution graph.

In particular, Ρ's source relation is mutual/co-definitional. A future graph implementation must preserve that relation type and must not infer that every edge is a one-way computational dependency. The current validator's dependencies field remains empty until directed dependency semantics are independently justified.

## 5. Important source distinctions retained

1. **R is overloaded.** Repeated notation does not establish common units, calibration, or convertibility.
2. **Ω dynamics are distinct.** The source function R(Ω), the R growth ODE, and the Ω relative-rate equation are retained as separate statements. Any jointly implied Ω evolution equation is derived interpretation, not a source equation.
3. **Ω² has an unresolved relation.** Its plain accumulation integral and decay ODE coexist; the registry preserves both and does not choose a regime.
4. **Layer-local R does not replace THE I external R.** The historical v0.3.7 chat boundary remains unchanged.
5. **No R ODE is copied.** Explicit R-growth ODEs were located for Ω, ΦΩ², Ρ, and Σ; no matching local/background R ODE was located in the reviewed passages for Γ, Π, Ψ, Θ, or ΙΩΤΑ.
6. **No numeric values are populated.** Unit, normalization, acquisition, calibration, uncertainty, support, and missingness contracts remain incomplete.

## 6. Gate status

All eleven entries are designed to pass registry validity (Gate 1), because each has a primary PDF locator, semantic role, and recorded source statement. All eleven remain blocked for numeric use (Gate 2). The registry test suite checks this separation with synthetic metadata; it does not validate the theory empirically or calculate any layer field.

## 7. Files

- Runtime registry: reconstruction/the_i/layer_registry.py
- Tests: reconstruction/tests/test_layer_registry.py
- Existing gate contract: ARCHITECTURE/THE_I_v0.3.12_LAYER_INPUT_ADMISSIBILITY_GATE.md
- Existing source map: ARCHITECTURE/THE_I_ELEVEN_LAYER_DEPTH_MAP_2026-12-26.md

## 8. Non-goals

This increment does not change THE I's objective, the reported v0.3.7 depth API, any source equation, PRIME-Ω, or Architect Ω. It does not claim that the original THE I prompt or v0.3.7 source bundle has been recovered.
