# v0.3.51 — Cross-corpus formula concordance audit

## Scope
Compares four formula records in the supplemental Agent Ω / Architect Ω corpora with the 490-row eleven-layer registry using exact normalized literal-expression matching. Whitespace is removed; all mathematical glyphs, operators and expression order are preserved. No fuzzy matching is used.

## Result
- Primary eleven-layer formula records: 490.
- Supplemental formula records compared: 4.
- Exact literal match pairs: 1.
- Supplemental formulas without an exact literal match in the primary registry: 3.
- State assertions excluded from formula comparison: 1.
- Every cross-corpus semantic identity remains UNKNOWN.

## Exact match
The Agent Ω PDF p.2 process-rate formula:
Ω = (1/Φ)·dΦ/dt · (1/R)·dR/dt

is an exact literal match to the Ω-layer PDF p.2 record OMEGA.RATE. The supplemental registry retains its own source ID AGENT_OMEGA.OMEGA_PROCESS_RATE, its own corpus and namespace, and a candidate-only relation to OMEGA.RATE. The literal match does not establish that the two records have the same authorship, semantic role, mathematical type, units, calibration or intended ownership.

## Important implication for PSEM-02
The Agent Ω PDF p.2 contains both:
1. the self-state integral C_self(t)=C_self(0)+∫₀ᵗF(C_self(τ),Ω(τ))dτ; and
2. the Ω process-rate formula above.

The profile parameter agent_omega:AGENT_OMEGA_PROCESS:Omega_process still carries the original formula ID AGENT_OMEGA.SELF_STATE_INTEGRAL, while its parameter source locator points to the Ω-layer PDF's process-rate formula. Since the same process-rate formula also appears in the Agent Ω PDF, there are at least two plausible source records for the intended Ω parameter. The audit does not choose between them and does not rewrite the parameter registry. PSEM-02 remains unresolved; its precise problem is formula-ID/parameter-role binding ambiguity, not absence of the Ω rate formula from the Agent Ω document.

## Non-matches
The Agent Ω self-state integral and two Architect Ω formulas have no exact literal match in the current 490-row layer registry. This is strictly a literal-concordance result; it does not mean they have no conceptual or mathematical relationship.

## State assertion boundary
Γ PDF p.56's Substrate* glossary statement remains a state assertion, not a formula record. It is not included in the formula-match denominator and is not promoted into the 490-row registry.

## Validation boundary
The validator recomputes exact matches from current registry contents, checks declared candidate relations, source manifest locators, corpus separation and strict UNKNOWN semantic identity. It does not validate mathematical correctness, source intent, empirical truth or unit compatibility.
