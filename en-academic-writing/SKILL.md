---
name: en-academic-writing
version: 2.5.0
description: >-
  Comprehensive English academic paper writing, grammar proofing, syntax surgery, information-flow
  cohesion, domain terminology verification, and scholarly de-AI editing (journal articles, theses,
  conference papers, abstracts, introductions, rebuttals). Enforces Gopen & Swan topic/stress flow,
  Williams & Bizup clarity, Swales CARS non-circular introductions, exact grammar/articles/tense/modifiers,
  and evidence-calibrated hedging while strictly preserving all numbers, equations, and citations.
---

# English Academic Writing & Grammar Precision (`en-academic-writing`)

Use this skill to draft, revise, proofread, or audit English academic prose for journals, conferences, theses, and rebuttals. It builds on and supersedes style-only humanizers (such as `academic-humanizer`) by enforcing **strict English grammar, Chinese-author ESL error prevention, information-structure cohesion, domain-verified vocabulary, long-sentence surgery, and non-circular scholarly argumentation** as mandatory gates before any stylistic polish.

## When to use

- Drafting, rewriting, proofreading, or auditing any English academic section (Title, Abstract, Introduction, Related Work, Methods/Model, Proofs, Results, Discussion, Conclusion, Rebuttal).
- Diagnosing broken grammar, missing articles, tense drift, dangling modifiers, comma splices, Chinglish phrasing, clause-stacked sentences, awkward transitions, coined jargon, or AI-sounding prose.
- Editing LaTeX (`.tex`) manuscripts containing `\cite{}`, `\ref{}`, `\eqref{}`, `\label{}`, and math environments.
- **Not** for marketing copy, personal blogs, or casual essays. Scholarly clarity is neutral, exact, active where appropriate, and bound to evidence.

## Non-Negotiable Invariants

1. **Zero alteration of facts, numbers, equations, or citations.** Never invent, drop, or mutate numerical values, theorem statements, symbols, `\cite{}`, `\ref{}`, `\eqref{}`, or `\label{}`. Flag broken refs or suspicious bibliography metadata explicitly.
2. **Zero neologisms & zero elegant variation.** Every technical term must match standard usage in the target field/venue (canonical journals, textbooks, MSC/ACM/JEL terms). Name each concept with ONE consistent term throughout.
3. **Grammar and syntax correctness before style.** Never leave behind article errors, agreement errors, tense mismatches, dangling modifiers, comma splices, faulty parallelism, or missing subjects to sound "more academic."
4. **Zero circular argumentation.** In Introductions and Related Work, never critique prior work via *"if one does not adopt our method/result, X fails"* before introducing your framework. State each prior work's contribution and intrinsic limitation on its own terms.
5. **Claim–evidence verb calibration.** Proofs *prove*; theorems *establish*; numerical/empirical results *show*, *indicate*, or *are consistent with*; uncertain interpretations keep calibrated hedging (*may*, *suggests*, *appears to*).
6. **Preserve the author's intended structure unless asked to reorganize.** When diagnosing a structural flaw (e.g., circular gap statement, mixed theory/numerics review), state it explicitly in the audit before changing paragraph boundaries.

## Mandatory 8-Pass Top-Journal Editing Protocol

Execute all eight passes in order. Never jump directly to synonym swapping.

### Pass 0: Section Calibration, Nested Logic Tree & Proportional Compression
- **Select the section and sub-mode first**: identify **Abstract / Introduction / Body Derivations & Appendix (Definition–Property setup vs. Theorem–Proof vs. Numerical Analysis — appendix matches body rigor) / Empirical Analysis / Conclusion & Outlook** and apply [references/section-guides.md](./references/section-guides.md) plus [references/math-derivations-and-definitions.md](./references/math-derivations-and-definitions.md) for formal math.
- **Cluster 3+ papers**: never write a sequential literature parade (*"A did X. B did Y. C did Z."*). Group works solving the same underlying problem, synthesize shared takeaways and limits, pinpoint only the decisive divergence, and structure paragraphs with **macro logic wrapping micro logic** (e.g., *General–Specific–Synthesis* wrapping *Cluster Consensus + Contrast + Escalation*).
- **Gap-relevance deletion test**: cut any technical route detail, sub-model variation, or auxiliary step that does not directly motivate a research question or contribution. Anchor papers get detail; support clusters get one tight clause; baselines get grouped by model family.
- **No theorem-label dumping in Introductions**: inside Introduction contribution bullets, **omit specific `Theorem X.Y`, `Proposition X.Y`, `Lemma X.Y`, `Eq. (X.Y)` numbers and proof mechanics**; state crisply what unresolved gap in prior work is closed and what new result/insight is established.
- **Reviewer-grade framing**: tension before solution, differential positioning over hype, upfront scope boundaries, zero dishonesty. Full guide in [references/nested-logic-and-journal-craft.md](./references/nested-logic-and-journal-craft.md).

### Pass 1: Macro-Logic & Non-Circular Argumentation
- Verify the rhetorical role of each paragraph (Swales CARS Move 1 territory → Move 2 gap → Move 3 research questions / aims / contributions / roadmap).
- Check for **circular reasoning**: remove premature critiques that presuppose the paper's own theorem, operator, or dataset.
- Keep **conceptual layers separate**: do not blend theoretical modeling, numerical discretization, parameter estimation, and empirical evaluation into a single catalog sentence.
- Confirm **1-to-1 alignment** in Introductions: `identified gaps → research questions → specific contributions` (distinguishing adapted tools from original results).

### Pass 2: Paragraph Architecture & Given–New Cohesion
- **Topic sentence**: links backward to the prior paragraph, states the single task of the current paragraph, and bounds its scope.
- **Inter-sentence chaining** (Gopen & Swan, 1990; Williams & Bizup):
  - **Topic Position (opening)**: place *old/given* information that links backward.
  - **Stress Position (end)**: place *new, emphasized* information at syntactic closure.
- **Concluding/bridge sentence**: crystallizes the takeaway or opens the next paragraph cleanly; eliminate abrupt jumps and orphaned `Moreover/Furthermore/Additionally` openers.
- Full rules in [references/cohesion-and-sentences.md](./references/cohesion-and-sentences.md).

### Pass 3: Core Grammar & ESL Error Sweep
Check every sentence systematically for:
- **Articles (`a / an / the / zero`)** and countable vs. uncountable nouns (*data, research, evidence, information, literature, equipment*).
- **Section-appropriate verb tense** and consistency inside each paragraph.
- **Subject–verb agreement**, especially across long prepositional phrases or clauses.
- **Restrictive `that` vs. non-restrictive `, which`** (and never omit the comma before non-restrictive `which`).
- **Dangling/misplaced modifiers** (the noun right after an introductory participial/infinitive phrase must perform its action).
- **Comma splices, fused sentences, fragments, and faulty parallelism** in lists and comparisons.
- **Exact mechanics**: Oxford comma, semicolons, colons, hyphens vs. en-dashes vs. em-dashes, and punctuation inside displayed equations.
- Complete checklist in [references/grammar-and-syntax.md](./references/grammar-and-syntax.md).

### Pass 4: Long-Sentence Surgery & Modifier Attachment
- Flag sentences over **~30–35 words**, with **3+ subordinate clauses**, or with **subject–verb separation > ~10–12 words**.
- Apply Williams's clarity rules: keep grammatical subjects short and concrete (actors/concepts), put core actions in **verbs** (reverse zombie nominalizations like *conduct an analysis of* → *analyze*), place heavy modifiers **after** the core clause (**End-Weight**), and split overloaded sentences into one claim per sentence.
- **Minimal parentheses & explicit subjects**: integrate explanations into the clause instead of stuffing parenthetical asides (reserve parentheses for acronyms reused later, concise references, or essential math notation). Never drop the grammatical subject after a semicolon or switch actors mid-sentence without naming the new subject.
- **Anti-template fluency**: never open 3+ consecutive sentences or bullets with identical frames (*"First, in terms of... Second, in terms of..."* or *"At the X level..."*). Vary openings (actor, object, phenomenon, theorem) so the prose flows like a published journal article.
- Full rewrite patterns in [references/cohesion-and-sentences.md](./references/cohesion-and-sentences.md).

### Pass 5: Terminology Verification, Phrasebank & De-AIing
- Check technical collocations against canonical venue literature and the **Manchester Academic Phrasebank** functional patterns.
- Strip **AI tells and Chinglish**: filler openers (*"In recent years..."*), fake `-ing` tails (*"..., highlighting..."*), empty intensifiers (*extensive, comprehensive, various, numerous*), inflated verbs (*delve, underscore, showcase, leverage, foster, pivotal, tapestry, realm, seamless*), negative parallelisms (*"not just X, but Y"*), boilerplate emphasis (*"It is worth noting that"*, *"Obviously"*), and **em-dash overuse** (replace with commas, colons, parentheses, or separate sentences).
- Keep legitimate scholarly hedging and **strategic nominalization** only where it compresses *given* information for chaining.
- Full lexicon and blacklist in [references/lexicon-hedging-deai.md](./references/lexicon-hedging-deai.md).

### Pass 6: Voice, Hedging & Venue Calibration
- Match active vs. passive voice to section function: active `"we"` for intellectual choices, theorem steps, and claims; passive permissible in Methods/processing when the actor is irrelevant.
- Calibrate epistemic verbs to match evidence strength (never turn *suggests* into *proves*).
- Match venue register (e.g., *SIAM / Math. Comp.* terse and theorem-driven vs. *Nature / Science* crisp and expository vs. *J. Finance / RFS* identification-forward).

### Pass 7: Automated Lint & Final Read-Aloud
- Run the read-only diagnostic script on local files:
  ```bash
  python scripts/en_academic_lint.py <target.tex_or_md>
  ```
  Use `--compare <before_file> <after_file>` to verify preserved numbers, `\cite{}`, `\ref{}`, and `\label{}`.
- Verify varied sentence rhythm (mix short punchy statements with controlled complex sentences), clean transitions, and zero typos.

## Reference Modules (Progressive Disclosure)

- [references/section-guides.md](./references/section-guides.md) — **Section-specific guides**: Abstract, Introduction, Body Derivations & Appendix (identical rigor), Empirical Analysis, and Conclusion & Outlook.
- [references/math-derivations-and-definitions.md](./references/math-derivations-and-definitions.md) — **Formal math & definitions guide**: DAG axiom order (no forward circularity), 3-layer Definition format (body / key properties / brief role), textbook-vs-original proof compression, symbol hygiene, and anti-hand-waving rules.
- [references/nested-logic-and-journal-craft.md](./references/nested-logic-and-journal-craft.md) — **Top-journal core**: nested macro/micro logic, 3+ citation clustering, proportional compression, no-theorem-label Intro rule, and reviewer-grade positioning.
- [references/grammar-and-syntax.md](./references/grammar-and-syntax.md) — Articles, tense by IMRaD move, agreement, `that`/`which`, modifiers, comma splices, parallelism, and math-prose rules.
- [references/cohesion-and-sentences.md](./references/cohesion-and-sentences.md) — Gopen & Swan topic/stress & subject–verb proximity, Williams & Bizup actor/action & End-Weight, Pinker anti-curse-of-knowledge, long-sentence surgery, paragraph chaining, and Swales CARS non-circular Introductions.
- [references/lexicon-hedging-deai.md](./references/lexicon-hedging-deai.md) — Terminology verification, Manchester Academic Phrasebank functions, verb-strength & hedging matrix, Chinglish & AI-tell blacklist, and voice rules.
- [scripts/en_academic_lint.py](./scripts/en_academic_lint.py) — Read-only syntax/length/nominalization/AI-tell linter and before/after invariant checker.

## Output Format

1. **Compact Audit Report**: organize detected issues under four heads — (a) Macro-logic & circularity, (b) Grammar & mechanics, (c) Sentence length, cohesion & modifiers, (d) Lexicon, hedging & AI-tells — plus any unresolved citation/ref/evidence flags for the author.
2. **Revised Prose**: clean, venue-ready English preserving all formatting/LaTeX commands, with confirmation that no number, equation, or citation key was altered.

## Foundational Sources

- Gopen & Swan (1990), *The Science of Scientific Writing* (*American Scientist*)
- Williams & Bizup, *Style: Lessons in Clarity and Grace*
- Steven Pinker, *The Sense of Style*
- Hilary Glasman-Deal, *Science Research Writing for Non-Native Speakers of English*
- John Swales, *Create a Research Space (CARS)* rhetorical model
- Larry McEnerney (UChicago Writing Program) — reader-value framing; Kristin Sainani (Stanford *Writing in the Sciences*) — clutter cutting & strong verbs
- Purdue Online Writing Lab (OWL); University of Manchester *Academic Phrasebank*
