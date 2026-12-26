# Formal Contracts & Dimensional Analysis — Source Audit 2026-12-26

**Iteration:** THE I v0.3.29  
**Repository baseline:** v0.3.28 HEAD 805303f3e0e687c10ec578da22afe8146e6d9c62.  
**Scope:** dimensional/type contracts for representative equations across eleven layer PDFs.  
**Outcome:** documentation-only; no equation registry or runtime modifications.

## 1. Method and boundary

The equation catalogue contains 490 source records according to the current registry test contract. The source registry is a transcription/provenance catalogue, not a proof system. This audit applies ordinary dimensional analysis and calculus conditionally, without assigning undocumented units or altering literal expressions.

Every result below is one of:
- Conditional pass: compatible if stated dimensional conditions hold.
- Blocked: required domains, types or measures are absent.
- Conditional conflict: two source statements cannot both hold under ordinary interpretation unless additional conditions or a nonstandard definition is supplied.

## 2. High-priority findings

| ID | Source area | Finding | Status |
|---|---|---|---|
| D-01 | Ω p.2, p.17 | If Φ and R are dimensionless, Ω rate product has T⁻²; companion R evolution then requires α with T, while logarithmic R(Ω) with dimensionless R requires α dimensionless (if same α). | Conditional parameter collision |
| D-02 | Ω² p.2, p.47 | Memory integral and damped ODE are dimensionally compatible if λ has T⁻¹ and both use same Φ, Ω. | Conditional pass |
| D-03 | Depth ratios in eight layers | Local/background quotient must be positive, same-type and same-dimension; result is dimensionless. | Blocked absent calibration/domain |
| D-04 | ΦΩ² p.54 | Resonance denominator requires Φ², Ω² and Ω⁴ terms to share dimension/type. | Blocked absent symbol dimensions/parse |
| D-05 | Γ p.57; Π p.24; Ψ p.25; Θ p.39 | Composite function denominators require homogeneous terms; extracted superscript strings must not be reparsed silently. | Blocked |
| D-06 | Layer recurrence/growth | Products must match target layer dimension; logistic α has T⁻¹·dim(X)⁻¹ and βF has dim(X)·T⁻¹. | Contract derivable; values unknown |
| D-07 | Σ p.22 | Ordinary derivative of ∫Ρ dΡ is Ρ·dΡ/dt, not (1/Ρ)·dΡ/dt. | Conditional conflict |
| D-08 | ΙΩΤΑ p.58 | Tenfold product integral needs domains, measures, integrability and normalization; ordinary dimensional measure contributes nontrivial units. | Blocked |
| D-09 | ΙΩΤΑ p.58 | For dimensionless unity and physical time, dΙΩΤΑ/dt has T⁻¹ but (1−ΙΩΤΑ) is dimensionless. | Dimensional conflict absent time normalization/rate scale |
| D-10 | Entropy-like S | ln(I) requires I positive and dimensionless; entropy units depend on declared convention. | Blocked absent definition |
| D-11 | Field equations | □, ∇, gμν, Tμν and functional derivatives lack a complete shared metric/action/index contract. | Blocked |
| D-12 | Ρ co-definition/evolution | Relation arrow, function codomain, derivative indices and summation set are undefined. | Blocked |

## 3. Explicit contract derivations

### Ω

For Ω=(Φ̇/Φ)(Ṙ/R), if Φ and R are dimensionless, [Ω]=T⁻². For R(Ω)=R₀+α ln(1+Ω/Ω₀), the log argument is positive dimensionless and [R₀]=[α]=[R]. For Ṙ=α Ω(Rmax−R), [α][Ω]=T⁻¹. If R is dimensionless and Ω is T⁻², α must be T in the evolution law but dimensionless in the logarithmic definition. Unless the source intends separate α parameters or a normalized time/rate, the shared symbol is under-specified.

### Ω²

The integral requires [Ω²]=[Φ][Ω]T. The ODE's loss term matches the derivative dimension when [λ]=T⁻¹. This is a conditional consistency result, not proof of shared regime or identical state semantics.

### Σ

Under the usual interpretation Σ(Ρ)=∫Ρ dΡ=Ρ²/2+const, so Σ̇=ΡΡ̇. The source's inverse factor is not the ordinary chain-rule derivative. The discrepancy is retained, not repaired.

### ΙΩΤΑ integral and evolution

For independent scalar variables with ordinary coordinate measures, each x_i dx_i contributes [x_i]²; a tenfold integral therefore needs dimensionless coordinates or a compensating normalized measure/reference scale if the result is to equal 1. The source supplies neither. Separately, a dimensionless ΙΩΤΑ differentiated in physical time has units T⁻¹; the printed additive unity relaxation term requires a rate scale or nondimensional time.

## 4. Contract matrix by layer

| Layer | Minimum contract obligations | Present blocker |
|---|---|---|
| Φ | Information measure I(A:B), volume V, tensor equation and operators | Units/meaning of I, V; metric and tensor conventions |
| Ω | Φ/R domains, derivative time, Ω₀/R₀/α units | Parameter α potentially overloaded; rate dimension |
| Ω² | Spatial domain x, temporal interval, integral measure, λ, initial data | Domain/boundary/initial contract |
| ΦΩ² | Types/dimensions of Φ, Ω, memory Ω², resonance R; denominator parse | Homogeneous denominator unproven |
| Γ | Types/dimensions of inputs, C output, powers and parameters | Extracted term ambiguity and dimensions |
| Π | Inputs, M codomain, fifth-power denominator, parameters | Homogeneity and semantic units |
| Ψ | Inputs, U codomain, sixth-power denominator, parameters | Superscript parse and homogeneity |
| Θ | Inputs, A codomain, seventh-power denominator, parameters | Homogeneity and semantic units |
| Ρ | Relation-arrow semantics, R codomain, derivative index sets | Co-definition and evolution not formalized |
| Σ | Integral variable/path, measure, integration constant, derivative rule | Source integral/ODE conflict |
| ΙΩΤΑ | Ten domains, product measure, integrability, normalization, unity dynamics | Integral and evolution dimensionally incomplete |

## 5. Symbol contract policy

Namespaced identities are mandatory for each layer-local depth variable R; resonance R, relational consistency R and ground function R; singularity S, entropy S and indexed spectral S_n; convergence C, complexity C, consciousness C_X and computational cost C_i; memory field Ω² versus operator-square notation; essence field Σ versus summation operator; and each α, β, γ, η and λ by equation/namespace unless source explicitly binds them.

No symbol receives a universal unit by its glyph.

## 6. Acceptance checklist for future equation contracts

An equation cannot be marked ready until:
1. Literal source expression and locator are retained.
2. All symbols resolve to namespaced IDs.
3. Mathematical type and domain/codomain are declared.
4. Dimension vector is assigned or explicitly dimensionless.
5. Every sum is homogeneous.
6. Every product/quotient is type-compatible.
7. Logarithm arguments are positive and dimensionless.
8. Parameters carry units/ranges and equation-local identities.
9. Integrals have domains, measures and normalization.
10. Derivatives/operators have independent variables and conventions.
11. Initial/boundary data and solution regularity are declared.
12. Cross-layer dependencies are acyclic or an explicit fixed-point/constraint solution is specified.
13. Unresolved source typography is not normalized by guesswork.
14. No source claim is elevated to empirical validation.

## 7. Validation boundary

- Documentation only; no source rows, registry count, tests, runtime, objective or API changed.
- No symbolic algebra engine or numerical solver was run.
- No Python unit tests, compileall or full test suite were run.
- No empirical validation is claimed.
