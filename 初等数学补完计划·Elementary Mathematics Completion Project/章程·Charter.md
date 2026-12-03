# 初等数学补完计划 · 章程 v0.2

> v0.1（2026-12-03）起草 → v0.2（2026-12-03）修订：① 增补初等数学的明确定义；② 台账纳入已封闭分支，使谱系完整；③ 每个已封闭分支明确与高等数学的接轨；④ 确立双语命名与双语文档规范；⑤ 确立目录规范：小分支文档置于其大分支文件夹内，已封闭大分支不再细化小分支。

---

# 中文版本

## 0. 定位、纲领与初等数学的定义

### 0.1 使命与纲领

- **使命**：对初等数学版图中"散落、未成体系、可初等化"的板块进行体系化，并为每个板块给出闭合性分级与边界标注。
- **纲领**：**补完可补者，标注不可补者。**

### 0.2 初等数学的定义（v0.2 新增）

**主定义（工具判据）**：初等数学是陈述与证明（或其初等化重写）不依赖以下四种工具的任何数学内容——

1. 极限过程与无穷小分析；
2. 连续性、紧致性等拓扑与分析公理；
3. 超出数学归纳法的无穷构造；
4. 抽象代数结构（群、环、域的公理化理论）作为推理依据。

凡符合判据者，无论是否已进入当代课程体系，均属初等数学。

**动态边界条款**：初等/高等边界随时代漂移——微积分曾为前沿、今为工科基础，线性代数正在下沉。本计划承认漂移，并以"**可初等化重写**"为归化标准：一个高等结果若能被重写为满足上述判据的形式，其重写版本即取得初等数学籍。

**与台账的关系**：组合对策论、迭代理论等虽未进课堂，但符合判据，是初等数学的合法成员；反之，已进入课堂的内容（如极限初步）若依赖分析工具，不因入课堂而取得籍。

### 0.3 不做什么

- 不对已封闭分支（§2.1 C 系列）重复施工，只登记级别、裁决依据与接轨点；
- 不宣称补完哥德尔区域；
- 不以"出题集"代替体系。

## 1. 闭合分级标准

每个板块竣工时，必须在边界登记册中钉在且仅钉在一级：

- **L1 分类闭合**：对象与问题类型已被完整分类，不存在"未知的未知"；
- **L2 教程闭合**：公理—定理—方法—习题四级教材体系完备，新人可从零走到研究边界；
- **L3 逻辑闭合**：可判定或完备公理化（塔斯基意义上），须附证明出处；
- **L4 问题闭合**：全部公开问题获解；
- **∞ 不可闭合**：须附不可闭合性定理出处（如哥德尔不完备、Conway 的迭代不可判定性构造）。

## 2. 分支台账（谱系完整版）

### 2.1 已封闭分支（只登记，不再细化）

| 编号 | 分支 | 级别 | 裁决依据 | 与高等数学的接轨 |
|---|---|---|---|---|
| C0 | 初等算术 | ∞（不可闭合，已裁定） | 哥德尔 1931 不完备定理；古德斯坦 1944 给出初等真而系统内不可证的独立例 | 证明论与序数分析（根岑以 ε₀ 证 PA 无矛盾）；递归论；数理逻辑 |
| C1 | 欧氏几何 | L3 | 塔斯基 1948/1951：初等几何完备且可判定 | 变换群观点（克莱因埃尔朗根纲领）→ 群论与现代几何学；坐标化 → 代数几何；机器证明（吴文俊方法）→ 计算代数与 Gröbner 基 |
| C2 | 初等代数 | L3 | 实闭域理论完备可判定（塔斯基；赛登贝格；科恩给出判定程序）；根式可解性由伽罗瓦 1832 裁定 | 抽象代数（群论、域论、伽罗瓦理论）；不等式理论 → 凸分析与优化 |
| C3 | 三角学 | L3 | 经 tan(x/2) 代换，一切三角恒等式归约为实闭域上的多项式恒等式，从而可判定（塔斯基判定的推论） | 傅里叶分析；复分析（e^{ix} 将三角与指数一元化）；谱理论 |
| C4 | 平面解析几何 | L2 | 已正典化（教科书体系完备） | 线性代数（仿射变换、二次型与圆锥曲线分类）；微积分（切线、曲率、极值） |
| C5 | 初等计数（排列组合与二项式） | L2 | 已正典化 | 生成函数 → 组合数学研究前沿；渐近分析（解析组合学） |

细则见《封闭分支登记册·Registry of Closed Branches》。

### 2.2 在施分支与候选池

| 编号 | 分支 | 状态 | 目标 | 与高等数学的接轨 |
|---|---|---|---|---|
| B1 | 组合对策论 | 已测绘，首批施工 | L1–L2 | 超现实数 → 分析的基础构造；misère → 研究前沿 |
| B2 | 迭代与递推 | 已测绘，本批只测绘画边界 | B 区 L2 + 边界图 | 动力系统（费根鲍姆普适性）；不可判定性（Conway 1972/1987） |
| B3+ | 候选池 | 未测绘 | 待定 | 现代三角形几何 / 组合几何 / 初等概率基础 / 数学游戏与谜题谱系 |

## 3. 工作方法（三段式）

1. **测绘**：产出领域测绘文档——对象定义、历史语料、核心定理地图、开放问题、可判定性状态、接壤位置。验收标准：陌生人一小时内读懂版图。
2. **体系化**：按四模块撰写专著初稿——① 公理与定义 ② 核心定理 ③ 方法目录（灵魂模块）④ 问题图谱。
3. **边界固化**：更新边界登记册，逐板块钉级，附出处。

## 4. 文档与命名规范（v0.2 新增）

1. 文件夹与文件统一以"中文·English"双语命名；
2. 每个文档必须包含中文与英文两个完整版本，中文在前、英文在后；
3. 分支目录：小分支文档必须置于其所属大分支文件夹内；已封闭大分支（C 系列）不再细化小分支，统一登记于《封闭分支登记册》；
4. **引用纪律**：定理标作者与年份；边界声明必须附定理出处；
5. **术语纪律**：以本章程附录的中英术语对照为准。

## 5. 首个攻坚对象：组合对策论（验收标准）

- **范围**：二人零和完全信息组合博弈；正规玩法优先、misère 单列；无偏博弈至 Sprague–Grundy 完备理论；有偏博弈至 Conway 数与和博弈代数为止（再往外是接轨区）。
- **交付**：L1 分类（游戏谱系 + 问题类型谱系）、L2 教材初稿（四模块）、习题与解答。
- **明确排除**：具体博弈的计算求解攻关（复杂度警告区）、misère 统一代数前沿、与 AI 的交叉。

## 6. 治理与母项目占位

- 母项目"数学补完计划"未立项期间，本项目独立运行；本项目目标不得依赖母项目决议。
- 冲突裁决：纲领（§0）优先于一切后续文档。
- 章程修订须记录版本号与修订理由；纲领条款的修订须单独注明。

## 附录 · 中英术语对照

| 中文 | English |
|---|---|
| 初等数学 | elementary mathematics |
| 闭合级别 | closure level |
| 分类闭合 / 教程闭合 / 逻辑闭合 / 问题闭合 | taxonomic / pedagogical / logical / problem closure (L1–L4) |
| 不可闭合 | unclosable (∞) |
| 接轨区 | junction zone |
| 边界线 / 边界登记册 | boundary line / boundary register |
| 无偏博弈 / 有偏博弈 | impartial / partizan game |
| 正规玩法 / misère 玩法 | normal play / misère play |
| 析取和 | disjunctive sum |
| 最小除外数 | minimal excludant (mex) |
| 不动点 / 周期点 | fixed point / periodic point |
| 蛛网图 | cobweb diagram |
| 混沌 / 不可判定性 | chaos / undecidability |
| 完备性 / 可判定性 | completeness / decidability |

---

# English Version

## 0. Mission, Charter, and the Definition of Elementary Mathematics

### 0.1 Mission and Charter

- **Mission**: To systematize the scattered, non-canonical, elementary-accessible territories of mathematics, and to assign each territory a closure level together with a boundary annotation.
- **Charter**: **Complete what can be completed; annotate what cannot.**

### 0.2 Definition of Elementary Mathematics (added in v0.2)

**Primary definition (tool criterion)**: Elementary mathematics consists of all mathematical content whose statement and proof (or whose elementary rewriting) do not rely on the following four instruments—

1. Limit processes and infinitesimal analysis;
2. Topological and analytic axioms such as continuity and compactness;
3. Infinite constructions beyond mathematical induction;
4. Abstract algebraic structures (axiomatic theories of groups, rings, fields) as grounds of inference.

Whatever satisfies the criterion belongs to elementary mathematics, whether or not it appears in contemporary curricula.

**Dynamic boundary clause**: The elementary/higher boundary drifts with time—calculus was once frontier and is now engineering foundation; linear algebra is sinking into school. The Plan acknowledges the drift and adopts **elementary rewritability** as the rule of naturalization: if a higher result can be rewritten in a form satisfying the criterion, the rewritten version acquires elementary citizenship.

**Relation to the ledger**: Combinatorial game theory and the theory of iteration, though not taught in classrooms, satisfy the criterion and are legitimate members; conversely, curricular content that relies on analytic tools (e.g., an informal limit) does not acquire citizenship merely by being taught.

### 0.3 What We Do Not Do

- No re-construction of closed territories (series C in §2.1); only their level, adjudication, and junctions are registered;
- No claim to complete Gödelian regions;
- No exercise collections in place of systematic treatises.

## 1. Closure Levels

Every completed territory must be pinned to exactly one level in the boundary register:

- **L1 taxonomic closure**: objects and problem types are fully classified; no "unknown unknowns" remain;
- **L2 pedagogical closure**: a complete four-layer textbook system (axioms — theorems — methods — exercises) carries a beginner to the research boundary;
- **L3 logical closure**: decidable or complete axiomatization (in Tarski's sense), with proof references;
- **L4 problem closure**: all open problems solved;
- **∞ unclosable**: with a reference to the unclosability theorem (e.g., Gödel incompleteness; Conway's undecidability construction).

## 2. Branch Ledger (Full Genealogy)

### 2.1 Closed Branches (register only; no further subdivision)

| ID | Branch | Level | Adjudication | Junction with higher mathematics |
|---|---|---|---|---|
| C0 | Elementary arithmetic | ∞ (unclosable; adjudicated) | Gödel 1931 incompleteness; Goodstein 1944 exhibited an elementary true statement unprovable in PA | Proof theory and ordinal analysis (Gentzen's consistency of PA via ε₀); recursion theory; mathematical logic |
| C1 | Euclidean geometry | L3 | Tarski 1948/1951: elementary geometry complete and decidable | Transformation-group viewpoint (Klein's Erlangen program) → group theory and modern geometry; coordinatization → algebraic geometry; automated proving (Wu Wen-Tsun's method) → computational algebra and Gröbner bases |
| C2 | Elementary algebra | L3 | Real closed fields complete and decidable (Tarski; Seidenberg; Cohen's decision procedure); solvability by radicals settled by Galois 1832 | Abstract algebra (groups, fields, Galois theory); inequality theory → convex analysis and optimization |
| C3 | Trigonometry | L3 | Via the tan(x/2) substitution every trigonometric identity reduces to a polynomial identity over the reals, hence decidable (corollary of Tarski) | Fourier analysis; complex analysis (e^{ix} unifies trigonometry with exponentials); spectral theory |
| C4 | Plane analytic geometry | L2 | Canonized (textbook system complete) | Linear algebra (affine transformations; quadratic forms and the conic classification); calculus (tangents, curvature, extrema) |
| C5 | Elementary enumeration (permutations, combinations, binomial) | L2 | Canonized | Generating functions → the research frontier of combinatorics; asymptotic analysis (analytic combinatorics) |

Details: see *Registry of Closed Branches*.

### 2.2 Active Branches and Candidate Pool

| ID | Branch | Status | Goal | Junction with higher mathematics |
|---|---|---|---|---|
| B1 | Combinatorial game theory | Surveyed; first construction site | L1–L2 | Surreal numbers → foundational constructions of analysis; misère → research frontier |
| B2 | Iteration and recurrence | Surveyed; boundary mapping only this phase | Zone-B L2 + boundary map | Dynamical systems (Feigenbaum universality); undecidability (Conway 1972/1987) |
| B3+ | Candidate pool | unsurveyed | TBD | Modern triangle geometry / combinatorial geometry / elementary probability foundations / games and puzzles |

## 3. Method (Three Phases)

1. **Survey**: produce a survey document—object definitions, historical corpus, map of core theorems, open problems, decidability status, adjacent territories. Acceptance test: a stranger reads the map within one hour.
2. **Systematization**: draft the treatise in four modules—① axioms and definitions ② core theorems ③ method catalog (the soul) ④ problem atlas.
3. **Boundary fixation**: update the boundary register; pin every territory to a level with references.

## 4. Documentation and Naming Conventions (added in v0.2)

1. Folders and files are named bilingually, "中文·English";
2. Every document must contain two complete versions, Chinese first, English second;
3. Branch hierarchy: documents of a sub-branch must live inside its parent branch folder; closed major branches (series C) receive no further subdivision and are registered uniformly in the *Registry of Closed Branches*;
4. **Citation discipline**: every theorem carries author and year; every boundary claim carries a theorem reference;
5. **Terminology discipline**: the bilingual glossary in the Appendix is normative.

## 5. First Construction Site: Combinatorial Game Theory (Acceptance Criteria)

- **Scope**: two-player zero-sum perfect-information games; normal play primary with misère treated separately; impartial games through the complete Sprague–Grundy theory; partizan games through Conway's numbers and the algebra of sums (beyond lies the junction zone).
- **Deliverables**: L1 classification (game genealogy + problem-type genealogy), L2 treatise draft (four modules), exercises with solutions.
- **Explicit exclusions**: computational solving campaigns for specific games (complexity warning zone), the misère algebraic frontier, intersections with AI.

## 6. Governance and Parent-Project Placeholder

- Until the parent project "Mathematics Completion Project" is chartered, this project runs independently; its goals must not depend on parent-project resolutions.
- Conflict resolution: the charter (§0) takes precedence over all later documents.
- Revisions must record version numbers and reasons; revisions to charter clauses require separate annotation.

## Appendix · Bilingual Glossary

(See the Chinese version above; the Chinese column is normative.)
