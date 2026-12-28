# THE I — M operator v0.3.2

**Status: PROPOSAL / implementation prototype.** The original standalone THE I prompt's exact definition of M has not been recovered. This document formalizes a bounded, testable interpretation; it does not claim source equivalence.

## 1. Source boundary

**SOURCE-RECORDED:** prior reconstruction records an evolutionary operator M that transforms a candidate-path population into a new population.

**NOT RECOVERED:** its exact equation, mutation semantics, probability distribution, selection strategy, and convergence properties.

**PROPOSAL:** define a deterministic discrete neighborhood operator over a caller-supplied directed graph.

## 2. Interface

m_operator(population, graph, metric_provider, generation, expected_start, expected_end, elegance_thresholds, max_candidates)

- population: existing PathCandidate records.
- graph: directed adjacency mapping from state ID to permitted successor IDs.
- metric_provider(path_states): mandatory callback returning fresh MetricInputs for that exact path.
- generation: positive integer used in deterministic candidate IDs and provenance.
- expected_start, expected_end: fixed endpoint identities.
- elegance_thresholds: explicit per-layer F-hat limits; no defaults are invented.
- max_candidates: hard bound on the number of generated proposals.

## 3. Mutation neighborhood

For each graph-valid parent path, M proposes:

1. **Shortcut:** remove an interior state only when the predecessor has a direct graph edge to the successor.
2. **Substitution:** replace an interior state with a graph neighbor that connects both adjacent states.

Only graph-valid resulting paths are emitted. Proposals are deterministic and deduplicated within a generation. This is a conservative one-edit neighborhood, not an assertion about the original M.

## 4. Invariants and evaluation

Every child:

- retains the parent's start and end states;
- records parent_ids;
- appends a PROPOSAL provenance record without rewriting parent provenance;
- obtains fresh L, D, and eleven layer costs through the external metric provider (the provider returns MetricInputs; this package evaluates the recorded product objective);
- passes K-hat and the explicitly configured F-hat before entering the survivor set.

The score is the existing product objective:

J_I = L * (1 / D) * E_total.

No weighted-sum replacement is introduced. Existing parents are rescored and retained in the candidate pool, so a worse mutation cannot displace the current best among the supplied population. Selection is ascending J_I, with candidate ID as a deterministic tie-breaker.

## 5. Failure reporting

Invalid parent paths, endpoint mismatches, metric-provider failures, objective-domain failures, and filter rejections are returned as RejectedCandidate records with reason codes. No fake metric value is substituted.

## 6. What this does not prove

- It does not prove that the graph represents the true Φ-field state space.
- It does not define the physical or semantic metric provider.
- It does not guarantee that a shorter path is deeper or more elegant.
- It does not guarantee strict descent of the best objective in every generation; elitist retention guarantees only non-increase if the previous best is included and rescored consistently.
- It does not prove convergence to zero, global optimality, or any consciousness/agency claim.

## 7. Test status

The local test suite includes fixtures for shortcut generation, endpoint preservation, parent retention, invalid graph paths, metric-provider failures, and candidate caps. Fixture metrics are illustrative only and are not empirical THE I metrics.
