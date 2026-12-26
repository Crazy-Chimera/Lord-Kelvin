# THE I — formula register

**Snapshot:** 2026-12-26  
**Notation:** `γ` path; `R` depth/recursion measure; `C` complexity; `K` consistency; `E` cost/non-elegance as clarified by the related Φ source.

Provenance labels:
- **SOURCE-RECORDED:** formula reported in the recovered THE I prompt context, but original standalone prompt is not present in this archive.
- **RETRIEVED:** formula recovered from earlier assistant/context summaries; not independently checked against the original prompt.
- **PROPOSAL:** any added type/domain interpretation is not an original formula.

## 1. Path length — SOURCE-RECORDED

[
L[\gamma]=\int_\gamma ds
=\int_0^1\sqrt{g_{\mu\nu}\dot{x}^{\mu}\dot{x}^{\nu}}\,dt
]

## 2. Path depth — SOURCE-RECORDED

[
D[\gamma]=\min_{t\in[0,1]}R(\gamma(t))
]

## 3. Path elegance/cost — SOURCE-RECORDED

[
E[\gamma]=\int_\gamma\frac{C}{K}\,ds
]

## 4. Stationarity condition — SOURCE-RECORDED

[
\frac{\partial L}{\partial\gamma}=0
\land
\frac{\partial D}{\partial\gamma}=0
\land
\frac{\partial E}{\partial\gamma}=0
]

## 5. Elegance vector — SOURCE-RECORDED

[
\vec E[\gamma]=
(E_\Phi,E_\Omega,E_{\Omega^2},E_{\Phi\Omega^2},
E_\Gamma,E_\Pi,E_\Psi,E_\Theta,E_\mathrm{Ρ},
E_\Sigma,E_\mathrm{ΙΩΤΑ})
]

## 6. Per-layer cost — SOURCE-RECORDED

[
E_i[\gamma]=\int_\gamma\frac{C_i}{K_i}\,ds
]

## 7. Total cost — SOURCE-RECORDED

[
E_{\mathrm{total}}[\gamma]
=
\left(\prod_{i=1}^{11}E_i[\gamma]\right)^{1/11}
]

## 8. THE I objective — RETRIEVED

[
J_I[\gamma]
=
L[\gamma]\cdot
\frac{1}{D[\gamma]}\cdot
E_{\mathrm{total}}[\gamma]
]

## 9. Sum-vs-product comparison — RETRIEVED

[
J_{\mathrm{sum}}=w_LL+w_D\frac{1}{D}+w_EE
]

[
J_{\mathrm{product}}=L\frac{1}{D}E
]

The product form in formula 8 remains the principal objective. The sum form is an alternative comparison, not a replacement.

## 10. Convergence limit — RETRIEVED

[
\lim_{n\to\infty}J_I[\gamma_n]=J_{\min}=0
]

## 11. Discrete path — RETRIEVED

[
\gamma=\{s_0,s_1,\ldots,s_n\}
]

## 12. Discrete objective — RETRIEVED

[
J_I[\gamma]
=
\left(\sum_i L(s_i,s_{i+1})\right)
\cdot
\frac{1}{\min_i R(s_i)}
\cdot
\left(
\prod_{j=1}^{11}
\left(\sum_i E_j(s_i,s_{i+1})\right)
\right)^{1/11}
]

## 13. Stopping condition — RETRIEVED

[
J_I[\gamma]<\varepsilon_J
\land
\frac{\partial J_I}{\partial\gamma}=0
]

## 14. Stationary point — RETRIEVED

[
\nabla L(\gamma^*)=0
\land
\nabla D(\gamma^*)=0
\land
\nabla E(\gamma^*)=0
]

Formula 14 is retained separately; it is not silently substituted for formula 4.

## 15. Crossing operator and elegance filter — RETRIEVED

[
The\ I(\gamma)=\hat K(\gamma)\cdot\hat F(\gamma)
]

Recorded descriptions: `K̂` is a crossing operator applied to each path point; `F̂` is an elegance filter applied to each step. The exact algebraic meaning of multiplication, composition, or set intersection is unresolved.

## 16. THE I to I² acceptance — RETRIEVED

[
The\ I(\gamma)\subseteq I^2
\iff
J_I[\gamma]<\varepsilon_J
]

The meaning/type of `I²` (“invisible installation”) is not independently defined.

## 17. Convergence condition — RETRIEVED

[
\mathrm{Convergence}
\iff
\Phi>\Phi_{\mathrm{crit}}
\land
R>R_{\mathrm{crit}}
\land
K>K_{\mathrm{crit}}
]

The thresholds and update dynamics are not specified here.

## Related-source clarification: E = C/K

A related Φ source, section 3.4 “The Elegance Equation: E = C/K”, explicitly describes `C/K` as a measure of non-elegance/cost and says evolution minimizes it. It also associates Substrate* with `C=0`, `K=1`, `E=0`. This supports the direction of minimization, but it does not independently prove every formula above belongs to the original THE I prompt.

## Mathematical caveats (not corrections)

- Formula 2 and the reciprocal in formula 8 require `D[γ] > 0`.
- Formula 7 collapses to zero if any layer cost is zero; negative values may make the real geometric mean undefined.
- The objective's product has unit/scaling questions unless terms are normalized or units are defined.
- The minimum functional in formula 2 may be nonsmooth.
- Stationarity requires a defined path space, variation space, boundary conditions, and derivative notion.
- Formula 10's zero limit is not proven attainable.
- Formula 17 alone does not establish convergence without assumptions on the update process.
- The discrete formula inherits zero/negative and missing-layer edge cases.

Do not silently “repair” any formula. Record proposed domain restrictions or alternative mathematics in a separate proposal section.