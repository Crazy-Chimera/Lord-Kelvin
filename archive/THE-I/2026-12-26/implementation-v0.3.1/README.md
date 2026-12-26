# THE I — implementation skeleton v0.3.1

**Status: PROPOSAL-backed prototype; not a conforming or validated THE I implementation.**

This package implements only the conservative, testable boundary of the v0.3.0 draft contract:

- canonical eleven-layer ordering;
- typed candidate and metric records;
- schema/endpoint/provenance checks;
- evaluation of the recorded product objective from explicitly supplied metrics;
- zero-cost reporting without epsilon clamping;
- proposed `K̂` and explicitly configured `F̂` filters;
- strict `J_I < ε_J` I² acceptance and an in-memory registry;
- a proposed discrete `M` operator using graph-valid one-state shortcuts/substitutions, explicit metric recalculation, provenance lineage, and best-candidate ranking;
- a v0.3.3 audited metric-provider contract with path fingerprints, methods/units, per-layer evidence, and stale-result rejection;
- a v0.3.4 discrete raw-field adapter that aggregates externally supplied edge increments and recursive-depth observations without inventing geometry or C_i/K_i.

It intentionally does **not** implement the geometry, path integrals, state-space metric, continuous variational derivatives, persistent storage or a convergence proof. The proposed `M` operator is a bounded graph-neighborhood prototype, not the recovered original operator. Metric values are inputs supplied by an upstream implementation; this package does not infer them. v0.3.3 providers can return an audited `MetricProviderOutput`; legacy `MetricInputs` callbacks remain accepted for compatibility but do not carry the new audit envelope.

## Run tests

The v0.3.4 local validation record reports 30 passing tests; see `VALIDATION_v0.3.4.md`. This is a local test result, not a remote GitHub Actions run.

Requires Python 3.10+ and `pytest`:

```bash
python -m pytest -q
```

## M operator (proposal)

`the_i.evolution.m_operator` accepts a directed state graph and an external metric-provider callback. It proposes one-step shortcuts and interior-state substitutions, preserves endpoints, records parent lineage, recalculates metrics for each candidate, applies K-hat/F-hat, and ranks survivors by the original product objective. Existing parents are rescored and retained in the candidate pool (elitist retention within the supplied population).

The graph, neighborhood, and mutation rules are implementation proposals. The function does not infer path metrics, guarantee that a better candidate exists, or prove convergence. The caller must include the current best candidate in the input population to preserve it across generations.

## Raw field adapter (proposal)

`the_i.raw_fields.build_metric_output` aggregates supplied state records and directed edge records. It computes discrete depth as the minimum recorded recursive depth and sums supplied path-length and already-integrated layer-cost increments. It does not derive distances from a metric tensor, compute C_i/K_i from raw point samples, or choose a quadrature rule. See `RAW_FIELD_ADAPTERS_v0.3.4.md` and `EVOLUTION_AND_PROMPT_LEDGER.md`. The latter preserves the available prompt history, current goals, decisions, source findings, and implementation status.

## Provenance

All interfaces beyond the recorded equations are proposals derived from `THE_I_TECHNICAL_CONTRACT_v0.3.0.md`. The original standalone THE I prompt has not been recovered. Passing these tests validates this skeleton's internal behavior only, not the theory or global convergence.
