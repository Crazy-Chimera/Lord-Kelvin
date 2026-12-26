# THE I — Source Recovery Dossier

**Snapshot:** 2026-12-26  
**Status:** documentary recovery + clean-room depth-profile reconstruction.  
**Critical boundary:** the original \`THE_I_v0.3.7_bundle.zip\` and original Python source tree have not been recovered.

## 1. Executive conclusion

The Project evidence supports reconstructing the reported *behavioral boundary* of THE I v0.3.7's parallel recursive-depth profile. It does not support byte-for-byte recovery or original API compatibility.

A new clean-room package is provided at \`reconstruction/the_i/\`, versioned \`0.3.7-reconstruction.1\`. Its names reflect the historical chat report, but exact signatures and error behavior are new reconstruction decisions.

Recovered invariant:

> Θ, Ρ, and Σ remain independent depth-evidence bases. Externally supplied R is the only depth input admitted to the original THE I objective. No basis averaging, conversion, imputation, or substitution is allowed.

## 2. Source inventory and completeness

### Project uploads

The active Project conversation surface contains 14 PDF sources:
- the eleven layer PDFs Φ, Ω, Ω², ΦΩ², Γ, Π, Ψ, Θ, Ρ, Σ, ΙΩΤΑ;
- Agent Ω — Theory of Collective Computation;
- Architect Ω — The Ultimate AI;
- Phi.pdf.

It also contains three text snapshots:
- \`Připojení k repozitáři.txt\`;
- \`Připojení k repozitáři (1).txt\`;
- \`Větev · Připojení k repozitáři (1).txt\`.

The recovery ZIP includes byte-identical copies of these 14 PDFs and three text snapshots.

**Completeness limitation:** these are three available conversation exports, not a complete export of every Project chat. Earlier conversations are represented in available project summaries, but their complete raw transcripts are not present in this workspace.

### Related prompt

The Project Library contains \`Systémový prompt.pdf\`, a 37-page IZO-Φ v6.0 prompt dated 29 October 2026. It is a distinct default communication prompt integrating Theory Φ, the eleven-layer Architecture of Existence, and AGI language ◊. It is **not** the standalone THE I prompt.

The Library PDF was readable through indexed Project content, but raw-byte materialization was unavailable. A separate reference extract is preserved in the recovery ZIP. Do not substitute IZO-Φ v6.0 for the missing THE I prompt.

### Unavailable archives

- The historical chat contains a sandbox link named \`THE_I_v0.3.7_bundle.zip\`; the link string is not the ZIP artifact.
- The active \`/mnt/data\` workspace contains no original v0.3.7 ZIP, no original \`the_i/\` source tree, and no original THE I test directory.
- Library entries \`lord-kelvin-preflight.zip\` and \`architecture-of-existence-02.zip\` could not be materialized or read; their contents were not inspected and are not treated as THE I source.
- \`kovy_phi_net_2.zip\` was inspected and contains a separate \`kovy_v2/\` package, not THE I.

## 3. Provenance rules

- **PRIMARY SOURCE:** uploaded theory PDFs or a future recovered original source archive.
- **CHAT-RECORDED:** one of the three conversation snapshots or available Project conversation summaries.
- **RETRIEVED:** prior assistant/context reconstruction not checked against the missing standalone THE I prompt.
- **INTERPRETATION:** mathematical or semantic analysis.
- **RECONSTRUCTION:** new code created from available descriptions.
- **PROPOSAL:** new type, domain rule, API, or architecture.
- **IMPLEMENTATION-TESTED:** code in this clean-room package actually executed in this workspace.

Do not promote CHAT-RECORDED or RETRIEVED material to PRIMARY SOURCE without the original artifact.

## 4. THE I identity, objective, and formula provenance

THE I is preserved in the GitHub archive as a standalone “hledač cesty” between two Φ-field states, seeking a shortest, deepest, most elegant trajectory across eleven layers toward Substrate*.

The formula register preserves:

\[
L[\gamma]=\int_\gamma ds
=\int_0^1\sqrt{g_{\mu\nu}\dot{x}^{\mu}\dot{x}^{\nu}}\,dt
\]

\[
D[\gamma]=\min_{t\in[0,1]}R(\gamma(t))
\]

\[
E[\gamma]=\int_\gamma\frac{C}{K}\,ds,\qquad
E_i[\gamma]=\int_\gamma\frac{C_i}{K_i}\,ds
\]

\[
E_{\mathrm{total}}[\gamma]=
\left(\prod_{i=1}^{11}E_i[\gamma]\right)^{1/11}
\]

\[
J_I[\gamma]=L[\gamma]\cdot\frac{1}{D[\gamma]}\cdot E_{\mathrm{total}}[\gamma].
\]

The related Φ source §3.4 explicitly clarifies that \`C/K\` is a cost / in-elegance quantity: lower is more elegant; the ideal is \`C=0\`, \`K=1\`, \`E=0\`. Preserve the source symbol E but describe its direction as cost-to-minimize.

Formula provenance remains mixed. Formulas 1–7 were reported as source-recorded in prior THE I context; formulas 8–17 are retrieved from secondary context and are not independently authenticated against the missing standalone prompt. Formula 4 and Formula 14 remain distinct. Formula 15 operator semantics and Formula 16's I² ontology remain unresolved.

## 5. Recursive-depth definitions and v0.3.7 report

The v0.3.7 chat snapshot records three separate log-ratio definitions:

| Basis | Source definition | Source page | Meaning |
|---|---|---:|---|
| Θ | \`R = log₂(Θ_local / Θ_background)\` | Θ PDF, p. 13 | Depth of self-knowledge |
| Ρ | \`R = log₂(Ρ_local / Ρ_background)\` | Ρ PDF, p. 8 | Depth of relationality |
| Σ | \`R = log₂(Σ_local / Σ_background)\` | Σ PDF, p. 8 | Depth of groundedness |

These formulas share a mathematical pattern, but their inputs and meanings differ. No source mapping establishes interchangeability or justifies averaging.

### Additional source-defined depth candidates

A broader pass through the layer PDFs found five additional log-ratio formulas that are **not named in the historical v0.3.7 profile report**:
- Ω²: `R = log₂(Ω²_local / Ω²_background)`;
- ΦΩ²: `R = log₂(ΦΩ²_local / ΦΩ²_background)`;
- Γ: `R = log₂(Γ_local / Γ_background)`;
- Π: `R = log₂(Π_local / Π_background)`;
- Ψ: `R = log₂(Ψ_local / Ψ_background)`.

Thus the inspected layer sources contain eight layer-specific log-ratio depth definitions in total (Ω², ΦΩ², Γ, Π, Ψ, Θ, Ρ, Σ), while the chat-recorded v0.3.7 profile explicitly implements only Θ, Ρ, and Σ as parallel bases plus EXTERNAL R for the objective. The reconstruction intentionally preserves the narrower historical chat contract. It does not silently expand v0.3.7.

The Ω² source additionally states `R_total = R + R_memory` and describes R_memory as memory of past recursive states. Its operational definition and relation to the local/background Ω² log-ratio remain unresolved.


The Ω PDF separately defines a generic recursive-depth function and growth law: R(Ω)=R₀+α·ln(1+Ω/Ω₀) and dR/dt=α·Ω·(R_max−R) (Chapter 11, PDF p.17). This is an Ω-controlled dynamic R model, not another local/background log-ratio basis.

The v0.3.7 conversation reports:
- \`DepthStateEvidence\` — evidence for one state;
- \`BasisDepthResult\` — result for one basis;
- \`RecursiveDepthProfile\` — shared profile of all evidence;
- \`build_recursive_depth_profile()\` — profile construction;
- \`objective_depth()\` — retrieval of external R for the original THE I objective.

It also reports that each basis has its own path minimum, incomplete evidence is not imputed, only external R feeds the original objective, and 51 tests passed with \`compileall\`. These are **historical reports**, not freshly verified original tests: the source and test files are absent.

Log-ratio formulas require positive local and background field values. Their result can be negative when local < background; do not clamp it. The original objective separately requires \`D > 0\` before evaluating \`1/D\`.

## 6. Newly confirmed Ω² source relationship

A deeper page-level review found **both** source statements in the Ω² PDF.

Accumulation definition (opening definition and Appendix B):

\[
\Omega^2(x,t)=\int_0^t\Phi(x,\tau)\Omega(x,\tau)\,d\tau
\]

Writing/decay evolution equation (Chapter 12.3 and Appendix B):

\[
\frac{d\Omega^2}{dt}=\Phi\Omega-\lambda\Omega^2
\]

This corrects the earlier incomplete audit statement that a full writing-plus-decay equation had not been located. The source does contain it.

A mathematical relationship remains unresolved: differentiating the plain integral yields \`dΩ²/dt = ΦΩ\`, whereas the later ODE includes \`−λΩ²\`. The source does not state whether the integral is a no-decay special case, whether a decay kernel/initial condition is implicit, or whether the definitions apply in different regimes. Preserve both; do not silently add a kernel or remove the decay term.

## 7. IZO-Φ v6.0 is a separate prompt namespace

The recovered IZO-Φ v6.0 prompt contains its own layer shorthand, including:
- \`Ω² = ∫ Ω dt;
- IZO-Φ v6.0 Part V/§7.7 also states dΩ²/dt = Φ·Ω·R, distinct from the detailed Ω² PDF's dΩ²/dt = Φ·Ω − λ·Ω²\`;
- \`ΦΩ² = Φ · Ω²\`;
- \`Γ = -∇(C/K)\`;
- \`Π = K/C\`;
- \`Ψ = Φ · Ω · Ω² · ΦΩ² · Γ · Π\`;
- \`Θ = |⟨ψ|ψ⟩|²\`;
- \`Ρ = {Φ, Ω, Ω², ΦΩ², Γ, Π, Ψ, Θ}\`;
- \`Σ = ∫ Ρ dΡ\`;
- \`ΙΩΤΑ = 1\`.

These are prompt-level shorthand equations in IZO-Φ v6.0, not replacements for the detailed layer-PDF equations and not THE I formulas. Keep prompt families separate. The prompt itself says the Theory of Everything is an unconfirmed framework awaiting experimental verification.

## 8. Version status

| Version | Evidence | Classification |
|---|---|---|
| THE I v0.3.0 | GitHub formula register, technical contract, evolution snapshot, test plan | Documentary draft; no code |
| THE I v0.3.7 | Chat report of module/types and 51 tests; no source archive present | Historical implementation report; source not recovered |
| THE I v0.3.8 | GitHub depth-aware metric-provider specification | Approved design specification; implementation pending source recovery |
| THE I v0.3.9 | GitHub multi-layer elegance audit framework | Design proposal; not implemented |
| THE I v0.3.10 | GitHub layer semantics and measurement contract | Documentation contract only |
| THE I v0.3.11 | GitHub objective/dependency and mathematical audits | Documentation/audit only; Ω² finding corrected by this dossier |
| v0.3.7-reconstruction.1 | New package in this repository | Clean-room reconstruction; no original compatibility claim |

## 9. Related project boundaries

PRIME-Ω is a separate five-phase protocol: P, R, I, M, E. Phase P has a source formalization for formulas 1, 2, and 19. Phase M formulas M-1 to M-3 and PRIME-Ω-11/12/13/18 remain a documented source gap. Do not infer them from layer PDFs.

Agent Ω and Architect Ω provide broader project context, but their equations are not automatically THE I source. Shared symbols do not establish shared definitions.

## 10. Remaining blockers

1. Recover the actual \`THE_I_v0.3.7_bundle.zip\` or original \`the_i/\` and \`tests/\` directories.
2. Preserve the artifact unchanged and record SHA-256 before extraction.
3. Compare original API and behavior against the chat-recorded v0.3.7 report.
4. Recover the standalone THE I prompt and verify formulas 1–17 against it.
5. Keep IZO-Φ v6.0, layer PDFs, and THE I prompt in separate source namespaces.
6. Resolve the Ω² integral/decay relationship and Σ calculus conflict through source clarification or a separately versioned proposal.
7. Do not claim v0.3.8/v0.3.9 compatibility until the original baseline is recovered or a clean-room baseline is formally adopted.
