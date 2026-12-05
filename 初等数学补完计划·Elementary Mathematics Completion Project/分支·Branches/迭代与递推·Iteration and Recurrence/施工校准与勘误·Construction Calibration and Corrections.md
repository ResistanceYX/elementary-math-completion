# B2 施工校准与勘误·Construction Calibration and Corrections

## 中文版

### 0. 文档状态

- **分支**：B2《迭代与递推·Iteration and Recurrence》。
- **轮次**：第 1 轮施工。
- **校准日期**：2026-12-05。
- **效力**：冻结本轮采用的适用范围、证据口径与旧《测绘》勘误；只作用于 B2 新档案，不回改旧《测绘》、章程、登记册、B1 或其他分支。
- **当前成熟度**：在施分支。本轮完成不授予 B2 的 L1、L2、L3 或 L4。
- **与旧文件的关系**：旧《测绘》v1.1 保留为历史底稿；新正文与本文件冲突时，以本文件的校准口径为施工约束，并在后续修订记录中留下变更理由。

### 1. 适用范围冻结

#### 1.1 默认核心模型

B2 的默认核心是**离散时间、确定性、可精确编码**的迭代与递推。一阶迭代写为

\[
x_{n+1}=f(x_n),\qquad x_n\in S,
\]

高阶递推先改写为具有明确记忆状态的单步转移。每个问题必须说明状态空间、时间指标、初始数据、转移是否处处有定义，以及数据如何精确表示；不能只给一个公式便默认其余条件。

优先研究下列对象：

1. 有限集合上的自映射及其函数图；
2. 整数、有限剩余类和有限整数向量上的精确转移；
3. 有理数或有限元组上的精确运算，但每一步的表示和可计算性必须明确；
4. 可有限描述的递推恒等式、有限分案、良基集合上的严格下降；
5. 不变量、单调量、半不变量、势函数、伸缩求和、换元与共轭等方法，且各自标明模型和失效条件。

部分映射、会停止的机器和可能无定义的递推必须单列：到达无定义状态是一种结局，不得悄悄从轨道中删除。浮点轨迹、图像和有限枚举只提供各自层级的证据，不自动成为关于精确轨道或全称命题的证明。

#### 1.2 四层施工范围

| 层 | 内容 | 施工方式 |
|---|---|---|
| 核心层 | 有限状态、整数与模、精确递推、有限算法、有限步估计、良基终止性及方法目录 | 逐轮写定义、定理、证明、例题、失效分析和习题解答 |
| 最小正典接口 | 线性递推与特征方程、形式生成函数、有限差分、Josephus 类经典解 | 不重复重写成熟教材；只登记定义、标准结论、前置依赖和可靠书目，补足本教程自洽所需接口 |
| 接轨区 | 实轨道极限、导数判别、实数完备性、完整 Banach 不动点定理、连续区间 Sharkovskii 理论、拓扑混沌、Feigenbaum 普适性、系统渐近理论、复迭代与测度论 | 标明假设、出处和用途；不冒充严格初等核心，不因“直观”或“本科已教”而归化 |
| 警示与逻辑边界 | Cauchy 函数方程的正则性分界、Conway 一般化迭代、FRACTRAN、Gödel／Goodstein 型边界 | 精确限定对象和形式系统；不把特例、一般化或元数学结论互相转移 |

“初等”与“研究前沿”是两个独立坐标：前者按章程的工具判据，后者按问题是否解决及其难度。不得用“只需中学语言”“证明很短”或“图能画出来”替代工具审查。

#### 1.3 准入路由

任何准备进入核心正文的结果，依次通过以下检查：

1. **对象**：状态、初始值、时间范围、部分性和结局规则是否明确？
2. **编码**：输入、常数、运算与比较是否能按题意精确表示？若不能，是否应列入接轨区或仅作非构造性理论？
3. **量词**：结论是关于一个有限实例、一个有限参数范围，还是全部输入？数值轨迹和图示属于哪一层？
4. **工具**：陈述和证明是否使用极限、连续性或完备性、超出归纳法的无穷构造，或以抽象代数结构作为推理依据？
5. **来源与状态**：书目是否核到适当层级？一般证明、精确有限计算、浮点实验、外部计算机辅助证明、预印本主张和开放状态是否分开？

只有对象与证明均通过审查的片段才可进入核心。一个高等定理含有初等片段，不等于整个定理已经初等化。

### 2. 三条最小判别命题

以下命题只用于校准边界，不代替第 2—6 轮的系统定义、方法单元或习题体系。

#### 命题 C1：有限状态最终周期

**模型与假设**：\(S\) 是恰有 \(m\) 个元素的有限集合，\(f:S\to S\) 处处有定义，\(x_0\in S\)，且 \(x_{n+1}=f(x_n)\)。

**结论**：存在 \(\mu\ge 0\) 和 \(\lambda\ge 1\)，使得 \(\mu+\lambda\le m\) 且

\[
x_{\mu+\lambda}=x_\mu.
\]

因此从第 \(\mu\) 项起轨道进入长度整除 \(\lambda\) 的循环；取首次重复对应的最小指标，可得到尾长和最小周期。

**证明**：考察 \(x_0,\ldots,x_m\)。这 \(m+1\) 项属于 \(m\) 元集合，必有 \(0\le i<j\le m\) 使 \(x_i=x_j\)。令 \(\mu=i\)、\(\lambda=j-i\)，则 \(\mu+\lambda=j\le m\)。对其后各步反复应用 \(f\)，轨道进入循环。首次重复给出最小参数。证明只用有限鸽巢原理和归纳，没有使用极限或完备性。

**不可推出项**：本命题不给出大状态空间上的实用算法，不证明 Floyd 或 Brent 算法的全部正确性，也不说明非有限状态轨道必周期。

#### 命题 C2：给定不动点时的有限步压缩误差

**模型与假设**：设 \(D\subseteq\mathbb Q\) 是明确给定的集合，\(f:D\to D\)，初始值 \(x_0\in D\)，轨道按 \(x_{n+1}=f(x_n)\) 生成。已经给定一点 \(x_*\in D\)，满足 \(f(x_*)=x_*\)；另有有理常数 \(q\in\mathbb Q\)，\(0\le q<1\)，并且对所有 \(x\in D\)，

\[
|f(x)-x_*|\le q|x-x_*|.
\]

这里的不动点存在性是假设，不是由压缩不等式推出的结论。

**结论**：对每个自然数 \(n\)，

\[
|x_n-x_*|\le q^n|x_0-x_*|.
\]

**证明**：\(n=0\) 时显然。若不等式对 \(n\) 成立，则由压缩假设和 \(0\le q\) 得

\[
|x_{n+1}-x_*|
\le q|x_n-x_*|
\le q^{n+1}|x_0-x_*|.
\]

数学归纳法完成证明。

**不可推出项**：该有限步估计本身不证明不动点存在，不证明实数或一般度量空间中的收敛，也不等于完整 Banach 不动点定理。若以后写出 \(n\to\infty\) 的结论，必须另列极限和完备性工具，转入接轨区。

#### 命题 C3：有限有序状态上的单调稳定

**模型与假设**：\(S\) 是有限全序集，轨道 \(x_0,x_1,\ldots\) 全部属于 \(S\)，并且 \(x_n\le x_{n+1}\) 对所有 \(n\) 成立。

**结论**：轨道最终恒定。

**证明**：每次严格上升都会经过 \(S\) 中一个此前未达到的新值；这种严格上升至多发生 \(|S|-1\) 次。最后一次严格上升之后只能持续取等号，故轨道最终恒定。证明使用有限性和归纳，而非实数单调有界准则。

**失效警示**：有理轨道 \(x_n=1-\frac1{n+1}\) 严格递增且有界，却永不最终恒定。因此“有限全序集”或“明确有界的整数区间”等离散假设不能无声地推广为一般有理数或实数轨道；实数上的收敛结论还须另用完备性。

### 3. 旧《测绘》勘误登记

下表是新档案必须采用的修正口径。编号只表示本次校准条目，不是数学定理编号。

| 编号 | 旧表述或其问题 | 处置与新口径 |
|---|---|---|
| B2-E01 | 范围笼统写成“实数与整数轨道”，容易使实分析内容默认进入核心。 | **限缩**：默认核心为可精确编码的离散对象。实数可在有限不等式或明确符号数据中出现，但涉及任意实函数、极限或完备性的理论列入接轨区。 |
| B2-E02 | A 区“不施工、只登记”可能使教程前置知识断裂。 | **限缩**：不重复撰写成熟正典，但第 2 轮必须给出最小定义、标准结论、依赖关系和文献接口；不能只写主题名称。 |
| B2-E03 | 把蛛网图和 \(|f'(x_*)|<1\) 局部收敛及其“初等证明”放入核心。 | **移至接轨区**：标准论证涉及导数及相应的分析工具；蛛网图只是可视化。核心仅保留另行陈述并证明的有限步不等式或离散稳定结论。 |
| B2-E04 | 把实数“单调有界准则”直接用于初等核心。 | **移至接轨区**：实数结论依赖完备性。有限全序集或明确有限整数范围内的稳定可另证，如 C3；不得推广到一般有理或实轨道。 |
| B2-E05 | “Sharkovskii 定理的陈述与核心论证均可初等化。” | **移至接轨区**：完整定理以连续区间映射为对象。已核读的 Burns–Hasselblatt 作者稿明确把介值定理用于区间覆盖和不动点引理；“直接”“短”不等于满足章程工具判据。有限图引理可另立初等片段，但不能反推完整定理已初等化。 |
| B2-E06 | “Li–Yorke 1975 使 Sharkovskii 定理闻名”被写成单一历史线。 | **限缩**：分别登记 Sharkovskii 1964、Li–Yorke 1975 及后续证明。Li–Yorke 论文不仅包含周期三特例，还讨论混沌；不得把两篇论文当作同一结果或抹平先后关系。 |
| B2-E07 | 把压缩思想称为“Banach 不动点定理的离散影子”后放入核心。 | **拆分**：C2 的有限步误差估计可入核心；完整不动点存在、唯一和极限收敛定理列入分析接轨区。 |
| B2-E08 | 不变量、单调量、半不变量被笼统列为通用技巧。 | **保留并规范化**：每种方法按“方法陈述→经典例题→何时失效”撰写，明确状态、行动或转移规则；不把名字相同的量当作跨模型自动有效。 |
| B2-E09 | Feigenbaum“1975–78 提出”和 Lanford 1982 证明被压成一句，证据类型不清。 | **拆分并保留接轨**：分别登记 Feigenbaum 1978、1979 和 Lanford 1982。后者按外部计算机辅助证明记录，不因使用计算而归入本项目自己的有限验算。 |
| B2-E10 | 符号动力学、混沌、非线性递推渐近理论只按“难”处理。 | **保留接轨但改理由**：依据是拓扑、分析或无穷对象工具，而不是教学难度。有限字符串和有限有向图上的片段可另行审查。 |
| B2-E11 | “一般迭代问题的不可判定性有定理保证。” | **限缩**：Conway 1972 针对其明确的一般化问题类给出不可判定性；不能推出所有迭代问题不可判定，也不能推出原始 Collatz 猜想不可判定。第 8 轮须核对精确输入类和判定谓词。 |
| B2-E12 | FRACTRAN 被当成“一切此类迭代均不可判定”的 blanket proof。 | **限缩**：FRACTRAN 的通用计算编码说明特定形式系统具有通用性；停机或可达性结论必须逐题陈述，不能自动覆盖原始 Collatz 或所有分段仿射映射。 |
| B2-E13 | “任何含 PA 的迭代陈述都可能系统内不可证”，未指定系统和假设。 | **重写**：不完备或不可证结论必须写明形式系统、有效公理化、一致性或更强假设及算术表达能力。Goodstein 的终止定理归 Goodstein 1944，其 PA 不可证性归 Kirby–Paris 1982；不与 Paris–Harrington 1977 混同。 |
| B2-E14 | Cauchy 方程是“选择公理首次在初等问题中现身的地方”。 | **删除史学全称断言**：没有系统史学证据，不写“首次”。有理数域上的加性由初等归纳确定；实数域上的正则性结论与 Hamel 基构造分层处理。标准 Hamel 基构造使用选择工具，不宣称它与完整选择公理等价。 |
| B2-E15 | “竞赛中迭代几乎空白”“没有从蛛网图走到 Sharkovskii 的教材”。 | **降为待核**：本轮没有完成系统文献计量或教材普查，只能写“本项目尚未核到／尚未完成系统查新”。Devaney 的作者书目已明确列出迭代与 Sharkovskii 等主题，旧全称否定不得保留。 |
| B2-E16 | “混沌与不可判定性都是不可闭合的定理级边界”；旧 B 区被预先授予 L2 目标。 | **拆分**：混沌理论是接轨主题，不等于不可闭合性定理；不可判定性只适用于精确指定的问题类。本轮不预授任何级别，第 7 轮只形成限定范围 L1 候选，第 9 轮复核后才能裁决。 |
| B2-E17 | 要求与 B1 交叉引用，但未限制模型迁移。 | **保留并加边界**：可共享不变量、势函数、有限归纳等方法模板；不得把 B1 的博弈假设、Sprague–Grundy 结论或复杂度结论直接移植到迭代轨道。 |

### 4. 定理、文献与计算纪律

1. 定理先写模型、假设、结论、证明和出处；证明中的分析或拓扑工具必须显式标注。
2. 方法节采用“方法陈述→经典例题→何时失效”；从第 2 轮正文起，习题与解答同步书写。本轮只做范围与文献，不强行凑习题。
3. 一般证明、精确有限计算、浮点实验、外部计算机辅助证明、预印本主张和开放状态分层记录；任何一层都不能冒充另一层。
4. 有限枚举只覆盖明确列出的实例，数值轨迹只覆盖实际计算的步数，图示只承担解释功能。
5. 原始文献、译本、作者稿、出版社版本和现代重印分别登记。出版页、摘要、目录和正文片段各有不同的证明力；检索摘要不得写成“全文已核”。
6. 开放状态和不可判定性在第 8 轮按实际施工日重新核查；本轮文献底座不预写“截至第 8 轮仍开放”的结论。
7. 新增或修订共享文献必须在《专著与原始文献》的修订记录中说明日期、条目和用途；不得静默改换版本。
8. 链接失效、超时、权限限制或检索零结果只是访问状态，不据此宣判文献不存在。不收录来源不明或疑似侵权的专著全文。

### 5. 第 1 轮交付边界

本轮新增且只新增以下 B2 内容：

1. 本《施工校准与勘误》；
2. B2 共享《专著与原始文献》v0.1；
3. 由两份文件构成的第 1 轮增量 ZIP 及实际解压验收。

本轮不写第 2 轮《公理与定义》，不展开 Floyd／Brent、模递推、方法目录或区间映射正文，不启动 B1 后续研究任务书，不修改其他分支。下一轮从公理、定义和最小正典接口开始，并继承本文件的模型与证据口径。

### 6. 修订记录

- **2026-12-05，第 1 轮**：建立 B2 核心／正典接口／接轨／警示四层范围；加入 C1—C3 三条判别命题；登记 B2-E01—B2-E17；旧《测绘》保持逐字节不变。

## English Version

### 0. Document Status

- **Branch**: B2, *Iteration and Recurrence*.
- **Round**: Construction Round 1.
- **Calibration date**: 5 December 2026.
- **Effect**: This document freezes the scope, evidence rules, and corrections to the old survey used in this round. It applies only to the new B2 archive and does not retroactively edit the old survey, charter, registry, B1, or any other branch.
- **Current maturity**: Under construction. Completing this round awards no L1, L2, L3, or L4 rating to B2.
- **Relation to the old file**: Survey v1.1 remains unchanged as a historical working document. Where a new treatise chapter would conflict with it, construction follows the present calibration and records the reason in the relevant revision history.

### 1. Frozen Scope

#### 1.1 Default Core Model

The default core of B2 consists of **discrete-time, deterministic, exactly encodable** iteration and recurrence. A first-order iteration is written

\[
x_{n+1}=f(x_n),\qquad x_n\in S.
\]

A higher-order recurrence is first rewritten as a one-step transition with an explicit memory state. Every problem must specify its state space, time indices, initial data, whether the transition is total, and how its data are represented exactly; a displayed formula alone does not settle these conditions.

Priority is given to:

1. self-maps of finite sets and their functional graphs;
2. exact transitions on integers, finite residue classes, and finite integer vectors;
3. exact operations on rationals or finite tuples, with representation and computability made explicit at every step;
4. finitely describable recurrence identities, finite case splits, and strict descent on well-founded sets;
5. invariants, monovariants, semi-invariants, potentials, telescoping, substitution, and conjugacy, each with its model and failure conditions stated.

Partial maps, machines that can halt, and recurrences with undefined states require separate treatment. Reaching an undefined state is an outcome and must not be silently deleted from an orbit. Floating-point trajectories, diagrams, and finite enumerations provide evidence only at their own levels; they do not automatically prove statements about exact orbits or universal propositions.

#### 1.2 Four Construction Layers

| Layer | Contents | Construction rule |
|---|---|---|
| Core | Finite states, integers and residues, exact recurrences, finite algorithms, finite-step estimates, well-founded termination, and the method catalog | Develop definitions, theorems, proofs, examples, failure analysis, exercises, and solutions over the scheduled rounds |
| Minimal canonical interfaces | Linear recurrences and characteristic equations, formal generating functions, finite differences, and classical Josephus-type solutions | Do not rewrite mature textbooks; record the definitions, standard results, dependencies, and reliable references needed to make this treatise self-contained |
| Junction zone | Limits of real orbits, derivative criteria, completeness of the reals, the full Banach fixed-point theorem, continuous-interval Sharkovskii theory, topological chaos, Feigenbaum universality, systematic asymptotics, complex iteration, and measure theory | State hypotheses, sources, and purpose; do not present these topics as strictly elementary merely because they are intuitive or taught to undergraduates |
| Warning and logical boundary | Regularity divisions for Cauchy's equation, Conway's generalized iterations, FRACTRAN, and Gödel/Goodstein-type boundaries | Delimit the objects and formal systems precisely; never transfer conclusions among special cases, generalizations, and metamathematical statements |

“Elementary” and “research frontier” are independent coordinates: the former follows the charter's tool criterion, the latter concerns whether problems are solved and how difficult they are. School-level language, a short proof, or a drawable picture is not a substitute for examining the tools used.

#### 1.3 Admission Route

Every result proposed for the core text passes through the following checks in order:

1. **Object**: Are states, initial values, time range, partiality, and terminal conventions explicit?
2. **Encoding**: Can inputs, constants, operations, and comparisons be represented exactly as intended? If not, should the item be placed in a junction zone or treated only as nonconstructive theory?
3. **Quantifiers**: Does the conclusion concern one finite instance, a finite parameter range, or all inputs? What evidential level do numerical trajectories and diagrams have?
4. **Tools**: Do the statement and proof use limits, continuity or completeness, infinite constructions beyond induction, or abstract algebraic structures as grounds of inference?
5. **Source and status**: Has the bibliography been checked to an appropriate level? Are general proofs, exact finite computations, floating-point experiments, external computer-assisted proofs, preprint claims, and open status kept separate?

Only fragments whose objects and proofs pass this review may enter the core. The presence of an elementary fragment in a higher theorem does not show that the whole theorem has been elementarized.

### 2. Three Minimal Calibration Propositions

These propositions only calibrate the boundary. They do not replace the systematic definitions, method units, or exercise program scheduled for Rounds 2–6.

#### Proposition C1: Eventual periodicity in a finite state space

**Model and hypotheses**: \(S\) is a finite set of exactly \(m\) elements, \(f:S\to S\) is total, \(x_0\in S\), and \(x_{n+1}=f(x_n)\).

**Conclusion**: There are \(\mu\ge 0\) and \(\lambda\ge 1\) such that \(\mu+\lambda\le m\) and

\[
x_{\mu+\lambda}=x_\mu.
\]

Thus, from index \(\mu\) onward, the orbit lies in a cycle whose length divides \(\lambda\); taking the first repetition yields the tail length and least period.

**Proof**: Consider \(x_0,\ldots,x_m\). These \(m+1\) terms lie in an \(m\)-element set, so there are \(0\le i<j\le m\) with \(x_i=x_j\). Put \(\mu=i\) and \(\lambda=j-i\); then \(\mu+\lambda=j\le m\). Repeated application of \(f\) shows that the subsequent orbit cycles. The first repetition supplies the minimal parameters. The proof uses only the finite pigeonhole principle and induction, not limits or completeness.

**What does not follow**: This proposition does not supply a practical algorithm for a large state space, prove the full correctness of Floyd's or Brent's algorithms, or imply that an orbit in a nonfinite state space must be periodic.

#### Proposition C2: Finite-step contraction error at a given fixed point

**Model and hypotheses**: Let \(D\subseteq\mathbb Q\) be an explicitly given set, let \(f:D\to D\), let \(x_0\in D\), and generate the orbit by \(x_{n+1}=f(x_n)\). A point \(x_*\in D\) is already given with \(f(x_*)=x_*\). A rational constant \(q\in\mathbb Q\), \(0\le q<1\), is also given, and for every \(x\in D\),

\[
|f(x)-x_*|\le q|x-x_*|.
\]

Existence of the fixed point is a hypothesis, not a consequence inferred from the contraction inequality.

**Conclusion**: For every natural number \(n\),

\[
|x_n-x_*|\le q^n|x_0-x_*|.
\]

**Proof**: The case \(n=0\) is immediate. If the bound holds at \(n\), the contraction hypothesis and \(0\le q\) give

\[
|x_{n+1}-x_*|
\le q|x_n-x_*|
\le q^{n+1}|x_0-x_*|.
\]

Mathematical induction completes the proof.

**What does not follow**: This finite-step estimate alone proves neither existence of a fixed point nor convergence in the reals or a general metric space, and it is not the full Banach fixed-point theorem. Any later statement involving \(n\to\infty\) must separately declare its limit and completeness apparatus and move to the junction zone.

#### Proposition C3: Monotone stabilization in a finite ordered state space

**Model and hypotheses**: \(S\) is a finite totally ordered set, every term of \(x_0,x_1,\ldots\) lies in \(S\), and \(x_n\le x_{n+1}\) for all \(n\).

**Conclusion**: The orbit is eventually constant.

**Proof**: Every strict increase reaches a new value in \(S\) not previously attained. At most \(|S|-1\) such strict increases can occur. After the last strict increase, all successive comparisons must be equalities, so the orbit is eventually constant. The argument uses finiteness and induction, not the monotone-bounded theorem for real numbers.

**Failure warning**: The rational orbit \(x_n=1-\frac1{n+1}\) is strictly increasing and bounded but never eventually constant. Thus discrete hypotheses such as a finite total order or an explicitly bounded integer interval cannot silently be extended to arbitrary rational or real orbits; a convergence assertion over the reals additionally requires completeness.

### 3. Register of Corrections to the Old Survey

The following corrections govern the new archive. The identifiers label calibration items, not mathematical theorems.

| ID | Old wording or defect | Disposition and corrected rule |
|---|---|---|
| B2-E01 | The scope broadly covers “real- and integer-valued orbits,” risking the silent inclusion of real analysis in the core. | **Restrict**: the default core consists of exactly encodable discrete objects. Real numbers may occur in finite inequalities or explicit symbolic data, but theories involving arbitrary real functions, limits, or completeness belong to junction zones. |
| B2-E02 | “No construction” in Zone A could leave the treatise's prerequisites discontinuous. | **Restrict**: mature canonical material is not rewritten, but Round 2 must supply minimal definitions, standard results, dependencies, and bibliographic interfaces rather than topic names alone. |
| B2-E03 | Cobweb diagrams and local convergence under \(|f'(x_*)|<1\), together with an alleged “elementary proof,” are placed in the core. | **Move to junction**: the standard argument involves derivatives and associated analytic tools; a cobweb diagram is a visualization. The core retains only separately stated and proved finite-step inequalities or discrete stabilization results. |
| B2-E04 | The real monotone-bounded criterion is used directly in the elementary core. | **Move to junction**: the real assertion depends on completeness. Stabilization on a finite total order or an explicitly finite integer range can be proved separately, as in C3; it does not extend to general rational or real orbits. |
| B2-E05 | “Both the statement and the core argument of Sharkovskii's theorem can be elementarized.” | **Move to junction**: the full theorem concerns continuous interval maps. The checked Burns–Hasselblatt author manuscript explicitly uses the intermediate value theorem in its interval-covering and fixed-point lemmas. “Direct” and “short” do not mean conformity with the charter's tool criterion. Finite-graph lemmas may form separate elementary fragments but do not show that the full theorem has been elementarized. |
| B2-E06 | “Li–Yorke 1975 made Sharkovskii's theorem famous” is compressed into a single historical line. | **Restrict**: register Sharkovskii 1964, Li–Yorke 1975, and later proofs separately. Li–Yorke contains more than the period-three special case and also discusses chaos; the two papers are not the same result, and their chronology must not be blurred. |
| B2-E07 | The contraction idea is called “the discrete shadow of Banach's fixed-point theorem” and then placed in the core. | **Split**: the finite-step estimate C2 may enter the core; the full existence, uniqueness, and limit-convergence theorem belongs to the analysis junction. |
| B2-E08 | Invariants, monovariants, and semi-invariants are listed as generic techniques. | **Retain and formalize**: each method follows “statement → classical example → failure conditions,” with its states and transition rules specified. Identical terminology does not make a quantity valid across models automatically. |
| B2-E09 | Feigenbaum's “1975–78” proposal and Lanford's 1982 proof are compressed into one sentence, obscuring evidence types. | **Split and retain as junction material**: register Feigenbaum 1978 and 1979 separately from Lanford 1982. The latter is recorded as an external computer-assisted proof, not as one of this project's own finite checks. |
| B2-E10 | Symbolic dynamics, chaos, and asymptotics of nonlinear recurrences are treated merely as “difficult.” | **Retain as junction material but change the rationale**: the boundary comes from topological, analytic, or infinite-object tools, not from pedagogical difficulty. Fragments on finite strings and finite directed graphs may be reviewed separately. |
| B2-E11 | “Undecidability of general iteration problems is theorem-guaranteed.” | **Restrict**: Conway 1972 proves undecidability for its specified generalized problem class. It implies neither that all iteration problems are undecidable nor that the original Collatz conjecture is undecidable. Round 8 must verify the exact input class and decision predicate. |
| B2-E12 | FRACTRAN is treated as a blanket proof that “all such iterations are undecidable.” | **Restrict**: FRACTRAN's universal-computation encoding establishes universality for a specified formalism. Halting or reachability assertions must be stated problem by problem and do not automatically cover the original Collatz map or every piecewise-affine map. |
| B2-E13 | “Any iteration statement containing PA may be unprovable in the system,” without specifying a system or hypotheses. | **Rewrite**: an incompleteness or unprovability assertion must name the formal system, effective axiomatization, consistency or stronger hypotheses, and arithmetical expressive power. Goodstein's termination theorem belongs to Goodstein 1944 and its PA-unprovability to Kirby–Paris 1982; neither is conflated with Paris–Harrington 1977. |
| B2-E14 | Cauchy's equation is called “the first appearance of the Axiom of Choice in an elementary problem.” | **Delete the universal historical claim**: without systematic historical evidence, do not write “first.” Additivity over the rationals is determined by elementary induction; regularity results over the reals and Hamel-basis constructions are treated at separate levels. The standard Hamel-basis construction uses choice machinery, but no equivalence to the full Axiom of Choice is asserted. |
| B2-E15 | “Iteration is nearly absent from competitions” and “no textbook goes from cobweb diagrams to Sharkovskii.” | **Downgrade to unverified**: this round conducted neither a systematic bibliometric study nor a textbook census. Write only “not yet located by this project” or “systematic novelty checking has not been completed.” Devaney's author bibliography explicitly lists iteration and Sharkovskii among the topics of a textbook, so the old universal negation cannot remain. |
| B2-E16 | “Chaos and undecidability are both theorem-level boundaries of unclosability,” while old Zone B is prematurely targeted for L2. | **Split**: chaos theory is a junction topic, not an unclosability theorem; undecidability applies only to precisely specified problem classes. No rating is awarded in this round. Round 7 may produce only a scoped L1 candidate, and a verdict requires the Round-9 review. |
| B2-E17 | Cross-references to B1 are required without restrictions on model transfer. | **Retain with a boundary**: method templates such as invariants, potentials, and finite induction may be shared; B1's game hypotheses, Sprague–Grundy conclusions, and complexity assertions may not be transferred directly to iterative orbits. |

### 4. Discipline for Theorems, Sources, and Computation

1. State the model, hypotheses, conclusion, proof, and source of every theorem; explicitly flag analytic or topological tools used in a proof.
2. Method sections follow “statement → classical example → failure conditions.” Beginning with the Round-2 treatise chapters, exercises and solutions are written together. This round concerns scope and sources and does not manufacture exercises merely to match a format.
3. Keep general proofs, exact finite computations, floating-point experiments, external computer-assisted proofs, preprint claims, and open status in separate layers; none may impersonate another.
4. A finite enumeration covers only its listed instances, a numerical trajectory only its computed steps, and a diagram only an explanatory role.
5. Register originals, translations, author manuscripts, publisher editions, and modern reprints separately. Publication pages, abstracts, tables of contents, and passages of body text have different evidential force; a search snippet must not be described as full-text verification.
6. Recheck open status and undecidability on the actual construction date in Round 8; this bibliography does not prewrite a claim that something “remains open in Round 8.”
7. Every addition or revision to the shared bibliography must record its date, entries, and purpose in that file's revision history; versions must not be changed silently.
8. A broken link, timeout, access restriction, or empty search result is an access condition, not proof that a source does not exist. Do not include full monographs of unclear or apparently infringing provenance.

### 5. Deliverable Boundary for Round 1

This round adds only the following B2 material:

1. this *Construction Calibration and Corrections* document;
2. the shared B2 *Monographs and Primary Sources*, v0.1;
3. a Round-1 incremental ZIP containing those two documents, together with actual extraction acceptance.

This round does not write Round 2's *Axioms and Definitions*, develop the main text on Floyd/Brent algorithms, modular recurrences, the method catalog, or interval maps, start B1's subsequent research brief, or modify other branches. The next round begins with axioms, definitions, and minimal canonical interfaces and inherits the model and evidence conventions fixed here.

### 6. Revision History

- **5 December 2026, Round 1**: Established B2's four layers—core, canonical interfaces, junctions, and warnings; added calibration propositions C1–C3; registered corrections B2-E01–B2-E17. The old survey remains byte-for-byte unchanged.
