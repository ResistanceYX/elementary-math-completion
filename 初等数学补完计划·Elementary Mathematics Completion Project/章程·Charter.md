# 初等数学补完计划 · 章程 v0.4

> v0.1（2026-12-03）起草 → v0.2（2026-12-03）修订：① 增补初等数学的明确定义；② 台账纳入已封闭分支，使谱系完整；③ 每个已封闭分支明确与高等数学的接轨；④ 确立双语命名与双语文档规范；⑤ 确立目录规范：小分支文档置于其大分支文件夹内，已封闭大分支不再细化小分支。  
> v0.3（2026-12-05）修订：① 评级必须绑定对象与范围，禁止把局部评级扩张为整支或 L4；② 回写 C0—C5 前辈工作补档已提出的总账校正；③ C3 的 L3 限定于有限单位圆代数片段；④ 允许 C 系列各设一个档案文件夹，但不重开基础教程施工；⑤ 登记 B1 九轮施工闭合及限定范围 L1／L2 通过。  
> v0.4（2026-12-05）修订：① 登记 B2 九轮施工闭合及限定范围 L1／L2 通过；② 将 B1 已完成的 L3-A-S、L3-A-S-G、UBD 三项局部 L3 成果接入总账，但不改授 B1 整支 L3 或 L4；③ 将 B3、B4、B5 分别登记为“双语测绘与核心文献已建立，待授权施工”，本轮不授级；④ B6 数学游戏与谜题谱系仍留在未测绘候选池。历史轮次记录不回写，纲领与初等数学的工具判据不变。  
> v0.3 (5 December 2026): scope every rating to a stated object; incorporate the corrections recorded in the C0—C5 archive supplements; restrict C3's L3 verdict to the finite unit-circle algebraic fragment; permit one archive folder per series-C branch without reopening textbook construction; and register B1's nine completed rounds and scoped L1/L2 pass.  
> v0.4 (5 December 2026): register B2's nine completed rounds and scoped L1/L2 pass; incorporate B1's completed scoped L3 results L3-A-S, L3-A-S-G, and UBD without awarding branch-wide L3 or L4; register B3, B4, and B5 separately as having bilingual surveys and core bibliographies, awaiting construction authorization and receiving no rating in this revision; and leave B6, games and puzzles, in the unsurveyed candidate pool. Historical round records are not rewritten, and the charter and tool criterion remain unchanged.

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

每项评级必须同时钉住**对象、范围、级别、裁决依据与核查日期**。同一分支的不同对象可以分别取得不同级别；不得把局部评级扩张为整支评级，也不得由 L1—L3 推出 L4：

- **L1 分类闭合**：指定对象与问题类型已有完整分类坐标、已知结果和未知项登记，不宣称整个学科不存在“未知的未知”；  
- **L2 教程闭合**：指定教程的公理—定理—方法—习题体系形成闭环，新人可从零走到明确标注的研究边界；既有正典已经完备的分支也可据此免于重写；  
- **L3 逻辑闭合**：明确界定的形式理论可判定或完备公理化（塔斯基意义上），须附证明出处，不得扩张到未指定的语言或全部高阶陈述；  
- **L4 问题闭合**：指定范围内的全部公开问题获解；
- **∞ 不可闭合**：须附不可闭合性定理出处（如哥德尔不完备、Conway 的迭代不可判定性构造）。

## 2. 分支台账（谱系完整版）

### 2.1 已封闭分支（只登记，不再细化）

| 编号 | 分支 | 级别 | 裁决依据 | 与高等数学的接轨 |
|---|---|---|---|---|
| C0 | 初等算术 | ∞（不可闭合，已裁定） | 哥德尔 1931 不完备定理；Goodstein 1944 证明序列终止定理，其在 PA 中不可证由 Kirby–Paris 1982 证明；Paris–Harrington 1977 是另一项独立结果 | 证明论与序数分析（Gentzen 1936 的 PA 一致性证明）；递归论；数理逻辑 |
| C1 | 欧氏几何 | L3，仅限塔斯基意义的一阶初等几何理论 | 塔斯基 1948/1951 的完备性与判定工作；不得扩张到所有高阶几何陈述 | 变换群观点；坐标化与代数几何；吴文俊的 Ritt 特征列／伪除法路线与 Gröbner 基路线分别登记 |
| C2 | 初等代数 | L3，仅限实闭域有序域一阶理论 | RCF 的完备、可判定与量词消去属于塔斯基—赛登贝格—科恩—柯林斯链条；根式可解性另属 Ruffini—Abel—Galois 链条，特殊高次方程仍可根式求解 | 抽象代数与伽罗瓦理论；实代数算法；不等式、凸分析与优化 |
| C3 | 三角学 | L3 仅保留给明确界定的有限单位圆代数片段 | 有限单位圆约束、固定整数线性角度组合与定义域明确的有理式可归约为 RCF；完整实正弦理论因可定义整数而不可判定，不能无条件继承 C2 的 L3 | 傅里叶分析；复分析；谱理论；模型论与受限解析函数 |
| C4 | 平面解析几何 | L2，基础教材正典不重写 | 坐标、直线、圆与二次曲线的教材正典完备；不推出整个坐标几何可判定或开放问题清零 | 线性代数；微积分；射影几何；实代数算法、数值稳健性与离散几何 |
| C5 | 初等计数 | L2，基础计数正典不重写 | 排列组合、双射、容斥、递推、形式生成函数与对称计数等基础正典已经成熟；不扩张为整个组合数学闭合 | 形式生成函数基础留在正典地图；奇点分析与系统渐近方法进入进阶接轨；概率与计数复杂性另行登记 |

细则见《封闭分支登记册·Registry of Closed Branches》。

### 2.2 B 系列施工台账与候选池

| 编号 | 分支 | 状态 | 目标 | 与高等数学的接轨 |
|---|---|---|---|---|
| B1 | 组合对策论 | 九轮教程施工闭合；后续局部 L3 成果已另册登记 | 冻结谱系与指定问题登记 L1 通过；四模块教程 L2 通过；L3-A-S、L3-A-S-G、UBD 仅获局部 L3；整支 L3 与 L4 均未授予 | 超现实数、完整 loopy／无限理论、深入温度理论与 misère 统一代数仍为接轨区 |
| B2 | 迭代与递推 | 九轮施工闭合，完整包与短路径兼容包验收通过 | 冻结的 I01—I26 谱系与 P01—P12 问题登记 L1 通过；指定教程链 L2 通过；L3、L4 未授予 | 动力系统、实分析、算法复杂性与逻辑可判定性仍为接轨区 |
| B3 | 现代三角形几何 | 双语测绘与核心文献已建立，待授权施工 | T01—T08 版图和后续 L1／L2／局部 L3 候选闸门已列；本轮不授级 | 射影与代数几何、实代数判定、符号计算和形式化 |
| B4 | 组合几何 | 双语测绘与核心文献已建立，待授权施工 | CG01—CG08 版图和证据分层已列；本轮不授级 | 离散与计算几何、代数与概率方法、 Ramsey 理论、实代数与形式化 |
| B5 | 初等概率基础 | 双语测绘与核心文献已建立，待授权施工 | EP01—EP08 版图及有限核心／测度论／概率逻辑边界已列；本轮不授级 | 测度论、随机过程、极限定理和概率逻辑 |
| B6 | 数学游戏与谜题谱系 | 未测绘候选；不自动启动 | 待定 | 待定 |

## 3. 工作方法（三段式）

1. **测绘**：产出领域测绘文档——对象定义、历史语料、核心定理地图、开放问题、可判定性状态、接壤位置。验收标准：陌生人一小时内读懂版图。
2. **体系化**：按四模块撰写专著初稿——① 公理与定义 ② 核心定理 ③ 方法目录（灵魂模块）④ 问题图谱。
3. **边界固化**：更新边界登记册，逐板块钉级，附出处。

## 4. 文档与命名规范（v0.2 新增）

1. 文件夹与文件统一以"中文·English"双语命名；
2. 每个文档必须包含中文与英文两个完整版本，中文在前、英文在后；
3. 分支目录：小分支文档必须置于其所属大分支文件夹内；C 系列不再细化小分支，但可以各设一个档案文件夹，只放《简要说明》《测绘》《专著与原始文献》，用于保存已经完成的前辈工作补档，不重开基础教程施工；
4. **引用纪律**：定理标作者与年份；边界声明必须附定理出处；
5. **术语纪律**：以本章程附录的中英术语对照为准。

## 5. 首个攻坚对象：组合对策论（验收标准与闭合结果）

- **范围**：二人零和完全信息组合博弈；正规玩法优先、misère 单列；无偏博弈至 Sprague–Grundy 完备理论；有偏博弈至 Conway 数与和博弈代数为止（再往外是接轨区）。
- **交付**：L1 分类（游戏谱系 + 问题类型谱系）、L2 教材初稿（四模块）、习题与解答。
- **明确排除**：具体博弈的计算求解攻关（复杂度警告区）、misère 统一代数前沿、与 AI 的交叉。
- **闭合结果（2026-12-05 登记）**：九轮施工闭合；G01—G16、D7-A、Q01—Q12 等冻结对象达到限定范围 L1，四模块教程达到 L2。最终交付为 18 份 Markdown、8 个独立验算程序及 46 道双语习题解答。开放问题、预印本和有限计算状态均不因此升级；依据为 B1《全书复核与边界固化》。2026-12-05 另立的《未来工作与新对话任务书》只是后续研究规格，不计入上述 26 份正式交付，不预授 L3、L4 或原创性结论。
- **后续局部 L3 登记（2026-12-05 增补）**：固定有限减法集游戏的 Grundy 层级一阶理论（L3-A-S）、其实际解释的一元 Grundy 函数符号及任意有限嵌套项扩张（L3-A-S-G），以及一致有界深度的 LIA 可定义无偏博弈完整一阶理论（UBD），已由[《局部 L3 成果登记》](分支·Branches/组合对策论·Combinatorial%20Game%20Theory/局部L3成果登记·Scoped%20L3%20Results%20Register.md)统一登记。授级依据是覆盖各自全部合法句子的一般证明，不是有限回归次数；九轮冻结的 26 份文件保持原样。这些局部结果不推出 B1 整支 L3、L4、外部独立审稿或学界原创性。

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

Every rating must bind its **object, scope, level, adjudication evidence, and verification date**. Different objects in one branch may receive different levels. A scoped verdict must not be expanded to the whole branch, and L1—L3 do not imply L4:

- **L1 taxonomic closure**: the specified objects and problem types have explicit classification coordinates and registers of known results and unknown items; it does not assert that the whole discipline has no “unknown unknowns”;  
- **L2 pedagogical closure**: the specified four-layer treatise (axioms—theorems—methods—exercises) forms a closed chain carrying a beginner to an explicitly marked research boundary; a branch with an adequate existing canon may also use L2 to avoid redundant rewriting;  
- **L3 logical closure**: an explicitly delimited formal theory is decidable or completely axiomatized (in Tarski's sense), with proof references; the verdict does not extend to unspecified languages or all higher-order statements;  
- **L4 problem closure**: every open problem in the specified scope has been solved;
- **∞ unclosable**: with a reference to the unclosability theorem (e.g., Gödel incompleteness; Conway's undecidability construction).

## 2. Branch Ledger (Full Genealogy)

### 2.1 Closed Branches (register only; no further subdivision)

| ID | Branch | Level | Adjudication | Junction with higher mathematics |
|---|---|---|---|---|
| C0 | Elementary arithmetic | ∞ (unclosable; adjudicated) | Gödel 1931 incompleteness; Goodstein proved his termination theorem in 1944 and Kirby–Paris proved its PA-unprovability in 1982; Paris–Harrington 1977 is a separate independence result | Proof theory and ordinal analysis (Gentzen's 1936 consistency proof for PA); recursion theory; mathematical logic |
| C1 | Euclidean geometry | L3, only for Tarski's first-order elementary geometry | Tarski's 1948/1951 completeness and decision work; no extension to all higher-order geometric statements | Transformation groups; coordinatization and algebraic geometry; Wu's Ritt-characteristic-set/pseudo-division route and Gröbner bases are registered separately |
| C2 | Elementary algebra | L3, only for the first-order theory of real-closed ordered fields | RCF completeness, decidability, and quantifier elimination belong to the Tarski–Seidenberg–Cohen–Collins chain; solvability by radicals belongs separately to Ruffini–Abel–Galois, and special higher-degree equations remain solvable by radicals | Abstract algebra and Galois theory; real-algebraic algorithms; inequalities, convex analysis, and optimization |
| C3 | Trigonometry | L3 retained only for the explicitly delimited finite unit-circle algebraic fragment | Finite unit-circle constraints, fixed integer-linear angle combinations, and domain-specified rational expressions reduce to RCF; the full real theory with sine is undecidable because it defines the integers and cannot inherit C2's L3 unconditionally | Fourier analysis; complex analysis; spectral theory; model theory and restricted analytic functions |
| C4 | Plane analytic geometry | L2, no rewriting of the basic textbook canon | The textbook canon for coordinates, lines, circles, and conics is complete; this does not make all coordinate geometry decidable or eliminate open problems | Linear algebra; calculus; projective geometry; real-algebraic algorithms, numerical robustness, and discrete geometry |
| C5 | Elementary enumeration | L2, no rewriting of the basic enumeration canon | The basic canon—including permutations, combinations, bijections, inclusion–exclusion, recurrence, formal generating functions, and symmetry counting—is mature; this is not closure of all combinatorics | Basic formal generating functions remain in the canon; singularity analysis and systematic asymptotics are advanced junctions; probability and counting complexity are registered separately |

Details: see *Registry of Closed Branches*.

### 2.2 Series B Construction Ledger and Candidate Pool

| ID | Branch | Status | Goal | Junction with higher mathematics |
|---|---|---|---|---|
| B1 | Combinatorial game theory | Nine treatise-construction rounds closed; later scoped L3 results registered separately | Scoped L1 pass for the frozen taxonomy and problem register; L2 pass for the four-module treatise; L3-A-S, L3-A-S-G, and UBD receive only scoped L3; neither branch-wide L3 nor L4 is awarded | Full surreal numbers, general loopy/infinite theory, advanced temperature theory, and unified misère algebra remain junction zones |
| B2 | Iteration and recurrence | Nine construction rounds closed; complete and short-path packages accepted | Scoped L1 pass for frozen I01—I26 and P01—P12; L2 pass for the designated treatise chain; neither L3 nor L4 awarded | Dynamical systems, real analysis, algorithmic complexity, and logical decidability remain junction zones |
| B3 | Modern triangle geometry | Bilingual survey and core bibliography established; awaiting construction authorization | T01—T08 map and later L1/L2/scoped-L3 gates stated; no rating in this revision | Projective and algebraic geometry, real-algebraic decision methods, symbolic computation, and formalization |
| B4 | Combinatorial geometry | Bilingual survey and core bibliography established; awaiting construction authorization | CG01—CG08 map and evidence tiers stated; no rating in this revision | Discrete and computational geometry, algebraic and probabilistic methods, Ramsey theory, real algebra, and formalization |
| B5 | Elementary probability foundations | Bilingual survey and core bibliography established; awaiting construction authorization | EP01—EP08 map and finite-core/measure-theory/probability-logic boundaries stated; no rating in this revision | Measure theory, stochastic processes, limit theorems, and probabilistic logic |
| B6 | Genealogy of mathematical games and puzzles | Unsurveyed candidate; no automatic start | TBD | TBD |

## 3. Method (Three Phases)

1. **Survey**: produce a survey document—object definitions, historical corpus, map of core theorems, open problems, decidability status, adjacent territories. Acceptance test: a stranger reads the map within one hour.
2. **Systematization**: draft the treatise in four modules—① axioms and definitions ② core theorems ③ method catalog (the soul) ④ problem atlas.
3. **Boundary fixation**: update the boundary register; pin every territory to a level with references.

## 4. Documentation and Naming Conventions (added in v0.2)

1. Folders and files are named bilingually, "中文·English";
2. Every document must contain two complete versions, Chinese first, English second;
3. Branch hierarchy: documents of a sub-branch must live inside its parent branch folder. Series-C branches receive no further subdivision, but each may have one archive folder containing only its *Brief Overview*, *Survey*, and *Monographs and Primary Sources*. These folders preserve completed predecessor-work documentation and do not reopen basic textbook construction;
4. **Citation discipline**: every theorem carries author and year; every boundary claim carries a theorem reference;
5. **Terminology discipline**: the bilingual glossary in the Appendix is normative.

## 5. First Construction Site: Combinatorial Game Theory (Acceptance Criteria and Closure Result)

- **Scope**: two-player zero-sum perfect-information games; normal play primary with misère treated separately; impartial games through the complete Sprague–Grundy theory; partizan games through Conway's numbers and the algebra of sums (beyond lies the junction zone).
- **Deliverables**: L1 classification (game genealogy + problem-type genealogy), L2 treatise draft (four modules), exercises with solutions.
- **Explicit exclusions**: computational solving campaigns for specific games (complexity warning zone), the misère algebraic frontier, intersections with AI.
- **Closure result (registered 5 December 2026)**: nine construction rounds are closed. The frozen objects G01—G16, D7-A, and Q01—Q12 achieve scoped L1, and the four-module treatise achieves L2. The final delivery contains 18 Markdown documents, 8 independent-check programs, and bilingual solutions to 46 exercises. Open, preprint, and finite-computation statuses are not upgraded by this verdict; the controlling record is B1's *Whole-Book Review and Boundary Freeze*. The separately dated *Future Work and New-Session Brief* of 5 December 2026 is only a later research specification: it is outside the 26-file formal delivery and grants no L3, L4, or originality claim.
- **Later scoped L3 register (added 5 December 2026)**: the first-order theory of Grundy strata for a fixed finite subtraction game (L3-A-S), its expansion by an actually interpreted unary Grundy-function symbol and arbitrary finite nested terms (L3-A-S-G), and the complete first-order theory of LIA-definable impartial games of uniformly bounded depth (UBD) are consolidated in the [*Scoped L3 Results Register*](分支·Branches/组合对策论·Combinatorial%20Game%20Theory/局部L3成果登记·Scoped%20L3%20Results%20Register.md). Each rating rests on a general proof covering every legal sentence in its stated language, not on a finite regression count. The 26 frozen Round-9 files remain unchanged. These local results imply neither branch-wide L3 nor L4, external independent review, or priority in the literature.

## 6. Governance and Parent-Project Placeholder

- Until the parent project "Mathematics Completion Project" is chartered, this project runs independently; its goals must not depend on parent-project resolutions.
- Conflict resolution: the charter (§0) takes precedence over all later documents.
- Revisions must record version numbers and reasons; revisions to charter clauses require separate annotation.

## Appendix · Bilingual Glossary

(See the Chinese version above; the Chinese column is normative.)
