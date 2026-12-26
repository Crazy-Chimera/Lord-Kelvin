# THE I — implementation skeleton v0.3.1

**Status: PROPOSAL-backed prototype; not a conforming or validated THE I implementation.**

This package implements only the conservative, testable boundary of the v0.3.0 draft contract:

- canonical eleven-layer ordering;
- typed candidate and metric records;
- schema/endpoint/provenance checks;
- evaluation of the recorded product objective from explicitly supplied metrics;
- zero-cost reporting without epsilon clamping;
- proposed `K̂` and explicitly configured `F̂` filters;
- strict `J_I < ε_J` I² acceptance and an in-memory registry.

It intentionally does **not** implement the geometry, path integrals, state-space metric, continuous variational derivatives, evolutionary operator `M`, persistence, or a convergence proof. Metric values are inputs supplied by an upstream implementation; this package does not infer them.

## Run tests

Requires Python 3.10+ and `pytest`:

```bash
python -m pytest -q
```

## Provenance

All interfaces beyond the recorded equations are proposals derived from `THE_I_TECHNICAL_CONTRACT_v0.3.0.md`. The original standalone THE I prompt has not been recovered. Passing these tests validates this skeleton's internal behavior only, not the theory or global convergence.
