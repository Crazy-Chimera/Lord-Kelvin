# v0.3.49 — Finding evidence locator and claim-traceability audit

## Scope
Adds a source-evidence layer above the v0.3.48 discrepancy register. It traces each of the ten findings to physical PDF pages, curated project-chat snapshots or repository audit artifacts. It does not adjudicate semantics.

## Inventory and coverage
- 10 discrepancy findings have at least one linked evidence record.
- 26 evidence records are indexed.
- 21 records point to primary PDF pages; 5 point to chat/audit summaries.
- 9 PDF documents are fingerprinted with physical page counts.
- Internal formula IDs are cross-checked against the 490-row catalogue.
- Literal formula/prose excerpts are distinguished from summaries and historical paraphrases.

## Important evidence refinements
- PSEM-01 is backed by separate literal source statements: E=C/K, “Elegance is high when consistency is large and complexity is small,” and “C/K is actually a measure of in-elegance.” The conflict is source-local and remains unresolved.
- PSEM-02 preserves the Agent Ω self-state integral and the Ω process rate as two distinct page-2 formulas. The parameter record's formula ID/source locator mismatch remains unresolved.
- PSEM-04 now has direct source evidence for Θ, Ρ and Σ depth ratios, the Ω process R input, the resonance function R(Φ,Ω,Ω²), and the historical THE I external R. These are not treated as one interchangeable variable.
- PSEM-06 adds the Φ field definition as a source-side comparator to PRIME-Ω target-only values.
- Corrected the PSEM-04 Σ excerpt's missing closing parenthesis in the evidence index; the v0.3.48 source register itself is not rewritten.

## Provenance method
PDF SHA-256 fingerprints were calculated from uploaded PDF bytes. Physical page text was extracted individually with pdftotext -layout -f N -l N - and fingerprinted. CI validates page bounds, metadata fingerprints, source classifications and internal formula IDs. CI does not independently recompute PDF hashes because source PDFs are not committed to the repository.

## Limitations
- Chat snapshots are curated project files, not complete verbatim first/second chat transcripts.
- Repository compatibility audit is a secondary analysis artifact, not the original PRIME-Ω source.
- Hash and locator consistency does not prove that the interpretation of a source is correct.
- All semantic findings remain unresolved; UNKNOWN is not PASS.


## v0.3.50 integration correction
- Architect Ω evidence rows now reference the external formula ID `ARCHITECT_OMEGA.A_LIMIT` from the supplemental source corpus registry.
- The Substrate* `K=1, C=0` passage is classified as literal prose/state assertion, not a formula.
- The validator now cross-checks its source inventory against the canonical 14-document source manifest and validates external formula IDs against the supplemental corpus registry.
- The chat snapshot remains explicitly secondary/curated; the validator's UNKNOWN diagnostics remain intentional.
