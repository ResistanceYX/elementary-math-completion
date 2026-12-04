# 核心定理 I：后向归纳、Bouton Nim 与 mex·Core Theorems I: Backward Induction, Bouton Nim, and mex

## 中文版

### 0. 适用范围与前提

本章属于 B1 第 3 轮。除明确标出的反例外，所有定理都在**有限、终止、无偏、正规玩法**模型中陈述。第 2 轮已经定义位置、合法可选项、P／N 位、位置秩 \(\rho\) 与析取和；本章首先证明 P／N 的穷尽互斥，因此后续递归分类不再有定义缺口。

历史与理论背景见 Zermelo 1913 [P4]、Schwalbe–Walker 2001 [T7]、Bouton 1901–1902 卷期记录 [P1]、Grundy 1939 [P3]，以及 Albert–Nowakowski–Wolfe 2019 [T2]、Siegel 2013 [T6]。完整书目信息见[《专著与原始文献》](../专著与原始文献·Monographs%20and%20Primary%20Sources.md)。本章证明均直接写出；“Zermelo 型”表示现代有限确定性特例，不断言它与 Zermelo 原文的现代转述完全相同。

### 1. 后向归纳与有限确定性

#### 1.1 定理 D3-A：P／N 递归与获胜策略

**定理 D3-A（Zermelo 型有限确定性；历史原典 [P4]，历史校准 [T7]）。** 对每个有限、终止、无偏、正规玩法位置 \(p\)，以下结论成立：

1. \(p\) 必为且仅为 P 位或 N 位之一；
2. 若 \(p\) 是终端位置，则 \(p\) 是 P 位；
3. 若 \(p\) 非终端，则
   \[
   p\in N\quad\Longleftrightarrow\quad\exists q\in O(p),\ q\in P;
   \]
4. 等价地，
   \[
   p\in P\quad\Longleftrightarrow\quad\forall q\in O(p),\ q\in N;
   \]
5. 获胜方存在确定性获胜策略，并可通过从终端向初始位置反向分类得到。

**证明。** 对位置秩 \(\rho(p)\) 作强归纳。由命题 D2-A，秩定义良好，且每个后继的秩都严格更小。

当 \(\rho(p)=0\) 时，\(p\) 无合法行动，当前行动者按正规玩法立即失败，故 \(p\) 是 P 位而不是 N 位。

设所有秩小于 \(\rho(p)\) 的位置均已唯一分类，并已具备相应获胜策略。若存在 \(q\in O(p)\) 为 P 位，当前玩家行动到 \(q\)。此后对方是 \(q\) 的行动者，而当前玩家成为其对方；由 P 位定义及归纳假设，当前玩家可沿用从 \(q\) 起的获胜策略，故 \(p\) 是 N 位。

若不存在 P 位后继，则归纳假设和穷尽性迫使每个 \(q\in O(p)\) 都是 N 位。当前玩家无论选择哪个 \(q\)，对方都成为 \(q\) 的行动者并具有获胜策略。把这些策略按当前玩家的第一步拼接起来，对方便从 \(p\) 起具有获胜策略，所以 \(p\) 是 P 位。

上述两种情形互斥，且穷尽有 P 位后继与没有 P 位后继两种情况，故每个位置唯一属于 P 或 N。归纳同时构造了所需确定性策略。按秩从小到大处理位置，便得到从终端向后分类的算法。证毕。

#### 1.2 后向归纳的实际含义

若位置图已经显式给出，可按逆拓扑顺序执行：先标记所有终端为 P；若某位置有 P 后继则标为 N，否则在其所有后继均已标记后标为 P。有限性保证过程结束，终止性保证秩递归没有循环。

但“可以有限求值”不等于“在输入规则规模下高效”。若位置图需要指数级状态才能显式展开，后向归纳仍可能极其昂贵；本章不作多项式时间承诺。

### 2. Bouton 的 Nim 定理

#### 2.1 Nim 与二进制异或

Nim 位置写为 \((a_1,\ldots,a_k)\)，每堆大小是非负整数。一步恰选一堆 \(a_i>0\)，把它变为任意 \(b_i\) 满足 \(0\leq b_i<a_i\)，其余堆不变。采用正规玩法。

把非负整数写成二进制，逐位异或得到 Nim 和：

\[
x=a_1\oplus a_2\oplus\cdots\oplus a_k.
\]

异或满足交换律、结合律、\(u\oplus0=u\) 与 \(u\oplus u=0\)；这些性质逐位检查即可。特别地，把一堆从 \(a_i\) 改为 \(b_i\) 后，新 Nim 和为

\[
x'=x\oplus a_i\oplus b_i.
\]

#### 2.2 定理 D3-B：Bouton 定理

**定理 D3-B（Bouton 1901–1902 卷期记录 [P1]）。** 对正规玩法 Nim 位置 \((a_1,\ldots,a_k)\)，令 \(x=a_1\oplus\cdots\oplus a_k\)。则

\[
(a_1,\ldots,a_k)\in P
\quad\Longleftrightarrow\quad
x=0,
\]

以及

\[
(a_1,\ldots,a_k)\in N
\quad\Longleftrightarrow\quad
x\neq0.
\]

若 \(x\neq0\)，还存在一个显式获胜行动：取 \(x\) 的最高二进制 1 位 \(h\)，选择某堆 \(a_i\) 使 \(a_i\) 在 \(h\) 位为 1，并令

\[
b_i=a_i\oplus x.
\]

则 \(b_i<a_i\)，把 \(a_i\) 改为 \(b_i\) 是合法行动，且新位置 Nim 和为 0。

**证明。** 对石子总数作强归纳，并使用定理 D3-A。所有堆为空时，位置是终端且 Nim 和为 0，结论成立。

先设某位置的 \(x=0\)。任一合法行动把某堆 \(a_i\) 改为更小的 \(b_i\)。因为 \(a_i\neq b_i\)，新 Nim 和

\[
x'=0\oplus a_i\oplus b_i=a_i\oplus b_i\neq0.
\]

所以每个后继的 Nim 和都非零。后继的石子总数更少，由归纳假设它们全是 N 位；因此原位置的所有后继均为 N 位，原位置是 P 位。

再设 \(x\neq0\)，取最高 1 位 \(h\)。由于 \(x\) 在 \(h\) 位为 1，必有某堆 \(a_i\) 在该位也为 1。令 \(b_i=a_i\oplus x\)。高于 \(h\) 的各位中 \(x\) 全为 0，所以 \(b_i\) 与 \(a_i\) 相同；在 \(h\) 位，\(a_i\) 的 1 被改为 \(b_i\) 的 0；更低位不影响大小方向。因此 \(b_i<a_i\)，该行动合法。新 Nim 和为

\[
x'=x\oplus a_i\oplus(a_i\oplus x)=0.
\]

后继石子总数更少，由归纳假设该后继是 P 位，所以原位置是 N 位。两种情形覆盖了所有位置并与递归分类一致。证毕。

#### 2.3 获胜行动的计算例

对 \((3,5,2)\)，有

\[
3\oplus5\oplus2=4.
\]

最高 1 位是二进制的 4 位，堆 \(5\) 在该位为 1。计算

\[
5\oplus4=1<5,
\]

所以把第二堆从 5 取到 1，留下 \((3,1,2)\)。验证得

\[
3\oplus1\oplus2=0.
\]

这不是枚举所有行动后的偶然发现，而是定理证明给出的构造。

几个已有例子也因此统一：\((3,3)\) 的 Nim 和为 0，是 P 位；\((2,1)\) 的 Nim 和为 3，是 N 位，把 2 改为 1 即得到 \((1,1)\)；\((2,2,2)\) 的 Nim 和为 2，是 N 位，把任意一堆从 2 取到 0 即得到 \((2,2)\)。

#### 2.4 Bouton 定理的边界

Bouton 定理使用正规玩法。misère Nim 的 \((1,1)\) 仍有 \(1\oplus1=0\)，但当前行动者取完一堆后，对方若取完最后一堆即按 misère 规则失败，所以初始当前行动者胜，位置是 N 位。异或判据不能在未更换定理的情况下直接搬入 misère。

定理也不直接给出本章后面的所有 Grundy 结论。它已经判定多堆 Nim 的 P／N 并构造获胜行动，但“任意多堆位置的 Grundy 值都等于 Nim 和”需要第四轮的析取和理论。

### 3. mex 与单个位置图的 Grundy 递归

#### 3.1 最小排除值

对非负整数的有限集合 \(S\subseteq\mathbb N_0\)，其**最小排除值**定义为

\[
\operatorname{mex}(S)=\min(\mathbb N_0\setminus S).
\]

例如

\[
\operatorname{mex}(\varnothing)=0,
\qquad
\operatorname{mex}(\{1,2\})=0,
\qquad
\operatorname{mex}(\{0,2\})=1,
\qquad
\operatorname{mex}(\{0,1,2\})=3.
\]

有限性保证 \(\mathbb N_0\setminus S\) 非空，所以 mex 总存在。它读取的是集合中“从 0 起第一段连续非负整数之后的最小缺项”，不是最大值加 1；例如 \(\operatorname{mex}(\{0,2\})\) 等于 1 而非 3。

#### 3.2 Grundy 值递归

对有限、终止、无偏位置图，按秩递归定义

\[
g(p)=\operatorname{mex}\{g(q):q\in O(p)\}.
\]

因为所有后继秩更小，且每个位置的合法后继有限，所以该定义无循环且结果唯一。终端位置满足 \(g(p)=0\)。历史背景见 Grundy 1939 [P3]；本章只讨论**单个位置图**上的递归，尚未证明析取和的 SG 分解。

#### 3.3 命题 D3-C：零 Grundy 值判据

**命题 D3-C（Grundy 1939 [P3] 的理论背景；本章自足证明）。** 在上述有限无偏正规玩法模型中，

\[
g(p)=0\quad\Longleftrightarrow\quad p\in P,
\qquad
g(p)\neq0\quad\Longleftrightarrow\quad p\in N.
\]

**证明。** 对 \(\rho(p)\) 作强归纳。终端位置的 \(g(p)=0\) 且为 P 位，结论成立。

设所有后继都满足命题。由 mex 定义，\(g(p)=0\) 当且仅当 0 不在任何后继的 Grundy 值中，即没有任何后继 \(q\) 满足 \(g(q)=0\)。按归纳假设，这等价于没有 P 位后继。定理 D3-A 说明“没有 P 位后继”恰是 \(p\) 为 P 位的条件。因此 \(g(p)=0\) 与 \(p\in P\) 等价；另一等价由 P／N 的穷尽互斥立即得到。证毕。

#### 3.4 单堆 Nim 的 Grundy 值

**命题 D3-D（标准例；Grundy 1939 [P3] 的递归背景）。** 对单堆 Nim \(G_n\)，有

\[
g(G_n)=n.
\]

**证明。** 对 \(n\) 归纳。\(n=0\) 时，可选项集合为空，故 \(g(G_0)=\operatorname{mex}(\varnothing)=0\)。设对所有 \(k<n\) 都有 \(g(G_k)=k\)。由于 \(G_n\) 的可选项恰为 \(G_0,\ldots,G_{n-1}\)，得到

\[
g(G_n)=\operatorname{mex}\{0,1,\ldots,n-1\}=n.
\]

证毕。这是单堆位置图的计算，不预先引用第四轮的和分解公式。

### 4. 失效分析矩阵

| 越界方式 | 直接反例或缺失条件 | 正确处置 |
|---|---|---|
| 对有循环的位置图直接做秩递归 | 单位置自环允许无限对局，\(\rho\) 与 \(g\) 不能按本章有向无环图递归定义 | 进入 loopy 博弈的专门理论，不套用 D3-A |
| 对 misère 直接套 Bouton 零异或判据 | misère \((1,1)\) 的异或为 0，却是 N 位 | 更换终端赋值并重新分析，不能沿用 D3-B |
| 对有偏博弈只使用本章 P／N 二分 | Left 与 Right 可选项不同，必须记录各自行棋结果 | 第六轮使用有偏结果类与 Conway 框架 |
| 把单图 Grundy 递归当成已证明的和分解 | \(g(p)=\operatorname{mex}\{g(q)\}\) 本身没有涉及两个独立分量 | 第四轮另行证明 SG 定理后才可分解析取和 |
| 把有限可解等同于实际高效 | 显式状态数可能远大于规则描述长度 | 第八轮分开登记确定性与复杂度 |

### 5. 习题

**习题 D3-1。** 对每次可取 1 或 2 枚的单堆取子博弈，计算 \(n=0,1,2,3,4\) 时的 P／N 类型和 Grundy 值。要求先按后向归纳判型，再用 mex 复核。

**习题 D3-2。** 延续习题 D3-1，证明该取子博弈对所有 \(n\geq0\) 都有

\[
g(n)=n\bmod3,
\]

并判定哪些 \(n\) 是 P 位。

**习题 D3-3。** 用 Bouton 定理分别判定 \((3,5,6)\) 与 \((3,5,2)\) 的类型；对后者给出并验证一个获胜行动。

**习题 D3-4。** 对正规 Nim 位置 \((7,12,5)\)，计算 Nim 和，并利用最高 1 位构造一个进入 P 位的行动。

**习题 D3-5。** 回答两个边界问题：  
（a）为什么不能由“Bouton 定理使用异或”与“单堆 \(g(G_n)=n\)”直接宣称本章已经证明多堆 Grundy 值等于异或？  
（b）misère \((1,1)\) 是否反驳了 Bouton 定理？说明理由。

### 6. 习题解答

**解 D3-1。** 终端 \(n=0\) 为 P 位且 \(g(0)=0\)。其余按递增 \(n\) 计算：

| \(n\) | 合法后继 | 后向归纳类型 | mex 计算 | \(g(n)\) |
|---:|---|---|---|---:|
| 0 | 无 | P | \(\operatorname{mex}(\varnothing)=0\) | 0 |
| 1 | 0 | 有 P 后继，故 N | \(\operatorname{mex}\{0\}=1\) | 1 |
| 2 | 1，0 | 有 P 后继，故 N | \(\operatorname{mex}\{1,0\}=2\) | 2 |
| 3 | 2，1 | 两个后继均为 N，故 P | \(\operatorname{mex}\{2,1\}=0\) | 0 |
| 4 | 3，2 | 有 P 后继 3，故 N | \(\operatorname{mex}\{0,2\}=1\) | 1 |

两种计算在每个位置均一致，符合命题 D3-C。

**解 D3-2。** 对 \(n\) 作强归纳。\(n=0,1,2\) 时结论已由习题 D3-1 给出。设所有更小下标满足结论。对 \(n\geq3\)，后继为 \(n-1\) 与 \(n-2\)，其 Grundy 值按归纳假设分别是模 3 意义下的 \(n-1\) 与 \(n-2\)。三个剩余类的顺序循环，因此这两个值恰是除 \(n\bmod3\) 外的另外两个剩余类，mex 必为 \(n\bmod3\)。于是

\[
n\in P
\quad\Longleftrightarrow\quad
g(n)=0
\quad\Longleftrightarrow\quad
3\mid n.
\]

**解 D3-3。** 对 \((3,5,6)\)，

\[
3\oplus5\oplus6=0,
\]

故为 P 位。对 \((3,5,2)\)，Nim 和为 4，故为 N 位；把第二堆从 5 改为 \(5\oplus4=1\)，得到 \((3,1,2)\)，其 Nim 和为 \(3\oplus1\oplus2=0\)，所以这是合法获胜行动。

**解 D3-4。** 计算得

\[
7\oplus12\oplus5=14.
\]

14 的最高 1 位是二进制的 8 位，堆 12 在该位为 1。令新堆大小为

\[
12\oplus14=2<12,
\]

所以把第二堆从 12 取到 2，留下 \((7,2,5)\)。验证得 \(7\oplus2\oplus5=0\)，故新位置为 P 位。

**解 D3-5。**  
（a）Bouton 定理在这里给出的是多堆 Nim 的 P／N 判据，单堆计算给出的是各自位置图的 mex 值。二者都没有单独证明“析取和的 Grundy 值可按分量值异或分解”。要得到多堆 Grundy 公式，必须证明第四轮的 SG 和分解或给出等价的另行证明。  
（b）不反驳。Bouton 定理明确采用正规玩法，而 misère \((1,1)\) 改换了终端胜负。该例只说明定理假设不可省略，不构成其适用范围内的反例。

### 7. 本轮接口

第三轮现已闭合后向归纳、有限确定性、Bouton Nim、单图 mex 与 Grundy 零值判据。第四轮将定义适用于和分解的博弈等价，并证明 Sprague–Grundy 定理；在此之前，不把 \(g(G+H)=g(G)\oplus g(H)\) 写成已获证明的公式。

有限实例与获胜行动可由[《核心定理 I 验证记录》](../验证·Verification/核心定理%20I%20验证记录·Core%20Theorems%20I%20Verification%20Log.md)中的程序独立复算。

# English Version

## 0. Scope and Prerequisites

This chapter belongs to Round 3 of B1. Except in explicitly marked counterexamples, every theorem is stated for the **finite, terminating, impartial, normal-play** model. Round 2 defined positions, legal options, P-/N-positions, position rank \(\rho\), and disjunctive sums. The present chapter first proves exhaustiveness and mutual exclusivity of P and N, removing that definitional gap from subsequent recursive classification.

Historical and theoretical background appears in Zermelo 1913 [P4], Schwalbe–Walker 2001 [T7], Bouton with volume dating 1901–1902 [P1], Grundy 1939 [P3], and Albert–Nowakowski–Wolfe 2019 [T2] and Siegel 2013 [T6]. Full bibliographic details appear in [*Monographs and Primary Sources*](../专著与原始文献·Monographs%20and%20Primary%20Sources.md). All proofs here are written out directly. “Zermelo-type” denotes a modern finite determinacy specialization and does not assert that it is identical in wording to modern paraphrases of Zermelo's original paper.

## 1. Backward Induction and Finite Determinacy

### 1.1 Theorem D3-A: P/N Recursion and Winning Strategies

**Theorem D3-A (Zermelo-type finite determinacy; primary historical source [P4], historical calibration [T7]).** For every finite, terminating, impartial, normal-play position \(p\), the following conclusions hold:

1. \(p\) is exactly one of a P-position and an N-position;
2. If \(p\) is terminal, then \(p\) is a P-position;
3. If \(p\) is nonterminal, then
   \[
   p\in N\quad\Longleftrightarrow\quad\exists q\in O(p),\ q\in P;
   \]
4. Equivalently,
   \[
   p\in P\quad\Longleftrightarrow\quad\forall q\in O(p),\ q\in N;
   \]
5. The winning player has a deterministic winning strategy, obtainable by classifying positions backward from terminal positions to the initial position.

**Proof.** Use strong induction on position rank \(\rho(p)\). By Proposition D2-A, rank is well-defined and every successor has strictly smaller rank.

When \(\rho(p)=0\), the position \(p\) has no legal move. The player to move loses immediately under normal play, so \(p\) is a P-position and not an N-position.

Assume that every position of rank smaller than \(\rho(p)\) has already been uniquely classified and equipped with the corresponding winning strategy. If some \(q\in O(p)\) is a P-position, the current player moves to \(q\). The opponent then becomes the player to move at \(q\), while the original current player is the opponent. By the definition of a P-position and the induction hypothesis, the original current player can use the winning strategy from \(q\), so \(p\) is an N-position.

If no P-position successor exists, the induction hypothesis and its exhaustive classification force every \(q\in O(p)\) to be an N-position. Whichever \(q\) the current player chooses, the opponent becomes the player to move at \(q\) and has a winning strategy. Splicing these strategies together after the current player's first move gives the opponent a winning strategy from \(p\), so \(p\) is a P-position.

The two cases are mutually exclusive and exhaust the alternatives between having and lacking a P-position successor. Hence every position belongs uniquely to P or N. The induction simultaneously constructs the required deterministic strategies. Processing positions in increasing order of rank gives the backward classification algorithm starting from terminal positions. This completes the proof.

### 1.2 Practical Meaning of Backward Induction

If the position graph is explicitly available, process it in reverse topological order: first label every terminal position P; label a position N if it has a P successor, and otherwise label it P once all its successors have been labelled. Finiteness makes the process terminate, and termination prevents cycles in the rank recursion.

However, “finitely computable” does not mean “efficient in the size of the rules input.” If explicit expansion of the position graph requires exponentially many states, backward induction may still be extremely expensive. This chapter makes no polynomial-time promise.

## 2. Bouton's Nim Theorem

### 2.1 Nim and Binary XOR

Write a Nim position as \((a_1,\ldots,a_k)\), where every pile size is a nonnegative integer. A move selects one pile \(a_i>0\) and replaces it by any \(b_i\) with \(0\leq b_i<a_i\), leaving every other pile unchanged. Normal play is used.

Write nonnegative integers in binary and take bitwise XOR to obtain the nim-sum:

\[
x=a_1\oplus a_2\oplus\cdots\oplus a_k.
\]

XOR is commutative and associative and satisfies \(u\oplus0=u\) and \(u\oplus u=0\); these properties can be checked bit by bit. In particular, after one pile changes from \(a_i\) to \(b_i\), the new nim-sum is

\[
x'=x\oplus a_i\oplus b_i.
\]

### 2.2 Theorem D3-B: Bouton's Theorem

**Theorem D3-B (Bouton, volume dating 1901–1902 [P1]).** For a normal-play Nim position \((a_1,\ldots,a_k)\), let \(x=a_1\oplus\cdots\oplus a_k\). Then

\[
(a_1,\ldots,a_k)\in P
\quad\Longleftrightarrow\quad
x=0,
\]

and

\[
(a_1,\ldots,a_k)\in N
\quad\Longleftrightarrow\quad
x\neq0.
\]

If \(x\neq0\), there is also an explicit winning move. Take the highest binary 1-bit \(h\) of \(x\), choose a pile \(a_i\) such that \(a_i\) has bit 1 at \(h\), and set

\[
b_i=a_i\oplus x.
\]

Then \(b_i<a_i\), replacing \(a_i\) by \(b_i\) is legal, and the new position has nim-sum 0.

**Proof.** Use strong induction on the total number of stones and Theorem D3-A. When all piles are empty, the position is terminal and has nim-sum 0, so the conclusion holds.

Suppose first that a position has \(x=0\). Any legal move replaces some pile \(a_i\) by a smaller \(b_i\). Since \(a_i\neq b_i\), the new nim-sum is

\[
x'=0\oplus a_i\oplus b_i=a_i\oplus b_i\neq0.
\]

Thus every successor has nonzero nim-sum. Each successor has fewer stones, so by the induction hypothesis all successors are N-positions. Therefore every successor of the original position is an N-position, and the original position is a P-position.

Suppose now that \(x\neq0\), and take its highest 1-bit \(h\). Since \(x\) has bit 1 at \(h\), some pile \(a_i\) must also have bit 1 there. Set \(b_i=a_i\oplus x\). At every position above \(h\), the bits of \(x\) are 0, so \(b_i\) agrees with \(a_i\); at \(h\), the 1 in \(a_i\) becomes 0 in \(b_i\); lower bits do not reverse the resulting inequality. Hence \(b_i<a_i\), and the move is legal. The new nim-sum is

\[
x'=x\oplus a_i\oplus(a_i\oplus x)=0.
\]

The successor has fewer stones and is therefore a P-position by the induction hypothesis, so the original position is an N-position. The two cases cover all positions and agree with recursive classification. This completes the proof.

### 2.3 Computing a Winning Move

For \((3,5,2)\),

\[
3\oplus5\oplus2=4.
\]

The highest 1-bit is the binary 4-bit, and the pile of \(5\) has bit 1 there. Compute

\[
5\oplus4=1<5,
\]

so reduce the second pile from 5 to 1, leaving \((3,1,2)\). Verification gives

\[
3\oplus1\oplus2=0.
\]

This is not an accident discovered by enumerating every move; it is the construction supplied by the proof.

Several earlier examples are thereby unified. \((3,3)\) has nim-sum 0 and is a P-position. \((2,1)\) has nim-sum 3 and is an N-position; changing 2 to 1 gives \((1,1)\). \((2,2,2)\) has nim-sum 2 and is an N-position; reducing any pile from 2 to 0 gives \((2,2)\).

### 2.4 Boundary of Bouton's Theorem

Bouton's theorem uses normal play. Misère Nim at \((1,1)\) still has \(1\oplus1=0\), but after the current player empties one pile, the opponent loses under the misère rule if they empty the last pile. Thus the initial current player wins and the position is an N-position. The XOR criterion cannot be transported into misère play without replacing the theorem.

Nor does the theorem directly supply every later Grundy conclusion. It determines P/N for multi-pile Nim and constructs a winning move, but the assertion that every multi-pile position's Grundy value equals its nim-sum requires the disjunctive-sum theory of Round 4.

## 3. Mex and Grundy Recursion on a Single Position Graph

### 3.1 Minimum Excluded Value

For a finite set \(S\subseteq\mathbb N_0\) of nonnegative integers, its **minimum excluded value** is defined by

\[
\operatorname{mex}(S)=\min(\mathbb N_0\setminus S).
\]

For example,

\[
\operatorname{mex}(\varnothing)=0,
\qquad
\operatorname{mex}(\{1,2\})=0,
\qquad
\operatorname{mex}(\{0,2\})=1,
\qquad
\operatorname{mex}(\{0,1,2\})=3.
\]

Finiteness makes \(\mathbb N_0\setminus S\) nonempty, so mex always exists. It is the first missing nonnegative integer after the initial consecutive segment present in the set, not the maximum plus one; for instance, \(\operatorname{mex}(\{0,2\})\) is 1 rather than 3.

### 3.2 Recursive Grundy Values

On a finite, terminating, impartial position graph, define recursively by rank

\[
g(p)=\operatorname{mex}\{g(q):q\in O(p)\}.
\]

Every successor has smaller rank, and every position has finitely many legal successors, so the definition is noncircular and gives a unique result. A terminal position satisfies \(g(p)=0\). See Grundy 1939 [P3] for historical background. This chapter considers recursion on a **single position graph** only and has not yet proved SG decomposition for disjunctive sums.

### 3.3 Proposition D3-C: The Zero Grundy Value Criterion

**Proposition D3-C (theoretical background in Grundy 1939 [P3]; self-contained proof here).** In the finite impartial normal-play model above,

\[
g(p)=0\quad\Longleftrightarrow\quad p\in P,
\qquad
g(p)\neq0\quad\Longleftrightarrow\quad p\in N.
\]

**Proof.** Use strong induction on \(\rho(p)\). A terminal position has \(g(p)=0\) and is a P-position, so the claim holds.

Assume that the proposition holds for every successor. By the definition of mex, \(g(p)=0\) exactly when 0 is absent from every successor's Grundy value, meaning that no successor \(q\) satisfies \(g(q)=0\). By the induction hypothesis, this is equivalent to there being no P-position successor. Theorem D3-A states that having no P-position successor is exactly the condition for \(p\) to be a P-position. Hence \(g(p)=0\) is equivalent to \(p\in P\); the other equivalence follows immediately from exhaustive and mutually exclusive P/N classification. This completes the proof.

### 3.4 Grundy Value of a One-Pile Nim Game

**Proposition D3-D (standard example; recursive background in Grundy 1939 [P3]).** For one-pile Nim \(G_n\),

\[
g(G_n)=n.
\]

**Proof.** Induct on \(n\). For \(n=0\), the option set is empty, so \(g(G_0)=\operatorname{mex}(\varnothing)=0\). Assume that \(g(G_k)=k\) for every \(k<n\). Since the options of \(G_n\) are exactly \(G_0,\ldots,G_{n-1}\),

\[
g(G_n)=\operatorname{mex}\{0,1,\ldots,n-1\}=n.
\]

This completes the proof. It is a computation on a one-pile position graph and does not invoke the sum-decomposition formula of Round 4 in advance.

## 4. Failure-Analysis Matrix

| Out-of-scope use | Direct counterexample or missing condition | Correct treatment |
|---|---|---|
| Applying rank recursion directly to a cyclic position graph | A one-position self-loop permits infinite play, and neither \(\rho\) nor \(g\) can be defined by this chapter's directed-acyclic recursion | Use a dedicated theory of loopy games rather than D3-A |
| Applying Bouton's zero-XOR criterion directly to misère play | Misère \((1,1)\) has XOR 0 but is an N-position | Change the terminal assignment and perform a new analysis instead of using D3-B |
| Using only this chapter's P/N dichotomy for partizan games | Left and Right have different options, so each player's result must be recorded | Use partizan outcome classes and the Conway framework in Round 6 |
| Treating Grundy recursion on one graph as a proved sum decomposition | \(g(p)=\operatorname{mex}\{g(q)\}\) itself says nothing about two independent components | Prove the SG theorem separately in Round 4 before decomposing disjunctive sums |
| Equating finite solvability with practical efficiency | The explicit state count may be vastly larger than the rule-description length | Register determinacy and complexity separately in Round 8 |

## 5. Exercises

**Exercise D3-1.** For the one-pile subtraction game in which a move removes 1 or 2 stones, compute the P/N type and Grundy value for \(n=0,1,2,3,4\). First classify by backward induction, and then cross-check with mex.

**Exercise D3-2.** Continuing Exercise D3-1, prove that for every \(n\geq0\), this subtraction game satisfies

\[
g(n)=n\bmod3,
\]

and determine which \(n\) are P-positions.

**Exercise D3-3.** Use Bouton's theorem to classify \((3,5,6)\) and \((3,5,2)\). For the latter, give and verify a winning move.

**Exercise D3-4.** For the normal-play Nim position \((7,12,5)\), compute the nim-sum and use its highest 1-bit to construct a move into a P-position.

**Exercise D3-5.** Answer two boundary questions:  
(a) Why do “Bouton's theorem uses XOR” and “one-pile \(g(G_n)=n\)” not justify declaring that this chapter has already proved that multi-pile Grundy values equal XOR?  
(b) Does misère \((1,1)\) refute Bouton's theorem? Explain.

## 6. Solutions

**Solution D3-1.** The terminal position \(n=0\) is a P-position and \(g(0)=0\). Compute the rest in increasing order of \(n\):

| \(n\) | Legal successors | Backward-induction type | Mex computation | \(g(n)\) |
|---:|---|---|---|---:|
| 0 | None | P | \(\operatorname{mex}(\varnothing)=0\) | 0 |
| 1 | 0 | Has a P successor, hence N | \(\operatorname{mex}\{0\}=1\) | 1 |
| 2 | 1, 0 | Has a P successor, hence N | \(\operatorname{mex}\{1,0\}=2\) | 2 |
| 3 | 2, 1 | Both successors are N, hence P | \(\operatorname{mex}\{2,1\}=0\) | 0 |
| 4 | 3, 2 | Has P successor 3, hence N | \(\operatorname{mex}\{0,2\}=1\) | 1 |

The two computations agree at every position, as required by Proposition D3-C.

**Solution D3-2.** Use strong induction on \(n\). The cases \(n=0,1,2\) are already given by Exercise D3-1. Assume the claim for every smaller index. For \(n\geq3\), the successors are \(n-1\) and \(n-2\), whose Grundy values are respectively \(n-1\) and \(n-2\) modulo 3 by the induction hypothesis. The three residue classes occur cyclically, so these two values are exactly the two residue classes other than \(n\bmod3\), and their mex must be \(n\bmod3\). Consequently,

\[
n\in P
\quad\Longleftrightarrow\quad
g(n)=0
\quad\Longleftrightarrow\quad
3\mid n.
\]

**Solution D3-3.** For \((3,5,6)\),

\[
3\oplus5\oplus6=0,
\]

so it is a P-position. For \((3,5,2)\), the nim-sum is 4, so it is an N-position. Reducing the second pile from 5 to \(5\oplus4=1\) gives \((3,1,2)\), whose nim-sum is \(3\oplus1\oplus2=0\), so this is a legal winning move.

**Solution D3-4.** Compute

\[
7\oplus12\oplus5=14.
\]

The highest 1-bit of 14 is the binary 8-bit, and the pile of 12 has bit 1 there. The new pile size is

\[
12\oplus14=2<12,
\]

so reduce the second pile from 12 to 2, leaving \((7,2,5)\). Since \(7\oplus2\oplus5=0\), the new position is a P-position.

**Solution D3-5.**  
(a) Here Bouton's theorem supplies a P/N criterion for multi-pile Nim, while the one-pile computation supplies mex values on separate position graphs. Neither statement alone proves that the Grundy value of a disjunctive sum decomposes as the XOR of component values. Obtaining the multi-pile Grundy formula requires the SG sum decomposition proved in Round 4 or a separate equivalent proof.  
(b) No. Bouton's theorem explicitly assumes normal play, whereas misère \((1,1)\) changes the terminal winning assignment. The example shows only that the hypothesis is indispensable; it is not a counterexample within the theorem's scope.

## 7. Interface to the Next Round

Round 3 has now completed backward induction, finite determinacy, Bouton Nim, single-graph mex, and the zero Grundy value criterion. Round 4 will define the game equivalence appropriate to sum decomposition and prove the Sprague–Grundy theorem. Until then, \(g(G+H)=g(G)\oplus g(H)\) is not presented as an already proved formula.

The finite instances and winning moves can be independently recomputed using the program accompanying the [*Core Theorems I Verification Log*](../验证·Verification/核心定理%20I%20验证记录·Core%20Theorems%20I%20Verification%20Log.md).
