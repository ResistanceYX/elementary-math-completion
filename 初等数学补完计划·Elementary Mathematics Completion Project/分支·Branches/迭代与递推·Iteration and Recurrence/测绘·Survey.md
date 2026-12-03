# 测绘 · 迭代与递推（B2）· Survey: Iteration and Recurrence

> 状态：测绘完成（按章程，本批次只测绘、画边界线，施工留待二批）| 测绘日期：2026-12-03 | v1.1（2026-12-03）按章程 v0.2 增补英文版并迁移至本分支文件夹

---

# 中文版本

## 1. 对象定义

- **迭代**：给定映射 f，研究轨道 x, f(x), f(f(x)), …——不动点、周期点、收敛、发散、混沌；
- **递推**：x_{n+1} = F(x_n, …, x_{n-k})，分线性 / 非线性；
- **函数迭代方程**：求 f 使 f 的 n 次迭代满足给定条件；
- 范围声明：实数与整数轨道；**不含**复迭代与测度论工具（属接轨区）。

## 2. 分层地图（本次测绘的核心产出）

**A. 已正典化区（不施工）**：线性递推与特征方程；生成函数法；有限差分；Josephus 类问题的经典解。登记即可。

**B. 可闭合至 L2 的目标区（二批施工对象）**：

- 不动点迭代的初等收敛理论（蛛网图；|f′(x*)| < 1 的局部收敛及其初等证明）；
- 单调有界准则对轨道的系统应用；
- 一维连续映射的周期结构：**Sharkovskii 序**（1964 年发表于乌克兰期刊，1975 年 Li–Yorke 的 "Period three implies chaos" 使其闻名——陈述与核心论证均可初等化）；
- 压缩思想的初等表述（Banach 不动点定理的离散影子）；
- 竞赛技巧正典化：不变量、单调量、半不变量。

**C. 接轨区（画边界，不施工）**：

- 倍周期分岔与 Feigenbaum 普适性（1975–78 提出；Lanford 1982 年给出计算机辅助证明）→ 动力系统；
- 符号动力学与混沌的严格定义 → 拓扑动力系统；
- 非线性递推的渐近理论 → 分析。

**D. 不可闭合区（登记，附定理出处）**：

- Collatz 型迭代的一般化：Conway 1972 年的不可判定性构造、1987 年的 FRACTRAN 证明此类迭代可编码任意计算——**一般迭代问题的不可判定性有定理保证**；原始 Collatz 猜想本身仍开放；
- 算术陈述层：哥德尔区域（Goodstein 先例）——任何含皮亚诺算术的迭代陈述，都可能存在系统内证不出的真命题。

**E. 边界案例（初等与前沿仅一纸之隔，教材中必须作为"警示地标"专节处理）**：

- Cauchy 函数方程 f(x+y) = f(x) + f(y)：加正则性条件则只有线性解；放弃正则性则病态解需 Hamel 基（1905）——**选择公理首次在"初等问题"中现身的地方**。

## 3. 语料地图

- 竞赛圈：递推数列题目大量存在；**迭代几乎空白**——从中学到竞赛的语料断层正好落在 B 区；
- 研究级：Kuczma《Iterative Functional Equations》；接轨区入门可读 Devaney 的动力系统教材；
- 结论：B 区没有任何一本"从蛛网图走到 Sharkovskii"的教材，L2 缺口真实存在。

## 4. 测绘结论

- 浅层（B 区）可闭合至 L2，语料缺口真实、施工价值高；
- 混沌与不可判定性是**定理级边界**，不是"暂时没人做"——本分支的"补完"必须定义为：打下 B 区 L2 高地 + 把 C/D 边界线写进登记册；
- 与 B1（组合对策论）共享大量方法（不变量、势函数、单调量），施工时应交叉引用。

## 5. 下一步

二批施工：按章程四模块撰写 B 区专著初稿；E 的 Cauchy 方程案例作为"边界地标"专节纳入。

---

# English Version

## 1. Objects of Study

- **Iteration**: given a map f, study the orbit x, f(x), f(f(x)), …—fixed points, periodic points, convergence, divergence, chaos;
- **Recurrence**: x_{n+1} = F(x_n, …, x_{n-k}), linear or nonlinear;
- **Iterative functional equations**: find f whose n-th iterate satisfies a given condition;
- Scope declaration: real- and integer-valued orbits; **excluded**: complex iteration and measure-theoretic tools (junction zone).

## 2. Stratified Map (the core deliverable of this survey)

**A. Canonized zone (no construction)**: linear recurrences and characteristic equations; generating functions; finite differences; classical solutions of Josephus-type problems. Registration only.

**B. Target zone closable to L2 (construction object of phase two)**:

- Elementary convergence theory of fixed-point iteration (cobweb diagrams; local convergence for |f′(x*)| < 1 and its elementary proof);
- Systematic application of the monotone-bounded criterion to orbits;
- Periodic structure of one-dimensional continuous maps: the **Sharkovskii ordering** (published 1964 in a Ukrainian journal; made famous by Li–Yorke's 1975 "Period three implies chaos"—statement and core argument are elementary);
- Elementary formulation of contraction ideas (the discrete shadow of Banach's fixed-point theorem);
- Canonization of competition techniques: invariants, monovariants, semi-invariants.

**C. Junction zones (draw the boundary; no construction)**:

- Period-doubling bifurcation and Feigenbaum universality (proposed 1975–78; Lanford's computer-assisted proof 1982) → dynamical systems;
- Symbolic dynamics and rigorous definitions of chaos → topological dynamics;
- Asymptotic theory of nonlinear recurrences → analysis.

**D. Unclosable zones (registered with theorem references)**:

- Generalized Collatz-type iteration: Conway's undecidability construction (1972) and FRACTRAN (1987) show such iterations can encode arbitrary computation—**undecidability of general iteration problems is theorem-guaranteed**; the original Collatz conjecture remains open;
- Layer of arithmetic statements: the Gödelian region (precedent: Goodstein)—any iteration statement rich enough to encode Peano arithmetic may be true yet unprovable within the system.

**E. Boundary cases (elementary and frontier separated by a single sheet of paper; each must receive a "warning landmark" section in the textbook)**:

- Cauchy's functional equation f(x+y) = f(x) + f(y): with regularity assumptions only linear solutions exist; without them, pathological solutions require a Hamel basis (1905)—**the first appearance of the Axiom of Choice in an "elementary" problem**.

## 3. Corpus Map

- Competition circuit: abundant recurrence-sequence problems; **iteration is nearly blank**—the curricular fault line falls precisely in zone B;
- Research level: Kuczma, *Iterative Functional Equations*; for the junction zone, Devaney-style introductions to dynamical systems;
- Conclusion: no existing textbook walks "from cobweb diagrams to Sharkovskii"; the L2 gap is real.

## 4. Survey Conclusions

- The shallow layer (zone B) is closable to L2 with real corpus gaps and high construction value;
- Chaos and undecidability are **theorem-level boundaries**, not "nobody has tried yet"—"completion" for this branch must be defined as: capturing the L2 highland of zone B + writing the C/D boundary lines into the register;
- Large method overlap with B1 (combinatorial game theory: invariants, potentials, monovariants); cross-references are mandatory during construction.

## 5. Next Step

Phase-two construction: draft the zone-B treatise in the four charter modules; the Cauchy-equation case from zone E enters as a "boundary landmark" section.
