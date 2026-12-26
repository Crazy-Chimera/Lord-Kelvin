# v0.3.58 — Collision source-section and family topology

## Scope
Classifies the 24 exact-literal collision groups by source-section, appendix/non-appendix label, formula family and namespace metadata. This is a provenance taxonomy layer over v0.3.55–v0.3.57, not a semantic adjudication.

## Rules
- Section topology: no locator, same section, multiple sections in one document, or multiple documents.
- Appendix relation: source-section labels containing “Appendix” are marked as appendix; all other known labels are non-appendix. No claim is made that every non-appendix label is a body section.
- Family/namespace topology: no metadata, one complete value, one partial value, or multiple values.
- Each count is computed from the member metadata at runtime.

## Review boundary
Every group remains UNREVIEWED / UNKNOWN / NO_MERGE. Source section/family/namespace patterns do not prove duplicate error, formula identity, derivation, mathematical validity, dimensional consistency or empirical truth.
