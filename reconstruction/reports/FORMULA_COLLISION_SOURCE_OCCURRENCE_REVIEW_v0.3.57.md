# v0.3.57 — Source-occurrence collision detail

## Scope
Extends the v0.3.56 literal collision inventory with source family, namespace and source-section metadata for each member. It also distinguishes repeated literals on the same physical page from repeated literals across pages or documents.

## Occurrence patterns
- SAME_DOCUMENT_SAME_PAGE: multiple registry records point to the same source document and physical page.
- SAME_DOCUMENT_MULTI_PAGE: the same literal appears at distinct pages in one source document, often an in-body/appendix repeat.
- CROSS_DOCUMENT: identical normalized text appears in different PDFs.

## Initial inventory
The 24 groups / 49 records classify into:
- 10 SAME_DOCUMENT_SAME_PAGE
- 7 SAME_DOCUMENT_MULTI_PAGE
- 7 CROSS_DOCUMENT

The same-page groups include several Ρ/Rho records on physical p.22 and the ΦΩ² depth pair on p.19. These are high-priority candidates for checking whether multiple registry IDs describe one source occurrence or distinct repeated appearances. They are not automatically deleted or merged.

The multi-page groups include several body/Appendix B repetitions in Ψ and Θ. The cross-document groups include exact literal matches across ΦΩ²/Ρ, Φ/Ω, Φ/Ω², Γ/ΙΩΤΑ and the Agent Ω/Ω pair. Context and namespace remain distinct.

## Interpretation boundary
A same-page collision is not proof of a duplicate registry row: multiple formulas may appear on one page, and the registry may preserve distinct source sections. Source-section metadata is now exposed to support manual review. Every group remains UNREVIEWED, semantic equivalence UNKNOWN, and merge decision NO_MERGE.


## Executed CI evidence
- CI run #349 (`51924688811`) passed with 220 tests; collision review validator: 0 errors and 24 UNKNOWN groups.
- The source-occurrence classification regression tests confirmed 10 SAME_DOCUMENT_SAME_PAGE, 7 SAME_DOCUMENT_MULTI_PAGE and 7 CROSS_DOCUMENT groups.
- Fingerprint membership now retains source family, namespace and source_section for each record. This supports later review but does not decide whether same-page rows are registry duplication or repeated source occurrences.
