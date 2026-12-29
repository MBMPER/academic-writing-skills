#!/usr/bin/env python3
"""Read-only linter for Chinese academic prose (.tex/.md/.txt).

Checks:
1. Common Chinese grammar traps (missing subject via 通过...使, mixed constructions, duplicate words).
2. Translationese / empty verb shells (进行了, 予以, 加以, 作出了).
3. Overlong '的' chains and overlong sentences.
4. Non-academic buzzwords / AI clichés.
5. Optional --compare mode verifying preservation of citations, refs, labels, and numbers.
"""

from __future__ import annotations

import argparse
import re
import sys
from collections import Counter
from pathlib import Path

PATTERNS = [
    ("缺主语风险", r"(?:通过|经过|由于)[^。！？\n]{2,40}(?:使|让|令|导致|造成)"),
    ("句式杂糅风险", r"(?:旨在[^。！？\n]{1,30}为目的|原因是[^。！？\n]{1,30}(?:造成的|所致|因为)|基于[^。！？\n]{1,30}为(?:前提|基础)|(?:从|根据)[^。！？\n]{1,25}(?:中)?(?:表明|显示)|围绕[^。！？\n]{1,20}为中心|大约[^。！？\n]{1,12}左右|超过[^。！？\n]{1,12}以上|低于[^。！？\n]{1,12}以下)"),
    ("重复错字风险", r"(?:得到的得|原因是因为|互相之间|提前预|切忌不要|避免不)"),
    ("AI类一·英文直译学术壳", r"(?:缺口|痛点|图景|全景|画像|范式|语境下|视角下|叙事|基石|奠基性|锚点|透镜|颗粒度)"),
    ("AI类二·伪深度拔高词", r"(?:值得注意的是|需要强调的是|不难发现|显而易见|不言而喻|毋庸置疑|本质上|根本上|归根结底|真正关键的是|真正核心在于|底层逻辑|深层机理|深刻揭示|系统阐明|全面刻画|至关重要|意义深远|不可或缺|质的飞跃|强劲动能|开辟新范式|奠定坚实基础|里程碑|灯塔|新篇章|新维度|众所周知|毫无意外|国内外鲜见|开创性)"),
    ("AI类三·互联网汇报黑话", r"(?:抓手|赋能|闭环|打通|链路|堵点|卡点|短板|硬核|亮眼|倒逼|撬动|加持|发力|赛道|壁垒|护城河|组合拳|生态|落地|凝练|依托|同场)"),
    ("AI类四·空壳动词与翻译腔", r"(?:进行了|予以了?|加以了?|作出了|作为一个|未能触及|突破[^。！？\n]{1,32}局限|实现[^，。；\n]{1,12}的(?:提升|优化|突破|达成)|完成对[^，。；\n]{1,12}的(?:构建|验证|估计)|提供(?:了)?(?:坚实基础|有力支撑|全新思路))"),
    ("AI类六·模糊程度与强断言", r"(?:较为显著|相对稳健|在一定程度上|极大程度上|大幅提升|显著改善|充分证明|彻底消除|完美契合|毫无疑问)"),
    ("连环的字定语", r"的[^，。；！？\n]{1,15}的[^，。；！？\n]{1,15}的"),
    ("高频用词提示(上述)", r"上述"),
    ("疑似断句/破折号", r"——"),
    ("中文分号接转折/非并列风险", r"；\s*(?:然而|但是?|不过|却|虽[然有]?|尽管|因此|因而|所以|由此|进而|据此|于是|在[^，。；\n]{2,18}(?:上|中|下|后))"),
    ("疑似重复引用/空括号", r"\\ref\{\s*\}|\\cite\{\s*\}|\?\?"),
    ("机械模板起句提示", r"(?:其[一二三四五][，,]在[^，。；\n]{2,18}方面|在[^，。；\n]{2,12}层面[，,])"),
]


def strip_comments(text: str, is_tex: bool) -> list[tuple[int, str]]:
    lines = []
    for idx, raw in enumerate(text.splitlines(), start=1):
        line = raw
        if is_tex:
            line = re.sub(r"(?<!\\)%.*$", "", line)
        lines.append((idx, line))
    return lines


def check_text(path: Path, intro_mode: bool = False, math_mode: bool = False) -> int:
    text = path.read_text(encoding="utf-8")
    is_tex = path.suffix.lower() == ".tex"
    lines = strip_comments(text, is_tex)
    findings = 0

    print(f"=== 中文学术文本诊断: {path} ===")
    for lineno, line in lines:
        if not line.strip():
            continue
        # Remove inline math/commands only for sentence-length estimate
        clean_for_len = re.sub(r"\\(?:cite|ref|eqref|label)\{[^}]*\}", "", line)
        clean_for_len = re.sub(r"\\\([^)]*\\\)", "M", clean_for_len)
        clean_for_len = re.sub(r"\$[^$]*\$", "M", clean_for_len)
        clean_for_len = re.sub(r"\\[a-zA-Z]+\s*", "", clean_for_len)

        for label, pattern in PATTERNS:
            for m in re.finditer(pattern, line):
                # Skip plain comments or latex table rules
                snippet = line[max(0, m.start() - 6) : min(len(line), m.end() + 6)]
                print(f"[L{lineno}] {label}: ...{snippet}...")
                findings += 1

        # Sentence length check (Chinese chars)
        for sent in re.split(r"[。！？；]", clean_for_len):
            zh_chars = len(re.findall(r"[\u4e00-\u9fff]", sent))
            if zh_chars > 75:
                preview = sent.strip()[:36]
                print(f"[L{lineno}] 超长句({zh_chars}汉字，建议拆分): {preview}...")
                findings += 1

    # Check consecutive '不仅...而且' or sentence-openers
    full_clean = "\n".join(line for _, line in lines)

    # Check repetitive template openers & excessive prose parentheses
    tmpl_aspects = re.findall(r"其[一二三四五][，,]在[^，。；\n]{2,18}方面", full_clean)
    if len(tmpl_aspects) >= 3:
        print(f"[模板化排比] 检测到 {len(tmpl_aspects)} 处“其X，在……方面”起句，建议改为自然逻辑衔接")
        findings += 1
    tmpl_layers = re.findall(r"在[^，。；\n]{2,12}层面[，,]", full_clean)
    if len(tmpl_layers) >= 3:
        print(f"[模板化排比] 检测到 {len(tmpl_layers)} 处“在……层面”起句，建议交替句式")
        findings += 1

    # Flag long or dense prose parentheses (excluding pure math/latex macros)
    for lineno, line in lines:
        for pm in re.finditer(r"（([^（）]{1,80})）", line):
            inner = pm.group(1)
            zh_in = len(re.findall(r"[\u4e00-\u9fff]", inner))
            if zh_in >= 6 or (re.search(r"\\ref|\\eqref", inner) and len(inner) > 28):
                print(f"[L{lineno}] 偏长/可化入正文的括号: （{inner}）")
                findings += 1

    sents = [s.strip() for s in re.split(r"[。！？\n]+", full_clean) if s.strip()]
    opener_pat = re.compile(r"^(?:此外|进一步地?|同时|然而|因此|但是|而且|另外)[，,]")
    prev_opener = None
    for s in sents:
        m = opener_pat.match(s)
        cur = m.group(0).rstrip("，,") if m else None
        if cur and cur == prev_opener:
            print(f"[句首衔接] 连续两句以“{cur}”开头: {s[:30]}...")
            findings += 1
        prev_opener = cur

    # Intro-mode: flag theorem/lemma/proposition/equation refs outside the closing roadmap
    if intro_mode:
        for lineno, line in lines:
            if re.search(r"剩余部分结构|全文结构|章节安排", line):
                break
            for tm in re.finditer(r"(?:定理|命题|引理|推论|式)\s*(?:\\ref|\\eqref)\{[^}]+\}", line):
                print(f"[L{lineno}] 引言冗长引用提示(建议删去具体定理/公式编号): {tm.group(0)}")
                findings += 1

    # Intro-mode: flag dataset/market names used inside innovation bullets
    if intro_mode:
        in_innov = False
        for lineno, line in lines:
            if re.search(r"主要创新|核心创新", line):
                in_innov = True
            elif re.search(r"剩余部分结构|全文结构|章节安排", line):
                in_innov = False
            if in_innov:
                dm = re.search(r"(?:数据集|样本集|基准测试集|滚动面板|合成数据|合成曲面|S&P\s*500|CIFAR-10|ImageNet)", line)
                if dm:
                    print(f"[L{lineno}] 创新点混入数据集/实验样本提示(建议移至实证节/摘要，只留方法与理论突破): {dm.group(0)}")
                    findings += 1

    # Flag paragraphs with 3+ standalone single-cite clauses without clustering hint
    if intro_mode:
        for lineno, line in lines:
            cites_in_line = re.findall(r"\\cite\{[^}]+\}", line)
            zh_in_line = len(re.findall(r"[\u4e00-\u9fff]", line))
            if len(cites_in_line) >= 6 and zh_in_line > 420:
                print(f"[L{lineno}] 文献密集长段({zh_in_line}汉字, {len(cites_in_line)}处引用): 请核查是否已聚类综合、删去非核心技术路线")
                findings += 1

    # Math-mode checks: lazy proof fillers, forward refs, broken math phrasing, buzzwords inside derivations
    if math_mode:
        math_pats = [
            ("偷懒跳步词", r"(?:易知|显然|不难看出|由此我们可见|由此我们可得|容易看出)"),
            ("前向依赖/循环风险", r"(?:由下文|见下文|下文中的?\s*\\eqref|下文式|下文定义)"),
            ("推导语病/冗余", r"(?:代入到|时且|按遵循|可得[，,]如下|可得[，,]解函数|使与文献|对概率结构[，,])"),
            ("推导非数学腔", r"(?:参数耦合|严格对齐|实现[了]?[^。！？\n]{1,14}对齐|算子口径|耦合效应)"),
        ]
        for lineno, line in lines:
            for label, pat in math_pats:
                for m in re.finditer(pat, line):
                    snippet = line[max(0, m.start() - 6) : min(len(line), m.end() + 8)]
                    print(f"[L{lineno}] {label}: ...{snippet}...")
                    findings += 1

    print(f"=== 共提示 {findings} 项（需结合语义人工确认，脚本不改写原文件）===")
    return 0


def extract_invariants(text: str) -> dict[str, Counter[str]]:
    text_no_cmt = re.sub(r"(?<!\\)%.*$", "", text, flags=re.MULTILINE)
    return {
        "cite": Counter(re.findall(r"\\cite\{([^}]*)\}", text_no_cmt)),
        "ref": Counter(re.findall(r"\\(?:ref|eqref)\{([^}]*)\}", text_no_cmt)),
        "label": Counter(re.findall(r"\\label\{([^}]*)\}", text_no_cmt)),
        "cite_keys": Counter(
            k.strip()
            for grp in re.findall(r"\\cite\{([^}]*)\}", text_no_cmt)
            for k in grp.split(",")
            if k.strip()
        ),
        "numbers": Counter(re.findall(r"\b\d+(?:\.\d+)?%?", text_no_cmt)),
    }


def compare_files(before: Path, after: Path) -> int:
    b_inv = extract_invariants(before.read_text(encoding="utf-8"))
    a_inv = extract_invariants(after.read_text(encoding="utf-8"))
    print(f"=== 守恒性核对: {before.name} -> {after.name} ===")
    for key in ("cite_keys", "ref", "label", "numbers"):
        lost = b_inv[key] - a_inv[key]
        added = a_inv[key] - b_inv[key]
        if lost or added:
            print(f"[{key}] 减少: {dict(lost) if lost else '无'} | 新增: {dict(added) if added else '无'}")
        else:
            print(f"[{key}] 完全一致")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Read-only Chinese academic writing linter.")
    parser.add_argument("target", nargs="?", type=Path, help="Target .tex/.md/.txt file to lint")
    parser.add_argument("--compare", nargs=2, type=Path, metavar=("BEFORE", "AFTER"), help="Compare preserved citations/refs/labels/numbers")
    parser.add_argument("--intro", action="store_true", help="Enable strict Introduction checks (flag theorem/equation refs and dense literature-parade paragraphs)")
    parser.add_argument("--math", action="store_true", help="Enable strict math derivation/definition checks (lazy fillers, forward references, broken math phrasing)")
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
