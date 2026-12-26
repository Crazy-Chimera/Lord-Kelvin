# THE I — Raw Field Adapters v0.3.4

Status: PROPOSAL + IMPLEMENTATION (discrete input adapter); not a recovered original THE I prompt or physical implementation.

## 1. Source-grounded fields

The project source documents describe:
- Φ as a local scalar measure of entanglement, with values described between 0 and 1.
- R as recursive depth / number of nested self-models.
- C as computational demandingness / complexity.
- K as consistency / coherence.
- Global non-elegance cost E = C/K, minimized toward Substrate* (C=0, K=1).

The source does not define a metric tensor for the THE I path, a numeric R field sampling protocol, or per-layer C_i and K_i fields. THE I's 11-layer cost vector is preserved from the prompt-history record, but its per-layer raw-field semantics are not independently recovered from the project PDFs.

## 2. Global vs per-layer costs

The Φ source defines one global C/K ratio. THE I prompt-history record contains E_i for eleven layers and E_i = integral(C_i/K_i) ds. These are not automatically equivalent. The adapter therefore requires explicit per-layer segment-integral contributions from an upstream provider. It does not copy global C/K into all eleven layers.

## 3. Adapter data model

- RawStateRecord: state identifier, recursive depth R, optional raw observations.
- RawFieldObservation: symbol, value, method, units, and source references.
- RawEdgeRecord: directed transition, supplied path-length increment, and eleven supplied integrated layer-cost increments.
- LayerIntegralIncrement: an already-integrated contribution to E_i, not a pointwise C_i/K_i density.

## 4. Aggregation proposal

For discrete path gamma = (s_0,...,s_n):

L_discrete = sum_k Δs_k
D_discrete = min_k R(s_k)
E_i_discrete = sum_k ΔE_i,k

This is a PROPOSAL discretization. The adapter only aggregates externally supplied increments; it does not calculate Δs from g_mu_nu or ΔE_i,k from C_i/K_i samples.

## 5. Validation

- Φ is checked against the source-described [0,1] range.
- R is a non-negative integer recursion level.
- Where supplied, C must be non-negative and K positive (denominator safety); no unsupported upper bound for K is imposed.
- Missing states/edges/layers, non-finite values, mixed units, and missing method/source metadata are rejected, not imputed.
- The resulting MetricProviderOutput is checked by the v0.3.3 audit validator.

## 6. Not implemented

No Φ-space coordinates, metric tensor, geodesic distance, field solver, finite-difference Ω estimator, memory kernel for Ω², C_i/K_i field decomposition, quadrature rule, calibration, empirical data, persistent storage, or convergence proof.

## 7. Required next evidence

To make the adapter physically meaningful, source materials must define:
1. operational coordinates or relational neighborhood for states;
2. the path line element ds / metric;
3. measured or calculated R per state;
4. operational C and K scales;
5. whether and how global C/K decomposes into eleven C_i/K_i;
6. how each layer's E_i integral is evaluated;
7. units, sampling frequency, uncertainty, and calibration.
