# v0.3.53 — Deterministic resumable batch processing

## Objective
Provide reusable batch primitives so long-running reconstruction work can pause and resume without losing committed progress or silently accepting changed inputs.

## Commit model
- Ordered JSON-compatible records form a deterministic input plan.
- A plan SHA-256 binds the checkpoint to the complete input sequence.
- The checkpoint binds the stable processor ID and chunk size.
- Each completed chunk records offsets, input/output SHA-256 hashes and a previous-chunk hash.
- The full checkpoint is written to a temporary file, flushed and fsynced, then atomically replaced. Cursor and outputs are in one atomic commit.
- Resume validates the complete checkpoint and hash chain before processing more records.
- A processor exception leaves the last committed checkpoint intact; the incomplete chunk is replayed.
- Identical runs yield identical checkpoint hashes regardless of pause boundaries.

## Safety and limitations
- The processor must be pure or externally idempotent. Local checkpoint atomicity cannot roll back third-party side effects; use stable per-record idempotency keys.
- Changed input, processor ID or chunk size is rejected rather than silently resumed.
- SHA-256 detects accidental/tampered changes but is not a digital signature against an actor able to rewrite and re-hash the checkpoint.
- This framework does not claim completion of the 490-equation review or mathematical/empirical validation.

## Validation
Six tests cover pause/resume equivalence, interrupted chunks, input drift, processor/chunk drift, tamper detection and empty input. CI runs a built-in pause/resume self-check.


## v0.3.54 hardening
- Fixed processed_this_call reporting when max_chunks=0 or when resuming an already-complete checkpoint; it now reports zero records processed during that call.
- Checkpoint validation now enforces the deterministic chunk-size boundary, not only contiguous ranges and hashes.
- Boolean values are rejected for chunk_size and max_chunks even though bool is a Python int subtype.
- Added regression tests for zero-chunk calls, already-complete resume, chunk boundary mutation and boolean arguments.
