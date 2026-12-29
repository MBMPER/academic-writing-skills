# Lexicon Verification, Hedging, Phrasebank & De-AI Reference

---

## 1. Domain Terminology Verification Protocol

1. **Verify before choosing**: check canonical venues/textbooks in the exact subfield (e.g., for math finance / fractional PDEs: *SIAM J. Financial Math.*, *SIAM J. Numer. Anal.*, *Math. Comp.*, *Fract. Calc. Appl. Anal.*, *J. Finance*, *Rev. Financ. Stud.*).
2. **One concept, one name** (no "elegant variation"): do not alternate *inverse subordinator / backward clock / hitting-time process / operational delay* arbitrarily for the same symbol \(L_t\). Pick one primary term and reuse it consistently.
3. **Never coin awkward hybrids**: avoid literal translations from Chinese (*"operator caliber"*, *"dual-caliber"*, *"landing verification"*, *"closed-loop test"*, *"coupling effect"* when meaning joint dependence in variance). Use standard domain phrasing: *operator normalization*, *two noise specifications*, *empirical validation*, *joint dependence / confounding*.
4. **Match exact literature role**: verify whether a cited work is a **theoretical definition**, a **numerical scheme**, a **pricing model**, an **empirical benchmarking framework**, or an **unreviewed preprint** (*"a recent preprint [1]"*, never presenting it as settled consensus).

---

## 2. Epistemic Verb Strength & Hedging Matrix

| Evidence Level | Calibrated Verbs / Modals | Over-Claiming Verbs to Avoid |
| :--- | :--- | :--- |
| Formal theorem / proof | *prove, establish, derive, show, imply, characterize, satisfy* | *suggest, seem to show* (too weak for a proof) |
| Numerical simulation | *verify, confirm numerically, illustrate, exhibit, match, agree with* | *prove universally, guarantee* |
| Empirical regression / test | *indicate, suggest, are consistent with, provide evidence that, associate with* | *prove causality, definitively demonstrate, confirm* |
| Prior literature review | *introduce, derive, formulate, extend, observe, report, analyze* | *claim* (unless casting doubt), *point out* (overused) |
| Interpretation / limitation | *may, might, could, appear to, tend to, plausibly, under condition X* | *undoubtedly, clearly, obviously, always, never* |

*(Never flatten valid hedging: turning "results suggest X" into "results prove X" corrupts scientific honesty.)*

---

## 3. Functional Templates (Adapted from Manchester Academic Phrasebank)

- **Opening / Territory**: *"X plays a central role in..."* (avoid *"In recent years, X has attracted increasing attention."*). Better: lead directly with the mechanism or anomaly: *"In illiquid markets, irregular quote arrival generates heavy-tailed returns and non-constant implied volatility."*
- **Synthesizing Prior Work**: *"While [A] established..., [B] extended this framework to..."* / *"Building on [A], [B] derived..."* / *"Several studies examine X in fixed-parameter settings [A, B]; however, ..."*
- **Identifying a Gap (Non-Circular)**: *"Despite these advances, two questions remain unresolved."* / *"However, existing calibration studies have largely restricted attention to..."* / *"What remains unclear is how..."*
- **Stating Research Questions**: *"Motivated by these gaps, we address three questions: (i) ... (ii) ... (iii) ..."*
- **Stating Specific Contributions**: *"We make three contributions. First, we derive [exact result] (Proposition X). Second, ... Third, ..."*
- **Limiting Scope & Conditions**: *"We restrict attention to a fixed pricing measure \(\Q^\star\) and reference horizon \(T_0\)."* / *"These bounds hold under the regularity assumptions stated in Theorem X."*
- **Reporting Null/Mixed Findings**: *"We find no statistically significant association between X and Y (\(p > 0.10\))."* / *"While Model A outperforms Baseline B on short horizons, it trails Model C across the full sample."*

---

## 4. Complete AI-Tell & Chinglish Blacklist

| Category | Flagged Pattern | Clean Scholarly Replacement |
| :--- | :--- | :--- |
| **AI buzzwords (noun/verb shells)** | *delve, underscore, intricate, tapestry, testament, landscape (abstract), paradigm, lens, narrative, cornerstone, beacon, pillar, pivotal, showcase, foster, leverage (filler), realm, seamless, holistic, nuanced, multifaceted, ever-evolving, paramount, unveil, navigate the complexities* | Concrete verb/noun (*examine, show, complex, setting, framework, central, use, domain, smooth*) |
| **Empty hype** | *paves the way, sheds light on, bridges the gap, opens new avenues, groundbreaking, game-changing, revolutionize, crucial step toward* | Name the exact problem addressed or bound derived |
| **Formulaic openers** | *In recent years..., With the rapid development of..., Despite recent advances..., Nowadays...* | Open directly with the phenomenon, model, or contradiction |
| **Empty intensifiers** | *extensive, comprehensive, thorough, numerous, various, a wide range of, very, extremely, significantly* (with no test!) | Replace with exact count/scope/test statistic (*"three datasets"*, *"40 weekly windows"*, *"\(p<0.001\)"*) |
| **Novelty padding** | *novel* (>1x/section), *to the best of our knowledge*, *for the first time* | Describe precisely what differs from the closest cited study |
| **Boilerplate emphasis** | *It is worth noting that, It should be emphasized that, Notably, Importantly, Obviously, Clearly, Needless to say* | Delete; let structure and evidence carry weight |
| **Negative parallelism** | *not just X, but Y*; *not merely X, rather Y* | State directly: *"X does A; moreover, it..."* or simply state the stronger claim |
| **Connective stacking** | Consecutive sentences starting with *Moreover, / Furthermore, / Additionally, / In particular,* | Delete connectives and use Old-to-New topic chaining |
| **Fake `-ing` tails** | *..., highlighting... / ..., demonstrating... / ..., underscoring...* | Cut or write a concrete second sentence |
| **Hedging-by-vagueness** | *somewhat, relatively, fairly, quite, to some extent* | Quantify with a number/range or delete |
| **Em-dashes** | `—` or `---` | Recast with commas, colons, parentheses, or separate sentences |
| **Chinglish traps** | *According to the above analysis*, *in recent decade*, *make a deep research on*, *it can be seen that*, *with the help of*, *obviously we can get*, *as we all know*, *in a word* | *From this analysis*, *over the past decade*, *investigate*, *Table X shows*, *using*, *thus*, *(delete)*, *in summary* |
| **Citation dumping** | *Many works study this [1, 2, 3, 4, 5].* | Group by contribution and attach each cite to its exact claim |

---

## 5. Active vs. Passive Voice Decision Rules

- **Prefer Active (`"we"` / concrete concept as subject)**:
  - Describing choices, derivations, proofs, contributions, and arguments: *"We derive..."*, *"Theorem 6.1 shows..."*, *"Proposition 2.1 quantifies..."*.
- **Use Passive intentionally**:
  - Methods/preprocessing where the actor is irrelevant or distracting: *"Options with missing mid-quotes were excluded."*
  - Information-flow alignment (placing *Given* object in Topic position): *"This bias is removed by subtracting \(\Delta U\)."*
