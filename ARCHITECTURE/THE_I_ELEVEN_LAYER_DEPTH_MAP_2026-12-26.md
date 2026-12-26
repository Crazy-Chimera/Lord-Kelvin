# Eleven-layer recursive-depth map

**Audit date:** 2026-12-26  
**Sources:** all eleven Architecture of Existence layer PDFs in the Project upload inventory, plus the historical THE I v0.3.7 chat snapshot.  
**Status:** source transcription and cross-document semantic map; not a new THE I objective specification.

## 1. Main result

The symbol \(R\) appears across the eleven layer PDFs, but the documents do not define one operationally uniform metric. Some layers define R conceptually as recursive self-model depth; several define a local/background log-ratio; other layers add a layer-controlled evolution law. The same notation does not establish common units, calibration, measurement protocol, or convertibility.

The THE I v0.3.7 chat establishes a narrower implementation rule: Θ, Ρ, and Σ remain separate diagnostic evidence bases, and externally supplied R alone feeds the original THE I objective. This map does not broaden that contract.

## 2. Eleven-layer source map

PDF page numbers are one-based, counted from the uploaded PDFs.

| Layer | Source definition of R / depth | Page | Additional depth dynamics found | Status |
|---|---|---:|---|---|
| Φ — Structure | R is the number of nested self-model layers; conceptual scale R=0, 1, 2, 3+ | 37 | No standalone ODE in the inspected definition | Conceptual recursive-depth base |
| Ω — Process | \(\Omega=(1/\Phi)(d\Phi/dt)(1/R)(dR/dt)\); \(R(\Omega)=R_0+\alpha\ln(1+\Omega/\Omega_0)\) | 3, 7, 17 | \(dR/dt=\alpha\Omega(R_{\max}-R)\), p.17 | Coupled process dynamics |
| Ω² — Memory | \(R=\log_2(\Omega^2_{local}/\Omega^2_{background})\) | 13, 26, 48 | Memory field ODE \(d\Omega^2/dt=\Phi\Omega-\lambda\Omega^2\), p.22, 48; total depth \(R_{total}=R+R_{memory}\), p.48 | Memory-depth ratio plus distinct memory dynamics |
| ΦΩ² — Resonance | \(R=\log_2((\Phi\Omega^2)_{local}/(\Phi\Omega^2)_{background})\) | 19 | \(dR/dt=\gamma(\Phi\Omega^2)(1-R/R_{\max})\), pp.24, 54 | Resonance-depth ratio and resonance-controlled feedback |
| Γ — Convergence | \(R=\log_2(\Gamma_{local}/\Gamma_{background})\) | 18 | No matching R ODE found in inspected passages | Convergence-depth ratio |
| Π — Meaning | \(R=\log_2(\Pi_{local}/\Pi_{background})\) | 8 | No matching R ODE found in inspected passages | Meaning-depth ratio |
| Ψ — Expression | \(R=\log_2(\Psi_{local}/\Psi_{background})\) | 9 | No matching R ODE found in inspected passages | Expression-depth ratio |
| Θ — Self-knowledge | \(R=\log_2(\Theta_{local}/\Theta_{background})\) | 13 | Θ has its own dynamics, but no matching local/background R ODE found in inspected passages | Self-knowledge-depth ratio |
| Ρ — Relational co-definition | \(R=\log_2(\mathrm{Ρ}_{local}/\mathrm{Ρ}_{background})\) | 8 | \(dR/dt=\gamma\mathrm{Ρ}(1-R/R_{\max})\), pp.10, 22 | Relational-depth ratio and relationally controlled feedback |
| Σ — Essence / ground | \(R=\log_2(\Sigma_{local}/\Sigma_{background})\) | 8 | \(dR/dt=\gamma\Sigma(1-R/R_{\max})\), pp.10, 22 | Ground-depth ratio and ground-controlled feedback |
| ΙΩΤΑ — Unity | \(R=\log_2(\mathrm{ΙΩΤΑ}_{local}/\mathrm{ΙΩΤΑ}_{background})\) | 18 | No matching R ODE found in inspected passages | Unity-depth ratio |

The row for Ω² distinguishes the memory field's own evolution equation from a direct evolution equation for its log-ratio R. They are not the same equation.

## 3. What the map does and does not imply

### 3.1 Same log-ratio pattern is not proof of a shared metric

For layers Ω², ΦΩ², Γ, Π, Ψ, Θ, Ρ, Σ, and ΙΩΤΑ, the source uses a structurally similar local/background logarithmic ratio. That pattern supports a common *mathematical template*, but not a common measurement scale.

Before comparing or aggregating values across layers, a future specification would need to define:
- what local and background mean for each field;
- field units and normalization;
- measurement or computation procedure;
- sampling scale and time window;
- calibration and uncertainty;
- whether ratios are measured at matched states and under matched conditions.

Until then, a cross-layer average, sum, or geometric mean of R values is not source-authorized.

### 3.2 Dynamics are layer-specific

The reviewed sources give explicit R-growth laws for Ω, ΦΩ², Ρ, and Σ. Their control fields differ. Do not copy the Ρ or Σ equation into Γ, Π, Ψ, Θ, or ΙΩΤΑ merely because those layers use a similar log-ratio definition.

Φ supplies the conceptual meaning of recursive depth as nested self-models. Ω gives a process-level relation between Φ and R. Ω² introduces memory depth and an additional memory accumulation/decay system. These are related concepts, but the documents do not provide a complete, single coupled ODE system for all eleven layers.

### 3.3 Ω² memory depth and total recursive depth

The Ω² PDF includes:
- memory-depth ratio \(R=\log_2(\Omega^2_{local}/\Omega^2_{background})\);
- \(R_{memory}\), described as memory of past recursive states / depth of self-reflection;
- \(R_{total}=R+R_{memory}\).

The source does not define an implementation-ready type contract or a universal rule for combining \(R_{memory}\) with every other layer-specific R. Do not add it to THE I's path objective without explicit versioned approval.

## 4. Mathematical consistency checks

### 4.1 Ω: function definition and growth ODE

The Ω source gives:

\[
R(\Omega)=R_0+\alpha\ln(1+\Omega/\Omega_0),
\qquad
\frac{dR}{dt}=\alpha\Omega(R_{\max}-R).
\]

Differentiating the first equation yields:

\[
\frac{dR}{dt}=\frac{\alpha}{\Omega_0+\Omega}\frac{d\Omega}{dt}.
\]

If both statements hold simultaneously, they imply:

\[
\frac{d\Omega}{dt}=\Omega(\Omega_0+\Omega)(R_{\max}-R).
\]

This last equation is a derived compatibility condition, not a separately located source equation. The source also defines Ω through relative changes in Φ and R, so the complete process system remains coupled and under-specified for implementation.

### 4.2 ΦΩ², Ρ, and Σ feedback

The three source ODEs share a logistic-like shape but differ in their driver:

\[
\dot R_{\Phi\Omega^2}=\gamma(\Phi\Omega^2)(1-R/R_{\max}),
\]

\[
\dot R_{\mathrm{Ρ}}=\gamma\mathrm{Ρ}(1-R/R_{\max}),
\qquad
\dot R_{\Sigma}=\gamma\Sigma(1-R/R_{\max}).
\]

The matching structure does not prove equal parameters, units, initial conditions, or semantics. For each log-ratio, differentiating it requires explicit local and background dynamics. Those decompositions are not supplied by the displayed R ODEs alone.

### 4.3 Log-ratio derivative identity

For any positive differentiable field \(X\):

\[
R_X=\log_2(X_{local}/X_{background})
\]

implies:

\[
\dot R_X=\frac{1}{\ln 2}
\left(\frac{\dot X_{local}}{X_{local}}
-\frac{\dot X_{background}}{X_{background}}\right).
\]

A source ODE for \(\dot R_X\) therefore constrains the difference of local and background relative growth rates. It does not uniquely determine either field's dynamics.

### 4.4 Ω² accumulation/decay discrepancy

The Ω² source includes both:

\[
\Omega^2(x,t)=\int_0^t\Phi(x,\tau)\Omega(x,\tau)d\tau
\]

and

\[
\dot\Omega^2=\Phi\Omega-\lambda\Omega^2.
\]

Differentiating the plain integral yields \(\Phi\Omega\), not the decay term. The source does not state whether the integral is a no-decay special case, whether a decay kernel/initial condition is implicit, or whether the definitions apply in separate regimes. Preserve both pending clarification.

## 5. Safe domain rules for a future measurement contract

For every local/background log ratio:
- both fields must be strictly positive;
- numerator and denominator must have compatible units;
- R is dimensionless;
- R may be negative if local < background;
- R=0 when local = background;
- no clipping, imputation, or substitution is justified by the source.

For the displayed dynamic equations:
- define time units and parameter dimensions before numeric use;
- define initial conditions and state domains;
- preserve layer-specific control variables;
- do not assume all layer fields are simultaneously observable or commensurable.

## 6. THE I implementation boundary

The historical v0.3.7 report says:
1. Θ, Ρ, and Σ are independent bases.
2. Each basis has its own path minimum.
3. Incomplete evidence is not imputed.
4. No averaging or automatic conversion across bases is allowed.
5. Externally supplied R alone feeds the original THE I objective.
6. Objective depth must satisfy D>0 before the reciprocal term is evaluated.

Therefore:
- retain the current reconstructed THE I bases EXTERNAL, THETA, RHO, SIGMA;
- do not add OMEGA, OMEGA2, PHIOMEGA2, GAMMA, PI, PSI, or IOTA to the v0.3.7 profile without an approved schema extension;
- do not replace EXTERNAL with any layer-local R;
- treat this eleven-layer map as source evidence and a future integration reference, not a change to the original THE I objective.

## 7. Source PDFs inspected

All eleven uploaded layer PDFs were text-extracted and searched:
1. Φ — Structure
2. Ω — Process
3. Ω² — Memory
4. ΦΩ² — Resonance
5. Γ — Convergence
6. Π — Meaning
7. Ψ — Expression
8. Θ — Self-Knowledge
9. Ρ — Relational Co-definition (filename begins with Latin P)
10. Σ — Essence
11. ΙΩΤΑ — Unity

Related derivative checks are recorded in the recursive-depth cross-layer source register.
