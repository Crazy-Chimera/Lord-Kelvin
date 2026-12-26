# v0.3.64 — Candidate source-row identity audit

## Scope
Resolves every origin in the 11 duplicate-registry candidate pairs to its literal AST tuple in the declared source module and collection. It records source tuple line, layer key, local suffix, family, expression, page, section, namespace and note.

## ID construction
The registry constructs qualified IDs with the rule `equation_id=f"{row[0]}.{row[1]}"`. The audit verifies that every candidate formula ID equals the tuple's layer key plus local suffix and that each origin maps to exactly one tuple.

## What this establishes
- The 22 candidate IDs are generated from 22 distinct source tuple keys across the source-module collections.
- Every pair uses different local keys and different source modules, even where expression/source page are identical.
- The 3/5/3 v0.3.60 classification is retained.
- Source notes and metadata remain distinct and visible.

## What it does not establish
This is an implementation/provenance audit, not a proof of author intent, semantic equivalence or duplicate error. It does not choose a canonical ID or approve an alias. All pairs remain UNREVIEWED / canonical UNKNOWN / migration NOT_AUTHORIZED. The 490-row registry is unchanged.
