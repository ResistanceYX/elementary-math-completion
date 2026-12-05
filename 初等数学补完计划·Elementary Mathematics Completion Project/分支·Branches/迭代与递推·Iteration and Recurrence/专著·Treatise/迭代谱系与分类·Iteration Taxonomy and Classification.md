# 迭代谱系与分类：限定范围 L1 候选·Iteration Taxonomy and Classification: A Scoped L1 Candidate

## 中文版

### 0. 文档状态与闭合口径

本章属于 B2《迭代与递推》第 7 轮。任务是把前六轮的模型、定理、方法和接轨接口放入同一张可审查的谱系，并冻结代表性登记单元。本章不重新证明既有定理，不把对象名称当作模型，不把理论路由当作问题已经求解，也不宣称穷尽全部动力系统、递推或函数方程。

本章所称**限定范围 L1 候选**只表示：对下文明确冻结的 26 个“对象—问题—主张”单元，八个分类坐标、A—E 区属、理论路由、既有结果回指、证据状态和失效路径已经对齐，可以提交第 9 轮复核。它不是 L1 通过裁决，更不授予 B2 整支 L1、L2、L3 或 L4。有限程序只检查登记结构与明确列出的有限实例，不能证明分类穷尽性。

分类与出处回指[《公理与定义》](公理与定义·Axioms%20and%20Definitions.md)、[《有限状态与函数图》](有限状态与函数图·Finite%20States%20and%20Functional%20Graphs.md)、[《整数、模与精确递推》](整数、模与精确递推·Integers,%20Residues,%20and%20Exact%20Recurrences.md)、[《方法目录》](方法目录·Method%20Catalog.md)及[《接轨边界与精确区间迭代》](接轨边界与精确区间迭代·Junction%20Boundaries%20and%20Exact%20Interval%20Iteration.md)。完整书目和核查等级见[《专著与原始文献》](../专著与原始文献·Monographs%20and%20Primary%20Sources.md) v0.7；随附[独立验算程序](../验证·Verification/迭代谱系独立验算·Iteration%20Taxonomy%20Independent%20Checks.py)与[验证记录](../验证·Verification/迭代谱系验证记录·Iteration%20Taxonomy%20Verification%20Log.md)只承担其明示范围。

### 1. 八坐标谱系

#### 1.1 登记单位与坐标

登记单位不是孤立公式，而是

\[
U=(\mathcal M,\mathcal Q,\mathcal C),
\]

其中 \(\mathcal M\) 是完整模型，\(\mathcal Q\) 是所问问题，\(\mathcal C\) 是本次实际登记的主张。对单元 \(U\) 记录

\[
\mathfrak C(U)=(S,R,O,A,G,E,Q,V).
\]

八个坐标依次是状态空间、规则类型、阶数、自治性、正则性、输入编码、问题类型和证据等级。最后一个坐标属于主张 \(\mathcal C\)，不是对象的永久属性：同一模型上的“前二十项数值”和“所有输入必终止”可以具有完全不同的证据状态。

若坐标尚未确定，必须写 `UNFROZEN`；若坐标对该模型无意义，写 `NOT_APPLICABLE`。二者不能互换。前者要求补资料，后者是已经判断该坐标不适用。

#### 1.2 规范值

| 坐标 | 含义 | 本章使用的规范值与审查重点 |
|---|---|---|
| \(S\) | 状态空间 | `FINITE_SET`、`FINITE_RESIDUES`、`FINITE_VECTORS`、`INTEGERS`、`POSITIVE_INTEGERS`、`RATIONALS`、`RATIONAL_INTERVAL`、`RATIONAL_CIRCLE`、`REAL_INTERVAL`、`REAL_NUMBERS`、`COMPLETE_METRIC`、`FINITE_DISTRIBUTIONS`、`FINITE_FLOAT_STATES`、`UNFROZEN`。`FINITE_DISTRIBUTIONS` 指有限状态上的分布空间，不表示分布只有有限个 |
| \(R\) | 规则类型 | `TOTAL_MAP`、`PARTIAL_MAP`、`TIME_DEPENDENT`、`SEQUENCE`、`STOCHASTIC_KERNEL`、`FUNCTIONAL_EQUATION`、`CONTINUOUS_MAP`、`UNFROZEN` |
| \(O\) | 阶数 | `1`、`2`、`k`、`NOT_APPLICABLE`、`UNFROZEN`；高阶标量递推必须另核充分记忆状态 |
| \(A\) | 自治性 | `AUTONOMOUS`、`NONAUTONOMOUS`、`NOT_APPLICABLE`、`UNFROZEN` |
| \(G\) | 正则性与结构假设 | `DISCRETE`、`ARITHMETIC`、`PIECEWISE_AFFINE`、`LIPSCHITZ`、`C1_REAL`、`ORDERED_REAL`、`CONTINUOUS_REAL`、`COMPLETE_SPACE`、`ADDITIVE`、`FLOAT_ARITHMETIC`、`NOT_APPLICABLE`、`UNFROZEN` |
| \(E\) | 输入编码 | `FINITE_TABLE`、`INTEGER_EXACT`、`RATIONAL_EXACT`、`RATIONAL_GRID`、`FINITE_SEQUENCE_EXACT`、`ABSTRACT_REAL`、`ABSTRACT_METRIC`、`RATIONAL_MATRIX`、`BINARY64`、`UNFROZEN`；抽象数据可以支持数学定理，但不自动给出算法 |
| \(Q\) | 问题类型 | `CLOSED_FORM`、`FINAL_VALUE`、`TERMINATION`、`PERIOD`、`FINITE_ERROR`、`FIXED_POINT_EXISTENCE`、`ADDITIVE_SOLUTIONS`、`STABILITY`、`GLOBAL_PERIODS`、`FINITE_DISTRIBUTION`、`TRUNCATED_ORBIT`、`DECISION_STATUS`、`GLOBAL_TERMINATION`、`REPETITION` |
| \(V\) | 本主张的证据等级 | `GENERAL_PROOF`、`FINITE_COMPUTED_LOCAL`、`FLOAT_EXPERIMENT`、`EXTERNAL_THEOREM`、`EXTERNAL_COMPUTER_ASSISTED`、`PREPRINT_CLAIM`、`OPEN_AS_OF`、`PENDING_SOURCE`、`DEFERRED_TO_ROUND8` |

这些代码是本项目的工作坐标，不是某一部专著的原样分类。Elaydi 2005 第 3 版的官方介绍只提供广泛的差分方程教材接口，并明确其覆盖并非所有研究领域；它不为本坐标体系或候选裁决背书。

#### 1.3 方法 M7-1：先登记模型—问题—主张，再选择理论

**方法陈述**：先写出状态、规则、阶数、自治性、正则性和编码，再把所问问题与所登记主张分开，最后才允许引用定理。若同一对象有两个问题或两种证据，应拆成两个单元，而不是给对象贴一个含混的“已解决”标签。

**经典例题**：有理旋转 \(R_{p/q}\) 的“最小周期是多少”可由 D6-P3 的一般证明回答；若只计算某个起点的十项，则该计算本身只是 `FINITE_COMPUTED_LOCAL`。两者可以共享模型，却不能共享未经证明的结论强度。

**何时失效**：只写“logistic 映射”“Collatz”“Cauchy 方程”等名称，会遗漏状态空间、正则性、问题类型和证据状态。尤其不能把浮点实现的轨迹直接登记为精确实映射的轨道结论。

### 2. 路由命题与证明

#### 2.1 命题 D7-P1：非自治系统的自治化与有限时钟

**模型与假设**：对每个 \(n\ge0\)，给定总体映射 \(F_n:S\to S\)，初值 \(x_0\in S\)，并定义

\[
x_{n+1}=F_n(x_n).
\]

在 \(\mathbb N_0\times S\) 上定义

\[
T(n,x)=(n+1,F_n(x)),
\qquad y_0=(0,x_0).
\]

若另有正整数 \(p\) 使 \(F_{n+p}=F_n\) 对所有 \(n\) 成立，还在 \(\{0,\ldots,p-1\}\times S\) 上定义

\[
\overline T(r,x)=(r+1\bmod p,F_r(x)).
\]

**结论**：普通自治化轨道满足 \(y_n=(n,x_n)\)，并唯一确定原递推。若时间规则具有周期 \(p\)，约化时钟轨道同样唯一且投影为 \(x_n\)；当 \(S\) 有限时，约化状态空间恰有 \(p|S|\) 个状态，因而每条约化状态轨道最终周期。

**证明**：由 \(T\) 的总体性和 D2-P1，\(y_n\) 唯一。对 \(n\) 归纳，若 \(y_n=(n,x_n)\)，则

\[
y_{n+1}=T(n,x_n)=(n+1,F_n(x_n))=(n+1,x_{n+1}).
\]

周期时钟情形的证明相同；良定义性来自 \(F_{r+p}=F_r\)。有限性由有限笛卡尔积得到，最终周期性再由 D3-P1 得到。证毕。

**出处与边界**：自治化构造是本文对 D2-P1、D2-P2 的直接扩展，一般证明如上。任意的 \(F_n\) 不一定能压缩为有限时钟；即使 \(S\) 有限，\(\mathbb N_0\times S\) 仍无限，因此不能由“每一时刻的状态值有限”直接套用有限自治函数图定理。

#### 2.2 命题 D7-P2：有限核心路由的相容性

**模型与假设**：一个单元被路由为 `CORE_FINITE`，并且实际满足：充分记忆状态已经补全，状态空间有限，规则为总体确定性映射，自治性为 `AUTONOMOUS`，输入与比较按所声明方式精确表示，问题针对完整状态的周期而非仅为某个输出。

**结论**：D3-P1—D3-P3 可用于该完整状态轨道；若主张附有相应一般证明，可登记最终周期及正典参数。路由本身不给出具体 \((\mu,\lambda)\)，也不证明 Floyd 或 Brent 已在某个成本预算内完成计算。

**证明**：状态化消除高阶记忆缺口；总体性和自治性给出固定映射 \(f:S\to S\)；有限性正是 D3-P1 的鸽巢假设。D3-P2、D3-P3 随后处理首次重复和任意两项相等。若只观测 \(h(x_n)\)，则输出相同未必意味着状态相同，故题设排除把输出指标当作完整状态指标。证毕。

**出处与边界**：这是 D2-P2、D3-P1—D3-P3 的模型接口审查，不是新的周期定理。`FINITE_COMPUTED_LOCAL` 可以复核某次返回参数，但一般结论仍须一般证明；反之，已有一般证明也不意味着所有具体参数都已实际算出。

#### 2.3 命题 D7-P3：精确可编码且有界不等于有限状态

**模型与假设**：在 \(\mathbb Q\) 上令 \(f(x)=x/2\)，从 \(x_0=1\) 出发。

**结论**：每个 \(x_n\) 都有有限精确有理编码，且 \(0<x_n\le1\)，但轨道没有重复，因而不是最终周期。其显式轨道为

\[
x_n=2^{-n},\qquad n\ge0.
\]

**证明**：显式公式由归纳得到。若 \(0\le i<j\) 且 \(x_i=x_j\)，则 \(2^{-i}=2^{-j}\)，从而 \(2^{j-i}=1\)，与 \(j-i>0\) 矛盾。故所有项两两不同。最终周期轨道必含重复，所以该轨道不可能最终周期。整个论证只使用有理运算、归纳和整数幂，没有使用极限。证毕。

**出处与边界**：本文为该警示例自行证明。它排除的是“精确编码＋有界 ⇒ 有限状态或最终周期”这一推理，不是声称所有有理有界轨道都不周期；有限网格上的帐篷映射和有理旋转就是相反方向的合法实例。

#### 2.4 命题 D7-P4：截断轨道不能判定全局分歧

**模型与假设**：对每个 \(N\ge1\)，在 \(\mathbb N_0\) 上定义

\[
f_N(x)=\min(x+1,N),
\qquad
g(x)=x+1.
\]

分别考察从 \(0\) 出发的两条轨道。

**结论**：两条轨道的前 \(N+1\) 项完全相同，均为 \(0,1,\ldots,N\)；但 \(f_N\) 的轨道从第 \(N\) 项起恒定，而 \(g\) 的轨道永不重复。因此，只知道这个公共前缀，不能逻辑地区分“最终恒定”与“永不重复”。

**证明**：对 \(0\le n\le N\) 归纳，两条轨道的第 \(n\) 项都等于 \(n\)。此后 \(f_N(N)=N\)，故其轨道恒定。对 \(g\)，若 \(i<j\) 且第 \(i,j\) 项相等，则 \(i=j\)，矛盾。证毕。

**出处与边界**：这是本文构造的全称截断警示，不依赖任何数值实验。它并不说有限计算无用：有限计算可以验证有限命题、发现反例和提供证书的一部分；被否定的是把未覆盖的无限后缀悄然补成结论。

#### 2.5 命题 D7-P5：输出周期不等于状态周期

**模型与假设**：在 \(\mathbb N_0\) 上取 \(f(n)=n+1\)，输出函数 \(h(n)=0\)，从 \(0\) 出发。

**结论**：状态轨道两两不同，而输出轨道恒为 \(0\)，因而输出的最小周期为 \(1\)。所以“输出已周期”不能反推出“完整状态已周期”。

**证明**：状态第 \(n\) 项为 \(n\)，故无重复；输出第 \(n\) 项为 \(h(n)=0\)，故每项都相同。证毕。

**出处与边界**：这是 D2“状态与观测输出”区分的最小反例。反过来，完整状态轨道当然决定输出轨道；若状态最终周期，则输出也最终周期，且输出的最小周期整除状态周期，但尾长可能缩短。

### 3. 核心谱系与理论回指

#### 3.1 有限状态、模系统与有限记忆

有限非单射函数图进入 D3-P1—D3-P4 的“尾长＋周期”和环—入树结构；若映射全局可逆，才可使用 D3-P5 的纯周期结论。仿射模映射 \(x\mapsto ax+b\pmod m\) 由 D4-P5 按 \(\gcd(a,m)=1\) 区分全局纯周期与存在非循环状态。这里必须检查 \(a,m\)，不能从某个起点的周期反推全局可逆。

高阶模递推先取窗口状态。Fibonacci 递推的 \((a_n,a_{n+1})\) 是可逆记忆状态；而 \(a_{n+2}=a_{n+1}\pmod m\) 的状态转移 \((u,v)\mapsto(v,v)\) 在 \(m\ge2\) 时不可逆。两者都具有有限状态上界，却只有前者满足 D4-P7 的全局纯周期路线。

#### 3.2 无限但精确的整数与有理系统

整数后继、整数折半、非自治精确递推和有理旋转表明：无限状态空间不妨碍一般证明。可使用的工具分别是直接归纳、良基下降、有限伸缩和既约分母论证。它们不能被强行改写成有限函数图，也不需要因此转入实分析。

D7-P3 是这一谱系的关键分界：有理编码、轨道有界和每步可计算仍未给出有限状态。只有另证轨道落在某个明确有限集合中，才能接上 D3-P1。有限程序可以帮助核对这样的有限不变集，但不能仅凭“前很多项都有界”证明其存在。

#### 3.3 部分、非自治、观测与浮点系统

部分映射必须把“无定义”保留为结局，或由吸收状态显式扩展；不能删掉停止后的空缺再声称原映射总体有定义。非自治系统按 D7-P1 补时钟；若只输出部分读数，则按 D7-P5 把输出周期与状态周期分开。

浮点实现又是一个不同模型。固定浮点格式只有有限个机器状态，因此关于**该实现**的确定性总体映射可以另行讨论有限状态周期；但这只证明机器轨道，不证明相应实数公式的精确轨道。若还含舍入模式、溢出、NaN 或平台差异，必须先写入机器规则，不能把它们留在隐含假设中。

### 4. A—E 五区与正文互指

#### 4.1 A 区：最小正典接口

A 区登记 I15、I16，并回指 D2-P5—D2-P11。线性递推、形式生成函数、有限差分和 Josephus 步长 2 的成熟正典不在本章重写；登记的是本教程自洽所需的最小定义、证明接口和失效条件。A 区“正典成熟”不等于其中所有实分析或渐近主题都进入初等核心。

#### 4.2 B 区：已施工的严格核心

B 区登记 I01—I12、I14。D2 提供总体性、状态化、编码与共轭；D3 提供有限函数图；D4 提供模与有限记忆；D5 提供不变量、终止和有限伸缩；D6-P1—D6-P7 提供精确区间、条件压缩和有理 Cauchy 片段。I26 虽因警示用途列入 E 区，其证明工具仍属于这一严格核心。

#### 4.3 C 区：分析与相邻模型接轨

C 区登记 I17—I22。D6-J1—D6-J5 分别保留导数、实数完备性、完整度量空间、连续区间和选择工具的额外假设。二状态随机核还提示“有限状态上的分布演化”不是同一条确定性状态轨道；若要讨论样本路径，必须另建概率模型，不能把分布向量直接叫作单个系统的必然状态。

#### 4.4 D 区：精确判定边界待核

D 区只登记 I24。Conway 1972 的精确输入类、编码和判定谓词在共享文献中仍为 `PENDING_SOURCE`，所以本章不写出其不可判定定理的精确形式。D 区不是“困难问题收容所”：没有精确问题与出处，就不能由一般化、FRACTRAN 或计算经验推出任意迭代的不可判定性。

#### 4.5 E 区：警示案例与禁止迁移

E 区登记 I13、I23、I25、I26。它们分别阻断“压缩必有有理不动点”“浮点轨迹证明实轨道”“一般化边界自动覆盖原始 Collatz”“精确有界轨道必最终周期”四条错误路径。I25 的开放状态和最新验证范围留到第 8 轮按实际施工日核查，本章不作现时断言。

### 5. 冻结的 26 单元登记表

每行依次列出区属、八坐标 \((S,R,O,A,G,E,Q,V)\)、路由和依据。`route` 只表示合法理论接口；“一般证明”回指已写出的证明或明确外部定理，不表示本行数值全部已计算。I24 的未知坐标是实质性待核，不得被默认填充。

| 编号 | 对象—问题单元 | 区 | 八坐标 \((S,R,O,A,G,E,Q,V)\) | route | 已知依据与禁止提升 |
|---|---|---|---|---|---|
| I01 | 九状态非单射函数图；从 0 求正典周期参数 | B | `FINITE_SET; TOTAL_MAP; 1; AUTONOMOUS; DISCRETE; FINITE_TABLE; PERIOD; GENERAL_PROOF` | `CORE_FINITE` | D3-P1—D3-P4；有限程序只复核实例，不证明所有函数图的新定理 |
| I02 | \(T(x)=5x+3\pmod8\)；是否全局纯周期 | B | `FINITE_RESIDUES; TOTAL_MAP; 1; AUTONOMOUS; ARITHMETIC; INTEGER_EXACT; PERIOD; GENERAL_PROOF` | `CORE_FINITE` | D4-P5；可逆系数给出全局纯周期，不把状态数 8 当作每个起点的最小周期 |
| I03 | \(T(x)=2x+1\pmod4\)；是否全局纯周期 | B | `FINITE_RESIDUES; TOTAL_MAP; 1; AUTONOMOUS; ARITHMETIC; INTEGER_EXACT; PERIOD; GENERAL_PROOF` | `CORE_FINITE` | D4-P4—D4-P5；系数不可逆，不能由某些起点仍周期反推全局纯周期 |
| I04 | \(a_{n+2}=a_{n+1}+a_n\pmod m\)；窗口状态与周期 | B | `FINITE_VECTORS; TOTAL_MAP; 2; AUTONOMOUS; ARITHMETIC; INTEGER_EXACT; PERIOD; GENERAL_PROOF` | `CORE_FINITE` | D4-P7—D4-P10；必须保留相邻两项，模周期不推出整数 Fibonacci 无界性的任何结论 |
| I05 | \(a_{n+2}=a_{n+1}\pmod m\)，\(m\ge2\)；全局纯周期是否成立 | B | `FINITE_VECTORS; TOTAL_MAP; 2; AUTONOMOUS; ARITHMETIC; INTEGER_EXACT; PERIOD; GENERAL_PROOF` | `CORE_FINITE` | D4-P7；\((u,v)\mapsto(v,v)\) 非单射，有限状态只保证最终周期 |
| I06 | \(f(n)=n+1\) 在 \(\mathbb N_0\) 上；状态是否重复 | B | `INTEGERS; TOTAL_MAP; 1; AUTONOMOUS; ARITHMETIC; INTEGER_EXACT; REPETITION; GENERAL_PROOF` | `CORE_EXACT` | 直接归纳；精确可计算不给出有限状态或最终周期 |
| I07 | \(f(n)=\lfloor n/2\rfloor\) 在 \(\mathbb N_0\) 上；是否到达不动点 | B | `INTEGERS; TOTAL_MAP; 1; AUTONOMOUS; ARITHMETIC; INTEGER_EXACT; TERMINATION; GENERAL_PROOF` | `CORE_TERMINATION` | D5-P3；严格下降只持续到 0，弱下降不能单独证明终止 |
| I08 | 部分映射 \(f(n)=n-1\) 仅在 \(n>0\) 定义；最大轨道与停止 | B | `INTEGERS; PARTIAL_MAP; 1; AUTONOMOUS; ARITHMETIC; INTEGER_EXACT; TERMINATION; GENERAL_PROOF` | `CORE_PARTIAL` | D2 部分映射约定与 D5-P3；到 0 后无定义，不得静默补一项 |
| I09 | \(x_{n+1}=a_nx_n+b_n\)，\(a_n\ne0\)；有限闭式 | B | `RATIONALS; TIME_DEPENDENT; 1; NONAUTONOMOUS; ARITHMETIC; FINITE_SEQUENCE_EXACT; CLOSED_FORM; GENERAL_PROOF` | `CORE_NONAUTONOMOUS` | D5-P7；有限乘积和有限和不证明无限收敛，零系数须另分案 |
| I10 | 帐篷映射限制在 \(G_m=\{k/m:0\le k\le m\}\)；周期 | B | `FINITE_SET; TOTAL_MAP; 1; AUTONOMOUS; PIECEWISE_AFFINE; RATIONAL_GRID; PERIOD; GENERAL_PROOF` | `CORE_FINITE` | D6-P1—D6-P2；有限网格不变性不能把任意有理区间轨道自动有限化 |
| I11 | 既约有理旋转 \(R_{p/q}\)；任意起点的最小周期 | B | `RATIONAL_CIRCLE; TOTAL_MAP; 1; AUTONOMOUS; PIECEWISE_AFFINE; RATIONAL_EXACT; PERIOD; GENERAL_PROOF` | `CORE_EXACT` | D6-P3；一般证明使用互素与整除，不推出无理旋转的密度或极限结论 |
| I12 | 有理仿射压缩 \(f(x)=qx+(1-q)x_*\)，\(0<q<1\)；有限误差 | B | `RATIONAL_INTERVAL; TOTAL_MAP; 1; AUTONOMOUS; LIPSCHITZ; RATIONAL_EXACT; FINITE_ERROR; GENERAL_PROOF` | `CORE_EXACT` | D6-P4、D6-P6；不动点已给定，有限误差不自行证明实极限或存在性 |
| I13 | \(f(x)=x-(x^2-2)/4\) 在 \(\mathbb Q\cap[1,3/2]\)；有理不动点存在性 | E | `RATIONAL_INTERVAL; TOTAL_MAP; 1; AUTONOMOUS; LIPSCHITZ; RATIONAL_EXACT; FIXED_POINT_EXISTENCE; GENERAL_PROOF` | `WARNING_EXISTENCE_GAP` | D6-P5；压缩和自映射成立，但不动点会满足 \(x^2=2\)，故无有理不动点 |
| I14 | 有理 Cauchy 方程；全部加性解 | B | `RATIONALS; FUNCTIONAL_EQUATION; NOT_APPLICABLE; NOT_APPLICABLE; ADDITIVE; RATIONAL_EXACT; ADDITIVE_SOLUTIONS; GENERAL_PROOF` | `CORE_EXACT` | D6-P7；\(f(q)=qf(1)\) 不回答无正则性的全部实解 |
| I15 | 二阶相异有理根线性递推；闭式解 | A | `RATIONALS; TOTAL_MAP; 2; AUTONOMOUS; ARITHMETIC; RATIONAL_EXACT; CLOSED_FORM; GENERAL_PROOF` | `CANONICAL_INTERFACE` | D2-P5—D2-P6；重根、非有理根和变系数不在该接口内 |
| I16 | 步长 2 的 Josephus 递推；闭式接口 | A | `POSITIVE_INTEGERS; TOTAL_MAP; NOT_APPLICABLE; AUTONOMOUS; ARITHMETIC; INTEGER_EXACT; CLOSED_FORM; GENERAL_PROOF` | `CANONICAL_INTERFACE` | D2-P10—D2-P11；不是固定有限窗口的高阶递推，不把二进制闭式推广到任意步长 |
| I17 | 实区间上 \(C^1\) 映射且 \(|f'(x_*)|<1\)；局部吸引 | C | `REAL_INTERVAL; TOTAL_MAP; 1; AUTONOMOUS; C1_REAL; ABSTRACT_REAL; STABILITY; GENERAL_PROOF` | `JUNCTION_REAL_ANALYSIS` | D6-J1；导数连续性、中值定理与实极限不可删去后仍称同一证明 |
| I18 | 单调有界实数列；收敛问题 | C | `REAL_INTERVAL; SEQUENCE; NOT_APPLICABLE; NOT_APPLICABLE; ORDERED_REAL; ABSTRACT_REAL; STABILITY; GENERAL_PROOF` | `JUNCTION_REAL_ANALYSIS` | D6-J2；依赖实数完备性，不推广为一般有界有理列收敛 |
| I19 | 完备度量空间上的压缩映射；不动点存在与唯一 | C | `COMPLETE_METRIC; TOTAL_MAP; 1; AUTONOMOUS; COMPLETE_SPACE; ABSTRACT_METRIC; FIXED_POINT_EXISTENCE; GENERAL_PROOF` | `JUNCTION_COMPLETENESS` | D6-J3，Banach 1922；Cauchy 列与完备性不能由有限误差界替代 |
| I20 | 连续区间映射的 Sharkovskii forcing 与 realization；周期谱 | C | `REAL_INTERVAL; CONTINUOUS_MAP; 1; AUTONOMOUS; CONTINUOUS_REAL; ABSTRACT_REAL; GLOBAL_PERIODS; EXTERNAL_THEOREM` | `JUNCTION_CONTINUOUS_INTERVAL` | D6-J4，Sharkovskii 1964；不移植到不连续有理映射，Li–Yorke 1975 另列 |
| I21 | 实 Cauchy 方程的正则解与 Hamel 型解；解集分层 | C | `REAL_NUMBERS; FUNCTIONAL_EQUATION; NOT_APPLICABLE; NOT_APPLICABLE; ADDITIVE; ABSTRACT_REAL; ADDITIVE_SOLUTIONS; EXTERNAL_THEOREM` | `JUNCTION_CHOICE` | D6-J5；连续正则性、Hamel 基与选择工具分别保留，不作“首次”史学断言 |
| I22 | 二状态有理 Markov 核；有限步分布 | C | `FINITE_DISTRIBUTIONS; STOCHASTIC_KERNEL; 1; AUTONOMOUS; NOT_APPLICABLE; RATIONAL_MATRIX; FINITE_DISTRIBUTION; FINITE_COMPUTED_LOCAL` | `STOCHASTIC_INTERFACE` | 只核算明确列出的分布向量；不把分布更新当成单条确定性样本轨道，也不新增极限定理 |
| I23 | binary64 中的 \(x_{n+1}=4x_n(1-x_n)\)；截断机器轨道 | E | `FINITE_FLOAT_STATES; TOTAL_MAP; 1; AUTONOMOUS; FLOAT_ARITHMETIC; BINARY64; TRUNCATED_ORBIT; FLOAT_EXPERIMENT` | `FLOAT_ONLY` | 只报告实际机器前缀；不把舍入轨迹升级为精确实 logistic 轨道的周期或混沌证明 |
| I24 | Conway 1972 一般化迭代；精确判定状态 | D | `UNFROZEN; UNFROZEN; UNFROZEN; UNFROZEN; UNFROZEN; UNFROZEN; DECISION_STATUS; PENDING_SOURCE` | `LOGICAL_PENDING` | 原始精确输入类和判定谓词待第 8 轮回查；不得泛化成所有迭代不可判定 |
| I25 | 原始 Collatz 映射；全局终止问题 | E | `POSITIVE_INTEGERS; TOTAL_MAP; 1; AUTONOMOUS; PIECEWISE_AFFINE; INTEGER_EXACT; GLOBAL_TERMINATION; DEFERRED_TO_ROUND8` | `ROUND8_DEFERRED` | 共享文献 §5.3 的时间纪律；本章不冻结开放状态、最新验证范围或不可判定性 |
| I26 | \(f(x)=x/2\) 在 \(\mathbb Q\) 上从 1 出发；是否重复 | E | `RATIONALS; TOTAL_MAP; 1; AUTONOMOUS; LIPSCHITZ; RATIONAL_EXACT; REPETITION; GENERAL_PROOF` | `WARNING_EXACT_NOT_FINITE` | D7-P3；精确、有界、压缩仍不给出状态重复或不动点存在证明 |

### 6. 谱系审查方法

#### 6.1 方法 M7-2：用成对反例压力测试每一个箭头

**方法陈述**：凡准备写“坐标甲足以推出结论乙”，就尝试固定其余坐标，并构造两个在甲上相同、却因缺失条件而在乙上分歧的模型。找到一对即可否定该推理箭头，但不等于否定结论乙在所有模型中成立。

**经典例题**：D7-P4 的 \(f_N\) 与 \(g\) 共享任意指定的有限前缀，却在最终恒定上分歧；I10 与 I26 都使用精确有理数据，但前者具有明确有限不变网格，后者没有状态重复。两对例子分别打击“截断即全局”和“精确即有穷”。

**何时失效**：若两个模型在前提上并不真正相同，或所谓分歧结论并未在同一问题类型下表述，就不构成对该箭头的反例。一个有限反例也只否定全称推理，不证明另一极端全称命题。

#### 6.2 方法 M7-3：区属、回指和证据三向对账

**方法陈述**：每个登记单元必须有 A—E 区属、既有章节或文献回指、主张证据代码；每个区又必须反列其单元。审查时逐条核对定理假设，而不是只检查链接是否存在。

**经典例题**：I12 与 I19 都含压缩思想，但 I12 的不动点是假设且只主张有理有限误差，I19 则用 Cauchy 列和完备性证明存在性。三向对账把它们分别放入核心有限界与完备性接轨，而不是按共同关键词合并。

**何时失效**：`META` 只核书目，`PASSAGES` 只覆盖指定段落，局部程序只覆盖实际实例；任何一项都不能替代模型假设审查。链接有效也不证明定理被正确引用。

### 7. 失效分析矩阵

| 错误推断 | 反例或问题根源 | 正确路由 |
|---|---|---|
| 精确可编码就具有限状态 | I26 的 \(2^{-n}\) 全部精确却两两不同 | 单列无限精确状态；另找有限不变集 |
| 有界轨道必最终周期 | I26 有界但无重复 | 有界性、有限性和周期性分别登记 |
| 每时刻状态值有限就能套有限自治定理 | 任意 \(F_n\) 可随时间改变，D7-P1 的自然数时钟无限 | 检查时间周期；必要时保留无限自治化状态 |
| 二阶递推只需当前标量作状态 | I04 会丢失前一项；I05 还需检查窗口映射可逆性 | 使用充分记忆窗口 |
| 输出最小周期就是状态最小周期 | D7-P5 中输出恒为 0，状态为 \(n\) | 输出与完整状态分列 |
| 部分映射可以直接当作总体映射 | I08 在 0 无定义 | 保留停止，或显式加入吸收状态 |
| 压缩不等式证明不动点存在 | I13 在有理区间压缩但没有有理不动点 | 存在性账户与误差账户分开 |
| 看到足够长的轨道前缀即可判断全局命运 | D7-P4 的两条轨道共享任意指定前缀 | 有限命题有限验证，全称命题另证 |
| 浮点轨迹证明精确实轨道性质 | I23 的规则含舍入，模型已经改变 | 标为 `FLOAT_EXPERIMENT`；机器周期与实周期分开 |
| 连续区间定理可直接用于任意精确映射 | I20 的连续性是不可省略的假设 | 转入 `JUNCTION_CONTINUOUS_INTERVAL` 或另证离散片段 |
| 一般化不可判定就覆盖原始 Collatz | I24 的谓词尚待核，I25 是另一个精确问题 | 保留 `PENDING_SOURCE` 与 `DEFERRED_TO_ROUND8` |
| 有限分布更新就是确定性样本路径 | I22 演化的是分布，不指定单个随机结果 | 进入 `STOCHASTIC_INTERFACE` |
| 登记表完整就得到整支 L1 或问题已解 | 本章只有 26 个选定单元，第 8、9 轮尚未完成 | 只提交限定范围 L1 候选 |

### 8. 限定范围 L1 候选审查

#### 8.1 候选清单与实际状态

| 检查项 | 本章交付 | 当前判定与证据边界 |
|---|---|---|
| 冻结范围 | I01—I26，每个都是对象—问题—主张单元 | 只覆盖选定代表，不覆盖所有迭代与递推 |
| 坐标完整 | 每行显式列出 \(S,R,O,A,G,E,Q,V\) | I24 的未知保留 `UNFROZEN`，不以默认值补齐 |
| 五区互指 | A—E 各节反列单元，表中每行有区属 | 区属是范围路由，不是定理强度排名 |
| 理论回指 | 核心、正典和接轨单元回指 D2—D6 或明确书目 | 回指须满足假设；链接本身不构成证明 |
| 证明与计算分层 | D7-P1—D7-P5 为一般证明；有限实例由程序另核 | 程序不证明全称命题、外部定理或分类穷尽性 |
| 失效路径 | 13 条错误推断均有反例或接口说明 | 反例只否定指定推理，不制造相反全称断言 |
| 未知项 | I24 为 `PENDING_SOURCE`，I25 为 `DEFERRED_TO_ROUND8` | 不在第 7 轮预写第 8 轮的开放或不可判定结论 |

据此，本章形成 **`L1_CANDIDATE`：26 个冻结登记单元及其八坐标谱系的候选**。该标签不是章程意义上的 L1 通过裁决。第 9 轮仍须结合第 8 轮问题图谱、全书引用、习题、程序和交付包决定是否在相同或修正后的范围内授予 L1。

#### 8.2 不授予项与后续分工

本轮不授予 B2 整支 L1，不评价教程 L2，不涉及 L3，也不宣称 L4。I01—I26 被分类不等于它们的全部参数、全部公开问题或全部算法已经解决；A—E 五区也不构成一条从“容易”到“困难”的线性尺度。

第 8 轮应在精确问题单元上登记输入编码、复杂度、开放状态、不可判定性和计算记录，并重新核查 Conway 1972 与 Collatz 的当时状态。第 9 轮才做评级裁决。两轮均需独立授权，本章完成不自动启动其中任何一轮。

### 9. 习题

**习题 R7-1。** 为 Fibonacci 模 \(m\) 递推写出关键八坐标，并说明为什么阶数为 2、状态应取相邻项对，而不能只保留当前一项。

**习题 R7-2。** 设 \(F_{n+6}=F_n\) 且 \(S\) 有 14 个元素。用 D7-P1 给出约化状态空间和状态数。若只假设每个 \(F_n:S\to S\) 而没有时间周期，为什么不能据此得到同样的有限上界？

**习题 R7-3。** 不用极限，证明 I26 的轨道有界且没有任何两项相同。该例具体否定了哪一条谱系推理？

**习题 R7-4。** 对 \(N=3\)，写出 D7-P4 中两条轨道共享的前四项、第五项及它们之后的不同命运。为什么只报告任意固定的公共有限前缀，不足以判断全局命运？

**习题 R7-5。** 构造一个状态轨道不周期而输出轨道纯周期的系统，并说明这与“状态周期推出输出周期”是否矛盾。

**习题 R7-6。** 将 I08 用吸收状态扩展为总体映射，写出扩展规则。扩展后哪些内容变得方便，哪些关于原部分映射的区别仍必须保留？

**习题 R7-7。** 比较 I02 与 I03：哪一个全局纯周期，哪一个不是？各写出一个支持判断的精确理由，不以状态数上界代替最小周期。

**习题 R7-8。** I13 为什么不能使用完整 Banach 不动点定理得到有理不动点？若另外已经在该集合中给定一个不动点，D6-P4 才可以提供什么结论？

**习题 R7-9。** 为什么 I22 的有限分布计算不能直接回答“某个样本下一步必然处于哪个状态”？若只执行二进制浮点 logistic 迭代，又为什么不能把结果登记为精确实轨道的证明？

**习题 R7-10。** I20 与 I01 都谈周期，为什么前者不能因为后者存在有限图证明就被移入严格核心？至少需要保留哪项对象假设？

**习题 R7-11。** I24 和 I25 的证据代码分别是什么？为什么这两条代码比笼统写“都不可判定”更准确？

**习题 R7-12。** 本轮 `L1_CANDIDATE` 的精确对象是什么？列出至少四项它明确没有宣称的内容，并说明为何仍需第 9 轮。

### 10. 同步解答

**解 R7-1。** 状态空间为有限剩余对，规则为总体确定性映射，阶数为 2，自治，算术结构，整数精确编码，问题可为周期，证据为一般证明。转移是 \((u,v)\mapsto(v,u+v)\pmod m\)，所以初态必须含 \((a_n,a_{n+1})\)。只留当前项不能唯一确定下一项，也就不能应用确定性状态轨道定理。

**解 R7-2。** 约化状态为 \((r,x)\in\{0,\ldots,5\}\times S\)，共有 \(6\cdot14=84\) 个状态；由 D3-P1，约化轨道最终周期。没有 \(F_{n+6}=F_n\) 时，自治化需要 \((n,x)\in\mathbb N_0\times S\)，它有无限多个状态。有限值域本身不消除时间输入的无限变化。

**解 R7-3。** 归纳给出第 \(n\) 项 \(2^{-n}\)，故每项大于 0 且不超过 1。若 \(i<j\) 且两项相等，则 \(2^{j-i}=1\)，矛盾。因此轨道无重复，不可能最终周期。它否定“精确有理编码与有界性足以推出有限状态或最终周期”，但不否定其他有理系统可以周期。

**解 R7-4。** 两条轨道共享的前四项均为 \(0,1,2,3\)；第五项分别为 \(f_3\) 的 \(3\) 与 \(g\) 的 \(4\)。此后 \(f_3\) 永远取 3，而 \(g\) 继续得到 \(5,6,\ldots\)。所以公共有限前缀兼容两种不同全局命运；增加任何固定有限长度，也可用相应 \(N\) 重造同一问题。

**解 R7-5。** 取 \(f(n)=n+1\)、\(h(n)=0\)、初值 0。状态第 \(n\) 项为 \(n\)，没有重复；输出却恒为 0，纯周期且最小周期为 1。这不矛盾于正向结论：状态周期经固定输出函数确实给出输出周期，但反向推理不成立。

**解 R7-6。** 加入 \(\perp\)，令 \(\widehat f(n)=n-1\) 当 \(n>0\)，令 \(\widehat f(0)=\perp\)，并令 \(\widehat f(\perp)=\perp\)。这样可以统一使用总体映射和轨道记号，同时把停止保留为可见结局。原映射在 0 无定义这一事实并未被改写；扩展系统与原部分系统仍是两个形式对象。

**解 R7-7。** I02 中 \(\gcd(5,8)=1\)，故由 D4-P5 全局纯周期；实际上 \(5\) 模 \(8\) 可逆。I03 中 \(\gcd(2,4)=2\ne1\)，故不满足全局纯周期判据；例如从 0 得 \(0,1,3,3,\ldots\)，有非零尾长。8 和 4 只是状态数上界，不是任何轨道必然具有的最小周期。

**解 R7-8。** 完备性是完整 Banach 定理的核心假设，而 \(\mathbb Q\cap[1,3/2]\) 在该论证所需意义下不完备；本题的不动点还会满足 \(x^2=2\)，在有理集合中不存在。若另行给定一个有理不动点并验证压缩不等式，D6-P4 可给出有限步误差、唯一性和后验残差等结论，但这些仍以存在性已经入账为前提。

**解 R7-9。** Markov 核给出概率分布的更新，不把随机结果确定化；有限步分布中的正概率一般仍对应多个可能样本状态。浮点 logistic 则执行舍入后的机器运算，其轨道属于有限浮点模型。它可以验证机器前缀，却不能证明精确实数公式下的同一等式、周期或全局行为。

**解 R7-10。** I01 的有限鸽巢与图论证不使用连续性，而 I20 的标准对象是连续区间映射，完整 forcing 与 realization 理论使用区间和介值性质。有限图引理可以另行初等化，却不能因此消除 I20 的连续性。至少必须保留“实区间上的连续映射”这一对象假设，并保留其接轨区标记。

**解 R7-11。** I24 是 `PENDING_SOURCE`，表示精确原始陈述尚待核；I25 是 `DEFERRED_TO_ROUND8`，表示本章有意把开放状态和最新范围留给指定轮次。它们都不是 `UNDECIDABLE` 结论，更不构成“原始 Collatz 不可判定”的证据。精确代码保存了未知的原因和下一步工作。

**解 R7-12。** 候选对象是 I01—I26 这 26 个冻结单元的八坐标、区属、路由、回指、证据状态和失效路径。它没有宣称穷尽全部动力系统、解决表中全部问题、完成复杂度或不可判定性审查、授予 B2 整支 L1／L2／L3／L4，也没有用有限程序证明一般定理。第 9 轮还需纳入第 8 轮成果并复核全书依赖、习题、文献、程序和完整交付，故当前只能是候选。

### 11. 本轮完成边界与修订记录

本章完成八坐标谱系、D7-P1—D7-P5、M7-1—M7-3、26 个登记单元、A—E 五区互指、13 条失效路径、12 道习题与同步解答，并形成限定范围 L1 候选。共享文献升级为 v0.7；新增 Elaydi 条目只作教材接口和非穷尽性警示。

本轮没有修改第 1—6 轮旧正文或历史验证记录，没有启动第 8 轮，没有新增现时开放状态、预印本主张、外部计算机辅助证明或整支评级。随附程序只验证登记结构和明示有限实例；所有一般结论仍以正文证明及其来源为准。

- **2026-12-05，B2 第 7 轮，v0.1**：新建中英文《迭代谱系与分类》。将证据坐标绑定到具体主张；证明自治化、有限路由、精确无限、截断和输出五类边界命题；冻结 26 单元候选登记表，保留 Conway 与 Collatz 的待核接口，不预授任何整支级别。

- **2026-12-05，B2 第 9 轮勘误 B2-R9-C01**：将 I12 的参数接口由 \(0\le q<1\) 限缩为 \(0<q<1\)，使其与 D6-P4、D6-P6 完全一致。若把原回指扩展到 \(q=0\)，取 \(E_0>\varepsilon\)，D6-P6 的指标公式会给出 \(N=0\)，但按 \(0^0=1\) 在 \(n=0\) 仍有 \(q^nE_0=E_0>\varepsilon\)，故该端点不能纳入这组回指。第 1 轮 C2 的较弱有限误差命题不变；第 7 轮只形成候选的历史事实不改写，最终裁决另见第 9 轮全书复核记录。

## English Version

### 0. Document Status and Closure Criteria

This chapter belongs to Round 7 of B2, *Iteration and Recurrence*. Its task is to place the models, theorems, methods, and junction interfaces of the first six rounds into one auditable taxonomy and to freeze a registry of representative units. It does not reprove existing theorems, treat an object's name as its model, identify theoretical routing with a solution, or claim to exhaust every dynamical system, recurrence, or functional equation.

A **scoped L1 candidate** here means only that the 26 explicitly frozen “object–question–claim” units below have aligned eight classification coordinates, A–E zone assignments, theoretical routes, back-references to existing results, evidence statuses, and failure paths, and can therefore be submitted to the Round-9 review. It is not an L1 pass verdict and awards no branch-wide L1, L2, L3, or L4 to B2. A finite program checks only the registry structure and explicitly listed finite instances; it cannot prove taxonomic exhaustiveness.

The classification and its sources refer back to [*Axioms and Definitions*](公理与定义·Axioms%20and%20Definitions.md), [*Finite States and Functional Graphs*](有限状态与函数图·Finite%20States%20and%20Functional%20Graphs.md), [*Integers, Residues, and Exact Recurrences*](整数、模与精确递推·Integers,%20Residues,%20and%20Exact%20Recurrences.md), the [*Method Catalog*](方法目录·Method%20Catalog.md), and [*Junction Boundaries and Exact Interval Iteration*](接轨边界与精确区间迭代·Junction%20Boundaries%20and%20Exact%20Interval%20Iteration.md). Full bibliographic records and checking levels appear in [*Monographs and Primary Sources*](../专著与原始文献·Monographs%20and%20Primary%20Sources.md), v0.7. The accompanying [independent-check program](../验证·Verification/迭代谱系独立验算·Iteration%20Taxonomy%20Independent%20Checks.py) and [verification log](../验证·Verification/迭代谱系验证记录·Iteration%20Taxonomy%20Verification%20Log.md) have only their expressly stated scopes.

### 1. The Eight-Coordinate Taxonomy

#### 1.1 Registry Units and Coordinates

A registry unit is not an isolated formula, but

\[
U=(\mathcal M,\mathcal Q,\mathcal C),
\]

where \(\mathcal M\) is a complete model, \(\mathcal Q\) is the question asked, and \(\mathcal C\) is the claim actually registered. For a unit \(U\), record

\[
\mathfrak C(U)=(S,R,O,A,G,E,Q,V).
\]

The eight coordinates are state space, rule type, order, autonomy, regularity, input encoding, problem type, and evidence level. The last coordinate belongs to the claim \(\mathcal C\), not permanently to the object: “twenty numerical terms” and “termination for every input” over the same model can have entirely different evidence statuses.

If a coordinate has not been determined, write `UNFROZEN`; if it is meaningless for the model, write `NOT_APPLICABLE`. These are not interchangeable. The former requests further information, whereas the latter records a positive judgment that the coordinate does not apply.

#### 1.2 Canonical Values

| Coordinate | Meaning | Canonical values and principal checks used in this chapter |
|---|---|---|
| \(S\) | State space | `FINITE_SET`, `FINITE_RESIDUES`, `FINITE_VECTORS`, `INTEGERS`, `POSITIVE_INTEGERS`, `RATIONALS`, `RATIONAL_INTERVAL`, `RATIONAL_CIRCLE`, `REAL_INTERVAL`, `REAL_NUMBERS`, `COMPLETE_METRIC`, `FINITE_DISTRIBUTIONS`, `FINITE_FLOAT_STATES`, `UNFROZEN`. `FINITE_DISTRIBUTIONS` means a space of distributions on finite states, not that there are finitely many distributions |
| \(R\) | Rule type | `TOTAL_MAP`, `PARTIAL_MAP`, `TIME_DEPENDENT`, `SEQUENCE`, `STOCHASTIC_KERNEL`, `FUNCTIONAL_EQUATION`, `CONTINUOUS_MAP`, `UNFROZEN` |
| \(O\) | Order | `1`, `2`, `k`, `NOT_APPLICABLE`, `UNFROZEN`; a higher-order scalar recurrence additionally requires a check of sufficient memory states |
| \(A\) | Autonomy | `AUTONOMOUS`, `NONAUTONOMOUS`, `NOT_APPLICABLE`, `UNFROZEN` |
| \(G\) | Regularity and structural hypotheses | `DISCRETE`, `ARITHMETIC`, `PIECEWISE_AFFINE`, `LIPSCHITZ`, `C1_REAL`, `ORDERED_REAL`, `CONTINUOUS_REAL`, `COMPLETE_SPACE`, `ADDITIVE`, `FLOAT_ARITHMETIC`, `NOT_APPLICABLE`, `UNFROZEN` |
| \(E\) | Input encoding | `FINITE_TABLE`, `INTEGER_EXACT`, `RATIONAL_EXACT`, `RATIONAL_GRID`, `FINITE_SEQUENCE_EXACT`, `ABSTRACT_REAL`, `ABSTRACT_METRIC`, `RATIONAL_MATRIX`, `BINARY64`, `UNFROZEN`; abstract data can support a mathematical theorem without automatically supplying an algorithm |
| \(Q\) | Problem type | `CLOSED_FORM`, `FINAL_VALUE`, `TERMINATION`, `PERIOD`, `FINITE_ERROR`, `FIXED_POINT_EXISTENCE`, `ADDITIVE_SOLUTIONS`, `STABILITY`, `GLOBAL_PERIODS`, `FINITE_DISTRIBUTION`, `TRUNCATED_ORBIT`, `DECISION_STATUS`, `GLOBAL_TERMINATION`, `REPETITION` |
| \(V\) | Evidence level of this claim | `GENERAL_PROOF`, `FINITE_COMPUTED_LOCAL`, `FLOAT_EXPERIMENT`, `EXTERNAL_THEOREM`, `EXTERNAL_COMPUTER_ASSISTED`, `PREPRINT_CLAIM`, `OPEN_AS_OF`, `PENDING_SOURCE`, `DEFERRED_TO_ROUND8` |

These codes are working coordinates of this project, not a verbatim classification from a monograph. The official description of Elaydi's third edition of 2005 supplies only a broad textbook interface to difference equations and expressly acknowledges that its coverage is not every research area; it endorses neither this coordinate system nor the candidate verdict.

#### 1.3 Method M7-1: Register Model–Question–Claim before Choosing a Theory

**Statement**: First specify state, rule, order, autonomy, regularity, and encoding. Then separate the question from the registered claim. Only afterwards may a theorem be invoked. If one object has two questions or two kinds of evidence, split it into two units rather than attaching an ambiguous “solved” label to the object.

**Classical example**: The question “what is the least period?” for the rational rotation \(R_{p/q}\) is answered by the general proof D6-P3. Computing ten terms from one initial point, by contrast, is only `FINITE_COMPUTED_LOCAL`. The two units may share a model, but not an unproved strength of conclusion.

**When it fails**: Names such as “logistic map,” “Collatz,” and “Cauchy equation” leave state space, regularity, problem type, and evidence status unspecified. In particular, a floating-point implementation's trajectory cannot be registered directly as an orbital conclusion about the exact real map.

### 2. Routing Propositions and Proofs

#### 2.1 Proposition D7-P1: Autonomization and a Finite Clock for Nonautonomous Systems

**Model and hypotheses**: For every \(n\ge0\), let a total map \(F_n:S\to S\) be given, let \(x_0\in S\), and define

\[
x_{n+1}=F_n(x_n).
\]

On \(\mathbb N_0\times S\), define

\[
T(n,x)=(n+1,F_n(x)),
\qquad y_0=(0,x_0).
\]

If there is also a positive integer \(p\) such that \(F_{n+p}=F_n\) for every \(n\), define on \(\{0,\ldots,p-1\}\times S\)

\[
\overline T(r,x)=(r+1\bmod p,F_r(x)).
\]

**Conclusion**: The ordinary autonomized orbit satisfies \(y_n=(n,x_n)\) and uniquely determines the original recurrence. If the time rule has period \(p\), the reduced-clock orbit is likewise unique and projects to \(x_n\). When \(S\) is finite, the reduced state space has exactly \(p|S|\) states, so every reduced-state orbit is eventually periodic.

**Proof**: Since \(T\) is total, D2-P1 makes \(y_n\) unique. By induction on \(n\), if \(y_n=(n,x_n)\), then

\[
y_{n+1}=T(n,x_n)=(n+1,F_n(x_n))=(n+1,x_{n+1}).
\]

The proof for the periodic clock is identical; well-definedness follows from \(F_{r+p}=F_r\). Finiteness follows from a finite Cartesian product, and eventual periodicity then follows from D3-P1. QED.

**Source and boundary**: The autonomization construction is this chapter's direct extension of D2-P1 and D2-P2, with the general proof above. Arbitrary \(F_n\) need not compress to a finite clock. Even when \(S\) is finite, \(\mathbb N_0\times S\) remains infinite, so “the state values at each instant form a finite set” does not directly license the finite autonomous functional-graph theorem.

#### 2.2 Proposition D7-P2: Compatibility of the Finite-Core Route

**Model and hypotheses**: A unit is routed to `CORE_FINITE` and actually satisfies the following: sufficient memory states have been completed, the state space is finite, the rule is a total deterministic map, autonomy is `AUTONOMOUS`, inputs and comparisons are represented exactly as declared, and the question concerns periodicity of complete states rather than merely of an output.

**Conclusion**: D3-P1–D3-P3 apply to that complete state orbit. If the claim is accompanied by the corresponding general proof, eventual periodicity and canonical parameters may be registered. Routing alone supplies neither particular \((\mu,\lambda)\) nor a proof that Floyd's or Brent's algorithm has finished within a particular cost budget.

**Proof**: State completion removes the higher-order memory gap; totality and autonomy supply a fixed map \(f:S\to S\); finiteness is precisely the pigeonhole hypothesis of D3-P1. D3-P2 and D3-P3 then treat first repetition and equality of arbitrary pairs of terms. If only \(h(x_n)\) is observed, equal outputs need not mean equal states, so the hypotheses exclude treating output indices as complete-state indices. QED.

**Source and boundary**: This is a model-interface review of D2-P2 and D3-P1–D3-P3, not a new periodicity theorem. `FINITE_COMPUTED_LOCAL` may check returned parameters in one instance, while a general conclusion still needs a general proof. Conversely, an existing general proof does not imply that every particular parameter has actually been computed.

#### 2.3 Proposition D7-P3: Exact Encodability and Boundedness Do Not Imply a Finite State Space

**Model and hypotheses**: On \(\mathbb Q\), let \(f(x)=x/2\) and start at \(x_0=1\).

**Conclusion**: Every \(x_n\) has a finite exact rational encoding and \(0<x_n\le1\), but the orbit has no repetition and is therefore not eventually periodic. Its explicit orbit is

\[
x_n=2^{-n},\qquad n\ge0.
\]

**Proof**: The explicit formula follows by induction. If \(0\le i<j\) and \(x_i=x_j\), then \(2^{-i}=2^{-j}\), hence \(2^{j-i}=1\), contradicting \(j-i>0\). Thus all terms are pairwise distinct. An eventually periodic orbit must contain a repetition, so this orbit cannot be eventually periodic. The argument uses only rational arithmetic, induction, and integer powers, with no limit. QED.

**Source and boundary**: This warning example is proved here. It refutes the inference “exact encoding + boundedness ⇒ finite state space or eventual periodicity,” not the possibility that other bounded rational orbits are periodic. The tent map on a finite grid and rational rotations are legitimate examples in the opposite direction.

#### 2.4 Proposition D7-P4: A Truncated Orbit Cannot Decide a Global Divergence

**Model and hypotheses**: For every \(N\ge1\), define on \(\mathbb N_0\)

\[
f_N(x)=\min(x+1,N),
\qquad
g(x)=x+1.
\]

Consider the two orbits starting from \(0\).

**Conclusion**: Their first \(N+1\) terms are identical, namely \(0,1,\ldots,N\). Yet the orbit under \(f_N\) is constant from term \(N\) onward, whereas the orbit under \(g\) never repeats. Knowledge of that common prefix therefore cannot logically distinguish “eventually constant” from “never repeating.”

**Proof**: By induction for \(0\le n\le N\), term \(n\) of both orbits is \(n\). Afterwards \(f_N(N)=N\), so its orbit is constant. For \(g\), if \(i<j\) and terms \(i,j\) were equal, then \(i=j\), a contradiction. QED.

**Source and boundary**: This is a universal truncation warning constructed here, independent of numerical experiments. It does not say that finite computation is useless: finite computation can verify finite propositions, find counterexamples, and supply part of a certificate. What is rejected is silently completing an unexamined infinite suffix into a conclusion.

#### 2.5 Proposition D7-P5: Output Period Is Not State Period

**Model and hypotheses**: On \(\mathbb N_0\), take \(f(n)=n+1\), output function \(h(n)=0\), and initial state \(0\).

**Conclusion**: The state orbit is pairwise distinct, whereas the output orbit is constantly \(0\) and therefore has least period \(1\). Thus “the output is periodic” cannot imply “the complete state is periodic.”

**Proof**: State term \(n\) is \(n\), so there is no repetition; output term \(n\) is \(h(n)=0\), so all terms coincide. QED.

**Source and boundary**: This is a minimal counterexample accompanying D2's distinction between states and observed outputs. Conversely, a complete state orbit certainly determines its output orbit. If states are eventually periodic, so are the outputs, and the least output period divides the state period, although the tail length may shorten.

### 3. Core Lineages and Theoretical Back-References

#### 3.1 Finite States, Modular Systems, and Finite Memory

Finite noninjective functional graphs enter the “tail + period” and cycle–in-tree structure of D3-P1–D3-P4. Only if a map is globally invertible may the pure-periodicity conclusion D3-P5 be used. For an affine modular map \(x\mapsto ax+b\pmod m\), D4-P5 separates global pure periodicity from the existence of noncyclic states according to \(\gcd(a,m)=1\). The coefficients \(a,m\) must be checked; one initial point's periodicity cannot be promoted to global invertibility.

A higher-order modular recurrence first acquires a window state. The Fibonacci recurrence has the invertible memory state \((a_n,a_{n+1})\), whereas \(a_{n+2}=a_{n+1}\pmod m\) has state transition \((u,v)\mapsto(v,v)\), which is noninjective when \(m\ge2\). Both have a finite-state bound, but only the former satisfies D4-P7's global pure-periodicity route.

#### 3.2 Infinite but Exact Integer and Rational Systems

Integer successor, integer halving, exact nonautonomous recurrences, and rational rotations show that an infinite state space does not prevent a general proof. The available tools are respectively direct induction, well-founded descent, finite telescoping, and a reduced-denominator argument. They need not be forced into finite functional graphs, nor moved into real analysis merely because their state spaces are infinite.

D7-P3 is the key division in this lineage: rational encoding, boundedness, and stepwise computability still do not yield a finite state space. Only an additional proof that the orbit lies in an explicitly finite set permits a connection to D3-P1. A finite program may help check such a finite invariant set, but “the first many terms are bounded” does not prove that such a set exists.

#### 3.3 Partial, Nonautonomous, Observed, and Floating-Point Systems

A partial map must retain “undefined” as an outcome or be explicitly extended by an absorbing state. Deleting the blank after halting and then calling the original map total is invalid. A nonautonomous system receives a clock through D7-P1. If only partial readings are output, D7-P5 separates output period from state period.

A floating-point implementation is yet another model. A fixed floating-point format has finitely many machine states, so eventual periodicity of a total deterministic map on **that implementation** can be discussed separately. This proves something only about machine orbits, not about exact orbits of the corresponding real formula. Rounding mode, overflow, NaN, and platform differences must additionally be written into the machine rule rather than left as hidden hypotheses.

### 4. Mutual References between Zones A–E and the Text

#### 4.1 Zone A: Minimal Canonical Interfaces

Zone A registers I15 and I16 and refers back to D2-P5–D2-P11. The mature canon of linear recurrences, formal generating functions, finite differences, and the Josephus problem with step two is not rewritten here. What is registered is the minimal set of definitions, proof interfaces, and failure conditions needed for this treatise's coherence. “Canonical maturity” in Zone A does not bring every real-analytic or asymptotic topic into the elementary core.

#### 4.2 Zone B: The Constructed Strict Core

Zone B registers I01–I12 and I14. D2 supplies totality, state conversion, encoding, and conjugacy; D3 supplies finite functional graphs; D4 supplies residues and finite memory; D5 supplies invariants, termination, and finite telescoping; and D6-P1–D6-P7 supply exact interval maps, conditional contraction, and the rational Cauchy fragment. Although I26 is placed in Zone E for its warning role, its proof tools still belong to this strict core.

#### 4.3 Zone C: Analysis and Adjacent-Model Junctions

Zone C registers I17–I22. D6-J1–D6-J5 retain the additional hypotheses of derivatives, real completeness, a complete metric space, a continuous interval, and choice machinery, respectively. The two-state stochastic kernel additionally shows that “evolution of distributions on finite states” is not a single deterministic state orbit. Discussing sample paths requires a separate probabilistic model; a distribution vector cannot simply be called the inevitable state of one system.

#### 4.4 Zone D: A Precise Decision Boundary Awaiting Verification

Zone D registers only I24. The exact input class, encoding, and decision predicate of Conway 1972 remain `PENDING_SOURCE` in the shared bibliography, so this chapter does not state a precise form of its undecidability theorem. Zone D is not a receptacle for difficult problems: without an exact problem and source, neither a generalization, FRACTRAN, nor computational experience establishes undecidability for arbitrary iteration.

#### 4.5 Zone E: Warning Examples and Forbidden Transfers

Zone E registers I13, I23, I25, and I26. They respectively block the invalid paths “contraction implies a rational fixed point,” “a floating trajectory proves a real orbit,” “a generalized boundary automatically covers the original Collatz problem,” and “an exact bounded orbit is eventually periodic.” I25's open status and latest verification range are reserved for date-stamped checking in Round 8; this chapter makes no current-status assertion.

### 5. Frozen Registry of 26 Units

Each row lists its zone, eight coordinates \((S,R,O,A,G,E,Q,V)\), route, and basis in that order. A `route` denotes only a legitimate theoretical interface. “General proof” refers to a proof already written or an expressly identified external theorem; it does not mean that every number in the row has been computed. I24's unknown coordinates are substantive pending information and must not be filled with defaults.

| ID | Object–question unit | Zone | Eight coordinates \((S,R,O,A,G,E,Q,V)\) | route | Available basis and forbidden promotion |
|---|---|---|---|---|---|
| I01 | Nine-state noninjective functional graph; canonical periodic parameters from 0 | B | `FINITE_SET; TOTAL_MAP; 1; AUTONOMOUS; DISCRETE; FINITE_TABLE; PERIOD; GENERAL_PROOF` | `CORE_FINITE` | D3-P1–D3-P4; a finite program checks the instance only and proves no new theorem about every functional graph |
| I02 | \(T(x)=5x+3\pmod8\); global pure periodicity | B | `FINITE_RESIDUES; TOTAL_MAP; 1; AUTONOMOUS; ARITHMETIC; INTEGER_EXACT; PERIOD; GENERAL_PROOF` | `CORE_FINITE` | D4-P5; an invertible coefficient gives global pure periodicity, while state count 8 is not every start's least period |
| I03 | \(T(x)=2x+1\pmod4\); global pure periodicity | B | `FINITE_RESIDUES; TOTAL_MAP; 1; AUTONOMOUS; ARITHMETIC; INTEGER_EXACT; PERIOD; GENERAL_PROOF` | `CORE_FINITE` | D4-P4–D4-P5; the coefficient is noninvertible, and periodicity from some starts does not imply global pure periodicity |
| I04 | \(a_{n+2}=a_{n+1}+a_n\pmod m\); window states and periods | B | `FINITE_VECTORS; TOTAL_MAP; 2; AUTONOMOUS; ARITHMETIC; INTEGER_EXACT; PERIOD; GENERAL_PROOF` | `CORE_FINITE` | D4-P7–D4-P10; two adjacent terms are necessary, and modular periodicity implies nothing about unbounded integer Fibonacci terms |
| I05 | \(a_{n+2}=a_{n+1}\pmod m\), \(m\ge2\); whether global pure periodicity holds | B | `FINITE_VECTORS; TOTAL_MAP; 2; AUTONOMOUS; ARITHMETIC; INTEGER_EXACT; PERIOD; GENERAL_PROOF` | `CORE_FINITE` | D4-P7; \((u,v)\mapsto(v,v)\) is noninjective, and finite states guarantee only eventual periodicity |
| I06 | \(f(n)=n+1\) on \(\mathbb N_0\); whether states repeat | B | `INTEGERS; TOTAL_MAP; 1; AUTONOMOUS; ARITHMETIC; INTEGER_EXACT; REPETITION; GENERAL_PROOF` | `CORE_EXACT` | Direct induction; exact computability supplies neither a finite state space nor eventual periodicity |
| I07 | \(f(n)=\lfloor n/2\rfloor\) on \(\mathbb N_0\); whether a fixed point is reached | B | `INTEGERS; TOTAL_MAP; 1; AUTONOMOUS; ARITHMETIC; INTEGER_EXACT; TERMINATION; GENERAL_PROOF` | `CORE_TERMINATION` | D5-P3; strict descent lasts until 0, while weak descent alone cannot prove termination |
| I08 | Partial map \(f(n)=n-1\) defined only for \(n>0\); maximal orbit and halting | B | `INTEGERS; PARTIAL_MAP; 1; AUTONOMOUS; ARITHMETIC; INTEGER_EXACT; TERMINATION; GENERAL_PROOF` | `CORE_PARTIAL` | D2's partial-map convention and D5-P3; the map is undefined at 0, and no later term may be silently inserted |
| I09 | \(x_{n+1}=a_nx_n+b_n\), \(a_n\ne0\); a finite closed form | B | `RATIONALS; TIME_DEPENDENT; 1; NONAUTONOMOUS; ARITHMETIC; FINITE_SEQUENCE_EXACT; CLOSED_FORM; GENERAL_PROOF` | `CORE_NONAUTONOMOUS` | D5-P7; finite products and sums prove no infinite convergence, and zero coefficients require separate cases |
| I10 | Tent map restricted to \(G_m=\{k/m:0\le k\le m\}\); periods | B | `FINITE_SET; TOTAL_MAP; 1; AUTONOMOUS; PIECEWISE_AFFINE; RATIONAL_GRID; PERIOD; GENERAL_PROOF` | `CORE_FINITE` | D6-P1–D6-P2; finite-grid invariance does not automatically finitize every orbit on the rational interval |
| I11 | Reduced rational rotation \(R_{p/q}\); least period from every start | B | `RATIONAL_CIRCLE; TOTAL_MAP; 1; AUTONOMOUS; PIECEWISE_AFFINE; RATIONAL_EXACT; PERIOD; GENERAL_PROOF` | `CORE_EXACT` | D6-P3; the general proof uses coprimality and divisibility and implies no density or limit assertion for irrational rotations |
| I12 | Rational affine contraction \(f(x)=qx+(1-q)x_*\), \(0<q<1\); finite error | B | `RATIONAL_INTERVAL; TOTAL_MAP; 1; AUTONOMOUS; LIPSCHITZ; RATIONAL_EXACT; FINITE_ERROR; GENERAL_PROOF` | `CORE_EXACT` | D6-P4 and D6-P6; the fixed point is given, and finite error proves neither a real limit nor existence by itself |
| I13 | \(f(x)=x-(x^2-2)/4\) on \(\mathbb Q\cap[1,3/2]\); existence of a rational fixed point | E | `RATIONAL_INTERVAL; TOTAL_MAP; 1; AUTONOMOUS; LIPSCHITZ; RATIONAL_EXACT; FIXED_POINT_EXISTENCE; GENERAL_PROOF` | `WARNING_EXISTENCE_GAP` | D6-P5; contraction and self-mapping hold, but a fixed point would satisfy \(x^2=2\), so no rational fixed point exists |
| I14 | Rational Cauchy equation; all additive solutions | B | `RATIONALS; FUNCTIONAL_EQUATION; NOT_APPLICABLE; NOT_APPLICABLE; ADDITIVE; RATIONAL_EXACT; ADDITIVE_SOLUTIONS; GENERAL_PROOF` | `CORE_EXACT` | D6-P7; \(f(q)=qf(1)\) does not answer the full real-solution problem without regularity |
| I15 | Second-order linear recurrence with distinct rational roots; closed-form solutions | A | `RATIONALS; TOTAL_MAP; 2; AUTONOMOUS; ARITHMETIC; RATIONAL_EXACT; CLOSED_FORM; GENERAL_PROOF` | `CANONICAL_INTERFACE` | D2-P5–D2-P6; repeated roots, nonrational roots, and variable coefficients lie outside this interface |
| I16 | Josephus recurrence with step 2; closed-form interface | A | `POSITIVE_INTEGERS; TOTAL_MAP; NOT_APPLICABLE; AUTONOMOUS; ARITHMETIC; INTEGER_EXACT; CLOSED_FORM; GENERAL_PROOF` | `CANONICAL_INTERFACE` | D2-P10–D2-P11; it is not a fixed finite-window recurrence, and the binary closed form is not generalized to every step |
| I17 | \(C^1\) map on a real interval with \(|f'(x_*)|<1\); local attraction | C | `REAL_INTERVAL; TOTAL_MAP; 1; AUTONOMOUS; C1_REAL; ABSTRACT_REAL; STABILITY; GENERAL_PROOF` | `JUNCTION_REAL_ANALYSIS` | D6-J1; derivative continuity, the mean value theorem, and real limits cannot be deleted while retaining the same proof |
| I18 | Monotone bounded real sequence; convergence | C | `REAL_INTERVAL; SEQUENCE; NOT_APPLICABLE; NOT_APPLICABLE; ORDERED_REAL; ABSTRACT_REAL; STABILITY; GENERAL_PROOF` | `JUNCTION_REAL_ANALYSIS` | D6-J2; real completeness is essential, and the result does not extend to every bounded rational sequence |
| I19 | Contraction on a complete metric space; fixed-point existence and uniqueness | C | `COMPLETE_METRIC; TOTAL_MAP; 1; AUTONOMOUS; COMPLETE_SPACE; ABSTRACT_METRIC; FIXED_POINT_EXISTENCE; GENERAL_PROOF` | `JUNCTION_COMPLETENESS` | D6-J3 and Banach 1922; Cauchy sequences and completeness cannot be replaced by a finite error bound |
| I20 | Sharkovskii forcing and realization for continuous interval maps; period spectrum | C | `REAL_INTERVAL; CONTINUOUS_MAP; 1; AUTONOMOUS; CONTINUOUS_REAL; ABSTRACT_REAL; GLOBAL_PERIODS; EXTERNAL_THEOREM` | `JUNCTION_CONTINUOUS_INTERVAL` | D6-J4 and Sharkovskii 1964; no transfer to discontinuous rational maps, and Li–Yorke 1975 remains separate |
| I21 | Regular and Hamel-type solutions of the real Cauchy equation; stratification of the solution set | C | `REAL_NUMBERS; FUNCTIONAL_EQUATION; NOT_APPLICABLE; NOT_APPLICABLE; ADDITIVE; ABSTRACT_REAL; ADDITIVE_SOLUTIONS; EXTERNAL_THEOREM` | `JUNCTION_CHOICE` | D6-J5; continuous regularity, Hamel bases, and choice machinery remain separate, with no historical “first” claim |
| I22 | Two-state rational Markov kernel; finite-step distributions | C | `FINITE_DISTRIBUTIONS; STOCHASTIC_KERNEL; 1; AUTONOMOUS; NOT_APPLICABLE; RATIONAL_MATRIX; FINITE_DISTRIBUTION; FINITE_COMPUTED_LOCAL` | `STOCHASTIC_INTERFACE` | Only listed distribution vectors are computed; distribution updates are not one deterministic sample orbit, and no limit theorem is added |
| I23 | \(x_{n+1}=4x_n(1-x_n)\) in binary64; a truncated machine orbit | E | `FINITE_FLOAT_STATES; TOTAL_MAP; 1; AUTONOMOUS; FLOAT_ARITHMETIC; BINARY64; TRUNCATED_ORBIT; FLOAT_EXPERIMENT` | `FLOAT_ONLY` | Report only the actual machine prefix; rounded trajectories are not proofs of periodicity or chaos for the exact real logistic orbit |
| I24 | Conway's 1972 generalized iteration; precise decision status | D | `UNFROZEN; UNFROZEN; UNFROZEN; UNFROZEN; UNFROZEN; UNFROZEN; DECISION_STATUS; PENDING_SOURCE` | `LOGICAL_PENDING` | The original exact input class and decision predicate await Round 8; no generalization to undecidability of every iteration |
| I25 | Original Collatz map; global termination | E | `POSITIVE_INTEGERS; TOTAL_MAP; 1; AUTONOMOUS; PIECEWISE_AFFINE; INTEGER_EXACT; GLOBAL_TERMINATION; DEFERRED_TO_ROUND8` | `ROUND8_DEFERRED` | Temporal discipline in §5.3 of the shared bibliography; this chapter freezes no open status, latest verification range, or undecidability claim |
| I26 | \(f(x)=x/2\) on \(\mathbb Q\), starting at 1; whether terms repeat | E | `RATIONALS; TOTAL_MAP; 1; AUTONOMOUS; LIPSCHITZ; RATIONAL_EXACT; REPETITION; GENERAL_PROOF` | `WARNING_EXACT_NOT_FINITE` | D7-P3; exactness, boundedness, and contraction still supply neither a state repetition nor a fixed-point existence proof |

### 6. Taxonomy-Audit Methods

#### 6.1 Method M7-2: Stress-Test Every Arrow with Paired Counterexamples

**Statement**: Before writing “coordinate A suffices for conclusion B,” try to hold the other coordinates fixed and construct two models that agree on A but diverge on B because a missing condition differs. One pair refutes that inferential arrow; it does not show that conclusion B fails in every model.

**Classical example**: The maps \(f_N\) and \(g\) in D7-P4 share any prescribed finite prefix but diverge on eventual constancy. I10 and I26 both use exact rational data, yet the former has an explicit finite invariant grid while the latter has no state repetition. These pairs respectively rebut “truncation implies global behavior” and “exactness implies finiteness.”

**When it fails**: If the two models do not genuinely share the premises, or their alleged divergence is not stated under the same problem type, they do not refute that arrow. A finite counterexample also refutes only a universal inference; it does not prove the opposite universal assertion.

#### 6.2 Method M7-3: Reconcile Zone, Back-Reference, and Evidence in Three Directions

**Statement**: Every registry unit must have an A–E zone, a back-reference to an existing chapter or source, and an evidence code for its claim. Every zone must in turn list its units. Audit the theorem hypotheses one by one rather than merely checking that links resolve.

**Classical example**: Both I12 and I19 involve contraction. In I12 the fixed point is a hypothesis and the claim concerns only rational finite error; I19 uses Cauchy sequences and completeness to prove existence. The three-way audit places them respectively at the core finite bound and the completeness junction rather than merging them by a shared keyword.

**When it fails**: `META` checks bibliography, `PASSAGES` covers only designated passages, and a local program covers only actual instances. None replaces a review of model hypotheses. A valid link likewise does not prove that a theorem has been cited correctly.

### 7. Failure-Analysis Matrix

| Invalid inference | Counterexample or source of the defect | Correct route |
|---|---|---|
| Exact encodability implies a finite state space | In I26, every \(2^{-n}\) is exact, yet all are distinct | Register an infinite exact state space; separately find a finite invariant set |
| A bounded orbit is eventually periodic | I26 is bounded but has no repetition | Register boundedness, finiteness, and periodicity separately |
| Finite state values at each instant license the finite autonomous theorem | Arbitrary \(F_n\) can change with time, and D7-P1's natural-number clock is infinite | Check temporal periodicity; if necessary retain an infinite autonomized state |
| A second-order recurrence needs only the current scalar as state | I04 loses the preceding term; I05 additionally requires an invertibility check of the window map | Use a sufficient memory window |
| The least output period is the least state period | In D7-P5, output is constantly 0 while the state is \(n\) | Separate outputs from complete states |
| A partial map can be treated directly as total | I08 is undefined at 0 | Preserve halting or explicitly add an absorbing state |
| A contraction inequality proves fixed-point existence | I13 contracts on a rational interval but has no rational fixed point | Separate the existence ledger from the error ledger |
| A sufficiently long observed prefix determines global fate | The two orbits in D7-P4 share any prescribed prefix | Verify finite propositions finitely; prove universal propositions separately |
| A floating-point trajectory proves a property of the exact real orbit | I23 includes rounding and therefore changes the model | Mark it `FLOAT_EXPERIMENT`; separate machine periods from real periods |
| A continuous-interval theorem applies directly to every exact map | Continuity in I20 is an indispensable hypothesis | Use `JUNCTION_CONTINUOUS_INTERVAL` or separately prove a discrete fragment |
| Undecidability of a generalization covers the original Collatz problem | I24's predicate remains to be checked, and I25 is another precise problem | Retain `PENDING_SOURCE` and `DEFERRED_TO_ROUND8` |
| A finite distribution update is a deterministic sample path | I22 evolves a distribution and does not specify an individual random outcome | Enter `STOCHASTIC_INTERFACE` |
| A complete registry yields branch-wide L1 or solved problems | This chapter has only 26 selected units, and Rounds 8 and 9 remain unfinished | Submit only a scoped L1 candidate |

### 8. Review of the Scoped L1 Candidate

#### 8.1 Candidate Checklist and Actual Status

| Check | Delivery in this chapter | Current judgment and evidential boundary |
|---|---|---|
| Frozen scope | I01–I26, each an object–question–claim unit | Covers only selected representatives, not every iteration and recurrence |
| Complete coordinates | Every row explicitly lists \(S,R,O,A,G,E,Q,V\) | I24's unknowns remain `UNFROZEN` rather than receiving defaults |
| Mutual zone references | Each A–E section lists its units, and every row has a zone | Zone assignment routes scope; it does not rank theorem strength |
| Theoretical back-references | Core, canonical, and junction units refer to D2–D6 or explicit bibliography | References must satisfy hypotheses; a link alone is not a proof |
| Separation of proof and computation | D7-P1–D7-P5 are general proofs; finite instances are checked separately by the program | The program proves no universal proposition, external theorem, or taxonomic exhaustiveness |
| Failure paths | Thirteen invalid inferences each have a counterexample or interface note | A counterexample rejects the specified inference, not an opposite universal assertion |
| Unknown items | I24 is `PENDING_SOURCE`, and I25 is `DEFERRED_TO_ROUND8` | Round 7 does not prewrite Round 8's open or undecidability conclusions |

Accordingly, this chapter forms **`L1_CANDIDATE`: a candidate for the eight-coordinate taxonomy of the 26 frozen registry units**. This label is not an L1 pass verdict under the charter. Round 9 must still incorporate the Round-8 problem map and review the whole book's citations, exercises, programs, and delivery package before deciding whether to award L1 within the same or a corrected scope.

#### 8.2 Non-Awards and the Division of Later Work

This round awards no branch-wide L1 to B2, evaluates no pedagogical L2, does not address L3, and claims no L4. Classifying I01–I26 does not mean that all their parameters, open problems, or algorithms have been solved. Nor are Zones A–E a linear scale from “easy” to “difficult.”

Round 8 should register input encodings, complexity, open status, undecidability, and computational records for precise problem units, with date-stamped rechecking of Conway 1972 and Collatz. Only Round 9 makes the rating decision. Both rounds require separate authorization; completing this chapter starts neither automatically.

### 9. Exercises

**Exercise R7-1.** Give the decisive eight coordinates for the Fibonacci recurrence modulo \(m\), and explain why its order is 2 and its state should be a pair of adjacent terms rather than only the current term.

**Exercise R7-2.** Suppose \(F_{n+6}=F_n\) and \(S\) has 14 elements. Use D7-P1 to give the reduced state space and its cardinality. If one assumes only that every \(F_n:S\to S\), without temporal periodicity, why is the same finite bound unavailable?

**Exercise R7-3.** Without using limits, prove that the orbit in I26 is bounded and has no two equal terms. Which taxonomic inference does this example specifically refute?

**Exercise R7-4.** For \(N=3\), write the shared first four terms of the two orbits in D7-P4, their fifth terms, and their different fates afterwards. Why does reporting any fixed common finite prefix not suffice to decide global fate?

**Exercise R7-5.** Construct a system whose state orbit is nonperiodic but whose output orbit is purely periodic. Does this contradict “state periodicity implies output periodicity”?

**Exercise R7-6.** Extend I08 to a total map by an absorbing state and write the extended rule. What becomes more convenient after extension, and which distinctions about the original partial map must still be retained?

**Exercise R7-7.** Compare I02 and I03. Which is globally purely periodic and which is not? Give one exact reason supporting each judgment, without replacing least periods by state-count bounds.

**Exercise R7-8.** Why cannot I13 use the full Banach fixed-point theorem to obtain a rational fixed point? If a fixed point in that set is additionally given, what may D6-P4 then provide?

**Exercise R7-9.** Why cannot the finite distribution computation in I22 directly answer “in which state must a particular sample be after the next step”? And why does executing a binary floating-point logistic iteration not prove a property of the exact real orbit?

**Exercise R7-10.** Both I20 and I01 concern periods. Why does the finite-graph proof for the latter not move the former into the strict core? Which object hypothesis must at least be retained?

**Exercise R7-11.** What are the evidence codes for I24 and I25? Why are these codes more accurate than calling both simply “undecidable”?

**Exercise R7-12.** What is the precise object of this round's `L1_CANDIDATE`? List at least four things it expressly does not claim, and explain why Round 9 is still necessary.

### 10. Synchronous Solutions

**Solution R7-1.** The state space consists of finite residue pairs, the rule is a total deterministic map, the order is 2, the system is autonomous and arithmetic, inputs are exact integers, the question may concern periods, and the evidence is a general proof. The transition is \((u,v)\mapsto(v,u+v)\pmod m\), so the initial state must contain \((a_n,a_{n+1})\). The current term alone does not determine the next term, and the deterministic-state-orbit theorem therefore cannot be applied to it.

**Solution R7-2.** The reduced states are \((r,x)\in\{0,\ldots,5\}\times S\), totaling \(6\cdot14=84\). By D3-P1, every reduced orbit is eventually periodic. Without \(F_{n+6}=F_n\), autonomization requires \((n,x)\in\mathbb N_0\times S\), which is infinite. A finite value space does not eliminate infinite variation in the time input.

**Solution R7-3.** Induction gives term \(n\) as \(2^{-n}\), so every term is positive and at most 1. If \(i<j\) and the terms are equal, then \(2^{j-i}=1\), a contradiction. Thus there is no repetition and no eventual periodicity. The example refutes “exact rational encoding and boundedness suffice for a finite state space or eventual periodicity,” without denying that other rational systems may be periodic.

**Solution R7-4.** Both orbits share the first four terms \(0,1,2,3\); their fifth terms are respectively \(3\) for \(f_3\) and \(4\) for \(g\). Afterwards \(f_3\) remains at 3, whereas \(g\) continues with \(5,6,\ldots\). A common finite prefix is therefore compatible with two global fates. Any fixed longer finite length admits the same construction with a corresponding \(N\).

**Solution R7-5.** Take \(f(n)=n+1\), \(h(n)=0\), and initial state 0. State term \(n\) is \(n\), with no repetition; output is constantly 0, purely periodic with least period 1. This does not contradict the forward implication: state periodicity does yield output periodicity under a fixed output function, but the converse fails.

**Solution R7-6.** Add \(\perp\), set \(\widehat f(n)=n-1\) when \(n>0\), set \(\widehat f(0)=\perp\), and set \(\widehat f(\perp)=\perp\). This permits uniform total-map and orbit notation while keeping halting visible as an outcome. It does not rewrite the fact that the original map is undefined at 0; the extended system and the original partial system remain two formal objects.

**Solution R7-7.** In I02, \(\gcd(5,8)=1\), so D4-P5 gives global pure periodicity; indeed, \(5\) is invertible modulo \(8\). In I03, \(\gcd(2,4)=2\ne1\), so the global pure-periodicity criterion fails. For example, starting at 0 gives \(0,1,3,3,\ldots\), with a nonzero tail. The numbers 8 and 4 are state-count bounds, not necessarily the least period of any orbit.

**Solution R7-8.** Completeness is a central hypothesis of the full Banach theorem, and \(\mathbb Q\cap[1,3/2]\) is not complete in the sense required by that argument. A fixed point would additionally satisfy \(x^2=2\), which has no solution in this rational set. If a rational fixed point is separately given and the contraction inequality is verified, D6-P4 can supply finite-step errors, uniqueness, and an a posteriori residual bound, all still conditional on existence having already entered the ledger.

**Solution R7-9.** A Markov kernel updates probability distributions and does not deterministicize a random outcome. Positive probabilities in a finite-step distribution generally correspond to several possible sample states. Floating-point logistic iteration instead executes rounded machine arithmetic, so its orbit belongs to a finite floating-point model. It can verify a machine prefix but cannot prove the same equalities, periods, or global behavior for the exact real formula.

**Solution R7-10.** I01's finite pigeonhole and graph arguments use no continuity. I20's standard object is a continuous interval map, and the full forcing and realization theory uses interval and intermediate-value properties. A finite-graph lemma may separately be elementarized, but this does not eliminate continuity from I20. At minimum, the object hypothesis “a continuous map on a real interval” and its junction-zone label must be retained.

**Solution R7-11.** I24 is `PENDING_SOURCE`: its precise original statement still awaits checking. I25 is `DEFERRED_TO_ROUND8`: this chapter deliberately reserves its open status and latest range for the designated round. Neither code is an `UNDECIDABLE` conclusion, and neither supplies evidence that the original Collatz problem is undecidable. The precise codes preserve both the reason for uncertainty and the next required work.

**Solution R7-12.** The candidate object is the eight coordinates, zone assignments, routes, back-references, evidence statuses, and failure paths of the 26 frozen units I01–I26. It does not claim to exhaust every dynamical system, solve every problem in the table, complete the complexity or undecidability review, award branch-wide B2 L1/L2/L3/L4, or prove general theorems by a finite program. Round 9 must still incorporate Round 8 and review whole-book dependencies, exercises, sources, programs, and the complete delivery, so the present status can only be a candidate.

### 11. Boundary Completed in This Round and Revision History

This chapter completes the eight-coordinate taxonomy, D7-P1–D7-P5, M7-1–M7-3, 26 registry units, mutual A–E references, thirteen failure paths, and twelve exercises with synchronous solutions, and forms a scoped L1 candidate. The shared bibliography advances to v0.7; the new Elaydi entry serves only as a textbook interface and a warning against exhaustiveness.

This round has not modified old Round-1–6 treatises or historical verification logs, started Round 8, added a current open status, preprint claim, external computer-assisted proof, or branch-wide rating. The accompanying program verifies only registry structure and expressly listed finite instances; every general conclusion rests on the proof and sources in the text.

- **5 December 2026, B2 Round 7, v0.1**: Created the bilingual *Iteration Taxonomy and Classification*. Bound the evidence coordinate to particular claims; proved the five boundary propositions on autonomization, finite routing, exact infinite states, truncation, and outputs; froze the 26-unit candidate registry; retained pending interfaces for Conway and Collatz; and awarded no branch-wide level in advance.

- **5 December 2026, B2 Round 9, correction B2-R9-C01**: Narrowed I12's parameter interface from \(0\le q<1\) to \(0<q<1\), exactly matching D6-P4 and D6-P6. If the old back-reference were extended to \(q=0\) with \(E_0>\varepsilon\), the index formula in D6-P6 would give \(N=0\), yet at \(n=0\), using \(0^0=1\), one would still have \(q^nE_0=E_0>\varepsilon\). That endpoint therefore cannot belong to this pair of back-references. The weaker finite-error proposition C2 from Round 1 is unchanged. The historical fact that Round 7 produced only a candidate is not rewritten; the final verdict appears separately in the Round-9 whole-book review.
