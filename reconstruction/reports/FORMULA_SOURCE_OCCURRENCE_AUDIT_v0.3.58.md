# v0.3.58 — Formula source-page occurrence audit

## Result
Eleven source-page clusters contain 22 registry formula IDs, but the corresponding normalized literal expression occurs once in each extracted physical page:
- Rho PDF p.22: 10 clusters.
- ΦΩ² PDF p.19: 1 cluster.
- Total: 22 registry records mapped to 11 extracted source-page literal occurrences.

## Why this matters
This is stronger than a fingerprint collision alone. The records share the same source document and physical page; their source-section labels differ in several Rho cases (for example numeric Appendix B item vs named formula label), while the PDF page contains one literal instance. The ΦΩ² depth pair shares the same §5.1.3 source section and physical page.

## Classification
All 11 are HIGH-PRIORITY DUPLICATE_REGISTRY_ENTRY_CANDIDATES. This does not authorize deletion or merging: one source occurrence may intentionally support multiple conceptual catalog entries, and the registry may encode different indexing conventions. Original formula IDs, source sections and notes are preserved.

## Provenance method
Page text was extracted with Poppler 25.06.0 using pdftotext -layout. Occurrence counts use Unicode NFC normalization followed by whitespace removal, then exact substring count. The report stores SHA-256 fingerprints of source PDFs, raw extracted page text, normalized page text and normalized expressions.

## CI boundary
The source PDFs are not committed to the repository. CI validates document/page/hash metadata and the recorded one-occurrence counts, but cannot independently re-extract the PDFs. The counts were measured locally against the uploaded PDF bytes in this session.

## Non-goals
No equation is corrected, removed, merged, re-keyed or semantically adjudicated. Mathematical and empirical validity remain unassessed.


## Executed CI evidence
- CI #372 (`51925173647`) passed with 235 tests; source occurrence validator: 0 structural errors, 11 UNKNOWN manual-review findings, 11 clusters, 22 registry IDs and 11 extracted page occurrences.
- The metadata validator confirmed all PDF hashes and page locators agree with the source manifest. It did not re-extract PDF bytes in CI.
