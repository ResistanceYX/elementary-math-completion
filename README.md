# 初等数学补完计划 · Elementary Mathematics Completion Project

> 母项目"数学补完计划"的第一个子项目。母项目未立项期间，本项目独立运行。
> First sub-project of the parent "Mathematics Completion Project"; it runs independently until the parent is chartered.

## 纲领 · Charter

**补完可补者，标注不可补者。**

**Complete what can be completed; annotate what cannot.**

对初等数学版图中"散落、未成体系、可初等化"的板块进行体系化，并为每个板块给出闭合性分级与边界标注。

We systematize the scattered, non-canonical, elementary-accessible territories of mathematics, assigning each a closure level together with a boundary annotation.

## 什么是初等数学 · What Counts as Elementary

**工具判据（v0.2 定稿）**：陈述与证明（或其初等化重写）不依赖以下四种工具的任何数学内容——

1. 极限过程与无穷小分析；
2. 连续性、紧致性等拓扑与分析公理；
3. 超出数学归纳法的无穷构造；
4. 抽象代数结构作为推理依据。

凡符合判据者，无论是否已进入当代课程体系，均属初等数学。初等/高等边界随时代漂移，本计划以"**可初等化重写**"为归化标准。

**Tool criterion (v0.2, final)**: content whose statement and proof (or elementary rewriting) do not rely on (1) limits and infinitesimal analysis, (2) topological/analytic axioms, (3) infinite constructions beyond induction, or (4) abstract algebraic structures as grounds of inference. The elementary/higher boundary drifts with time; **elementary rewritability** is the rule of naturalization.

## 闭合分级 · Closure Levels

每个板块竣工时，必须在边界登记册中钉在且仅钉在一级。Each completed territory is pinned to exactly one level in the boundary register.

| 级别 Level | 含义 Meaning | 已例 Example |
|---|---|---|
| **L1** 分类闭合 taxonomic | 对象与问题类型已被完整分类 | — |
| **L2** 教程闭合 pedagogical | 公理—定理—方法—习题四级教材体系完备 | C4 平面解析几何、C5 初等计数 |
| **L3** 逻辑闭合 logical | 可判定或完备公理化（塔斯基意义），附证明出处 | C1 欧氏几何、C2 初等代数、C3 三角学 |
| **L4** 问题闭合 problem | 全部公开问题获解 | — |
| **∞** 不可闭合 unclosable | 附不可闭合性定理出处 | C0 初等算术（哥德尔 1931） |

## 分支台账 · Branch Ledger

### 已封闭分支（只登记，不再施工）· Closed Branches (register only)

| 编号 ID | 分支 Branch | 级别 Level | 裁决依据 Adjudication |
|---|---|---|---|
| C0 | 初等算术 Elementary arithmetic | ∞ | 哥德尔 1931 不完备定理；古德斯坦 1944 |
| C1 | 欧氏几何 Euclidean geometry | L3 | 塔斯基 1948/1951 |
| C2 | 初等代数 Elementary algebra | L3 | 塔斯基；赛登贝格；科恩；伽罗瓦 1832 |
| C3 | 三角学 Trigonometry | L3 | tan(x/2) 代换归约至塔斯基可判定的实闭域问题（本项目推断，登记册注明依据） |
| C4 | 平面解析几何 Plane analytic geometry | L2 | 已正典化 |
| C5 | 初等计数 Elementary enumeration | L2 | 已正典化 |

### 在施分支与候选池 · Active Branches and Candidate Pool

| 编号 ID | 分支 Branch | 状态 Status | 目标 Goal |
|---|---|---|---|
| B1 | 组合对策论 Combinatorial Game Theory | **首批施工** first construction site | L1–L2 |
| B2 | 迭代与递推 Iteration and Recurrence | 本阶段只测绘画边界 boundary mapping only | B 区 L2 + 边界图 |
| B3+ | 候选池 candidate pool | 未测绘 unsurveyed | 现代三角形几何 / 组合几何 / 初等概率基础 / 数学游戏与谜题谱系 |

## 仓库结构 · Repository Layout

```
├── 章程·Charter.md                    ← 最高准则，冲突时以纲领（§0）裁决
├── 交接文档·Handover Document.md
├── 封闭分支登记册·Registry of Closed Branches.md
└── 分支·Branches/
    ├── 组合对策论·Combinatorial Game Theory/
    │   ├── 测绘·Survey.md             ← 施工前必读
    │   └── 专著·Treatise/             ← 待建
    └── 迭代与递推·Iteration and Recurrence/
        └── 测绘·Survey.md
```

## 工作规范 · Working Rules

1. 文件夹与文件"中文·English"双语命名；每个文档中文、英文两个完整版本，中文在前；
2. 小分支文档置于其大分支文件夹内；C 系列封闭分支不建文件夹、不细化；
3. 引用纪律：定理标作者与年份；边界声明必须附定理出处；
4. 术语以章程附录中英对照为准；
5. 章程修订须记录版本号与理由。

## 相关链接 · Links

- 章程：[`章程·Charter.md`](./章程·Charter.md)
- 施工前必读（B1）：[`分支·Branches/组合对策论·Combinatorial Game Theory/测绘·Survey.md`](./分支·Branches/组合对策论·Combinatorial%20Game%20Theory/测绘·Survey.md)
