# v0.3.82 — Candidate formula alias source-page review

## Purpose

This iteration continues the v0.3.81 source-to-parameter coverage audit by directly inspecting the physical PDF pages cited by all 14 candidate formula aliases. The review verifies that the proposed target formula ID, primary source document and physical page agree with the repository's source equation row and the binding proposal.

**It does not approve any parameter-to-formula binding.** Page-level co-location establishes source-locator support only, not semantic role, type, units, calibration, or runtime compatibility.

## Inventory

- Candidate alias records in v0.3.81: 14.
- Candidate aliases reviewed against physical PDF pages: 14.
- Distinct source formula rows targeted: 12.
- Exact source-document/page matches: 14.
- Semantic or executable bindings approved: 0.

## Page review results

| Parameter key | Candidate formula | PDF page | Directly observed source expression |
|---|---|---:|---|
| `phi_theory:PHI_FIELD:phi_field` | `PHI.DEF` | Φ p.10 | `Φ = (1/V) · Σ I(A:B)` |
| `phi_theory:PHI_COST:K` | `PHI.ELEGANCE` | Φ p.13 | `E=C/K` |
| `phi_theory:PHI_COST:C` | `PHI.ELEGANCE` | Φ p.13 | `E=C/K` |
| `phi_theory:PHI_ELEGANCE:E` | `PHI.ELEGANCE` | Φ p.13 | `E=C/K` |
| `agent_omega:AGENT_OMEGA_PROCESS:Omega_process` | `OMEGA.RATE` | Ω p.2 | `Ω = (1/Φ)·dΦ/dt · (1/R)·dR/dt` |
| `R_theta` | `THETA.R_DEPTH` | Θ p.13 | `R = log₂(Θ_local / Θ_background)` |
| `R_rho` | `RHO.R_DEPTH` | Ρ p.8 | `R = log₂(Ρ_local / Ρ_background)` |
| `R_sigma` | `SIGMA.R_DEPTH` | Σ p.8 | `R = log₂(Σ_local / Σ_background)` |
| `R_omega2` | `OMEGA2.R_DEPTH` | Ω² p.48 | `R = log₂(Ω²_local / Ω²_background)` |
| `R_phi_omega2` | `PHI_OMEGA2.R_DEPTH` | ΦΩ² p.19 | `R = log₂(ΦΩ²_local / ΦΩ²_background)` |
| `R_gamma` | `GAMMA.R_DEPTH` | Γ p.18 | `R = log₂(Γ_local / Γ_background)` |
| `R_pi` | `PI.R_DEPTH` | Π p.8 | `R = log₂(Π_local / Π_background)` |
| `R_psi` | `PSI.R_DEPTH` | Ψ p.9 | `R = log₂(Ψ_local / Ψ_background)` |
| `R_iota` | `IOTA.R_DEPTH` | ΙΩΤΑ p.18 | `R = log₂(ΙΩΤΑ_local / ΙΩΤΑ_background)` |

The exact parameter keys and full source document names are preserved in `candidate_formula_source_page_review_v0.3.82.json`.

## Findings and caveats

### 1. Nine layer-local depth expressions have page-level support

All nine local/background logarithmic expressions are present on the cited pages and their candidate formula IDs resolve to the matching layer's source equation row. They remain nine distinct constructs. This review does not show that the underlying fields share units, measurement procedures, admissible ranges, calibration, or a common operational scale.

The three historical THE I diagnostic bases remain Θ, Ρ and Σ only. The six other layer candidates are not promoted into historical THE I v0.3.7 scope. The external `R_external` remains distinct.

### 2. Φ elegance parameter semantics remain partly unresolved

The literal expression `E=C/K` is confirmed on Φ p.13. The source prose describes the ratio as an in-elegance quantity to minimize, while the formula is named the Elegance Equation. The parameter records are therefore not upgraded to a positive “higher is better” elegance score. Sign, range, admissibility and operational measurement contracts remain unresolved.

### 3. Agent Ω process parameter has a role/ID conflict

Ω p.2 directly contains the proposed `OMEGA.RATE` formula. However, the existing Agent Ω parameter record's declared `formula_id` still names `AGENT_OMEGA.SELF_STATE_INTEGRAL`. The supplemental Agent Ω corpus also contains a literal copy of the Ω rate formula, while separately defining the self-state integral. The current evidence therefore supports the page locator but does not settle which formula is intended to define the profile parameter `Omega_process`. No ID is rewritten.

### 4. Other parameter rows remain outside this page-review scope

The other 11 parameter records remain unresolved as documented in v0.3.81: historical THE I objective inputs, PRIME-Ω design targets, Agent Ω self-state, Architect Ω limit, and Substrate* K/C source assertions. Substrate* `K=1` and `C=0` appear in the Γ glossary on p.56, but they are statements, not formula rows in the 490-row layer equation registry.

## Implementation

Added:
- `reconstruction/the_i/candidate_formula_source_page_review_v0.3.82.json`
- `reconstruction/the_i/candidate_formula_source_page_review_validator.py`
- `reconstruction/tests/test_candidate_formula_source_page_review.py`
- CI step: `python -m the_i.candidate_formula_source_page_review_validator`

The validator requires one review record per candidate alias, exact candidate-ID and document/page agreement with both the binding proposal and equation registry, a non-empty source excerpt, and an explicitly unapproved semantic-binding state.

## Validation boundary

This is direct source-page and locator review. It does not assert formula correctness, mathematical equivalence, dimensional consistency, physical validity, parameter calibration, or an executable profile interface. The input/output signatures of the 490 source equations remain UNKNOWN as recorded by the formula-contract audit.
