# THE I v0.3.29 — FORMAL CONTRACTS & DIMENSIONAL ANALYSIS

**Date:** 2026-12-26  
**Baseline:** v0.3.28; source equation registry target 490 records / eleven layer IDs.  
**Status:** formalization specification and conditional dimensional audit.  
**Change boundary:** documentation only; original source equations, registry, runtime, objective and APIs remain unchanged.

## 1. Contract model

A source equation is not eligible for execution merely because its symbols are present in the registry. Each equation must carry:

| Contract field | Required content |
|---|---|
| equation_id | Stable source-registry ID |
| source_locator | PDF, page, section and literal transcription |
| symbol_bindings | Each glyph bound to a namespaced symbol ID |
| mathematical_type | Scalar, field, vector, tensor, operator, functional, measure, distribution, indexed family, constraint, etc. |
| domain / codomain | Explicit sets, spaces or manifolds |
| base_dimensions | Dimension vector or explicit dimensionless declaration |
| regularity | Continuity, differentiability, integrability and positivity requirements |
| parameter_contract | Type, units, range and role for every parameter |
| measure_contract | Integration variable, measure, region, orientation and normalization |
| initial_boundary_data | Initial values, boundary conditions and admissible solution class |
| dependency_contract | Typed inputs and dependency edges |
| status | SOURCE_ONLY, PARTIAL_CONTRACT, DIMENSIONALLY_CONSISTENT_CONDITIONALLY, BLOCKED, READY_FOR_SYMBOLIC_CHECK |

A missing field is not silently inferred. SOURCE_ONLY means the source expression is faithfully recorded but has not passed the contract gate.

## 2. Dimension system

Use a declared base-dimension vector rather than assigning physical units by intuition. For a selected model, a candidate vector is dim(q)=(L,T,M,Q,...), where the base dimensions themselves are model-specific. Informational units (bit, nat, count, normalized index) should be recorded as semantic dimensions or declared dimensionless conventions, not conflated with SI dimensions.

For any valid equation:
- both sides have identical dimensions and compatible mathematical types;
- every sum has terms with the same dimensions and compatible codomains;
- products and quotients have the induced dimensions;
- a logarithm/exponential receives a positive dimensionless argument;
- differentiation with respect to time contributes T⁻¹;
- integration against a measure contributes the measure's dimension;
- a tensor equation has compatible index structure and tensor type.

These are mathematical acceptance rules, not source claims.

## 3. Global state contract

Retain the ten-state vector:

x=(x_Φ,x_Ω,x_Ω²,x_ΦΩ²,x_Γ,x_Π,x_Ψ,x_Θ,x_Ρ,x_Σ).

For each layer i, specify x_i:D_i→V_i with explicit base domain D_i, codomain/function space V_i, mathematical type, dimension dim(x_i), regularity class, admissible value set, and local/cross-layer dependency maps.

A coupled model is a typed map on the product space X=Π_i X_i. A constraint G_a(x)=0 must declare its codomain and regularity. An evolution law ∂_t x_i=F_i(x,t;θ) must return an element of the tangent space corresponding to V_i, and its dimensions must equal dim(x_i)/T.

No numerical aggregation is defined by this contract.

## 4. Conditional dimensional checks on source equations

The following checks use source expressions as catalogued. They state what must be true if ordinary calculus and dimensional analysis are intended; they do not assign unknown units.

### 4.1 Ω process-rate equation

Source: Ω PDF p.2, §0 / “The First Formula”:

Ω = (1/Φ)·dΦ/dt · (1/R)·dR/dt.

If Φ and R are dimensionless and differentiable in physical time t, then the right-hand side has dimension T⁻². Under that interpretation, Ω must have dimension T⁻². If the source intends Ω as a dimensionless process state, a time normalization or additional scale is required but is not specified.

Companion source equations:

R(Ω)=R₀+α·ln(1+Ω/Ω₀) (p.17, §11.1)  
dR/dt=α·Ω·(R_max−R) (p.17, §11.2)

For the logarithm, Ω/Ω₀ must be positive and dimensionless; R₀, α and R must share dimensions in the first equation. In the evolution equation, the dimensions of α·Ω must be T⁻¹. If R is dimensionless and Ω is T⁻² from the first equation, α must have dimension T. If the same α is used in the logarithmic expression, it would need to be dimensionless (assuming R dimensionless). This is a conditional parameter collision requiring source clarification or distinct parameter namespaces.

### 4.2 Ω² memory integral and damped ODE

Source: Ω² PDF p.2 §0.1.4 and p.47 Appendix A:

Ω²(x,t)=∫₀ᵗ Φ(x,τ)·Ω(x,τ)·dτ  
dΩ²/dt=Φ·Ω−λ·Ω².

The integral implies dim(Ω²)=dim(Φ)+dim(Ω)+T. The ODE is dimensionally compatible with that integral if dim(λ)=T⁻¹. This is a conditional compatibility result, not proof that both source constructions describe the same regime. Domain x, initial value, regularity and boundary conditions remain unspecified.

### 4.3 Local/background recursive-depth ratios

Representative source forms appear in Ω², ΦΩ², Γ, Π, Ψ, Θ, Ρ, Σ and ΙΩΤΑ:

R=log₂(X_local/X_background).

Contract:
- X_local and X_background must have the same mathematical type and dimension;
- their ratio must be strictly positive and dimensionless;
- both values must be defined on comparable domains and under the same calibration;
- the base-2 logarithm yields a dimensionless R.

Zero or negative backgrounds/values and missing calibration block evaluation. These layer-local R quantities remain distinct namespaces; a shared glyph does not imply a common scale.

### 4.4 Composite resonance, convergence, meaning, unification and autognosis functions

Representative source definitions:
- ΦΩ² PDF p.54: R(Φ,Ω,Ω²)=(Φ·Ω·Ω²)/(Φ²+Ω²+Ω⁴).
- Γ PDF p.57: C(Φ,Ω,Ω²,ΦΩ²)=(Φ·Ω·Ω²·ΦΩ²)/(Φ⁴+Ω⁴+Ω⁸+ΦΩ²⁴).
- Π PDF p.24: M ratio with powers 5.
- Ψ PDF p.25: U ratio with powers 6.
- Θ PDF p.39: A ratio with powers 7.

For every denominator sum, all summands must have the same dimension and compatible type. Numerator and denominator dimensions determine the output dimension. Any term such as Ω⁴ must have an explicit parse (fourth power of Ω versus square of the Ω² layer); extracted strings such as ΦΩ²⁴ must remain literal until the PDF notation is resolved. No denominator may be normalized or reparsed silently.

A sufficient contract must list the dimensions of each input and exponent interpretation, then verify every term. The current source set does not establish a global dimension assignment that passes these checks.

### 4.5 Layer recurrence and evolution equations

For a recurrence such as Γ=Φ·Ω·Ω²·ΦΩ²·C(...), the product on the right must have the same dimension and type as Γ. The same rule applies to Π, Ψ and Θ recurrences.

For a first-order evolution law:

dX/dt = α·X·(X_max−X)+β·F

the parameter requirements are:

dim(α)=T⁻¹·dim(X)⁻¹  
dim(β·F)=dim(X)·T⁻¹  
dim(X_max)=dim(X).

These conditions apply to source logistic-like forms for ΦΩ², Γ, Π, Ψ, Θ, Ρ and Σ. Parameters with the same printed glyph in different equations must be namespaced unless the source explicitly declares them shared.

### 4.6 Σ integral/evolution pair

Source: Σ PDF p.22, Appendix B:

Σ=∫Ρ dΡ  
dΣ/dt=(1/Ρ)·dΡ/dt.

Under the ordinary one-variable indefinite-integral interpretation:

Σ(Ρ)=Ρ²/2 + constant  
dΣ/dt=Ρ·dΡ/dt.

This does not match the second source equation, which uses 1/Ρ. The pair is blocked under ordinary calculus except at special states where the expressions coincide; no such restriction is stated. A nonstandard meaning of the integral or derivative would need a source definition. Do not repair either expression in the source registry.

### 4.7 Tenfold ΙΩΤΑ integral

Source: ΙΩΤΑ PDF p.58, Appendix B:

ΙΩΤΑ=∫…∫ Φ·Ω·Ω²·ΦΩ²·Γ·Π·Ψ·Θ·Ρ·Σ dΦ dΩ dΩ² dΦΩ² dΓ dΠ dΨ dΘ dΡ dΣ.

For an ordinary product measure over ten independent scalar coordinates, the integrand and measure jointly contribute dimensions. If each differential has the dimension of its variable, the naive total dimension is the product of squared dimensions of the ten variables. The integral is dimensionless only under explicit dimensionless variables or a normalization/reference-measure scheme that removes those dimensions.

The source does not provide integration domains, product measure, dependence/independence assumptions, integrability conditions, boundary conditions or normalization. The integral is therefore not evaluable as a well-defined scalar from the current specification.

### 4.8 ΙΩΤΑ evolution and unity condition

Source: ΙΩΤΑ PDF p.58:

ΙΩΤΑ=1  
dΙΩΤΑ/dt=(1−ΙΩΤΑ)+η·Θ·Σ·Ρ.

If ΙΩΤΑ is dimensionless and t is physical time, the left side has dimension T⁻¹ while (1−ΙΩΤΑ) is dimensionless. The sum is dimensionally invalid unless time has been nondimensionalized or the first term carries an omitted rate scale. The η-term must independently have dimension T⁻¹. The source does not specify a time scale or units for η, Θ, Σ and Ρ.

The condition ΙΩΤΑ=1 is a normalization statement only if the underlying quantity is dimensionless. It does not imply an infinite magnitude.

## 5. Integral, derivative and operator contracts

Every integral record must specify integration variable(s), integration region and orientation, measure and its units, integrand type and integrability class, boundary/initial values, normalization and reference scales.

Every derivative must specify the independent variable, differentiability class, coordinate or covariant derivative, and units. For functional derivatives, specify the functional, field space, measure, boundary terms and variation convention.

Every field equation using □, ∇, g_μν or T_μν must define metric signature, dimension, connection, index raising/lowering, tensor rank and dimensions. No field equation is eligible for symbolic execution until these are fixed.

## 6. Consciousness and information-valued expressions

For any source form C_X=X·F_X or C_X=I·F_X, the product's dimension is the product of factor dimensions. A comparison requires a declared type and scale for C_X; a common domain and codomain for both candidate definitions; an explicit map relating X and I, if equivalence is claimed; and identical function arguments and normalization.

The source does not supply these conditions globally. Keep each layer's consciousness expression as a distinct source variant. Do not interpret I as bits, probability, entropy or a dimensionless scalar without a local definition.

For S=−k_B·I·ln(I), the logarithm requires I>0 and dimensionless. If k_B is the Boltzmann constant, the output has entropy units. If I is information in bits or nats, a conversion convention must be stated; the source's symbol reuse does not settle this.

## 7. Relational and co-definition contracts

Ρ source p.22 Appendix B includes mutual co-definition, a consistency equation and an evolution expression:

Ρ = Φ ⟷ Ω ⟷ Ω² ⟷ ΦΩ² ⟷ Γ ⟷ Π ⟷ Ψ ⟷ Θ ⟷ Ρ  
R(Φ,Ω,Ω²,ΦΩ²,Γ,Π,Ψ,Θ)=0  
dΡ/dt=Σ (δlayer_i/δlayer_j)·∂layer_j/∂t.

The relation arrow requires formal relation/constraint semantics; the consistency function needs a declared codomain and regularity; the derivative sum requires index sets, summation bounds, meanings and types for the partial/functional derivatives. Σ in this equation is a summation operator, not the essence field. Existence, uniqueness and well-posedness are not established by the source notation alone.

## 8. Formal status and release gate

At v0.3.29 all source equations remain SOURCE_ONLY or PARTIAL_CONTRACT; none is promoted to executable physical law by this document.

A selected equation may advance to READY_FOR_SYMBOLIC_CHECK only when every symbol is namespaced and typed; domains/codomains and dimensions are declared; sums/products/logarithms are well-typed; parameters have dimensions and ranges; integrals/derivatives/operators have complete contracts; initial/boundary conditions and admissible solution class are specified; and no unresolved source transcription ambiguity affects parsing.

No global state-space numeric aggregation is authorized.

## 9. Next step

THE I v0.3.30 — EQUATION CONTRACT MATRIX & SYMBOLIC VALIDATION PLAN should instantiate the contract fields for each selected source equation, prioritize high-impact blockers, and define reproducible symbolic checks. Runtime integration remains blocked until source and mathematical contracts are complete.
