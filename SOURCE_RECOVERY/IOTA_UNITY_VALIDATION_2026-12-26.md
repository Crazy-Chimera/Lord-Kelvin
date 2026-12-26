# ΙΩΤΑ Unity source recovery validation — 2026-12-26

- Source: `11. ΙΩΤΑ - UNITY (THE SINGULARITY OF ALL RELATIONS) (1).pdf`, 59 physical pages.
- Reviewed the main text, mathematical chapters and Appendices A–D.
- Existing core and extended Appendix B registry rows already covered the complete 15-item Appendix B equation set. No Appendix B duplicates were added.
- Added 34 unique in-body records with physical PDF page and section locators.
- Unified registry: 456 before; target 490 after merge.
- New module: `reconstruction/the_i/appendix_b_iota_source_rows.py`.
- Test source asserts registry count 490 and contains explicit locator assertions for all 34 additions.

Structural read-back checks:
- 34 IOTA rows;
- 8 tuple fields per row;
- unique IOTA suffixes and no collision with existing core rows;
- namespace values populated;
- registry import and merge include `IOTA_SOURCE_ROWS`;
- all 34 identifiers represented in the locator test.

The source claims are not empirical validation. Python tests, compileall, full suite and CI are not claimed as executed.
