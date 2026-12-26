# v0.3.42 — Cross-layer formula consistency matrix

## Scope
This matrix projects all 490 source registry formula records into a per-formula audit row. Each row retains layer, family, namespace, source PDF/page/section, literal expression, shallow syntactic observations, incoming/outgoing candidate relation summaries, and an explicit unresolved mathematical contract.

## What the matrix can say
- Which source formula record is being inspected and where it is located.
- Which literal symbols, function-call shapes, derivative notation and integral signs appear in its transcription.
- Which unresolved candidate graph edges point to or from the record.
- Which contract fields still lack source-backed definitions.

## What it cannot say
The matrix does not decide whether equations are mathematically consistent, dimensionally valid, equivalent, causally connected, derivable, or compatible across profiles. Input/output types, units, domains, codomains and operator contracts remain UNKNOWN; consistency and profile compatibility remain NOT_ASSESSED.

## Preserved boundaries
- Ω² integral definition, general memory ODE and life-specific law remain separate.
- Distinct evolution functions and multipliers across Ω², ΦΩ², Γ, Π, Ψ, Θ, Ρ, Σ and ΙΩΤΑ are not normalized into one law.
- The Σ source-note tension remains uncorrected.
- R/C/S/A/Α/Ω/Σ remain namespace-sensitive overloaded glyphs.
- THE I external pathwise R remains distinct from layer-local R.
- Θ/Ρ/Σ depth bases remain independent.

## Validation
The matrix validator checks exact coverage of the source equation registry, unique formula IDs, source-locator presence, explicit UNKNOWN/NOT_ASSESSED contract fields and dependency graph validity. Tests reject missing rows and invented unit resolution. CI result must be checked on the exact latest commit.

## No changes to theory
No source equation, formula transcription, objective, runtime behavior, source PDF or empirical claim is modified or validated.


## Executable result (latest verified snapshot)
CI run #82 (`51920766991`) passed on commit `35319f4280b36bf09eff8aba7e513f1cea22166e`: 113 tests passed; matrix validator returned 490 rows, 0 errors and 490 UNKNOWN mathematical contracts. The matrix's graph dependency contained 1,704 unresolved candidate edges. No mathematical or empirical validity is inferred.
