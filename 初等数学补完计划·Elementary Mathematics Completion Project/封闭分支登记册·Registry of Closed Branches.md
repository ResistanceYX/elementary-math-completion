# 封闭分支登记册 · Registry of Closed Branches

> 2026-12-03 建立 | 依据章程 v0.2 §2.1 与 §4：已封闭大分支不再细化小分支；本登记册统一记录每个封闭分支的级别、裁决依据与高等接轨。状态栏均为"不施工"。

---

# 中文版本

## C0 · 初等算术 Elementary Arithmetic

- **级别**：∞ 不可闭合（已裁定）
- **裁决依据**：哥德尔 1931 年第一不完备定理——任何含皮亚诺算术的递归可公理系统皆存在真而不可证的命题；古德斯坦 1944 年（发表于 1944，独立性结果由巴黎与哈灵顿 1977 重新发现并推广）给出完全初等的独立例。
- **与高等数学的接轨**：
  1. 证明论与序数分析——根岑 1943 年以 ε₀ 归纳证明 PA 无矛盾，是"用超限工具裁决初等系统"的范式；
  2. 递归论与可计算性；
  3. 数理逻辑与模型论（非标准模型：皮亚诺算术的初等结构本身依赖模型论分析）。
- **不施工**：其"补完问题"已被裁决为不可补完，本计划的职责仅为登记与在相关分支中标注。

## C1 · 欧氏几何 Euclidean Geometry

- **级别**：L3 逻辑闭合
- **裁决依据**：塔斯基 1948/1951 年证明初等几何完备且可判定。
- **与高等数学的接轨**：
  1. 克莱因埃尔朗根纲领（1872）——以变换群统一几何，接入群论与现代几何学；
  2. 坐标化路线——接入代数几何（维数升高后曲线、曲面的代数理论）；
  3. 机器证明——吴文俊方法（1978）以计算代数证明几何定理，接入 Gröbner 基与计算代数几何；该路线至今仍在产出新定理（见 B3+ 候选池"现代三角形几何"）。
- **不施工**：正典已存在，重复施工违反章程 §0.3。

## C2 · 初等代数 Elementary Algebra

- **级别**：L3 逻辑闭合
- **裁决依据**：实闭域理论完备且可判定（塔斯基；赛登贝格；科恩给出实用判定程序）；五次以上方程根式不可解由伽罗瓦 1832 年裁定，根式可解判据（可解群）完备。
- **与高等数学的接轨**：
  1. 伽罗瓦理论——群论与域论的入口，抽象代数的主通道；
  2. 不等式理论——接入凸分析、优化与逼近论；
  3. 多项式理想——接入交换代数与代数几何（希尔伯特基定理、零点定理）。
- **不施工**。

## C3 · 三角学 Trigonometry

- **级别**：L3 逻辑闭合
- **裁决依据**：经 tan(x/2) 万能代换，一切三角恒等式与三角条件等式归约为实闭域上的多项式问题，由塔斯基判定（C2）裁决。
- **与高等数学的接轨**：
  1. 傅里叶分析——三角函数系成为无穷维分析的语言；
  2. 复分析——欧拉公式 e^{ix} 将三角与指数一元化，接入全纯函数理论；
  3. 谱理论——振动、算子与调和分析的三角内核。
- **不施工**。

## C4 · 平面解析几何 Plane Analytic Geometry

- **级别**：L2 教程闭合（已正典化）
- **裁决依据**：教科书体系完备，无已知语料缺口。
- **与高等数学的接轨**：
  1. 线性代数——仿射变换、二次型理论与圆锥曲线分类是同一件事的两套语言；
  2. 微积分——切线、曲率、极值问题的代数前哨；
  3. 射影几何——齐次坐标接入射影几何（克莱因纲领的另一支）。
- **不施工**。

## C5 · 初等计数 Elementary Enumeration

- **级别**：L2 教程闭合（已正典化）
- **裁决依据**：排列组合、二项式定理与常见计数模型已有完备教材体系。
- **与高等数学的接轨**：
  1. 生成函数——接入组合数学研究前沿（B1 组合对策论的 nim 序列分析即依赖此工具）；
  2. 渐近分析——解析组合学（鞍点法、奇点分析）；
  3. 概率论——计数是古典概率的地基。
- **不施工**。

---

# English Version

## C0 · Elementary Arithmetic

- **Level**: ∞ unclosable (adjudicated)
- **Adjudication**: Gödel's first incompleteness theorem (1931)—every recursively axiomatized system containing Peano arithmetic has true but unprovable sentences; Goodstein (1944; independence re-established by Paris–Harrington 1977) exhibited fully elementary independent statements.
- **Junctions with higher mathematics**:
  1. Proof theory and ordinal analysis—Gentzen's 1943 consistency proof of PA by ε₀-induction, the paradigm of adjudicating an elementary system with transfinite tools;
  2. Recursion theory and computability;
  3. Mathematical logic and model theory (non-standard models: the elementary structure of PA itself requires model-theoretic analysis).
- **No construction**: its completion problem has been adjudicated unclosable; our duty is registration and annotation in related branches.

## C1 · Euclidean Geometry

- **Level**: L3 logical closure
- **Adjudication**: Tarski (1948/1951): elementary geometry is complete and decidable.
- **Junctions**:
  1. Klein's Erlangen program (1872)—geometry unified by transformation groups, leading into group theory and modern geometry;
  2. Coordinatization—leading into algebraic geometry;
  3. Automated proving—Wu Wen-Tsun's method (1978) proves geometric theorems by computational algebra (Gröbner bases); this route still produces new theorems today (cf. candidate B3+ "modern triangle geometry").
- **No construction**: a canon already exists; re-construction would violate Charter §0.3.

## C2 · Elementary Algebra

- **Level**: L3 logical closure
- **Adjudication**: the theory of real closed fields is complete and decidable (Tarski; Seidenberg; Cohen's decision procedure); solvability by radicals was settled by Galois (1832), with the solvable-group criterion complete.
- **Junctions**:
  1. Galois theory—the gateway to group theory and field theory, hence to abstract algebra;
  2. Inequality theory—into convex analysis, optimization, approximation;
  3. Polynomial ideals—into commutative algebra and algebraic geometry (Hilbert basis theorem, Nullstellensatz).
- **No construction**.

## C3 · Trigonometry

- **Level**: L3 logical closure
- **Adjudication**: via the tan(x/2) substitution every trigonometric identity reduces to a polynomial problem over the reals, decidable by Tarski's decision (C2).
- **Junctions**:
  1. Fourier analysis—the trigonometric system becomes the language of infinite-dimensional analysis;
  2. Complex analysis—Euler's formula e^{ix} unifies trigonometry with the exponential, into holomorphic function theory;
  3. Spectral theory—the trigonometric kernel of oscillation, operators, harmonic analysis.
- **No construction**.

## C4 · Plane Analytic Geometry

- **Level**: L2 pedagogical closure (canonized)
- **Adjudication**: the textbook system is complete; no known corpus gap.
- **Junctions**:
  1. Linear algebra—affine transformations and quadratic-form theory are two languages for the classification of conics;
  2. Calculus—the algebraic outpost of tangents, curvature, and extrema;
  3. Projective geometry—homogeneous coordinates lead into projective geometry (another branch of the Erlangen program).
- **No construction**.

## C5 · Elementary Enumeration

- **Level**: L2 pedagogical closure (canonized)
- **Adjudication**: permutations, combinations, the binomial theorem, and standard counting models have complete textbook treatments.
- **Junctions**:
  1. Generating functions—into the research frontier of combinatorics (B1's nim-sequence analysis depends on this tool);
  2. Asymptotic analysis—analytic combinatorics (saddle point, singularity analysis);
  3. Probability—counting is the foundation of classical probability.
- **No construction**.
