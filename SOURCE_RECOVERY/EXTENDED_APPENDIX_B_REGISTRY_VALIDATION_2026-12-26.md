# Extended Appendix B registry validation — 2026-12-26

## Scope

Validation of the v0.3.15 supplemental transcription dataset and merged equation-registry source. The eight source PDFs and their Appendix B passages were inspected directly.

## Structural checks

| Check | Result |
|---|---:|
| Supplemental rows | 80 |
| Expected layers | 8/8 |
| Rows per layer | 10/10 |
| Expected item numbers per layer | 5 and 7–15 |
| Unique supplemental IDs | 80/80 |
| Malformed serialized rows | 0 |
| Unified registry records expected | 139 |
| Unit-test methods in updated test module | 11 |

Every supplemental row was inspected against a regular structural pattern comprising layer ID, suffix, family, literal expression, one-based PDF page, Appendix B item locator, namespace, and note. Each of the eight layers has precisely the ten newly transcribed item numbers. No duplicate supplemental equation IDs were detected.

## Source page checks

- ΦΩ²: items 5 and 7–10 on PDF p.54; items 11–15 on p.55.
- Γ: items 5 and 7–15 on PDF p.57.
- Π: items 5 and 7 on p.24; items 8–15 on p.25.
- Ψ: items 5 and 7–12 on p.25; items 13–15 on p.26.
- Θ: items 5 and 7–15 on p.39.
- Ρ: items 5 and 7–15 on p.22.
- Σ: items 5 and 7–15 on p.22.
- ΙΩΤΑ: items 5 and 7–15 on p.58.

## Limitations

- Structural checks were performed on the retrieved repository source text; a Python interpreter test run was not performed.
- No full repository test suite or CI run was performed.
- No equations were numerically evaluated or empirically validated.
- The registry covers the 15-item Appendix B sequences in the eight named later-layer PDFs, not every equation-like statement in all eleven PDFs.
- No THE I objective, API, or v0.3.7 compatibility behavior was changed.
