# Agent Ω v0.3.34 — Contract Validation Engine

Date: 2026-12-26  
Status: executable structural validator; proposal semantics remain non-authoritative.

## Scope

This increment adds `reconstruction/the_i/contract_validation_engine.py`, a deterministic standard-library-only validator for the v0.3.32 profile manifest/interface proposal and the v0.3.33 dependency graph/lifecycle proposal. It adds synthetic unit tests in `reconstruction/tests/test_contract_validation_engine.py`.

The validator checks:
- profile identifiers, required fields, interface-contract shape and input/output records;
- graph node identifiers, duplicate nodes/edges, edge references and profile-node coverage;
- lifecycle state uniqueness and transition targets;
- evidence-envelope fields, timestamps, source-reference structure, validation-state labels and uncertainty arrays;
- THE I candidate-path requirements: finite `D > 0`, external `R` provenance, and distinct Θ/Ρ/Σ evidence arrays;
- Agent Ω execution events: approved state, immutable approved-rule version and authorization provenance;
- PRIME-Ω phase transitions: exactly one forward step in P → R → I → M → E.

Diagnostics are stable records with `code`, `severity`, `location`, `message` and `evidence_refs`. The CLI supports human-readable or JSON output and returns a non-zero exit code on structural errors.

## Authority and safety boundaries

This is not a full Draft 2020-12 JSON Schema implementation. It parses the schema file and performs an explicit supported subset of structural checks; no external validator is bundled. It never evaluates source formulas, interprets overloaded glyphs, executes payload expressions, computes THE I scores, or changes source equations.

Unknown dimensions, domains, symbol meanings and incomplete source contracts remain unresolved. They are not promoted to structural errors merely because they are unknown. A schema-valid artifact is not qualified; a qualified artifact is not empirical validation. The validator does not itself approve or execute Agent Ω rules.

The strict flag is recorded in the report, but unresolved proposal semantics remain warnings in both modes. Structural violations remain errors in both modes.

## Running

From repository root:

```bash
python -m reconstruction.the_i.contract_validation_engine --root . --json
python -m unittest reconstruction.tests.test_contract_validation_engine
```

The default root is inferred from the module location. The validator reads the four proposal JSON files under `reconstruction/the_i/`.

## Validation boundary

The synthetic test suite covers duplicate profile IDs, dangling/duplicate graph edges, invalid lifecycle targets, malformed envelope metadata, THE I D/R gates, independent empty depth collections, Agent Ω authorization, and PRIME phase ordering. Test execution and CI status must be reported separately from this design description. No empirical validation is implied.


The repository baseline artifact is recorded at `reconstruction/reports/contract_validation_baseline_v0.3.35.json`. It is a read-only structural audit over the four pinned GitHub JSON inputs, not output from executing the Python engine. The integration regression test now runs `validate_repository` against the checked-out repository and expects zero structural errors plus the ten declared open-gap warnings. Actual Python test execution remains unclaimed until CI or a local run records it.
