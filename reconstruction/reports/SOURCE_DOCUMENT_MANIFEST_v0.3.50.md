# v0.3.50 — Source document integrity manifest

## Inventory
The uploaded project corpus contains 14 PDFs across 685 physical pages:
- 11 primary layer PDFs, covering the 490-row equation registry.
- 2 external supplemental PDFs: Agent Ω and Architect Ω.
- 1 additional unmapped reference: Phi.pdf.

## Reproducible extraction snapshot
Each document records its SHA-256, page count, extracted character count, nonempty page count and extraction method. Text was extracted with Poppler 25.06.0 using `pdftotext -layout`.

## Important source distinction
`Phi.pdf` is not automatically equated with the eleven-layer Φ source PDF. It is catalogued as an unmapped additional reference pending provenance review.

## Validation
The validator checks unique document identity, hash syntax, page counts, extraction metadata, complete primary-layer document coverage, all 490 equation page locators and supplemental-corpus page locators.

## CI limitation
The PDF bytes are not stored in the repository. CI cannot independently recompute the recorded hashes; it validates manifest shape and all page references against the declared page counts. Hashes identify the uploaded source snapshots used in this session, not a byte-level verification performed by GitHub Actions.

## Non-goals
No source text, equation, source authority, profile mapping or empirical claim is modified or validated.


## v0.3.52 filename alias
The RHO source record uses a one-space filename spelling while the mounted PDF's canonical filename has two spaces. The manifest now stores the one-space spelling as an explicit source_filename_aliases entry. The canonical filename is unchanged; alias resolution is for source lookup only and does not change provenance or formula semantics.
