# PRIME-Ω 2.0 — PHASE P (PODSTATA): MATHEMATICAL FORMALIZATION
**Version:** 1.0  
**Date:** 2026-12-26  
**Status:** Source transcription + mathematical audit; implementation proposal separated below.

## 1. Scope and provenance
This document formalizes the three user-supplied source equations for Phase P: PRIME-Ω-1 (essence extraction), PRIME-Ω-2 (classification), and PRIME-Ω-19 (keyword extraction).
\[
P(Q)=(\operatorname{Ess}(Q),\operatorname{Type}(\operatorname{Ess}(Q)),\operatorname{Keywords}(Q)).
\]

## 2. SOURCE — equations as supplied
### PRIME-Ω-1: Essence extraction
\[
\operatorname{Ess}(Q)=\arg\min_{e\subseteq Q}\{C(e)\mid K(e)=K(Q)\}.
\]
Choose a lowest-complexity subset that preserves the question's consistency/meaning measure.

### PRIME-Ω-2: Essence classification
\[
\operatorname{Type}(\operatorname{Ess})\in
\{\texttt{VALUE},\texttt{PROOF},\texttt{MECHANISM},\texttt{FRAMEWORK},\texttt{TRANSCEND}\}.
\]
The classes distinguish value, proof, mechanism, framework, and beyond-frame/underdetermined intent.

### PRIME-Ω-19: Key-term extraction
\[
\operatorname{Keywords}(Q)=\{w\in Q\mid
w\text{ is a domain term or a key word}\}.
\]
The extracted terms identify domain and context.

## 3. Mathematical audit — unresolved definitions
1. **Question representation:** Is Q a token sequence, syntax tree, semantic graph, or proposition set? The subset notation loses ordering unless ordering is encoded.
2. **Complexity C:** Define its unit and scale (token count, description length, graph complexity, etc.).
3. **Consistency K:** Define whether K is a predicate, semantic-equivalence relation, or numerical score. K(e)=K(Q) is not testable until this is fixed.
4. **Argmin existence:** Define candidate space, tie handling, and behavior if no subset preserves K(Q). Multiple minimizers may exist.
5. **Classification:** Define precedence for mixed-intent questions, confidence, and abstention.
6. **Keywords:** Define tokenization, phrase extraction, synonym handling, ontology, negation, units, variables, and named entities.

## 4. PROPOSAL — executable contract
Represent a question as Q=(T,P,Ctx,D), where T is ordered tokens, P extracted propositions, Ctx contextual constraints, and D the detected domain. Let E(Q) be a candidate family of proposition-preserving subrepresentations and define a separately validated semantic-preservation test:
\[
\operatorname{SemEq}(e,Q)\in\{0,1\}.
\]
Then a possible executable form is:
\[
\operatorname{Ess}(Q)=\arg\min_{e\in\mathcal E(Q),\;\operatorname{SemEq}(e,Q)=1}C(e).
\]
This is a proposal, not a replacement of the source equation. Retain the original K-based expression in the source register until K is operationally defined.

## 5. Output schema proposal
- essence: text and structured representation;
- type: one of the five source classes;
- keywords: term, role, and domain;
- assumptions and unresolved ambiguities;
- nullable confidence until calibration is specified;
- provenance references.

## 6. Phase-P invariants
- Preserve answer-determining constraints, units, quantifiers, negations, and boundary conditions.
- Compression is not semantic preservation by itself.
- TRANSCEND means not uniquely answerable under the declared frame; it must not dismiss difficult but answerable questions.
- Mixed intent may require primary and secondary labels; record ambiguity.
- Keywords route domain interpretation; they do not prove that interpretation correct.

## 7. Handoff to R (Resonance)
The proposed handoff is X_P=(Ess(Q), Type(Ess(Q)), Keywords(Q), A_Q, U_Q), where A_Q is the explicit assumption set and U_Q unresolved ambiguity set. R receives this tuple while retaining access to original Q to detect compression errors.

## 8. Validation plan
Test semantic redundancy removal; preservation of units/ranges/qualifiers/negations/quantifiers; ambiguous and mixed-intent questions; domain and ordinary key words; unknown terms; and explicit failure when no valid essence candidate exists.

No implementation or benchmark result is claimed by this specification.
