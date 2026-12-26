# v0.3.68 — Row-level registry provenance manifest

## Purpose
Create a row-by-row provenance trace from every literal source tuple used by the unified equation registry to the corresponding runtime `SourceEquation`.

## Manifest fields
Each of the 490 records includes:
- zero-based registry offset and qualified formula ID;
- source collection and repository module path;
- collection-local tuple index and AST tuple-start source line;
- tuple field count and SHA-256 digest of the literal tuple;
- layer, local key, family, literal expression, source PDF filename, physical page, section, namespace and source note;
- whether the runtime `SourceEquation` fields exactly match the source tuple;
- the runtime transcription and interpretation status.

The collection summaries retain the 14 collection offsets, row counts, per-layer counts and deterministic collection digests. The complete manifest can be emitted with `python -m the_i.registry_row_provenance_manifest --json`; CI runs the compact summary.

## Validation boundary
The validator rebuilds all rows from repository AST tuples and compares the complete ordered manifest with live runtime `EQUATIONS`. It checks 490-row coverage, unique formula IDs, contiguous offsets, source line and PDF locators, and tuple-to-runtime equality.

This establishes how the current repository constructs each registry record. It does not re-extract PDF bytes, validate equation mathematics, establish semantic equivalence, infer author intent, or validate empirical claims. Mathematical and semantic validity remain NOT_ASSESSED. No source tuple, formula ID, registry record or runtime behavior is modified.

## Verified snapshot

CI #596 (`51930714977`) passed on exact main HEAD `eb2530478a1da1ead214642406f5b66b170309cc`:
- 490 manifest records across 14 collections;
- 490 unique qualified formula IDs;
- 490/490 runtime `SourceEquation` records matched their source tuple fields;
- zero runtime mismatch offsets;
- manifest SHA-256: `e2b29b4237bba7e4cbbb94f225b1d779715ebd4e9ce4a461f225c30828775b73`;
- Python 3.11 compileall passed and 315 standard-library tests passed.

The 490 UNKNOWN diagnostics concern mathematical/semantic validity not assessed by this provenance manifest; they are not source-to-runtime mismatches.
