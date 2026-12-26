# v0.3.61 — Duplicate registry review-readiness matrix

## Candidate population
- 11 source-page clusters.
- 22 registry formula IDs.
- 11 extracted source-page literal occurrences.
- Primary registry remains 490 records.

## Pairwise metadata evidence
- Formula family matches: 5 of 11.
- Namespace matches: 6 of 11.
- Source-section matches: 1 of 11.
- Review signals: 10 RHO Appendix B duplicate-ingestion candidates with a source-module docstring conflict; 1 ΦΩ² identical-metadata duplicate-ingestion candidate.
- Deduplication classes: 3 exact structural candidates, 5 semantic-alias candidates, 3 label/construct conflicts.

## Interpretation
The ten RHO pairs enter the primary registry through EXTENDED_ROWS and RHO_SOURCE_ROWS. Their source-section labels differ (numeric Appendix B item vs named formula label), and the RHO module docstring says Appendix B duplicates are intentionally excluded despite those rows being present. This is a verified implementation/documentation conflict, not a decision about which ID to retain.

The ΦΩ² depth pair has matching formula family, namespace and source-section label (§5.1.3), with one extracted page occurrence and two source-module inputs. This is the strongest metadata-level duplicate candidate.

## Decision state
All 11 pairs remain HUMAN_REVIEW_REQUIRED / UNREVIEWED / UNKNOWN / NO_MERGE. The matrix exposes the evidence needed for a future decision but does not choose canonical IDs or alter the registry.

## Executed CI
CI #431 (51926024361) passed with 258 tests. The review-readiness validator reported 0 errors and 11 UNKNOWN decisions.


Latest exact-HEAD verification: CI #441 (51926193663) passed on commit 217660d33a2d96bbf97d2713926f8de9dc43b93a with 258 tests; every configured workflow step succeeded. The review-readiness validator remains 0 errors / 11 UNKNOWN decisions.
