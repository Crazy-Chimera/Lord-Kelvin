# v0.3.45 — Parameter provenance and formula-binding audit

## Scope
Audits the 19 existing parameter-registry records against the 490-row literal equation registry. It records exact formula-ID binding status, source authority and locator quality, value class, literal glyph presence, declared dependency references, contract completeness and conversion approval.

## Key result
The audit intentionally uses exact formula IDs and no fuzzy matching. At the time of this audit, all 19 parameter formula IDs are unresolved against the equation registry. This does not mean the underlying source formulas do not exist: several records refer to other source corpora (Agent Ω, THE I historical chat, PRIME-Ω, Architect Ω, Substrate*) or use IDs that differ from the equation-registry IDs. It means the current cross-registry binding is not machine-verifiable by exact key.

## Evidence distinctions
- Primary-PDF page locators, repository-artifact locators and chat-snapshot locators are kept as separate authority classes.
- Locator quality is a syntactic classification, not independent source verification.
- TARGET values remain design targets; SOURCE_VALUE entries remain profile-local source values; UNKNOWN remains unresolved.
- Repeated glyphs such as Φ, Ω, R, E, C and K do not establish parameter identity or conversion compatibility.
- Declared derivation dependencies are preserved as declarations, not certified derivations.

## Contract gaps
Units, domain, codomain, normalization and calibration are evaluated field-by-field. Missing values remain UNKNOWN. Missing/zero/negative/non-finite policies are retained verbatim and not normalized into a common policy.

## Validation boundary
The validator checks registry coverage, exact binding status vocabulary, no false glyph semantics, no unauthorized conversion approval and dependency reference integrity. It does not validate equations mathematically, resolve source semantics, calculate units or approve profile conversion.

## Next action
Create explicit, reviewed cross-corpus formula aliases with source locators and version identity, without overwriting original formula IDs. Then independently verify aliases against source documents and historical chat snapshots.
