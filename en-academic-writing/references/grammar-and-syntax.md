# English Academic Grammar & ESL Error-Prevention Guide

Focused on high-impact errors in peer-reviewed English prose, especially recurring patterns caused by Mandarin-to-English transfer.

---

## 1. Articles (`a`, `an`, `the`, and zero article)

Ask two questions for every noun phrase: **(1) Is it countable and singular? (2) Is the exact referent already identifiable by the reader?**

| Noun Type | Specific / Already Known | First Mention / Generic Member | General Class / Unspecified |
| :--- | :--- | :--- | :--- |
| Singular countable | **the** model, **the** error | **a** baseline, **an** operator | **a** model / **the** model *(generic)* |
| Plural countable | **the** assumptions, **the** errors | *(omit article)* | **models**, **options** |
| Uncountable | **the** evidence, **the** literature | *(omit article; use "a piece of")* | **evidence**, **convergence**, **stability** |

**Rule**: A singular countable noun in English almost **never** stands bare without a determiner (`a/an/the/this/each/our`).

**Common uncountable traps (never pluralize or add `a/an`)**:
- `research`, `evidence`, `literature`, `information`, `knowledge`, `feedback`, `equipment`, `software`, `advice`, `progress`, `convergence` *(except specific types)*.
- Note on `data`: singular or plural is acceptable depending on venue; be **consistent** throughout one paper (*"the data show"* or *"the data shows"*).

**Idiomatic math/theorem phrases**:
- `a unique solution` (sound `/juː/` → **a**, not *an*); `an L1 scheme` (sound `/ɛl/` → **an**, not *a*); `an \(O(\tau^\alpha)\) bound` (vowel sound `/oʊ/`).
- `the Black–Scholes equation`, `the Cauchy problem`, `the inverse problem` (unique/named class).
- `Theorem 2.1`, `Figure 3`, `Section 4` (no `the` before capitalized label + number; use `the` for lower-case common nouns: `the theorem above`).

---

## 2. Verb Tense by Paper Section (Consistent Moves)

Do not drift unpredictably between past and present inside a paragraph.

| Section / Move | Primary Tense | Example |
| :--- | :--- | :--- |
| Established facts, math definitions, theorems | **Present simple** | *"Equation (2.1) admits a unique weak solution."* |
| General review of prior consensus | **Present simple / Present perfect** | *"Several studies have examined pure subdiffusion [34, 35]."* |
| Specific past paper action (author as subject) | **Past simple** (or present for timeless math) | *"Magdziarz [34] derived the subdiffusive formula."* |
| What **this paper** does / presents / proves | **Present simple** | *"In this paper, we derive... Section 3 proves..."* |
| Methods & empirical data processing performed | **Past simple** | *"We filtered quotes with zero bid prices and calibrated..."* |
| Empirical findings (your experiment) | **Past simple** | *"RMSE decreased by 12%–18% relative to Black–Scholes."* |
| Describing a table/figure directly | **Present simple** | *"Table 4 summarizes the rolling-window errors."* |
| Implications & interpretation | **Present simple** (+ hedging) | *"These findings suggest that expiry density governs..."* |
| Future work / open questions | **Modal / Present** | *"Extending this bound to American options remains open."* |

---

## 3. Subject–Verb Agreement

Ignore intervening prepositional phrases and relative clauses when matching subject and verb:
- *Wrong:* *"The difference between the two operators derived from probability and numerical analysis **are** significant."*
- *Right:* *"The **difference** ... **is** significant."*
- `A series/set/number of + plural`: *a number of studies **show*** (plural); *the number of studies **is*** (singular).
- `Each / every / either / neither` as singular subject takes a singular verb.
- Compound units viewed as one mathematical quantity take singular: *"Ten milliseconds **is** negligible."*

---

## 4. Restrictive `that` vs. Non-Restrictive `, which`

| Clause Type | Pronoun | Comma? | Function | Example |
| :--- | :--- | :--- | :--- | :--- |
| **Restrictive (defining)** | `that` | **No comma** | Essential to identify which noun is meant | *"Schemes **that** discretize \(\Dz\) directly incur a bias."* |
| **Non-restrictive (extra)** | `which` | **Comma required** | Adds supplementary information; removable | *"The L1 scheme, **which** uses graded steps, restores order \(2-\alpha\)."* |

**Sentinel `which` (broad reference)**: Avoid ending a clause with `", which proves/shows..."` when `which` refers ambiguously to the entire preceding sentence instead of a specific noun. Replace with `", a pattern that..."`, `", thereby showing..."`, or a new sentence starting with `"This result shows..."`.

---

## 5. Dangling & Misplaced Modifiers

An introductory participial (`-ing` / `-ed`), infinitive (`To...`), or prepositional modifier **must** attach logically to the grammatical subject immediately following the comma.

- *Wrong:* *"Analyzing the 30 benchmark trials, the estimation error **remained** below 5%."* (An estimation error cannot analyze trials.)
- *Right:* *"Analyzing the 30 benchmark trials, **we found** that the estimation error remained below 5%."*
- *Wrong:* *"To capture trading halts, an inverse subordinator **replaces** calendar time."* (An inverse subordinator doesn't have an intent.)
- *Right:* *"To capture trading halts, **we replace** calendar time with an inverse subordinator."*
- *Misplaced adverb*: put `only`, `even`, `merely`, `also` immediately before the word they modify (*"holds **only** when \(\mu_{\mathrm{eff}}=0\)"*, not *"only holds when..."*).

---

## 6. Comma Splices, Run-Ons, Fragments & Parallelism

- **Comma splice** (*never* join two independent clauses with only a comma):
  - *Wrong:* *"The scheme is conditionally stable, it requires a time-step restriction."*
  - *Fix options:* period (`.`), semicolon (`;`), comma + coordinating conjunction (`, and / , but / , so / , whereas`), or subordination (*"Because the scheme is conditionally stable, it requires..."*).
- **Conjunctive adverbs (`however`, `therefore`, `moreover`, `thus`, `consequently`, `instead`)** are **NOT** conjunctions: use `; however,` or `. However,` — never `, however,`.
- **Cross-language punctuation contrast (Chinese vs. English)**: do **not** import Chinese comma rules into English (Chinese uses `，然而` / `，因此` for single-level contrast/cause, whereas English forbids `, however,` and requires `; however,` or `. However,`; conversely, Chinese avoids semicolons in single-level contrast/progression, whereas English uses semicolons between *any* two closely linked independent clauses, including contrasting ones). With coordinating conjunctions (`but`, `yet`, `so`) or subordinators (`whereas`, `while`), use a comma (`, but`), not a semicolon.
- **Faulty parallelism**: items in `and/or`, `not only...but also`, `both...and`, lists, and contribution bullets must share identical grammatical form (all verbs, all noun phrases, or all gerunds).
  - *Wrong:* *"Our contributions are (1) deriving the difference, (2) we prove stability, and (3) a rolling-window test."*
  - *Right:* *"We (1) derive the closed-form difference, (2) prove conditional stability, and (3) evaluate out-of-sample pricing on rolling windows."*
- **Comparison parallelism**: compare like with like (*"errors **of** Method A are lower than **those of** Baseline B"*, not *"than Black–Scholes"*).

---

## 7. Punctuation & Mathematical Prose Mechanics

- **Oxford (serial) comma**: use consistently (`A, B, and C`).
- **Hyphen `-` vs. en-dash `--` (`–`) vs. em-dash `---` (`—`)**:
  - Hyphen `-`: compound modifiers before a noun (`time-fractional PDE`, `out-of-sample pricing`, `two-stage inversion`; drop hyphen after noun: *"priced out of sample"*).
  - En-dash `--` / `–`: numeric ranges (`12\%--18\%`, `pp.~136--152`), joint names (`Black--Scholes`, `Cauchy--Schwarz`, `Navier--Stokes`).
  - Em-dash `—`: avoid in formal scholarly prose (often reads as an AI tell); recast with commas, colons, parentheses, or separate sentences.
- **Equations as grammatical parts of sentences**: punctuate displayed equations with commas or periods matching the sentence syntax; never start a sentence with a bare math symbol (`"x is positive."` → `"The variable \(x\) is positive."`).
- **`respectively`**: only when two parallel lists of equal length map 1-to-1 unambiguously; otherwise rewrite explicitly.
