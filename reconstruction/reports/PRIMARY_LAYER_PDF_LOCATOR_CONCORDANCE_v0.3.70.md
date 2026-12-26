# v0.3.70 — Primary-layer PDF locator concordance

## Scope
A focused primary-source concordance check for the eleven canonical theory layers. The audit checks 31 declared physical-page groups covering:
- Φ field definition and E=C/K;
- Ω process relation and R(Ω) expression;
- Ω² depth, general memory ODE and life-specific law;
- ΦΩ² depth, resonance-memory law and life variant;
- Γ depth, convergence-memory law and life variant;
- Π depth, meaning-memory law and life variant;
- Ψ depth, expression-memory law and life variant;
- Θ depth, autognosis-memory law and life variant;
- Ρ depth, relational-memory law and life variant;
- Σ depth, essence-memory law and life variant;
- ΙΩΤΑ depth, unity-memory law and life variant.

## Method
For each check, `pdftotext -f N -l N -layout` extracts the declared physical page. Whitespace is collapsed and common typographic minus/dash/multiplication separators are normalized. Required literal tokens are then checked for presence. No equation is rearranged or mathematically normalized.

## Observed result
**31/31 locator groups contained all required tokens across 11/11 primary layer PDFs.**
- Missing required tokens: 0
- Missing source PDFs: 0
- Locator groups with incomplete token presence: 0

This is a token-presence check, not an exact-string or full mathematical transcription proof. In particular, it does not prove complete operator ordering, superscript/subscript fidelity in every case, or that a formula is mathematically valid. It also does not reconcile all 490 registry rows. That larger 490-row concordance remains open.

## Layer/profile interpretation checks
The primary layer order and names are consistent with the supplied eleven PDFs and the source locator catalog:
Φ → Ω → Ω² → ΦΩ² → Γ → Π → Ψ → Θ → Ρ → Σ → ΙΩΤΑ.

The ninth PDF filename and its printed cover use Latin `P` (“P THEORY”), while the registry and conceptual layer identity use Greek `Ρ` (Rho). They are not the PRIME-Ω phase P. This is a glyph/label distinction, not a twelfth layer.

The additional `Phi.pdf` is a 90-page, 2024 Φ Theory reference document. The canonical eleven-layer Φ source is the 56-page 2026 `1. Φ – STRUCTURE...` PDF. The source-document manifest correctly classifies `Phi.pdf` as `UNMAPPED_ADDITIONAL_REFERENCE`, not as a twelfth layer. The profile manifest's Φ source-authority list should make this primary/reference distinction explicit.

## Reproducibility and CI boundary
- Implementation: `reconstruction/the_i/primary_layer_pdf_locator_concordance.py`
- Tests: `reconstruction/tests/test_primary_layer_pdf_locator_concordance.py`
- Tests are included in standard unittest discovery.
- The PDF files are session uploads, not repository assets. CI can test the verifier with synthetic fixtures but cannot repeat the 31 live-PDF checks from a repository checkout.

## What this does not establish
No claim of mathematical, physical or empirical validity is made. The test only supports that selected expected tokens occur on the catalogued pages of the currently mounted PDF snapshots.
