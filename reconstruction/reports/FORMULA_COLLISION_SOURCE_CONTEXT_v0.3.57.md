# v0.3.57 — Source-located literal collision context

## Purpose
Make each v0.3.56 literal collision group auditable from the source formula registry, rather than exposing only hashes and source IDs.

## Added evidence
Each collision member now carries:
- the exact registry literal expression;
- the NFC/whitespace-normalized expression used for fingerprinting;
- its existing corpus ID, formula ID, layer, source document and physical PDF page locator.

The validator reconstructs those strings from the primary and supplemental source registries and rejects edited or fabricated expression text. Existing collision IDs, membership, scope and summary counts remain independently checked.

## Interpretation boundary
This is source transcription context, not a new transcription from the PDF bytes. The exact strings are those already held by the registry. A normalized-string collision remains a literal match only; it does not establish semantic equivalence, derivation, same units, same profile, source error, or permission to merge. All groups remain UNREVIEWED / UNKNOWN / NO_MERGE.

## CI
The existing collision-review validator runs this enriched source-context check in CI. The latest run and exact commit must be read back before reporting success.
