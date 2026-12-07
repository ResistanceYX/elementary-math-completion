# 第二轮一般证明

方向：固定有限减法集博弈在后继封闭 LIA 位置集上的有限析取和之秩、Grundy 值、胜负与制胜迁移完整一阶理论  
内部代号：`L3-A-CDS`  
日期：2026-12-07  
状态：`ROUND_2_GENERAL_PROOFS_INTERNALLY_AUDITED`  
局部 L3 状态：`L3_NOT_AWARDED`

本文件给出候选定理 A—E 的一般证明。证明不依赖第一轮的有限测试数量，也不依赖任何求解器的 `sat`／`unsat` 输出。

## 0. 语义约定与第一轮勘误

固定合法输入

\[
\mathfrak I=(m,S_1,\ldots,S_m,C).
\]

记 \(\bar x=(x_1,\ldots,x_m)\in\mathbb N^m\)，\(a_i=\min S_i\)，\(M_i=\max S_i\)。无约束迁移写为 \(\bar x\to\bar y\)，其含义是：存在 \(i\) 和 \(s\in S_i\)，使

\[
x_i=y_i+s,\qquad y_j=x_j\quad(j\ne i).
\]

为使完整一阶理论在所有自然数元组上都有明确语义，采用以下约定：

\[
M_\Sigma(\bar x,\bar y)
\iff C(\bar x)\land C(\bar y)\land\bar x\to\bar y;
\]

\(W_\Sigma,R_\Sigma,G_\Sigma\) 均在 \(C\) 外为假；在 \(C\) 内分别表示正规玩法必胜、精确最长对局秩和精确 Grundy 值。最后，

\[
O_\Sigma(\bar x,\bar y)
\iff M_\Sigma(\bar x,\bar y)
\land W_\Sigma(\bar x)\land\neg W_\Sigma(\bar y).
\]

### 勘误 E-R1-01

第一轮候选构造 D3 写为

\[
\widehat W(\bar x):=\neg\widehat G(\bar x,0).
\]

由于 \(\widehat G\) 含有合取项 \(C(\bar x)\)，该式在 \(C\) 外会为真，不符合上述关系语义。权威修正为

\[
\boxed{
\widehat W(\bar x):=C(\bar x)\land\neg\widehat G(\bar x,0).
}
\]

该问题只影响位置集外的胜负关系翻译；第一轮关于 \(C\) 内位置的有限对照不受影响。第一轮文件保持原样，本文件及第二轮审计单独保存勘误。

## 1. 单分量 Grundy 层级：有效前缀—周期构造

本节证明候选定理 A。固定非空有限 \(S\subseteq\mathbb Z_{>0}\)，令

\[
M=\max S,\qquad B=|S|+1,
\]

并递归定义

\[
g_S(n)=\operatorname{mex}\{g_S(n-s):s\in S,\ n\ge s\}.
\]

### 引理 1.1：值域有界

对所有 \(n\in\mathbb N\)，

\[
0\le g_S(n)\le |S|.
\]

**证明。** 位置 \(n\) 至多有 \(|S|\) 个不同后继，因为一个 \(s\in S\) 至多给出一个后继。Grundy 值是不超过后继值集合基数的非负整数；一般地，任何有限集合 \(A\subseteq\mathbb N\) 都满足 \(\operatorname{mex}A\le|A|\)。因此 \(g_S(n)\le|S|\)。下界由 mex 定义立得。∎

### 引理 1.2：重复窗口导致最终周期

存在有效可构造的 \(N,p\)，使得

\[
0\le N\le B^M,\qquad1\le p\le B^M,
\]

且对所有 \(n\ge N\)，

\[
g_S(n+p)=g_S(n).
\]

**证明。** 对每个 \(t\)，定义长度为 \(M\) 的窗口

\[
Q_t=(g_S(t),g_S(t+1),\ldots,g_S(t+M-1)).
\]

由引理 1.1，每个窗口至多属于 \(B^M\) 个不同值。考察 \(Q_0,\ldots,Q_{B^M}\)，共 \(B^M+1\) 个窗口；根据抽屉原理，存在 \(0\le N<N+p\le B^M\) 使

\[
Q_N=Q_{N+p}.
\]

计算到 \(g_S(B^M+M-1)\) 即可有效找到这样一对窗口，故 \(N,p\) 可构造。

下面证明周期性。窗口相等给出 \(M\) 个基例：

\[
g_S(n)=g_S(n+p)
\qquad(N\le n<N+M).
\]

对 \(n\ge N+M\) 作强归纳。对每个 \(s\in S\)，有 \(s\le M\)，因而

\[
n-s\ge N+M-s\ge N.
\]

同时 \(n-s<n\)，故归纳假设给出

\[
g_S(n-s)=g_S(n+p-s).
\]

于是两个 mex 所使用的值集合完全相同：

\[
\{g_S(n-s):s\in S\}
=
\{g_S(n+p-s):s\in S\}.
\]

这里无需额外的 \(n\ge s\) 条件，因为 \(n\ge N+M\ge M\ge s\)。所以 \(g_S(n)=g_S(n+p)\)，归纳完成。∎

### 引理 1.3：有限证书足以支持一般周期结论

一个分量证书由以下数据组成：

1. \(N,p,M\)；
2. \(g_S(0),\ldots,g_S(N+p+M-1)\) 的有限表；
3. 窗口等式 \(Q_N=Q_{N+p}\) 的见证。

检查有限表中的每一项均服从递归、每个值均不超过 \(|S|\)，并检查窗口等式后，引理 1.2 的归纳就把有限见证扩展为所有 \(n\ge N\) 的一般周期结论。该归纳是一般证明的一部分，不是“多测一些点”。

### 定理 1.4：Grundy 层级均为纯 LIA 集合

对每个 \(0\le j\le |S|\)，存在有效构造的纯 LIA 公式 \(A_{S,j}(n)\)，使

\[
A_{S,j}(n)\iff g_S(n)=j.
\]

**证明。** 取引理 1.2 给出的 \(N,p\)。定义有限集合

\[
F_j=\{n<N:g_S(n)=j\},
\]

\[
T_j=\{r\in\{0,\ldots,p-1\}:g_S(N+r)=j\}.
\]

构造

\[
A_{S,j}(n):=
\bigvee_{t\in F_j}n=t
\;\lor\;
\left(
 n\ge N\land
 \bigvee_{r\in T_j}\exists q\ge0\;(n=N+r+pq)
\right).
\]

空析取按假处理。第一段精确覆盖有限前缀，第二段由引理 1.2 精确覆盖周期尾部。式中只使用自然数量词、加法、常数倍数、等式和顺序，故为纯 LIA 公式。∎

### 推论 1.5：层级公式形成有限划分

对每个 \(n\)，恰有一个 \(j\in\{0,\ldots,|S|\}\) 使 \(A_{S,j}(n)\) 成立。这是 \(g_S\) 为单值函数及定理 1.4 的直接结果。

## 2. 后继封闭保持全部游戏树

### 引理 2.1：合法位置的无约束后继均在 \(C\) 内

若 \(\bar x\in C\) 且 \(\bar x\to\bar y\)，则 \(\bar y\in C\)。

**证明。** 迁移必来自某个 \(i,s\in S_i\)，且 \(x_i\ge s\)。合法输入的后继封闭条件直接给出 \(C(\bar x-s\bar e_i)\)，即 \(C(\bar y)\)。∎

### 引理 2.2：受限与无约束的迁移、Grundy 值和胜负一致

对所有 \(\bar x\in C\)：

1. 目标受限博弈的合法后继集合等于无约束析取和的合法后继集合；
2. 两者的 Grundy 值相等；
3. 两者的正规玩法胜负相等；
4. 两者的最长对局秩相等。

**证明。** 第一项由引理 2.1 和迁移定义得到。其余各项对坐标和 \(|\bar x|=\sum_ix_i\) 作强归纳。每个后继的坐标和严格减小，且第一项保证归纳假设可应用于全部后继。因此后继 Grundy 值集合、后继胜负集合和后继秩集合分别相同，mex、胜负递归和最长秩递归便给出相同结果。∎

引理 2.2 是本方向使用经典析取和定理的桥梁。若后继封闭失败，该引理不可使用。

## 3. 整体 Grundy 值、胜负与制胜迁移

为使证明自洽且不局限于数值查询，本节先对无约束析取和证明经典 XOR 公式，再由引理 2.2 限制到 \(C\)。

### 定理 3.1：无约束析取和的 XOR 公式

对任意 \(\bar x\in\mathbb N^m\)，

\[
g_H(\bar x):=g_\Sigma^{\mathrm{unrestricted}}(\bar x)
=\bigoplus_{i=1}^m g_{S_i}(x_i).
\]

**证明。** 对 \(|\bar x|\) 作强归纳。记

\[
v_i=g_{S_i}(x_i),\qquad h=v_1\oplus\cdots\oplus v_m.
\]

归纳假设给出：每个后继的 Grundy 值等于其各分量 Grundy 值的 XOR。因此只需证明后继 XOR 值集合的 mex 为 \(h\)。

**没有后继的 XOR 值等于 \(h\)。** 一步只改变一个分量 \(i\)。由于 \(v_i\) 是该分量后继 Grundy 值集合的 mex，任何后继值 \(v_i'\) 都不同于 \(v_i\)。其他分量不变，故整体 XOR 必然改变，不可能仍为 \(h\)。

**每个非负整数 \(k<h\) 都是某个后继的 XOR 值。** 取 \(h\) 与 \(k\) 不同的最高二进制位 \(d\)。因为 \(k<h\)，该位在 \(h\) 中为 1、在 \(k\) 中为 0。由 \(h\) 是各 \(v_i\) 的 XOR，至少一个 \(v_i\) 的第 \(d\) 位为 1。固定这样的 \(i\)，令

\[
o=h\oplus v_i
\]

为其余分量的 XOR，并令

\[
t=k\oplus o=k\oplus h\oplus v_i.
\]

在高于 \(d\) 的位上，\(h\) 与 \(k\) 相同，所以 \(t\) 与 \(v_i\) 相同；在第 \(d\) 位上，\(k\oplus h\) 为 1 而 \(v_i\) 为 1，所以 \(t\) 的这一位为 0。因此 \(t<v_i\)。

由 mex 的性质，所有小于 \(v_i\) 的非负整数都出现在该分量的后继 Grundy 值集合中，否则 mex 不可能等于 \(v_i\)。故第 \(i\) 个分量存在一步行动，使其 Grundy 值变为 \(t\)。在整体析取和中执行同一行动，后继 XOR 值为

\[
t\oplus o=k.
\]

坐标和严格下降，故归纳假设适用于该后继。

于是后继值集合包含所有 \(k<h\) 且不包含 \(h\)，其 mex 恰为 \(h\)。归纳完成。∎

### 定理 3.2：候选定理 B 成立

对所有合法输入和 \(\bar x\in C\)，

\[
\boxed{
g_\Sigma(\bar x)=\bigoplus_{i=1}^m g_{S_i}(x_i).
}
\]

**证明。** 由引理 2.2，受限游戏与无约束析取和在 \(C\) 内的 Grundy 值一致；代入定理 3.1 即可。∎

### 定理 3.3：胜负的精确 Grundy 判据

对所有 \(\bar x\in C\)，

\[
\boxed{
W_\Sigma(\bar x)
\iff g_\Sigma(\bar x)\ne0
\iff \bigoplus_{i=1}^m g_{S_i}(x_i)\ne0.
}
\]

**证明。** 对坐标和作强归纳，并使用定理 3.2。

若 \(g_\Sigma(\bar x)>0\)，则 0 必属于后继 Grundy 值集合，否则 mex 应为 0。故存在后继 \(\bar y\) 使 \(g_\Sigma(\bar y)=0\)。归纳假设给出 \(\neg W_\Sigma(\bar y)\)，所以 \(W_\Sigma(\bar x)\) 为真。

若 \(g_\Sigma(\bar x)=0\)，则 0 不属于后继 Grundy 值集合。每个后继的 Grundy 值均非零，归纳假设给出每个后继均有 \(W_\Sigma(\bar y)\)。故不存在通向失败位置的行动，\(W_\Sigma(\bar x)\) 为假。∎

### 推论 3.4：制胜迁移的精确形式

对所有 \(\bar x,\bar y\in\mathbb N^m\)，

\[
O_\Sigma(\bar x,\bar y)
\iff
M_\Sigma(\bar x,\bar y)
\land g_\Sigma(\bar x)\ne0
\land g_\Sigma(\bar y)=0.
\]

**证明。** \(M_\Sigma\) 已保证两端都在 \(C\) 内，故可直接使用定理 3.3 替换两端的胜负条件。∎

## 4. 精确最长对局秩

### 引理 4.1：单分量最长对局秩

对固定非空有限 \(S\subseteq\mathbb Z_{>0}\)，令 \(a=\min S\)。则对所有 \(n\in\mathbb N\)，

\[
\boxed{\rho_S(n)=\left\lfloor\frac na\right\rfloor.}
\]

**证明。** 先证上界。若一条对局长度为 \(\ell\)，每一步至少减去 \(a\)，而最终剩余量非负，所以 \(n\ge \ell a\)，即 \(\ell\le\lfloor n/a\rfloor\)。

再证可达性。令 \(n=qa+r\)，其中 \(0\le r<a\)。连续 \(q\) 次减去 \(a\) 是合法行动，最终剩余 \(r\)。由于每个 \(s\in S\) 都满足 \(s\ge a>r\)，此时无合法行动。因此该对局长度恰为 \(q=\lfloor n/a\rfloor\)。上下界相同。∎

### 定理 4.2：候选定理 C 成立

对所有合法输入和 \(\bar x\in C\)，

\[
\boxed{
\rho_\Sigma(\bar x)=
\sum_{i=1}^{m}\left\lfloor\frac{x_i}{a_i}\right\rfloor,
\qquad a_i=\min S_i.
}
\]

**证明。** 由引理 2.2，可以等价地考虑无约束析取和，同时要求构造出的对局在合法输入中保留于 \(C\)。

**上界。** 任取一条长度为 \(\ell\) 的整体对局，令 \(\ell_i\) 为其中作用于第 \(i\) 个分量的行动数，则 \(\ell=\sum_i\ell_i\)。把第 \(i\) 个分量的这些行动按原顺序投影出来，就得到从 \(x_i\) 出发的一条单分量对局。引理 4.1 给出

\[
\ell_i\le\left\lfloor\frac{x_i}{a_i}\right\rfloor.
\]

对 \(i\) 求和即得整体上界。

**可达性。** 对每个 \(i\)，按引理 4.1 在第 \(i\) 个分量中准备长度为 \(\lfloor x_i/a_i\rfloor\) 的最长行动序列，即反复减去 \(a_i\)。把这些有限序列任意交错，在整体位置中依次执行。一个分量的行动是否合法不依赖其他分量，故整个交错序列合法；后继封闭性逐步保证所有位置仍在 \(C\) 内。

交错后第 \(i\) 个分量剩余 \(x_i-a_i\lfloor x_i/a_i\rfloor<a_i\)，所以任何分量都没有后续合法行动。该整体对局长度恰为

\[
\sum_i\left\lfloor\frac{x_i}{a_i}\right\rfloor.
\]

故上界可达。∎

### 推论 4.3：无统一秩上界不妨碍精确表达

即使 \(C\) 无界，\(\rho_\Sigma\) 仍由定理 4.2 在所有位置上逐点成立。证明没有使用任何统一常数 \(K\) 来界住所有合法状态的秩。

## 5. 六类关系的纯 Presburger 消去

本节证明候选定理 D。先固定每个分量的 \(A_i:=A_{S_i}\) 公式族，并记

\[
V_i=\{0,\ldots,|S_i|\}.
\]

所有有限析取、有限合取和常数倍数均在元算法中展开，因此所得公式仍是通常的有限 LIA 公式。

### 5.1 合法位置关系

取

\[
\widehat C(\bar x):=C(\bar x).
\]

根据输入定义，这已经是纯 LIA 公式。

### 5.2 精确 Grundy 关系

定义有限 XOR 值集合

\[
X=\{j_1\oplus\cdots\oplus j_m:
(j_1,\ldots,j_m)\in V_1\times\cdots\times V_m\}.
\]

对每个 \(c\in X\)，定义有限索引集

\[
\mathcal J_c=
\{(j_1,\ldots,j_m)\in V_1\times\cdots\times V_m:
j_1\oplus\cdots\oplus j_m=c\}.
\]

构造

\[
\boxed{
\begin{aligned}
\widehat G(\bar x,k):={}&C(\bar x)\land
\bigvee_{c\in X}
\left(
 k=c\land
 \bigvee_{(j_1,\ldots,j_m)\in\mathcal J_c}
 \bigwedge_{i=1}^{m}A_{S_i,j_i}(x_i)
\right).
\end{aligned}
}
\]

若 \(k\) 为变量，该式同样适用；没有遗漏“目标值为变量”的情形。

### 引理 5.1：Grundy 消去的正确性

对所有 \(\bar x\in\mathbb N^m\) 和 \(k\in\mathbb N\)，

\[
\widehat G(\bar x,k)
\iff G_\Sigma(\bar x,k).
\]

**证明。** 若 \(\bar x\notin C\)，两端都为假。若 \(\bar x\in C\)，推论 1.5 给出唯一的 \(j_i=g_{S_i}(x_i)\)，使所有 \(A_{S_i,j_i}(x_i)\) 同时成立。由定理 3.2，唯一匹配的 XOR 值为

\[
c=j_1\oplus\cdots\oplus j_m=g_\Sigma(\bar x).
\]

因此整个析取为真当且仅当 \(k=c\)。反之，若公式为真，所见证的各 \(j_i\) 必由层级公式的唯一性等于相应分量 Grundy 值，故 \(k\) 等于整体 Grundy 值。∎

### 5.3 精确秩关系

对每个 \(i\)，定义常数带余除法公式

\[
D_i(x_i,q_i):=
\exists r_i\;
\left(
 x_i=a_iq_i+r_i\land0\le r_i\land r_i<a_i
\right).
\]

这里 \(a_iq_i\) 是常数 \(a_i\) 乘以变量，属于 Presburger 可表达项。构造

\[
\boxed{
\widehat R(\bar x,r):=
C(\bar x)\land
\exists q_1,\ldots,q_m\;
\left(
 \bigwedge_{i=1}^mD_i(x_i,q_i)
 \land r=q_1+\cdots+q_m
\right).
}
\]

### 引理 5.2：秩消去的正确性

对所有 \(\bar x\in\mathbb N^m\) 和 \(r\in\mathbb N\)，

\[
\widehat R(\bar x,r)
\iff R_\Sigma(\bar x,r).
\]

**证明。** 自然数带余除法给出唯一的 \(q_i=\lfloor x_i/a_i\rfloor\) 和余数 \(r_i\)。故在 \(C\) 内，存在量词恰选择这些商；最外层等式成立当且仅当

\[
r=\sum_i\left\lfloor\frac{x_i}{a_i}\right\rfloor.
\]

由定理 4.2，这恰是 \(r=\rho_\Sigma(\bar x)\)。在 \(C\) 外，两端都因 \(C(\bar x)\) 为假而为假。∎

### 5.4 胜负关系

采用勘误后的定义

\[
\boxed{
\widehat W(\bar x):=
C(\bar x)\land\neg\widehat G(\bar x,0).
}
\]

### 引理 5.3：胜负消去的正确性

对所有 \(\bar x\in\mathbb N^m\)，

\[
\widehat W(\bar x)
\iff W_\Sigma(\bar x).
\]

**证明。** 在 \(C\) 外，两端都为假。在 \(C\) 内，引理 5.1 给出

\[
\widehat G(\bar x,0)\iff g_\Sigma(\bar x)=0.
\]

再由定理 3.3，\(C\land\neg\widehat G(\bar x,0)\) 等价于当前位置为获胜位置。∎

### 5.5 合法迁移关系

构造

\[
\boxed{
\begin{aligned}
\widehat M(\bar x,\bar y):={}&
C(\bar x)\land C(\bar y)\land{}
\\
&\bigvee_{i=1}^{m}\bigvee_{s\in S_i}
\left(
 x_i=y_i+s\land
 \bigwedge_{j\ne i}y_j=x_j
\right).
\end{aligned}
}
\]

### 引理 5.4：迁移消去的正确性

对所有 \(\bar x,\bar y\in\mathbb N^m\)，

\[
\widehat M(\bar x,\bar y)
\iff M_\Sigma(\bar x,\bar y).
\]

**证明。** 右侧析取逐项穷举所有分量及所有减法值。等式 \(x_i=y_i+s\) 与自然数论域共同表达 \(x_i\ge s\) 和 \(y_i=x_i-s\)，其余等式要求其他坐标不变。两端的 \(C\) 条件相同，故语义一致。∎

### 5.6 制胜迁移关系

构造

\[
\boxed{
\widehat O(\bar x,\bar y):=
\widehat M(\bar x,\bar y)
\land\widehat W(\bar x)
\land\neg\widehat W(\bar y).
}
\]

### 引理 5.5：制胜迁移消去的正确性

对所有 \(\bar x,\bar y\in\mathbb N^m\)，

\[
\widehat O(\bar x,\bar y)
\iff O_\Sigma(\bar x,\bar y).
\]

**证明。** 将引理 5.3 和引理 5.4 代入 \(O_\Sigma\) 的定义即可。特别是在 \(\widehat M\) 成立的条件下，\(\bar x,\bar y\) 均在 \(C\) 内，所以 \(\neg\widehat W(\bar y)\) 精确表示后继为失败位置。∎

### 定理 5.6：候选定理 D 成立

对每个合法输入，六类关系均有有效构造的纯 LIA 定义，并在全部自然数元组上与原关系一致。

**证明。** 汇总第 5.1—5.6 节及引理 5.1—5.5。宏依赖

\[
C,\qquad G,\qquad R,\qquad M,\qquad W(G),\qquad O(M,W)
\]

无循环；把宏全部展开后只余 LIA 符号。各公式均由有限表、有限规则集和有限 XOR 索引集生成，因此构造有效且有限。∎

## 6. 任意对象句的捕获规避翻译

仅给出关系的等价公式还不够：对象句可以把关系作用于任意 Presburger 项，并让这些原子公式处于任意量词交错之中。

### 定义 6.1：新鲜变量桥接

设某个游戏关系 \(P\) 的纯 LIA 定义为

\[
P(z_1,\ldots,z_\ell)\leftrightarrow\Delta_P(z_1,\ldots,z_\ell).
\]

对对象句中的原子公式 \(P(t_1,\ldots,t_\ell)\)，选择在整个当前公式和各项中均未出现的新鲜变量 \(u_1,\ldots,u_\ell\)，将其翻译为

\[
\exists u_1,\ldots,u_\ell\;
\left(
 \bigwedge_{h=1}^{\ell}u_h=t_h
 \land\Delta_P(u_1,\ldots,u_\ell)
\right).
\]

基础 LIA 原子公式保持不变。翻译对布尔联结词和量词递归进行：

\[
\tau(\neg\varphi)=\neg\tau(\varphi),\qquad
\tau(\varphi\land\psi)=\tau(\varphi)\land\tau(\psi),
\]

\[
\tau(Qv\,\varphi)=Qv\,\tau(\varphi)
\qquad(Q\in\{\exists,\forall\}),
\]

其余联结词同理。每次展开都重新选择新鲜变量，输入公式中的量词变量不被改名成冲突变量。

### 引理 6.2：单步原子展开保持语义

在任意变量赋值下，\(P(t_1,\ldots,t_\ell)\) 与其新鲜变量桥接式等值。

**证明。** 桥接式中的等式强制且总能唯一选择 \(u_h\) 为项 \(t_h\) 在当前赋值下的值。由于这些变量新鲜，存在量化不改变原有自由变量或外层量词的绑定。代入 \(\Delta_P\) 的关系等价定义即得结论。∎

### 引理 6.3：任意对象公式的翻译保持语义

对每个对象公式 \(\varphi\)，在任意变量赋值下，

\[
\varphi\iff\tau(\varphi).
\]

**证明。** 对公式语法树作结构归纳。原子情形由引理 6.2；布尔联结词情形直接由归纳假设；量词情形对论域中的每个可能赋值使用归纳假设，因此 \(\exists\) 和 \(\forall\) 的见证集合均保持不变。新鲜变量条件排除了变量捕获。∎

### 引理 6.4：翻译有限终止且只产生纯 LIA 公式

**证明。** 对象公式只有有限个语法节点。每个游戏关系原子只被展开一次；其定义中的下游宏依赖无循环且深度有限，每次展开只增加有限公式。基础项和量词的数量不依赖无限计算。最终所有 \(C,M_\Sigma,W_\Sigma,R_\Sigma,G_\Sigma,O_\Sigma\) 均被消去，只余纯 LIA 符号。∎

## 7. 输入合法性的有效判定

完整算法不能把非空性和后继封闭性当作不可检查的口头承诺。

### 引理 7.1：非空性可判定

\(C\) 在 \(\mathbb N^m\) 上非空，当且仅当纯 Presburger 闭合句

\[
\exists x_1,\ldots,x_m\;C(x_1,\ldots,x_m)
\]

为真。Presburger 判定算法因此给出有限终止的非空性检查。

### 引理 7.2：后继封闭性可判定

对每个 \(i\) 和 \(s\in S_i\)，构造纯 Presburger 闭合句

\[
\begin{aligned}
\Lambda_{i,s}:=\forall\bar x\,\forall\bar y\;\bigl(&
 C(\bar x)\land x_i\ge s
 \land x_i=y_i+s
 \land\bigwedge_{j\ne i}y_j=x_j
 \Longrightarrow C(\bar y)
\bigr).
\end{aligned}
\]

输入满足该项后继封闭条件，当且仅当 \(\Lambda_{i,s}\) 为真。

**证明。** 在自然数论域中，关于 \(\bar y\) 的等式唯一表达 \(\bar y=\bar x-s\bar e_i\)，并同时保证目标坐标非负。全称量化覆盖所有可能的源位置和目标位置，所以该句恰是第 1 节输入定义中的闭包条件。∎

### 推论 7.3：完整输入检查有限终止

依次判定非空性和有限多个 \(\Lambda_{i,s}\) 即可。若为空，返回 `INVALID_EMPTY_POSITION_SET`；若某个闭包句不成立，返回 `INVALID_NOT_SUCCESSOR_CLOSED`。这些状态与对象句的 `TRUE`／`FALSE` 不同。

## 8. 完整一阶理论的统一判定算法

### 算法 8.1

接收任意形式合法的输入编码 \((m,S_1,\ldots,S_m,C)\) 和任意闭合对象句 \(\varphi\)。

1. 用引理 7.1 和引理 7.2 检查输入合法性；若非法，返回相应非法输入状态。
2. 对每个 \(i\)，令 \(M_i=\max S_i\)、\(B_i=|S_i|+1\)，计算分量 Grundy 表至

   \[
   B_i^{M_i}+M_i-1,
   \]

   并按引理 1.2 找到重复窗口，得到 \(N_i,p_i\) 和有限证书。
3. 按定理 1.4 构造全部 \(A_{S_i,j_i}\)。
4. 按第 5 节构造 \(\widehat C,\widehat M,\widehat W,\widehat R,\widehat G,\widehat O\)，其中 XOR 值集合和索引集均完整枚举。
5. 按定义 6.1 对 \(\varphi\) 的语法树执行捕获规避翻译，得到闭合纯 Presburger 句 \(\tau(\varphi)\)。
6. 用经典 Presburger 完备判定算法判定 \(\tau(\varphi)\)。若为真，返回对象句 `TRUE`；否则返回对象句 `FALSE`。

### 定理 8.2：有限终止

算法 8.1 对每个合法输入和每个有限对象句均有限终止。

**证明。** 各阶段分别有限：

1. 输入检查是有限多个 Presburger 句的判定，由经典完备算法有限终止。
2. 第 2 阶段只计算有限表；引理 1.2 保证在既定有限界限内必能找到重复窗口。
3. 每个分量只有有限多个层级，且每个层级公式由有限前缀和有限余数集生成。
4. \(m\) 和每个 \(V_i\) 均有限，所以 \(V_1\times\cdots\times V_m\)、\(X\) 及每个 \(\mathcal J_c\) 均有限；其他关系也只含有限规则析取。
5. 引理 6.4 证明对象句翻译有限终止。
6. 最后的 Presburger 判定有限终止。

有限阶段的有限串联仍有限。∎

### 定理 8.3：soundness

若算法 8.1 对合法输入返回对象句 `TRUE`，则 \(\varphi\) 在目标对象结构中成立；若返回 `FALSE`，则 \(\varphi\) 在其中不成立。

**证明。** 对合法输入，定理 5.6 给出六类关系在全部自然数元组上的纯 LIA 等价定义。引理 6.3 对任意对象公式和任意赋值保持语义；特别地，对闭合句 \(\varphi\)，

\[
\mathfrak N_{\mathfrak I}\models\varphi
\iff
(\mathbb N;0,1,+,<)\models\tau(\varphi).
\]

最后的 Presburger 判定算法是 sound 的，因此返回值具有所述真值。∎

### 定理 8.4：completeness

算法 8.1 覆盖全部合法输入和全部闭合对象句，并总能给出与目标结构真值一致的 `TRUE` 或 `FALSE`。

**证明。** 合法输入的全部组成——任意有限 \(m\)、任意非空有限 \(S_i\)、任意满足两条合法性条件的 LIA 公式 \(C\)——均在第 2—5 阶段统一处理，没有额外限制。任意闭合对象句均在引理 6.3 的覆盖范围内。定理 8.2 保证算法到达最终判定，经典 Presburger 判定的完备性保证最终真值总被决定。结合定理 8.3，输出与目标结构真值一致。∎

### 定理 8.5：候选定理 E 成立

目标对象结构的完整一阶理论可判定，且算法 8.1 是跨任意有限合法输入族的统一判定过程。

这里“完整一阶理论”精确指：对该结构的每一个闭合一阶句，都能判定其在结构中真或假；不是只判定胜负、某个数值等式或有限个策略查询。

## 9. 证明范围与禁止扩张

上述证明没有也不声称给出以下结论：

1. 任意耦合向量移动或含负坐标的一般多维固定差向量游戏可判定；
2. 一般非负差向量游戏的 P 位置半线性猜想已经解决；
3. 非后继封闭位置集上“删除界外后继”的替代游戏服从相同公式；
4. 可变堆数量化、规则集量化、策略量化、传递闭包或二阶理论可判定；
5. loopy、有偏或 misère 游戏服从本证明；
6. 算法具有多项式时间、实际低复杂度或最优复杂度；
7. 有限重复窗口表本身就是周期证明；周期结论来自引理 1.2 的一般归纳；
8. 一般证明已经等同于统一程序实现、对抗验证或外部独立审稿。

## 10. 第二轮证明结论

- 候选定理 A：已证明，见第 1 节；
- 候选定理 B：已证明，见第 2—3 节；
- 候选定理 C：已证明，见第 4 节；
- 候选定理 D：已证明，见第 5 节，含勘误 E-R1-01 的修复；
- 候选定理 E：已证明，见第 6—8 节；
- 一般证明状态：`GENERAL_PROOFS_INTERNALLY_AUDITED`；
- 统一实现状态：`NOT_STARTED`；
- 局部 L3 状态：`L3_NOT_AWARDED`；
- 既有完成计数：仍为 `3A、1B、2C、1D，共 7 个`。

第二轮证明义务覆盖审计已完成；本文件不把内部复核冒充外部独立审稿，也不提前启动第三轮实现。
