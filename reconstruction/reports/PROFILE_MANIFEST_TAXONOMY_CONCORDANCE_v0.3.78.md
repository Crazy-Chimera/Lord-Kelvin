# v0.3.78 — Profile manifest and canonical taxonomy concordance

## Result

The profile manifest and canonical taxonomy each contain ten records and can be reconciled one-to-one by their legacy identifiers. The taxonomy correctly distinguishes six conceptual/system objects, one eleven-aspect source catalogue, and three THE I lifecycle milestones.

This iteration adds an automated cross-artifact check. It does not declare any object a deployed executable runtime.

## 1. Canonical object classes

| Legacy ID | Manifest kind | Canonical object kind | Interpretation |
|---|---|---|---|
| phi_theory | foundational_theory | FOUNDATIONAL_THEORY | Φ source theory |
| agent_omega | collective_computation_architecture | COLLECTIVE_COMPUTATION_ARCHITECTURE | Conceptual collective-computation architecture |
| the_i | candidate_path_evaluator | CANDIDATE_PATH_EVALUATOR | Candidate path-evaluation method |
| prime_omega | five_phase_meta_method | FIVE_PHASE_META_METHOD | P→R→I→M→E methodology |
| architect_omega | symbolic_limit_profile | SYMBOLIC_LIMIT_CONCEPT | Symbolic Α limit concept |
| substrate_star | ideal_state_target | IDEAL_TERMINAL_STATE_CONCEPT | Terminal/ideal-state concept bundle |
| the_i_eleven_layer_stack | layered_theory_stack | SOURCE_LAYER_CATALOGUE | Eleven source aspects; not a runtime profile |
| the_i_v037 | historical_implementation_milestone | LIFECYCLE_MILESTONE | Historically reported implementation; bundle absent |
| the_i_v038 | historical_specification_milestone | LIFECYCLE_MILESTONE | Specification milestone only |
| the_i_v039 | planned_milestone | LIFECYCLE_MILESTONE | Plan only |

The legacy identifier the_i_eleven_layer_stack remains an alias for canonical ID source_layer_catalogue_11_aspects. It is not the canonical THE I path evaluator (the_i).

## 2. Layer membership

The layer catalogue must preserve exactly this order and membership:

Φ → Ω → Ω² → ΦΩ² → Γ → Π → Ψ → Θ → Ρ → Σ → ΙΩΤΑ

No other profile object should claim this layers list. The catalogue records source ontology, not eleven proven independent dimensions or eleven peer executable profiles.

ΙΩΤΑ remains the unifying meta-aspect over the ten named inputs Φ through Σ. This is compatible with retaining eleven canonical names while not counting ΙΩΤΑ as an eleventh peer input to its own ten-input integral.

## 3. Historical milestones are not peer profiles

The three version records represent different lifecycle states:
- v0.3.7: historical local implementation reported by chat; original source bundle absent from current repository snapshot.
- v0.3.8: specification milestone; no deployed provider established.
- v0.3.9: planned milestone; no implementation established.

Their presence in a legacy profile manifest is a compatibility/history artifact, not proof that three additional runtime profiles exist.

## 4. New structural validator

Added:
- reconstruction/the_i/profile_manifest_taxonomy_concordance_validator.py
- reconstruction/tests/test_profile_manifest_taxonomy_concordance.py
- CI invocation in .github/workflows/reconstruction-ci.yml

The validator checks one-to-one manifest/taxonomy identifier coverage; profile-kind ↔ canonical object-kind mapping; canonical alias for the eleven-layer catalogue; lifecycle milestone separation; exact eleven-layer membership and order; and no accidental layer-list leakage into other profile records.

Regression tests deliberately mutate a milestone class, remove ΙΩΤΑ from the layer list, and change the legacy layer-catalogue alias. Each mutation must be rejected.

## 5. Boundaries

This is structural cross-file concordance only. It does not establish that a profile is deployed or executable; validate profile parameter units or mathematical semantics; prove compatibility or conversions between profiles; reconstruct missing PRIME-Ω phase contracts or THE I v0.3.7 source code; or change any primary source equation or objective.

The current source bundle continues to mark unresolved semantics as UNKNOWN rather than silently promoting them to PASS.
