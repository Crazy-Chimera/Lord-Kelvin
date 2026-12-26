# THE I v0.3.7 — Clean-Room Reconstruction Blueprint

**Reconstruction version:** \`0.3.7-reconstruction.1\`  
**Original source status:** not recovered  
**Compatibility:** not claimed.

## 1. Recovered behavior

- One ordered path-state sequence is supplied.
- Four depth bases are represented independently: EXTERNAL, THETA, RHO, SIGMA.
- EXTERNAL observations are supplied as raw R values.
- THETA/RHO/SIGMA observations derive \`log2(local/background)\` from their own source-defined field pairs.
- Each basis preserves its own ordered state observations and its own minimum.
- A basis is complete only if every path state has exactly one valid observation and no evidence errors.
- Incomplete bases expose no minimum; partial valid observations remain visible for diagnostics.
- \`objective_depth()\` uses only the EXTERNAL basis and returns an objective-admissible depth only when the evidence is complete and its minimum is strictly positive.
- No averaging, conversion, substitution, clamping, or imputation across bases is permitted.

## 2. New reconstruction decisions (not original source claims)

1. API signatures and dataclass fields are designed from the chat-reported names, not recovered source definitions.
2. Missing, duplicate, non-finite, nonpositive log-ratio inputs, unknown path-state evidence, and missing provenance have stable issue codes.
3. A basis minimum is exposed only when the basis is complete. This is a conservative choice to avoid using a partial path minimum.
4. \`objective_depth()\` returns a structured \`ObjectiveDepthResult\`, not an unverified historical return type.
5. The module uses only Python's standard library and has no runtime dependencies.

## 3. Public API

- \`DepthBasis\`
- \`DepthStateEvidence\`
- \`DepthValue\`
- \`DepthIssue\`
- \`BasisDepthResult\`
- \`RecursiveDepthProfile\`
- \`ObjectiveDepthResult\`
- \`build_recursive_depth_profile(path_state_ids, evidence)\`
- \`objective_depth(profile)\`

## 4. Domain contract

- All supplied numeric values must be finite.
- Log-ratio local and background values must both be strictly positive.
- Negative log-ratio results are preserved; they are not clamped.
- The EXTERNAL R basis may contain negative or zero observations for diagnostic purposes, but the original objective is inadmissible when its path minimum is \`<= 0\`.
- Missing evidence, duplicate observations, invalid values, and missing provenance remain explicit issues.
- The profile never infers an EXTERNAL R from Θ, Ρ, or Σ.

## 5. Acceptance boundary

The included synthetic tests exercise this reconstruction's contract. They do not prove compatibility with the original v0.3.7. Compatibility can only be evaluated after the original archive and original tests are recovered.
