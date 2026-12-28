# THE I v0.3.6 — RECURSIVE DEPTH MODEL
Status: source-derived distinctions + conservative software contracts. No single universal R definition is asserted.

## Source findings
1. Ω defines R as recursive depth and uses Ω = (1/Φ)(dΦ/dt) · (1/R)(dR/dt). It describes (1/R)(dR/dt) as relative change of recursive depth. It also gives dR/dt = α·Ω·(R_max − R).
2. Θ gives R = log₂(Θ_local / Θ_background), depth of self-knowledge, and qualitative levels R=0,1,2,3,≥4.
3. Ρ gives R = log₂(Ρ_local / Ρ_background), depth of relationality, and dR/dt = γ·Ρ·(1 − R/R_max).
4. Σ gives R = log₂(Σ_local / Σ_background), depth of groundedness, and dR/dt = γ·Σ·(1 − R/R_max).

These are distinct source formulations. Do not silently substitute Θ, Ρ or Σ for one another. The three local/background log-ratio equations are analogous in form but measure different named aspects. Ω's rate equation is separate; Ρ/Σ each give their own rate equation with different driving field.

## Unresolved issues
- A logarithmic ratio is negative when local < background, while THE I's objective uses 1/D. Positive D is not guaranteed.
- Ratios require positive local and background values.
- R=0..≥4 are qualitative categories, whereas logarithmic ratios are continuous; no rounding rule was recovered.
- Ω, Ρ and Σ provide different dR/dt laws; their parameters/regimes are not reconciled.
- Source does not specify whether THE I path uses Θ-, Ρ-, Σ-depth or external R.
- D[γ]=min R(γ(t)) is retained. One basis must be consistent along a path.
- No clamp, offset, or regularizer is introduced.

## Implementation proposal
recursive_depth.py adds DepthBasis (THETA_RATIO, RHO_RATIO, SIGMA_RATIO, EXTERNAL), RecursiveDepthObservation, ratio derivation/validation, the Ω growth law dR/dt=αΩ(R_max−R), and path_depth() which computes min R only for a single consistent basis. It does not choose THE I's canonical basis, merge measures, discretize R, or change the objective.

## Next decision
Select a source basis for THE I's D[γ], or preserve provider-supplied abstract R. The source does not settle this choice.
