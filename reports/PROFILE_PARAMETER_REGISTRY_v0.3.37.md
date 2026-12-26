# v0.3.37 — Profile Parameter Registry (proposal)

**Date:** 2026-12-26  
**Base:** `35705b19f0a3e1bd7979733d34b9488c0af44d68`  
**Status:** proposal-only registry and conservative structural validator.

## Scope

Adds a parameter-binding layer above the existing profile manifest and source equation catalogue. The composite identity is `(profile_id, namespace, parameter_id, formula_id, source_ref, version)`. Glyph spelling is metadata, not identity. The registry does not modify source equations, the 490-row equation catalogue, profile contracts, or THE I objective.

## Registry contents

The initial 18 records cover Φ Theory K/C/E and Φ field, Agent Ω C_self and Ω(t), THE I external R/D/E_total, PRIME-Ω targets Φ/Ω/R/E, Substrate* K/C, Architect Ω symbolic Α, and independent Θ/Ρ/Σ depth bindings.

All exact source locators not present in the repository evidence are explicitly null/qualified as unavailable. Chat-snapshot citations remain chat-snapshot authority, not primary-PDF authority. Several source-derived semantics remain incomplete.

## Validator semantics

- Structural defects and duplicate composite keys are errors.
- An approved cross-profile conversion without evidence is an error.
- Missing source locators, units, domains, codomains, calibration, or incomplete semantic status produce `UNKNOWN`.
- `UNKNOWN` is never promoted to `PASS`.
- Same glyph in different namespaces is permitted.
- Version is part of the composite key.
- TARGET is distinct from SOURCE_VALUE and OBSERVATION.
- No arbitrary expression evaluation or unit inference occurs.

## Explicit non-claims

This is not full JSON Schema execution, dimensional analysis, symbolic mathematics, empirical validation, or a fresh re-count of the equation registry. The 490-row historical count is left untouched and is not reverified here. The original source documents and historical chat snapshots were not re-extracted in this increment; locators remain incomplete where the checked-in catalogue lacks them.

## Next gaps

1. Re-open each primary PDF and record exact page/section/line locators for every parameter.
2. Recover exact PRIME-Ω source records for targets and missing phase parameters.
3. Resolve formula-version identity and source authority at the occurrence level.
4. Add profile-specific dimensional/domain contracts only when supported by primary evidence.
5. Add explicit approval records for any future cross-profile mapping.
