# v0.3.62 — Ρ Appendix B numbered/named source locator crosswalk

## Source-page observation
The uploaded Ρ source PDF, physical page 22, contains one numbered “Appendix B: Mathematical Summary” list. Ten duplicated registry pairs point to this same page and each normalized literal expression has one occurrence in the extracted page text.

The pairwise registry metadata uses two locator styles:
- `EXTENDED_ROWS`: numeric item labels such as `Appendix B / 11`.
- `RHO_SOURCE_ROWS`: named labels such as `Appendix B / DARK_ENERGY`.

## Crosswalk
| Item | Source heading | Numeric locator | Named locator | v0.3.60 class |
|---:|---|---|---|---|
| 5 | Relational Damping | Appendix B / 5 | Appendix B / DAMPING | Exact structural candidate |
| 7 | Relational Spectrum | Appendix B / 7 | Appendix B / SPECTRUM | Semantic-alias candidate |
| 8 | Fundamental Frequency | Appendix B / 8 | Appendix B / FREQUENCY | Semantic-alias candidate |
| 9 | Information-Relational | Appendix B / 9 | Appendix B / INFORMATION | Semantic-alias candidate |
| 10 | Consciousness | Appendix B / 10 | Appendix B / CONSCIOUSNESS | Exact structural candidate |
| 11 | Dark Energy | Appendix B / 11 | Appendix B / DARK_ENERGY | Semantic-alias candidate |
| 12 | Expansion | Appendix B / 12 | Appendix B / EXPANSION | Semantic-alias candidate |
| 13 | Bell Violation | Appendix B / 13 | Appendix B / BELL | Label/construct conflict candidate |
| 14 | Coherence Time | Appendix B / 14 | Appendix B / COHERENCE | Label/construct conflict candidate |
| 15 | Consciousness Effect | Appendix B / 15 | Appendix B / MEASUREMENT_EFFECT | Label/construct conflict candidate |

Nine named labels match the source heading topic. Item 15 is a topic-label variant: the PDF heading is “Consciousness Effect” while the registry locator says “MEASUREMENT_EFFECT”; the literal formula and page match, but the wording is not identical.

## Interpretation
This crosswalk shows that the numeric and named labels point to the same numbered Appendix B item and literal expression. It reduces the chance that the two source-section strings denote two different physical sections. It does not erase the remaining family/namespace differences, decide whether formula IDs should be aliases, or resolve intended catalogue cardinality.

The RHO source module still contradicts its own docstring by containing these ten Appendix B rows while stating such duplicates are excluded. All rows remain UNREVIEWED / UNKNOWN / NO_MERGE. The primary registry remains 490.


## Executed CI evidence
- CI run #471 (`51926722550`) passed on exact commit `fd8eb918996240b42af3042ae4eefe7018ccce91`: 269 tests and all configured validators succeeded.
- Crosswalk validator: 10 pairs / 20 registry records / 10 source-page occurrences; 9 TOPIC_LABEL_MATCH and 1 TOPIC_LABEL_VARIANT; 0 errors / 10 UNKNOWN semantic decisions.
- This confirms locator crosswalk consistency, not formula equivalence or canonical-ID intent.


### Exact-HEAD CI #486
- CI #486 (`51927028405`) passed on exact main commit `4fbf46aac97f24deaac145ab9b7a70e8783a037e`: 275 tests; crosswalk validator 0 errors / 10 UNKNOWN.
- Crosswalk remains 10 clusters / 20 registry records / 10 source-page occurrences; topic labels 9 match / 1 variant.
