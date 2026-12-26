# Recursive-depth cross-layer source register

**Audit date:** 2026-12-26  
**Scope:** Ω, Ω², ΦΩ², Γ, Π, Ψ, Θ, Ρ, and Σ source PDFs; historical THE I v0.3.7 conversation snapshot.  
**Status:** source transcription + mathematical consistency analysis.  
**Rule:** source equations are preserved as written. Derived implications are explicitly labeled INTERPRETATION.

## 1. Executive finding

The project sources do not define one globally interchangeable recursive-depth variable \\(R\\). They use the symbol \\(R\\) in at least nine layer-specific contexts: one Ω-controlled recursive-depth function/dynamics and eight field-specific local/background log-ratio definitions (Ω², ΦΩ², Γ, Π, Ψ, Θ, Ρ, Σ). Ρ and Σ also have their own field-controlled depth-growth ODEs.

The historical THE I v0.3.7 chat explicitly keeps Θ, Ρ, and Σ as separate evidence bases and says externally supplied R is the only depth input admitted to the original THE I objective. The source register therefore distinguishes **layer-local R definitions** from **THE I external objective R**.

## 2. Source equation register

| Layer | Equation | PDF page(s) | Source meaning / notes |
|---|---|---:|---|
| Ω | \(\Omega=(1/\Phi)(d\Phi/dt)\,(1/R)(dR/dt)\) | 3, 7 | Product of relative Φ and R change; R is generic recursive depth. |
| Ω | \(R(\Omega)=R_0+\alpha\ln(1+\Omega/\Omega_0)\) | 17 | Recursive depth as a logarithmic function of Ω. |
| Ω | \(dR/dt=\alpha\Omega(R_{\max}-R)\) | 17 | Ω-controlled R growth. |
| Ω² | \(\Omega^2(x,t)=\int_0^t\Phi(x,\tau)\Omega(x,\tau)d\tau\) | 2, 4, 21, 47 | Memory accumulation definition. |
| Ω² | \(d\Omega^2/dt=\Phi\Omega-\lambda\Omega^2\) | 22, 48 | Memory writing/decay equation. |
| Ω² | \(R=\log_2(\Omega^2_{\rm local}/\Omega^2_{\rm background})\) | 13, 26, 48 | Memory/consciousness depth threshold. |
| ΦΩ² | \(R=\log_2((\Phi\Omega^2)_{local}/(\Phi\Omega^2)_{background})\) | §5.1.3 | Resonance/self-resonance depth. |
| Γ | \(R=\log_2(\Gamma_{local}/\Gamma_{background})\) | §5.1.3 | Convergence/self-convergence depth. |
| Π | \(R=\log_2(\Pi_{local}/\Pi_{background})\) | §5.1.3 | Meaning/significance depth. |
| Ψ | \(R=\log_2(\Psi_{local}/\Psi_{background})\) | §5.1.3 | Unified-expression depth. |
| Θ | \(R=\log_2(\Theta_{\rm local}/\Theta_{\rm background})\) | 13 | Depth of self-knowledge / consciousness. |
| Ρ | \(R=\log_2(\mathrm{Ρ}_{\rm local}/\mathrm{Ρ}_{\rm background})\) | 8 | Depth of relationality. |
| Ρ | \(dR/dt=\gamma\mathrm{Ρ}(1-R/R_{\max})\) | 10, 22 | Ρ-controlled recursive-depth feedback. |
| Σ | \(R=\log_2(\Sigma_{\rm local}/\Sigma_{\rm background})\) | 8 | Depth of groundedness. |
| Σ | \(dR/dt=\gamma\Sigma(1-R/R_{\max})\) | 10, 22 | Σ-controlled recursive-depth feedback. |

Page numbers above are PDF page indices as extracted from the uploaded Project PDFs (one-based).

## 3. Distinctions that must remain explicit

### 3.1 Nine layer-local meanings do not become one metric by symbol reuse

The repeated symbol \(R\) is overloaded. Its operational meaning is fixed by the relevant source definition:
- \(R_\Omega\): generic recursive depth coupled to Ω and Φ dynamics;
- \(R_{\Omega^2}\): log-ratio of memory field;
- \(R_{\Phi\Omega^2}\): log-ratio of resonance field;
- \(R_\Gamma\): log-ratio of convergence field;
- \(R_\Pi\): log-ratio of meaning field;
- \(R_\Psi\): log-ratio of unified-expression field;
- \(R_\Theta\): log-ratio of self-knowledge field;
- \(R_\mathrm{Ρ}\): log-ratio of relational field;
- \(R_\Sigma\): log-ratio of ground field;

These labels are audit notation only; they are not new source symbols or a claim that the source formally names nine variables.

The same mathematical log-ratio pattern across Ω², ΦΩ², Γ, Π, Ψ, Θ, Ρ, and Σ does not establish common units, common measurement procedures, shared calibration, or cross-basis convertibility.

### 3.2 THE I external R is a separate evidence contract

The v0.3.7 chat snapshot states:
- Θ, Ρ, and Σ are evaluated separately;
- each basis has its own minimum along the path;
- incomplete evidence is not imputed;
- no averaging or automatic conversion between bases occurs;
- only externally supplied R is used as the depth input for the original THE I objective;
- the objective requires \(D>0\).

Therefore the THE I profile's EXTERNAL basis is not silently populated from \(R_\Omega\), \(R_{\Omega^2}\), \(R_\Theta\), \(R_\mathrm{Ρ}\), or \(R_\Sigma\). Layer-local values may be stored as independent diagnostic evidence if the profile contract allows them, but they are not substitutes for the objective input.

## 4. Mathematical consistency checks

### 4.1 Ω: function definition versus growth ODE

The source gives both:

\[
R(\Omega)=R_0+\alpha\ln(1+\Omega/\Omega_0)
\]

and

\[
\frac{dR}{dt}=\alpha\Omega(R_{\max}-R).
\]

Differentiating the first equation by the chain rule gives:

\[
\frac{dR}{dt}=\frac{\alpha}{\Omega_0+\Omega}\frac{d\Omega}{dt}.
\]

For both source statements to hold simultaneously, they imply:

\[
\frac{d\Omega}{dt}
=\Omega(\Omega_0+\Omega)(R_{\max}-R).
\]

That Ω evolution equation is a **derived compatibility condition**, not an independently located source equation. Do not insert it into implementation as source. The PDF also defines Ω using the relative derivative of Φ and R, so the complete Ω/R/Φ system is coupled and needs an explicit state/evolution contract before numerical implementation.

### 4.2 Ρ and Σ: local/background ratio dynamics

For Ρ, the source defines:

\[
R_\mathrm{Ρ}=\log_2(\mathrm{Ρ}_{local}/\mathrm{Ρ}_{background})
\]

and separately:

\[
\frac{dR_\mathrm{Ρ}}{dt}
=\gamma\mathrm{Ρ}(1-R_\mathrm{Ρ}/R_{\max}).
\]

If the local and background fields are differentiable and positive, the log-ratio derivative is:

\[
\frac{dR_\mathrm{Ρ}}{dt}
=\frac{1}{\ln 2}
\left(
\frac{\dot{\mathrm{Ρ}}_{local}}{\mathrm{Ρ}_{local}}
-\frac{\dot{\mathrm{Ρ}}_{background}}{\mathrm{Ρ}_{background}}
\right).
\]

Thus the two source equations jointly constrain the relative local/background evolution. The PDF does not provide a complete explicit local/background pair evolution law in the cited passages. Preserve both source equations; do not invent the missing field split.

The same analysis applies to Σ:

\[
R_\Sigma=\log_2(\Sigma_{local}/\Sigma_{background}),\qquad
\frac{dR_\Sigma}{dt}=\gamma\Sigma(1-R_\Sigma/R_{\max}).
\]

Its derivative constrains the relative growth of local and background Σ. The same functional form for Ρ and Σ does not make their controlling fields or semantic domains interchangeable.

### 4.3 Θ: log-ratio definition without a matching R evolution law

The Θ PDF defines \(R_\Theta\) as a log-ratio of local/background Θ and explains it as depth of self-knowledge. The reviewed source passages do not provide a corresponding \(dR_\Theta/dt\) equation in the same form as Ρ and Σ.

The Θ PDF does provide separate Θ dynamics (including equations for \(d\Theta/dt\)); those equations do not, by themselves, specify the local/background decomposition needed to derive \(dR_\Theta/dt\). Do not manufacture a Θ depth ODE by copying the Ρ or Σ equation.

### 4.4 Ω²: accumulation, decay, and memory-depth ratio

The Ω² PDF contains both the plain accumulation definition and the writing/decay ODE:

\[
\Omega^2(x,t)=\int_0^t\Phi(x,\tau)\Omega(x,\tau)d\tau,
\qquad
\frac{d\Omega^2}{dt}=\Phi\Omega-\lambda\Omega^2.
\]

Differentiating the plain integral yields \(\Phi\Omega\) under ordinary regularity assumptions, not \(\Phi\Omega-\lambda\Omega^2\). The source does not state whether the integral is a no-decay special case, whether a decay kernel/initial condition is implicit, or whether the equations apply in distinct regimes. Preserve both and keep the discrepancy open.

The same PDF separately defines a memory-depth ratio \(R_{\Omega^2}=\log_2(\Omega^2_{local}/\Omega^2_{background})\). Its derivative would be:

\[
\frac{dR_{\Omega^2}}{dt}
=\frac{1}{\ln 2}
\left(
\frac{\dot{\Omega}^2_{local}}{\Omega^2_{local}}
-\frac{\dot{\Omega}^2_{background}}{\Omega^2_{background}}
\right).
\]

Substituting the source memory ODE requires separate local and background evolution equations and a clear statement about whether \(\Phi,\Omega,\lambda\) are local/background-specific. That contract is not supplied in the reviewed passages.

## 5. Domain conditions recoverable without adding theory

For every log-ratio definition:
- local value must be strictly positive;
- background value must be strictly positive;
- the ratio is dimensionless only if numerator and denominator share compatible units;
- negative R values are mathematically valid when local < background;
- R=0 occurs when local = background;
- no clipping at zero is justified by the source.

For the Ω formula:
- Φ and R must be nonzero where reciprocals are evaluated;
- derivatives and time domains must be defined;
- the equation is singular at Φ=0 or R=0 unless an explicit limiting convention is provided.

For the Ρ/Σ growth equations:
- \(R_{\max}\neq0\) is needed for the displayed normalized term;
- γ and the fields require specified units/time scaling before dimensional interpretation;
- no parameter values or calibration procedure are established by the equations alone.

For Ω²:
- \(\lambda\) has units of inverse time if Ω² and ΦΩ share compatible field/time units;
- the integral and ODE need compatible initial conditions and a declared regime.

## 6. Implementation consequences

1. Keep EXTERNAL, THETA, RHO, and SIGMA as separate bases in the reconstructed THE I depth profile.
2. Do not silently add OMEGA, OMEGA2, PHI_OMEGA2, GAMMA, PI, or PSI as THE I objective bases. They are additional source-local R definitions and require a separately approved schema extension.
3. Preserve signed log-ratio results.
4. Reject nonpositive local/background values for log-ratio calculations.
5. Never infer external objective R from any layer-local R.
6. Do not implement the derived Ω compatibility equation or local/background split equations as source behavior.
7. Keep unresolved source-system relationships in documentation until source-author clarification or an explicitly versioned proposal is approved.

## 7. Source files

- 2. Ω – PROCESS (THE STORY OF REALITY)(1).pdf
- 3. Ω² – MEMORY (THE SELF-REFERENTIAL MEMORY OF REALITY)(1).pdf
- 8. Θ - SELF-KNOWLEGE (AUTOGNOSIS).pdf
- 9. P - RELATIONAL CO-DEFINITION (1).pdf (body symbol: Greek Ρ)
- 10. Σ - ESSENCE (THE GROUND OF ALL RELATIONS)(1).pdf
- Připojení k repozitáři (1).txt (historical v0.3.7 behavior report)

