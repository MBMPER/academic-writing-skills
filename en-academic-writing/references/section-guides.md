# Section-Specific Writing Guides (Abstract, Introduction, Body Derivations & Appendix, Empirical Analysis, Conclusion & Outlook)

Identify the exact section type before drafting or editing. **Appendices follow the exact same rigor, notation, and readability standards as body derivations.**

---

## 1. Abstract

- **Purpose:** Self-contained mini-paper answering: problem → approach → key quantitative findings → scoped conclusion.
- **Arc (4–6 sentences):** Tension (1) → objective (1) → core theoretical/numerical results (1–2) → empirical numbers, benchmarks, and boundary/mixed findings (1–2) → tight takeaway (0–1).
- **Rules:** Zero citations, zero displayed equations, zero undefined acronyms, exact numerical ranges/tests, honest disclosure of where the model underperforms strong baselines.
- **Traps:** Copying Introduction background verbatim, listing section titles, hype adjectives (*"promising"*, *"remarkable"*).

---

## 2. Introduction

- **Purpose:** Convince a skeptical reviewer that the problem matters, prior work shares connected limitations, your research questions follow directly, and your contributions close those exact gaps — **without dumping proof mechanics or theorem numbers**.
- **Literature synthesis rule (terse contributions, integrated limitations):**
  - **Compress contributions:** cluster 3+ works by shared theme and state what they achieve in 1–2 tight clauses without reciting sub-model routes.
  - **Foreground and integrate limitations:** avoid isolated *"A lacks X; B lacks Y; C lacks Z"* bullets. Connect limitations across clusters using nested logic (shared flaws, contrasts, and cascading limits, e.g., divergent waiting time → missing dividend boundary & operator mismatch → fixed-parameter boundary across *all* theoretical studies → numerical bias, uncharacterized identifiability, and absent rolling benchmarks).
  - **Zero circular reasoning:** never critique prior work via *"without our method, X fails."*
  - **Zero theorem labels or proof recipes:** omit `Theorem X.Y`, `Lemma X.Y`, `Eq. (X.Y)`, auxiliary kernels, and contour tricks inside contribution bullets.
  - **No dataset-as-contribution:** never claim applying a model to a specific dataset or market sample as a contribution (*"not yet tested on X"* ≠ *"what prior work could not do"*). State only irreducible theoretical, analytical, methodological, or criterion-level advances; report datasets in Empirical Analysis, Abstract, or Roadmap.
- **Tense:** Present simple for established facts and *this paper*; present perfect/past for prior studies. Keep theory separate from numerics/inversion/empirics; align research questions 1-to-1 with contributions; close with a brief roadmap.

---

## 3. Body Derivations, Proofs, Numerical Analysis & Appendix

Treat **every Appendix proof identically to the main text** — never as an unedited scratchpad.

- **Purpose:** Verifiable, gap-free mathematics with zero redundant symbols or notation drift, tied directly back to the research problem.
- **Notation & equation discipline:**
  - Define every symbol before use; one symbol, one meaning; eliminate redundant subscripts/superscripts across text and appendix.
  - Punctuate displayed equations as grammatical parts of sentences; justify every non-trivial inequality or limit (replace *"obviously"*, *"clearly"*, *"it is easy to see"* with the exact theorem, bound, or assumption).
  - Open long proofs with a one-line roadmap; verify every cross-reference between Appendix and main text.
- **Interpretation + boundary after major results:**
  - Follow key theorems/propositions with 1–3 crisp sentences interpreting **what the result means for the actual problem** (e.g., step-size constraints, calibration ridges) and noting its **scope or limitation** (regularity assumptions, bounded truncation domain, fixed pricing measure).
  - Do not pad standard domain terminology with textbook definitions.
- **Transitions:** Explicitly link each definition, lemma, and theorem to why the next step is needed.

---

## 4. Empirical Analysis

- **Purpose:** Reproducible, falsifiable evaluation against strong competitors, separating genuine signal from noise or overfitting.
- **Arc:** Data source & filters → benchmark set & calibration setup → evaluation metrics, rolling windows & statistical tests → headline results → stratified/robustness checks → mechanism tests & null/adverse outcomes.
- **Rules:**
  - **Exact traceability:** report sample size, dates, units, test statistics, and $p$-values/CIs; match every prose number to its table/figure.
  - **Strong baselines & mixed results:** lead with comparisons against the strongest competitors, and state null or unfavorable findings plainly (*"no statistically significant association"*, *"trails the strongest baseline overall"*).
  - **Tense & hedging:** Past simple for procedures and observed test results; present simple for tables/figures and general interpretation. Never claim causal proof from observational correlations.
  - **Synthesize, don't transcribe:** extract magnitudes, regimes, and anomalies rather than reading every table cell aloud.

---

## 5. Conclusion & Outlook

- **Purpose:** Answer the Introduction's research questions concisely, state honest limitations, and outline concrete, testable next steps.
- **Arc:** Direct synthesis of findings mapped to RQs (not a copy-paste of the Abstract) → explicit limitations (assumptions, regularity prerequisites, data frequency, market scope) → targeted future directions linked directly to those limits.
- **Rules:**
  - **Zero new claims, numbers, or citations.**
  - **No verb escalation:** if Results say *"suggests"* or *"outperforms on short maturities"*, Conclusion cannot say *"proves"* or *"generally outperforms."*
  - **Concrete outlook only:** avoid generic filler (*"apply machine learning in future work"*); name specific mathematical extensions or empirical tests (e.g., free-boundary American options, intraday trade-duration data).
