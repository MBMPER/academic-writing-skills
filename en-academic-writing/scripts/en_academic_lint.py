#!/usr/bin/env python3
"""Read-only linter for English academic prose (.tex/.md/.txt).

Checks:
1. Overlong sentences (>35 words after stripping LaTeX/math).
2. AI-tell vocabulary, empty intensifiers, boilerplate emphasis, Chinglish traps, em-dashes.
3. Zombie nominalizations (conduct an analysis of, make a comparison, etc.).
4. Missing comma before likely non-restrictive 'which' (heuristic).
5. Consecutive identical connective openers (Moreover/Furthermore/Additionally).
6. Optional --compare mode verifying preservation of numbers, citations, refs, and labels.
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

PATTERNS = [
    ("AI buzzword", r"\b(?:delve|delves|delving|underscore|underscores|underscoring|intricate|tapestry|testament|pivotal|showcase|showcases|showcasing|foster|fosters|leverage|leverages|leveraging|realm|seamless|seamlessly|holistic|multifaceted|paramount|cornerstone|beacon|unveil|unveils|nuanced|ever-evolving|navigate the complexities|landscape|paradigm)\b"),
    ("Hype cliché", r"\b(?:paves the way|sheds? light on|bridges? the gap|opens? new avenues|groundbreaking|game-changing|revolutioniz(?:e|es|ing)|crucial step toward)\b"),
    ("Formulaic opener", r"\b(?:In recent years|With the rapid development of|Despite recent advances|Nowadays)\b"),
    ("Empty intensifier", r"\b(?:extensive|comprehensive|thorough|numerous|various|a wide range of|a lot of|very|extremely)\b"),
    ("Boilerplate emphasis", r"\b(?:It is worth noting that|It should be emphasized that|It can be seen that|Notably,|Importantly,|Obviously,|Clearly,|Needless to say|As we all know)\b"),
    ("Hedging-by-vagueness", r"\b(?:somewhat|relatively|fairly|quite|to some extent)\b"),
    ("Zombie nominalization", r"\b(?:conduct(?:s|ed|ing)? an? (?:analysis|investigation|study|evaluation) of|make(?:s|ing)? (?:a )?(?:comparison|decision|reduction|improvement)|perform(?:s|ed|ing)? a (?:calibration|calculation|verification) of|provide(?:s|d|ing)? an? explanation for|is indicative of|has the capability to|take into consideration|due to the fact that|in order to)\b"),
    ("Chinglish trap", r"\b(?:with the help of|make a deep research|in a word|according to the above)\b"),
    ("Negative parallelism", r"\bnot (?:just|merely|only)\b[^.;]{1,40}\b(?:but|rather)\b"),
    ("Em-dash", r"(?:—|---)"),
    ("Comma-which check", r"(?<![,;(])\s+which\s+(?:is|are|was|were|has|have|can|may|might|leads?|causes?|means?|shows?|proves?|allows?|makes?|implies?)\b"),
    ("Broken ref/cite", r"\\ref\{\s*\}|\\cite\{\s*\}|\?\?"),
    ("Template frame opener", r"\b(?:In terms of [A-Za-z -]+,|At the [A-Za-z -]+ level,)\b"),
]


def strip_comments(text: str, is_tex: bool) -> list[tuple[int, str]]:
    out = []
    for idx, raw in enumerate(text.splitlines(), start=1):
        line = re.sub(r"(?<!\\)%.*$", "", raw) if is_tex else raw
        out.append((idx, line))
    return out


def strip_math_and_cmds(text: str) -> str:
    t = re.sub(r"\\(?:cite|ref|eqref|label)\{[^}]*\}", "", text)
    t = re.sub(r"\\\([^)]*\\\)", "X", t)
    t = re.sub(r"\$[^$]*\$", "X", t)
    t = re.sub(r"\\[a-zA-Z]+\s*", "", t)
    return t


def check_text(path: Path, intro_mode: bool = False, math_mode: bool = False) -> int:
    text = path.read_text(encoding="utf-8")
    is_tex = path.suffix.lower() == ".tex"
    lines = strip_comments(text, is_tex)
    findings = 0

    print(f"=== English Academic Prose Lint: {path} ===")
    for lineno, line in lines:
        if not line.strip():
            continue
        clean = strip_math_and_cmds(line)

        for label, pattern in PATTERNS:
            flags = re.IGNORECASE if label != "Em-dash" else 0
            for m in re.finditer(pattern, clean if label not in ("Broken ref/cite", "Em-dash") else line, flags):
                if label == "Em-dash" and re.match(r"\s*---", line[m.start():]):
                    pass
                src = clean if label not in ("Broken ref/cite", "Em-dash") else line
                snippet = src[max(0, m.start() - 12) : min(len(src), m.end() + 12)]
                print(f"[L{lineno}] {label}: ...{snippet}...")
                findings += 1

        for sent in re.split(r"(?<=[.!?])\s+", clean):
            words = re.findall(r"[A-Za-z0-9'-]+", sent)
            if len(words) > 35:
                print(f"[L{lineno}] Long sentence ({len(words)} words): {' '.join(words[:10])}...")
                findings += 1

    # Consecutive connective openers
    full_clean = strip_math_and_cmds(" ".join(line for _, line in lines))
    sents = [s.strip() for s in re.split(r"(?<=[.!?])\s+", full_clean) if s.strip()]
    conn_pat = re.compile(r"^(Moreover|Furthermore|Additionally|However|Therefore|Thus|Consequently|In particular),", re.IGNORECASE)
    prev = None
    for s in sents:
        m = conn_pat.match(s)
        cur = m.group(1).lower() if m else None
        if cur and cur == prev:
            print(f"[Transition] Consecutive '{cur}' openers: {s[:45]}...")
            findings += 1
        prev = cur

    if intro_mode:
        for lineno, line in lines:
            if re.search(r"remainder of (?:this|the) paper|paper is organized|rest of the paper", line, re.IGNORECASE):
                break
            for tm in re.finditer(r"(?:Theorem|Proposition|Lemma|Corollary|Eq\.|Equation)\s*\\(?:ref|eqref)\{[^}]+\}", line):
                print(f"[L{lineno}] Intro label dump (omit theorem/eq labels in Intro): {tm.group(0)}")
                findings += 1

    if math_mode:
        math_pats = [
            ("Lazy proof filler", r"\b(?:obviously|clearly|it is easy to see|trivially|easily follows)\b"),
            ("Forward ref / circularity risk", r"\b(?:by \([^)]+\) below|from Equation \([^)]+\) below|by Definition [0-9.]+ below)\b"),
            ("Non-math buzzword in derivation", r"\b(?:operator caliber|parameter coupling|strict alignment|closed-loop verification)\b"),
        ]
        for lineno, line in lines:
            for label, pat in math_pats:
                for m in re.finditer(pat, line, re.IGNORECASE):
                    snippet = line[max(0, m.start() - 10) : min(len(line), m.end() + 10)]
                    print(f"[L{lineno}] {label}: ...{snippet}...")
                    findings += 1

    print(f"=== Total flags: {findings} (advisory read-only lint; review manually) ===")
    return 0


def extract_invariants(text: str) -> dict[str, Counter[str]]:
    text_no_cmt = re.sub(r"(?<!\\)%.*$", "", text, flags=re.MULTILINE)
    return {
        "cite_keys": Counter(
            k.strip()
            for grp in re.findall(r"\\cite\{([^}]*)\}", text_no_cmt)
            for k in grp.split(",")
            if k.strip()
        ),
        "ref": Counter(re.findall(r"\\(?:ref|eqref)\{([^}]*)\}", text_no_cmt)),
        "label": Counter(re.findall(r"\\label\{([^}]*)\}", text_no_cmt)),
        "numbers": Counter(re.findall(r"\b\d+(?:\.\d+)?%?", text_no_cmt)),
    }


def compare_files(before: Path, after: Path) -> int:
    b_inv = extract_invariants(before.read_text(encoding="utf-8"))
    a_inv = extract_invariants(after.read_text(encoding="utf-8"))
    print(f"=== Invariant Check: {before.name} -> {after.name} ===")
    for key in ("cite_keys", "ref", "label", "numbers"):
        lost = b_inv[key] - a_inv[key]
        added = a_inv[key] - b_inv[key]
        if lost or added:
            print(f"[{key}] Lost: {dict(lost) if lost else 'none'} | Added: {dict(added) if added else 'none'}")
        else:
            print(f"[{key}] Identical")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Read-only English academic writing linter.")
    parser.add_argument("target", nargs="?", type=Path, help="Target .tex/.md/.txt file to lint")
    parser.add_argument("--compare", nargs=2, type=Path, metavar=("BEFORE", "AFTER"), help="Compare preserved citations/refs/labels/numbers")
    parser.add_argument("--intro", action="store_true", help="Enable strict Introduction checks (flag theorem/equation labels)")
    parser.add_argument("--math", action="store_true", help="Enable strict math derivation/definition checks")
    args = parser.parse_args()

    if args.compare:
        compare_files(args.compare[0], args.compare[1])
    if args.target:
        return check_text(args.target, intro_mode=args.intro, math_mode=args.math)
    if not args.compare:
        parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
