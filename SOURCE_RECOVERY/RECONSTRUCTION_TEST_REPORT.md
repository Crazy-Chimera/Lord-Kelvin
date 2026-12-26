# THE I depth-profile reconstruction — test report

**Package:** \`0.3.7-reconstruction.1\`  
**Status:** PASS for this clean-room reconstruction only  
**Original v0.3.7 compatibility:** NOT TESTED / NOT CLAIMED  
**Theory/physical validation:** NOT PERFORMED

## Environment and command

- Runtime: Python 3 (standard library only)
- Command: \`python -m unittest discover -s tests -v\`
- Additional check: \`python -m compileall -q the_i tests\`

## Results

- Unit tests: **14 passed, 0 failed**
- Compilation check: **passed**
- External runtime dependencies: none

## Coverage

1. Minimum external R across a complete path.
2. External R remains the only objective-admissible basis.
3. Θ, Ρ, and Σ log-ratio calculations remain independent.
4. Negative log-ratio results are preserved.
5. Zero and negative external path minima block objective use.
6. Incomplete evidence has no minimum and is not imputed.
7. Duplicate evidence is rejected.
8. Nonpositive log-ratio inputs are rejected.
9. Non-finite values are rejected.
10. Source and definition provenance are required.
11. Path order is preserved.
12. Evidence for states outside the path is reported.
13. Empty and duplicate path-state sequences are rejected.

## Interpretation boundary

These tests validate the included reconstruction's behavior against synthetic inputs. They do not rerun the historical 51-test v0.3.7 suite, authenticate the missing original ZIP, prove compatibility, or validate any physical claim in the theory.
