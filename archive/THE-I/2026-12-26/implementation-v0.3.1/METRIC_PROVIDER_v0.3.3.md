# THE I — Metric Provider Contract v0.3.3

Status: PROPOSAL + IMPLEMENTATION (contract validation only); not a recovered original THE I definition.

## Source formulas preserved
L[gamma] = integral_gamma ds
D[gamma] = min_t R(gamma(t))
E_i[gamma] = integral_gamma (C_i/K_i) ds
E_total = (product_i E_i)^(1/11)
J_I = L * (1/D) * E_total

No geometry, R field, C_i/K_i fields, discretization, quadrature, units, or calibration are inferred.

## Contract
A provider accepts the exact ordered discrete path and returns MetricInputs plus MetricEvidence. Evidence includes provider ID/version, methods and units for L and D, per-layer method/units/source references, and a SHA-256 fingerprint of the ordered path.

## Validation
Reject missing provider identity/version; stale path fingerprints; missing layer evidence; missing methods/units; non-finite or negative costs; disagreement between layer values and evidence; invalid length; and non-positive depth. Zero layer costs remain allowed because the recorded geometric mean permits zero.

## Source responsibilities
A real provider must document the metric used by ds, R values and minimum operation, and each layer's C_i and K_i fields and ratio/integral. The source does not identify their data sources or numerical method. The implementation must not fabricate these.

## Units
The source does not specify compatible units or normalization across L, D and E_i. Units are recorded, not normalized. J_I is not yet dimensionally validated.

## Limits
Implemented: typed evidence envelope, fingerprint, validation, M integration, deterministic fixtures.
Not implemented: real Phi-space metric, raw field ingestion, numerical integration, calibration, empirical validation, global optimization, convergence proof, persistence, or deployment.
