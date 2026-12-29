# Academic Writing Skills (`zh-academic-writing` & `en-academic-writing`)

**面向 SCI / 顶刊与学位论文的中英文学术写作、语法精修、嵌套逻辑构建与去 AI 腔双语技能套件（`v2.5.0`）**

> *A bilingual (Chinese & English) academic writing, grammar proofing, nested-logic synthesis, and scholarly de-AI skill suite built for Codex, Claude Code, and Google Antigravity.*

---

## 为什么这套技能比通用“去 AI 润色”更强？

绝大多数润色工具停留在“替换同义词、删去几个 AI 高频词”，却经常留下**缺主语、句式杂糅、长难句坍塌、中英文标点串用、文献流水账、循环论证、创新点拿数据集充数、附录敷衍跳步**等真正会被顶刊审稿人一票否决的问题。

本套件强制先过 **Pass 0（章节定位 + 嵌套逻辑树 + 详略裁剪）** 与 **语法/主干/标点硬门禁**，再进入术语查证、六类 AI 词汇清洗与作者声音对齐：

- **八遍顶刊审校流程（8-Pass Top-Journal Protocol）**：按“章节规范 → 嵌套逻辑与多文献聚类 → 无循环论证 → 段落首尾与 Given–New 衔接 → 语法与显式主语清零 → 语序与长难句拆分 → 术语查证与 AI 词汇清洗 → 标点国标/引文/LaTeX 守恒”逐层把关。
- **五类分章节独立规范（`section-guides.md`）**：明确区分 **摘要 / 引言 / 正文推导与附录（附录执行与正文推导完全一致的严谨度）/ 实证分析 / 总结与展望**。
- **三篇及以上文献强制聚类与嵌套逻辑（`nested-logic-and-journal-craft.md`）**：杜绝“A 做了 X；B 做了 Y；C 做了 Z”的流水账，要求简写贡献、整合局限、大逻辑套小逻辑，并在引言中**禁堆具体定理编号、禁把数据集/实验当创新点**。
- **中文 AI 词汇六大类定义与“删壳还实”三步法（`zh-academic-writing`）**：按病因系统拦截 ① 英文直译学术壳（如 `缺口 / 图景 / 范式 / 视角下`）、② 伪深度拔高词、③ 互联网/汇报黑话（如 `闭环 / 抓手 / 赋能 / 口径 / 凝练 / 依托`）、④ 空壳动词与翻译腔、⑤ 机械结构壳、⑥ 模糊程度与无证强断言；并内置**作者声音保护规则**，避免过度压缩成冷硬电报体。
- **中英文标点防干扰矩阵**：严格区分 **GB/T 15834—2011**（中文单层转折/因果/递进不用分号，优先逗号/句号）与 **Purdue OWL / CMOS**（英文独立分句间用 `; however,` 或 `. However,`，严禁 `, however,` 逗号粘连）。
- **只读诊断与 LaTeX 守恒核验脚本**：自带 `zh_academic_lint.py` 与 `en_academic_lint.py`，支持 `--intro` 严格引言检查与 `--compare` 前后版本 `\cite{}` / `\ref{}` / `\label{}` / 数值守恒校验，绝不篡改公式、数据或引文键。

---

## 目录结构

```text
academic-writing-skills/
├── zh-academic-writing/
│   ├── SKILL.md                                    # 中文 8-Pass 主指令 (v2.5.0)
│   ├── references/
│   │   ├── section-guides.md                       # 摘要/引言/正文推导与附录/实证/结论五类规范
│   │   ├── math-derivations-and-definitions.md     # 数学推导与“定义—性质”专册（DAG 无环/详略裁剪）
│   │   ├── nested-logic-and-journal-craft.md       # 嵌套逻辑、多文献聚类、引言零定理编号、作者声音对齐
│   │   ├── grammar-and-syntax.md                   # 现代汉语语法、紧缩主干法、病句清零、多项定状语、“的/地/得”
│   │   ├── lexicon-and-terminology.md              # 术语查证四步法、AI 词汇六大类定义与“删壳还实”替代
│   │   ├── discourse-and-paragraphs.md             # 长难句拆分、段首段尾职能、无循环论证结构
│   │   └── standards-and-latex.md                  # GB/T 7713.2 / 15834 / 15835 与中英文标点对照、LaTeX 安全
│   └── scripts/
│       └── zh_academic_lint.py                     # 只读中文诊断脚本（含 --intro 与 --compare）
├── en-academic-writing/
│   ├── SKILL.md                                    # English 8-Pass Master Protocol (v2.5.0)
│   ├── references/
│   │   ├── section-guides.md                       # Abstract / Intro / Theory & Appendix / Empirical / Conclusion
│   │   ├── math-derivations-and-definitions.md     # Formal math & Definition-Property DAG guide
│   │   ├── nested-logic-and-journal-craft.md       # 3+ citation clustering, deletion test, reviewer-grade habits
│   │   ├── grammar-and-syntax.md                   # Articles, tense, agreement, that/which, modifiers, punctuation
│   │   ├── cohesion-and-sentences.md               # Gopen & Swan, Williams & Bizup, Pinker, Sainani, Swales CARS
│   │   └── lexicon-hedging-deai.md                 # Terminology lock, Academic Phrasebank, hedging, AI-tell blacklist
│   └── scripts/
│       └── en_academic_lint.py                     # Read-only English linter (with --intro and --compare)
├── .github/CODEOWNERS                              # Exclusive ownership: * @MBMPER
├── CONTRIBUTING.md                                 # Owner-maintained notice
├── LICENSE                                         # All Rights Reserved (Proprietary)
└── README.md
```

---

## 安装与使用（Codex / Antigravity / Claude Code）

将 `zh-academic-writing/` 与 `en-academic-writing/` 放入你本地 Agent 的 `skills/` 目录即可自动发现：

- **Codex**：`~/.codex/skills/`
- **Google Antigravity**：`~/.gemini/config/skills/`（或通过 `~/.gemini/config/skills.json` 挂载 `~/.codex/skills`）
- **Claude Code**：`~/.claude/skills/`

### 诊断脚本用法

```bash
# 中文论文常规审查
python zh-academic-writing/scripts/zh_academic_lint.py paper.tex

# 中文引言严格审查（额外检测具体定理/公式编号、文献密集长段、创新点混入数据集）
python zh-academic-writing/scripts/zh_academic_lint.py --intro section_01.tex

# 中文正文推导与定义严格审查（检测偷懒跳步词、前向循环引用、推导语病）
python zh-academic-writing/scripts/zh_academic_lint.py --math section_02.tex

# 改写前后引用键、标签与数值守恒核验
python zh-academic-writing/scripts/zh_academic_lint.py --compare before.tex after.tex

# 英文论文审查（支持 --intro 与 --compare）
python en-academic-writing/scripts/en_academic_lint.py --intro intro.tex
```

---

## 版权与维护声明 / Copyright & Ownership

**Copyright © 2026 Haoyu Chen (`@MBMPER`). All Rights Reserved.**

- 本仓库内容为作者个人原创版权作品，详见 [LICENSE](./LICENSE)。
- 未经作者书面许可，**严禁**任何个人或组织对本仓库内容进行修改、衍生改编、二次分发、商业使用或重新发布。
- 本仓库**仅由作者 `@MBMPER` 本人维护与改进**，不接受外部提交、合并请求（PR）或协作者修改，详见 [CONTRIBUTING.md](./CONTRIBUTING.md)。
