# v0.3.51 — Parameter-to-source evidence binding crosswalk

## Purpose
Reconcile the 19 parameter-registry bindings from v0.3.37 with the 26 evidence records in v0.3.49. This exact-locator crosswalk checks source document, cited physical page and formula identifier independently. It does not adjudicate semantics.

## Results
- SOURCE_LOCATOR_FORMULA_ID_MISMATCH: 8
- EXACT_FORMULA_BINDING_PRESENT: 2
- NO_EXACT_SOURCE_EVIDENCE: 3
- SOURCE_LOCATED_FORMULA_UNBOUND: 6
- Parameter bindings reviewed: 19.
- Evidence records considered: 26.
- Formula identifiers are not silently aliased; source pages with no formula-level evidence remain unbound.

## Findings requiring review
- phi_theory / PHI_FIELD / phi_field — SOURCE_LOCATOR_FORMULA_ID_MISMATCH; registry formula PHI.FIELD_DEFINITION; evidence formula IDs: PHI.DEF; evidence rows: PSEM06-PHI-SOURCE-FIELD.
- phi_theory / PHI_COST / K — SOURCE_LOCATOR_FORMULA_ID_MISMATCH; registry formula PHI.ELEGANCE_COST; evidence formula IDs: PHI.ELEGANCE; evidence rows: PSEM01-PHI-EQUATION, PSEM01-PHI-ELEGANCE-PROSE, PSEM03-PHI-C, PSEM07-PHI-KC-DEFINITIONS.
- phi_theory / PHI_COST / C — SOURCE_LOCATOR_FORMULA_ID_MISMATCH; registry formula PHI.ELEGANCE_COST; evidence formula IDs: PHI.ELEGANCE; evidence rows: PSEM01-PHI-EQUATION, PSEM01-PHI-ELEGANCE-PROSE, PSEM03-PHI-C, PSEM07-PHI-KC-DEFINITIONS.
- phi_theory / PHI_ELEGANCE / E — SOURCE_LOCATOR_FORMULA_ID_MISMATCH; registry formula PHI.ELEGANCE_COST; evidence formula IDs: PHI.ELEGANCE; evidence rows: PSEM01-PHI-EQUATION, PSEM01-PHI-ELEGANCE-PROSE, PSEM03-PHI-C, PSEM07-PHI-KC-DEFINITIONS.
- agent_omega / AGENT_OMEGA_PROCESS / Omega_process — SOURCE_LOCATOR_FORMULA_ID_MISMATCH; registry formula AGENT_OMEGA.SELF_STATE_INTEGRAL; evidence formula IDs: OMEGA.RATE; evidence rows: PSEM02-OMEGA-RATE, PSEM04-OMEGA-R-INPUT.
- the_i / THE_I_OBJECTIVE / R_external — NO_EXACT_SOURCE_EVIDENCE; registry formula THE_I.J_I; evidence formula IDs: none; evidence rows: none.
- the_i / THE_I_OBJECTIVE / D — NO_EXACT_SOURCE_EVIDENCE; registry formula THE_I.J_I; evidence formula IDs: none; evidence rows: none.
- the_i / THE_I_OBJECTIVE / E_total — NO_EXACT_SOURCE_EVIDENCE; registry formula THE_I.J_I; evidence formula IDs: none; evidence rows: none.
- prime_omega / PRIME_OMEGA_TARGETS / phi_target — SOURCE_LOCATED_FORMULA_UNBOUND; registry formula PRIME_OMEGA.TARGET_SET; evidence formula IDs: none; evidence rows: PSEM05-PRIME-ETARGET, PSEM06-PRIME-TARGETS.
- prime_omega / PRIME_OMEGA_TARGETS / omega_target — SOURCE_LOCATED_FORMULA_UNBOUND; registry formula PRIME_OMEGA.TARGET_SET; evidence formula IDs: none; evidence rows: PSEM05-PRIME-ETARGET, PSEM06-PRIME-TARGETS.
- prime_omega / PRIME_OMEGA_TARGETS / R_target — SOURCE_LOCATED_FORMULA_UNBOUND; registry formula PRIME_OMEGA.TARGET_SET; evidence formula IDs: none; evidence rows: PSEM05-PRIME-ETARGET, PSEM06-PRIME-TARGETS.
- prime_omega / PRIME_OMEGA_TARGETS / E_target — SOURCE_LOCATED_FORMULA_UNBOUND; registry formula PRIME_OMEGA.TARGET_SET; evidence formula IDs: none; evidence rows: PSEM05-PRIME-ETARGET, PSEM06-PRIME-TARGETS.
- substrate_star / SUBSTRATE_STAR_STATE / K — SOURCE_LOCATED_FORMULA_UNBOUND; registry formula SUBSTRATE_STAR.E_C_OVER_K; evidence formula IDs: none; evidence rows: PSEM03-SUBSTRATE-C, PSEM07-SUBSTRATE-KC.
- substrate_star / SUBSTRATE_STAR_STATE / C — SOURCE_LOCATED_FORMULA_UNBOUND; registry formula SUBSTRATE_STAR.E_C_OVER_K; evidence formula IDs: none; evidence rows: PSEM03-SUBSTRATE-C, PSEM07-SUBSTRATE-KC.
- the_i_eleven_layer_stack / THETA_DEPTH / R_theta — SOURCE_LOCATOR_FORMULA_ID_MISMATCH; registry formula LAYER_DEPTH.LOG_RATIO; evidence formula IDs: THETA.R_DEPTH; evidence rows: PSEM04-THETA-DEPTH, PSEM08-THETA-A-FUNCTION.
- the_i_eleven_layer_stack / RHO_DEPTH / R_rho — SOURCE_LOCATOR_FORMULA_ID_MISMATCH; registry formula LAYER_DEPTH.LOG_RATIO; evidence formula IDs: RHO.R_DEPTH; evidence rows: PSEM04-RHO-DEPTH. The one-space source ID spelling resolves through an explicit manifest alias to the canonical two-space PDF filename.
- the_i_eleven_layer_stack / SIGMA_DEPTH / R_sigma — SOURCE_LOCATOR_FORMULA_ID_MISMATCH; registry formula LAYER_DEPTH.LOG_RATIO; evidence formula IDs: SIGMA.R_DEPTH; evidence rows: PSEM04-SIGMA-DEPTH.

## Key observation
The Agent Ω Omega_process parameter row points to the Ω process PDF page 2 but carries AGENT_OMEGA.SELF_STATE_INTEGRAL. Evidence on that page identifies OMEGA.RATE. This is a concrete source-locator/formula-ID mismatch in the parameter registry. The crosswalk does not rewrite it automatically.

The Φ and depth-layer bindings also contain identifiers that differ from identifiers in the evidence index. Such differences may reflect aliases or taxonomy choices, but no equivalence is assumed. The Ρ depth binding's source filename spelling has been reconciled through an explicit manifest alias. Its formula ID remains generic LAYER_DEPTH.LOG_RATIO while the source evidence identifies RHO.R_DEPTH; that formula-ID mismatch remains unresolved.

## Limitations
- Chat snapshots are curated and do not provide complete line-level source locators for the historical THE I objective.
- PRIME target records are supported by an audit summary rather than recovered original PRIME source text.
- Exact document/page/formula matching is a traceability check only. It does not prove dimensional, mathematical or empirical validity.
- No parameter value, equation, objective or runtime behavior was changed.


## v0.3.52 source filename alias reconciliation
The parameter registry's RHO source_id uses a one-space spelling after the hyphen, while the uploaded PDF's canonical filename contains two spaces. The source manifest now records the one-space form as an explicit alias without rewriting the canonical filename or the original parameter record. The crosswalk resolves the source document and physical page through this alias; it still classifies the formula identifier as a mismatch, not an exact binding.

The crosswalk validator now checks evidence IDs and formula-ID sets against the 26-record finding evidence index, resolves canonical filenames and explicit aliases through the 14-document manifest, and validates page ranges and source-document consistency.
