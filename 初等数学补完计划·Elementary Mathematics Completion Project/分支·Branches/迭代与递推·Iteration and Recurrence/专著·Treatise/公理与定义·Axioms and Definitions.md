# 公理与定义·Axioms and Definitions

## 中文版

### 0. 文档状态与适用范围

本文件是 B2《迭代与递推·Iteration and Recurrence》专著的第 2 轮单元。它把第 1 轮的范围校准改写为可直接使用的模型公设、状态语义和精确数据约定，并建立线性递推、形式生成函数、有限差分与 Josephus 问题的最小正典接口。

“公理”在本章指**模型公设**，不是集合论或逻辑学的基础公理；本章不讨论这些公设的独立性、相容性或完备性。默认核心仍是离散时间、确定性、可精确编码的迭代与递推。实数完备性、极限收敛、连续区间映射、复迭代和解析渐近均不因某个公式可以写出而自动进入核心。

迭代术语背景参照 Kuczma、Choczewski、Ger 1990；递推、Josephus、有限差分与生成函数的正典接口参照 Graham、Knuth、Patashnik 1994 第 2 版和 Wilf 的 *generatingfunctionology*。完整版本与证据等级见[《专著与原始文献》](../专著与原始文献·Monographs%20and%20Primary%20Sources.md) §1.1、§1.5、§1.6。本章所有命题均在明确模型中自行证明，不把目录级书目核查冒充原文证明核读，也不主张标准事实的历史优先权。

### 1. 模型公设

| 编号 | 公设 | 形式含义 |
|---|---|---|
| D2-A1 | 离散时间 | 时间指标为 \(\mathbb N=\{0,1,2,\ldots\}\)；有限计算另用 \(0\le n\le N\)。本章不默认连续时间或负时间。 |
| D2-A2 | 状态充分性 | 状态 \(x\in S\) 必须包含预测下一步所需的全部规则信息。若未来还依赖未记录的历史或记忆，先扩大状态，不得仍称原变量为充分状态。 |
| D2-A3 | 确定性单步转移 | 在转移有定义处，当前状态唯一决定下一状态。核心模型不含随机选择、同时行动或一状态多后继的非确定性。 |
| D2-A4 | 精确数据与表示 | 初始值、参数、运算、比较和相等判定按题意精确给出。有限整数、有理数和有限表优先；浮点近似不得静默替换精确对象。 |
| D2-A5 | 总体性／部分性显式化 | 必须说明 \(f:S\to S\) 处处有定义，还是 \(f:S\rightharpoonup S\) 只在部分状态有定义。部分系统的停止是一种结局。 |
| D2-A6 | 不偷带分析假设 | 极限、连续性、完备性、导数、无穷构造和抽象代数结构若被使用，必须另列并重新审查准入；“序列可计算”本身不证明其收敛。 |

这些公设不预先要求 \(S\) 有限，也不要求轨道终止或周期。有限性、可逆性、终止性和周期性都是后续需要分别证明或额外假设的性质。

### 2. 状态、轨道与部分系统

#### 2.1 总体映射与唯一轨道

给定 \(f:S\to S\) 和 \(x_0\in S\)，其**轨道**是序列

\[
x_{n+1}=f(x_n),\qquad n\ge0,
\]

记为 \(\operatorname{Orb}_f(x_0)=(x_0,x_1,\ldots)\)。对 \(N\ge0\)，前 \(N+1\) 个状态组成**有限轨道段** \((x_0,\ldots,x_N)\)。

**命题 D2-P1（标准事实；术语背景见 Kuczma–Choczewski–Ger 1990）。** 总体确定性映射 \(f:S\to S\) 与初始状态 \(x_0\) 唯一确定一条无限轨道。

**模型与假设**：\(f\) 对每个 \(x\in S\) 都有且只有一个值 \(f(x)\in S\)，初始状态已给定。

**证明**：存在性由数学归纳法得到：\(x_0\) 已给；若 \(x_n\) 已定义，则令 \(x_{n+1}=f(x_n)\)。唯一性也由归纳得到：若另一序列 \((y_n)\) 满足同样规则且 \(y_0=x_0\)，由 \(y_n=x_n\) 可得 \(y_{n+1}=f(y_n)=f(x_n)=x_{n+1}\)。证毕。

**不可推出项**：唯一轨道不表示轨道无重复、最终周期、收敛或可在固定步数内求出任意项；这些分别是不同问题。

#### 2.2 部分映射与停止

若 \(f:S\rightharpoonup S\) 只在 \(\operatorname{dom}f\subseteq S\) 上有定义，则从 \(x_0\) 出发的**最大已定义轨道段**在首个使 \(f\) 无定义的状态结束。若始终没有这样的状态，则得到无限轨道。到达无定义状态之后，不再凭空指定后续状态。

如需把停止改写为总体系统，引入新状态 \(\perp\notin S\)，令 \(\widehat S=S\cup\{\perp\}\)，并定义

\[
\widehat f(x)=
\begin{cases}
f(x),&x\in\operatorname{dom}f,\\
\perp,&x\in S\setminus\operatorname{dom}f,
\end{cases}
\qquad
\widehat f(\perp)=\perp.
\]

于是 \(\perp\) 是吸收状态。这个扩展只统一记录停止，不改变原系统在普通状态上的任何一步，也不证明原系统一定停止。

#### 2.3 高阶递推的状态化

设 \(k\ge1\)，状态分量为 \(a_n\in S\)，且

\[
a_{n+k}=F(a_n,a_{n+1},\ldots,a_{n+k-1}).
\]

这里 \(F\) 是单值映射；若为部分映射，则同样适用停止约定。定义记忆状态

\[
s_n=(a_n,a_{n+1},\ldots,a_{n+k-1})\in S^k
\]

和转移

\[
T(a_0,\ldots,a_{k-1})
=(a_1,\ldots,a_{k-1},F(a_0,\ldots,a_{k-1})).
\]

**命题 D2-P2（标准状态构造；正典背景见 Graham–Knuth–Patashnik 1994）。** 若 \(F\) 总体有定义，则给定 \(a_0,\ldots,a_{k-1}\) 后，上述高阶递推与由 \(s_0=(a_0,\ldots,a_{k-1})\)、\(s_{n+1}=T(s_n)\) 生成的一阶系统具有唯一且相同的分量序列。

**证明**：由 D2-P1，状态轨道唯一。设 \(s_n=(a_n,\ldots,a_{n+k-1})\)，则由 \(T\) 的定义和递推式，

\[
s_{n+1}=(a_{n+1},\ldots,a_{n+k-1},a_{n+k}),
\]

恰为下一记忆状态。归纳可得所有 \(n\) 的对应关系。反过来，给定状态轨道，取其第一个分量即得满足原递推的序列。唯一性来自初值归纳或 D2-P1。若 \(F\) 为部分映射，则同一论证持续到首次无定义步。证毕。

**例**：Fibonacci 递推 \(a_{n+2}=a_{n+1}+a_n\) 不能只留下当前一项作为状态；应取 \(s_n=(a_n,a_{n+1})\)，此时

\[
T(u,v)=(v,u+v).
\]

**何时失效**：若未来项还依赖未写入状态的另一段历史、外部输入或随机量，则上述固定长度的 \(T\) 不充分，必须重新建模。

#### 2.4 状态与观测输出

若只关心状态的某个读数，可另给输出函数 \(h:S\to Y\)，并写 \(y_n=h(x_n)\)。输出序列一般不等于状态轨道。即使 \(h\) 恒定，状态仍可能变化；反之，完整状态轨道当然决定输出序列。

这一区分要求高阶递推的“所求数列”与“充分记忆状态”分开书写。不能仅因两个系统产生相同的前几项输出，就断言它们的状态转移相同。

### 3. 精确编码、重复与坐标变换

#### 3.1 本章允许的精确表示

| 对象 | 本章表示约定 | 不可静默附加的含义 |
|---|---|---|
| 有限集合 | 明确列出元素，或给出有限标签与转移表 | 有限性本身不说明寻找周期的算法高效 |
| 整数 | 任意精度整数；加减乘和大小比较按精确算术理解 | 不用固定字长溢出结果代替整数结论 |
| 有理数 | \(p/q\)，其中 \(p\in\mathbb Z\)、\(q\in\mathbb Z_{>0}\)；需要相等判定时可化为既约形式，并约定 \(0=0/1\) | 不因此纳入任意实数或实数完备性 |
| 有限剩余类 | 模 \(m\) 时用 \(0,1,\ldots,m-1\) 作代表，运算后取最小非负剩余 | 不必引入抽象商结构作为证明依据 |
| 有限元组 | 各坐标分别采用精确表示，按坐标运算 | 不把输出坐标误认为完整状态 |

一个无限状态空间可以在核心中出现，只要所讨论的每个输入、每步运算和所用比较都有明确精确定义。相反，任意实函数或“某个未指定表示的实数列”不能仅凭数学记号进入可精确计算模型。

#### 3.2 重复、尾长与周期

若存在 \(\mu\ge0\) 和 \(\lambda\ge1\)，使

\[
x_{n+\lambda}=x_n\qquad\text{对所有 }n\ge\mu,
\]

则称轨道**最终周期**；可取 \(\mu=0\) 时称**纯周期**。满足条件的最小 \(\mu\) 称为**尾长**，最小 \(\lambda\) 称为**最小周期**。周期为 1 的状态是不动点，即 \(f(x)=x\)。

**命题 D2-P3（确定性的直接后果）。** 若总体系统中有 \(i<j\) 且 \(x_i=x_j\)，则对所有 \(t\ge0\)，

\[
x_{i+t}=x_{j+t}.
\]

因此一次已证的状态重复就给出最终周期性，尾长至多 \(i\)，最小周期整除 \(j-i\)。

**证明**：对 \(t\) 归纳。\(t=0\) 即假设。若 \(x_{i+t}=x_{j+t}\)，两边应用同一单值映射 \(f\)，得到 \(x_{i+t+1}=x_{j+t+1}\)。故对所有 \(n\ge i\)，取 \(t=n-i\)，便有 \(x_{n+(j-i)}=x_n\)。最小周期整除任一周期，可由带余除法及最小性得到：若余数非零，则余数也是更小的周期，矛盾。证毕。

**不可推出项**：不同数值输出相同不等于完整状态重复；一次相等也不自动给出最小尾长。有限状态空间上为何必然出现重复，将由第 3 轮系统处理；本章只使用第 1 轮 C1 的存在性结论，不提前证明 Floyd／Brent 算法。

#### 3.3 共轭与坐标变换

设 \(f:S\to S\)、\(g:T\to T\)。若存在双射 \(\phi:S\to T\) 使

\[
\phi\circ f=g\circ\phi,
\qquad\text{等价地}\qquad
g=\phi\circ f\circ\phi^{-1},
\]

则称两个系统**共轭**，\(\phi\) 是坐标变换。

**命题 D2-P4（标准结构事实；背景见 Kuczma–Choczewski–Ger 1990）。** 共轭保持轨道与重复关系，并在周期参数存在时保持尾长和最小周期。

**证明**：令 \(y_n=\phi(x_n)\)。若 \(y_n=\phi(x_n)\)，则

\[
y_{n+1}=\phi(f(x_n))=g(\phi(x_n))=g(y_n),
\]

归纳得到 \(g\) 的轨道。因为 \(\phi\) 是双射，\(x_i=x_j\) 当且仅当 \(y_i=y_j\)，所以重复指标、尾长和周期完全相同。证毕。

**例**：在 \(\mathbb Q\) 上令 \(f(x)=(x+1)/2\)、\(\phi(x)=2x\)，则

\[
g(y)=\phi(f(\phi^{-1}(y)))=\frac{y+2}{2}.
\]

若 \(x_0=0\)，则 \(y_n=2x_n\)。这里只作精确坐标恒等式，不使用任何极限结论。

**何时失效**：若 \(\phi\) 不是单射，它可能把不同状态识别为同一输出，最小周期可能改变；此时不能把 D2-P4 的双射结论原样搬用。

### 4. 最小正典接口

本节不重写成熟教材的完整体系，只登记本教程后续可能调用的最小定义、标准结论和前置依赖。所有系数运算均在 \(\mathbb Q\) 或明确指定的整数范围内精确进行。

#### 4.1 线性递推与特征方程

对常数 \(c_0,\ldots,c_{k-1}\in\mathbb Q\)，称

\[
a_{n+k}=c_{k-1}a_{n+k-1}+\cdots+c_1a_{n+1}+c_0a_n
\]

为 \(k\) 阶常系数齐次线性递推，其**特征多项式**为

\[
\chi(t)=t^k-c_{k-1}t^{k-1}-\cdots-c_1t-c_0.
\]

约定 \(0^0=1\)，使 \(a_n=\lambda^n\) 在 \(n=0\) 时也有明确意义。

**命题 D2-P5（标准接口事实；参照 Graham–Knuth–Patashnik 1994 第 7 章）。** 对 \(\lambda\in\mathbb Q\)，序列 \(a_n=\lambda^n\) 满足上述递推，当且仅当 \(\chi(\lambda)=0\)。

**证明**：代入并整理得

\[
\lambda^{n+k}-\sum_{i=0}^{k-1}c_i\lambda^{n+i}
=\lambda^n\chi(\lambda).
\]

若 \(\chi(\lambda)=0\)，递推显然成立。反之，取 \(n=0\)，此时 \(\lambda^0=1\)，故递推成立给出 \(\chi(\lambda)=0\)。证毕。

**命题 D2-P6（二阶相异有理根接口）。** 设

\[
a_{n+2}=c_1a_{n+1}+c_0a_n
\]

的特征多项式有两个不同的有理根 \(r,s\)。则全部有理数解恰为

\[
a_n=Ar^n+Bs^n,
\]

其中 \(A,B\in\mathbb Q\) 由初值唯一确定。

**证明**：由 D2-P5 和线性性，每个 \(Ar^n+Bs^n\) 都是解。给定 \(a_0,a_1\)，系数须满足

\[
A+B=a_0,\qquad rA+sB=a_1.
\]

因 \(r-s\ne0\)，该二元一次方程组有唯一解

\[
A=\frac{a_1-sa_0}{r-s},
\qquad
B=\frac{ra_0-a_1}{r-s}.
\]

任一给定初值的递推解又由 D2-P2 唯一，故上述形式已经给出全部解。证毕。

**经典例题**：若

\[
a_{n+2}=3a_{n+1}-2a_n,\qquad a_0=2,\quad a_1=3,
\]

则 \(\chi(t)=t^2-3t+2=(t-1)(t-2)\)。设 \(a_n=A+B2^n\)，由初值得 \(A+B=2\)、\(A+2B=3\)，故 \(A=B=1\)，从而

\[
\boxed{a_n=1+2^n}.
\]

**何时失效／未覆盖**：重根时二阶相异根公式不能直接使用；非有理根、复根、变系数和非齐次项均不在本命题范围内。更高阶相异根的一般公式需要 Vandermonde 行列式等前置结论，本章未展开，后续不得把它当成已施工定理。

#### 4.2 形式普通生成函数

给定序列 \(a=(a_n)_{n\ge0}\)，其**形式普通生成函数**记为

\[
A(z)=\sum_{n\ge0}a_nz^n.
\]

在本接口中，它只是系数序列的记号，不是已经赋予收敛性的解析函数。两个形式级数相等，当且仅当对应系数全部相等。加法和 Cauchy 乘积逐系数定义：

\[
[z^n](A+B)=a_n+b_n,
\qquad
[z^n](AB)=\sum_{k=0}^n a_kb_{n-k}.
\]

每个指定系数只含有限次算术运算。并非任意无限序列都有有限全局编码；本项目实际施工的对象还须附递推、算法或其他明确规则。

**命题 D2-P7（形式几何级数；参照 Wilf，*generatingfunctionology*）。** 对 \(r\in\mathbb Q\)，形式恒等式

\[
\sum_{n\ge0}r^nz^n=\frac1{1-rz}
\]

成立，其含义仅是

\[
(1-rz)\sum_{n\ge0}r^nz^n=1
\]

的逐系数等式。

**证明**：左端常数项为 \(1\)。对 \(n\ge1\)，\(z^n\) 的系数为 \(r^n-r\cdot r^{n-1}=0\)。故乘积的所有系数与形式级数 \(1\) 相同。证毕。整个论证没有给 \(z\) 赋实数或复数值，也没有讨论收敛半径。

**经典例题**：继续取 \(a_{n+2}=3a_{n+1}-2a_n\)、\(a_0=2\)、\(a_1=3\)，令 \(A(z)=\sum a_nz^n\)。递推乘以 \(z^{n+2}\) 并对 \(n\ge0\) 求和，得到

\[
A-a_0-a_1z-3z(A-a_0)+2z^2A=0,
\]

所以

\[
A(z)=\frac{2-3z}{1-3z+2z^2}
=\frac1{1-z}+\frac1{1-2z}
=\sum_{n\ge0}(1+2^n)z^n.
\]

最后一个等号由 D2-P7 和逐系数加法得到，与 D2-P6 的结果一致。

**何时失效**：形式恒等式不自动允许在某个实数或复数值处代入，不证明收敛，也不直接给出渐近估计。需要这些结论时，必须另列分析工具并转入接轨区。

#### 4.3 有限差分与 Newton 前向公式

对序列 \(a=(a_n)_{n\ge0}\)，定义移位和向前差分：

\[
(Ea)_n=a_{n+1},
\qquad
(\Delta a)_n=a_{n+1}-a_n.
\]

因此 \(E=I+\Delta\)，其中 \(I\) 为恒等映射；高阶差分由 \(\Delta^{k+1}=\Delta(\Delta^k)\) 递归定义。

**命题 D2-P8（有限伸缩；参照 Graham–Knuth–Patashnik 1994 §2.6）。** 对任意 \(N\ge0\)，

\[
\sum_{n=0}^{N-1}(\Delta a)_n=a_N-a_0.
\]

**证明**：\(N=0\) 时两边均为 0。若公式对 \(N\) 成立，则加上 \((\Delta a)_N=a_{N+1}-a_N\) 即得对 \(N+1\) 的公式。也可直接观察有限和中的中间项两两抵消。证毕。

**命题 D2-P9（Newton 前向公式；标准有限差分接口）。** 对任意 \(n\ge0\)，

\[
a_n=\sum_{k=0}^n\binom nk(\Delta^ka)_0.
\]

**证明**：由定义，\(a_n=(E^na)_0\)。映射 \(I\) 与 \(\Delta\) 可交换，且 \(E=I+\Delta\)。对交换映射使用由 Pascal 恒等式归纳证明的有限二项式定理，得到

\[
E^n=(I+\Delta)^n=\sum_{k=0}^n\binom nk\Delta^k.
\]

在 \(a\) 上取值并取第 0 项即得所求公式。证明只使用有限代数恒等式，没有令步长趋近于 0。证毕。

**经典例题**：令 \(a_N=\sum_{j=0}^{N-1}(j+1)^2\)。由精确恒等式可得，对所有 \(N\ge0\)，

\[
(\Delta a)_N=(N+1)^2,
\qquad
(\Delta^2a)_N=2N+3,
\qquad
(\Delta^3a)_N=2,
\qquad
(\Delta^4a)_N=0.
\]

因而更高阶差分也恒为 0，而不仅是差分表的某个初始值为 0。取 \(N=0\)，由 D2-P9 得

\[
a_N=N+3\binom N2+2\binom N3
=\frac{N(N+1)(2N+1)}6.
\]

这给出平方和公式的纯有限差分推导。

**何时失效**：\(\Delta\) 不是导数，\(E\) 也不是连续流的极限。差分表的前若干行为零，不证明所有更高阶差分为零；本例的全称结论来自二次被加项的精确递推和 Newton 公式，而不是只看一张有限表。

#### 4.4 Josephus 问题：每轮淘汰第二个

**规则冻结**：\(n\) 个人按 \(1,2,\ldots,n\) 围成一圈，从 1 开始报数，每数到第二个人就淘汰该人，并沿同一方向继续，直至剩一人。记幸存者原编号为 \(J(n)\)。这是步长 2、从 2 号首先淘汰的一基编号模型；其他报数起点或步长是不同规则。

**命题 D2-P10（标准 Josephus 递推；参照 Graham–Knuth–Patashnik 1994 §1.3）。** 上述规则满足

\[
J(1)=1,
\qquad
J(2N)=2J(N)-1\quad(N\ge1),
\qquad
J(2N+1)=2J(N)+1\quad(N\ge1).
\]

**证明**：偶数 \(2N\) 时，第一轮依次淘汰 \(2,4,\ldots,2N\)，留下 \(1,3,\ldots,2N-1\)，下一步仍按同一相对位置继续。剩下的第 \(j\) 人原编号为 \(2j-1\)，故幸存者为 \(2J(N)-1\)。奇数 \(2N+1\) 时，先淘汰 \(2,4,\ldots,2N\)，随后淘汰 1，留下 \(3,5,\ldots,2N+1\)；剩下的第 \(j\) 人原编号为 \(2j+1\)，故幸存者为 \(2J(N)+1\)。\(J(1)=1\) 由规则直接得到。证毕。

**命题 D2-P11（步长 2 的闭式）。** 若唯一地把 \(n\ge1\) 写成

\[
n=2^m+\ell,
\qquad m\ge0,
\qquad 0\le\ell<2^m,
\]

则

\[
\boxed{J(n)=2\ell+1}.
\]

**证明**：对 \(n\) 作强归纳。\(n=1\) 时 \(m=\ell=0\)，公式给出 \(J(1)=1\)。

若 \(n=2N\)，由归纳假设写 \(N=2^m+\ell\)，则 \(n=2^{m+1}+2\ell\)，且 \(0\le2\ell<2^{m+1}\)。于是

\[
J(2N)=2J(N)-1=2(2\ell+1)-1=2(2\ell)+1,
\]

符合 \(n\) 的表示。

若 \(n=2N+1>1\)，写 \(n=2^m+\ell\)。因 \(n\) 为奇数，\(\ell\) 必为奇数，写 \(\ell=2r+1\)。则

\[
N=2^{m-1}+r,
\qquad 0\le r<2^{m-1},
\]

由归纳假设 \(J(N)=2r+1=\ell\)。故

\[
J(2N+1)=2J(N)+1=2\ell+1.
\]

强归纳完成证明。证毕。

**经典例题**：\(10=8+2\)，故 \(J(10)=5\)；\(16=16+0\)，故 \(J(16)=1\)。这些是闭式与递推的精确结果，不是对圆圈图形的目测。

**何时失效**：步长改为 \(k\ne2\)、首先淘汰者改变、反向报数或同时修改多条规则，都会改变递推。不得把 D2-P10、D2-P11 直接套到这些变体。

### 5. 基础习题

**习题 R2-1。** 在 \(S=\{0,1,2\}\) 上定义部分映射 \(f(0)=1\)、\(f(1)=2\)，而 \(f(2)\) 无定义。写出从 \(x_0=0\) 出发的最大已定义轨道段，以及加入吸收状态 \(\perp\) 后的扩展轨道。

**习题 R2-2。** 把 \(a_{n+2}=a_{n+1}+a_n\)、\(a_0=0\)、\(a_1=1\) 写成二阶记忆状态的一阶转移，并计算 \(s_3\)。

**习题 R2-3。** 在有理数域上令 \(x_{n+1}=(x_n+1)/2\)、\(x_0=0\)。写出前四项，并用归纳法证明 \(x_n=1-2^{-n}\) 对所有 \(n\ge0\) 成立。不得使用极限。

**习题 R2-4。** 令 \(\phi(x)=2x\)，把 R2-3 的系统共轭到坐标 \(y=\phi(x)\)。求 \(g\)、\(y_n\) 的闭式和 \(y_3\)，并说明为何不需要任何实分析工具。

**习题 R2-5。** 解递推

\[
a_{n+2}=5a_{n+1}-6a_n,
\qquad a_0=2,\quad a_1=5.
\]

**习题 R2-6。** 递推 \(a_{n+2}=2a_{n+1}-a_n\)、\(a_0=0\)、\(a_1=1\) 的特征多项式有重根 1。先求实际解，再证明它不能写成 \(A1^n+B1^n\)。

**习题 R2-7。** 设 \(a_0=0\)、\(a_{n+1}=2a_n+1\)。用形式普通生成函数求 \(A(z)\) 和 \(a_n\)，不得使用收敛论证。

**习题 R2-8。** 已知 \(a_0=0\) 且 \((\Delta a)_n=2n+1\)。只用 D2-P8 求 \(a_N\)。

**习题 R2-9。** 在本章冻结的 Josephus 规则下计算 \(J(13)\) 与 \(J(16)\)，并分别用闭式和 D2-P10 的递推核对 \(J(13)\)。

**习题 R2-10。** 构造一个二状态总体系统和一个恒定输出函数，使输出序列恒为 0，而状态序列永不恒定。这个例子排除了哪种错误推断？

**习题 R2-11。** 某程序用精确有理数验证了一条公式对 \(0\le n\le99\) 成立。它分别能否单独证明：（a）该有限范围内的公式；（b）公式对所有自然数成立；（c）轨道收敛？说明每层还缺什么。

### 6. 习题解答

**解 R2-1。** 最大已定义轨道段为

\[
(0,1,2),
\]

在状态 2 停止，因为 \(f(2)\) 无定义。扩展后为

\[
0,1,2,\perp,\perp,\ldots.
\]

吸收状态只是记录装置，不表示原映射在 2 处突然有了普通后继。

**解 R2-2。** 取 \(s_n=(a_n,a_{n+1})\)，则

\[
T(u,v)=(v,u+v),
\qquad s_0=(0,1).
\]

数列前六项为 \(0,1,1,2,3,5\)，故

\[
s_3=(a_3,a_4)=(2,3).
\]

**解 R2-3。** 前四项为

\[
0,\qquad \frac12,\qquad \frac34,\qquad \frac78.
\]

当 \(n=0\) 时，\(1-2^0=0=x_0\)。若 \(x_n=1-2^{-n}\)，则

\[
x_{n+1}=\frac{x_n+1}{2}
=\frac{2-2^{-n}}2
=1-2^{-(n+1)}.
\]

归纳完成。整个证明是精确有理恒等式，没有使用 \(n\to\infty\)。

**解 R2-4。** 由 \(\phi^{-1}(y)=y/2\)，

\[
g(y)=\phi(f(y/2))=2\cdot\frac{y/2+1}{2}=\frac{y+2}{2}.
\]

共轭给出 \(y_n=2x_n=2-2^{1-n}\)，所以

\[
y_3=2-\frac14=\frac74.
\]

这里只用双射、代入和有理数运算；没有求极限，也不需要完备性。

**解 R2-5。** 特征多项式为

\[
t^2-5t+6=(t-2)(t-3).
\]

设 \(a_n=A2^n+B3^n\)。初值给出

\[
A+B=2,
\qquad 2A+3B=5,
\]

所以 \(A=B=1\)。由 D2-P6，唯一解为

\[
\boxed{a_n=2^n+3^n}.
\]

**解 R2-6。** 实际数列由初值逐项得到 \(0,1,2,3,\ldots\)。猜测 \(a_n=n\)，则

\[
2a_{n+1}-a_n=2(n+1)-n=n+2=a_{n+2},
\]

且两个初值相符，故由唯一性知 \(a_n=n\)。另一方面，

\[
A1^n+B1^n=A+B
\]

是与 \(n\) 无关的常数，不可能同时等于 0、1、2 等不同值。因此二阶相异根形式在重根情形不充分；这不是计算失败，而是解的形式假设失效。

**解 R2-7。** 令 \(A(z)=\sum_{n\ge0}a_nz^n\)。由 \(a_0=0\) 和递推，

\[
A=\sum_{n\ge0}a_{n+1}z^{n+1}
=2zA+z\sum_{n\ge0}z^n
=2zA+\frac{z}{1-z}.
\]

故

\[
A(z)=\frac{z}{(1-z)(1-2z)}
=\frac1{1-2z}-\frac1{1-z}.
\]

由 D2-P7 逐系数读取，

\[
\boxed{a_n=2^n-1}.
\]

代入 \(a_0=0\) 和递推可直接复核；所有等式都是形式系数恒等式。

**解 R2-8。** 由 D2-P8，

\[
a_N=a_0+\sum_{n=0}^{N-1}(2n+1).
\]

而 \(2n+1=(n+1)^2-n^2\)，再次使用有限伸缩，得到

\[
\boxed{a_N=N^2}.
\]

也可把同一个恒等式代入有限和核对；没有使用积分或导数。

**解 R2-9。** 由 \(13=8+5\)，闭式给出

\[
J(13)=2\cdot5+1=11.
\]

递推核对为 \(J(13)=2J(6)+1\)，而 \(6=4+2\) 给出 \(J(6)=5\)，故 \(J(13)=11\)。另外 \(16=16+0\)，所以

\[
J(16)=1.
\]

两个结果都只适用于本章的步长 2 规则。

**解 R2-10。** 取 \(S=\{0,1\}\)，令

\[
f(0)=1,\qquad f(1)=0,
\]

并令 \(h(0)=h(1)=0\)。从 \(x_0=0\) 出发，状态为 \(0,1,0,1,\ldots\)，输出却为 \(0,0,0,\ldots\)。因此“输出恒定”不能推出“状态恒定”，更不能推出“状态是不动点”。

**解 R2-11。**  
（a）可以。若程序逐项、精确且无溢出地核对了这 100 项，它支持明确登记的 `FINITE_COMPUTED local` 有限结论。  
（b）不能单独推出。还缺一个覆盖所有 \(n\) 的一般证明，例如归纳、递推恒等式或共轭证明。  
（c）更不能。即使已证明所有项的精确公式，收敛仍需先定义极限并给出相应论证；在默认核心中不得从有限轨迹或公式外形直接宣判收敛。

### 7. 本章边界与下一轮接口

本章完成了模型公设、总体／部分轨道、高阶递推状态化、状态与输出、精确表示、重复与周期术语、共轭，以及四个最小正典接口。它没有展开以下内容：

1. 有限函数图的分量结构、尾长＋周期的算法表示，以及 Floyd／Brent 的正确性与复杂度；
2. 一般阶线性递推的完整重根理论、非有理根扩张或矩阵方法；
3. 生成函数的解析代入、收敛半径与渐近方法；
4. 一般步长 Josephus 问题的分类；
5. 实轨道收敛、连续区间 Sharkovskii 理论或完整 Banach 不动点定理。

第 3 轮进入有限状态与函数图。本章的 D2-P3 只说明“确定性如何把一次重复延伸为周期”，不提前替代第 3 轮的存在性、算法和正确性边界。有限实例复算见[《公理与定义验证记录》](../验证·Verification/公理与定义验证记录·Axioms%20and%20Definitions%20Verification%20Log.md)，范围勘误仍受[《施工校准与勘误》](../施工校准与勘误·Construction%20Calibration%20and%20Corrections.md)约束。

### 8. 修订记录

- **2026-12-05，第 2 轮**：新建双语《公理与定义》；加入 D2-A1—D2-A6、D2-P1—D2-P11 和 11 道同步习题解答；建立线性递推、形式生成函数、有限差分、Josephus 的最小正典接口；未展开第 3 轮算法正文。

## English Version

### 0. Document Status and Scope

This is the Round-2 unit of the B2 treatise, *Iteration and Recurrence*. It converts the Round-1 scope calibration into modeling postulates, state semantics, and exact-data conventions ready for direct use. It also establishes minimal canonical interfaces for linear recurrences, formal generating functions, finite differences, and the Josephus problem.

Here “axioms” mean **modeling postulates**, not foundational axioms of set theory or logic; their independence, consistency, and completeness are not under discussion. The default core remains discrete-time, deterministic, exactly encodable iteration and recurrence. Completeness of the reals, limit convergence, continuous interval maps, complex iteration, and analytic asymptotics do not enter the core merely because a formula can be displayed.

Terminological background on iteration follows Kuczma, Choczewski, and Ger 1990. Canonical interfaces for recurrences, Josephus, finite differences, and generating functions follow Graham, Knuth, and Patashnik's second edition of 1994 and Wilf's *generatingfunctionology*. Full edition and evidence records appear in [*Monographs and Primary Sources*](../专著与原始文献·Monographs%20and%20Primary%20Sources.md), §§1.1, 1.5, and 1.6. Every proposition in this chapter is proved within its stated model. Contents-level bibliographic checking is not represented as checking proofs in the originals, and no historical priority is claimed for standard facts.

### 1. Modeling Postulates

| ID | Postulate | Formal meaning |
|---|---|---|
| D2-A1 | Discrete time | Time is indexed by \(\mathbb N=\{0,1,2,\ldots\}\); finite computations separately use \(0\le n\le N\). Neither continuous nor negative time is assumed. |
| D2-A2 | State sufficiency | A state \(x\in S\) must contain all rule information needed to predict the next step. If the future also depends on unrecorded history or memory, enlarge the state rather than calling the original variable sufficient. |
| D2-A3 | Deterministic one-step transition | Wherever the transition is defined, the current state uniquely determines the next state. The core model contains no random choice, simultaneous action, or nondeterministic multiplicity of successors. |
| D2-A4 | Exact data and representation | Initial values, parameters, operations, comparisons, and equality tests are given exactly as required by the problem. Finite integers, rationals, and finite tables take priority; floating-point approximations may not silently replace exact objects. |
| D2-A5 | Explicit totality or partiality | State whether \(f:S\to S\) is total or \(f:S\rightharpoonup S\) is defined only on part of the state space. Halting is an outcome of a partial system. |
| D2-A6 | No smuggled analytic hypotheses | If limits, continuity, completeness, derivatives, infinite constructions, or abstract algebraic structures are used, they must be declared and subjected to a fresh admission review. Computability of a sequence does not itself prove convergence. |

These postulates require neither finiteness of \(S\) nor termination or periodicity of an orbit. Finiteness, invertibility, termination, and periodicity are separate properties to be assumed or proved later.

### 2. States, Orbits, and Partial Systems

#### 2.1 Total Maps and Unique Orbits

Given \(f:S\to S\) and \(x_0\in S\), the **orbit** is the sequence

\[
x_{n+1}=f(x_n),\qquad n\ge0,
\]

denoted \(\operatorname{Orb}_f(x_0)=(x_0,x_1,\ldots)\). For \(N\ge0\), the first \(N+1\) states form the **finite orbit segment** \((x_0,\ldots,x_N)\).

**Proposition D2-P1 (standard fact; terminological background in Kuczma–Choczewski–Ger 1990).** A total deterministic map \(f:S\to S\) and an initial state \(x_0\) determine a unique infinite orbit.

**Model and hypotheses**: For every \(x\in S\), \(f\) has exactly one value \(f(x)\in S\), and the initial state is given.

**Proof**: Existence follows by mathematical induction: \(x_0\) is given, and if \(x_n\) is defined, put \(x_{n+1}=f(x_n)\). Uniqueness also follows by induction. If another sequence \((y_n)\) satisfies the same rule and \(y_0=x_0\), then \(y_n=x_n\) implies \(y_{n+1}=f(y_n)=f(x_n)=x_{n+1}\). This completes the proof.

**What does not follow**: A unique orbit need not be nonrepeating, eventually periodic, convergent, or computable at an arbitrary index within a fixed step bound; these are distinct questions.

#### 2.2 Partial Maps and Halting

If \(f:S\rightharpoonup S\) is defined only on \(\operatorname{dom}f\subseteq S\), the **maximal defined orbit segment** from \(x_0\) ends at the first state where \(f\) is undefined. If no such state occurs, the orbit is infinite. No subsequent state is invented after an undefined transition.

To record halting in a total system, adjoin a fresh state \(\perp\notin S\), put \(\widehat S=S\cup\{\perp\}\), and define

\[
\widehat f(x)=
\begin{cases}
f(x),&x\in\operatorname{dom}f,\\
\perp,&x\in S\setminus\operatorname{dom}f,
\end{cases}
\qquad
\widehat f(\perp)=\perp.
\]

Thus \(\perp\) is absorbing. This extension only records halting uniformly. It changes no original transition between ordinary states and does not prove that the original system must halt.

#### 2.3 Converting a Higher-Order Recurrence to a State

Let \(k\ge1\), let the scalar entries satisfy \(a_n\in S\), and suppose

\[
a_{n+k}=F(a_n,a_{n+1},\ldots,a_{n+k-1}).
\]

Here \(F\) is single-valued; if it is partial, the halting convention applies as above. Define the memory state

\[
s_n=(a_n,a_{n+1},\ldots,a_{n+k-1})\in S^k
\]

and the transition

\[
T(a_0,\ldots,a_{k-1})
=(a_1,\ldots,a_{k-1},F(a_0,\ldots,a_{k-1})).
\]

**Proposition D2-P2 (standard state construction; canonical background in Graham–Knuth–Patashnik 1994).** If \(F\) is total, then, given \(a_0,\ldots,a_{k-1}\), the higher-order recurrence and the first-order system generated by \(s_0=(a_0,\ldots,a_{k-1})\), \(s_{n+1}=T(s_n)\) have unique solutions with the same component sequence.

**Proof**: The state orbit is unique by D2-P1. If \(s_n=(a_n,\ldots,a_{n+k-1})\), the definition of \(T\) and the recurrence give

\[
s_{n+1}=(a_{n+1},\ldots,a_{n+k-1},a_{n+k}),
\]

which is precisely the next memory state. Induction establishes the correspondence for every \(n\). Conversely, the first component of a state orbit yields a sequence satisfying the original recurrence. Uniqueness follows by induction on the initial values or by D2-P1. If \(F\) is partial, the same argument continues until the first undefined step. This completes the proof.

**Example**: For the Fibonacci recurrence \(a_{n+2}=a_{n+1}+a_n\), the current term alone is not a sufficient state. Take \(s_n=(a_n,a_{n+1})\), so that

\[
T(u,v)=(v,u+v).
\]

**Failure conditions**: If future terms also depend on history omitted from the state, external input, or randomness, the fixed-length transition \(T\) is insufficient and the model must be rebuilt.

#### 2.4 States and Observed Outputs

If only a reading of the state is of interest, give a separate output function \(h:S\to Y\) and write \(y_n=h(x_n)\). An output sequence is generally not the state orbit. Even if \(h\) is constant, the state may change; conversely, a complete state orbit always determines its output sequence.

This distinction requires the “sequence sought” in a higher-order recurrence to be separated from its “sufficient memory state.” Two systems cannot be asserted to have the same state transition merely because their first few observed outputs agree.

### 3. Exact Encodings, Repetition, and Coordinate Changes

#### 3.1 Exact Representations Admitted in This Chapter

| Object | Representation convention in this chapter | Meaning not silently attached |
|---|---|---|
| Finite set | List its elements explicitly, or provide finite labels and a transition table | Finiteness alone does not make a cycle-finding algorithm efficient |
| Integer | Arbitrary-precision integer, with exact addition, subtraction, multiplication, and order comparison | Fixed-width overflow does not replace an integer conclusion |
| Rational | \(p/q\), with \(p\in\mathbb Z\) and \(q\in\mathbb Z_{>0}\); for equality tests, reduce to lowest terms and use \(0=0/1\) | This does not admit arbitrary reals or completeness of the reals |
| Finite residue class | Modulo \(m\), use representatives \(0,1,\ldots,m-1\) and reduce to the least nonnegative residue after operations | No abstract quotient structure is needed as a ground of inference |
| Finite tuple | Represent and compute each coordinate exactly | Do not confuse an output coordinate with the complete state |

An infinite state space may occur in the core provided that every input, step, and comparison under discussion has an explicit exact definition. By contrast, an arbitrary real function or “a real sequence with unspecified representations” cannot enter an exactly computable model merely through mathematical notation.

#### 3.2 Repetition, Tail Length, and Period

If there are \(\mu\ge0\) and \(\lambda\ge1\) such that

\[
x_{n+\lambda}=x_n\qquad\text{for every }n\ge\mu,
\]

the orbit is **eventually periodic**; it is **purely periodic** when \(\mu=0\) is admissible. The least admissible \(\mu\) is the **tail length**, and the least \(\lambda\) is the **least period**. A state of period 1 is a fixed point, \(f(x)=x\).

**Proposition D2-P3 (a direct consequence of determinism).** If a total system has \(i<j\) and \(x_i=x_j\), then for every \(t\ge0\),

\[
x_{i+t}=x_{j+t}.
\]

Thus one proved repetition of a complete state yields eventual periodicity, with tail length at most \(i\), and the least period divides \(j-i\).

**Proof**: Induct on \(t\). The case \(t=0\) is the hypothesis. If \(x_{i+t}=x_{j+t}\), applying the same single-valued map \(f\) to both sides gives \(x_{i+t+1}=x_{j+t+1}\). Hence, for every \(n\ge i\), putting \(t=n-i\) gives \(x_{n+(j-i)}=x_n\). That the least period divides every period follows by division with remainder and minimality: a nonzero remainder would itself be a smaller period, a contradiction. This completes the proof.

**What does not follow**: Equality of numerical outputs is not necessarily repetition of complete states, and one equality does not automatically give the least tail length. Why a finite state space must produce a repetition is treated systematically in Round 3. This chapter uses only the existence statement C1 from Round 1 and does not prove Floyd's or Brent's algorithms in advance.

#### 3.3 Conjugacy and Coordinate Changes

Let \(f:S\to S\) and \(g:T\to T\). If a bijection \(\phi:S\to T\) satisfies

\[
\phi\circ f=g\circ\phi,
\qquad\text{equivalently}\qquad
g=\phi\circ f\circ\phi^{-1},
\]

the two systems are **conjugate**, and \(\phi\) is a coordinate change.

**Proposition D2-P4 (standard structural fact; background in Kuczma–Choczewski–Ger 1990).** Conjugacy preserves orbits and repetitions and, when periodic parameters exist, preserves tail length and least period.

**Proof**: Put \(y_n=\phi(x_n)\). If \(y_n=\phi(x_n)\), then

\[
y_{n+1}=\phi(f(x_n))=g(\phi(x_n))=g(y_n),
\]

so induction identifies the orbit of \(g\). Because \(\phi\) is bijective, \(x_i=x_j\) if and only if \(y_i=y_j\); hence repetition indices, tail lengths, and periods agree. This completes the proof.

**Example**: Over \(\mathbb Q\), let \(f(x)=(x+1)/2\) and \(\phi(x)=2x\). Then

\[
g(y)=\phi(f(\phi^{-1}(y)))=\frac{y+2}{2}.
\]

If \(x_0=0\), then \(y_n=2x_n\). This is an exact coordinate identity and uses no limit assertion.

**Failure conditions**: If \(\phi\) is not injective, it may identify distinct states as one output and alter the least period. The bijective conclusion D2-P4 cannot then be reused unchanged.

### 4. Minimal Canonical Interfaces

This section does not rewrite the complete apparatus of mature textbooks. It records only the minimal definitions, standard conclusions, and prerequisites that later units of this treatise may invoke. All coefficient operations are exact over \(\mathbb Q\) or over an explicitly specified integer domain.

#### 4.1 Linear Recurrences and Characteristic Equations

For constants \(c_0,\ldots,c_{k-1}\in\mathbb Q\), the relation

\[
a_{n+k}=c_{k-1}a_{n+k-1}+\cdots+c_1a_{n+1}+c_0a_n
\]

is a homogeneous linear recurrence of order \(k\) with constant coefficients. Its **characteristic polynomial** is

\[
\chi(t)=t^k-c_{k-1}t^{k-1}-\cdots-c_1t-c_0.
\]

The convention \(0^0=1\) makes \(a_n=\lambda^n\) meaningful at \(n=0\) as well.

**Proposition D2-P5 (standard interface fact; cf. Graham–Knuth–Patashnik 1994, Chapter 7).** For \(\lambda\in\mathbb Q\), the sequence \(a_n=\lambda^n\) satisfies the recurrence above if and only if \(\chi(\lambda)=0\).

**Proof**: Substitution and rearrangement give

\[
\lambda^{n+k}-\sum_{i=0}^{k-1}c_i\lambda^{n+i}
=\lambda^n\chi(\lambda).
\]

If \(\chi(\lambda)=0\), the recurrence is immediate. Conversely, take \(n=0\). Since \(\lambda^0=1\), validity of the recurrence gives \(\chi(\lambda)=0\). This completes the proof.

**Proposition D2-P6 (second-order interface with distinct rational roots).** Suppose the characteristic polynomial of

\[
a_{n+2}=c_1a_{n+1}+c_0a_n
\]

has two distinct rational roots \(r,s\). Then all rational solutions are exactly

\[
a_n=Ar^n+Bs^n,
\]

where \(A,B\in\mathbb Q\) are uniquely determined by the initial values.

**Proof**: Every \(Ar^n+Bs^n\) is a solution by D2-P5 and linearity. Given \(a_0,a_1\), the coefficients must satisfy

\[
A+B=a_0,\qquad rA+sB=a_1.
\]

Because \(r-s\ne0\), this two-variable linear system has the unique solution

\[
A=\frac{a_1-sa_0}{r-s},
\qquad
B=\frac{ra_0-a_1}{r-s}.
\]

The recurrence solution for given initial values is unique by D2-P2, so the displayed form already exhausts all solutions. This completes the proof.

**Classical example**: If

\[
a_{n+2}=3a_{n+1}-2a_n,\qquad a_0=2,\quad a_1=3,
\]

then \(\chi(t)=t^2-3t+2=(t-1)(t-2)\). Put \(a_n=A+B2^n\). The initial values give \(A+B=2\) and \(A+2B=3\), hence \(A=B=1\), and therefore

\[
\boxed{a_n=1+2^n}.
\]

**Failure conditions and omissions**: The second-order distinct-root formula does not directly apply to a repeated root. Nonrational roots, complex roots, variable coefficients, and nonhomogeneous terms lie outside this proposition. The general higher-order distinct-root formula requires prerequisites such as the Vandermonde determinant and is not developed here; later rounds may not treat it as already constructed.

#### 4.2 Formal Ordinary Generating Functions

Given a sequence \(a=(a_n)_{n\ge0}\), its **formal ordinary generating function** is written

\[
A(z)=\sum_{n\ge0}a_nz^n.
\]

In this interface it is only notation for the coefficient sequence, not an analytic function already endowed with convergence. Two formal series are equal exactly when all corresponding coefficients are equal. Addition and the Cauchy product are defined coefficientwise:

\[
[z^n](A+B)=a_n+b_n,
\qquad
[z^n](AB)=\sum_{k=0}^n a_kb_{n-k}.
\]

Every specified coefficient involves only finitely many arithmetic operations. Not every infinite sequence has a finite global encoding; an object actually constructed in this project must additionally come with a recurrence, an algorithm, or another explicit rule.

**Proposition D2-P7 (formal geometric series; cf. Wilf, *generatingfunctionology*).** For \(r\in\mathbb Q\), the formal identity

\[
\sum_{n\ge0}r^nz^n=\frac1{1-rz}
\]

holds, meaning only the coefficientwise identity

\[
(1-rz)\sum_{n\ge0}r^nz^n=1
\]

**Proof**: The constant term on the left is \(1\). For \(n\ge1\), the coefficient of \(z^n\) is \(r^n-r\cdot r^{n-1}=0\). Thus every coefficient of the product agrees with that of the formal series \(1\). This completes the proof. No real or complex value is assigned to \(z\), and no radius of convergence is discussed.

**Classical example**: Again take \(a_{n+2}=3a_{n+1}-2a_n\), \(a_0=2\), and \(a_1=3\), and put \(A(z)=\sum a_nz^n\). Multiplying the recurrence by \(z^{n+2}\) and summing over \(n\ge0\) gives

\[
A-a_0-a_1z-3z(A-a_0)+2z^2A=0,
\]

hence

\[
A(z)=\frac{2-3z}{1-3z+2z^2}
=\frac1{1-z}+\frac1{1-2z}
=\sum_{n\ge0}(1+2^n)z^n.
\]

The last equality follows from D2-P7 and coefficientwise addition, agreeing with D2-P6.

**Failure conditions**: A formal identity does not automatically permit substitution at a real or complex value, prove convergence, or directly supply an asymptotic estimate. Such conclusions require separately declared analytic tools and belong to a junction zone.

#### 4.3 Finite Differences and Newton's Forward Formula

For a sequence \(a=(a_n)_{n\ge0}\), define the shift and forward difference by

\[
(Ea)_n=a_{n+1},
\qquad
(\Delta a)_n=a_{n+1}-a_n.
\]

Thus \(E=I+\Delta\), where \(I\) is the identity map. Higher differences are defined recursively by \(\Delta^{k+1}=\Delta(\Delta^k)\).

**Proposition D2-P8 (finite telescoping; cf. Graham–Knuth–Patashnik 1994, §2.6).** For every \(N\ge0\),

\[
\sum_{n=0}^{N-1}(\Delta a)_n=a_N-a_0.
\]

**Proof**: For \(N=0\), both sides are zero. If the formula holds at \(N\), adding \((\Delta a)_N=a_{N+1}-a_N\) gives the formula at \(N+1\). Alternatively, the intermediate terms of the finite sum cancel in pairs. This completes the proof.

**Proposition D2-P9 (Newton's forward formula; standard finite-difference interface).** For every \(n\ge0\),

\[
a_n=\sum_{k=0}^n\binom nk(\Delta^ka)_0.
\]

**Proof**: By definition, \(a_n=(E^na)_0\). The maps \(I\) and \(\Delta\) commute, and \(E=I+\Delta\). The finite binomial theorem for commuting maps, proved by induction through Pascal's identity, gives

\[
E^n=(I+\Delta)^n=\sum_{k=0}^n\binom nk\Delta^k.
\]

Apply this to \(a\) and take the zeroth term. The proof uses only finite algebraic identities and never lets a step size tend to zero. This completes the proof.

**Classical example**: Let \(a_N=\sum_{j=0}^{N-1}(j+1)^2\). Exact identities give, for every \(N\ge0\),

\[
(\Delta a)_N=(N+1)^2,
\qquad
(\Delta^2a)_N=2N+3,
\qquad
(\Delta^3a)_N=2,
\qquad
(\Delta^4a)_N=0.
\]

Consequently all higher differences are identically zero, rather than merely having a zero initial entry in a finite difference table. Taking \(N=0\) in D2-P9 gives

\[
a_N=N+3\binom N2+2\binom N3
=\frac{N(N+1)(2N+1)}6.
\]

This is a purely finite-difference derivation of the sum-of-squares formula.

**Failure conditions**: \(\Delta\) is not a derivative, and \(E\) is not a limit of a continuous flow. Zero entries in the first few rows of a difference table do not prove that every higher difference vanishes. The universal assertion in this example comes from exact recurrences and Newton's formula, not from looking at a finite table.

#### 4.4 The Josephus Problem: Eliminate Every Second Person

**Frozen rule**: Arrange \(n\) people labeled \(1,2,\ldots,n\) in a circle. Start counting at 1, eliminate every person on whom the count two falls, and continue in the same direction until one person remains. Let \(J(n)\) be the survivor's original label. This is the one-based, step-two model in which person 2 is eliminated first; other starting counts or step sizes define different rules.

**Proposition D2-P10 (standard Josephus recurrence; cf. Graham–Knuth–Patashnik 1994, §1.3).** The frozen rule satisfies

\[
J(1)=1,
\qquad
J(2N)=2J(N)-1\quad(N\ge1),
\qquad
J(2N+1)=2J(N)+1\quad(N\ge1).
\]

**Proof**: For an even number \(2N\), the first pass eliminates \(2,4,\ldots,2N\), leaving \(1,3,\ldots,2N-1\), and the next count continues at the same relative position. The \(j\)-th remaining person has original label \(2j-1\), so the survivor is \(2J(N)-1\). For an odd number \(2N+1\), first eliminate \(2,4,\ldots,2N\) and then person 1, leaving \(3,5,\ldots,2N+1\). The \(j\)-th remaining person has original label \(2j+1\), so the survivor is \(2J(N)+1\). The rule directly gives \(J(1)=1\). This completes the proof.

**Proposition D2-P11 (closed form for step two).** If \(n\ge1\) is uniquely written as

\[
n=2^m+\ell,
\qquad m\ge0,
\qquad 0\le\ell<2^m,
\]

then

\[
\boxed{J(n)=2\ell+1}.
\]

**Proof**: Use strong induction on \(n\). For \(n=1\), \(m=\ell=0\), and the formula gives \(J(1)=1\).

If \(n=2N\), the induction hypothesis writes \(N=2^m+\ell\). Then \(n=2^{m+1}+2\ell\) and \(0\le2\ell<2^{m+1}\). Hence

\[
J(2N)=2J(N)-1=2(2\ell+1)-1=2(2\ell)+1,
\]

as required by the representation of \(n\).

If \(n=2N+1>1\), write \(n=2^m+\ell\). Since \(n\) is odd, \(\ell\) is odd, say \(\ell=2r+1\). Then

\[
N=2^{m-1}+r,
\qquad 0\le r<2^{m-1},
\]

and the induction hypothesis gives \(J(N)=2r+1=\ell\). Therefore

\[
J(2N+1)=2J(N)+1=2\ell+1.
\]

Strong induction completes the proof.

**Classical example**: Since \(10=8+2\), \(J(10)=5\); since \(16=16+0\), \(J(16)=1\). These are exact consequences of the closed form and recurrence, not visual readings of a circle diagram.

**Failure conditions**: Changing the step to \(k\ne2\), changing the first person eliminated, reversing the count, or altering several rules at once changes the recurrence. D2-P10 and D2-P11 may not be applied directly to those variants.

### 5. Basic Exercises

**Exercise R2-1.** On \(S=\{0,1,2\}\), define a partial map by \(f(0)=1\), \(f(1)=2\), with \(f(2)\) undefined. Write the maximal defined orbit segment from \(x_0=0\) and the extended orbit after adjoining an absorbing state \(\perp\).

**Exercise R2-2.** Convert \(a_{n+2}=a_{n+1}+a_n\), \(a_0=0\), \(a_1=1\) into a first-order transition on a second-order memory state, and compute \(s_3\).

**Exercise R2-3.** Over the rationals, let \(x_{n+1}=(x_n+1)/2\) and \(x_0=0\). Write the first four terms and prove by induction that \(x_n=1-2^{-n}\) for every \(n\ge0\). Do not use limits.

**Exercise R2-4.** Let \(\phi(x)=2x\), and conjugate the system of R2-3 to the coordinate \(y=\phi(x)\). Find \(g\), a closed form for \(y_n\), and \(y_3\). Explain why no real-analysis tool is needed.

**Exercise R2-5.** Solve

\[
a_{n+2}=5a_{n+1}-6a_n,
\qquad a_0=2,\quad a_1=5.
\]

**Exercise R2-6.** The characteristic polynomial of \(a_{n+2}=2a_{n+1}-a_n\), \(a_0=0\), \(a_1=1\) has the repeated root 1. Find the actual solution, then prove that it cannot be written as \(A1^n+B1^n\).

**Exercise R2-7.** Let \(a_0=0\) and \(a_{n+1}=2a_n+1\). Use a formal ordinary generating function to find \(A(z)\) and \(a_n\), without a convergence argument.

**Exercise R2-8.** Given \(a_0=0\) and \((\Delta a)_n=2n+1\), use only D2-P8 to find \(a_N\).

**Exercise R2-9.** Under the frozen Josephus rule of this chapter, compute \(J(13)\) and \(J(16)\). Also check \(J(13)\) independently by the closed form and by the recurrence D2-P10.

**Exercise R2-10.** Construct a total two-state system and a constant output function such that the output sequence is identically zero while the state sequence is never constant. Which incorrect inference does this example exclude?

**Exercise R2-11.** A program uses exact rational arithmetic to verify a formula for \(0\le n\le99\). Can this computation alone prove, respectively: (a) the formula on that finite range; (b) the formula for every natural number; (c) convergence of the orbit? State what additional work each stronger conclusion requires.

### 6. Solutions

**Solution R2-1.** The maximal defined orbit segment is

\[
(0,1,2),
\]

halting at state 2 because \(f(2)\) is undefined. The extended orbit is

\[
0,1,2,\perp,\perp,\ldots.
\]

The absorbing state is only a recording device; it does not give the original map an ordinary successor at 2.

**Solution R2-2.** Take \(s_n=(a_n,a_{n+1})\). Then

\[
T(u,v)=(v,u+v),
\qquad s_0=(0,1).
\]

The first six terms are \(0,1,1,2,3,5\), so

\[
s_3=(a_3,a_4)=(2,3).
\]

**Solution R2-3.** The first four terms are

\[
0,\qquad \frac12,\qquad \frac34,\qquad \frac78.
\]

At \(n=0\), \(1-2^0=0=x_0\). If \(x_n=1-2^{-n}\), then

\[
x_{n+1}=\frac{x_n+1}{2}
=\frac{2-2^{-n}}2
=1-2^{-(n+1)}.
\]

Induction completes the proof. Every step is an exact rational identity, and no statement involving \(n\to\infty\) is used.

**Solution R2-4.** Since \(\phi^{-1}(y)=y/2\),

\[
g(y)=\phi(f(y/2))=2\cdot\frac{y/2+1}{2}=\frac{y+2}{2}.
\]

Conjugacy gives \(y_n=2x_n=2-2^{1-n}\), hence

\[
y_3=2-\frac14=\frac74.
\]

Only bijections, substitution, and rational arithmetic are used; neither a limit nor completeness is required.

**Solution R2-5.** The characteristic polynomial is

\[
t^2-5t+6=(t-2)(t-3).
\]

Put \(a_n=A2^n+B3^n\). The initial values give

\[
A+B=2,
\qquad 2A+3B=5,
\]

so \(A=B=1\). By D2-P6, the unique solution is

\[
\boxed{a_n=2^n+3^n}.
\]

**Solution R2-6.** The initial values generate \(0,1,2,3,\ldots\). Test \(a_n=n\):

\[
2a_{n+1}-a_n=2(n+1)-n=n+2=a_{n+2},
\]

and both initial values agree, so uniqueness gives \(a_n=n\). On the other hand,

\[
A1^n+B1^n=A+B
\]

is constant in \(n\) and cannot equal the distinct values 0, 1, 2, and so on. Thus the second-order distinct-root form is insufficient at a repeated root. This is not a computational failure but a failure of the proposed form of solution.

**Solution R2-7.** Let \(A(z)=\sum_{n\ge0}a_nz^n\). From \(a_0=0\) and the recurrence,

\[
A=\sum_{n\ge0}a_{n+1}z^{n+1}
=2zA+z\sum_{n\ge0}z^n
=2zA+\frac{z}{1-z}.
\]

Therefore

\[
A(z)=\frac{z}{(1-z)(1-2z)}
=\frac1{1-2z}-\frac1{1-z}.
\]

Reading coefficients through D2-P7 gives

\[
\boxed{a_n=2^n-1}.
\]

The result can be checked directly against \(a_0=0\) and the recurrence; every equality used is a formal coefficient identity.

**Solution R2-8.** By D2-P8,

\[
a_N=a_0+\sum_{n=0}^{N-1}(2n+1).
\]

Since \(2n+1=(n+1)^2-n^2\), finite telescoping once more gives

\[
\boxed{a_N=N^2}.
\]

The same identity may be substituted into the finite sum as a check; neither integrals nor derivatives are used.

**Solution R2-9.** Since \(13=8+5\), the closed form gives

\[
J(13)=2\cdot5+1=11.
\]

For the recurrence check, \(J(13)=2J(6)+1\), while \(6=4+2\) gives \(J(6)=5\), hence \(J(13)=11\). Also \(16=16+0\), so

\[
J(16)=1.
\]

Both results apply only to this chapter's step-two rule.

**Solution R2-10.** Take \(S=\{0,1\}\), with

\[
f(0)=1,\qquad f(1)=0,
\]

and \(h(0)=h(1)=0\). Starting at \(x_0=0\), the states are \(0,1,0,1,\ldots\), whereas the outputs are \(0,0,0,\ldots\). Thus constant output implies neither constant state nor a fixed point.

**Solution R2-11.**  
(a) Yes, for the finite range. If the program checks all 100 terms exactly, term by term, without overflow, it supports an explicitly registered `FINITE_COMPUTED local` assertion.  
(b) No, not by itself. A general proof covering every \(n\), such as induction, a recurrence identity, or a conjugacy argument, is still required.  
(c) Still less so. Even after an exact formula has been proved for every term, convergence requires a definition of the limit and a corresponding argument. Within the default core, neither a finite trajectory nor the appearance of a formula justifies declaring convergence.

### 7. Chapter Boundary and the Round-3 Interface

This chapter has constructed modeling postulates, total and partial orbits, state conversion for higher-order recurrences, the state/output distinction, exact representations, terminology for repetition and periods, conjugacy, and four minimal canonical interfaces. It has not developed:

1. the component structure of finite functional graphs, algorithmic representations of tail length plus period, or the correctness and complexity of Floyd's and Brent's algorithms;
2. the complete repeated-root theory for general linear recurrences, extensions by nonrational roots, or matrix methods;
3. analytic substitution, radii of convergence, or asymptotic methods for generating functions;
4. a classification of Josephus problems with general step sizes;
5. convergence of real orbits, continuous-interval Sharkovskii theory, or the full Banach fixed-point theorem.

Round 3 moves to finite states and functional graphs. Proposition D2-P3 shows only how determinism extends one repetition into periodicity; it does not replace Round 3's existence results, algorithms, or correctness boundaries. Finite-instance recomputation appears in the [*Axioms and Definitions Verification Log*](../验证·Verification/公理与定义验证记录·Axioms%20and%20Definitions%20Verification%20Log.md), and all scope corrections remain governed by [*Construction Calibration and Corrections*](../施工校准与勘误·Construction%20Calibration%20and%20Corrections.md).

### 8. Revision History

- **5 December 2026, Round 2**: Created the bilingual *Axioms and Definitions* chapter. Added D2-A1–D2-A6, D2-P1–D2-P11, and eleven exercises with synchronized solutions. Established minimal canonical interfaces for linear recurrences, formal generating functions, finite differences, and the Josephus problem. No Round-3 algorithmic body text was developed in advance.
