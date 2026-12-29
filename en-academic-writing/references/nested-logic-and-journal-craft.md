# Nested Logic, Proportional Compression & Top-Journal Reviewer Craft

This module bridges the gap between "grammatically correct prose" and **top-tier SCI journal writing** (*SIAM*, *Math. Comp.*, *J. Finance*, *Nature*-level clarity): nested multi-level logic, clustering 3+ papers, ruthless signal-to-noise compression, and reviewer-grade positioning.

---

## 1. The 3+ Citation Clustering Matrix (No Literature Parades)

Whenever a paragraph cites **three or more papers**, never narrate them sequentially (*"A did X. B did Y. C did Z."*). Build this matrix first:

| Dimension | Required Check | Role in Prose |
| :--- | :--- | :--- |
| **Shared problem** | Which papers actually target the same underlying question? | Merge into one thematic cluster |
| **Shared finding** | What single conclusion do those papers jointly establish? | State once as the cluster takeaway |
| **Decisive divergence** | Where do clusters (or key papers) diverge in a way that creates the gap? | State only the divergence that matters to your thesis |
| **Shared limitation** | Regardless of technical route, what unresolved barrier do they share? | Place in the paragraph's Stress Position to launch the next move |

**Key contrast:**
- *Parade (wastes words on irrelevant routes):* "Magdziarz [34] composed GBM with an inverse stable subordinator; Magdziarz et al. [35] studied an arithmetic Bachelier model and incompleteness; Jacquier and Torricelli [22] treated independent and dependent cases; Shchestyuk et al. [47, 48] derived a fractional Dupire equation with local volatility; Zhang and Chen [50] built a structure-preserving Girsanov transform and minimal martingale measure..."
- *Top-journal synthesis (terse contributions, integrated limitations):* "Existing theoretical work centers on forward pricing under random clocks: pure-subdiffusion studies [34, 35, 22] model stagnation and volatility term structures, illiquid-market studies [47, 48, 50] extend pricing PDEs and no-arbitrage hedging, and Krzyżanowski and Magdziarz [27] derive the tempered time-fractional equation. Yet these studies share connected limitations. Pure power-law clocks [34, 35, 22] suffer from infinite expected waiting times; although tempering [27] removes this divergence, it omits dividend boundary terms and uses a time operator distinct from the standard tempered Caputo derivative [45]. Regardless of tempering, all three strands treat parameters as given rather than inferred from option quotes."

---

## 2. Nested Logic Templates (Macro Wraps Micro)

A top-journal paragraph executes a **two-level logic tree** where discourse markers stay distinct across levels:

| Macro Frame (Paragraph) | Nested Micro Logic (Clauses/Clusters) | Clean Markers (No Overuse) |
| :--- | :--- | :--- |
| **General → Specific → Synthesis** | Branches contrast/group papers by shared flaw, closing with a cross-branch limit | Macro: *"Although prior work..., two limits persist."* / *"Taken together,..."*; Micro: *"One line..." / "By contrast..." / "However..."* |
| **Escalating Chain** | Each stage pairs an advance with the residual barrier that forces the next stage | *"Beyond theory, ..."* / *"Even when X is resolved, Y remains..."* |
| **Contrast → Convergence** | Summarize two camps' internal consensus, pinpoint their single divergence, then name their shared gap | *"While the first camp..., the second..."* → *"Both, however, assume..."* |
| **Cause → Gap → Question** | Objective constraint → unresolved ambiguity → exact research question | *"Because..., ..."* → *"Motivated by these gaps, we ask..."* |

---

## 3. Proportional Compression: The Gap-Relevance Test

Apply this filter to every phrase in the Introduction and Related Work:

> **Deletion Test:** *If I cut this technical detail or clause, does the reader lose the logical bridge to our research question or contribution?* If **no**, delete or compress it.

- **Tier 1 (Anchor papers, 1–2 closest works):** name authors and state the exact modeling assumption or discrepancy driving your niche.
- **Tier 2 (Cluster support papers):** cite inside a synthesized clause summarizing the shared takeaway; omit idiosyncratic sub-models (e.g., Bachelier vs. GBM, exact hedging constructions) unless they change your claim.
- **Tier 3 (Benchmark families):** group cleanly by modeling class (*stochastic volatility, jump-diffusion, time-changed Lévy*); never recite their derivations.

---

## 4. The No-Theorem-Label Rule for Introductions

An Introduction sells **conceptual advances and resolved gaps**, not an index of internal numbering:

- **Avoid inside Introduction contributions:**
  - Specific labels (`Theorem 2.1`, `Proposition 2.1`, `Lemma 6.1`, `Eq. (3.10)`);
  - Proof mechanics and auxiliary tools (`via a Hankel contour`, `using a Sonine kernel`, `for \vartheta\in(0,3/4)`);
  - Local abbreviations or symbols not reused in the Introduction.
- **Write contributions as Gap → Advance → Consequence:**
  - *Bloated:* "Theorem 2.1 derives the dimensionless PDE; Proposition 2.1 computes the difference between \(\Dk^{\alpha,\lambda}\) and \(\Dz^{\alpha,\lambda}\); Theorem 3.1 uses a Sonine kernel in weighted Sobolev spaces..."
  - *Reviewer-grade:* "First, we derive the closed-form discrepancy between the probability-derived time operator and the tempered Caputo operator used in numerical studies, eliminating operator-mismatch bias and establishing well-posedness and weak initial singularity bounds under nonsmooth call payoffs."

*(Reserve theorem numbers, proof machinery, and experimental configurations for the body sections and a brief closing roadmap.)*

---

## 5. Five Top-Journal Reviewer-Grade Habits

1. **Tension before solution:** expose the precise failure mode, ambiguity, or trade-off before naming your method.
2. **Differential positioning over hype:** replace *"novel / first / groundbreaking"* with exact contrast (*"Unlike unconditional stability results for the numerical Caputo operator, we characterize the explicit time-step restriction induced by the zero-order compensation term."*).
3. **Explicit scope boundaries upfront:** reviewers trust authors who state conditions and limitations cleanly (*fixed pricing measure, regularity prerequisites, conditional out-of-sample gains*).
4. **Reframe steps as Problem → Mechanism → Criterion:** never write a chronological lab diary (*"First we ran X, then Y, then Z"*).
5. **Strict honesty invariant:** reviewer-grade polish sharpens clarity, structure, and calibration; it **never** inflates evidence, fabricates results, or conceals null/mixed findings.
