# THE I — validation and acceptance test plan

**Status:** planned tests only. No tests have been executed.

## A. Schema and layer integrity

1. Accept exactly eleven canonical layer identifiers in the canonical order.
2. Reject a missing layer.
3. Reject a duplicated layer.
4. Reject a reordered layer vector unless explicit key-based canonicalization is separately approved and logged.
5. Reject non-finite numeric values (NaN, +∞, −∞).

## B. Path and endpoint integrity

6. Accept a candidate whose start and end states match the configured endpoints.
7. Reject a candidate with a start-state mismatch.
8. Reject a candidate with an end-state mismatch.
9. Reject an empty or malformed path.
10. Preserve endpoint identity through every proposed M operation.

## C. Metric domains

11. Reject `D = 0` before evaluating `1/D`.
12. Reject `D < 0` under the proposed domain.
13. Reject `K_i = 0` before evaluating `C_i/K_i`.
14. Reject `K_i < 0` under the proposed domain.
15. Reject `C_i < 0` under the proposed domain.
16. Reject negative `E_i` under the proposed real geometric-mean domain.
17. Verify that all eleven E_i values are available.
18. Verify that a zero E_i is reported and not silently clamped.
19. Verify the specified geometric mean on a positive known test vector.
20. Verify the discrete objective independently against a hand-calculated fixture.

## D. Objective integrity

21. Verify `J_I = L × (1/D) × E_total` for a known fixture.
22. Verify product form remains the primary ranking criterion.
23. Verify weighted-sum comparison cannot override the primary ranking.
24. Verify units/scaling warnings are emitted when dimensional compatibility is unspecified.
25. Verify zero layer cost behavior is explicit and reproducible.

## E. Filters and evolution

26. K̂ returns PASS for a candidate satisfying the configured admissibility contract.
27. K̂ returns REJECT with reason code for each invalid-domain case.
28. F̂ is not evaluated on a K̂-rejected candidate.
29. F̂ returns PASS/REJECT according to configured thresholds; no implicit thresholds.
30. Combined acceptance requires both K̂ and F̂ to pass.
31. Evolution with no K̂ survivors returns `NO_CANDIDATE_PASSES_K`.
32. Evolution with no F̂ survivors returns `NO_CANDIDATE_PASSES_F`.
33. M preserves endpoints and provenance.
34. M records its version and parameters.
35. If elitist best-so-far retention is enabled, best-so-far J_I does not increase.
36. A stalled population is reported as stalled, not as converged.

## F. I² and stopping

37. Candidate with `J_I < ε_J` meets the recorded inequality, provided K̂/F̂ acceptance requirements are separately met in the chosen implementation profile.
38. Candidate with `J_I = ε_J` does not satisfy the strict less-than condition.
39. Candidate with `J_I > ε_J` does not satisfy the condition.
40. Missing epsilon yields `EPSILON_NOT_CONFIGURED`; no default is fabricated.
41. I² record stores all required metrics and provenance.
42. Formula 4 and formula 14 remain distinct in documentation and tests.

## G. Convergence claims

43. Threshold predicate Φ/R/K is evaluated exactly as specified.
44. Passing thresholds alone must not emit a proven-global-convergence status.
45. No convergence proof is reported without specified update dynamics and mathematical assumptions.
46. Limit-to-zero claim is reported as unproven unless a proof or reproducible evidence is supplied.

## H. Test reporting

Every run must include:
- software and contract version,
- test fixture version,
- pass/fail per test,
- observed output,
- expected output,
- failure reason,
- reproducibility metadata.

**Release gate:** no implementation may be labeled conforming until all applicable tests pass and the source/proposal boundaries remain intact.