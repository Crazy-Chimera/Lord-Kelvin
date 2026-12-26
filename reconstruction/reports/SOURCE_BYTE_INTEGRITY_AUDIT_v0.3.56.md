# v0.3.56 — Source byte integrity audit

## Purpose
The v0.3.50 manifest records SHA-256 values for 14 uploaded PDF snapshots, but CI does not contain those PDF bytes. This increment adds an opt-in verifier that compares available files against the manifest.

## Semantics
- Exact SHA-256 match: `MATCH`.
- Present file with different bytes: `HASH_MISMATCH` and validation error.
- Missing/unavailable file: `BYTES_UNAVAILABLE` and `UNKNOWN`, not a pass.
- The default CI invocation has no source directory and therefore records unavailable bytes without failing structural CI.
- A match proves byte identity with the recorded snapshot, not authenticity, correctness, or mathematical validity.

## Local source snapshot check — 2026-12-26
The 14 PDFs mounted in the conversation runtime were hashed with SHA-256 and compared to the v0.3.50 manifest:
- 14/14 exact hash matches.
- 0 mismatches.
- 0 missing files.
- All 11 primary layer PDFs, both supplemental PDFs, and the unmapped `Phi.pdf` reference matched their recorded snapshots.

This was a local runtime verification. The PDFs are not added to the repository; CI cannot independently repeat this byte check until the source bytes are made available to its runner.

## Tests
Three unit tests cover exact match, mismatch rejection, and missing-byte UNKNOWN handling.


## CI result
CI #320 (`51924267046`) ran without source_dir because the repository runner does not contain the uploaded PDFs: 0 matches, 14 unavailable, 0 mismatches, 14 UNKNOWN. This is expected and does not contradict the local 14/14 hash match performed against the mounted uploaded files in the conversation runtime.
