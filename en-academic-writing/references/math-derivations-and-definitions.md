# Mathematical Derivations, Definitions & Setup Guide (Main Text & Appendix)

Applies identically to **body derivations and appendices**. First classify the exact sub-mode:

- **Sub-mode A — Definition & Setup Mode:** core definitions, essential properties, assumptions, and nondimensionalization.
- **Sub-mode B — Theorem–Proof Mode:** formal statements, verifiable proofs, brief problem interpretation, and boundary conditions.
- **Sub-mode C — Numerical Scheme & Analysis Mode:** discretization, stability/convergence prerequisites, and regularity limits.

---

## 1. Axiomatic Dependency Order (Strict DAG — Zero Circularity)

Every object, symbol, and cited identity must form a **directed acyclic graph (DAG)**:

1. **Canonical order:** `Core definitions (+ key properties) → Assumptions (citing only defined objects) → Lemmas → Theorems/Propositions → Remarks/Corollaries`.
2. **No forward references or circular definitions:**
   - Never justify an assumption or definition using a formula proved *later* (e.g., *"by (2.10) below, it follows..."*). Cite the original source directly or extract a preliminary lemma.
   - Never define A in terms of B while B's assumptions invoke A.
3. **Axiomatic & dimensional verification:**
   - **Probability / stochastic processes:** verify filtration completeness & right-continuity (usual conditions), adaptedness, invariance of independence under measure change, integrability / Novikov conditions (matched to the right filtration), existence of densities, and exact moment finiteness criteria.
   - **Analysis / PDE:** verify function spaces, $AC([0,T])$, $L^1_{\mathrm{loc}}$, Fubini–Tonelli / dominated convergence hypotheses, and exact sense of equality (pointwise, a.e., weak, or distributional).
   - **Dimensional homogeneity:** state the unit/dimension of every parameter and any fixed scaling constant (e.g., $\delta=1$), and verify limiting cases ($\alpha\to1$, $\lambda\to0$).

---

## 2. Sub-mode A: Standard Definition Format (Body + Properties + Brief Role)

Keep three distinct layers separated:

1. **Definition environment (minimal necessary & sufficient statement):** parameter domain, space, defining formula, and standard name. Keep literature essays, economic narratives, and cross-chapter teasers *outside* `\begin{definition}`.
2. **Essential properties (immediately after the definition — mandatory):** state concisely the properties **actually reused later** (existence, sample-path continuity/strict monotonicity, convexity/concavity/smoothness, Laplace exponent analyticity, moment finiteness vs. divergence, degenerate limits, presence/absence of independent increments or Markov property, density existence). **Cite standard proofs from the literature** instead of reproducing textbook calculus.
3. **Brief modeling role (1–2 crisp sentences, optional):** connect the property directly to the core problem (e.g., flat segments encode trading halts; loss of independent increments induces time nonlocality).

---

## 3. Proportional Compression in Derivations (Do Not Copy Textbooks)

| Derivation Type | Treatment | Examples |
| :--- | :--- | :--- |
| **Original modification, new term, or repeatedly reused structure** | **Write out in full** (verifiable step by step) | Dividend-adjusted probability boundary, closed-form operator discrepancy, Sonine-kernel identity reused in weak-solution theory |
| **Error-prone or hypothesis-critical interchange** | **Concise explicit bound** (name theorem + dominating function) | Interchanging differential operator with integral, nonsmooth-kink time differentiability, boundary limits |
| **Standard textbook identity established in cited sources** | **Compress to 1 sentence + exact `\cite{}`** | Frullani/Gamma integrals, density Laplace transform of inverse subordinators, zero-initial RL=Caputo equality, classical BS bounds |

---

## 4. Symbol Flow, Rigor & Zero-AI-Cliché Gate

- **One symbol, one meaning, defined before use.** Avoid redundant subscripts; distinguish coordinate changes cleanly ($z$ vs. $x=\log z$; physical $t$ vs. dimensionless $\tau$).
- **Punctuate displayed equations** as grammatical parts of sentences (comma or period).
- **Ban lazy hand-waving fillers:** replace *"obviously"*, *"clearly"*, *"it is easy to see"*, *"trivially"* with the exact theorem, inequality, or reference (*"by dominated convergence"*, *"by Markov's inequality"*, *"see [25]"*).
- **Ban non-mathematical buzzwords in derivations:** replace *"parameter coupling"*, *"operator caliber"*, *"achieves strict alignment"*, *"closed-loop verification"* with *joint dependence / non-separability*, *operator normalization / convention*, *establishes exact equivalence / conversion*.
- **Interpretation + boundary after major results:** follow key theorems/propositions with 1–3 exact sentences linking the math back to the research problem and explicitly stating prerequisites/limitations (regularity, renewal-time assumption, fixed measure, weak sense).
