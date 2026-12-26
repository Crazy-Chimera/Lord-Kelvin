# Constraint-to-Domain Applicability Graph — v0.3.87

## Purpose
This audit links explicit inequality-like source formula records to source formula records containing lexical operator-domain obligations. It is a source-literal review queue, not a mathematical constraint solver.

## Scope and method
- Input: all 490 canonical records in \`reconstruction/the_i/equation_registry.py\`.
- Constraint candidates: literal \`≥\`, \`≤\`, \`>\`, \`<\`, or \`≠\` occurrences.
- Operator-obligation candidates: lexical occurrences classified by the v0.3.86 audit as logarithm, division, root, integral, derivative, partial derivative, or power.
- Candidate relationships are limited to: \`EXPLICIT_SAME_FORMULA_CONSTRAINT\`, \`SAME_NAMESPACE_SYMBOL_OVERLAP_CANDIDATE\`, and \`SAME_LAYER_SYMBOL_OVERLAP_CANDIDATE\`.
- Cross-layer and cross-namespace matches based only on a shared glyph are excluded.
- Each edge preserves both formula IDs, literal expressions, source document, physical PDF page, section, and shared lexical symbol candidates.

## Interpretation boundaries
A same-formula inequality is evidence that the same literal contains both syntactic forms; it is not proof that the inequality supplies a valid domain condition. Same-layer or same-namespace symbol overlap is a review candidate only. No relation is asserted as mathematically applicable, satisfiable, or satisfied.

The registry's lack of a candidate is reported as \`NO_EVIDENCE_IN_490_ROW_REGISTRY\`; it does not establish absence elsewhere in the PDFs or in the conversation history. The 490-row registry is not a complete transcription of all mathematical statements in the eleven PDFs.

## Namespace and source preservation
- Layer-local depth \(R\), THE I external \(R\), and PRIME target \(R\) remain distinct.
- Agent Ω process \(Ω\) and layer \(Ω\) are not conflated.
- The \(Σ\) summation glyph in Ρ evolution is not equated with the Σ essence layer.
- The Σ definition/evolution tension and Ω² integral/ODE distinction are untouched.
- ΙΩΤΑ remains the ten-input unifying meta-aspect, not an eleventh peer input.

## Validation
The module validator checks source literal/provenance fidelity, edge scope, edge endpoints, status vocabulary, and zero resolved applicability claims. Synthetic tests include mutations that attempt to promote domain applicability and cross-scope matches.

## Status
Source-literal candidate graph only. Mathematical binding count: 0. Domain applicability resolutions: 0. Satisfiability and domain satisfaction: NOT_ASSESSED.


## Measured registry projection
Exact CI execution on the recorded v0.3.87 source snapshot produced:
- 490 source formula records;
- 29 inequality-like constraint formula records;
- 317 operator-obligation formula records;
- 362 candidate edges: 12 same-formula, 318 same-layer overlap, and 32 same-namespace overlap;
- 0 resolved applicability claims and 0 resolved mathematical bindings.

These are lexical inventory counts, not counts of valid mathematical constraints or satisfied domains.
