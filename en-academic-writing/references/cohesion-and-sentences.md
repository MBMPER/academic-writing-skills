# Information Structure, Sentence Surgery & Paragraph Architecture

Synthesizes Gopen & Swan (1990), Williams & Bizup (*Style: Lessons in Clarity and Grace*), Pinker (*The Sense of Style*), Glasman-Deal (*Science Research Writing*), McEnerney (UChicago), Sainani (Stanford), and Swales's CARS model.

---

## 1. Reader-Expectation Flow (Gopen & Swan, 1990)

Readers rely on syntactic position to interpret meaning:

1. **Topic Position (sentence start)**: place **old/given information** that links backward to the preceding sentence and anchors the sentence's subject.
2. **Stress Position (sentence end)**: place **new, high-impact information** at syntactic closure, where readers naturally assign emphasis.
3. **Subject–Verb Proximity**: keep the grammatical subject close to its main verb (avoid stuffing 10–20 words of modifiers between them).
4. **End-Weight Principle**: push heavy, multi-word phrases or subordinate clauses toward the end of the sentence, keeping the opening lean.

**Context-and-emphasis chain (Old → New → Old → New)**:
- Sentence 1 ends with **New A** (*"...differs from the numerical operator by a zero-order term."*).
- Sentence 2 opens with **Old A** (*"This zero-order term..."*) and ends with **New B** (*"...imposes an explicit time-step restriction."*).
- Sentence 3 opens with **Old B** (*"Under that restriction, ..."*) and ends with **New C**.

---

## 2. Actors, Actions & Nominalization Balance (Williams & Bizup; Sainani)

- **Default rule**: name the real **actor/concept** in the subject, and express the real **action** in a concrete **verb**.
- **Reverse "zombie nominalizations"** (weak verb + `-tion/-ment/-ance/-ity` + `of`):

| Bloated Nominalization | Crisp Verb-Driven Revision |
| :--- | :--- |
| *conduct an analysis of* | *analyze* |
| *make a comparison between X and Y* | *compare X and Y* |
| *perform a calibration of* | *calibrate* |
| *achieve a reduction in error* | *reduce error* |
| *provide an explanation for* | *explain* |
| *give rise to the emergence of* | *produce / cause* |
| *is indicative of* | *indicates* |
| *has the capability to capture* | *captures* |
| *take into consideration* | *consider* |

- **When nominalization IS good (strategic chaining)**: to turn the *action* of Sentence 1 into the compact *Given Topic* of Sentence 2 (*"We temper the power-law kernel exponentially. **This tempering** restores finite waiting-time moments."*).

---

## 3. Long-Sentence Surgery (Over 30–35 Words / 3+ Clauses)

When a sentence exceeds ~30–35 words, stacks 3+ clauses (`which`, `that`, `while`, `with`, `-ing`), or traps the main verb behind a heavy opening:

1. **Split at the logical seam**: one core claim per sentence.
   - *Before (46 words):* *"Existing calibration studies, though demonstrating local feasibility on single-day pure-subdiffusion datasets with fixed parameters, remain largely empirical and lack analytical descriptions of how the tempering parameter interacts with volatility, which leaves the geometry of near-unidentifiable directions unclear and limits reliable out-of-sample interpretation."*
   - *After (2 crisp sentences):* *"Existing calibration studies mostly estimate two parameters on pure-subdiffusion data or fit waiting times directly to underlying returns. When tempering is included, the near-unidentifiable directions in the three-dimensional parameter space remain analytically uncharacterized."*
2. **Prune introductory bloat**: trim *"In order to investigate whether..."* → *"To test whether..."*; *"Due to the fact that..."* → *"Because..."*; *"It is important to note that..."* → *(delete)*.
3. **Eliminate trailing fake-depth `-ing` clauses**: cut *", thereby highlighting the importance of..."* or *", underscoring its pivotal role."* Replace with a concrete consequence or delete.
4. **Vary cadence & avoid template frames (Purdue OWL)**: alternate crisp declarative sentences (10–18 words) with carefully subordinated complex sentences (20–30 words). Never repeat *"In terms of X, ... In terms of Y, ..."* or *"At the X level, ..."* across consecutive sentences.
5. **Minimize parenthetical asides**: weave conditions, glosses, and theorem pointers directly into syntax (*"Theorem 2.1 establishes..."* rather than *"...(Theorem 2.1)"* at every clause end). Do not introduce an acronym that is never reused in the same section.
6. **Keep every clause's subject explicit**: when switching actors across a semicolon or conjunction, name the new subject explicitly rather than relying on implied reference.

---

## 4. Defeating the "Curse of Knowledge" (Pinker)

- Introduce every non-standard symbol or narrowed definition **before** relying on it in a critique or theorem claim.
- Never force readers to infer why a paragraph exists: open with a crisp **topic sentence** anchored in the prior paragraph.
- Follow **McEnerney's Reader-Value Test**: ask *"Why does a skeptical specialist need to read this sentence right now?"* State the **problem / instability / cost** before presenting your **solution**.

---

## 5. Paragraph Architecture & Transitions

Each paragraph executes **one cohesive job**:
1. **Topic sentence**: links backward + announces the paragraph's focus/limit.
2. **Body sentences (3–5 sentences)**: develop evidence, mechanism, or grouped literature synthesis via Old-to-New chaining.
3. **Concluding / bridge sentence**: states the exact takeaway or opens the next logical layer.

**Avoid listing syndrome in Related Work**:
- *Weak:* *"Author A (2020) studied X. Author B (2021) studied Y. Author C (2022) studied Z."*
- *Strong:* *"Two theoretical strands address illiquidity through time changes. First, Magdziarz [34] and Magdziarz et al. [35] derived pricing formulas under pure subdiffusion, whereas Jacquier and Torricelli [22] showed how power-law durations shape the volatility term structure. Second, ..."*

---

## 6. Swales CARS Model & Non-Circular Introductions

Use **Create a Research Space (CARS)** without circular logic:

- **Move 1 — Establishing a Territory**: why the problem matters (real phenomenon + canonical model tension) and synthesized prior work.
  - **Layer separation**: separate theoretical modeling/PDE derivation from numerical discretization, inverse calibration, and empirical benchmarking into distinct coherent paragraphs.
- **Move 2 — Establishing a Niche (NO Circular Reasoning)**:
  - **FORBIDDEN**: *"Without our Proposition 2.1, existing schemes solve the wrong PDE."* / *"Without our rolling benchmark, prior work confuses fit with overfitting."* (Presupposes your own results before introducing them!)
  - **CORRECT**: state what prior literature achieved **and** the objective open gap left within existing frameworks (e.g., *"the time operator emerging from probabilistic subordination differs from the tempered Caputo operator discretized in numerical studies [45, 51], yet their exact discrepancy and its impact on discrete stability remain unaddressed."*).
- **Move 3 — Occupying the Niche**:
  - Explicitly state **Research Questions** arising directly from Move 2 gaps.
  - State **Contributions** mapping 1-to-1 to the Research Questions — honestly distinguishing **adapted existing tools** from **new theorems/results** — with specific results/metrics rather than hype.
  - End with a brief, exact **Section Roadmap**.
