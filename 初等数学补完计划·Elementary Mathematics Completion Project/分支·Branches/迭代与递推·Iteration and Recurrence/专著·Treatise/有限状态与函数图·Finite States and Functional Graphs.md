# 有限状态与函数图·Finite States and Functional Graphs

## 中文版

### 0. 文档状态与适用范围

本文件是 B2《迭代与递推·Iteration and Recurrence》专著的第 3 轮单元。研究对象是有限集合 \(S\) 上的总体确定性映射 \(f:S\to S\)，以及由初值 \(x_0\) 生成的轨道
\[
x_{n+1}=f(x_n),\qquad n\ge0.
\]
本章建立首次重复、尾长、最小周期、函数图分量、纯周期与双射之间的关系，并证明记录已访状态算法、Floyd 龟兔算法和 Brent 倍增算法的正确性。

函数图结构参照 Higgins 1988 第 41—42 页；Floyd 的教材归属入口为 Knuth《The Art of Computer Programming》第 2 卷，周期检测的原始算法参照 Brent 1980 §§1—3。完整版本、实际核读范围和 Floyd 1967 误引的排除见[《专著与原始文献》](../专著与原始文献·Monographs%20and%20Primary%20Sources.md) §§1.7—1.9。所有命题均在本文模型中重新证明，不把文献中的平均随机映射分析或 Pollard 因子分解结论并入本章。

本章只使用有限鸽巢、数学归纳、带余除法、有限有向图和精确的整数计数。复杂度采用明确的单位成本接口：一次 \(f\) 求值、一次状态相等判定和一个状态存储单元分别计价；若状态长度或计数器位数不可忽略，必须另作位复杂度分析。有限程序只核对有限实例，正确性定理不靠穷举代替。

### 1. 首次重复与正典参数

#### 1.1 有限轨道必然重复

**命题 D3-P1（有限状态最终周期与上界；第 1 轮 C1 的系统化，文献背景见 Brent 1980 §1）。**

**模型与假设**：\(S\) 恰有 \(m\ge1\) 个元素，\(f:S\to S\) 总体有定义，\(x_0\in S\)，且 \(x_{n+1}=f(x_n)\)。

**结论**：存在参数 \(\mu\ge0\)、\(\lambda\ge1\)，使得
\[
x_{n+\lambda}=x_n\qquad\text{对所有 }n\ge\mu,
\]
并且可以在首次重复处选取它们，使
\[
\mu+\lambda\le m.
\]
这里先证明存在性；最小周期、最小尾长及正典参数的唯一性由紧随其后的 D3-P2 同时建立，不把两个独立最小值未经论证拼成一对。

**证明**：考察 \(x_0,\ldots,x_m\)。这 \(m+1\) 项位于 \(m\) 元集合中，必有重复。取最小的 \(j\ge1\) 使 \(x_j\) 等于某个更早项；由于 \(x_0,\ldots,x_{j-1}\) 两两不同，这个较早下标 \(i\) 唯一，且 \(0\le i<j\le m\)。由[《公理与定义》](公理与定义·Axioms%20and%20Definitions.md) D2-P3，对所有 \(t\ge0\)，有 \(x_{i+t}=x_{j+t}\)。令 \(\mu=i\)、\(\lambda=j-i\)，便得到所述最终周期性，并且 \(\mu+\lambda=j\le m\)。证毕。

**不可推出项**：最终周期不表示从 \(x_0\) 起就是纯周期，也不表示所有起点的尾长和周期相同。有限性给出上界，不自动给出节省存储的算法；仅凭一次任意重复也还不能断言已经得到最小参数。

#### 1.2 第一次重复直接读出参数

对固定起点，定义首次重复时刻
\[
r=\min\{j\ge1:x_j\in\{x_0,\ldots,x_{j-1}\}\}.
\]
D3-P1 保证 \(r\) 存在且 \(r\le m\)。此时恰有一个 \(0\le i<r\) 使 \(x_r=x_i\)，因为 \(x_0,\ldots,x_{r-1}\) 两两不同。

**命题 D3-P2（首次重复识别与正典参数；标准定义，参照 Brent 1980 §1）。** 上述 \(r,i\) 给出
\[
\boxed{\mu=i,\qquad\lambda=r-i,\qquad\mu+\lambda=r\le m}.
\]
其中 \(\lambda\) 是所有允许的最终周期中的最小者，\(\mu\) 是以这个 \(\lambda\) 为最终周期时的最小起始下标。因此首次重复唯一确定了**正典参数**。最终环的状态集恰为
\[
C=\{x_i,x_{i+1},\ldots,x_{r-1}\},
\]
且 \(x_\mu=x_i\) 是该起点首次进入环的状态。

**证明**：令 \(L=r-i\)。由 D2-P3，\(x_i=x_r\) 给出从 \(i\) 起、以 \(L\) 为周期的轨道，所以 \(L\) 是一个允许的最终周期，且 \(x_i,\ldots,x_{r-1}\) 这 \(L\) 个状态两两不同并无限次重现。

先证 \(L\) 的全局最小性。任取 \(\ell\ge1\) 和 \(N\ge0\)，若 \(x_{n+\ell}=x_n\) 对所有 \(n\ge N\) 成立，则从 \(N\) 起至多出现 \(\ell\) 个不同状态。另一方面，利用从 \(i\) 起的 \(L\) 周期性，可把 \(x_i,\ldots,x_{r-1}\) 中每个状态都平移到不小于 \(N\) 的下标处，故从 \(N\) 起仍至少出现这 \(L\) 个不同状态。于是 \(L\le\ell\)，所以 \(\lambda=L\) 是最小最终周期。

再证尾长最小性。任取 \(N<i\)，若从 \(N\) 起也以 \(L\) 为周期，则对任意 \(N\le k<i\)，可先取充分大的 \(t\) 使 \(k+tL\ge i\)，再减去 \(L\) 的适当倍数，把指标化为唯一的 \(q\in\{i,\ldots,r-1\}\)。周期性给出 \(x_k=x_{k+tL}=x_q\)。但 \(k<r\)、\(q<r\)，而 \(x_0,\ldots,x_{r-1}\) 两两不同，故只能 \(k=q\)，与 \(k<i\le q\) 矛盾。因此不存在 \(N<i\) 的同类尾端，\(\mu=i\)。最小周期数值唯一，相应的最小尾端也唯一，故正典参数唯一。

最后，\(x_i=x_{i+L}\)，且 \(x_0,\ldots,x_{i-1}\) 不在 \(C\) 中，所以 \(x_i\) 是首次进入最终环的状态，\(C\) 正是所列的 \(L\) 个状态。证毕。

**方法陈述**：若可以保存已见完整状态及其首次下标，第一次再次遇到已见状态时，当前下标为 \(r\)，旧下标为 \(i\)，立即得到 \(\mu=i\)、\(\lambda=r-i\)。

**经典例题**：若轨道为
\[
0,1,2,3,4,5,3,4,5,\ldots,
\]
则 \(r=6\)、\(i=3\)，故 \(\mu=3\)、\(\lambda=3\)，而不是把 \(x_0\) 到首次进入环前的三个状态误计成周期的一部分。

**何时失效**：只保存输出值而不保存完整状态时，输出重复可能不是状态重复；浮点近似相等也不能代替精确状态相等。

#### 1.3 任意一次状态相等的判据

**命题 D3-P3（轨道相等判据；Floyd／Brent 正确性的共同引理）。** 对具有正典参数 \((\mu,\lambda)\) 的轨道和 \(0\le i<j\)，
\[
\boxed{x_i=x_j\quad\Longleftrightarrow\quad i\ge\mu\ \text{且}\ \lambda\mid(j-i)}.
\]

**证明**：若 \(i\ge\mu\) 且 \(\lambda\mid(j-i)\)，最终周期性直接给出 \(x_i=x_j\)。

反之，设 \(x_i=x_j\)。若 \(i<\mu\)，则 \(x_i\) 是进入最终环之前的尾部状态。由 \(\mu\) 的最小性和 D3-P2 的首次重复刻画，它不可能在以后再次出现：直到 \(x_{r-1}\) 的各项两两不同，之后的各项均在 \(C\) 中。因此 \(i\ge\mu\)。写
\[
i=\mu+a\lambda+u,\qquad j=\mu+b\lambda+v,
\]
其中 \(0\le u,v<\lambda\)。由周期性，\(x_i=x_{\mu+u}\)、\(x_j=x_{\mu+v}\)。这两个环上状态相等，而环上一个最小周期内的状态两两不同，故 \(u=v\)。于是 \(j-i=(b-a)\lambda\)，即 \(\lambda\mid(j-i)\)。证毕。

**推论**：对 \(t>0\)，
\[
x_t=x_{2t}\quad\Longleftrightarrow\quad t\ge\mu\ \text{且}\ \lambda\mid t.
\]
这正是 Floyd 相遇阶段能够终止、相遇步数必为最小周期倍数的理由。

### 2. 函数图与分量结构

#### 2.1 定义与循环状态

有限映射 \(f:S\to S\) 的**函数图**以 \(S\) 为顶点集，并对每个 \(x\in S\) 画唯一有向边 \(x\to f(x)\)。允许自环；每个顶点出度恰为 1，入度没有限制。忽略边的方向后所得的连通分量称为**弱连通分量**。

若存在 \(k\ge1\) 使 \(f^k(x)=x\)，称 \(x\) 为**循环状态**或**周期状态**。其最小这样的 \(k\) 是所在有向环的长度。所有循环状态的集合记为 \(\operatorname{Cyc}(f)\)。从任意 \(v\) 出发，唯一轨道最终到达其弱连通分量中的环。

#### 2.2 每个弱连通分量恰有一个环

**命题 D3-P4（环—入树分解；可靠正文入口为 Higgins 1988，pp. 41—42）。**

**模型与假设**：\(f:S\to S\) 是有限集合上的总体映射，\(G_f\) 是其函数图。

**结论**：

1. 每个弱连通分量恰含一个有向环，自环也计为长度 1 的环；
2. 从该分量任一状态出发的轨道都进入这个环；
3. 对非循环状态 \(v\)，定义深度
   \[
   d(v)=\min\{k\ge1:f^k(v)\in\operatorname{Cyc}(f)\},
   \]
   并令循环状态深度为 0，则 \(d(v)\) 等于从 \(v\) 出发的尾长，且 \(d(f(v))=d(v)-1\)；
4. 删除各有向环的边后，剩余部分是若干棵以环上状态为根、边方向指向根的入树。

**证明**：在一个弱连通分量中任取起点，由 D3-P1、D3-P2 得到一个有向环；环上任意两点由有向边相连，故整个环位于该分量。这证明存在性。

设两个不同环 \(C,D\) 位于同一弱连通分量。它们若有公共顶点，沿唯一出边会得到同一个环，故二者顶点集不交。取一条忽略方向的最简单路径
\[
c=p_0,p_1,\ldots,p_r=d,\qquad c\in C,\ d\in D,
\]
可要求其内部顶点不在 \(C\cup D\) 中。第一边不能是 \(p_0\to p_1\)，因为 \(p_0\) 的唯一后继仍在 \(C\)；故只能是 \(p_1\to p_0\)。同理，最后一边只能是 \(p_{r-1}\to p_r\)。沿路径从“向左”的方向变为“向右”的方向时，会出现一个内部顶点同时向左右两个不同邻点各有一条出边；若路径只有一边，则端点方向已经直接矛盾。二者均违反出度为 1。因此每个分量至多一个环。

从任一点出发的轨道不能离开其弱连通分量，又必进入某个环，故只能进入该分量的唯一环。深度定义中的最小值因此存在。对 \(d(v)=k\ge1\)，状态 \(f(v)\) 经 \(k-1\) 步首次到达环，故 \(d(f(v))=k-1\)；由 D3-P2，首次到环的步数正是尾长。删除环边后，每个非根顶点沿深度严格下降的唯一出边最终到达某个环根。若剩余图还含无向环，沿其边的方向只会产生一个有向环或一个具有两条出边的顶点：前者是被漏删的另一环，后者违反函数图定义。因此剩余部分是汇入各环根的入树。证毕。

**边界**：这里说的是**弱连通**分量，不是强连通分量；含非空尾部的分量并不强连通。一个函数图可以有许多互不相连的分量，因而也有许多环。

#### 2.3 纯周期、循环状态与双射

**命题 D3-P5（纯周期与全局可逆性的分界；标准有限函数事实，结构背景见 Higgins 1988）。**

**结论**：

1. 从 \(x_0\) 出发的轨道是纯周期，当且仅当 \(x_0\in\operatorname{Cyc}(f)\)，即其正典尾长 \(\mu=0\)；
2. \(f:S\to S\) 是双射，当且仅当 \(\operatorname{Cyc}(f)=S\)，即函数图是若干有向环的不交并。

**证明**：若 \(\mu=0\)，正典参数的最终周期性直接给出 \(x_\lambda=x_0\)，所以 \(x_0\) 是循环状态。反之，若 \(f^k(x_0)=x_0\)，则从 0 起以 \(k\) 为周期，故 \(\mu=0\)。

若 \(f\) 是双射，则有逆映射 \(f^{-1}\)。任一轨道的首次重复 \(x_i=x_j\)（\(i<j\)）经作用 \(i\) 次 \(f^{-1}\) 变为 \(x_0=x_{j-i}\)，所以每个起点都纯周期，\(\operatorname{Cyc}(f)=S\)。反之，若每个状态都是循环状态，则每个状态至少有一个沿其所在环的前驱，故 \(f\) 是满射；有限集合到自身的满射必为单射，因而为双射。此时不同环的顶点集不交，函数图恰为环的不交并。证毕。

**何时失效**：某一个起点纯周期不表示整个映射可逆。例如在有尾部的函数图中，环上起点纯周期，而尾部状态永不回到自身。


### 3. 三种周期检测算法

本节固定一个有限总体映射 \(f:S\to S\) 和起点 \(x_0\)，并沿用该起点的正典参数 \((\mu,\lambda)\)。伪代码中的相等判定都针对**完整状态**，不是针对输出标签。

#### 3.1 记录已访状态

**命题 D3-P6（已访状态表的正确性与成本）。** 下面的算法在有限轨道上必停，并返回 \((\mu,\lambda,x_\mu)\)。

```text
seen ← 空的“状态 → 首次下标”关联表
x ← x0
n ← 0
反复执行：
    若 x 已是 seen 的键：
        i ← seen[x]
        返回 (i, n - i, x)
    seen[x] ← n
    x ← f(x)
    n ← n + 1
```

**正确性证明**：算法依次访问 \(x_0,x_1,\ldots\)，并且只在当前状态首次出现时记录它。由 D3-P1，首次重复必在有限时刻 \(r\) 出现；由 D3-P2，此时旧下标为 \(i=\mu\)，当前下标为 \(r=\mu+\lambda\)，而当前状态就是 \(x_i=x_\mu\)。因此返回值为 \((\mu,\lambda,x_\mu)\)。证毕。

**成本**：它恰执行 \(\mu+\lambda\) 次 \(f\) 求值、\(\mu+\lambda+1\) 次关联表查询和 \(\mu+\lambda\) 次插入，并保存 \(\mu+\lambda\) 个不同状态，故状态存储为 \(\Theta(\mu+\lambda)\)。若另设精确关联表查询、插入均为单位操作，则时间也是 \(O(\mu+\lambda)\)；若改用有序平衡树，则为 \(O((\mu+\lambda)\log(\mu+\lambda))\) 次比较；散列表的期望时间必须另列散列假设，不能冒充无条件最坏情形界。

**方法陈述**：空间充足且状态可有效编码时，首次重复表最直接，还同时给出整个首次轨道前缀。

**经典例题**：统一例题从 0 出发时，算法在第 6 次访问中发现状态 3 已以旧下标 3 登记，故返回 \(\mu=3,\lambda=3\)，详见第 4.1 节。

**何时失效**：无限无重复轨道不会触发返回；部分映射到达无定义状态时须先明确停止规则；只记录输出标签可能提前误报；把浮点近似相等当作状态相等会改变问题本身。

#### 3.2 Floyd 的相遇阶段

**命题 D3-P7（龟兔相遇；教材归属入口见 Knuth 1997，基本形式亦见 Brent 1980 §1）。** 从 \(a=b=x_0\) 开始，每轮令慢指针走一步、快指针走两步：

```text
a ← x0；b ← x0；t ← 0
反复执行：
    a ← f(a)
    b ← f(f(b))
    t ← t + 1
    若 a = b，返回 t
```

第 \(t\) 轮比较的是 \(x_t\) 与 \(x_{2t}\)。首次返回时刻为
\[
\boxed{t_*=\min\{t\ge1:t\ge\mu,\ \lambda\mid t\}
=\lambda\left\lceil\frac{\max\{\mu,1\}}{\lambda}\right\rceil},
\]
并且 \(t_*\le\mu+\lambda\)。

**证明**：D3-P3 的推论逐项给出 \(x_t=x_{2t}\) 当且仅当 \(t\ge\mu\) 且 \(\lambda\mid t\)，所以返回值恰是上述最小正整数。若 \(\mu=0\)，则 \(t_*=\lambda\)；若 \(\mu>0\)，把 \(\mu\) 除以 \(\lambda\)，不小于 \(\mu\) 的最小正整数倍数至多再前进 \(\lambda\)，且不超过 \(\mu+\lambda\)。两种情形都给 \(t_*\le\mu+\lambda\)。证毕。

**方法陈述**：只用两个状态指针便能把相遇问题化成下标整除条件；相遇状态一般不是环入口，不能在此处直接返回尾长。

**经典例题**：统一例题从 0 出发时 \(\mu=\lambda=3\)，故 \(t_*=3\)，第 4.2 节列出每一步。

**何时失效**：没有有限重复保证时，“必相遇”没有依据；把相遇状态误当环入口会得到错误尾长；输出相等不能替代这里的状态相等。

#### 3.3 Floyd 的完整算法

**命题 D3-P8（Floyd 求正典参数；正确性为本文自证）。** 在相遇后复位一个指针，再测一次环长，即可返回 \((\mu,\lambda,x_\mu)\)：

```text
# 第一阶段：相遇
a ← x0；b ← x0；t ← 0
反复执行：
    a ← f(a)
    b ← f(f(b))
    t ← t + 1
    直到 a = b 时结束

# 第二阶段：求环入口和尾长
a ← x0；μ ← 0
while a ≠ b:
    a ← f(a)
    b ← f(b)
    μ ← μ + 1

# 第三阶段：求最小周期
c ← f(a)；λ ← 1
while c ≠ a:
    c ← f(c)
    λ ← λ + 1
返回 (μ, λ, a)
```

**正确性证明**：第一阶段结束时 \(b=x_{t_*}\)。第二阶段第 \(k\) 次比较的是
\[
x_k,\qquad x_{t_*+k},\qquad k\ge0.
\]
因为 \(\lambda\mid t_*\)，D3-P3 说明二者相等当且仅当 \(k\ge\mu\)，所以首次相等恰在 \(k=\mu\)，此时 \(a=b=x_\mu\)。第三阶段从 \(x_\mu\) 出发；环上连续 \(\lambda\) 个状态两两不同，而 \(x_{\mu+\lambda}=x_\mu\)，故首次返回原状态恰用 \(\lambda\) 步。证毕。

**求值次数与存储**：第一阶段用 \(3t_*\) 次 \(f\) 求值，第二阶段用 \(2\mu\) 次，第三阶段用 \(\lambda\) 次，总计
\[
\boxed{E_F=3t_*+2\mu+\lambda
\le5\mu+4\lambda\le5(\mu+\lambda)}.
\]
除输入映射的表示外，只保存固定数目的状态与计数器，故单位成本模型下时间为 \(O(\mu+\lambda)\)，辅助状态存储为 \(O(1)\)。

**方法陈述**：需要常数辅助存储时，用“倍速相遇—同速复位—环上计数”三步；每一步都有独立的数学任务。

**经典例题**：统一例题从 0 出发的求值总数为 \(3\cdot3+2\cdot3+3=18\)，完整轨迹见第 4.2 节。

**何时失效**：只找到相遇而不执行后两阶段，不能得到正典参数；若一次 \(f\) 求值、一次状态比较或一个计数器操作并非单位成本，须重新核算实际时间。

#### 3.4 Brent 的倍增块检测

**命题 D3-P9（倍增块检出最小周期；算法思想参照 Brent 1980 §§2—3，本文取倍增参数 2）。** 令
\[
M=\max\{\mu+1,\lambda\}.
\]
以下检测阶段必停，返回的 `ell` 恰为 \(\lambda\)，且返回时的块长 \(P_*\) 是不小于 \(M\) 的最小 2 的幂。

```text
P ← 1；ell ← 1
a ← x0；b ← f(x0)
while a ≠ b:
    if P = ell:
        a ← b
        P ← 2P
        ell ← 0
    b ← f(b)
    ell ← ell + 1
λ ← ell
```

**块不变量**：每次进入 `while` 的条件判断时，
\[
\boxed{a=x_{P-1},\qquad b=x_{P-1+\ell},\qquad1\le\ell\le P,}
\]
其中 \(P\) 为 2 的幂。初始化直接满足它。若未重置锚点，前进 \(b\) 并把 \(\ell\) 加 1 保持它；若 \(\ell=P\) 时未相等，则先把锚点移到 \(a=b=x_{2P-1}\)，再将 \(P\) 加倍、\(\ell\) 归零并前进一步，恰好得到新 \(P\) 下的同一不变量。

**正确性证明**：若 \(P<M\)，则或者 \(P-1<\mu\)，锚点仍在尾部，D3-P3 排除任何相等；或者 \(P<\lambda\)，本块检查的 \(1\le\ell\le P\) 不可能是 \(\lambda\) 的正倍数，也排除相等。因此检测不能在 \(P<M\) 时返回。

当 \(P\ge M\) 时，锚点下标 \(P-1\ge\mu\)，且本块会检查到 \(\ell=\lambda\le P\)，故必停。固定首次发生相等的块，由 D3-P3 有 \(\lambda\mid\ell\)。若 \(\ell=q\lambda\) 且 \(q\ge2\)，同一块更早的 \(\ell=\lambda\) 已经满足相等，算法不会继续到 \(q\lambda\)，矛盾。因此返回 \(\ell=\lambda\)。结合前一段，终止块恰为首个满足 \(P\ge M\) 的倍增块。证毕。

**检测阶段求值次数**：返回时 \(b=x_{P_*-1+\lambda}\)，而从 \(x_0\) 到该状态每步只移动一次快指针，故恰为
\[
P_*-1+\lambda
\]
次 \(f\) 求值。

**方法陈述**：不保存全轨道，而保存当前倍增块的锚点；块内逐一检查距离，未检出便把锚点推到块末并加倍块长。

**经典例题**：统一例题从 0 出发时 \(M=4\)，在 \(P_*=4,\ell=3\) 检出周期，详见第 4.3 节。

**何时失效**：把 `P = ell` 的重置放在相等判断之前而不重新核对不变量，容易错位；省略“同一块更早距离已检查”的论证，只能证明检出一个周期倍数，不能证明检出最小周期。

#### 3.5 Brent 的完整算法

**命题 D3-P10（Brent 求正典参数与线性成本；第二阶段为本文完整接口）。** 检出 \(\lambda\) 后，让一个指针先走 \(\lambda\) 步，再让两个指针同速前进，便可求出 \(\mu\)：

```text
P ← 1；ell ← 1
a ← x0；b ← f(x0)
while a ≠ b:
    if P = ell:
        a ← b
        P ← 2P
        ell ← 0
    b ← f(b)
    ell ← ell + 1
λ ← ell

a ← x0；b ← x0
重复 λ 次：b ← f(b)
μ ← 0
while a ≠ b:
    a ← f(a)
    b ← f(b)
    μ ← μ + 1
返回 (μ, λ, a)
```

**正确性证明**：D3-P9 已证明第一阶段返回最小周期。第二阶段第 \(k\) 次比较的是 \(x_k\) 与 \(x_{k+\lambda}\)。由 D3-P3，二者相等当且仅当 \(k\ge\mu\)，故首次相等恰在 \(k=\mu\)，返回的 \(a=x_\mu\)。证毕。

**求值次数与存储**：第二阶段用 \(\lambda+2\mu\) 次求值，故总计
\[
\boxed{E_B=P_*-1+2\lambda+2\mu}.
\]
因为 \(M\le P_*<2M\) 且 \(M\le\mu+1+\lambda\)，有
\[
E_B<2M-1+2\lambda+2\mu
\le4(\mu+\lambda)+1.
\]
所以单位成本模型下时间为 \(O(\mu+\lambda)\)，辅助状态存储为 \(O(1)\)。

**方法陈述**：先用倍增块得到最小周期，再利用“相差一个最小周期”的同速扫描得到尾长；两个阶段不能互换，因为第二阶段预先使用了 \(\lambda\)。

**经典例题**：统一例题从 0 出发时 \(P_*=4\)，故 \(E_B=4-1+2\cdot3+2\cdot3=15\)，见第 4.3 节。

**何时失效**：该界不表示 Brent 在每个输入上都比 Floyd 少求值；文献中针对特定随机映射的平均百分比也不能移植成所有输入的定理。位复杂度、状态比较成本和映射表示成本另计。

### 4. 统一例题：九状态函数图

以下例题贯穿结构定理与三种算法。令 \(S=\{0,\ldots,8\}\)，后继表为

```python
# 顶点 0,...,8 的后继表 / successor table for vertices 0,...,8
f = [1, 2, 3, 4, 5, 3, 2, 6, 8]
```

即
\[
0\to1\to2\to3\to4\to5\to3,\qquad
6\to2,\qquad7\to6,\qquad8\to8.
\]

#### 4.1 首次重复、函数图与已访状态表

从 0 出发的首次轨道段为

| 下标 \(n\) | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| 状态 \(x_n\) | 0 | 1 | 2 | 3 | 4 | 5 | 3 |
| 已访状态表的动作 | 登记 0 | 登记 1 | 登记 2 | 登记 3 | 登记 4 | 登记 5 | 查到旧下标 3 |

所以首次重复为 \(r=6,i=3\)，D3-P2 给出 \(\mu=3,\lambda=3\)。最终环是 \(3\to4\to5\to3\)。从 6 出发的轨道为 \(6,2,3,4,5,3,\ldots\)，故参数为 \((\mu,\lambda)=(2,3)\)；从 7 出发则为 \((3,3)\)。

全图的结构数据为

| 顶点 \(v\) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| \(f(v)\) | 1 | 2 | 3 | 4 | 5 | 3 | 2 | 6 | 8 |
| 深度 \(d(v)\) | 3 | 2 | 1 | 0 | 0 | 0 | 2 | 3 | 0 |

循环状态集为
\[
\operatorname{Cyc}(f)=\{3,4,5,8\},
\]
弱连通分量为
\[
\{0,1,2,3,4,5,6,7\},\qquad\{8\}.
\]
前者只有一个长度 3 的环，后者只有一个自环。删除环边 \(3\to4,4\to5,5\to3\) 与 \(8\to8\) 后，余下各部分均沿深度递减方向进入相应环根。

#### 4.2 Floyd 的逐步轨迹

相遇阶段为

| 轮次 \(t\) | 慢指针 \(x_t\) | 快指针 \(x_{2t}\) | 是否相等 |
|---:|---:|---:|---|
| 1 | \(x_1=1\) | \(x_2=2\) | 否 |
| 2 | \(x_2=2\) | \(x_4=4\) | 否 |
| 3 | \(x_3=3\) | \(x_6=3\) | 是 |

故 \(t_*=3\)。复位后比较 \(x_k\) 与 \(x_{3+k}\)：在 \(k=0,1,2\) 时分别为 \(0\ne3\)、\(1\ne4\)、\(2\ne5\)，在 \(k=3\) 时得到 \(x_3=x_6=3\)，所以 \(\mu=3\)。从状态 3 再沿 \(3\to4\to5\to3\) 计数，得到 \(\lambda=3\)。求值计数为
\[
E_F=3t_*+2\mu+\lambda=9+6+3=18.
\]

#### 4.3 Brent 的逐步轨迹

检测阶段为

| 块长 \(P\) | 锚点 \(a=x_{P-1}\) | 本块依次检查的 \(\ell\) | 快指针状态 | 结果 |
|---:|---|---|---|---|
| 1 | \(x_0=0\) | 1 | \(x_1=1\) | 不相等，重置 |
| 2 | \(x_1=1\) | 1，2 | \(x_2=2\)，\(x_3=3\) | 均不相等，重置 |
| 4 | \(x_3=3\) | 1，2，3 | \(x_4=4\)，\(x_5=5\)，\(x_6=3\) | \(\ell=3\) 时相等 |

因此 \(\lambda=3\)，检测阶段快指针由 \(x_0\) 移到 \(x_6\)，恰用 6 次求值。第二阶段先令 \(b=x_3=3\)，再比较 \(x_k\) 与 \(x_{k+3}\)；第 3 次推进后首次相等，得到 \(\mu=3\)。第二阶段用 \(3+2\cdot3=9\) 次求值，总计
\[
E_B=6+9=15.
\]

从 6 出发时，正典参数为 \(\mu=2,\lambda=3\)。Floyd 的首次相遇仍在 \(t_*=3\)，因为 \(t_*\) 必须同时满足 \(t\ge2\) 和 \(3\mid t\)；这再次说明相遇时刻不等于尾长，也不等于最小周期。

### 5. 成本口径与证据分层

三种算法的核心成本如下；表中的存储只计算法额外保存的状态，不计输入映射本身。

| 算法 | \(f\) 求值次数 | 辅助状态存储 | 其他必须说明的成本 |
|---|---|---|---|
| 已访状态表 | \(\mu+\lambda\) | \(\Theta(\mu+\lambda)\) | 关联表查询、插入及精确状态编码 |
| Floyd | \(3t_*+2\mu+\lambda\le5(\mu+\lambda)\) | \(O(1)\) | 状态比较和计数器操作 |
| Brent | \(P_*-1+2\lambda+2\mu=O(\mu+\lambda)\) | \(O(1)\) | 状态比较、倍增计数器和计数器位长 |

单位成本模型适合比较状态推进次数，不自动等于实际运行时间。若单个状态需要 \(L\) 位，或下标计数器需要 \(O(\log(\mu+\lambda))\) 位，存储和位操作必须另算。统一例题中 18 次与 15 次只是一个精确实例，不能由此推出普遍快慢。

本章的证据分层为：

1. **一般证明**：D3-P1—D3-P10 对所有满足假设的有限总体映射成立，不依赖程序；
2. **精确有限计算**：随附程序穷举明确的小状态空间并核对统一例题，只登记为 `FINITE_COMPUTED local`；
3. **未使用的证据**：本章没有用浮点轨迹代替状态相等，也没有把数值图、截断轨道或随机实验升级为全称定理。

### 6. 习题

**R3-1（首次重复）**：在统一例题中，从 7 出发列出首次重复前的轨道，求 \(r,i,\mu,\lambda\)。

**R3-2（函数图结构）**：求统一例题的循环状态、全部弱连通分量和九个顶点的深度，并逐点核对 \(d(f(v))=d(v)-1\) 对非循环状态成立。

**R3-3（局部纯周期不等于全局双射）**：在 \(S=\{0,1,2,3\}\) 上定义
\[
f(0)=0,\qquad f(1)=0,\qquad f(2)=3,\qquad f(3)=2.
\]
找出所有纯周期起点，并证明 \(f\) 不是双射。

**R3-4（已访状态表）**：对统一例题从 0 出发，写出算法每次返回前的查询结果，并解释为何返回的当前状态就是 \(x_\mu\)。

**R3-5（Floyd 手算）**：不调用一般公式，直接列出统一例题从 0 出发的 Floyd 相遇与复位比较，求 \(t_*,\mu,\lambda\)。

**R3-6（复位证明）**：只用 D3-P3 证明：若 \(t_*\) 是 Floyd 的相遇时刻，则使 \(x_k=x_{t_*+k}\) 首次成立的下标 \(k\) 恰满足 \(k=\mu\)。

**R3-7（Brent 手算）**：对统一例题从 0 出发，依次写出 \(P=1,2,4\) 三个块的锚点、所查距离和首次相等位置，并核对块不变量。

**R3-8（不同起点）**：对统一例题从 6 出发，分别用 Floyd 与 Brent 求 \((\mu,\lambda)\)，并给出各自的相遇时刻或终止块。

**R3-9（输出误报）**：令状态映射的后继表为 `f=[1,2,2]`，输出函数为
\[
h(0)=h(2)=0,\qquad h(1)=1.
\]
从状态 0 出发，比较状态轨道与输出轨道。说明为何对输出运行首次重复算法会误报参数。

**R3-10（无有限保证）**：在 \(\mathbb Z\) 上定义 \(f(x)=x+1\)。对任意 \(x_0\) 证明轨道永不重复，并说明本章三种算法为何都不能据此获得普遍终止保证。有限运行能否替代这个证明？

**R3-11（精确求值计数）**：核对统一例题从 0 出发时 Floyd 的 18 次和 Brent 的 15 次 \(f\) 求值。这个单例能否证明 Brent 总比 Floyd 快？

**R3-12（证据边界）**：某程序穷举了状态数不超过 5 的全部自映射，并发现它们都满足 D3-P1—D3-P10。应如何登记这条证据？它能否替代正文的一般证明？

### 7. 习题解答

**R3-1 解答**：轨道为
\[
7,6,2,3,4,5,3,\ldots.
\]
首次在 \(r=6\) 时重复，旧下标为 \(i=3\)，故 \(\mu=3,\lambda=3\)。尾部是 \(7,6,2\)，环是 \(3,4,5\)。

**R3-2 解答**：循环状态为 \(\{3,4,5,8\}\)；弱分量为 \(\{0,1,2,3,4,5,6,7\}\) 与 \(\{8\}\)；深度向量为
\[
(d(0),\ldots,d(8))=(3,2,1,0,0,0,2,3,0).
\]
对非循环顶点 \(0,1,2,6,7\)，分别有
\[
\begin{aligned}
d(f(0))&=d(1)=2=d(0)-1,\\
d(f(1))&=d(2)=1=d(1)-1,\\
d(f(2))&=d(3)=0=d(2)-1,\\
d(f(6))&=d(2)=1=d(6)-1,\\
d(f(7))&=d(6)=2=d(7)-1.
\end{aligned}
\]

**R3-3 解答**：状态 0 在自环上，状态 2、3 组成二环，所以从 0、2、3 出发均纯周期。状态 1 的轨道为 \(1,0,0,\ldots\)，尾长为 1，不是纯周期。又因 \(f(0)=f(1)=0\)，映射不是单射，故不是双射。这说明环上起点纯周期不能推出整个映射可逆。

**R3-4 解答**：第 0—5 次循环分别查到新状态并登记 \(0,1,2,3,4,5\) 的下标；每次登记后推进一次。第 6 次循环的当前状态为 \(x_6=3\)，查询发现 `seen[3]=3`，于是返回 \((3,6-3,3)\)。D3-P2 说明首次重复所查到的旧状态就是首次进入最终环的状态，故当前状态 \(x_6=x_3=x_\mu\)。

**R3-5 解答**：相遇比较依次为
\[
(1,2),\qquad(2,4),\qquad(3,3),
\]
所以 \(t_*=3\)。复位后比较
\[
(0,3),\qquad(1,4),\qquad(2,5),\qquad(3,3),
\]
首次相等在 \(\mu=3\)。从 3 出发经过 \(4,5\) 后首次回到 3，故 \(\lambda=3\)。

**R3-6 解答**：由 D3-P7，\(\lambda\mid t_*\)。对 \(k\ge0\)，下标满足 \(k<t_*+k\)，D3-P3 给出
\[
x_k=x_{t_*+k}
\quad\Longleftrightarrow\quad
k\ge\mu\ \text{且}\ \lambda\mid t_*.
\]
第二个条件已经成立，所以相等恰等价于 \(k\ge\mu\)，首次位置就是 \(k=\mu\)。

**R3-7 解答**：\(P=1\) 时锚点为 \(x_0=0\)，检查 \(\ell=1\)，比较 \(x_0\) 与 \(x_1\)；未相等后锚点移到 \(x_1\)。\(P=2\) 时锚点为 \(x_1=1\)，依次检查 \(\ell=1,2\)，比较 \(x_1\) 与 \(x_2,x_3\)；未相等后锚点移到 \(x_3\)。\(P=4\) 时锚点为 \(x_3=3\)，依次检查 \(\ell=1,2,3\)，比较 \(x_3\) 与 \(x_4,x_5,x_6\)，在 \(\ell=3\) 首次相等，故 \(\lambda=3\)。每块均有 \(a=x_{P-1}\)、\(b=x_{P-1+\ell}\)，且 \(1\le\ell\le P\)。

**R3-8 解答**：从 6 出发的轨道为 \(6,2,3,4,5,3,\ldots\)，故 \(\mu=2,\lambda=3\)。Floyd 比较 \(x_t\) 与 \(x_{2t}\)：在 \(t=1,2\) 时不等，在 \(t=3\) 时相等，所以 \(t_*=3\)；复位后第 2 次推进得到入口 \(x_2=3\)。Brent 的 \(M=\max\{3,3\}=3\)，故终止块为 \(P_*=4\)，并在该块 \(\ell=3\) 处检出周期；第二阶段比较 \(x_k\) 与 \(x_{k+3}\)，首次相等在 \(k=2\)。两法均返回 \((2,3,3)\)。

**R3-9 解答**：状态轨道为
\[
0,1,2,2,2,\ldots,
\]
所以真实参数为 \(\mu=2,\lambda=1\)。输出轨道为
\[
0,1,0,0,0,\ldots.
\]
若误把输出当完整状态，首次重复在时刻 2、旧下标 0，会误报 \(\mu=0,\lambda=2\)。时刻 0、2 的输出相等并不表示状态 0 与状态 2 相等；信息在输出映射中已经丢失。

**R3-10 解答**：由归纳法，\(x_n=x_0+n\)。若 \(x_i=x_j\)，则 \(x_0+i=x_0+j\)，故 \(i=j\)。因此不存在两个不同下标的重复状态，轨道也不是最终周期。已访状态表会无限登记，Floyd 和 Brent 的循环也没有停止理由。任意有限运行只能报告所检查前缀中没有重复，不能替代上述对全部 \(i,j\) 的一般证明。

**R3-11 解答**：Floyd 在 \(t_*=3\) 相遇，三个阶段分别用 \(3t_*=9\)、\(2\mu=6\)、\(\lambda=3\) 次，共 18 次。Brent 在 \(P_*=4,\lambda=3\) 时结束检测，检测阶段用 \(P_*-1+\lambda=6\) 次，第二阶段用 \(\lambda+2\mu=9\) 次，共 15 次。单例只核对公式，不能推出对所有轨道的快慢关系；还需固定输入分布和成本模型才能讨论平均结论。

**R3-12 解答**：应登记为 **`FINITE_COMPUTED local`**，并准确列出状态数范围、映射数、起点数、程序和实际运行结果。状态数不超过 5 的穷举只覆盖有限实例，不能覆盖任意有限集合，更不能替代 D3-P1—D3-P10 的一般证明。程序的正确性本身也需与待核定理解释分开。

### 8. 本章边界与下一轮接口

本章完成的是有限确定性总体映射的正典参数、函数图结构及三种精确周期检测算法。局部完成不表示 B2 整支获得 L1／L2／L3／L4，也不表示周期检测在任意无限状态、随机映射或近似数值状态上自动成立。

第 4 轮可在明确授权后使用本章的有限状态语言研究整数、模与精确递推，但须重新核定各定理的对象、出处和可计算范围。本章没有展开 Pollard 因子分解、随机启发式或平均性能定理；没有进入第 5 轮方法目录、第 6 轮实轨道与连续区间映射，也没有使用 Higgins 论文后半部分的变换半群或映射根理论。

### 9. 修订记录

- **2026-12-05，B2 第 3 轮，v0.1**：新建本章。建立首次重复与正典参数、轨道相等判据、函数图环—入树分解、纯周期与双射的关系；给出已访状态表、Floyd、Brent 的完整伪代码、正确性证明和单位成本分析；加入九状态统一例题及 12 道同步解答习题。证明组织上先由首次重复构造参数，再同时建立最小性与唯一性，避免独立最小值的配对漏洞。


## English Version

### 0. Document Status and Scope

This file is the Round-3 unit of the B2 treatise *Iteration and Recurrence*. Its objects are a total deterministic map \(f:S\to S\) on a finite set \(S\) and the orbit generated by an initial value \(x_0\),
\[
x_{n+1}=f(x_n),\qquad n\ge0.
\]
The chapter relates first repetition, tail length, least period, functional-graph components, pure periodicity, and bijectivity. It proves the correctness of a visited-state algorithm, Floyd's tortoise-and-hare algorithm, and Brent's doubling algorithm.

The functional-graph structure uses Higgins 1988, pp. 41–42, as a textual entry point. Knuth's *The Art of Computer Programming*, Volume 2, provides a textbook attribution entry for Floyd, while Brent 1980, §§1–3, is the original algorithmic reference for cycle detection. Full editions, actual reading ranges, and the rejection of the Floyd-1967 misattribution appear in [*Monographs and Primary Sources*](../专著与原始文献·Monographs%20and%20Primary%20Sources.md), §§1.7–1.9. Every proposition is proved anew in the present model; neither average-case random-map analysis nor Pollard factorization is imported into the chapter.

Only finite pigeonhole arguments, mathematical induction, division with remainder, finite directed graphs, and exact integer counts are used. Complexity uses an explicit unit-cost interface: one evaluation of \(f\), one state-equality test, and one state-storage cell are separately priced. If state length or counter width is non-negligible, bit complexity requires a separate analysis. A finite program checks only finite instances; it does not replace the correctness theorems.

### 1. First Repetition and Canonical Parameters

#### 1.1 A Finite Orbit Must Repeat

**Proposition D3-P1 (Eventual periodicity and a bound for finite states; a systematization of Round-1 C1, with background in Brent 1980, §1).**

**Model and hypotheses**: \(S\) has exactly \(m\ge1\) elements, \(f:S\to S\) is total, \(x_0\in S\), and \(x_{n+1}=f(x_n)\).

**Conclusion**: There are parameters \(\mu\ge0\) and \(\lambda\ge1\) such that
\[
x_{n+\lambda}=x_n\qquad\text{for all }n\ge\mu,
\]
and they can be chosen at the first repetition so that
\[
\mu+\lambda\le m.
\]
Only existence is proved here. D3-P2 immediately below establishes the least period, least tail length, and uniqueness of the canonical parameters together; it does not combine two independently minimized quantities without justification.

**Proof**: Consider \(x_0,\ldots,x_m\). These \(m+1\) terms lie in an \(m\)-element set, so a repetition occurs. Choose the least \(j\ge1\) for which \(x_j\) equals an earlier term. Since \(x_0,\ldots,x_{j-1}\) are pairwise distinct, the earlier index \(i\) is unique, and \(0\le i<j\le m\). By D2-P3 in [*Axioms and Definitions*](公理与定义·Axioms%20and%20Definitions.md), \(x_{i+t}=x_{j+t}\) for every \(t\ge0\). Setting \(\mu=i\) and \(\lambda=j-i\) gives the stated eventual periodicity, with \(\mu+\lambda=j\le m\). This completes the proof.

**What does not follow**: Eventual periodicity does not mean that the orbit is purely periodic from \(x_0\), nor that all initial states have the same tail length and period. Finiteness gives a bound but not automatically a storage-efficient algorithm. One arbitrary repetition alone does not certify least parameters.

#### 1.2 Reading the Parameters from the First Repetition

For a fixed initial state, define the first-repetition time by
\[
r=\min\{j\ge1:x_j\in\{x_0,\ldots,x_{j-1}\}\}.
\]
D3-P1 guarantees that \(r\) exists and \(r\le m\). There is exactly one \(0\le i<r\) such that \(x_r=x_i\), because \(x_0,\ldots,x_{r-1}\) are pairwise distinct.

**Proposition D3-P2 (First-repetition identification and canonical parameters; standard definitions, with reference to Brent 1980, §1).** The indices \(r,i\) above give
\[
\boxed{\mu=i,\qquad\lambda=r-i,\qquad\mu+\lambda=r\le m}.
\]
Here \(\lambda\) is least among all admissible eventual periods, and \(\mu\) is the least starting index from which this \(\lambda\) is an eventual period. Thus the first repetition uniquely determines the **canonical parameters**. The set of states on the eventual cycle is exactly
\[
C=\{x_i,x_{i+1},\ldots,x_{r-1}\},
\]
and \(x_\mu=x_i\) is the state at which this orbit first enters the cycle.

**Proof**: Put \(L=r-i\). By D2-P3, \(x_i=x_r\) makes the orbit \(L\)-periodic from \(i\), so \(L\) is an admissible eventual period. Moreover, \(x_i,\ldots,x_{r-1}\) are \(L\) pairwise-distinct states, each recurring infinitely often.

We first prove global minimality of \(L\). Take any \(\ell\ge1\) and \(N\ge0\) for which \(x_{n+\ell}=x_n\) for all \(n\ge N\). From \(N\) onward, at most \(\ell\) distinct states occur. On the other hand, \(L\)-periodicity from \(i\) lets us shift each of \(x_i,\ldots,x_{r-1}\) to an index at least \(N\), so at least these \(L\) distinct states still occur from \(N\) onward. Hence \(L\le\ell\), proving that \(\lambda=L\) is the least eventual period.

We next prove minimality of the tail. Suppose that the orbit is also \(L\)-periodic from some \(N<i\), with periodicity starting at \(N\). For any \(N\le k<i\), first choose a sufficiently large \(t\) with \(k+tL\ge i\), then subtract an appropriate multiple of \(L\) to obtain the unique \(q\in\{i,\ldots,r-1\}\). Periodicity gives \(x_k=x_{k+tL}=x_q\). But \(k<r\) and \(q<r\), while \(x_0,\ldots,x_{r-1}\) are pairwise distinct, forcing \(k=q\), contrary to \(k<i\le q\). Thus no such starting index \(N<i\) exists, and \(\mu=i\). The numerical least period is unique, as is its least corresponding tail endpoint, so the canonical pair is unique.

Finally, \(x_i=x_{i+L}\), and \(x_0,\ldots,x_{i-1}\) do not belong to \(C\). Therefore \(x_i\) is the first state on the eventual cycle, and \(C\) consists exactly of the \(L\) listed states. This completes the proof.

**Method statement**: If every complete state already seen, together with its first index, can be stored, then the first return to a seen state gives the current index \(r\) and old index \(i\), immediately yielding \(\mu=i\) and \(\lambda=r-i\).

**Worked example**: If the orbit is
\[
0,1,2,3,4,5,3,4,5,\ldots,
\]
then \(r=6\) and \(i=3\), so \(\mu=3\) and \(\lambda=3\). The three states from \(x_0\) before the first entry into the cycle must not be counted as part of the period.

**Where it fails**: Storing output values rather than complete states can turn an output repetition into a false state repetition. Approximate floating-point equality cannot replace exact state equality.

#### 1.3 A Criterion for Equality of Any Two Orbit Terms

**Proposition D3-P3 (Orbit-equality criterion; the common lemma for Floyd/Brent correctness).** For an orbit with canonical parameters \((\mu,\lambda)\) and \(0\le i<j\),
\[
\boxed{x_i=x_j\quad\Longleftrightarrow\quad i\ge\mu\ \text{and}\ \lambda\mid(j-i)}.
\]

**Proof**: If \(i\ge\mu\) and \(\lambda\mid(j-i)\), eventual periodicity directly gives \(x_i=x_j\).

Conversely, suppose \(x_i=x_j\). If \(i<\mu\), then \(x_i\) is a tail state before entry into the eventual cycle. By minimality of \(\mu\) and the first-repetition characterization D3-P2, it cannot occur again later: all terms through \(x_{r-1}\) are distinct, and all later terms lie in \(C\). Hence \(i\ge\mu\). Write
\[
i=\mu+a\lambda+u,\qquad j=\mu+b\lambda+v,
\]
where \(0\le u,v<\lambda\). Periodicity gives \(x_i=x_{\mu+u}\) and \(x_j=x_{\mu+v}\). These two cycle states are equal, whereas the states within one least period are pairwise distinct, so \(u=v\). Consequently, \(j-i=(b-a)\lambda\), namely \(\lambda\mid(j-i)\). This completes the proof.

**Corollary**: For \(t>0\),
\[
x_t=x_{2t}\quad\Longleftrightarrow\quad t\ge\mu\ \text{and}\ \lambda\mid t.
\]
This is exactly why Floyd's meeting phase terminates and why its meeting time must be a multiple of the least period.

### 2. Functional Graphs and Component Structure

#### 2.1 Definitions and Cyclic States

The **functional graph** of a finite map \(f:S\to S\) has vertex set \(S\) and the unique directed edge \(x\to f(x)\) for each \(x\in S\). Self-loops are allowed. Every vertex has outdegree exactly 1; its indegree is unrestricted. The connected components after ignoring edge directions are called **weakly connected components**.

A state \(x\) is **cyclic** or **periodic** if \(f^k(x)=x\) for some \(k\ge1\). The least such \(k\) is the length of its directed cycle. The set of all cyclic states is denoted by \(\operatorname{Cyc}(f)\). The unique orbit from any \(v\) eventually reaches the cycle in its weak component.

#### 2.2 Exactly One Cycle in Each Weak Component

**Proposition D3-P4 (Cycle–in-tree decomposition; Higgins 1988, pp. 41–42, is a reliable textual entry point).**

**Model and hypotheses**: \(f:S\to S\) is a total map on a finite set, and \(G_f\) is its functional graph.

**Conclusions**:

1. Every weakly connected component contains exactly one directed cycle, with a self-loop counted as a cycle of length 1;
2. The orbit from every state in that component enters this cycle;
3. For a noncyclic state \(v\), define its depth by
   \[
   d(v)=\min\{k\ge1:f^k(v)\in\operatorname{Cyc}(f)\},
   \]
   and assign depth 0 to cyclic states. Then \(d(v)\) equals the tail length from \(v\), and \(d(f(v))=d(v)-1\);
4. After deleting the edges of all directed cycles, what remains is a collection of in-trees rooted at cycle states, with edges directed toward their roots.

**Proof**: Starting at any vertex of a weak component, D3-P1 and D3-P2 produce a directed cycle. Any two states on it are linked by directed edges, so the entire cycle lies in that component. This proves existence.

Suppose two distinct cycles \(C,D\) lie in the same weak component. If they share a vertex, following the unique outgoing edges makes them the same cycle, so their vertex sets are disjoint. Take a simplest undirected path
\[
c=p_0,p_1,\ldots,p_r=d,\qquad c\in C,\ d\in D,
\]
whose internal vertices may be required to lie outside \(C\cup D\). Its first edge cannot be \(p_0\to p_1\), because the unique successor of \(p_0\) remains in \(C\); hence it must be \(p_1\to p_0\). Similarly, the last edge must be \(p_{r-1}\to p_r\). Where the edge directions along the path change from “left” to “right,” an internal vertex has one outgoing edge to each of two distinct neighbors. If the path has only one edge, the two endpoint conclusions already contradict each other. Both possibilities violate outdegree 1. Hence each component contains at most one cycle.

The orbit from any point cannot leave its weak component and must enter some cycle, so it enters the unique cycle of that component. The minimum in the definition of depth therefore exists. If \(d(v)=k\ge1\), then \(f(v)\) first reaches the cycle after \(k-1\) steps, so \(d(f(v))=k-1\). By D3-P2, the number of steps to first reach the cycle is exactly the tail length. After the cycle edges are deleted, every nonroot vertex follows its unique outgoing edge along strictly decreasing depth until it reaches a cycle root. If the remaining graph contained an undirected cycle, its edge orientations would yield either a directed cycle or a vertex with two outgoing edges. The former would be another cycle omitted from deletion; the latter violates the definition of a functional graph. Thus the remainder consists of in-trees feeding into the cycle roots. This completes the proof.

**Boundary**: These are **weakly connected** components, not strongly connected components. A component with a nonempty tail is not strongly connected. One functional graph may have many disconnected components and therefore many cycles.

#### 2.3 Pure Periodicity, Cyclic States, and Bijectivity

**Proposition D3-P5 (The distinction between pure periodicity and global invertibility; a standard finite-function fact, with structural background in Higgins 1988).**

**Conclusions**:

1. The orbit from \(x_0\) is purely periodic if and only if \(x_0\in\operatorname{Cyc}(f)\), equivalently its canonical tail length is \(\mu=0\);
2. \(f:S\to S\) is bijective if and only if \(\operatorname{Cyc}(f)=S\), that is, its functional graph is a disjoint union of directed cycles.

**Proof**: If \(\mu=0\), the eventual periodicity of the canonical parameters directly gives \(x_\lambda=x_0\), so \(x_0\) is cyclic. Conversely, if \(f^k(x_0)=x_0\), the orbit is \(k\)-periodic from 0, and therefore \(\mu=0\).

If \(f\) is bijective, it has an inverse \(f^{-1}\). Applying \(f^{-1}\) \(i\) times to any first repetition \(x_i=x_j\), where \(i<j\), gives \(x_0=x_{j-i}\). Thus every initial state is purely periodic and \(\operatorname{Cyc}(f)=S\). Conversely, if every state is cyclic, every state has at least one predecessor along its cycle, so \(f\) is surjective. A surjection from a finite set to itself is injective and hence bijective. Distinct cycles have disjoint vertex sets, so the graph is precisely a disjoint union of cycles. This completes the proof.

**Where it fails**: Pure periodicity from one initial state does not make the whole map invertible. In a functional graph with a tail, a cycle state is purely periodic, while a tail state never returns to itself.


### 3. Three Cycle-Detection Algorithms

Throughout this section, \(f:S\to S\) is a total map on a finite set and \(x_0\) is fixed. The canonical parameters of its orbit are \((\mu,\lambda)\). Every equality test in the pseudocode concerns a **complete state**, not an output label.

#### 3.1 Recording Visited States

**Proposition D3-P6 (Correctness and cost of the visited-state table).** On a finite orbit, the following algorithm terminates and returns \((\mu,\lambda,x_\mu)\).

```text
seen ← an empty associative table “state → first index”
x ← x0
n ← 0
Repeat:
    if x is already a key of seen:
        i ← seen[x]
        return (i, n - i, x)
    seen[x] ← n
    x ← f(x)
    n ← n + 1
```

**Proof of correctness**: The algorithm visits \(x_0,x_1,\ldots\) in order and records a current state only at its first occurrence. By D3-P1, the first repetition occurs at a finite time \(r\). By D3-P2, the old index is then \(i=\mu\), the current index is \(r=\mu+\lambda\), and the current state is \(x_i=x_\mu\). The returned tuple is therefore \((\mu,\lambda,x_\mu)\). This completes the proof.

**Cost**: It performs exactly \(\mu+\lambda\) evaluations of \(f\), \(\mu+\lambda+1\) associative-table lookups, and \(\mu+\lambda\) insertions, and stores \(\mu+\lambda\) distinct states. State storage is therefore \(\Theta(\mu+\lambda)\). If exact associative-table lookup and insertion are separately stipulated to be unit operations, the running time is also \(O(\mu+\lambda)\). With an ordered balanced tree, it takes \(O((\mu+\lambda)\log(\mu+\lambda))\) comparisons. Expected hash-table time requires explicit hashing hypotheses and is not an unconditional worst-case bound.

**Method statement**: When storage is plentiful and states have effective exact encodings, a first-repetition table is the most direct method and also returns the entire initial orbit prefix.

**Worked example**: Starting from 0 in the running example, the sixth revisit finds that state 3 was registered at old index 3, so the algorithm returns \(\mu=3,\lambda=3\); see §4.1.

**Where it fails**: An infinite orbit without repetition never triggers a return. A partial map needs an explicit stopping rule at an undefined state. Recording only output labels can cause premature false positives. Treating approximate floating-point equality as state equality changes the problem.

#### 3.2 Floyd's Meeting Phase

**Proposition D3-P7 (Tortoise-and-hare meeting; the textbook attribution entry is Knuth 1997, and the basic form also appears in Brent 1980, §1).** Start with \(a=b=x_0\). At each round, advance the slow pointer once and the fast pointer twice:

```text
a ← x0; b ← x0; t ← 0
Repeat:
    a ← f(a)
    b ← f(f(b))
    t ← t + 1
    if a = b, return t
```

Round \(t\) compares \(x_t\) with \(x_{2t}\). The first returned time is
\[
\boxed{t_*=\min\{t\ge1:t\ge\mu,\ \lambda\mid t\}
=\lambda\left\lceil\frac{\max\{\mu,1\}}{\lambda}\right\rceil},
\]
and \(t_*\le\mu+\lambda\).

**Proof**: The corollary to D3-P3 says term by term that \(x_t=x_{2t}\) if and only if \(t\ge\mu\) and \(\lambda\mid t\), so the returned value is precisely the least positive integer above. If \(\mu=0\), then \(t_*=\lambda\). If \(\mu>0\), divide \(\mu\) by \(\lambda\): the least positive multiple not smaller than \(\mu\) requires an advance of at most \(\lambda\) and is at most \(\mu+\lambda\). Both cases give \(t_*\le\mu+\lambda\). This completes the proof.

**Method statement**: Two state pointers turn the meeting problem into an index-divisibility condition. The meeting state need not be the cycle entrance, so the tail length cannot yet be returned.

**Worked example**: Starting from 0 in the running example, \(\mu=\lambda=3\), hence \(t_*=3\). Section 4.2 lists every step.

**Where it fails**: Without a finite-repetition guarantee, there is no basis for asserting a meeting. Mistaking the meeting state for the cycle entrance gives a wrong tail length. Equality of outputs is no substitute for equality of states.

#### 3.3 Floyd's Complete Algorithm

**Proposition D3-P8 (Floyd's recovery of the canonical parameters; correctness proved here).** After the meeting, reset one pointer and then measure the cycle once to return \((\mu,\lambda,x_\mu)\):

```text
# Phase 1: meeting
a ← x0; b ← x0; t ← 0
Repeat:
    a ← f(a)
    b ← f(f(b))
    t ← t + 1
    until a = b

# Phase 2: cycle entrance and tail length
a ← x0; μ ← 0
while a ≠ b:
    a ← f(a)
    b ← f(b)
    μ ← μ + 1

# Phase 3: least period
c ← f(a); λ ← 1
while c ≠ a:
    c ← f(c)
    λ ← λ + 1
return (μ, λ, a)
```

**Proof of correctness**: At the end of the first phase, \(b=x_{t_*}\). The \(k\)-th comparison in the second phase concerns
\[
x_k,\qquad x_{t_*+k},\qquad k\ge0.
\]
Since \(\lambda\mid t_*\), D3-P3 says that they are equal if and only if \(k\ge\mu\). The first equality therefore occurs exactly at \(k=\mu\), where \(a=b=x_\mu\). The third phase starts at \(x_\mu\). The \(\lambda\) consecutive states on the cycle are pairwise distinct, while \(x_{\mu+\lambda}=x_\mu\), so the first return to the initial state takes exactly \(\lambda\) steps. This completes the proof.

**Evaluation count and storage**: The three phases use \(3t_*\), \(2\mu\), and \(\lambda\) evaluations of \(f\), respectively, for a total of
\[
\boxed{E_F=3t_*+2\mu+\lambda
\le5\mu+4\lambda\le5(\mu+\lambda)}.
\]
Apart from the representation of the input map, only a fixed number of states and counters are stored. Thus, in the unit-cost model, time is \(O(\mu+\lambda)\) and auxiliary state storage is \(O(1)\).

**Method statement**: When constant auxiliary storage is required, use “two-speed meeting—same-speed reset—cycle counting.” Each step has a separate mathematical task.

**Worked example**: Starting from 0 in the running example, the total evaluation count is \(3\cdot3+2\cdot3+3=18\). The full trace appears in §4.2.

**Where it fails**: Finding only a meeting without the last two phases does not yield canonical parameters. If evaluating \(f\), comparing states, or updating a counter is not unit-cost, actual running time must be recalculated.

#### 3.4 Brent's Doubling-Block Detection

**Proposition D3-P9 (Detecting the least period by doubling blocks; the algorithmic idea follows Brent 1980, §§2–3, with doubling parameter 2 here).** Put
\[
M=\max\{\mu+1,\lambda\}.
\]
The following detection phase terminates, its returned `ell` is exactly \(\lambda\), and its terminal block length \(P_*\) is the least power of 2 not smaller than \(M\).

```text
P ← 1; ell ← 1
a ← x0; b ← f(x0)
while a ≠ b:
    if P = ell:
        a ← b
        P ← 2P
        ell ← 0
    b ← f(b)
    ell ← ell + 1
λ ← ell
```

**Block invariant**: At every evaluation of the `while` condition,
\[
\boxed{a=x_{P-1},\qquad b=x_{P-1+\ell},\qquad1\le\ell\le P,}
\]
where \(P\) is a power of 2. Initialization satisfies it directly. Advancing \(b\) and incrementing \(\ell\) without resetting the anchor preserves it. If equality fails when \(\ell=P\), first move the anchor to \(a=b=x_{2P-1}\), then double \(P\), reset \(\ell\) to zero, and advance once. This gives exactly the same invariant for the new \(P\).

**Proof of correctness**: If \(P<M\), then either \(P-1<\mu\), so the anchor remains on the tail and D3-P3 excludes equality, or \(P<\lambda\), so none of the checked distances \(1\le\ell\le P\) can be a positive multiple of \(\lambda\). Detection therefore cannot return while \(P<M\).

When \(P\ge M\), the anchor index satisfies \(P-1\ge\mu\), and the block checks as far as \(\ell=\lambda\le P\), so termination is certain. Fix the first block in which equality occurs. By D3-P3, \(\lambda\mid\ell\). If \(\ell=q\lambda\) with \(q\ge2\), equality already held at the earlier distance \(\ell=\lambda\) in the same block, and the algorithm could not have continued to \(q\lambda\). Hence the returned distance is \(\ell=\lambda\). Together with the preceding paragraph, the terminal block is exactly the first doubling block with \(P\ge M\). This completes the proof.

**Evaluations in the detection phase**: On return, \(b=x_{P_*-1+\lambda}\). Since each step from \(x_0\) to this state advances the fast pointer once, the phase uses exactly
\[
P_*-1+\lambda
\]
evaluations of \(f\).

**Method statement**: Rather than storing the entire orbit, store the anchor of the current doubling block. Check distances successively within the block; if detection fails, move the anchor to the end of the block and double the block length.

**Worked example**: Starting from 0 in the running example, \(M=4\), and the period is detected at \(P_*=4,\ell=3\); see §4.3.

**Where it fails**: Moving the `P = ell` reset ahead of the equality test without rechecking the invariant readily shifts indices. Omitting the argument that all smaller distances in the same block were checked proves only detection of a period multiple, not detection of the least period.

#### 3.5 Brent's Complete Algorithm

**Proposition D3-P10 (Brent's recovery of canonical parameters and linear cost; the second phase is the complete interface presented here).** After detecting \(\lambda\), advance one pointer by \(\lambda\) steps and then move both pointers at the same speed to recover \(\mu\):

```text
P ← 1; ell ← 1
a ← x0; b ← f(x0)
while a ≠ b:
    if P = ell:
        a ← b
        P ← 2P
        ell ← 0
    b ← f(b)
    ell ← ell + 1
λ ← ell

a ← x0; b ← x0
Repeat λ times: b ← f(b)
μ ← 0
while a ≠ b:
    a ← f(a)
    b ← f(b)
    μ ← μ + 1
return (μ, λ, a)
```

**Proof of correctness**: D3-P9 proves that the first phase returns the least period. The \(k\)-th comparison in the second phase concerns \(x_k\) and \(x_{k+\lambda}\). By D3-P3, they are equal if and only if \(k\ge\mu\), so the first equality occurs exactly at \(k=\mu\), and the returned state is \(a=x_\mu\). This completes the proof.

**Evaluation count and storage**: The second phase uses \(\lambda+2\mu\) evaluations, giving the total
\[
\boxed{E_B=P_*-1+2\lambda+2\mu}.
\]
Since \(M\le P_*<2M\) and \(M\le\mu+1+\lambda\),
\[
E_B<2M-1+2\lambda+2\mu
\le4(\mu+\lambda)+1.
\]
Thus, in the unit-cost model, time is \(O(\mu+\lambda)\) and auxiliary state storage is \(O(1)\).

**Method statement**: First use doubling blocks to obtain the least period, then use a same-speed scan separated by that period to obtain the tail length. The phases cannot be interchanged, because the second phase presupposes \(\lambda\).

**Worked example**: Starting from 0 in the running example, \(P_*=4\), so \(E_B=4-1+2\cdot3+2\cdot3=15\); see §4.3.

**Where it fails**: The bound does not say that Brent evaluates \(f\) fewer times than Floyd on every input. Average percentages for particular random maps in the literature are not theorems for every input. Bit complexity, state-comparison cost, and the cost of representing the map are separate.

### 4. Running Example: A Nine-State Functional Graph

This example links the structural theorems to all three algorithms. Let \(S=\{0,\ldots,8\}\), with successor table

```python
# 顶点 0,...,8 的后继表 / successor table for vertices 0,...,8
f = [1, 2, 3, 4, 5, 3, 2, 6, 8]
```

Thus
\[
0\to1\to2\to3\to4\to5\to3,\qquad
6\to2,\qquad7\to6,\qquad8\to8.
\]

#### 4.1 First Repetition, Functional Graph, and Visited-State Table

The initial orbit segment from 0 is

| Index \(n\) | 0 | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|---:|
| State \(x_n\) | 0 | 1 | 2 | 3 | 4 | 5 | 3 |
| Visited-table action | insert 0 | insert 1 | insert 2 | insert 3 | insert 4 | insert 5 | find old index 3 |

Thus the first repetition has \(r=6,i=3\), and D3-P2 gives \(\mu=3,\lambda=3\). The eventual cycle is \(3\to4\to5\to3\). From 6, the orbit is \(6,2,3,4,5,3,\ldots\), so its parameters are \((\mu,\lambda)=(2,3)\); from 7, they are \((3,3)\).

The structural data for the whole graph are

| Vertex \(v\) | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| \(f(v)\) | 1 | 2 | 3 | 4 | 5 | 3 | 2 | 6 | 8 |
| Depth \(d(v)\) | 3 | 2 | 1 | 0 | 0 | 0 | 2 | 3 | 0 |

The cyclic states are
\[
\operatorname{Cyc}(f)=\{3,4,5,8\},
\]
and the weakly connected components are
\[
\{0,1,2,3,4,5,6,7\},\qquad\{8\}.
\]
The first has only a 3-cycle, while the second has only a self-loop. After deleting the cycle edges \(3\to4,4\to5,5\to3\) and \(8\to8\), every remaining part follows strictly decreasing depth toward its cycle root.

#### 4.2 Step-by-Step Floyd Trace

The meeting phase is

| Round \(t\) | Slow pointer \(x_t\) | Fast pointer \(x_{2t}\) | Equal? |
|---:|---:|---:|---|
| 1 | \(x_1=1\) | \(x_2=2\) | No |
| 2 | \(x_2=2\) | \(x_4=4\) | No |
| 3 | \(x_3=3\) | \(x_6=3\) | Yes |

Hence \(t_*=3\). After resetting, compare \(x_k\) with \(x_{3+k}\). At \(k=0,1,2\), these are respectively \(0\ne3\), \(1\ne4\), and \(2\ne5\); at \(k=3\), \(x_3=x_6=3\), so \(\mu=3\). Counting around \(3\to4\to5\to3\) from state 3 gives \(\lambda=3\). The evaluation count is
\[
E_F=3t_*+2\mu+\lambda=9+6+3=18.
\]

#### 4.3 Step-by-Step Brent Trace

The detection phase is

| Block length \(P\) | Anchor \(a=x_{P-1}\) | Distances \(\ell\) checked in this block | Fast-pointer states | Outcome |
|---:|---|---|---|---|
| 1 | \(x_0=0\) | 1 | \(x_1=1\) | Unequal; reset |
| 2 | \(x_1=1\) | 1, 2 | \(x_2=2\), \(x_3=3\) | Both unequal; reset |
| 4 | \(x_3=3\) | 1, 2, 3 | \(x_4=4\), \(x_5=5\), \(x_6=3\) | Equal at \(\ell=3\) |

Therefore \(\lambda=3\). In the detection phase, the fast pointer moves from \(x_0\) to \(x_6\), using exactly 6 evaluations. The second phase first sets \(b=x_3=3\), then compares \(x_k\) with \(x_{k+3}\); the first equality occurs after 3 advances, giving \(\mu=3\). This phase uses \(3+2\cdot3=9\) evaluations, so the total is
\[
E_B=6+9=15.
\]

Starting from 6, the canonical parameters are \(\mu=2,\lambda=3\). Floyd's first meeting is still at \(t_*=3\), because \(t_*\) must satisfy both \(t\ge2\) and \(3\mid t\). This again shows that the meeting time equals neither the tail length nor the least period.

### 5. Cost Conventions and Evidence Levels

The principal costs of the three algorithms are as follows. Storage counts only extra states saved by the algorithm, not the input map itself.

| Algorithm | Evaluations of \(f\) | Auxiliary state storage | Other costs that must be stated |
|---|---|---|---|
| Visited-state table | \(\mu+\lambda\) | \(\Theta(\mu+\lambda)\) | Associative-table lookup and insertion, and exact state encoding |
| Floyd | \(3t_*+2\mu+\lambda\le5(\mu+\lambda)\) | \(O(1)\) | State comparisons and counter operations |
| Brent | \(P_*-1+2\lambda+2\mu=O(\mu+\lambda)\) | \(O(1)\) | State comparisons, doubling counters, and counter width |

The unit-cost model supports comparisons of state-advance counts but is not automatically actual running time. If one state needs \(L\) bits, or an index counter needs \(O(\log(\mu+\lambda))\) bits, storage and bit operations must be counted separately. The counts 18 and 15 in the running example form one exact instance and imply no universal speed ranking.

The evidence levels in this chapter are:

1. **General proofs**: D3-P1–D3-P10 hold for every finite total map satisfying the hypotheses, independently of any program;
2. **Exact finite computation**: The accompanying program enumerates explicit small state spaces and checks the running example. It is classified only as `FINITE_COMPUTED local`;
3. **Evidence not used**: No floating-point orbit replaces state equality, and no numerical diagram, truncated orbit, or random experiment is promoted to a universal theorem.


### 6. Exercises

**R3-1 (First repetition)**: In the running example, start from 7. List the orbit through its first repetition and find \(r,i,\mu,\lambda\).

**R3-2 (Functional-graph structure)**: Find the cyclic states, all weakly connected components, and the depths of all nine vertices in the running example. Check \(d(f(v))=d(v)-1\) point by point for every noncyclic state.

**R3-3 (Local pure periodicity does not imply global bijectivity)**: On \(S=\{0,1,2,3\}\), define
\[
f(0)=0,\qquad f(1)=0,\qquad f(2)=3,\qquad f(3)=2.
\]
Find every purely periodic initial state and prove that \(f\) is not bijective.

**R3-4 (Visited-state table)**: Run the algorithm from 0 in the running example. Write the lookup result at every iteration through the return, and explain why the current returned state is \(x_\mu\).

**R3-5 (Floyd by hand)**: Without invoking a general formula, directly list Floyd's meeting and reset comparisons from 0 in the running example, and find \(t_*,\mu,\lambda\).

**R3-6 (Proof of the reset phase)**: Using only D3-P3, prove that if \(t_*\) is Floyd's meeting time, then the first \(k\) for which \(x_k=x_{t_*+k}\) is exactly \(k=\mu\).

**R3-7 (Brent by hand)**: Starting from 0 in the running example, write the anchor, checked distances, and first equality for the blocks \(P=1,2,4\), and verify the block invariant.

**R3-8 (A different initial state)**: Starting from 6 in the running example, use Floyd and Brent separately to find \((\mu,\lambda)\), and give the meeting time or terminal block for each.

**R3-9 (False positive from outputs)**: Let the state map have successor table `f=[1,2,2]`, and define the output function by
\[
h(0)=h(2)=0,\qquad h(1)=1.
\]
Starting at state 0, compare the state orbit with the output orbit. Explain why running the first-repetition algorithm on outputs misreports the parameters.

**R3-10 (No finite guarantee)**: Define \(f(x)=x+1\) on \(\mathbb Z\). For every \(x_0\), prove that the orbit never repeats, and explain why none of the chapter's three algorithms thereby acquires a universal termination guarantee. Can a finite run replace this proof?

**R3-11 (Exact evaluation counts)**: Verify the 18 evaluations for Floyd and 15 for Brent from 0 in the running example. Can this single example prove that Brent is always faster than Floyd?

**R3-12 (Evidence boundary)**: A program enumerates every self-map on at most 5 states and finds that all of them satisfy D3-P1–D3-P10. How should this evidence be classified? Can it replace the general proofs in the text?

### 7. Solutions

**Solution R3-1**: The orbit is
\[
7,6,2,3,4,5,3,\ldots.
\]
The first repetition occurs at \(r=6\), with old index \(i=3\), so \(\mu=3,\lambda=3\). The tail is \(7,6,2\), and the cycle is \(3,4,5\).

**Solution R3-2**: The cyclic states are \(\{3,4,5,8\}\); the weak components are \(\{0,1,2,3,4,5,6,7\}\) and \(\{8\}\); the depth vector is
\[
(d(0),\ldots,d(8))=(3,2,1,0,0,0,2,3,0).
\]
For the noncyclic vertices \(0,1,2,6,7\), respectively,
\[
\begin{aligned}
d(f(0))&=d(1)=2=d(0)-1,\\
d(f(1))&=d(2)=1=d(1)-1,\\
d(f(2))&=d(3)=0=d(2)-1,\\
d(f(6))&=d(2)=1=d(6)-1,\\
d(f(7))&=d(6)=2=d(7)-1.
\end{aligned}
\]

**Solution R3-3**: State 0 lies on a self-loop, and states 2 and 3 form a 2-cycle, so the orbits from 0, 2, and 3 are purely periodic. The orbit from state 1 is \(1,0,0,\ldots\), with tail length 1, and is not purely periodic. Since \(f(0)=f(1)=0\), the map is not injective and hence not bijective. Thus pure periodicity from cycle states does not imply global invertibility.

**Solution R3-4**: Iterations 0 through 5 find new states and register the indices of \(0,1,2,3,4,5\), respectively, advancing once after each insertion. At iteration 6, the current state is \(x_6=3\), and the lookup finds `seen[3]=3`, so the algorithm returns \((3,6-3,3)\). D3-P2 says that the old state found at the first repetition is the first state on the eventual cycle, so the current state is \(x_6=x_3=x_\mu\).

**Solution R3-5**: The meeting comparisons are
\[
(1,2),\qquad(2,4),\qquad(3,3),
\]
so \(t_*=3\). After resetting, the comparisons are
\[
(0,3),\qquad(1,4),\qquad(2,5),\qquad(3,3),
\]
with the first equality at \(\mu=3\). Starting from 3, the first return to 3 occurs after passing through \(4,5\), so \(\lambda=3\).

**Solution R3-6**: By D3-P7, \(\lambda\mid t_*\). For \(k\ge0\), the indices satisfy \(k<t_*+k\), and D3-P3 gives
\[
x_k=x_{t_*+k}
\quad\Longleftrightarrow\quad
k\ge\mu\ \text{and}\ \lambda\mid t_*.
\]
The second condition already holds, so equality is equivalent to \(k\ge\mu\), and its first occurrence is exactly \(k=\mu\).

**Solution R3-7**: At \(P=1\), the anchor is \(x_0=0\); check \(\ell=1\), comparing \(x_0\) with \(x_1\). After inequality, move the anchor to \(x_1\). At \(P=2\), the anchor is \(x_1=1\); check \(\ell=1,2\), comparing \(x_1\) with \(x_2,x_3\). After inequality, move the anchor to \(x_3\). At \(P=4\), the anchor is \(x_3=3\); check \(\ell=1,2,3\), comparing \(x_3\) with \(x_4,x_5,x_6\). The first equality occurs at \(\ell=3\), so \(\lambda=3\). In every block, \(a=x_{P-1}\), \(b=x_{P-1+\ell}\), and \(1\le\ell\le P\).

**Solution R3-8**: The orbit from 6 is \(6,2,3,4,5,3,\ldots\), so \(\mu=2,\lambda=3\). Floyd compares \(x_t\) with \(x_{2t}\): they differ at \(t=1,2\) and agree at \(t=3\), so \(t_*=3\). After the reset, the second advance reaches the entrance \(x_2=3\). For Brent, \(M=\max\{3,3\}=3\), so the terminal block is \(P_*=4\), and the period is detected at \(\ell=3\) in that block. The second phase compares \(x_k\) with \(x_{k+3}\), with first equality at \(k=2\). Both algorithms return \((2,3,3)\).

**Solution R3-9**: The state orbit is
\[
0,1,2,2,2,\ldots,
\]
so its actual parameters are \(\mu=2,\lambda=1\). The output orbit is
\[
0,1,0,0,0,\ldots.
\]
If outputs are mistaken for complete states, the first repetition occurs at time 2 with old index 0, falsely reporting \(\mu=0,\lambda=2\). Equal outputs at times 0 and 2 do not imply that states 0 and 2 are equal; information has been lost under the output map.

**Solution R3-10**: Induction gives \(x_n=x_0+n\). If \(x_i=x_j\), then \(x_0+i=x_0+j\), so \(i=j\). Thus no two distinct indices have equal states, and the orbit is not eventually periodic. A visited-state table keeps inserting forever, and there is no reason for Floyd's or Brent's loops to stop. Any finite run reports only the absence of repetition in the inspected prefix; it cannot replace the general proof for all \(i,j\).

**Solution R3-11**: Floyd meets at \(t_*=3\). Its three phases use \(3t_*=9\), \(2\mu=6\), and \(\lambda=3\) evaluations, totaling 18. Brent ends detection at \(P_*=4,\lambda=3\); detection uses \(P_*-1+\lambda=6\) evaluations, and the second phase uses \(\lambda+2\mu=9\), totaling 15. This example only checks the formulas and implies no speed ranking on all orbits. An average-case claim additionally requires a fixed input distribution and cost model.

**Solution R3-12**: Classify it as **`FINITE_COMPUTED local`**, accurately listing the state-size range, numbers of maps and initial states, program, and actual run output. Exhaustion through 5 states covers only finitely many instances, not an arbitrary finite set, and cannot replace the general proofs D3-P1–D3-P10. The correctness of the checking program itself must also be kept separate from the interpretation of the theorem being checked.

### 8. Chapter Boundary and Interface with the Next Round

This chapter completes canonical parameters, functional-graph structure, and three exact cycle-detection algorithms for finite deterministic total maps. This local completion assigns no L1/L2/L3/L4 rating to B2 as a whole and does not make cycle detection automatically valid on arbitrary infinite state spaces, random maps, or approximate numerical states.

Round 4 may, after explicit authorization, use this chapter's finite-state language to study integers, residues, and exact recurrences, but the objects, sources, and computable scope of every theorem must be calibrated anew. This chapter has not developed Pollard factorization, randomized heuristics, or average-case performance theorems. It has entered neither the Round-5 method catalog nor the Round-6 topics of real orbits and continuous interval maps, and it has not used the transformation semigroups or roots of maps from the latter part of Higgins's paper.

### 9. Revision History

- **5 December 2026, B2 Round 3, v0.1**: Created this chapter. Established first repetition and canonical parameters, the orbit-equality criterion, the cycle–in-tree decomposition of functional graphs, and the relation between pure periodicity and bijectivity. Supplied complete pseudocode, correctness proofs, and unit-cost analyses for the visited-state table, Floyd, and Brent. Added the nine-state running example and 12 exercises with synchronized solutions. The proof structure first constructs parameters from the first repetition and then establishes minimality and uniqueness together, avoiding the pairing gap of independent minimizations.
