# v0.3.69 — Source PDF snapshot verification

## Objective
Re-open the uploaded PDF corpus and independently compare each file with the repository's v0.3.50 source-document manifest. This is a byte-level snapshot and extraction reproducibility check, not yet a row-by-row formula transcription audit.

## Method
For every manifest document:
1. Resolve the canonical filename or an explicitly recorded filename alias.
2. Recompute SHA-256 from the mounted PDF bytes.
3. Read the physical page count using `pdfinfo`.
4. Re-extract text using `pdftotext -layout`.
5. Compare extracted character count and nonempty-page count with the manifest.

Tool versions in this execution: Poppler `pdfinfo 25.06.0` and `pdftotext 25.06.0`.

## Result

| Document ID | Corpus role | Pages | SHA-256 | Extracted characters | Result |
|---|---|---:|---|---:|---|
| PHI | Primary layer | 56 | Match | 138,505 | MATCH |
| SIGMA | Primary layer | 29 | Match | 34,137 | MATCH |
| IOTA | Primary layer | 59 | Match | 79,448 | MATCH |
| OMEGA | Primary layer | 34 | Match | 37,368 | MATCH |
| OMEGA2 | Primary layer | 49 | Match | 68,875 | MATCH |
| PHI_OMEGA2 | Primary layer | 56 | Match | 65,010 | MATCH |
| GAMMA | Primary layer | 58 | Match | 75,972 | MATCH |
| PI | Primary layer | 26 | Match | 25,289 | MATCH |
| PSI | Primary layer | 27 | Match | 25,456 | MATCH |
| THETA | Primary layer | 40 | Match | 62,327 | MATCH |
| RHO | Primary layer | 29 | Match | 34,616 | MATCH |
| ARCHITECT_OMEGA | Supplemental | 74 | Match | 104,888 | MATCH |
| AGENT_OMEGA_TCC | Supplemental | 58 | Match | 89,503 | MATCH |
| PHI_REFERENCE | Unmapped reference | 90 | Match | 189,087 | MATCH |

**Aggregate:** 14/14 files matched all four recorded integrity fields; 0 mismatches; 0 missing or ambiguous files; 685 physical pages; 1,030,481 extracted characters in total.

The RHO source filename alias resolved to the mounted file and did not create an ambiguity.

## Interpretation boundary
This establishes that the PDF bytes currently mounted in this session are exactly the snapshots identified by the repository's SHA-256 values, and that Poppler 25.06.0 reproduces the recorded page and text-extraction metadata.

It does **not** establish that each of the 490 equation strings is present verbatim on its recorded page. Textual equation-to-page reconciliation remains the next subtask. It also does not establish mathematical validity, semantic equivalence, source authority or empirical validity.

## CI limitation
The PDF bytes remain outside the repository. GitHub Actions cannot independently recompute this 14-file result from the repository checkout. CI can test the verifier's behavior with synthetic fixtures and validate the source manifest, but the 14/14 snapshot result is an observed execution against the uploaded files in this session.

## Implementation
- `reconstruction/the_i/source_pdf_snapshot_verification.py`
- `reconstruction/tests/test_source_pdf_snapshot_verification.py`


## CI verification
CI #607 (`51932250473`) passed on exact main HEAD `7b72739395e600c8ac438ee6e9c22e7c0b51ce77`: Python 3.11 compileall and 318 standard-library tests passed. The test suite includes synthetic verifier tests. This CI run did not access the uploaded PDF bytes.
