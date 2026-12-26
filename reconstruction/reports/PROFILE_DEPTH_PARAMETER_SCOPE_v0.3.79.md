# v0.3.79 — Layer-depth parameter ownership and THE I consumer scope

## Finding

The profile parameter registry previously contained only three layer-local logarithmic depth records (Θ, Ρ, Σ), each owned by the legacy eleven-layer catalogue object but available only to that catalogue. The historical THE I profile manifest, however, explicitly lists optional independent Θ/Ρ/Σ depth evidence as dependencies. This left the source-layer ownership correct but the declared consumer scope incomplete.

The registry now preserves source-layer ownership while explicitly allowing THE I to consume those three bases as separate diagnostic evidence. This does not allow them to replace externally supplied R in the original objective.

## 1. Complete source-layer depth inventory

The eleven primary layer PDFs contain nine local/background log-ratio depth formulas:

| Layer | Registry parameter | Source page(s) | THE I v0.3.7 status |
|---|---|---|---|
| Ω² | R_omega2 | 13, 26, 48 | Source candidate; not reported as v0.3.7 diagnostic |
| ΦΩ² | R_phi_omega2 | 19 | Source candidate; not reported as v0.3.7 diagnostic |
| Γ | R_gamma | 18 | Source candidate; not reported as v0.3.7 diagnostic |
| Π | R_pi | 8 | Source candidate; not reported as v0.3.7 diagnostic |
| Ψ | R_psi | 9 | Source candidate; not reported as v0.3.7 diagnostic |
| Θ | R_theta | 13 | Explicit independent diagnostic basis |
| Ρ | R_rho | 8 | Explicit independent diagnostic basis |
| Σ | R_sigma | 8 | Explicit independent diagnostic basis |
| ΙΩΤΑ | R_iota | 18 | Source candidate; not reported as v0.3.7 diagnostic |

The six additional source formulas are now represented in the parameter registry as source-layer parameters, but their allowed consumers remain limited to the source-layer catalogue. No automatic THE I adoption is inferred.

## 2. Three distinct R namespaces

The registry now makes the ownership/consumer boundaries explicit:

1. Layer-local R parameters: nine distinct source-layer depth constructs, each kept in its own namespace.
2. THE I R_external: the only depth input to the original THE I objective, with provenance required.
3. PRIME-Ω R_target=12: a design target belonging only to PRIME-Ω.

The historical v0.3.7 chat names Θ, Ρ and Σ as parallel diagnostic bases, not substitutes for R_external. It also requires independent minima, no averaging, no imputation, no automatic conversion, and D>0 for the objective.

## 3. Registry change

The profile parameter registry now contains 25 records:
- 4 Φ Theory parameters;
- 2 Agent Ω parameters;
- 3 THE I objective parameters;
- 5 PRIME-Ω target parameters;
- 2 Substrate* state parameters;
- 1 Architect Ω symbolic limit parameter;
- 9 layer-local depth parameters.

The three historical diagnostic bases have both the source-layer catalogue and THE I as allowed consumers. The six other source-discovered depth candidates remain catalogue-only. All nine values remain UNKNOWN; conversions remain unapproved.

## 4. Validation added

Added:
- reconstruction/the_i/profile_depth_parameter_scope_validator.py
- reconstruction/tests/test_profile_depth_parameter_scope.py
- CI invocation in .github/workflows/reconstruction-ci.yml

The validator protects the nine-parameter inventory, THE I's three diagnostic consumers, the six unpromoted candidates, the external-R-only objective binding, and the PRIME-Ω-only R target. Tests deliberately mutate each of these boundaries.

## 5. Evidence and limits

The primary layer PDFs establish the nine source formulas. The historical chat snapshot establishes the v0.3.7 subset Θ/Ρ/Σ and the external-R-only objective rule. The v0.3.7 ZIP itself is not present in the repository snapshot; therefore this is a source/manifest consumer-scope correction, not a reconstruction or modification of the historical implementation.

No numerical values, calibration, dimensional contracts, conversions, objective runtime or empirical claims were added. UNKNOWN remains UNKNOWN.

## 6. CI result

The integrated CI run #717 (run ID 51940547037) passed on commit c25f0de192016a0704b8aed5ff8ab669efd9ed7b. Python 3.11 compilation succeeded and 351 standard-library tests passed. The new depth-parameter scope validator and the existing parameter provenance, formula-binding, source-evidence crosswalk and semantic-discrepancy validators all executed successfully. Earlier intermediate CI runs failed while the 19-record assumptions in downstream audit fixtures were being updated; the final integrated run includes the synchronized 25-record fixtures and passed.
