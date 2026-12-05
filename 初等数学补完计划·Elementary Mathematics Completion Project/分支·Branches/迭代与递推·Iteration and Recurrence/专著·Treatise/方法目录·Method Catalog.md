# 方法目录：不变量、下降与坐标变换·Method Catalog: Invariants, Descent, and Coordinate Changes

## 中文版

### 0. 文档状态与适用范围

本文件是 B2《迭代与递推·Iteration and Recurrence》专著的第 5 轮单元。它把前面各章已经分散使用的证明组织成可复用的方法目录：不变量、弱单调量、严格下降、定量势函数、字典序下降、不变量与终止性的组合、有限伸缩、仿射归一化和半共轭。每个方法均按“方法陈述→经典例题→何时失效”书写；方法名称不替代具体假设。

不变量原理、派生变量和终止性的教学出处为 Lehman–Leighton–Meyer《Mathematics for Computer Science》2015-05-18 修订稿 §5.4，以及 Abel–Chapman–Demaine 2024 年 Lecture 04；实际核读范围见[《专著与原始文献》](../专著与原始文献·Monographs%20and%20Primary%20Sources.md) §§1.11—1.12。状态与轨道语言承接[《公理与定义》](公理与定义·Axioms%20and%20Definitions.md)，有限伸缩承接 D2-P8，共轭承接 D2-P4，带余除法与模轨道承接[《整数、模与精确递推》](整数、模与精确递推·Integers,%20Residues,%20and%20Exact%20Recurrences.md)。所有结论都在本文冻结的模型中重新证明。

本章允许使用一个二元转移关系 \(s\to t\) 表示状态机；它可以确定，也可以在同一状态给出多种选择。固定初始状态为 \(s_0\)。一次执行是满足初始条件和逐条转移规则的有限或无限状态序列；没有出边的状态称为终态。确定性总体映射 \(f:S\to S\) 是特例，此时 \(s\to t\) 恰表示 \(t=f(s)\)。本章不把非确定选择解释成随机选择，也不赋予概率。

除特别说明外，数、序列和势函数均在整数或有理数中精确计算。证据分为**一般证明**与**精确有限计算**；后者只标为 `FINITE_COMPUTED local`。本章没有浮点实验、外部计算机辅助证明、预印本主张或开放状态判断。实数轨道的极限、连续性、导数判别、单调有界收敛、解析生成函数和渐近分析均留待相应接轨单元，不在本章偷渡使用。

### 1. 不变量：把可达性证明改写为归纳

#### 1.1 保持谓词、可达不变量与不可达性

**命题 D5-P1（不变量原理及不可达推论；文献出处为 Lehman–Leighton–Meyer 2015，Definition 5.4.5 与 pp. 135—136 的 Invariant Principle；另见 Abel–Chapman–Demaine 2024，Theorem 2 与 Corollary 3）。**

**模型与假设**：给定状态集合 \(S\)、初始状态 \(s_0\) 和转移关系 \(\to\)。谓词 \(P\) 满足：

1. 初始成立，即 \(P(s_0)\) 为真；
2. 逐步保持，即对任意 \(s,t\in S\)，若 \(P(s)\) 且 \(s\to t\)，则 \(P(t)\)。

**结论**：每个可达状态都满足 \(P\)。特别地，若某状态 \(r\) 不满足 \(P\)，则 \(r\) 不可达。

**证明**：对执行长度作归纳。长度为零的执行只有 \(s_0\)，由初始条件知 \(P(s_0)\)。设所有至多经过 \(n\) 次转移所达状态均满足 \(P\)。若 \(r\) 经 \(n+1\) 次转移到达，则存在经 \(n\) 次转移到达的 \(s\)，使 \(s\to r\)。归纳假设给出 \(P(s)\)，保持性给出 \(P(r)\)。故所有有限执行所达状态都满足 \(P\)。若 \(P(r)\) 为假，上述全称结论直接排除其可达性。证毕。

**不可推出项**：一个谓词恰在所有可达状态上为真，不表示它在任意不可达状态上也必须逐步保持；不变量原理只要求选定谓词具有保持性。反过来，若初始条件未验证，也不能只凭保持性推出可达不变量。此外，证明某个目标不可达不等于枚举出了全部可达状态。

#### 1.2 方法 M5-1：先找保持量，再检查目标是否破坏它

**方法陈述**：把题目规则冻结为状态与转移；寻找在每种转移下都保持的谓词或剩余类；分别验证初始状态和所有转移类型；最后比较目标状态。若目标破坏该谓词，不可达性即由 D5-P1 得到。若目标满足该谓词，只能说它没有被这个不变量排除，不能据此断言可达。

**经典例题：9 加仑与 3 加仑水壶。** 状态为
\[
(b,\ell)\in S=\{0,1,\ldots,9\}\times\{0,1,2,3\},
\]
其中两个坐标分别表示大水壶和小水壶中的水量，初态为 \((0,0)\)。允许的操作是：把任一水壶装满或倒空；把小水壶倒入大水壶，直至小水壶空或大水壶满；或反向倒水，直至大水壶空或小水壶满。例如，小到大的一次转移为
\[
(b,\ell)\to(b+t,\ell-t),
\qquad t=\min(\ell,9-b),
\]
其余五类操作同样由容量和当前水量唯一确定，但选择哪类操作由执行者决定。

令 \(P(b,\ell)\) 表示“\(b\) 与 \(\ell\) 都是 3 的倍数”。初态显然满足。装满或倒空只把坐标改为 9、3 或 0，它们都是 3 的倍数。若倒水前两个坐标均为 3 的倍数，则剩余容量 \(9-b\) 与 \(3-\ell\) 也是 3 的倍数，故上述 \(t\) 及反向倒水时的相应水量也都是 3 的倍数；倒水后两坐标仍满足 \(P\)。因此任何可达状态的两坐标均为 3 的倍数，第一坐标为 4 的状态全部不可达。

有限状态图的实际枚举另见独立验算程序。枚举结果只核对这条具体规则下的局部状态图；上述不可达结论则由不变量对全部执行成立。

**何时失效**：只检查“装满”和“倒空”而漏掉“倒水”，不构成保持性证明。目标若也是 3 的倍数，例如第一坐标为 6，不变量本身不提供可达路径。容量、起始水量或操作规则改变后，必须重新寻找不变量；不能把 3 的倍数机械套到 5 加仑与 3 加仑的另一模型。

### 2. 弱单调量、严格下降与定量预算

#### 2.1 有限整数区间上的弱单调稳定

**命题 D5-P2（整数区间上的单调稳定及步数界；本文为《施工校准与勘误》C3 的整数区间化与定量改写）。**

**模型与假设**：固定整数 \(A\le B\)，令
\[
I=\{A,A+1,\ldots,B\}.
\]
映射 \(f:I\to I\)，初值 \(x_0\in I\)，且对所有 \(x\in I\) 都有
\[
x\le f(x).
\]
轨道由 \(x_{n+1}=f(x_n)\) 生成。

**结论**：轨道最终恒定。更精确地，存在
\[
0\le N\le B-x_0
\]
使 \(x_N=x_{N+1}\)，并对所有 \(n\ge N\) 有 \(x_n=x_N\)。若改为 \(f(x)\le x\)，则相应界为 \(N\le x_0-A\)。

**证明**：每次尚未稳定的转移都满足 \(x_{n+1}>x_n\)。由于两项都是整数，这等价于 \(x_{n+1}\ge x_n+1\)。若有 \(k\) 次严格上升，则
\[
B\ge x_{n_k}\ge x_0+k,
\]
故 \(k\le B-x_0\)。取第一次满足 \(x_N=x_{N+1}\) 的时刻；这样的时刻在至多 \(B-x_0\) 次转移内出现。由确定性，若 \(x_N\) 在下一步不变，则以后每一步也都不变。非增情形对 \(-x_n\) 使用同一论证。证毕。

**不可推出项**：这里同时使用了整数值、明确有限界和单向弱单调。把有限整数区间换成有界有理区间后，结论已经失效。例如在 \(I=\mathbb Q\cap[0,1]\) 上定义固定映射 \(f(x)=(x+1)/2\)，并取 \(x_0=0\)。由 \(1-f(x)=(1-x)/2\) 归纳得到
\[
x_n=1-2^{-n},
\qquad
x_{n+1}-x_n=2^{-(n+1)}>0.
\]
轨道严格递增、始终位于 \(I\) 内，却没有任何一项在下一步保持不变。本例不依赖也不证明实数极限命题。

#### 2.2 方法 M5-2：把“半不变量”写成可检验的单向不等式

**方法陈述**：选择一个派生变量 \(\Phi\)，证明它在每一步都满足 \(\Phi(t)\ge\Phi(s)\) 或 \(\Phi(t)\le\Phi(s)\)。若其值域是有限整数区间，应用 D5-P2 得到最终稳定和步数界；若值域不是有限离散集合，则必须另找严格下降、有限状态或其他论证，不能仅凭“有界且单调”结束证明。

**经典例题**：在 \(I=\{0,1,\ldots,10\}\) 上定义
\[
f(x)=\min(x+1,10).
\]
取 \(\Phi(x)=x\)。它每步非减，且从 0 到 10 恰有十次严格上升，因此从 \(x_0=0\) 出发的轨道为
\[
0,1,2,\ldots,10,10,\ldots
\]
最早稳定时刻为 \(N=10\)，与 D5-P2 的上界 \(B-x_0=10\) 相等。

**何时失效**：弱下降或弱上升允许原地不动，所以它们本身不排除无限执行。只有再加入有限离散值域、严格变化条件或其他进度证据，才能得到稳定或终止。也不要把“不是递减”误写成“非减”；前者并未给出每步不等式。

#### 2.3 自然数严格下降与终止

**命题 D5-P3（自然数值严格下降终止及步数上界；文献出处为 Lehman–Leighton–Meyer 2015，Theorem 5.4.7；另见 Abel–Chapman–Demaine 2024，Theorem 4）。**

**模型与假设**：状态机上存在派生变量
\[
\Phi:S\to\mathbb N=\{0,1,2,\ldots\},
\]
并且每条转移 \(s\to t\) 都满足
\[
\Phi(t)<\Phi(s).
\]

**结论**：不存在无限执行。从 \(s_0\) 出发的任何执行至多有 \(\Phi(s_0)\) 次转移。

**证明**：自然数严格下降等价于每次至少减少 1。若一次执行已有 \(N\) 次转移，逐项相加得
\[
\Phi(s_N)\le\Phi(s_0)-N.
\]
左端非负，故 \(N\le\Phi(s_0)\)。若存在无限执行，取 \(N=\Phi(s_0)+1\) 即得矛盾。证毕。

**不可推出项**：若派生变量取实数或有理数值，仅知 \(\Phi(t)<\Phi(s)\) 不足以终止，因为下降量可以无限缩小而没有统一正下界。若只知道弱下降 \(\Phi(t)\le\Phi(s)\)，恒等转移就会产生无限执行。即使得到步数上界 \(\Phi(s_0)\)，它也可能非常宽松，不等于实际步数。

#### 2.4 方法 M5-3：用一个严格下降量排除无限循环

**方法陈述**：为每个非终态转移指定自然数进度量，验证所有转移类型都使其严格减少。证明终态条件与所需输出之间关系时，另写部分正确性论证；不要把“会停止”和“停止时答案正确”合成一句未证明的话。

**经典例题**：在正整数状态上反复执行
\[
n\longmapsto\left\lfloor\frac n2\right\rfloor,
\]
并以 0 为唯一终态。若 \(n>0\)，则 \(\lfloor n/2\rfloor<n\)，故 \(\Phi(n)=n\) 严格下降，算法必终止且转移数至多 \(n\)。例如从 37 出发得到
\[
37,18,9,4,2,1,0,
\]
实际为 6 次转移。这个数值轨迹是局部核对，终止性则由一般不等式证明。

**何时失效**：把规则改为 \(n\longmapsto n\) 后，\(\Phi(n)=n\) 仍弱下降，却可无限执行。把规则改为 \(n\longmapsto n+1\) 后，原进度量不再下降。若状态还含未记录的寄存器，仅证明输出坐标下降也不足以证明完整状态机终止。

#### 2.5 有正下界下降的定量势函数

**命题 D5-P4（有理势函数的统一步数界；本文为 Lehman–Leighton–Meyer 2015 Theorem 5.4.7 的定量推广；经典排序实例出处为 Abel–Chapman–Demaine 2024，Theorem 6）。**

**模型与假设**：存在 \(\Phi:S\to\mathbb Q\)、有理下界 \(L\) 和正有理数 \(\delta>0\)，使所有状态都满足 \(\Phi(s)\ge L\)，且每条转移 \(s\to t\) 都满足
\[
\Phi(s)-\Phi(t)\ge\delta.
\]
记初始值为 \(\Phi_0=\Phi(s_0)\)。

**结论**：不存在无限执行；任何执行的转移次数 \(N\) 满足
\[
\boxed{N\le\left\lfloor\frac{\Phi_0-L}{\delta}\right\rfloor.}
\]

**证明**：经过 \(N\) 次转移后，累加每步下降量得到
\[
\Phi(s_N)\le\Phi_0-N\delta.
\]
利用 \(\Phi(s_N)\ge L\)，得到 \(N\delta\le\Phi_0-L\)。因 \(N\) 为整数且 \(\delta>0\)，即有所述向下取整上界。若执行无限，取超过该上界的有限前缀即矛盾。证毕。

**不可推出项**：没有统一的 \(\delta>0\) 时，不能从逐点正值下降量推出这种界。该命题估计的是转移次数，不自动等于算术运算次数、比较次数或实际运行时间。下界 \(L\) 也不必真的被某状态达到。

#### 2.6 方法 M5-4：优先寻找每步消耗可累计的预算

**方法陈述**：先计算一步中哪些无序对、余量、容量或误差预算发生变化，再把局部变化累加为全局界。若每步恰下降同一常数，还能得到精确执行长度；若只知至少下降 \(\delta\)，则使用 D5-P4 的上界。

**经典例题：任意顺序的相邻交换排序。** 状态是固定长度 \(n\) 的序列。只要存在相邻两项 \(a_i>a_{i+1}\)，就允许交换它们；没有这样的相邻对时停止。定义逆序数
\[
\operatorname{Inv}(a)=|\{(i,j):i<j,\ a_i>a_j\}|.
\]
交换一对相邻反序项时，其他位置不动。对任一第三位置 \(k\)，涉及位置 \(i,i+1\) 的两个逆序对合计不变，因为被比较的两个值只是互换；其余不含这两个位置的对完全不变。唯独 \((i,i+1)\) 从一对逆序变为非逆序。因此
\[
\operatorname{Inv}(a')=\operatorname{Inv}(a)-1.
\]
由 D5-P3 或 D5-P4，无论每次选择哪一对，算法都终止，并且总交换次数恰为初始逆序数，至多为
\[
\frac{n(n-1)}2.
\]
终止时所有相邻项满足 \(a_i\le a_{i+1}\)，沿指标链传递即得整个序列非降。这里“任意策略下交换次数相同”是精确计数结论，不是平均实验。

例如
\[
(4,1,3,2)
\]
有 4 个逆序对。一种执行依次给出
\[
(4,1,3,2),(1,4,3,2),(1,3,4,2),(1,3,2,4),(1,2,3,4),
\]
恰用 4 次交换。

**何时失效**：交换不相邻两项可能同时改变多个逆序对，不能沿用“每步恰减 1”。允许交换相等项会造成无意义循环，也不符合本例的严格反序条件。逆序数界只针对这里的相邻交换过程，不评价其他排序算法的最优性或渐近运行时间。

#### 2.7 字典序下降：允许低坐标被重置

对固定 \(r\ge1\)，在 \(\mathbb N^r\) 上定义字典序：\(x<_{\mathrm{lex}}y\) 当且仅当在第一个不同的坐标 \(i\) 处有 \(x_i<y_i\)。这仍是一个完全由有限坐标比较定义的精确关系。

**命题 D5-P5（有限维自然数字典序的良基性及终止推论；良序终止背景见 Lehman–Leighton–Meyer 2015，Theorem 5.4.8；以下字典序证明由本文给出）。**

**模型与假设**：固定 \(r\ge1\)，使用上述 \(<_{\mathrm{lex}}\)。

**结论**：

1. \(\mathbb N^r\) 中不存在无限严格字典序下降序列。
2. 若状态机具有派生变量 \(\Phi:S\to\mathbb N^r\)，且每条转移都满足 \(\Phi(t)<_{\mathrm{lex}}\Phi(s)\)，则不存在无限执行。

**证明**：第 1 条对 \(r\) 归纳。\(r=1\) 时就是自然数无无限严格下降序列。设结论对 \(r\) 成立，考虑 \(\mathbb N^{r+1}\) 中任一序列
\[
z_n=(a_n,b_n),\qquad a_n\in\mathbb N,\quad b_n\in\mathbb N^r.
\]
若它严格字典序下降，则第一坐标序列 \(a_n\) 非增。自然数非增序列只能严格下降有限多次，故存在 \(N\) 和 \(c\)，使所有 \(n\ge N\) 都有 \(a_n=c\)。从这个时刻以后，严格下降只能发生在尾部坐标，故 \(b_N,b_{N+1},\ldots\) 是 \(\mathbb N^r\) 中的无限严格下降序列，与归纳假设矛盾。第 1 条成立。

若状态机存在无限执行，把 \(\Phi\) 作用于其状态即产生第 1 条所排除的序列，故第 2 条成立。证毕。

**不可推出项**：字典序终止不自动给出仅由初值计算的自然数步数界。例如允许
\[
(a,b)\to(a,b-1)\quad(b>0),
\qquad
(a,0)\to(a-1,M)\quad(a>0,\ M\in\mathbb N)
\]
时，第一类转移降低第二坐标，第二类转移降低第一坐标、却把第二坐标重置为任意大的 \(M\)。从固定初态 \((1,0)\) 出发仍不能无限执行；但先选择 \((1,0)\to(0,M)\)，再逐步降低第二坐标，就得到 \(M+1\) 次转移，故有限执行长度没有仅由初值确定的统一上界。字典序也不能随意换成任意有限维乘积序；坐标分别非增并不足以保证严格下降。

#### 2.8 方法 M5-5：按优先级组织多阶段进度

**方法陈述**：若一个阶段内部靠第二坐标下降，而阶段切换会重置第二坐标、但使第一坐标下降，就把它们排成字典序。逐类检查转移，特别检查重置步骤究竟降低哪一个更高优先级坐标。

**经典例题**：在 \(\mathbb N^2\) 上，除 \((0,0)\) 为终态外，定义确定性转移
\[
(a,b)\to
\begin{cases}
(a,b-1),&b>0,\\
(a-1,a+2),&b=0,\ a>0.
\end{cases}
\]
第一类转移保持 \(a\) 并降低 \(b\)；第二类转移降低 \(a\)。故 \((a,b)\) 在字典序下严格下降，机器必终止。从 \((2,1)\) 出发的轨道为
\[
\begin{aligned}
&(2,1),(2,0),(1,4),(1,3),(1,2),(1,1),\\
&(1,0),(0,3),(0,2),(0,1),(0,0),
\end{aligned}
\]
共 10 次转移。重置步骤 \((2,0)\to(1,4)\) 使普通和 \(a+b\) 从 2 增至 5，却不破坏字典序下降。

**何时失效**：若重置步骤不降低任何高优先级坐标，字典序论证即失效。若坐标可取全部整数而非自然数，低坐标可能无限下降，也不能直接应用 D5-P5。终止证明本身不给出上述例题以外的通用精确步数公式。

### 3. 组合方法：不变量负责正确性，下降负责终止

#### 3.1 Euclid 算法作为双轨证明

**命题 D5-P6（除法版 Euclid 的部分正确性、终止与返回值；文献出处为 Shoup Version 2.0，§4.2；部分正确性／终止的分解参照 Lehman–Leighton–Meyer 2015 §5.4.5）。**

**模型与假设**：输入整数 \(a\ge b>0\)。状态为 \((x,y)\)，其中 \(x\ge y\ge0\)，初态为 \((a,b)\)。当 \(y>0\) 时，唯一转移为
\[
(x,y)\longmapsto(y,\rho_y(x)),
\]
这里 \(\rho_y(x)\) 是 \(x\) 除以 \(y\) 的最小非负剩余；当 \(y=0\) 时停止并返回 \(x\)。约定 \(\gcd(u,0)=u\)（\(u\ge0\)）。

**结论**：算法必在至多 \(b\) 次转移后停止，且返回值为 \(\gcd(a,b)\)。

**证明**：先证正确性不变量
\[
\gcd(x,y)=\gcd(a,b).
\]
初态显然成立。若 \(x=qy+r\)、\(0\le r<y\)，则整数 \(d\) 同时整除 \(x,y\) 当且仅当它同时整除 \(y,r\)：由 \(r=x-qy\) 得一个方向，由 \(x=qy+r\) 得另一个方向。因此 \(\gcd(x,y)=\gcd(y,r)\)，转移保持该不变量。若算法到达 \((g,0)\)，返回
\[
g=\gcd(g,0)=\gcd(a,b).
\]
这先给出“一旦停止便正确”的部分正确性。

再证终止。每次转移的第二坐标由 \(y>0\) 变为 \(r<y\)，故自然数派生变量 \(\Phi(x,y)=y\) 严格下降。由 D5-P3，不存在无限执行，且转移次数至多 \(\Phi(a,b)=b\)。唯一不能继续转移的状态满足 \(y=0\)，故必到达返回状态。部分正确性与终止性合并，得到结论。证毕。

**不可推出项**：上界 \(b\) 通常很宽松，不是 Lamé 型精细估计。若 \(a<b\)，应先交换或重新验证不变量；若 \(y=0\)，不能再定义除以 \(y\) 的转移。负整数输入须先明确绝对值和剩余约定。该证明没有把“返回时正确”单独误当成“必然返回”。

#### 3.2 方法 M5-6：把正确性证书与进度证书分列

**方法陈述**：先列一个保持目标关系的不变量，证明任何终态若可达就满足要求；再列一个严格下降量，证明终态必达。两列可以共享状态，却承担不同逻辑任务。最后才合并为“必终止且答案正确”。

**经典例题**：对 \((252,105)\) 运行上述算法：
\[
252=2\cdot105+42,
\qquad105=2\cdot42+21,
\qquad42=2\cdot21+0.
\]
状态依次为
\[
(252,105),(105,42),(42,21),(21,0).
\]
每次最大公因数不变，故返回 \(21=\gcd(252,105)\)。实际 3 次转移小于粗略上界 105。

**何时失效**：只写“每步最大公因数不变”会漏掉终止；只写“余数下降”会漏掉返回值为何正确。若把某一步剩余误算为大于除数，不仅数值错误，也会同时破坏状态不变量和下降证明。

### 4. 有限伸缩：把递推改写为可逐项相消的差

#### 4.1 非零系数下的加权归一化

**命题 D5-P7（一阶变系数递推的加权有限伸缩；本文为 D2-P8 的直接应用，有限差分背景参照 Graham–Knuth–Patashnik 1994 §2.6）。**

**模型与假设**：在有理数域中给定序列 \(a_n\ne0\)、\(b_n\) 和初值 \(x_0\)，递推为
\[
x_{n+1}=a_nx_n+b_n,\qquad n\ge0.
\]
定义累积乘积
\[
P_0=1,
\qquad
P_n=\prod_{j=0}^{n-1}a_j\quad(n\ge1).
\]

**结论**：对所有 \(n\ge0\)，
\[
\boxed{x_n=P_n\left(x_0+\sum_{j=0}^{n-1}\frac{b_j}{P_{j+1}}\right),}
\]
其中 \(n=0\) 时空和为 0。

**证明**：所有 \(P_n\ne0\)，故可定义 \(y_n=x_n/P_n\)。由 \(P_{n+1}=a_nP_n\) 得
\[
y_{n+1}
=\frac{a_nx_n+b_n}{a_nP_n}
=y_n+\frac{b_n}{P_{n+1}}.
\]
因此
\[
y_{n+1}-y_n=\frac{b_n}{P_{n+1}}.
\]
对 \(j=0,\ldots,n-1\) 使用 D2-P8 的有限伸缩，得
\[
\frac{x_n}{P_n}=y_n=y_0+\sum_{j=0}^{n-1}\frac{b_j}{P_{j+1}}.
\]
注意 \(y_0=x_0\)，两边乘以 \(P_n\) 即得结论。证毕。

**不可推出项**：某个 \(a_j=0\) 时，对应 \(P_{j+1}=0\)，上述归一化不能越过该步。此时可按零系数前后分段，或改用不含除法的展开。公式只含有限乘积和有限和，不说明任何无限乘积或级数收敛，也不是一般高阶递推的通解。

#### 4.2 方法 M5-7：先制造相邻项之差，再求和

**方法陈述**：若递推含有逐步变化的乘性因子，先除以累积乘积，把方程化为 \(y_{n+1}-y_n=c_n\)。若问题本身是有限和，则反向寻找 \(c_n=C_{n+1}-C_n\)。所有分子、分母和指标范围必须明确，不能只靠观察前几项猜测相消模式。

**经典例题**：设 \(x_0=2\)，且
\[
x_{n+1}=(n+1)x_n+(n+1)!.
\]
这里 \(P_n=n!\)，并且
\[
\frac{b_n}{P_{n+1}}=\frac{(n+1)!}{(n+1)!}=1.
\]
故
\[
\boxed{x_n=n!(n+2)}.
\]
前七项为
\[
2,3,8,30,144,840,5760.
\]
同一思想也给出有限和恒等式
\[
k\cdot k!=(k+1)!-k!,
\qquad
\sum_{k=0}^{n}k\cdot k!=(n+1)!-1.
\]
这些是有限代数恒等式，不需要把因子 \(n+1\) 看成连续变量或求导。

**何时失效**：若未先核对 \(a_n\ne0\)，除以 \(P_n\) 可能无意义。若把增量分母 \(P_{j+1}\) 错写成 \(P_j\)，右端增量的分母会整体错位。有限和公式也不能自动延伸为无限和；后者需要另行定义和证明。

### 5. 换元、共轭与半共轭

#### 5.1 仿射迭代的不动点归一化

**命题 D5-P8（有理仿射映射的分案闭式；为 D2-P4 的直接应用，迭代函数方程背景见 Kuczma–Choczewski–Ger 1990）。**

**模型与假设**：在 \(\mathbb Q\) 上定义
\[
f(x)=ax+b,
\]
其中 \(a,b,x_0\in\mathbb Q\)，轨道满足 \(x_{n+1}=f(x_n)\)。约定 \(0^0=1\)。

**结论**：若 \(a=1\)，则
\[
x_n=x_0+nb.
\]
若 \(a\ne1\)，令
\[
x_*=\frac{b}{1-a},
\]
则 \(f(x_*)=x_*\)，并且
\[
\boxed{x_n=x_*+a^n(x_0-x_*).}
\]

**证明**：\(a=1\) 时，每步只增加 \(b\)，由归纳即得。若 \(a\ne1\)，分母 \(1-a\) 非零，故 \(x_*\) 是唯一有理不动点。作双射坐标变换
\[
\phi(x)=x-x_*,
\qquad
\phi^{-1}(y)=y+x_*.
\]
计算得
\[
\phi(f(\phi^{-1}(y)))
=a(y+x_*)+b-x_*
=ay,
\]
因为 \((a-1)x_*+b=0\)。新系统为 \(y_{n+1}=ay_n\)，故 \(y_n=a^ny_0\)。由 D2-P4 或直接的 \(\phi\) 归纳，返回原坐标即得公式。证毕。

**不可推出项**：该命题不声称当 \(|a|<1\) 时发生实数收敛；这类结论属于分析接轨。若状态限制为整数，\(x_*\) 可能不是整数，换元后的系统不必保持原状态集合。模算术中若 \(a-1\) 不可逆，不能照搬除以 \(1-a\) 的步骤；固定模下应优先使用 D4-P4 的统一几何和形式。

#### 5.2 方法 M5-8：先消去常数项，再使用幂轨道

**方法陈述**：对精确仿射映射，先分 \(a=1\) 与 \(a\ne1\)。后者求出不动点并令 \(y=x-x_*\)，把仿射迭代化为纯乘法。最后必须换回原坐标，并用初值验证 \(n=0\) 和至少一个后续步骤。

**经典例题**：令
\[
f(x)=3x+2,
\qquad x_0=0.
\]
不动点为 \(x_*=-1\)，换元 \(y=x+1\) 得 \(y_{n+1}=3y_n\)、\(y_0=1\)。所以
\[
\boxed{x_n=3^n-1}.
\]
前七项为
\[
0,2,8,26,80,242,728.
\]

**何时失效**：把不动点写成 \(b/(a-1)\) 会产生符号错误；本文分母为 \(1-a\)。若 \(a=1\)，除以 \(1-a\) 无意义，但平移公式仍然简单。若在模 \(m\) 下直接要求同一公式，还必须检查除法合法性、不动点存在性和唯一性，不能只检查形式上出现了 \(a-1\)。

#### 5.3 非双射坐标也能向前传递轨道

**命题 D5-P9（半共轭的轨道投影及倒数平方例题；一般共轭背景见 Kuczma–Choczewski–Ger 1990，本文为非双射情形自行证明）。**

**模型与假设**：设 \(f:S\to S\)、\(g:U\to U\)，映射 \(\Phi:U\to S\) 不要求单射或满射，但满足
\[
\Phi\circ g=f\circ\Phi.
\]
给定 \(u_0\in U\)，令 \(u_{n+1}=g(u_n)\)、\(x_0=\Phi(u_0)\)、\(x_{n+1}=f(x_n)\)。

**结论**：对所有 \(n\ge0\)，
\[
\boxed{x_n=\Phi(u_n)=\Phi(g^n(u_0)).}
\]
特别地，在 \(U=\mathbb Q\setminus\{0\}\)、\(S=\mathbb Q\) 上取
\[
g(u)=u^2,
\qquad
\Phi(u)=u+u^{-1},
\qquad
f(x)=x^2-2,
\]
若 \(x_0=u_0+u_0^{-1}\)，则
\[
\boxed{x_n=u_0^{2^n}+u_0^{-2^n}.}
\]

**证明**：一般结论对 \(n\) 归纳。\(n=0\) 即 \(x_0=\Phi(u_0)\)。若 \(x_n=\Phi(u_n)\)，则
\[
x_{n+1}=f(x_n)=f(\Phi(u_n))=\Phi(g(u_n))=\Phi(u_{n+1}).
\]
对特殊例题，有
\[
\Phi(g(u))=u^2+u^{-2}
=(u+u^{-1})^2-2
=f(\Phi(u)).
\]
并且 \(u_n=u_0^{2^n}\) 始终非零。代入一般结论即得闭式。证毕。

**不可推出项**：\(\Phi(u)=\Phi(u^{-1})\)，所以这里的 \(\Phi\) 不是单射，不能使用 D2-P4 关于保持尾长和最小周期的结论。由 \(x_i=x_j\) 不能反推 \(u_i=u_j\)。闭式只覆盖具有指定表示的初值；它也没有证明每个有理数 \(x_0\) 都能写成某个非零有理数与其倒数之和。

#### 5.4 方法 M5-9：验证交换关系，而不是假设坐标可逆

**方法陈述**：猜测参数化 \(\Phi\) 后，逐点验证 \(\Phi(g(u))=f(\Phi(u))\)。若成立，就能把参数轨道向前投影为原系统轨道。另行列出 \(\Phi\) 的单射性、满射性和定义域；这些信息决定哪些周期或可达性结论能够反向提升。

**经典例题**：取 \(u_0=2\)，则 \(x_0=5/2\)，并且
\[
x_1=\frac{17}{4},
\qquad
x_2=\frac{257}{16},
\qquad
x_3=\frac{65537}{256}.
\]
直接平方并减 2 与代入上述闭式完全一致。取 \(u_0=1/2\) 会产生同一条 \(x\) 轨道，这正说明参数坐标不是双射。

**何时失效**：若只验证一两个初值而未证明交换恒等式，不能把计算巧合提升为一般方法。若 \(\Phi\) 在某点无定义，或 \(g\) 把参数带出定义域，归纳也不能继续。若需要由目标轨道反推参数轨道的最小周期，则必须另有单射性或其他证据。

### 6. 方法选择、统一核对表与证据边界

#### 6.1 按所需结论选择方法

| 方法 | 最直接的识别信号 | 能证明什么 | 最常见的误用 |
|---|---|---|---|
| M5-1 不变量 | 所有合法操作保持同一谓词、模类或代数关系 | 可达状态的必要条件、目标不可达 | 漏检一种操作；把“未被排除”当作可达 |
| M5-2 弱单调量 | 派生变量每步非增或非减 | 有限整数区间上的最终稳定及界 | 偷换为有理／实数单调有界收敛 |
| M5-3 自然数严格下降 | 每步至少消耗一个自然数单位 | 无无限执行、粗步数界 | 把弱下降或无正下界的实下降当成同一工具 |
| M5-4 定量势函数 | 每步至少下降固定正有理数，且有全局下界 | 向下取整的转移次数上界 | 把转移次数等同于完整运行时间 |
| M5-5 字典序下降 | 低坐标可重置，高优先级坐标在重置时下降 | 多阶段过程终止 | 误用乘积序；忽略重置步骤 |
| M5-6 双轨证明 | 正确性关系保持不变，另一个量严格下降 | 必终止且返回正确结果 | 只证部分正确性或只证终止 |
| M5-7 有限伸缩 | 可制造相邻差，或可除以非零累积乘积 | 精确有限和、变系数一阶递推闭式 | 除以零；把有限和升级为无限和 |
| M5-8 仿射归一化 | 平移后只剩乘法，且除法合法 | 有理仿射轨道的分案闭式 | 忘记 \(a=1\)；在模 \(m\) 下非法除以 \(a-1\) |
| M5-9 半共轭 | 非双射参数化满足交换关系 | 从参数轨道向前得到目标闭式 | 由投影相等反推参数相等或周期不变 |

#### 6.2 固定实例核对表

下表数值由正文直接推导，并在独立程序中复算。程序结果一律只登记为 `FINITE_COMPUTED local`。

| 对象 | 正文固定结果 |
|---|---|
| 9／3 加仑水壶 | 可达状态恰有 8 个：\((0,0),(0,3),(3,0),(3,3),(6,0),(6,3),(9,0),(9,3)\)；第一坐标为 4 的状态不可达 |
| 整数稳定 | \(f(x)=\min(x+1,10)\) 从 0 出发在第 10 步首次到 10，此后恒定 |
| 相邻交换排序 | \((4,1,3,2)\) 初始逆序数为 4，任意合法策略都恰用 4 次交换；至多 \(n(n-1)/2\) 是一般上界 |
| 字典序机器 | 从 \((2,1)\) 出发经 10 次转移到 \((0,0)\)；普通和 \(a+b\) 在重置时上升 |
| Euclid | \((252,105)\to(105,42)\to(42,21)\to(21,0)\)，返回 21 |
| 加权伸缩 | \(x_0=2\)、\(x_{n+1}=(n+1)x_n+(n+1)!\) 给出 \(x_n=n!(n+2)\)，前七项为 \(2,3,8,30,144,840,5760\) |
| 仿射归一化 | \(x_{n+1}=3x_n+2\)、\(x_0=0\) 给出 \(x_n=3^n-1\) |
| 半共轭 | \(u_0=2\) 时，\(x^2-2\) 轨道前三步后为 \(17/4,257/16,65537/256\) |

#### 6.3 证据分层

1. D5-P1—D5-P9 均已在明确模型下给出一般证明；文献承担方法和标准背景归属，不代替本文证明。
2. 状态图枚举、固定轨道、有限排列与有理数等式核对均为 `FINITE_COMPUTED local`。它们不证明任意容量、任意长度或任意参数下的全称命题。
3. 本章没有使用浮点轨迹，没有把程序运行成功升级为终止定理，也没有引入外部计算机辅助证明、预印本主张或开放问题状态。
4. “方法目录完成”只表示本章列出的九个接口完成，不预授 B2 整支 L1／L2／L3／L4，更不意味着所有迭代问题已经方法闭合。

### 7. 习题

**习题 R5-1。** 状态为整数，初态为 \(1\)。每一步允许 \(x\to x+2\) 或 \(x\to3x\)。证明所有可达状态都是奇数，并证明 12 不可达。若目标改为 9，这个不变量能否证明可达？

**习题 R5-2。** 构造一个三状态例子，使谓词 \(P\) 在所有可达状态上为真，却不是整个状态集合上的保持谓词。由此说明“可达不变量”和“保持谓词”为什么不能混同。

**习题 R5-3。** 在 \(\{0,1,\ldots,20\}\) 上令
\[
f(x)=\min(x+2,20),
\qquad x_0=1.
\]
求首次到达不动点的精确时刻，并比较 D5-P2 给出的上界。

**习题 R5-4。** 给出一个具有自然数值弱下降派生变量、却存在无限执行的状态机。为什么它不违背 D5-P3？

**习题 R5-5。** 在 \(\mathbb N\) 上，只要 \(x\ge3\) 就执行 \(x\to x-3\)，否则停止。从 \(x_0=100\) 出发，求实际转移次数，并用 D5-P4 给出上界。

**习题 R5-6。** 对 §2.8 的字典序机器，从 \((2,1)\) 列出完整轨道并核对转移次数。指出普通和 \(a+b\) 在哪一步严格上升，以及为什么不影响终止证明。

**习题 R5-7。** 用 D5-P6 的状态转移计算 \(\gcd(252,105)\)，写出每次带余除法、终止依据和返回值正确性依据。

**习题 R5-8。** 设
\[
x_0=1,
\qquad
x_{n+1}=(n+1)x_n+(n+1)!.
\]
用 D5-P7 求闭式，并化到最简形式。

**习题 R5-9。** 只用有限伸缩证明
\[
\sum_{k=0}^{n}k\cdot k!=(n+1)!-1.
\]
不得以计算前若干项代替一般证明。

**习题 R5-10。** 对 \(f(x)=5x-8\)、\(x_0=3\)，用不动点归一化求 \(x_n\)，并直接代回递推核验。

**习题 R5-11。** 在模 6 下考虑
\[
x_{n+1}\equiv3x_n+1\pmod6.
\]
证明它没有不动点。再从 \(x_0=0\) 求轨道的前五个状态和正典参数，并说明为什么此处不需要除以 \(3-1\)。

**习题 R5-12。** 对 D5-P9 的 \(\Phi(u)=u+u^{-1}\)，证明 \(u\) 与 \(u^{-1}\) 投影到同一状态。再证明不存在非零有理数 \(u\) 使 \(1=u+u^{-1}\)。最后从 \(u_0=2\) 核对 \(x_3=65537/256\)。

### 8. 习题解答

**解 R5-1。** 初态 1 为奇数。若 \(x\) 为奇数，则 \(x+2\) 仍为奇数，\(3x\) 也是两个奇数之积，故两种转移都保持奇数谓词。由 D5-P1，所有可达状态均为奇数；12 为偶数，所以不可达。9 虽为奇数，但这个不变量只给出必要条件，不能证明可达。事实上本例有 \(1\to3\to9\)，可达性需要另行给出这条执行。

**解 R5-2。** 取
\[
S=\{0,1,2\},
\qquad s_0=0,
\]
唯一转移为 \(1\to2\)。令 \(P(0)=P(1)=真\)、\(P(2)=假\)。唯一可达状态为 0，故 \(P\) 在全部可达状态上为真；但 \(P(1)\) 为真且 \(1\to2\)，而 \(P(2)\) 为假，所以 \(P\) 不是保持谓词。前者描述可达集合上的结论，后者是可在归纳步骤中使用的逐边条件。

**解 R5-3。** 对 \(0\le n\le9\)，有 \(x_n=2n+1\)，直至 \(x_9=19\)。下一步为
\[
x_{10}=\min(21,20)=20,
\]
此后 \(f(20)=20\)。故首次到达不动点的时刻为 \(N=10\)。D5-P2 给出的一般上界为 \(B-x_0=20-1=19\)，成立但不紧。

**解 R5-4。** 取 \(S=\mathbb N\)，每个 \(x\) 都有转移 \(x\to x\)，令 \(\Phi(x)=x\)。则 \(\Phi\) 弱下降，且 \(x,x,x,\ldots\) 是无限执行。D5-P3 要求严格下降 \(\Phi(t)<\Phi(s)\)，恒等转移只满足等号，因此没有反例。

**解 R5-5。** 经过 \(n\) 步后 \(x_n=100-3n\)。当 \(n=32\) 时 \(x_{32}=4\)，仍可转移；当 \(n=33\) 时 \(x_{33}=1\)，停止。因此实际转移 33 次。取 \(\Phi(x)=x\)、\(L=0\)、\(\delta=3\)，D5-P4 给出
\[
N\le\left\lfloor\frac{100}{3}\right\rfloor=33.
\]
本例上界恰好达到。

**解 R5-6。** 完整轨道为
\[
\begin{aligned}
&(2,1),(2,0),(1,4),(1,3),(1,2),(1,1),\\
&(1,0),(0,3),(0,2),(0,1),(0,0),
\end{aligned}
\]
故共 10 次转移。在 \((2,0)\to(1,4)\) 处，\(a+b\) 从 2 增至 5。终止证明使用的是 \((a,b)\) 的字典序，而非普通和；该步第一坐标从 2 降为 1，仍满足严格字典序下降。

**解 R5-7。** 带余除法为
\[
252=2\cdot105+42,
\qquad105=2\cdot42+21,
\qquad42=2\cdot21+0.
\]
状态轨道为
\[
(252,105),(105,42),(42,21),(21,0).
\]
第二坐标依次为 105、42、21、0，严格下降至终止，故实际 3 次转移。不变量给出
\[
\gcd(252,105)=\gcd(105,42)=\gcd(42,21)=\gcd(21,0)=21.
\]
终态返回第一坐标 21；部分正确性和终止性缺一不可。

**解 R5-8。** 在 D5-P7 中，\(P_n=n!\)，且 \(b_n/P_{n+1}=1\)。因此
\[
x_n=n!\left(1+\sum_{j=0}^{n-1}1\right)=n!(n+1)=(n+1)!.
\]
直接核验：\(x_0=1=1!\)，且
\[
\begin{aligned}
(n+1)x_n+(n+1)!
&=(n+1)(n+1)!+(n+1)!\\
&=(n+2)(n+1)!=(n+2)!,
\end{aligned}
\]
恰好是 \(x_{n+1}\)。这里第一个等号使用 \(x_n=(n+1)!\)，不能漏掉最前面的因子 \(n+1\)；最简闭式与代入过程必须同时核对。

**解 R5-9。** 由阶乘定义，
\[
(k+1)!-k!=\bigl((k+1)-1\bigr)k!=k\cdot k!.
\]
所以原和为
\[
\sum_{k=0}^{n}\bigl((k+1)!-k!\bigr).
\]
由 D2-P8，所有中间项相消，只剩 \((n+1)!-0!=(n+1)!-1\)。该证明对任意 \(n\ge0\) 使用同一恒等式，不依赖有限样例。

**解 R5-10。** 因为 \(5\ne1\)，不动点为
\[
x_*=\frac{-8}{1-5}=2.
\]
令 \(y=x-2\)，则 \(y_{n+1}=5y_n\)，且 \(y_0=1\)。故
\[
\boxed{x_n=2+5^n}.
\]
代回得
\[
5x_n-8=5(2+5^n)-8=2+5^{n+1}=x_{n+1}.
\]
初值也为 \(x_0=2+5^0=3\)。

**解 R5-11。** 若 \(x\) 是不动点，则
\[
x\equiv3x+1\pmod6,
\qquad\text{等价于}\qquad
2x+1\equiv0\pmod6.
\]
但 \(2x+1\) 是奇数，6 的倍数是偶数，不可能相等，故无不动点。从 0 出发，前五个状态为
\[
0,1,4,1,4.
\]
首次重复由 \(x_3=x_1\) 给出，正典参数为 \((\mu,\lambda)=(1,2)\)。D4-P4 的统一公式为
\[
x_n\equiv3^n x_0+\sum_{j=0}^{n-1}3^j\pmod6,
\]
它不除以 \(3-1\)。模 6 下 \(3-1=2\) 不可逆，强行使用不动点归一化既无必要，也会掩盖本题无不动点的事实。

**解 R5-12。** 直接计算得
\[
\Phi(u^{-1})=u^{-1}+(u^{-1})^{-1}=u^{-1}+u=\Phi(u).
\]
若 \(1=u+u^{-1}\)，乘以非零 \(u\) 得
\[
u^2-u+1=0.
\]
但对任意有理数 \(u\)，
\[
u^2-u+1=\left(u-\frac12\right)^2+\frac34\ge\frac34,
\]
不可能等于 0。因此初值 1 没有这种非零有理参数表示。最后，\(u_0=2\) 时
\[
x_3=2^{2^3}+2^{-2^3}=2^8+2^{-8}
=256+\frac1{256}
=\frac{65537}{256}.
\]
这与连续三次应用 \(x\mapsto x^2-2\) 一致。

### 9. 章末接口与修订记录

#### 9.1 已建立的可复用接口

| 接口 | 内容 | 后续使用限制 |
|---|---|---|
| D5-P1 | 初始成立＋逐步保持推出可达不变量及不可达性 | 保持谓词与仅在可达集合上为真的谓词分开 |
| D5-P2 | 有限整数区间上弱单调轨道最终稳定，并有定量界 | 不推广为一般有理或实轨道收敛 |
| D5-P3—P4 | 自然数严格下降终止；有下界且每步至少下降 \(\delta\) 的势函数界 | 弱下降、无正下界实下降和运行时间均须另证 |
| D5-P5 | 有限维自然数字典序无无限严格下降，支持多阶段终止 | 不自动给出统一步数界，不与乘积序混用 |
| D5-P6 | Euclid 的不变量、部分正确性、终止和返回值合并证明 | 不把粗界当成精细界；除数为零时停止 |
| D5-P7 | 非零变系数一阶递推的加权有限伸缩 | 零系数须分案；不引入无限级数收敛 |
| D5-P8 | 有理仿射迭代的 \(a=1\)／\(a\ne1\) 分案闭式 | 模下除法须可逆；不加入极限结论 |
| D5-P9 | 非双射半共轭向前传递轨道及倒数平方闭式 | 不反向提升最小周期，不声称所有有理初值可参数化 |

#### 9.2 留出的边界

第 6 轮的精确区间映射、实轨道和分析接轨不在本章完成。本章没有展开一般重根理论、非有理根扩张、完整线性递推通解、解析生成函数、收敛半径、渐近方法、连续区间映射、Sharkovskii 理论、完整 Banach 不动点定理、Pollard 因子分解、随机启发式或平均性能定理。有限枚举和程序输出只作局部证据，局部方法目录完成不预授整支成熟度。

独立复算见[《方法目录验证记录》](../验证·Verification/方法目录验证记录·Method%20Catalog%20Verification%20Log.md)，文献版本与实际核读范围见[《专著与原始文献》](../专著与原始文献·Monographs%20and%20Primary%20Sources.md) §§1.11—1.12。

#### 9.3 修订记录

- **2026-12-05，B2 第 5 轮，v0.1**：新建双语《方法目录：不变量、下降与坐标变换》。建立 D5-P1—D5-P9、M5-1—M5-9、12 道同步习题解答和固定实例核对表；加入 MIT 2015 状态机教材节录与 MIT 2024 状态机讲义的指定段落接口。实数分析、随机方法和后续轮次内容保持在外。

## English Version

### 0. Document Status and Scope

This file is the Round-5 unit of the B2 treatise *Iteration and Recurrence*. It organizes proof devices used dispersedly in earlier chapters into a reusable method catalog: invariants, weakly monotone quantities, strict descent, quantitative potentials, lexicographic descent, the combination of invariance and termination, finite telescoping, affine normalization, and semiconjugacy. Every method follows the pattern “statement → classical example → failure conditions”; a method name never substitutes for its hypotheses.

The instructional sources for the invariant principle, derived variables, and termination are Lehman–Leighton–Meyer, *Mathematics for Computer Science*, revised 18 May 2015, §5.4, and Abel–Chapman–Demaine, Lecture 04, 2024. The passages actually checked appear in [*Monographs and Primary Sources*](../专著与原始文献·Monographs%20and%20Primary%20Sources.md), §§1.11–1.12. The state and orbit language continues [*Axioms and Definitions*](公理与定义·Axioms%20and%20Definitions.md); finite telescoping continues D2-P8, conjugacy continues D2-P4, and division with remainder and modular orbits continue [*Integers, Residues, and Exact Recurrences*](整数、模与精确递推·Integers,%20Residues,%20and%20Exact%20Recurrences.md). Every conclusion is proved anew within the models frozen here.

A binary transition relation \(s\to t\) may denote a state machine throughout this chapter. It may be deterministic or offer several choices at one state. The initial state \(s_0\) is fixed. An execution is a finite or infinite sequence satisfying the initial condition and the transition rule at every step; a state with no outgoing transition is final. A total deterministic map \(f:S\to S\) is the special case in which \(s\to t\) means exactly \(t=f(s)\). Nondeterministic choice is not interpreted as random choice, and no probability is assigned.

Unless stated otherwise, numbers, sequences, and potentials are computed exactly in the integers or rationals. Evidence is separated into **general proofs** and **exact finite computations**, the latter being labeled only `FINITE_COMPUTED local`. This chapter contains no floating-point experiment, external computer-assisted proof, preprint claim, or open-status judgment. Limits of real orbits, continuity, derivative tests, monotone bounded convergence, analytic generating functions, and asymptotic analysis await their respective junction units and are not smuggled into this chapter.

### 1. Invariants: Rewriting Reachability as Induction

#### 1.1 Preserved Predicates, Reachable-State Invariants, and Unreachability

**Proposition D5-P1 (The invariant principle and its unreachability corollary; sources: Lehman–Leighton–Meyer 2015, Definition 5.4.5 and the Invariant Principle on pp. 135–136; also Abel–Chapman–Demaine 2024, Theorem 2 and Corollary 3).**

**Model and hypotheses**: A state set \(S\), an initial state \(s_0\), and a transition relation \(\to\) are given. A predicate \(P\) satisfies:

1. it holds initially, so \(P(s_0)\) is true;
2. it is preserved stepwise: for all \(s,t\in S\), if \(P(s)\) and \(s\to t\), then \(P(t)\).

**Conclusion**: Every reachable state satisfies \(P\). In particular, if a state \(r\) does not satisfy \(P\), then \(r\) is unreachable.

**Proof**: Induct on execution length. The only execution of length zero is \(s_0\), and the initial condition gives \(P(s_0)\). Assume that every state reachable in at most \(n\) transitions satisfies \(P\). If \(r\) is reached in \(n+1\) transitions, there is a state \(s\) reached in \(n\) transitions such that \(s\to r\). The induction hypothesis gives \(P(s)\), and preservation gives \(P(r)\). Thus every state reached by a finite execution satisfies \(P\). If \(P(r)\) is false, this universal statement rules out its reachability. QED.

**What does not follow**: A predicate may hold exactly on all reachable states without being preserved on arbitrary unreachable states; the invariant principle requires the chosen predicate to be preserved. Conversely, preservation alone yields no reachable-state conclusion if the initial condition has not been checked. Proving one target unreachable also does not enumerate all reachable states.

#### 1.2 Method M5-1: Find a Preserved Quantity Before Comparing the Target

**Method statement**: Freeze the problem rules as states and transitions. Seek a predicate, residue class, or algebraic relation preserved by every transition type. Verify the initial state and every transition type separately, and only then compare the target. If the target violates the predicate, D5-P1 proves unreachability. If it satisfies the predicate, it has merely not been excluded by this invariant; reachability does not follow.

**Classical example: nine-gallon and three-gallon jugs.** The states are
\[
(b,\ell)\in S=\{0,1,\ldots,9\}\times\{0,1,2,3\},
\]
where the coordinates are the amounts in the large and small jugs, and the start is \((0,0)\). The permitted actions fill or empty either jug; pour the small jug into the large one until the small jug is empty or the large one is full; or pour in the reverse direction until the large jug is empty or the small one is full. For example, one small-to-large transition is
\[
(b,\ell)\to(b+t,\ell-t),
\qquad t=\min(\ell,9-b).
\]
The other five action types are likewise determined uniquely by capacity and current contents, although the executor chooses which action type to apply.

Let \(P(b,\ell)\) say that \(b\) and \(\ell\) are both multiples of 3. The start clearly satisfies it. Filling or emptying changes a coordinate to 9, 3, or 0, all multiples of 3. If both coordinates were multiples of 3 before pouring, the remaining capacities \(9-b\) and \(3-\ell\) are also multiples of 3. Hence \(t\) above, and the corresponding amount in the reverse pour, are multiples of 3, so both coordinates still satisfy \(P\) afterwards. Every reachable state therefore has both coordinates divisible by 3, and every state whose first coordinate is 4 is unreachable.

The independent check program separately enumerates the finite state graph. That enumeration checks only the local graph for this particular rule; the unreachability conclusion follows for all executions from the invariant.

**Failure conditions**: Checking only filling and emptying while omitting pouring does not prove preservation. If the target is also a multiple of 3—for example, first coordinate 6—the invariant itself supplies no path. After changing capacities, initial contents, or action rules, a new invariant must be found; divisibility by 3 cannot be transferred mechanically to the different five-gallon/three-gallon model.

### 2. Weakly Monotone Quantities, Strict Descent, and Quantitative Budgets

#### 2.1 Weakly Monotone Stabilization on a Finite Integer Interval

**Proposition D5-P2 (Monotone stabilization and a step bound on an integer interval; a quantitative integer-interval reformulation of C3 in *Construction Calibration and Corrections*).**

**Model and hypotheses**: Fix integers \(A\le B\) and put
\[
I=\{A,A+1,\ldots,B\}.
\]
Let \(f:I\to I\), \(x_0\in I\), and suppose that for every \(x\in I\),
\[
x\le f(x).
\]
The orbit is generated by \(x_{n+1}=f(x_n)\).

**Conclusion**: The orbit is eventually constant. More precisely, there is
\[
0\le N\le B-x_0
\]
such that \(x_N=x_{N+1}\), and \(x_n=x_N\) for all \(n\ge N\). If instead \(f(x)\le x\), the corresponding bound is \(N\le x_0-A\).

**Proof**: Every transition before stabilization satisfies \(x_{n+1}>x_n\). Since both terms are integers, this is equivalent to \(x_{n+1}\ge x_n+1\). If there are \(k\) strict increases, then
\[
B\ge x_{n_k}\ge x_0+k,
\]
so \(k\le B-x_0\). Take the first time satisfying \(x_N=x_{N+1}\); it occurs within at most \(B-x_0\) transitions. Determinism then keeps every later state equal to \(x_N\). The nonincreasing case follows by applying the same argument to \(-x_n\). QED.

**What does not follow**: The argument simultaneously uses integer values, an explicit finite bound, and one-sided weak monotonicity. The conclusion already fails when the finite integer interval is replaced by a bounded rational interval. For example, define the fixed map \(f(x)=(x+1)/2\) on \(I=\mathbb Q\cap[0,1]\), with \(x_0=0\). Since \(1-f(x)=(1-x)/2\), induction gives
\[
x_n=1-2^{-n},
\qquad
x_{n+1}-x_n=2^{-(n+1)}>0.
\]
The orbit is strictly increasing and remains in \(I\), yet no term is fixed at the next step. This example neither uses nor proves a real-limit statement.

#### 2.2 Method M5-2: Write a “Semi-Invariant” as a Checkable One-Sided Inequality

**Method statement**: Choose a derived variable \(\Phi\) and prove \(\Phi(t)\ge\Phi(s)\) or \(\Phi(t)\le\Phi(s)\) at every step. If its range is a finite integer interval, D5-P2 gives eventual stabilization and a step bound. If the range is not finite and discrete, strict descent, finite-state reasoning, or another argument is required; “bounded and monotone” alone is not the end of a proof in this chapter.

**Classical example**: On \(I=\{0,1,\ldots,10\}\), define
\[
f(x)=\min(x+1,10).
\]
Take \(\Phi(x)=x\). It is nondecreasing at every step, and there are exactly ten strict increases from 0 to 10. Thus the orbit from \(x_0=0\) is
\[
0,1,2,\ldots,10,10,\ldots
\]
The earliest stabilization time is \(N=10\), equal to the D5-P2 bound \(B-x_0=10\).

**Failure conditions**: Weak decrease or weak increase permits staying in place, so by itself it does not exclude an infinite execution. Finite discrete range, strict change, or other progress evidence must be added before stabilization or termination follows. Nor should “not decreasing” be confused with “nondecreasing”; the former supplies no stepwise inequality.

#### 2.3 Natural-Number Strict Descent and Termination

**Proposition D5-P3 (Termination and a step bound for strictly decreasing natural-number values; source: Lehman–Leighton–Meyer 2015, Theorem 5.4.7; also Abel–Chapman–Demaine 2024, Theorem 4).**

**Model and hypotheses**: A state machine has a derived variable
\[
\Phi:S\to\mathbb N=\{0,1,2,\ldots\},
\]
and every transition \(s\to t\) satisfies
\[
\Phi(t)<\Phi(s).
\]

**Conclusion**: No infinite execution exists. Any execution from \(s_0\) has at most \(\Phi(s_0)\) transitions.

**Proof**: A strict decrease of natural numbers is a decrease of at least 1. If an execution has already made \(N\) transitions, adding the drops term by term gives
\[
\Phi(s_N)\le\Phi(s_0)-N.
\]
The left side is nonnegative, so \(N\le\Phi(s_0)\). If an infinite execution existed, taking \(N=\Phi(s_0)+1\) would give a contradiction. QED.

**What does not follow**: For real- or rational-valued derived variables, \(\Phi(t)<\Phi(s)\) alone does not ensure termination, because the drops can shrink without a uniform positive lower bound. Weak decrease \(\Phi(t)\le\Phi(s)\) also permits an infinite execution through identity transitions. Even when the bound \(\Phi(s_0)\) is available, it may be very loose and need not equal the actual number of steps.

#### 2.4 Method M5-3: Exclude Infinite Loops with One Strictly Decreasing Quantity

**Method statement**: Assign a natural-number progress measure to every nonfinal transition and verify that every transition type strictly decreases it. Prove separately why the final-state condition implies the desired output; do not merge “it stops” and “its answer is correct when it stops” into one unproved sentence.

**Classical example**: On positive integer states, repeatedly apply
\[
n\longmapsto\left\lfloor\frac n2\right\rfloor,
\]
with 0 as the unique final state. If \(n>0\), then \(\lfloor n/2\rfloor<n\). Hence \(\Phi(n)=n\) strictly decreases, so the algorithm terminates after at most \(n\) transitions. For example, starting at 37 gives
\[
37,18,9,4,2,1,0,
\]
with 6 actual transitions. This numerical trajectory is a local check; termination follows from the general inequality.

**Failure conditions**: Under \(n\longmapsto n\), the same \(\Phi(n)=n\) is weakly decreasing but permits an infinite execution. Under \(n\longmapsto n+1\), the original measure no longer decreases. If the state also contains an unrecorded register, proving that an output coordinate decreases is not enough to prove termination of the full state machine.

#### 2.5 Quantitative Potentials with a Uniform Positive Drop

**Proposition D5-P4 (A uniform step bound for a rational potential; a quantitative extension of Lehman–Leighton–Meyer 2015, Theorem 5.4.7; the classical sorting instance is from Abel–Chapman–Demaine 2024, Theorem 6).**

**Model and hypotheses**: There are \(\Phi:S\to\mathbb Q\), a rational lower bound \(L\), and a positive rational \(\delta>0\) such that every state satisfies \(\Phi(s)\ge L\), and every transition \(s\to t\) satisfies
\[
\Phi(s)-\Phi(t)\ge\delta.
\]
Write \(\Phi_0=\Phi(s_0)\).

**Conclusion**: No infinite execution exists, and the number \(N\) of transitions in any execution satisfies
\[
\boxed{N\le\left\lfloor\frac{\Phi_0-L}{\delta}\right\rfloor.}
\]

**Proof**: After \(N\) transitions, adding the drops gives
\[
\Phi(s_N)\le\Phi_0-N\delta.
\]
Using \(\Phi(s_N)\ge L\) yields \(N\delta\le\Phi_0-L\). Since \(N\) is an integer and \(\delta>0\), the stated floor bound follows. An infinite execution would have a finite prefix exceeding that bound, a contradiction. QED.

**What does not follow**: Without a uniform \(\delta>0\), pointwise positive drops do not imply such a bound. The proposition counts transitions, not automatically arithmetic operations, comparisons, or running time. The lower bound \(L\) also need not be attained by any state.

#### 2.6 Method M5-4: Prefer a Budget Whose Consumption Can Be Added

**Method statement**: First calculate which disorder pairs, residuals, capacities, or error budgets change in one step, then add the local changes into a global bound. If every step decreases by the same constant, an exact execution length may follow. If only a drop of at least \(\delta\) is known, use the D5-P4 upper bound.

**Classical example: adjacent-swap sorting with arbitrary choices.** A state is a sequence of fixed length \(n\). Whenever adjacent entries satisfy \(a_i>a_{i+1}\), swapping them is permitted; the process stops when no such adjacent pair exists. Define the inversion count
\[
\operatorname{Inv}(a)=|\{(i,j):i<j,\ a_i>a_j\}|.
\]
When an adjacent out-of-order pair is swapped, all other positions stay fixed. For any third position \(k\), the combined contribution of the two inversion pairs involving positions \(i,i+1\) is unchanged, because the two compared values are merely exchanged. Pairs involving neither position are wholly unchanged. Only \((i,i+1)\) changes from an inversion to a non-inversion. Therefore
\[
\operatorname{Inv}(a')=\operatorname{Inv}(a)-1.
\]
By D5-P3 or D5-P4, the algorithm terminates regardless of which pair is chosen at each step. The total number of swaps is exactly the initial inversion count and is at most
\[
\frac{n(n-1)}2.
\]
At termination, every adjacent pair satisfies \(a_i\le a_{i+1}\); transitivity along the index chain makes the entire sequence nondecreasing. The identical swap count under every strategy is an exact counting statement, not an average experiment.

For example,
\[
(4,1,3,2)
\]
has 4 inversions. One execution successively gives
\[
(4,1,3,2),(1,4,3,2),(1,3,4,2),(1,3,2,4),(1,2,3,4),
\]
using exactly 4 swaps.

**Failure conditions**: Swapping nonadjacent entries can change several inversions, so the exact unit drop does not carry over. Permitting swaps of equal entries can create useless cycles and does not meet the strict out-of-order condition. The inversion bound concerns only this adjacent-swap process; it says nothing about optimality or asymptotic running time of other sorting algorithms.

#### 2.7 Lexicographic Descent: Lower Coordinates May Reset

For fixed \(r\ge1\), define lexicographic order on \(\mathbb N^r\): \(x<_{\mathrm{lex}}y\) if and only if \(x_i<y_i\) at the first coordinate \(i\) where they differ. This remains an exact relation defined by finitely many coordinate comparisons.

**Proposition D5-P5 (Well-foundedness of finite-dimensional natural-number lexicographic order, with a termination corollary; for the well-ordered termination background see Lehman–Leighton–Meyer 2015, Theorem 5.4.8; the lexicographic proof below is supplied here).**

**Model and hypotheses**: Fix \(r\ge1\) and use \(<_{\mathrm{lex}}\) as above.

**Conclusion**:

1. There is no infinite strictly lexicographically decreasing sequence in \(\mathbb N^r\).
2. If a state machine has a derived variable \(\Phi:S\to\mathbb N^r\) and every transition satisfies \(\Phi(t)<_{\mathrm{lex}}\Phi(s)\), then no infinite execution exists.

**Proof**: Induct on \(r\) for part 1. For \(r=1\), this is the nonexistence of an infinite strictly decreasing sequence of natural numbers. Assume the conclusion for \(r\), and consider any sequence in \(\mathbb N^{r+1}\):
\[
z_n=(a_n,b_n),\qquad a_n\in\mathbb N,\quad b_n\in\mathbb N^r.
\]
If it is strictly lexicographically decreasing, the sequence \(a_n\) of first coordinates is nonincreasing. A nonincreasing sequence of natural numbers can strictly decrease only finitely often, so there are \(N\) and \(c\) such that \(a_n=c\) for all \(n\ge N\). After that time, strict descent occurs only in the tail coordinates. Hence \(b_N,b_{N+1},\ldots\) is an infinite strictly decreasing sequence in \(\mathbb N^r\), contrary to the induction hypothesis. Part 1 follows.

If the state machine had an infinite execution, applying \(\Phi\) to its states would produce the sequence excluded by part 1. This proves part 2. QED.

**What does not follow**: Lexicographic termination does not automatically yield a natural-number step bound computed only from the initial value. For example, allow
\[
(a,b)\to(a,b-1)\quad(b>0),
\qquad
(a,0)\to(a-1,M)\quad(a>0,\ M\in\mathbb N).
\]
The first transition type decreases the second coordinate; the second decreases the first coordinate but resets the second to an arbitrarily large \(M\). No infinite execution is possible from the fixed start \((1,0)\). Yet taking \((1,0)\to(0,M)\) and then decreasing the second coordinate step by step gives \(M+1\) transitions, so finite execution lengths have no uniform bound determined by the initial value alone. Nor may lexicographic order be replaced by an arbitrary finite product order; separate coordinatewise nonincrease does not ensure strict descent.

#### 2.8 Method M5-5: Organize Multistage Progress by Priority

**Method statement**: If progress within a phase decreases a second coordinate, while a phase change resets that coordinate but decreases a first coordinate, arrange the pair lexicographically. Check every transition type, especially which higher-priority coordinate decreases during a reset.

**Classical example**: On \(\mathbb N^2\), with \((0,0)\) as the only final state, define the deterministic transition
\[
(a,b)\to
\begin{cases}
(a,b-1),&b>0,\\
(a-1,a+2),&b=0,\ a>0.
\end{cases}
\]
The first type fixes \(a\) and decreases \(b\); the second decreases \(a\). Thus \((a,b)\) strictly decreases lexicographically, and the machine terminates. The orbit from \((2,1)\) is
\[
\begin{aligned}
&(2,1),(2,0),(1,4),(1,3),(1,2),(1,1),\\
&(1,0),(0,3),(0,2),(0,1),(0,0),
\end{aligned}
\]
with 10 transitions. The reset \((2,0)\to(1,4)\) increases the ordinary sum \(a+b\) from 2 to 5 without violating lexicographic descent.

**Failure conditions**: If a reset decreases no higher-priority coordinate, the lexicographic argument fails. If coordinates range over all integers rather than natural numbers, a lower coordinate may decrease forever, and D5-P5 no longer applies directly. The termination proof itself supplies no general exact step formula beyond the displayed example.

### 3. A Combined Method: Invariance for Correctness, Descent for Termination

#### 3.1 Euclid's Algorithm as a Two-Track Proof

**Proposition D5-P6 (Partial correctness, termination, and the returned value of division-based Euclid; sources: Shoup Version 2.0, §4.2, and the partial-correctness/termination separation in Lehman–Leighton–Meyer 2015, §5.4.5).**

**Model and hypotheses**: The input is a pair of integers \(a\ge b>0\). States are \((x,y)\) with \(x\ge y\ge0\), and the start is \((a,b)\). While \(y>0\), the unique transition is
\[
(x,y)\longmapsto(y,\rho_y(x)),
\]
where \(\rho_y(x)\) is the least nonnegative remainder of \(x\) divided by \(y\). When \(y=0\), the machine stops and returns \(x\). Use \(\gcd(u,0)=u\) for \(u\ge0\).

**Conclusion**: The algorithm stops after at most \(b\) transitions and returns \(\gcd(a,b)\).

**Proof**: First establish the correctness invariant
\[
\gcd(x,y)=\gcd(a,b).
\]
It holds at the start. If \(x=qy+r\) and \(0\le r<y\), an integer \(d\) divides both \(x,y\) if and only if it divides both \(y,r\): \(r=x-qy\) gives one direction, and \(x=qy+r\) gives the other. Hence \(\gcd(x,y)=\gcd(y,r)\), so the transition preserves the invariant. If the algorithm reaches \((g,0)\), it returns
\[
g=\gcd(g,0)=\gcd(a,b).
\]
This already proves partial correctness: if the machine stops, its answer is correct.

For termination, every transition changes the second coordinate from \(y>0\) to \(r<y\). The natural-valued derived variable \(\Phi(x,y)=y\) therefore strictly decreases. By D5-P3, no infinite execution exists, and there are at most \(\Phi(a,b)=b\) transitions. The only states with no outgoing transition have \(y=0\), so a return state must be reached. Combining partial correctness with termination proves the conclusion. QED.

**What does not follow**: The bound \(b\) is usually loose and is not a refined Lamé-type estimate. If \(a<b\), exchange the inputs or verify the invariant again. If \(y=0\), division by \(y\) is not another legal transition. Negative inputs require a separate convention for absolute values and remainders. The proof does not mistake “correct upon return” for “must return.”

#### 3.2 Method M5-6: List the Correctness Certificate and Progress Certificate Separately

**Method statement**: First give an invariant preserving the target relation, proving that any reachable final state meets the requirement. Then give a strictly decreasing measure proving that a final state must be reached. The two tracks may share the same states but perform different logical tasks. Combine them only afterwards into “terminates with a correct answer.”

**Classical example**: Running the algorithm on \((252,105)\) gives
\[
252=2\cdot105+42,
\qquad105=2\cdot42+21,
\qquad42=2\cdot21+0.
\]
The states are
\[
(252,105),(105,42),(42,21),(21,0).
\]
The greatest common divisor is preserved at every step, so the returned value is \(21=\gcd(252,105)\). The actual 3 transitions are below the crude bound 105.

**Failure conditions**: Writing only “the greatest common divisor is unchanged” omits termination. Writing only “the remainder decreases” omits why the returned value is correct. If one remainder is computed larger than its divisor, the error is not merely numerical: it simultaneously damages the state invariant and the descent proof.

### 4. Finite Telescoping: Rewrite a Recurrence as a Difference That Cancels Term by Term

#### 4.1 Weighted Normalization with Nonzero Coefficients

**Proposition D5-P7 (Weighted finite telescoping for a first-order variable-coefficient recurrence; a direct application of D2-P8, with the finite-difference background in Graham–Knuth–Patashnik 1994, §2.6).**

**Model and hypotheses**: Over the rationals, let \(a_n\ne0\), let \(b_n\) be arbitrary, and fix \(x_0\). The recurrence is
\[
x_{n+1}=a_nx_n+b_n,\qquad n\ge0.
\]
Define the cumulative products
\[
P_0=1,
\qquad
P_n=\prod_{j=0}^{n-1}a_j\quad(n\ge1).
\]

**Conclusion**: For every \(n\ge0\),
\[
\boxed{x_n=P_n\left(x_0+\sum_{j=0}^{n-1}\frac{b_j}{P_{j+1}}\right),}
\]
where the sum is empty when \(n=0\).

**Proof**: Every \(P_n\ne0\), so \(y_n=x_n/P_n\) is defined. Since \(P_{n+1}=a_nP_n\),
\[
y_{n+1}
=\frac{a_nx_n+b_n}{a_nP_n}
=y_n+\frac{b_n}{P_{n+1}}.
\]
Consequently,
\[
y_{n+1}-y_n=\frac{b_n}{P_{n+1}}.
\]
Apply D2-P8 finite telescoping over \(j=0,\ldots,n-1\) to get
\[
\frac{x_n}{P_n}=y_n=y_0+\sum_{j=0}^{n-1}\frac{b_j}{P_{j+1}}.
\]
Since \(y_0=x_0\), multiplying both sides by \(P_n\) proves the conclusion. QED.

**What does not follow**: If some \(a_j=0\), then \(P_{j+1}=0\), and the normalization cannot cross that step. Split at the zero coefficient or use a division-free expansion instead. The formula contains only finite products and finite sums; it says nothing about convergence of an infinite product or series and is not a general solution of higher-order recurrences.

#### 4.2 Method M5-7: Manufacture a Difference of Adjacent Terms Before Summing

**Method statement**: When a recurrence has a varying multiplicative factor, divide by the cumulative product to obtain \(y_{n+1}-y_n=c_n\). When the problem is already a finite sum, work backwards and seek \(c_n=C_{n+1}-C_n\). State all numerators, denominators, and index ranges; do not guess a cancellation pattern from the first few terms.

**Classical example**: Let \(x_0=2\) and
\[
x_{n+1}=(n+1)x_n+(n+1)!.
\]
Here \(P_n=n!\), and
\[
\frac{b_n}{P_{n+1}}=\frac{(n+1)!}{(n+1)!}=1.
\]
Thus
\[
\boxed{x_n=n!(n+2)}.
\]
The first seven terms are
\[
2,3,8,30,144,840,5760.
\]
The same idea gives the finite-sum identity
\[
k\cdot k!=(k+1)!-k!,
\qquad
\sum_{k=0}^{n}k\cdot k!=(n+1)!-1.
\]
These are finite algebraic identities; the factor \(n+1\) need not be viewed as a continuous variable or differentiated.

**Failure conditions**: Dividing by \(P_n\) is meaningless unless \(a_n\ne0\) has first been checked. Writing \(P_j\) instead of \(P_{j+1}\) in the increment denominator shifts every term incorrectly. Nor does a finite-sum formula automatically extend to an infinite sum; that extension requires a separate definition and proof.

### 5. Substitution, Conjugacy, and Semiconjugacy

#### 5.1 Fixed-Point Normalization of an Affine Iteration

**Proposition D5-P8 (A case-split closed form for a rational affine map; a direct application of D2-P4, with iterative-functional-equation background in Kuczma–Choczewski–Ger 1990).**

**Model and hypotheses**: On \(\mathbb Q\), define
\[
f(x)=ax+b,
\]
where \(a,b,x_0\in\mathbb Q\), and the orbit satisfies \(x_{n+1}=f(x_n)\). Use \(0^0=1\).

**Conclusion**: If \(a=1\), then
\[
x_n=x_0+nb.
\]
If \(a\ne1\), put
\[
x_*=\frac{b}{1-a}.
\]
Then \(f(x_*)=x_*\), and
\[
\boxed{x_n=x_*+a^n(x_0-x_*).}
\]

**Proof**: When \(a=1\), each step adds \(b\), and induction gives the formula. If \(a\ne1\), the denominator \(1-a\) is nonzero, and \(x_*\) is the unique rational fixed point. Use the bijective coordinate change
\[
\phi(x)=x-x_*,
\qquad
\phi^{-1}(y)=y+x_*.
\]
A direct calculation gives
\[
\phi(f(\phi^{-1}(y)))
=a(y+x_*)+b-x_*
=ay,
\]
because \((a-1)x_*+b=0\). The new system is \(y_{n+1}=ay_n\), so \(y_n=a^ny_0\). Returning to the original coordinate, either by D2-P4 or by direct induction through \(\phi\), gives the formula. QED.

**What does not follow**: The proposition does not assert real convergence when \(|a|<1\); that belongs to the analysis junction. If states are restricted to integers, \(x_*\) need not be an integer, and the transformed system need not preserve the original state set. In modular arithmetic, if \(a-1\) is noninvertible, the division by \(1-a\) cannot be copied; for a fixed modulus, prefer the unified geometric-sum form of D4-P4.

#### 5.2 Method M5-8: Eliminate the Constant Term Before Using a Power Orbit

**Method statement**: For an exact affine map, split into \(a=1\) and \(a\ne1\). In the latter case, find the fixed point and put \(y=x-x_*\), reducing affine iteration to pure multiplication. Finally return to the original coordinate and check both \(n=0\) and at least one later step against the initial data.

**Classical example**: Let
\[
f(x)=3x+2,
\qquad x_0=0.
\]
The fixed point is \(x_*=-1\), and the substitution \(y=x+1\) gives \(y_{n+1}=3y_n\) with \(y_0=1\). Therefore
\[
\boxed{x_n=3^n-1}.
\]
The first seven terms are
\[
0,2,8,26,80,242,728.
\]

**Failure conditions**: Writing the fixed point as \(b/(a-1)\) introduces a sign error; the denominator here is \(1-a\). When \(a=1\), division by \(1-a\) is meaningless, although the translation formula remains simple. To use the same formula modulo \(m\), one must also check legality of division and existence and uniqueness of a fixed point, not merely the formal appearance of \(a-1\).

#### 5.3 Nonbijective Coordinates Still Transfer Orbits Forwards

**Proposition D5-P9 (Orbit projection by semiconjugacy, with the reciprocal-square example; for general conjugacy background see Kuczma–Choczewski–Ger 1990; the nonbijective statement is proved here).**

**Model and hypotheses**: Let \(f:S\to S\) and \(g:U\to U\). A map \(\Phi:U\to S\), not assumed injective or surjective, satisfies
\[
\Phi\circ g=f\circ\Phi.
\]
Given \(u_0\in U\), put \(u_{n+1}=g(u_n)\), \(x_0=\Phi(u_0)\), and \(x_{n+1}=f(x_n)\).

**Conclusion**: For every \(n\ge0\),
\[
\boxed{x_n=\Phi(u_n)=\Phi(g^n(u_0)).}
\]
In particular, on \(U=\mathbb Q\setminus\{0\}\) and \(S=\mathbb Q\), take
\[
g(u)=u^2,
\qquad
\Phi(u)=u+u^{-1},
\qquad
f(x)=x^2-2.
\]
If \(x_0=u_0+u_0^{-1}\), then
\[
\boxed{x_n=u_0^{2^n}+u_0^{-2^n}.}
\]

**Proof**: Induct on \(n\) for the general statement. The case \(n=0\) is \(x_0=\Phi(u_0)\). If \(x_n=\Phi(u_n)\), then
\[
x_{n+1}=f(x_n)=f(\Phi(u_n))=\Phi(g(u_n))=\Phi(u_{n+1}).
\]
For the special example,
\[
\Phi(g(u))=u^2+u^{-2}
=(u+u^{-1})^2-2
=f(\Phi(u)).
\]
Also \(u_n=u_0^{2^n}\) remains nonzero. Substitution into the general statement gives the closed form. QED.

**What does not follow**: Since \(\Phi(u)=\Phi(u^{-1})\), this \(\Phi\) is not injective, and D2-P4's preservation of tail length and least period cannot be used. From \(x_i=x_j\), one cannot infer \(u_i=u_j\). The closed form covers only initial values with the specified representation; it does not prove that every rational \(x_0\) is the sum of some nonzero rational and its reciprocal.

#### 5.4 Method M5-9: Verify the Intertwining Relation Instead of Assuming an Inverse Coordinate

**Method statement**: After guessing a parametrization \(\Phi\), verify pointwise that \(\Phi(g(u))=f(\Phi(u))\). If so, the parameter orbit projects forwards to an orbit of the original system. Separately list injectivity, surjectivity, and the domain of \(\Phi\); these determine which periodicity or reachability conclusions can be lifted backwards.

**Classical example**: With \(u_0=2\), \(x_0=5/2\), and
\[
x_1=\frac{17}{4},
\qquad
x_2=\frac{257}{16},
\qquad
x_3=\frac{65537}{256}.
\]
Directly squaring and subtracting 2 agrees with substituting into the closed form. Taking \(u_0=1/2\) produces the same \(x\)-orbit, explicitly showing that the parameter coordinate is not bijective.

**Failure conditions**: Checking one or two initial values without proving the intertwining identity does not promote a computational coincidence to a general method. Induction also stops if \(\Phi\) is undefined at a point or \(g\) carries a parameter outside the domain. To infer a least period of the parameter orbit backwards from the target orbit, injectivity or other evidence is required.

### 6. Method Selection, a Unified Check Table, and Evidence Boundaries

#### 6.1 Choose a Method by the Desired Conclusion

| Method | Most direct recognition signal | What it can prove | Common misuse |
|---|---|---|---|
| M5-1 Invariant | Every legal action preserves one predicate, residue class, or algebraic relation | Necessary conditions on reachable states; target unreachability | Omitting an action type; treating “not excluded” as reachable |
| M5-2 Weakly monotone quantity | A derived variable is nonincreasing or nondecreasing stepwise | Eventual stabilization and a bound on a finite integer interval | Replacing this by rational/real monotone bounded convergence |
| M5-3 Natural-number strict descent | Every step consumes at least one natural-number unit | No infinite execution; a crude step bound | Treating weak decrease or real descent without a positive lower bound as the same tool |
| M5-4 Quantitative potential | Every step drops by at least a fixed positive rational, and a global lower bound exists | A floor-valued bound on the number of transitions | Equating transitions with total running time |
| M5-5 Lexicographic descent | A lower coordinate may reset while a higher-priority coordinate drops at the reset | Termination of a multistage process | Using product order; ignoring the reset step |
| M5-6 Two-track proof | A correctness relation is invariant while another quantity strictly decreases | Termination with a correct returned result | Proving only partial correctness or only termination |
| M5-7 Finite telescoping | Adjacent differences can be manufactured, or division by a nonzero cumulative product is available | Exact finite sums and closed forms for first-order variable-coefficient recurrences | Dividing by zero; promoting finite to infinite sums |
| M5-8 Affine normalization | After a legal translation, only multiplication remains | A case-split closed form for a rational affine orbit | Forgetting \(a=1\); dividing illegally by \(a-1\) modulo \(m\) |
| M5-9 Semiconjugacy | A nonbijective parametrization satisfies the intertwining relation | A forward closed form from a parameter orbit | Inferring parameter equality or period preservation from projected equality |

#### 6.2 Fixed-Instance Check Table

The values below are derived directly in the text and recomputed by the independent program. Every program result is registered only as `FINITE_COMPUTED local`.

| Object | Fixed result in the text |
|---|---|
| Nine-/three-gallon jugs | Exactly 8 states are reachable: \((0,0),(0,3),(3,0),(3,3),(6,0),(6,3),(9,0),(9,3)\); every state with first coordinate 4 is unreachable |
| Integer stabilization | \(f(x)=\min(x+1,10)\) first reaches 10 from 0 at step 10 and stays there |
| Adjacent-swap sorting | \((4,1,3,2)\) initially has 4 inversions, and every legal strategy uses exactly 4 swaps; \(n(n-1)/2\) is the general upper bound |
| Lexicographic machine | The orbit from \((2,1)\) reaches \((0,0)\) after 10 transitions; the ordinary sum \(a+b\) rises during a reset |
| Euclid | \((252,105)\to(105,42)\to(42,21)\to(21,0)\), returning 21 |
| Weighted telescoping | \(x_0=2\) and \(x_{n+1}=(n+1)x_n+(n+1)!\) give \(x_n=n!(n+2)\), with first seven terms \(2,3,8,30,144,840,5760\) |
| Affine normalization | \(x_{n+1}=3x_n+2\) with \(x_0=0\) gives \(x_n=3^n-1\) |
| Semiconjugacy | For \(u_0=2\), the first three nontrivial terms of the \(x^2-2\) orbit are \(17/4,257/16,65537/256\) |

#### 6.3 Evidence Layers

1. D5-P1–D5-P9 all have general proofs in explicitly stated models. Sources provide methodological and standard-background attribution, not replacements for those proofs.
2. State-graph enumeration, fixed orbits, finite permutations, and rational-equality checks are `FINITE_COMPUTED local`. They prove no universal statement about arbitrary capacities, lengths, or parameters.
3. This chapter uses no floating-point trajectory, does not promote successful program execution into a termination theorem, and introduces no external computer-assisted proof, preprint claim, or open-status assertion.
4. Completion of the “method catalog” means only that the nine interfaces in this chapter are complete. It pre-awards no branch-wide L1/L2/L3/L4 rating and does not imply methodological closure of every iteration problem.

### 7. Exercises

**Exercise R5-1.** The states are integers, and the initial state is \(1\). Each step permits \(x\to x+2\) or \(x\to3x\). Prove that every reachable state is odd and that 12 is unreachable. If the target is changed to 9, can this invariant prove reachability?

**Exercise R5-2.** Construct a three-state example in which a predicate \(P\) holds on every reachable state but is not a preserved predicate on the whole state set. Explain why “reachable-state invariant” and “preserved predicate” must not be conflated.

**Exercise R5-3.** On \(\{0,1,\ldots,20\}\), let
\[
f(x)=\min(x+2,20),
\qquad x_0=1.
\]
Find the exact first time at which a fixed point is reached, and compare it with the D5-P2 upper bound.

**Exercise R5-4.** Give a state machine with a weakly decreasing natural-valued derived variable that nevertheless has an infinite execution. Why does this not contradict D5-P3?

**Exercise R5-5.** On \(\mathbb N\), apply \(x\to x-3\) whenever \(x\ge3\), and stop otherwise. Starting from \(x_0=100\), find the actual number of transitions and give an upper bound using D5-P4.

**Exercise R5-6.** For the lexicographic machine in §2.8, list the full orbit from \((2,1)\) and check its number of transitions. Identify a step where the ordinary sum \(a+b\) strictly increases, and explain why this does not affect the termination proof.

**Exercise R5-7.** Compute \(\gcd(252,105)\) using the state transitions of D5-P6. Write every division with remainder, the termination argument, and the reason the returned value is correct.

**Exercise R5-8.** Let
\[
x_0=1,
\qquad
x_{n+1}=(n+1)x_n+(n+1)!.
\]
Use D5-P7 to find a closed form, and reduce it to its simplest form.

**Exercise R5-9.** Prove using only finite telescoping that
\[
\sum_{k=0}^{n}k\cdot k!=(n+1)!-1.
\]
Do not replace the general proof by computing initial terms.

**Exercise R5-10.** For \(f(x)=5x-8\) and \(x_0=3\), use fixed-point normalization to find \(x_n\), and substitute it directly back into the recurrence.

**Exercise R5-11.** Work modulo 6 with
\[
x_{n+1}\equiv3x_n+1\pmod6.
\]
Prove that there is no fixed point. Then, from \(x_0=0\), find the first five states and the canonical parameters, and explain why no division by \(3-1\) is needed.

**Exercise R5-12.** For \(\Phi(u)=u+u^{-1}\) in D5-P9, prove that \(u\) and \(u^{-1}\) project to the same state. Then prove that no nonzero rational \(u\) satisfies \(1=u+u^{-1}\). Finally, check \(x_3=65537/256\) from \(u_0=2\).

### 8. Solutions

**Solution R5-1.** The initial state 1 is odd. If \(x\) is odd, then \(x+2\) is odd, and \(3x\), being a product of odd numbers, is also odd. Both transition types therefore preserve oddness. By D5-P1, every reachable state is odd; since 12 is even, it is unreachable. Although 9 is odd, the invariant supplies only a necessary condition and cannot prove reachability. In fact, \(1\to3\to9\) provides a separate execution witnessing reachability.

**Solution R5-2.** Take
\[
S=\{0,1,2\},
\qquad s_0=0,
\]
with \(1\to2\) as the only transition. Let \(P(0)=P(1)=\mathrm{true}\) and \(P(2)=\mathrm{false}\). The only reachable state is 0, so \(P\) holds on every reachable state. Yet \(P(1)\) is true and \(1\to2\), while \(P(2)\) is false, so \(P\) is not preserved. The first notion is a conclusion about the reachable set; the second is an edge-by-edge condition usable in the induction step.

**Solution R5-3.** For \(0\le n\le9\), \(x_n=2n+1\), ending with \(x_9=19\). The next step is
\[
x_{10}=\min(21,20)=20,
\]
and afterwards \(f(20)=20\). Hence the first arrival at a fixed point occurs at \(N=10\). The general D5-P2 bound is \(B-x_0=20-1=19\), which is valid but not tight.

**Solution R5-4.** Take \(S=\mathbb N\), allow \(x\to x\) at every \(x\), and put \(\Phi(x)=x\). Then \(\Phi\) is weakly decreasing, while \(x,x,x,\ldots\) is an infinite execution. D5-P3 requires strict descent \(\Phi(t)<\Phi(s)\); the identity transition satisfies only equality, so there is no counterexample.

**Solution R5-5.** After \(n\) steps, \(x_n=100-3n\). At \(n=32\), \(x_{32}=4\), so another transition is legal. At \(n=33\), \(x_{33}=1\), and the machine stops. The actual count is 33. Taking \(\Phi(x)=x\), \(L=0\), and \(\delta=3\), D5-P4 gives
\[
N\le\left\lfloor\frac{100}{3}\right\rfloor=33.
\]
The bound is attained in this example.

**Solution R5-6.** The full orbit is
\[
\begin{aligned}
&(2,1),(2,0),(1,4),(1,3),(1,2),(1,1),\\
&(1,0),(0,3),(0,2),(0,1),(0,0),
\end{aligned}
\]
so there are 10 transitions. At \((2,0)\to(1,4)\), \(a+b\) rises from 2 to 5. Termination uses the lexicographic order of \((a,b)\), not the ordinary sum; the first coordinate drops from 2 to 1 at this step, preserving strict lexicographic descent.

**Solution R5-7.** The divisions are
\[
252=2\cdot105+42,
\qquad105=2\cdot42+21,
\qquad42=2\cdot21+0.
\]
The state orbit is
\[
(252,105),(105,42),(42,21),(21,0).
\]
The second coordinates 105, 42, 21, 0 strictly decrease to termination, giving 3 actual transitions. The invariant gives
\[
\gcd(252,105)=\gcd(105,42)=\gcd(42,21)=\gcd(21,0)=21.
\]
The final state returns its first coordinate, 21; neither partial correctness nor termination alone suffices for the full conclusion.

**Solution R5-8.** In D5-P7, \(P_n=n!\) and \(b_n/P_{n+1}=1\). Therefore
\[
x_n=n!\left(1+\sum_{j=0}^{n-1}1\right)=n!(n+1)=(n+1)!.
\]
For a direct check, \(x_0=1=1!\), and
\[
\begin{aligned}
(n+1)x_n+(n+1)!
&=(n+1)(n+1)!+(n+1)!\\
&=(n+2)(n+1)!=(n+2)!,
\end{aligned}
\]
which is exactly \(x_{n+1}\). The first equality uses \(x_n=(n+1)!\); the leading factor \(n+1\) must not be dropped. Both the simplified closed form and the substitution must be checked.

**Solution R5-9.** By the definition of factorial,
\[
(k+1)!-k!=\bigl((k+1)-1\bigr)k!=k\cdot k!.
\]
Thus the sum is
\[
\sum_{k=0}^{n}\bigl((k+1)!-k!\bigr).
\]
By D2-P8, every intermediate term cancels, leaving \((n+1)!-0!=(n+1)!-1\). The proof uses the same identity for every \(n\ge0\) and depends on no finite sample.

**Solution R5-10.** Since \(5\ne1\), the fixed point is
\[
x_*=\frac{-8}{1-5}=2.
\]
Put \(y=x-2\). Then \(y_{n+1}=5y_n\) and \(y_0=1\), so
\[
\boxed{x_n=2+5^n}.
\]
Substitution gives
\[
5x_n-8=5(2+5^n)-8=2+5^{n+1}=x_{n+1}.
\]
The initial value also satisfies \(x_0=2+5^0=3\).

**Solution R5-11.** If \(x\) is a fixed point, then
\[
x\equiv3x+1\pmod6,
\qquad\text{equivalently}\qquad
2x+1\equiv0\pmod6.
\]
But \(2x+1\) is odd, whereas a multiple of 6 is even, so equality is impossible and no fixed point exists. From 0, the first five states are
\[
0,1,4,1,4.
\]
The first repetition is \(x_3=x_1\), giving canonical parameters \((\mu,\lambda)=(1,2)\). The unified D4-P4 formula is
\[
x_n\equiv3^n x_0+\sum_{j=0}^{n-1}3^j\pmod6,
\]
which divides by no \(3-1\). Modulo 6, \(3-1=2\) is noninvertible. Forcing fixed-point normalization is therefore unnecessary and would obscure the fact that this example has no fixed point.

**Solution R5-12.** Directly,
\[
\Phi(u^{-1})=u^{-1}+(u^{-1})^{-1}=u^{-1}+u=\Phi(u).
\]
If \(1=u+u^{-1}\), multiplication by the nonzero \(u\) gives
\[
u^2-u+1=0.
\]
But for every rational \(u\),
\[
u^2-u+1=\left(u-\frac12\right)^2+\frac34\ge\frac34,
\]
so it cannot equal 0. The initial value 1 therefore has no such nonzero rational parametrization. Finally, with \(u_0=2\),
\[
x_3=2^{2^3}+2^{-2^3}=2^8+2^{-8}
=256+\frac1{256}
=\frac{65537}{256}.
\]
This agrees with three successive applications of \(x\mapsto x^2-2\).

### 9. End-of-Chapter Interfaces and Revision History

#### 9.1 Reusable Interfaces Established Here

| Interface | Content | Restriction on later use |
|---|---|---|
| D5-P1 | Initial truth plus stepwise preservation gives a reachable-state invariant and an unreachability test | Separate preserved predicates from predicates true only on the reachable set |
| D5-P2 | A weakly monotone orbit on a finite integer interval stabilizes, with a quantitative bound | Do not generalize to convergence of arbitrary rational or real orbits |
| D5-P3–P4 | Natural-number strict descent gives termination; a lower-bounded potential with drops of at least \(\delta\) gives a step bound | Weak decrease, real descent without a positive lower bound, and running time need separate arguments |
| D5-P5 | Finite-dimensional natural-number lexicographic order has no infinite strictly decreasing sequence and supports multistage termination | It gives no automatic uniform step bound and is not interchangeable with product order |
| D5-P6 | Euclid's invariant, partial correctness, termination, and returned value are proved together | Do not treat the crude bound as refined; stop when the divisor is zero |
| D5-P7 | Weighted finite telescoping solves a first-order recurrence with nonzero variable coefficients | Split at zero coefficients; introduce no infinite-series convergence |
| D5-P8 | A rational affine iteration has separate closed forms for \(a=1\) and \(a\ne1\) | Modular division requires invertibility; no limit statement is included |
| D5-P9 | Nonbijective semiconjugacy transfers orbits forwards and yields the reciprocal-square closed form | Do not lift least periods backwards or claim parametrization of every rational initial value |

#### 9.2 Boundaries Left Open

Exact interval maps, real orbits, and the analysis junction of Round 6 are not completed here. This chapter does not develop general repeated-root theory, non-rational-root extensions, the complete closed-form theory of linear recurrences, analytic generating functions, radii of convergence, asymptotic methods, continuous interval maps, Sharkovskii theory, the full Banach fixed-point theorem, Pollard factorization, randomized heuristics, or average-case performance theorems. Finite enumerations and program outputs remain local evidence. Completion of this local method catalog pre-awards no branch-wide maturity rating.

Independent recomputation appears in the [*Method Catalog Verification Log*](../验证·Verification/方法目录验证记录·Method%20Catalog%20Verification%20Log.md). Source versions and actual reading ranges appear in [*Monographs and Primary Sources*](../专著与原始文献·Monographs%20and%20Primary%20Sources.md), §§1.11–1.12.

#### 9.3 Revision History

- **5 December 2026, B2 Round 5, v0.1**: Created the bilingual *Method Catalog: Invariants, Descent, and Coordinate Changes*. Established D5-P1–D5-P9, M5-1–M5-9, 12 exercises with synchronous solutions, and a fixed-instance check table. Added specified-passage interfaces to MIT's 2015 state-machine chapter excerpt and 2024 state-machine lecture. Real analysis, randomized methods, and later-round material remain outside the chapter.
