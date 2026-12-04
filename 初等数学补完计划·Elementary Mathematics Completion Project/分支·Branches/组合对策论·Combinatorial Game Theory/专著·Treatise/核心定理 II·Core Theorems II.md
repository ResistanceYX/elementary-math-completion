# 核心定理 II：Sprague–Grundy 定理与和博弈分解·Core Theorems II: The Sprague–Grundy Theorem and Decomposition of Sums

## 中文版

### 0. 适用范围与前提

本章属于 B1 第 4 轮。除第 6 节明确标出的反例外，所有定理都在**有限、终止、无偏、正规玩法**模型中陈述。第 2 轮已经定义析取和 \(G+H\) 与位置秩 \(\rho\)，第 3 轮已经证明 P／N 递归、零 Grundy 值判据，并在单个位置图上定义

\[
g(p)=\operatorname{mex}\{g(q):q\in O(p)\}.
\]

本章的新增任务只有一个核心：证明独立分量的 Grundy 值按二进制异或分解，再由此得到有限和、获胜行动与 Nim 堆等价。历史原典为 Sprague [P2] 与 Grundy [P3]；现代术语背景见 Albert–Nowakowski–Wolfe 2019 [T2]、Berlekamp–Conway–Guy 2001–2004 [T4] 和 Siegel 2013 [T6]。完整书目信息见[《专著与原始文献》](../专著与原始文献·Monographs%20and%20Primary%20Sources.md)。下文证明直接写出，不把原典书目当作证明的替代品，也不声称这里复刻了原始论文的措辞。

### 1. 从单图递归到析取和

#### 1.1 分量、和位置与异或

若 \(p,q\) 分别是两个无偏博弈的当前位置，则和位置记为 \((p,q)\) 或 \(p+q\)，其合法后继恰为

\[
O(p+q)=\{p'+q:p'\in O(p)\}\cup\{p+q':q'\in O(q)\}.
\]

每步只改变一个分量，另一个分量完全不动。这个结构性定义是和分解的全部作用对象；若行动会同时改变两个分量或消耗共享额度，就不能直接套用本章公式。

对非负整数 \(u,v\)，记 \(u\oplus v\) 为逐位二进制异或。异或满足交换律、结合律、消去律以及

\[
u\oplus0=u,
\qquad
u\oplus u=0.
\]

本章反复使用一个严格的大小判别：若 \(d\neq0\)，\(h\) 是 \(d\) 的最高 1 位，且 \(u\) 在 \(h\) 位为 1，则 \(u\oplus d<u\)。原因是高于 \(h\) 的位不变，第 \(h\) 位由 1 变 0，更低位不能逆转大小关系。

#### 1.2 mex 提供的两项信息

若 \(a=\operatorname{mex}(V)\)，则由定义立即得到：

1. \(a\notin V\)；
2. 对每个非负整数 \(a'<a\)，都有 \(a'\in V\)。

第二项尤为重要：它保证在 Grundy 值为 \(a\) 的位置中，每个更小的目标值 \(a'\) 都至少由一个合法后继实现。至于大于 \(a\) 的值是否出现，mex 不作限制。SG 证明正是把这两项信息分别用于“排除目标值”和“补足所有更小值”。

### 2. Sprague–Grundy 和分解定理

#### 2.1 定理 D4-A：两个分量的异或公式

**定理 D4-A（Sprague–Grundy 和分解；历史原典 [P2]、[P3]）。** 对任意有限、终止、无偏、正规玩法位置 \(p,q\)，有

\[
g(p+q)=g(p)\oplus g(q).
\]

**证明。** 对非负整数测度 \(\rho(p)+\rho(q)\) 作强归纳。由命题 D2-B，和位置仍有限终止；每次行动恰使一个分量的秩严格减小，故每个直接后继的秩和都严格更小。

若 \(p,q\) 都是终端位置，则 \(p+q\) 也是终端位置，三项 Grundy 值均为 0，公式成立。一般情形下，令

\[
a=g(p),
\qquad
b=g(q),
\]

并记两个分量的直接后继值集为

\[
V(p)=\{g(p'):p'\in O(p)\},
\qquad
V(q)=\{g(q'):q'\in O(q)\}.
\]

于是 \(a=\operatorname{mex}V(p)\)，\(b=\operatorname{mex}V(q)\)。对和位置的每个直接后继应用归纳假设，得到其后继 Grundy 值集合

\[
A=\{a'\oplus b:a'\in V(p)\}
\;\cup\;
\{a\oplus b':b'\in V(q)\}.
\]

只需证明 \(\operatorname{mex}(A)=a\oplus b\)。按 mex 的判据，分两步。

**第一步：\(a\oplus b\) 不属于 \(A\)。** 若某个 \(a'\in V(p)\) 满足

\[
a'\oplus b=a\oplus b,
\]

两侧异或 \(b\) 即得 \(a'=a\)，与 \(a\notin V(p)\) 矛盾。同理，若某个 \(b'\in V(q)\) 满足 \(a\oplus b'=a\oplus b\)，则 \(b'=b\)，与 \(b\notin V(q)\) 矛盾。因此目标值不在任何直接后继中出现。

**第二步：每个 \(c<a\oplus b\) 都属于 \(A\)。** 令

\[
d=a\oplus b\oplus c.
\]

由于 \(c\neq a\oplus b\)，有 \(d\neq0\)。取 \(d\) 的最高 1 位 \(h\)。这也是 \(c\) 与 \(a\oplus b\) 不同的最高位；因为 \(c<a\oplus b\)，在该位必是 \(c\) 为 0 而 \(a\oplus b\) 为 1。于是 \(a,b\) 中至少一个在第 \(h\) 位为 1。

不妨设 \(a\) 在第 \(h\) 位为 1，并令

\[
a'=a\oplus d.
\]

由最高位判别，\(a'<a\)。因为 \(a=\operatorname{mex}V(p)\)，所以 \(a'\in V(p)\)，即存在合法后继 \(p'\in O(p)\) 使 \(g(p')=a'\)。并且

\[
a'\oplus b
=a\oplus d\oplus b
=(a\oplus b)\oplus(a\oplus b\oplus c)
=c.
\]

故 \(c\) 由和位置的合法后继 \(p'+q\) 实现。若在第 \(h\) 位为 1 的是 \(b\)，则完全对称地选择 \(q'\in O(q)\)，使 \(a\oplus g(q')=c\)。因此所有小于 \(a\oplus b\) 的非负整数都在 \(A\) 中。

两步合起来给出 \(\operatorname{mex}(A)=a\oplus b\)，而左边正是 \(g(p+q)\)。归纳完成。证毕。

#### 2.2 证明中不可省略的两个方向

只证明“零异或位置不能一步留在零异或”并不足以证明完整的 Grundy 公式；那最多触及 P／N 分类的一半。完整 mex 等式还必须证明每个更小值都可由合法后继实现，否则目标值可能不是最小缺项。

同样，证明也没有假设后继值恰好是连续区间。它只用 mex 的两条一般性质以及异或最高位构造，因此适用于后继值存在空洞、重复或大于自身 Grundy 值的无偏位置图。

### 3. 有限和、P／N 判定与获胜行动

#### 3.1 推论 D4-B1：任意有限个分量

**推论 D4-B1。** 对有限个有限、终止、无偏、正规玩法分量 \(p_1,\ldots,p_k\)，有

\[
g(p_1+\cdots+p_k)=g(p_1)\oplus\cdots\oplus g(p_k).
\]

特别地，

\[
p_1+\cdots+p_k\in P
\quad\Longleftrightarrow\quad
g(p_1)\oplus\cdots\oplus g(p_k)=0,
\]

以及

\[
p_1+\cdots+p_k\in N
\quad\Longleftrightarrow\quad
g(p_1)\oplus\cdots\oplus g(p_k)\neq0.
\]

**证明。** 对 \(k\) 归纳，使用定理 D4-A 与异或结合律；零个分量的空和为终端，值为 0。P／N 等价再由命题 D3-C 得到。证毕。

#### 3.2 推论 D4-B2：进入 P 位的全部目标值与存在性

**推论 D4-B2。** 在和位置 \(p_1+\cdots+p_k\) 中，令

\[
a_i=g(p_i),
\qquad
x=a_1\oplus\cdots\oplus a_k.
\]

若在第 \(i\) 个分量行动到 \(q\)，并记 \(b=g(q)\)，则新位置的 Grundy 值为

\[
x'=x\oplus a_i\oplus b.
\]

因此该后继为 P 位当且仅当

\[
b=a_i\oplus x.
\]

若 \(x=0\)，不存在进入 P 位的直接后继。若 \(x\neq0\)，取 \(x\) 的最高 1 位 \(h\)，选择某个在第 \(h\) 位为 1 的 \(a_i\)，则

\[
b=a_i\oplus x<a_i,
\]

且第 \(i\) 个分量至少存在一个 Grundy 值为 \(b\) 的合法后继；行动到该后继即进入 P 位。

**证明。** 新值公式由推论 D4-B1、异或消去和结合律得到。零值与 P 位的对应仍由命题 D3-C 给出。

若 \(x=0\)，进入 P 位所需的目标是 \(b=a_i\)。但 \(a_i=\operatorname{mex}V(p_i)\) 不属于该分量的直接后继值集，所以不存在这样的合法后继。

若 \(x\neq0\)，最高位构造保证 \(b<a_i\)。由 mex 的第二项信息，所有小于 \(a_i\) 的非负整数都出现在 \(V(p_i)\) 中，故目标为 \(b\) 的合法后继确实存在。其新总值为 \(x\oplus a_i\oplus b=0\)。证毕。

这把“知道当前位置是 N 位”强化为一个可执行规则：先算各分量值和总异或，再寻找能给出指定目标值的分量后继。最高位构造只保证至少一个进入 P 位的行动，并不声称这样的行动唯一；其他分量甚至可能通过 Grundy 值大于原值的后继达到目标。因此，列举全部获胜行动时必须检查所有合法后继，不能把 \(b<a_i\) 误当成每个获胜行动的必要条件。

### 4. 与 Nim 堆的等价

#### 4.1 适用于和分解的博弈等价

对有限、终止、无偏、正规玩法博弈 \(G,H\)，定义

\[
G\sim H
\]

当且仅当对每个同模型中的博弈 \(X\)，正规玩法位置 \(G+X\) 与 \(H+X\) 具有相同的 P／N 类型。也就是说，把 \(G\) 换成 \(H\) 不会改变任意独立扩展的胜负。由定义可知 \(\sim\) 自反、对称、传递，因而是等价关系。

这里的等价只要求“在所有和中结果相同”，不要求位置图同构、秩相同、合法行动数相同或后续位置逐一相同。它也不是第六轮有偏博弈中的 Conway 数相等。

#### 4.2 定理 D4-C：Grundy 值完全分类和中等价

**定理 D4-C（Sprague–Grundy 等价形式；历史原典 [P2]、[P3]）。** 记 \(G_n\) 为单堆 \(n\) 枚石子的正规 Nim。则对每个有限、终止、无偏、正规玩法博弈 \(G\)，有

\[
G\sim G_{g(G)}.
\]

更一般地，

\[
G\sim H
\quad\Longleftrightarrow\quad
g(G)=g(H).
\]

**证明。** 若 \(g(G)=g(H)\)，则对任意 \(X\)，由定理 D4-A，

\[
g(G+X)=g(G)\oplus g(X)
=g(H)\oplus g(X)=g(H+X).
\]

命题 D3-C 说明两个和位置同为 P 位或同为 N 位，所以 \(G\sim H\)。

反之，设 \(G\sim H\)，记 \(a=g(G)\)、\(b=g(H)\)。取 \(X=G_a\)。命题 D3-D 给出 \(g(G_a)=a\)，于是

\[
g(G+X)=a\oplus a=0,
\qquad
g(H+X)=b\oplus a.
\]

第一式说明 \(G+X\) 是 P 位；由等价定义，\(H+X\) 也必须是 P 位，所以 \(b\oplus a=0\)，即 \(a=b\)。这证明了第二个等价。

最后，命题 D3-D 给出 \(g(G_{g(G)})=g(G)\)，把 \(H\) 取为 \(G_{g(G)}\) 即得第一式。证毕。

#### 4.3 等价不等于同构，零值不等于终端

绝对终端 \(G_0\) 与双堆 Nim 位置 \(G_1+G_1\) 的 Grundy 值都为 0，故定理 D4-C 给出

\[
G_0\sim G_1+G_1.
\]

但第 2 轮已经算得

\[
\rho(G_0)=0,
\qquad
\rho(G_1+G_1)=2.
\]

所以二者不同构。尤其 \(G_1+G_1\) 虽为 P 位，却仍有合法行动；零 Grundy 值表示当前行动者在对方最优应对下必败，不表示当前位置无子可走。

### 5. 经典例题

#### 5.1 多堆 Nim：回收 Bouton 定理

由命题 D3-D，单堆 \(G_n\) 的 Grundy 值为 \(n\)。把多堆 Nim \((a_1,\ldots,a_k)\) 看作 \(G_{a_1}+\cdots+G_{a_k}\)，推论 D4-B1 立即给出

\[
g(a_1,\ldots,a_k)=a_1\oplus\cdots\oplus a_k.
\]

于是 \(g=0\) 当且仅当 Nim 和为 0，这正是 Bouton 的 P／N 判据 [P1]；推论 D4-B2 的目标公式也与第三轮的最高位获胜行动完全一致。这里的逻辑方向是：第三轮独立证明 Bouton，第四轮再由更一般的 SG 定理回收它，而不是用 Bouton 循环证明 SG。

例如

\[
g(3,5,6)=3\oplus5\oplus6=0,
\]

故 \((3,5,6)\) 是 P 位；而

\[
g(3,5,2)=3\oplus5\oplus2=4.
\]

在第二堆中，目标值为 \(5\oplus4=1<5\)，所以把 5 改为 1，得到 \((3,1,2)\)，其 Grundy 值为 0。

镜像定理也成为一行推论：对任意同模型中的 \(G\)，

\[
g(G+G)=g(G)\oplus g(G)=0,
\]

故 \(G+G\) 是 P 位。这没有使第一轮的镜像证明失效；它展示的是同一结论在更一般理论中的新解释。

#### 5.2 多个取子分量

令 \(S_n\) 表示一堆 \(n\) 枚石子、每次可取 1 或 2 枚的取子博弈。第三轮已经证明

\[
g(S_n)=n\bmod3.
\]

对两个独立分量 \((S_4,S_7)\)，总值为

\[
g(S_4+S_7)=1\oplus1=0,
\]

故为 P 位。对 \((S_4,S_8)\)，总值为

\[
g(S_4+S_8)=1\oplus2=3,
\]

故为 N 位。在第二个分量中，目标值为 \(2\oplus3=1<2\)；合法行动 \(S_8\to S_7\) 的 Grundy 值恰为 1，因此留下 \((S_4,S_7)\)，进入 P 位。

#### 5.3 不同规则分量的混合和

析取和不要求各分量规则相同。考虑一个五枚石子的 Nim 堆与一个四枚石子的上述取子分量之和 \(G_5+S_4\)。其总值为

\[
g(G_5+S_4)=5\oplus1=4.
\]

总异或的最高 1 位是 4 位，Nim 分量的值 5 在该位为 1，目标值为

\[
5\oplus4=1<5.
\]

因此把 Nim 堆从 5 改为 1，留下 \(G_1+S_4\)，其值为

\[
1\oplus1=0.
\]

这个行动直接在 Nim 分量中取走 4 枚石子，取子分量完全不动。异或分解处理的正是这类异规则但相互独立的组合。

### 6. 失效分析矩阵

| 越界方式 | 直接反例或缺失条件 | 正确处置 |
|---|---|---|
| 把零 Grundy 值当成无合法行动 | 正规 \(G_1+G_1\) 的值为 0，却可行动到 \(G_0+G_1\) | 零值只判定 P 位；终端性须另查可选项集合 |
| 对 misère 和直接套零异或判据 | 两个单堆的局部值为 \(1\oplus1=0\)，但 misère \((1,1)\) 是 N 位 | 更换终端规则并另行分析，不沿用 D3-C 或 D4-B1 |
| 对共享额度的耦合分量套和公式 | 两个局部单堆各取值 1，但全局只允许行动一次；异或预测 0，实际当前行动者胜 | 把共享额度写入整体位置；该对象不是普通析取和 |
| 对严格有偏博弈套共同 mex 递归 | Left 与 Right 的合法可选项不同，没有本章使用的共同 \(O(p)\) | 第六轮改用有偏结果类与 Conway 框架 |
| 对自环位置图套同一递归 | 单位置自环要求 \(g=\operatorname{mex}\{g\}\)，没有任何非负整数解 | 进入 loopy 博弈理论，不使用有限秩归纳 |
| 把和中等价写成图同构 | \(G_0\sim G_1+G_1\)，但二者秩分别为 0、2 | 分别记录结果等价与结构同构 |
| 用有限穷举替代 SG 一般证明 | 有限程序只能覆盖被枚举的位置与分量 | 一般结论由 D4-A 的秩和归纳证明，程序只作独立复核 |

自环一行的代数理由可以直接验证：若 \(g=0\)，则 \(\operatorname{mex}\{0\}=1\neq0\)；若 \(g=n>0\)，则 \(\operatorname{mex}\{n\}=0\neq n\)。所以问题不是“程序尚未找到值”，而是该递归方程在 \(\mathbb N_0\) 中根本无解。

### 7. 习题

**习题 D4-1。** 用本轮和分解公式计算正规 Nim 位置 \((3,5,6)\)、\((3,5,2)\)、\((2,2,2)\) 的 Grundy 值与 P／N 类型；对每个 N 位给出一个进入 P 位的行动。

**习题 D4-2。** 对每次可取 1 或 2 枚的独立取子分量，判定 \((S_4,S_7)\)、\((S_4,S_8)\) 与 \((S_4,S_8,S_{11})\) 的类型；对 N 位找出所有能进入 P 位的直接行动，并说明理由。

**习题 D4-3。** 判定混合和 \(G_5+S_4\) 与 \(G_2+S_2\) 的类型。若处于 N 位，构造一个获胜行动并验证新总值为 0。

**习题 D4-4。** 不枚举任何具体游戏，证明：若 \(g(p)=a\)，则每个非负整数 \(c<a\) 都是某个直接后继的 Grundy 值，而 \(a\) 本身不是任何直接后继的 Grundy 值。进一步说明这一事实在推论 D4-B2 的哪一步保证了获胜行动存在。

**习题 D4-5。** 回答两个边界问题：  
（a）为什么 \(G_0\sim G_1+G_1\) 不意味着 \(G_0\cong G_1+G_1\)？  
（b）misère \((1,1)\) 与“两个局部单堆但全局只能行动一次”的例子是否反驳定理 D4-A？分别指出被破坏的假设。

### 8. 习题解答

**解 D4-1。** 三个位置的计算分别为

\[
3\oplus5\oplus6=0,
\qquad
3\oplus5\oplus2=4,
\qquad
2\oplus2\oplus2=2.
\]

所以 \((3,5,6)\) 是 P 位，其余两个是 N 位。对 \((3,5,2)\)，把第二堆从 5 改为 \(5\oplus4=1\)，得到 \((3,1,2)\)，其异或为 0。对 \((2,2,2)\)，把任意一堆从 2 改为 \(2\oplus2=0\)，得到两个值为 2 的非空分量，总异或为 \(2\oplus2=0\)。

**解 D4-2。** 三个初始总值依次为

\[
1\oplus1=0,
\qquad
1\oplus2=3,
\qquad
1\oplus2\oplus2=1.
\]

故 \((S_4,S_7)\) 为 P 位，其余两个为 N 位。

在 \((S_4,S_8)\) 中，总异或为 3。第一个分量的目标值是 \(1\oplus3=2>1\)，最高位构造不由它提供存在性保证；但其实际合法后继为 \(S_3,S_2\)，值分别为 0、2，所以 \(S_4\to S_2\) 仍能进入 P 位。第二个分量的目标值是 \(2\oplus3=1<2\)，其合法后继为 \(S_7,S_6\)，值分别为 1、0，所以 \(S_8\to S_7\) 也进入 P 位。故共有两个获胜行动：\(S_4\to S_2\) 与 \(S_8\to S_7\)。

在 \((S_4,S_8,S_{11})\) 中，总异或为 1。第一个分量的目标值是 \(1\oplus1=0<1\)，且合法后继 \(S_3,S_2\) 的值分别为 0、2，故 \(S_4\to S_3\) 进入 P 位。第二、第三个分量的原值均为 2，目标值都是 \(2\oplus1=3>2\)；它们的合法后继值仅为 1、0，不能给出目标 3。因此三个位置合计只有一个进入 P 位的直接行动，即把第一个分量从 4 改为 3。

**解 D4-3。** 对 \(G_5+S_4\)，总值为 \(5\oplus1=4\)，故为 N 位。Nim 分量的目标值是 \(5\oplus4=1<5\)，所以行动为 \(G_5\to G_1\)。新位置 \(G_1+S_4\) 的总值为 \(1\oplus1=0\)，确为 P 位。对 \(G_2+S_2\)，有 \(g(S_2)=2\)，故总值为 \(2\oplus2=0\)，初始位置已经是 P 位，不存在进入 P 位的直接行动。

**解 D4-4。** 令 \(V=\{g(q):q\in O(p)\}\)。因为 \(a=\operatorname{mex}(V)\)，由最小排除值定义，\(a\notin V\)，且每个 \(c<a\) 都属于 \(V\)。按 \(V\) 的定义，这意味着每个这样的 \(c\) 都由至少一个直接后继实现，而 \(a\) 不由任何直接后继实现。

在推论 D4-B2 中，非零总异或构造出目标 \(b=a_i\oplus x<a_i\)。上述事实保证第 \(i\) 个分量确有 Grundy 值为 \(b\) 的合法后继，因此获胜行动不是只停留在数值等式上的愿望，而是实际存在的合法行动。

**解 D4-5。**  
（a）和中等价只要求二者在任意相同外加分量下产生相同 P／N 结果。图同构则要求全部位置及行动结构一一对应。这里 \(\rho(G_0)=0\) 而 \(\rho(G_1+G_1)=2\)，秩这一同构不变量已经排除同构。  
（b）都不反驳。misère \((1,1)\) 替换了正规玩法，使命题 D3-C 的零值解释失效；共享额度例子破坏了析取和所要求的分量独立性，连定理 D4-A 的作用对象都不是。两个例子说明的是假设边界，不是适用范围内的反例。

### 9. 本轮闭合与后续接口

第四轮现已证明二分量及有限多分量的 SG 异或分解、P／N 判据、获胜目标值的存在性，以及 \(G\sim H\iff g(G)=g(H)\)。Bouton Nim 与镜像策略被回收为推论，但各自原有证明仍保留为独立教学路径。

本轮没有解决 misère Nim 的一般分类，没有处理有偏博弈或 Conway 数，也没有把有限验算升级为全称证明。第五轮将转入配对、策略窃取、权重／势函数等方法及其失效矩阵。有限实例和异规则和的独立复算见[《核心定理 II 验证记录》](../验证·Verification/核心定理%20II%20验证记录·Core%20Theorems%20II%20Verification%20Log.md)。

# English Version

## 0. Scope and Prerequisites

This chapter belongs to Round 4 of B1. Except for the counterexamples explicitly marked in Section 6, every theorem is stated for the **finite, terminating, impartial, normal-play** model. Round 2 defined disjunctive sums \(G+H\) and position rank \(\rho\). Round 3 proved the P/N recursions and the zero Grundy value criterion, and defined on a single position graph

\[
g(p)=\operatorname{mex}\{g(q):q\in O(p)\}.
\]

The sole new core task is to prove that the Grundy values of independent components decompose by binary XOR, and then to obtain finite sums, winning moves, and equivalence to Nim heaps. The primary historical sources are Sprague [P2] and Grundy [P3]; modern terminological background appears in Albert–Nowakowski–Wolfe 2019 [T2], Berlekamp–Conway–Guy 2001–2004 [T4], and Siegel 2013 [T6]. Full bibliographic details appear in [*Monographs and Primary Sources*](../专著与原始文献·Monographs%20and%20Primary%20Sources.md). The proofs below are written out directly. A primary-source citation is not treated as a substitute for proof, and no claim is made that the wording of an original paper is reproduced here.

## 1. From Single-Graph Recursion to Disjunctive Sums

### 1.1 Components, Sum Positions, and XOR

If \(p,q\) are the current positions of two impartial games, write their sum position as \((p,q)\) or \(p+q\). Its legal successors are exactly

\[
O(p+q)=\{p'+q:p'\in O(p)\}\cup\{p+q':q'\in O(q)\}.
\]

Each move changes exactly one component and leaves the other completely unchanged. This structural definition is the entire object to which sum decomposition applies. If a move changes both components or spends a shared allowance, the formula of this chapter cannot be applied directly.

For nonnegative integers \(u,v\), let \(u\oplus v\) denote bitwise binary XOR. XOR is commutative and associative, obeys cancellation, and satisfies

\[
u\oplus0=u,
\qquad
u\oplus u=0.
\]

The following strict comparison will be used repeatedly: if \(d\neq0\), \(h\) is the highest 1-bit of \(d\), and \(u\) has bit 1 at \(h\), then \(u\oplus d<u\). Every bit above \(h\) remains unchanged, the bit at \(h\) changes from 1 to 0, and lower bits cannot reverse the inequality.

### 1.2 Two Pieces of Information Supplied by mex

If \(a=\operatorname{mex}(V)\), the definition immediately gives:

1. \(a\notin V\);
2. For every nonnegative integer \(a'<a\), \(a'\in V\).

The second item is especially important: in a position of Grundy value \(a\), every smaller target value \(a'\) is realized by at least one legal successor. Mex places no restriction on the appearance of values greater than \(a\). The SG proof uses these two items separately to exclude the target value and to supply every smaller value.

## 2. The Sprague–Grundy Sum-Decomposition Theorem

### 2.1 Theorem D4-A: The XOR Formula for Two Components

**Theorem D4-A (Sprague–Grundy sum decomposition; primary historical sources [P2], [P3]).** For every pair of finite, terminating, impartial, normal-play positions \(p,q\),

\[
g(p+q)=g(p)\oplus g(q).
\]

**Proof.** Use strong induction on the nonnegative integer measure \(\rho(p)+\rho(q)\). By Proposition D2-B, the sum position is again finite and terminating. Each move strictly reduces the rank of exactly one component, so every immediate successor has strictly smaller rank sum.

If \(p,q\) are both terminal, then \(p+q\) is also terminal. All three Grundy values are 0, and the formula holds. In the general case, set

\[
a=g(p),
\qquad
b=g(q),
\]

and write the sets of immediate-successor values in the two components as

\[
V(p)=\{g(p'):p'\in O(p)\},
\qquad
V(q)=\{g(q'):q'\in O(q)\}.
\]

Thus \(a=\operatorname{mex}V(p)\) and \(b=\operatorname{mex}V(q)\). Applying the induction hypothesis to every immediate successor of the sum gives its set of successor Grundy values:

\[
A=\{a'\oplus b:a'\in V(p)\}
\;\cup\;
\{a\oplus b':b'\in V(q)\}.
\]

It suffices to prove \(\operatorname{mex}(A)=a\oplus b\). The criterion for mex gives two steps.

**Step 1: \(a\oplus b\) does not belong to \(A\).** If some \(a'\in V(p)\) satisfied

\[
a'\oplus b=a\oplus b,
\]

XORing both sides with \(b\) would give \(a'=a\), contradicting \(a\notin V(p)\). Similarly, if some \(b'\in V(q)\) satisfied \(a\oplus b'=a\oplus b\), then \(b'=b\), contradicting \(b\notin V(q)\). Hence the target value occurs at no immediate successor.

**Step 2: Every \(c<a\oplus b\) belongs to \(A\).** Set

\[
d=a\oplus b\oplus c.
\]

Since \(c\neq a\oplus b\), we have \(d\neq0\). Let \(h\) be the highest 1-bit of \(d\). This is also the highest bit at which \(c\) and \(a\oplus b\) differ. Because \(c<a\oplus b\), at that bit \(c\) must have 0 and \(a\oplus b\) must have 1. Consequently, at least one of \(a,b\) has bit 1 at \(h\).

Suppose without loss of generality that \(a\) has bit 1 at \(h\), and set

\[
a'=a\oplus d.
\]

The highest-bit comparison gives \(a'<a\). Since \(a=\operatorname{mex}V(p)\), it follows that \(a'\in V(p)\): there is a legal successor \(p'\in O(p)\) with \(g(p')=a'\). Moreover,

\[
a'\oplus b
=a\oplus d\oplus b
=(a\oplus b)\oplus(a\oplus b\oplus c)
=c.
\]

Thus \(c\) is realized by the legal sum successor \(p'+q\). If instead it is \(b\) that has bit 1 at \(h\), choose \(q'\in O(q)\) symmetrically so that \(a\oplus g(q')=c\). Therefore every nonnegative integer smaller than \(a\oplus b\) belongs to \(A\).

Together the two steps give \(\operatorname{mex}(A)=a\oplus b\), whose left side is precisely \(g(p+q)\). This completes the induction and the proof.

### 2.2 Two Indispensable Directions in the Proof

Proving only that “a zero-XOR position cannot move in one step to another zero-XOR position” does not prove the full Grundy formula; that addresses at most one half of P/N classification. The full mex equation must also prove that every smaller value is realized by a legal successor, or the target value need not be the least excluded one.

Nor does the proof assume that successor values form an exact consecutive interval. It uses only the two general properties of mex and the highest-bit XOR construction. It therefore applies to impartial position graphs whose successor values contain gaps, repetitions, or values greater than the position's own Grundy value.

## 3. Finite Sums, P/N Classification, and Winning Moves

### 3.1 Corollary D4-B1: Any Finite Number of Components

**Corollary D4-B1.** For finitely many finite, terminating, impartial, normal-play components \(p_1,\ldots,p_k\),

\[
g(p_1+\cdots+p_k)=g(p_1)\oplus\cdots\oplus g(p_k).
\]

In particular,

\[
p_1+\cdots+p_k\in P
\quad\Longleftrightarrow\quad
g(p_1)\oplus\cdots\oplus g(p_k)=0,
\]

and

\[
p_1+\cdots+p_k\in N
\quad\Longleftrightarrow\quad
g(p_1)\oplus\cdots\oplus g(p_k)\neq0.
\]

**Proof.** Induct on \(k\), using Theorem D4-A and associativity of XOR. The empty sum of zero components is terminal and has value 0. The P/N equivalences then follow from Proposition D3-C. This completes the proof.

### 3.2 Corollary D4-B2: Every Target Value for Entering P, and Its Existence

**Corollary D4-B2.** In a sum position \(p_1+\cdots+p_k\), let

\[
a_i=g(p_i),
\qquad
x=a_1\oplus\cdots\oplus a_k.
\]

If a move in component \(i\) leads to \(q\), and \(b=g(q)\), then the new position has Grundy value

\[
x'=x\oplus a_i\oplus b.
\]

Consequently, that successor is a P-position if and only if

\[
b=a_i\oplus x.
\]

If \(x=0\), there is no immediate successor in P. If \(x\neq0\), take the highest 1-bit \(h\) of \(x\) and choose some \(a_i\) having bit 1 at \(h\). Then

\[
b=a_i\oplus x<a_i,
\]

and component \(i\) has at least one legal successor of Grundy value \(b\); moving to that successor enters a P-position.

**Proof.** The new-value formula follows from Corollary D4-B1, XOR cancellation, and associativity. The correspondence between zero value and P-positions still comes from Proposition D3-C.

If \(x=0\), the target required to enter P is \(b=a_i\). But \(a_i=\operatorname{mex}V(p_i)\) does not belong to that component's set of immediate-successor values, so no such legal successor exists.

If \(x\neq0\), the highest-bit construction guarantees \(b<a_i\). By the second item supplied by mex, every nonnegative integer smaller than \(a_i\) occurs in \(V(p_i)\), so a legal successor with target value \(b\) does exist. Its new total value is \(x\oplus a_i\oplus b=0\). This completes the proof.

This strengthens “the current position is known to be N” into an executable rule: compute the component values and their total XOR, then seek a component successor giving the specified target value. The highest-bit construction guarantees at least one move into P but does not claim uniqueness. Another component may even reach the target through a successor whose Grundy value is greater than its original value. Therefore, listing every winning move requires checking every legal successor; \(b<a_i\) must not be mistaken for a necessary condition on every winning move.

## 4. Equivalence to a Nim Heap

### 4.1 Game Equivalence Appropriate to Sum Decomposition

For finite, terminating, impartial, normal-play games \(G,H\), define

\[
G\sim H
\]

if and only if, for every game \(X\) in the same model, the normal-play positions \(G+X\) and \(H+X\) have the same P/N type. In other words, replacing \(G\) by \(H\) never changes the outcome of an independent extension. The definition makes \(\sim\) reflexive, symmetric, and transitive, so it is an equivalence relation.

This equivalence requires only “the same outcome in every sum.” It does not require isomorphic position graphs, equal ranks, equal numbers of legal moves, or identical successor positions. Nor is it equality of Conway numbers in the partizan setting of Round 6.

### 4.2 Theorem D4-C: Grundy Values Completely Classify Equivalence in Sums

**Theorem D4-C (equivalence form of Sprague–Grundy; primary historical sources [P2], [P3]).** Let \(G_n\) denote one normal-play Nim heap of \(n\) stones. For every finite, terminating, impartial, normal-play game \(G\),

\[
G\sim G_{g(G)}.
\]

More generally,

\[
G\sim H
\quad\Longleftrightarrow\quad
g(G)=g(H).
\]

**Proof.** If \(g(G)=g(H)\), then for every \(X\), Theorem D4-A gives

\[
g(G+X)=g(G)\oplus g(X)
=g(H)\oplus g(X)=g(H+X).
\]

Proposition D3-C says that the two sum positions are both P or both N, so \(G\sim H\).

Conversely, suppose \(G\sim H\), and write \(a=g(G)\), \(b=g(H)\). Take \(X=G_a\). Proposition D3-D gives \(g(G_a)=a\), so

\[
g(G+X)=a\oplus a=0,
\qquad
g(H+X)=b\oplus a.
\]

The first equation says that \(G+X\) is a P-position. By the definition of equivalence, \(H+X\) must also be P, so \(b\oplus a=0\), namely \(a=b\). This proves the second equivalence.

Finally, Proposition D3-D gives \(g(G_{g(G)})=g(G)\). Taking \(H\) to be \(G_{g(G)}\) yields the first assertion. This completes the proof.

### 4.3 Equivalence Is Not Isomorphism, and Zero Value Is Not Terminality

The absolute terminal \(G_0\) and the two-heap Nim position \(G_1+G_1\) both have Grundy value 0, so Theorem D4-C gives

\[
G_0\sim G_1+G_1.
\]

But Round 2 already computed

\[
\rho(G_0)=0,
\qquad
\rho(G_1+G_1)=2.
\]

Hence they are not isomorphic. In particular, although \(G_1+G_1\) is a P-position, it still has a legal move. Zero Grundy value says that the player to move loses against optimal defense; it does not say that the current position has no legal options.

## 5. Classical Worked Examples

### 5.1 Multi-Pile Nim: Recovering Bouton's Theorem

By Proposition D3-D, a one-pile game \(G_n\) has Grundy value \(n\). Regarding multi-pile Nim \((a_1,\ldots,a_k)\) as \(G_{a_1}+\cdots+G_{a_k}\), Corollary D4-B1 immediately gives

\[
g(a_1,\ldots,a_k)=a_1\oplus\cdots\oplus a_k.
\]

Thus \(g=0\) exactly when the nim-sum is 0, which is Bouton's P/N criterion [P1]. The target formula of Corollary D4-B2 also agrees exactly with Round 3's highest-bit winning move. The logical direction is that Round 3 proved Bouton independently and Round 4 recovers it from the more general SG theorem, rather than using Bouton circularly to prove SG.

For example,

\[
g(3,5,6)=3\oplus5\oplus6=0,
\]

so \((3,5,6)\) is a P-position, whereas

\[
g(3,5,2)=3\oplus5\oplus2=4.
\]

In the second pile, the target value is \(5\oplus4=1<5\), so replace 5 by 1, obtaining \((3,1,2)\), whose Grundy value is 0.

The mirror theorem also becomes a one-line corollary: for every \(G\) in the same model,

\[
g(G+G)=g(G)\oplus g(G)=0,
\]

so \(G+G\) is a P-position. This does not invalidate Round 1's mirror proof; it gives a new interpretation of the same conclusion within a more general theory.

### 5.2 Several Subtraction Components

Let \(S_n\) denote one pile of \(n\) stones from which a move removes 1 or 2 stones. Round 3 proved

\[
g(S_n)=n\bmod3.
\]

For two independent components \((S_4,S_7)\), the total value is

\[
g(S_4+S_7)=1\oplus1=0,
\]

so the position is P. For \((S_4,S_8)\), the total value is

\[
g(S_4+S_8)=1\oplus2=3,
\]

so the position is N. In the second component, the target value is \(2\oplus3=1<2\). The legal move \(S_8\to S_7\) has Grundy value exactly 1, so it leaves \((S_4,S_7)\) and enters a P-position.

### 5.3 A Mixed Sum of Components with Different Rules

A disjunctive sum does not require all components to have the same rules. Consider \(G_5+S_4\), the sum of a five-stone Nim heap and a four-stone subtraction component of the kind above. Its total value is

\[
g(G_5+S_4)=5\oplus1=4.
\]

The highest 1-bit of the total XOR is the 4-bit, and the Nim component's value 5 has bit 1 there. The target value is

\[
5\oplus4=1<5.
\]

Therefore reduce the Nim heap from 5 to 1, leaving \(G_1+S_4\), whose value is

\[
1\oplus1=0.
\]

This move removes 4 stones directly in the Nim component while the subtraction component remains completely unchanged. XOR decomposition handles precisely such combinations of different rules with independent components.

## 6. Failure-Analysis Matrix

| Out-of-scope use | Direct counterexample or missing condition | Correct treatment |
|---|---|---|
| Treating zero Grundy value as absence of legal moves | Normal-play \(G_1+G_1\) has value 0 but can move to \(G_0+G_1\) | Zero value classifies P only; check the option set separately for terminality |
| Applying the zero-XOR criterion directly to a misère sum | Two one-pile components have local values \(1\oplus1=0\), but misère \((1,1)\) is an N-position | Replace the terminal rule and perform a new analysis; do not use D3-C or D4-B1 |
| Applying the sum formula to components coupled by a shared allowance | Two local one-pile components each have value 1, but only one global move is allowed; XOR predicts 0 while the player to move actually wins | Put the shared allowance into the overall position; the object is not an ordinary disjunctive sum |
| Applying the common mex recursion to a strictly partizan game | Left and Right have different legal options, so there is no common \(O(p)\) as used here | Use partizan outcome classes and the Conway framework in Round 6 |
| Applying the same recursion to a self-loop position graph | A one-position self-loop requires \(g=\operatorname{mex}\{g\}\), which has no nonnegative integer solution | Use the theory of loopy games, not finite-rank induction |
| Writing equivalence in sums as graph isomorphism | \(G_0\sim G_1+G_1\), but their ranks are respectively 0 and 2 | Record outcome equivalence and structural isomorphism separately |
| Replacing the general SG proof by finite enumeration | A finite program covers only the enumerated positions and components | The general claim is proved by rank-sum induction in D4-A; programs only cross-check it independently |

The algebraic reason in the self-loop row can be checked directly. If \(g=0\), then \(\operatorname{mex}\{0\}=1\neq0\); if \(g=n>0\), then \(\operatorname{mex}\{n\}=0\neq n\). Thus the problem is not that “a program has not yet found the value”; the recursive equation has no solution at all in \(\mathbb N_0\).

## 7. Exercises

**Exercise D4-1.** Using this round's sum-decomposition formula, compute the Grundy values and P/N types of the normal-play Nim positions \((3,5,6)\), \((3,5,2)\), and \((2,2,2)\). For every N-position, give one move into a P-position.

**Exercise D4-2.** For independent subtraction components in which a move removes 1 or 2 stones, classify \((S_4,S_7)\), \((S_4,S_8)\), and \((S_4,S_8,S_{11})\). For each N-position, find every immediate move into a P-position and explain the answer.

**Exercise D4-3.** Classify the mixed sums \(G_5+S_4\) and \(G_2+S_2\). If a position is N, construct a winning move and verify that the new total value is 0.

**Exercise D4-4.** Without enumerating any particular game, prove that if \(g(p)=a\), then every nonnegative integer \(c<a\) is the Grundy value of some immediate successor, whereas \(a\) itself is the Grundy value of no immediate successor. Then explain where this fact guarantees the existence of a winning move in Corollary D4-B2.

**Exercise D4-5.** Answer two boundary questions:  
(a) Why does \(G_0\sim G_1+G_1\) not imply \(G_0\cong G_1+G_1\)?  
(b) Do misère \((1,1)\) and the example with “two local one-pile components but only one global move” refute Theorem D4-A? Identify separately which hypothesis each example violates.

## 8. Solutions

**Solution D4-1.** The three positions give respectively

\[
3\oplus5\oplus6=0,
\qquad
3\oplus5\oplus2=4,
\qquad
2\oplus2\oplus2=2.
\]

Thus \((3,5,6)\) is P and the other two are N. For \((3,5,2)\), replace the second pile 5 by \(5\oplus4=1\), obtaining \((3,1,2)\), whose XOR is 0. For \((2,2,2)\), replace any pile 2 by \(2\oplus2=0\). This leaves two nonempty components of value 2, whose total XOR is \(2\oplus2=0\).

**Solution D4-2.** The three initial total values are respectively

\[
1\oplus1=0,
\qquad
1\oplus2=3,
\qquad
1\oplus2\oplus2=1.
\]

Hence \((S_4,S_7)\) is P and the other two are N.

In \((S_4,S_8)\), the total XOR is 3. The target in the first component is \(1\oplus3=2>1\), so the highest-bit construction does not supply an existence guarantee there. Its actual legal successors, however, are \(S_3,S_2\), of values 0 and 2 respectively, so \(S_4\to S_2\) still enters P. The target in the second component is \(2\oplus3=1<2\). Its legal successors are \(S_7,S_6\), of values 1 and 0, so \(S_8\to S_7\) also enters P. There are therefore two winning moves: \(S_4\to S_2\) and \(S_8\to S_7\).

In \((S_4,S_8,S_{11})\), the total XOR is 1. The target in the first component is \(1\oplus1=0<1\), and the legal successors \(S_3,S_2\) have values 0 and 2, so \(S_4\to S_3\) enters P. The second and third components both have original value 2, and both targets are \(2\oplus1=3>2\). Their legal-successor values are only 1 and 0, so neither can supply target 3. Consequently, the entire position has only one immediate move into P: change the first component from 4 to 3.

**Solution D4-3.** For \(G_5+S_4\), the total value is \(5\oplus1=4\), so the position is N. The target in the Nim component is \(5\oplus4=1<5\), giving the move \(G_5\to G_1\). The new position \(G_1+S_4\) has total value \(1\oplus1=0\), so it is indeed P. For \(G_2+S_2\), \(g(S_2)=2\), so the total value is \(2\oplus2=0\). The initial position is already P and has no immediate move into P.

**Solution D4-4.** Let \(V=\{g(q):q\in O(p)\}\). Since \(a=\operatorname{mex}(V)\), the definition of the minimum excluded value gives \(a\notin V\), and every \(c<a\) belongs to \(V\). By the definition of \(V\), this means that every such \(c\) is realized by at least one immediate successor, while \(a\) is realized by none.

In Corollary D4-B2, the nonzero total XOR constructs a target \(b=a_i\oplus x<a_i\). The fact above guarantees that component \(i\) really has a legal successor of Grundy value \(b\). Thus the winning move is not merely a numerical wish but an actually existing legal move.

**Solution D4-5.**  
(a) Equivalence in sums requires only that the two games produce the same P/N outcome under every identical added component. Graph isomorphism requires a one-to-one correspondence between all positions and move structures. Here \(\rho(G_0)=0\) while \(\rho(G_1+G_1)=2\), and the isomorphism invariant of rank already rules out isomorphism.  
(b) Neither example refutes it. Misère \((1,1)\) replaces normal play, defeating the zero-value interpretation in Proposition D3-C. The shared-allowance example violates the component independence required by a disjunctive sum, so it is not even an object to which Theorem D4-A applies. Both examples delineate hypotheses; neither is a counterexample within the theorem's scope.

## 9. Round Closure and Later Interfaces

Round 4 has now proved SG XOR decomposition for two components and for finitely many components, the P/N criterion, existence of a winning target value, and \(G\sim H\iff g(G)=g(H)\). Bouton Nim and mirror strategy are recovered as corollaries, while their original proofs remain as independent pedagogical paths.

This round has not solved the general classification of misère Nim, treated partizan games or Conway numbers, or promoted finite computation into a universal proof. Round 5 turns to pairing, strategy stealing, weight or potential functions, and their failure matrices. Independent recomputation of finite instances and mixed-rule sums appears in the [*Core Theorems II Verification Log*](../验证·Verification/核心定理%20II%20验证记录·Core%20Theorems%20II%20Verification%20Log.md).
