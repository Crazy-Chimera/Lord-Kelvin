# THE I v0.3.4 — Validation Record

Date: 2026-12-26
Scope: local working copy of the v0.3.4 raw-field adapter implementation.

## Results

- pytest: 30 passed.
- compileall: passed.
- New raw-field tests: 7.
- Existing contract, M-operator, and metric-provider tests remain included in the 30-test suite.

## Coverage added

1. Aggregation of supplied edge-length increments.
2. Minimum recursive depth across the ordered path.
3. Audit evidence and path fingerprint validation.
4. Φ range validation.
5. C non-negativity and K positivity when those observations are supplied.
6. Rejection of missing states and edges.
7. Rejection of mixed path units and inconsistent per-layer units across path segments.
8. Rejection of incomplete eleven-layer edge-integral maps.

## Important qualification

The local test suite ran against the local working copy at /mnt/data/the_i_v031. The implementation and corrected raw-field test were also committed to the GitHub feature branch and files were fetched back for presence/content verification. No GitHub Actions run or remote clone execution is claimed.

Fixtures are illustrative software tests, not empirical Φ-space measurements. Passing tests validates the adapter's internal behavior only.
