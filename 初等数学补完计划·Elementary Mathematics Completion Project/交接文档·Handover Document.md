# 交接文档 · Handover Document

> 2026-12-03 | 用途：开新对话恢复项目时，将本文件（连同项目压缩包或文件地图）提供给新会话，项目即可无缝接续。

---

# 中文版本

## 1. 项目一句话

**初等数学补完计划**（母项目"数学补完计划"的第一个子项目）：对初等数学版图中散落、未成体系、可初等化的板块进行体系化，为每个板块钉上闭合级别（L1 分类 / L2 教程 / L3 逻辑 / L4 问题 / ∞ 不可闭合）并绘制边界线。纲领：**补完可补者，标注不可补者。**

## 2. 当前状态（截至 2026-12-03）

| 事项 | 状态 |
|---|---|
| 章程 v0.2（含初等数学定义、闭合分级、双语与目录规范） | ✅ 完成 |
| 封闭分支登记册（C0 初等算术∞／C1 欧氏几何 L3／C2 初等代数 L3／C3 三角学 L3／C4 解析几何 L2／C5 初等计数 L2） | ✅ 完成，只登记不施工 |
| B1 组合对策论测绘 | ✅ 完成，**待施工（首批攻坚对象）** |
| B2 迭代与递推测绘 | ✅ 完成，本阶段只测绘画边界，施工留二批 |
| B1 专著初稿 | ⬜ 未开始——新会话的第一个任务 |
| 候选池 B3+（现代三角形几何／组合几何／初等概率基础／数学游戏谱系） | ⬜ 未测绘 |

## 3. 新会话的第一个任务

撰写 **B1 专著初稿 · 方法目录章第一节**。要求：

- 起手篇目：**镜像策略（Tweedledum–Tweedledee）**，配 Nim 变体例题；
- 每节按三步成文：方法陈述 → 经典例题 → 方法何时失效（失效分析是本教材区别于习题集的灵魂）；
- 产出路径：`分支·Branches/组合对策论·Combinatorial Game Theory/专著·Treatise/方法目录·Method Catalog.md`（新建，中英双语，中文在前）；
- 边界：只写无偏正规玩法；misère 与有偏各有专章安排，勿混入。

## 4. 文件地图

```
初等数学补完计划·Elementary Mathematics Completion Project/
├── 章程·Charter.md                    ← 最高准则，冲突时以纲领（§0）裁决
├── 交接文档·Handover Document.md      ← 本文件
├── 封闭分支登记册·Registry of Closed Branches.md
└── 分支·Branches/
    ├── 组合对策论·Combinatorial Game Theory/
    │   └── 测绘·Survey.md             ← 施工前必读：定理地图、方法候选、游戏谱系
    └── 迭代与递推·Iteration and Recurrence/
        └── 测绘·Survey.md             ← 二批再动
```

## 5. 工作规范速查（必须遵守）

1. 文件夹与文件"中文·English"双语命名；每个文档中文、英文两个完整版本，中文在前；
2. 小分支文档置于其大分支文件夹内；C 系列封闭分支不建文件夹、不细化；
3. 引用纪律：定理标作者与年份；边界声明必须附定理出处；
4. 术语以章程附录中英对照为准；
5. 章程修订须记录版本号与理由。

## 6. 关键判断与开放问题（新会话须知）

- **初等数学定义**采用工具判据（不依赖极限、连续性等分析公理、超出归纳法的无穷构造、抽象代数结构）＋"可初等化重写"归化标准；此为 v0.2 定稿，勿擅自改动，有异议先提出；
- **C3 三角学 L3 的论证是本项目的推断**（tan(x/2) 代换把一切恒等式归约到塔斯基可判定的实闭域问题），登记册已注明依据；若新会话发现反例，走章程修订流程；
- **母项目未立项**，本项目独立运行，目标不依赖母项目决议；
- 边界登记册目前为初稿，随 B1 施工逐步固化；
- B1 施工时"方法目录"与"游戏谱系"两章优先（缺口最大）；核心定理章大量引用 *Winning Ways* 与 *Lessons in Play*，避免重复造轮。

## 7. 给新会话的启动指令（可直接复制）

> 这是"初等数学补完计划"（见项目章程 v0.2 与交接文档）。请先阅读交接文档 §1–§6 与《分支·Branches/组合对策论·Combinatorial Game Theory/测绘·Survey.md》，然后从交接文档 §3 的任务开始：撰写 B1 专著"方法目录"章的镜像策略一节。全程遵守交接文档 §5 的工作规范。

---

# English Version

## 1. The Project in One Sentence

The **Elementary Mathematics Completion Project** (first sub-project of the parent "Mathematics Completion Project") systematizes the scattered, non-canonical, elementary-accessible territories of mathematics, pinning each to a closure level (L1 taxonomic / L2 pedagogical / L3 logical / L4 problem / ∞ unclosable) and mapping its boundaries. Charter: **complete what can be completed; annotate what cannot.**

## 2. Current Status (as of 2026-12-03)

| Item | Status |
|---|---|
| Charter v0.2 (definition of elementary mathematics, closure levels, bilingual and naming conventions) | ✅ done |
| Registry of Closed Branches (C0 arithmetic ∞ / C1 Euclidean geometry L3 / C2 elementary algebra L3 / C3 trigonometry L3 / C4 analytic geometry L2 / C5 enumeration L2) | ✅ done; register only, no construction |
| B1 Combinatorial Game Theory survey | ✅ done; **awaiting construction (first site)** |
| B2 Iteration and Recurrence survey | ✅ done; boundary mapping only this phase |
| B1 treatise draft | ⬜ not started—the new session's first task |
| Candidate pool B3+ (modern triangle geometry / combinatorial geometry / elementary probability / games and puzzles) | ⬜ unsurveyed |

## 3. First Task of the New Session

Draft **Section 1 of the method-catalog chapter of the B1 treatise**:

- Opening method: the **mirror strategy (Tweedledum–Tweedledee)**, with a Nim-variant example;
- Every section follows three steps: statement of the method → classical example → when the method fails (failure analysis is what distinguishes this treatise from an exercise book);
- Output path: `分支·Branches/组合对策论·Combinatorial Game Theory/专著·Treatise/方法目录·Method Catalog.md` (create; bilingual, Chinese first);
- Boundary: impartial games in normal play only; misère and partizan have their own chapters—do not mix them in.

## 4. File Map

```
初等数学补完计划·Elementary Mathematics Completion Project/
├── 章程·Charter.md                    ← supreme norm; the charter (§0) arbitrates conflicts
├── 交接文档·Handover Document.md      ← this file
├── 封闭分支登记册·Registry of Closed Branches.md
└── 分支·Branches/
    ├── 组合对策论·Combinatorial Game Theory/
    │   └── 测绘·Survey.md             ← read before construction
    └── 迭代与递推·Iteration and Recurrence/
        └── 测绘·Survey.md             ← phase two
```

## 5. Working Rules (Binding)

1. Bilingual "中文·English" naming for folders and files; every document contains two complete versions, Chinese first;
2. Sub-branch documents live inside the parent branch folder; series-C closed branches get no folders and no subdivision;
3. Citation discipline: every theorem carries author and year; every boundary claim carries a theorem reference;
4. Terminology follows the charter's bilingual glossary;
5. Charter revisions record version numbers and reasons.

## 6. Key Judgments and Open Issues

- The **definition of elementary mathematics** is the v0.2 tool criterion (no limits, no analytic axioms, no infinite constructions beyond induction, no abstract algebraic structures) plus elementary rewritability as the rule of naturalization; do not alter it unilaterally—raise objections first;
- The **L3 status of C3 trigonometry is the project's own inference** (the tan(x/2) substitution reduces all identities to Tarski-decidable real-closed-field questions), with the basis recorded in the registry; a counterexample triggers the revision process;
- The **parent project is not yet chartered**; this project runs independently;
- The boundary register is a draft, to be firmed up during B1 construction;
- For B1, prioritize the method catalog and the game genealogy (largest gaps); cite *Winning Ways* and *Lessons in Play* extensively rather than reinventing the wheel.

## 7. Boot Prompt for the New Session (copy-paste ready)

> This is the "Elementary Mathematics Completion Project" (see Charter v0.2 and the Handover Document). Please read §§1–6 of the Handover Document and `分支·Branches/组合对策论·Combinatorial Game Theory/测绘·Survey.md`, then begin the task in §3: draft the mirror-strategy section of the method-catalog chapter of the B1 treatise. Follow the working rules in §5 of the Handover Document throughout.
