# Eleven-layer registry validation report

**Date:** 2026-12-26  
**Scope:** isolated local validation of the clean-room reconstruction package.

## Commands

- PYTHONPATH=/mnt/data/thei_v0312 python -m unittest discover -s /mnt/data/thei_v0312/tests -v
- python -m compileall -q /mnt/data/thei_v0312

## Results

- 19 tests passed: 13 existing layer-admissibility tests and 6 new layer-registry tests.
- compileall completed successfully.
- Registry contains exactly eleven unique IDs.
- Every registry record passes Gate 1 with a primary PDF locator.
- Every layer remains BLOCKED by the numeric admissibility gate under the currently absent measurement contracts.
- Ρ co-definition edges remain separate from directed dependency metadata.

## Limits

This was an isolated local test run against the clean-room reconstruction package, not a full repository test suite or CI run. The tests use synthetic metadata and do not validate physical claims, measure any layer, recover the original THE I v0.3.7 source, or prove compatibility with it.
