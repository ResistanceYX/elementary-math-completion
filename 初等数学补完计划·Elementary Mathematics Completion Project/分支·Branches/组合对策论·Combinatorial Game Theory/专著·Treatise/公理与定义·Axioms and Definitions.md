# 公理与定义·Axioms and Definitions

## 中文版

### 0. 文档状态与适用范围

本文件是 B1《组合对策论·Combinatorial Game Theory》专著的第 2 轮单元。它把第 1 轮镜像策略使用的直觉术语改写为可复核的形式定义，并为第三轮后向归纳、Nim 与 mex 做准备。

“公理”在本章指**模型公设**，不是集合论或逻辑学意义上的基础公理。本章不讨论这些公设的独立性、相容性或完备性。默认模型仍是二人、零和、完全信息、轮流行动、无随机、无同时行动、有限且终止的组合博弈。无偏正规玩法是前三轮的核心；有偏与 misère 只用于说明定义边界。

术语背景参照 Albert、Nowakowski、Wolfe 2019 [T2]，Berlekamp、Conway、Guy 第二版 2001–2004 [T4]，以及 Siegel 2013 [T6]。完整书目信息见[《专著与原始文献》](../专著与原始文献·Monographs%20and%20Primary%20Sources.md)。本章证明均为自足的形式化推导，不声称这些标准事实具有新的历史优先权。

### 1. 模型公设

| 编号 | 公设 | 形式含义 |
|---|---|---|
| D2-A1 | 两名玩家 | 玩家记为 Left 与 Right；无偏情形也可称先手、后手。每次恰由一人行动，行动后交给对方。 |
| D2-A2 | 完全信息与确定性 | 规则、当前位置及历史对双方公开；合法行动由位置和行动者确定，不含隐藏信息、随机结果或同时行动。 |
| D2-A3 | 位置与合法可选项 | 每个位置 \(p\) 对玩家 \(i\) 给出可选项集合 \(O_i(p)\)；每个可选项都是一次合法行动后的位置。 |
| D2-A4 | 有限可达性 | 从所讨论的初始位置出发，可达的位置与“轮到谁行动”的状态总数有限。 |
| D2-A5 | 终止性 | 不存在无限合法对局。有限可达性本身不排除循环，必须与终止性分开陈述。 |
| D2-A6 | 默认正规玩法 | 若玩家 \(i\) 轮到行动且 \(O_i(p)=\varnothing\)，则 \(i\) 负，对方胜。misère 是显式替换本公设的变体，不与正规玩法混用。 |

无偏性不是整个 B1 的永久公设，而是一个可检查的结构条件。若对所有 \(p\) 都有

\[
O_L(p)=O_R(p)
\]

则称博弈**无偏**，并把共同集合简记为 \(O(p)\)。允许 \(O_L\) 与 \(O_R\) 不同的框架称为**有偏框架**；若至少一个位置确实不同，则称**严格有偏**。因此，无偏博弈可以嵌入有偏框架，但“严格有偏”与“无偏”互斥。

### 2. 位置、状态、历史与策略

#### 2.1 位置与对局状态

**位置**记录仍会影响未来行动的全部规则信息，例如每堆石子数、图上的残留边及共享额度。**对局状态**还须记录轮到谁行动，可写为 \((p,i)\)，其中 \(i\in\{L,R\}\)。

若 \(q\in O_i(p)\)，则状态转移为

\[
(p,i)\longrightarrow(q,\bar i),
\]

其中 \(\bar i\) 表示对方。对同一位置 \(p\)，轮到 Left 与轮到 Right 是两个不同状态；在有偏博弈中尤其不能省略这一信息。

若 \(O_i(p)=\varnothing\)，称 \(p\) 是**玩家 \(i\) 行动时的终端位置**。即便对方在自己的回合可能有行动，也不能让当前玩家越过“无行动”的终端判定。若 \(O_L(p)=O_R(p)=\varnothing\)，称为绝对终端位置。

#### 2.2 历史与合法对局

从初始状态 \((p_0,i_0)\) 出发，一段历史是有限状态序列

\[
(p_0,i_0),(p_1,i_1),\ldots,(p_k,i_k),
\]

其中每一步都满足上述状态转移规则。若最后一个玩家无合法行动，历史在该终端状态结束。由于默认排除无限对局，本章不讨论无限历史的胜负赋值。

#### 2.3 纯策略与获胜策略

玩家 \(i\) 的**确定性纯策略**是一个规则：每当一段尚未结束的历史轮到 \(i\) 行动，就为 \(i\) 指定一个合法可选项。若策略只依赖当前状态而不依赖更早历史，称为**位置策略**；一般定义允许依赖历史，以免预先排除镜像等需要回应上一步的策略。

正规玩法下，若玩家 \(i\) 固定某策略后，无论对方如何选择，对局最终都以对方无合法行动而结束，则称该策略为 \(i\) 的**获胜策略**。misère 玩法只替换终端胜负，不改变“策略必须对所有对方选择有效”的要求。

#### 2.4 P 位与 N 位

- **N 位（先手胜位）**：当前轮到行动的玩家具有获胜策略。
- **P 位（后手胜位）**：从该位置继续时，当前行动者的对方具有获胜策略。

正规玩法中，终端位置是 P 位，因为当前行动者已经失败。misère 中，终端位置是 N 位，因为当前行动者已经获胜。

本轮只给出这两个概念的策略定义，**不把“每个位置必为且仅为 P 或 N”当作无证明前提**。有限无偏正规博弈中二者的穷尽性与互斥性，将由第三轮的后向归纳证明。

### 3. 有限终止无偏博弈的秩

#### 3.1 位置图

无偏博弈的位置图以位置为顶点，以 \(p\to q\) 表示 \(q\in O(p)\)。有限可达性给出有限顶点集，终止性排除无限路径。因为无偏行动不依赖行动者，若一条对局再次到达先前位置，循环段便可无限重复，与终止性矛盾。因此位置图是有向无环图。

#### 3.2 命题 D2-A：有限步数界与秩

**命题 D2-A（标准事实；背景见 Albert–Nowakowski–Wolfe 2019 [T2]、Siegel 2013 [T6]）。** 若有限无偏博弈从初始位置起共有 \(m\) 个可达位置且保证终止，则任意对局至多含 \(m-1\) 次行动，并可递归定义位置秩

\[
\rho(p)=
\begin{cases}
0,&O(p)=\varnothing,\\[2pt]
1+\displaystyle\max_{q\in O(p)}\rho(q),&O(p)\neq\varnothing.
\end{cases}
\]

\(\rho(p)\) 等于从 \(p\) 出发的最长合法对局所含行动数。

**证明。** 一条对局若含 \(m\) 次或更多行动，其位置序列便至少含 \(m+1\) 项；由于只有 \(m\) 个可达位置，由抽屉原理必有位置重复。无偏性保证重复位置的后续合法行动不因行动者改变，因此两段相同位置之间的行动序列可以不断重复，形成无限合法对局，矛盾。故行动数至多 \(m-1\)，位置图无环。

在有向无环图上，所有后继都严格靠近终端，故可按逆拓扑顺序计算 \(\rho\)：终端秩为 0，非终端秩为最大后继秩加 1。沿最长后继链可达此值，且任何对局都不能超过该值，所以 \(\rho(p)\) 恰为最长对局长度。证毕。

**注意。** 秩是最长可能对局的图论高度，不表示双方一定愿意走这么久，也不等于最优策略下的实际行动数。

#### 3.3 单堆 Nim 的秩

设 \(G_n\) 为一堆 \(n\) 枚石子的 Nim，每次可取走任意正整数枚。其可选项为 \(G_0,G_1,\ldots,G_{n-1}\)。一方面，每次只取 1 枚可产生恰含 \(n\) 次行动的对局；另一方面，每次至少取 1 枚，故不可能超过 \(n\) 次。因此

\[
\rho(G_n)=n.
\]

#### 3.4 有限性为何不可省略

仅要求“没有无限对局”并不能保证统一的有限步数上界。考虑一个根位置，对每个正整数 \(n\) 都有一条通向长度为 \(n\) 的有限链的选择。每条对局都终止，但根位置有无限多个可选项，且对局长度没有共同上界。该对象同时违反有限可达性，不在 D2-A 的适用范围内。

### 4. 析取和与独立性

#### 4.1 定义

两个博弈 \(G,H\) 的**析取和**记为 \(G+H\)。对玩家 \(i\in\{L,R\}\)，其可选项定义为

\[
O_i(G+H)=
\{G'+H:G'\in O_i(G)\}
\;\cup\;
\{G+H':H'\in O_i(H)\}.
\]

也就是说，每步恰在一个分量中行动，另一个分量保持不动。无偏时删去下标 \(i\)。若当前玩家在两个分量中都没有可选项，则该玩家面对终端位置。

“独立”已经包含在这一定义中：一个分量的行动不得改变另一分量的可选项。若存在共享行动额度、跨分量资源或全局耦合规则，就必须把耦合写入整体位置，不能仍声称它是普通析取和。

#### 4.2 命题 D2-B：析取和保持有限终止性

**命题 D2-B（标准事实；背景见 Berlekamp–Conway–Guy 2001–2004 [T4]、Siegel 2013 [T6]）。** 若 \(G,H\) 都是有限、终止、无偏博弈，则 \(G+H\) 也有限且终止，且任意对局至多含

\[
\rho(G)+\rho(H)
\]

次行动。

**证明。** 可达位置都是 \(G\) 与 \(H\) 的可达位置所组成的有序对，故总数有限。定义非负整数测度

\[
\mu(g,h)=\rho(g)+\rho(h).
\]

若在 \(G\) 中行动至 \(g'\)，由秩的定义有 \(\rho(g')\leq\rho(g)-1\)，而另一分量的秩不变，所以 \(\mu\) 至少减少 1；在 \(H\) 中行动同理。非负整数不能无限严格下降，故对局必终止，且行动数至多等于初始测度 \(\rho(G)+\rho(H)\)。证毕。

本命题只讨论终止性，不依赖正规或 misère 的终端胜负赋值。它也不声称这个上界总能由双方实际走出；具体博弈是否达到上界须另行检查。

### 5. 同一位置、图同构与胜负相同

若存在位置集之间的双射，使 \(p\mapsto p'\) 时每个可选项也一一对应，并保持无偏行动或有偏行动的玩家标签，则称两个博弈图**同构**，记作 \(G\cong H\)。同构保持秩、终端结构和可执行的策略。

根位置胜负相同是更弱的陈述。记绝对终端 Nim 位置为 \(G_0\)，双堆位置 \((1,1)\) 为 \(G_1+G_1\)。二者在正规玩法下都是 P 位，但

\[
\rho(G_0)=0,
\qquad
\rho(G_1+G_1)=2,
\]

所以它们不可能图同构。尤其不能因为“都是 P 位”就写 \(G_0\cong G_1+G_1\)。后续用于 Sprague–Grundy 理论的博弈等价，以及有偏理论的 Conway 相等，都必须另行定义，不能与本节的图同构混用。

### 6. 基础习题

**习题 D2-1。** 判断下列对象分别满足或违反哪些模型条件：  
（a）有限双堆 Nim，正规玩法；  
（b）有限双堆 Nim，misère 玩法；  
（c）两个仅能由 Left 删除的标记，正规玩法；  
（d）只有一个位置且可行动回自身的无偏博弈。

**习题 D2-2。** 不调用任何 Nim 胜负定理，证明单堆 Nim 满足 \(\rho(G_n)=n\)，并给出从 \(G_4\) 出发的一条最长对局。

**习题 D2-3。** 将双堆 Nim 的 \((2,1)\) 视为有序对。列出全部直接可选项，并利用第 1 轮镜像定理证明 \((2,1)\) 是 N 位。

**习题 D2-4。** 正规玩法下，\(G_0\) 与 \(G_1+G_1\) 都是 P 位。为什么这仍不足以推出二者图同构？给出一个保持不变量的判别理由。

**习题 D2-5。** 对 \(G_2+G_3\) 应用命题 D2-B，给出最长对局的上界。这个上界能否达到？若能，描述一条达到上界的对局；若不能，说明原因。

### 7. 习题解答

**解 D2-1。**  
（a）满足 D2-A1—D2-A6，且无偏；  
（b）仍有限、终止、无偏，但用 misère 替换了 D2-A6，终端位置由当前行动者获胜；  
（c）满足有限、终止与正规玩法，但 Left 与 Right 的行动集合不同，属于严格有偏；  
（d）可以无偏且只有一个位置，却允许无限自环对局，违反 D2-A5，不能使用本章的有限秩或第 1 轮镜像获胜结论。

**解 D2-2。** 每次行动至少减少 1 枚石子，所以从 \(G_n\) 出发至多行动 \(n\) 次。每次恰取 1 枚，则依次得到 \(G_{n-1},G_{n-2},\ldots,G_0\)，恰行动 \(n\) 次。因此最长对局长度为 \(n\)，即 \(\rho(G_n)=n\)。从 \(G_4\) 出发的一条最长对局是 \(G_4\to G_3\to G_2\to G_1\to G_0\)。该论证只数行动，不判定胜负。

**解 D2-3。** 直接可选项为

\[
(0,1),\qquad(1,1),\qquad(2,0).
\]

前两项由第一堆分别取 2 枚或 1 枚得到，第三项由第二堆取完得到。选择 \((1,1)\) 后，对方面对的是两个相同独立分量；由第 1 轮镜像定理，\((1,1)\) 是 P 位。因此当前玩家存在一步进入 P 位的合法行动，\((2,1)\) 是 N 位。无需枚举所有后续对局。

**解 D2-4。** 图同构必须保持全部位置及行动结构，而不仅是根位置的 P／N 标签。\(G_0\) 的秩为 0，\(G_1+G_1\) 的秩为 2；秩是同构不变量，所以二者不同构。这正说明“根位置结果相同”“图同构”和以后定义的“博弈等价”必须分层。

**解 D2-5。** 由 \(\rho(G_2)=2\)、\(\rho(G_3)=3\)，命题 D2-B 给出至多 \(2+3=5\) 次行动。上界能够达到：双方每次都从某个尚未空的堆恰取 1 枚，直至五枚石子全部取完，就得到含 5 次行动的对局。因此对双堆 Nim，此例的最长对局恰为 5 步；这并不表示每个玩家都应采用该走法来争取获胜。

### 8. 本章边界与下一轮接口

本章没有证明后向归纳、Zermelo 型确定性、Bouton 定理、mex 或 Sprague–Grundy 定理。P／N 的穷尽互斥、递归胜负规则和最优策略存在性将在第三轮正式处理。秩只提供有限终止的度量，不提供胜负值；析取和的定义也不自动带来 Nim 和或 Conway 数。

本章定义与第 1 轮[镜像策略](方法目录·Method%20Catalog.md)一致：镜像定理所用的 \(G+G\) 现在有了明确的析取和含义，其终止性可由命题 D2-B 保证。有限实例复算见[《公理与定义验证记录》](../验证·Verification/公理与定义验证记录·Axioms%20and%20Definitions%20Verification%20Log.md)。

# English Version

## 0. Document Status and Scope

This is the Round 2 unit of the B1 treatise, *Combinatorial Game Theory*. It turns the intuitive terms used by mirror strategy in Round 1 into verifiable formal definitions and prepares for backward induction, Nim, and mex in Round 3.

Here “axioms” mean **modeling postulates**, not foundational axioms in set theory or logic. Their independence, consistency, and completeness are not under discussion. The default model remains a two-player, zero-sum, perfect-information combinatorial game with alternating moves, no chance, no simultaneous actions, finite reachability, and guaranteed termination. Impartial normal play is the core of the first three rounds; partizan and misère rules appear here only to delineate the definitions.

Terminological background follows Albert, Nowakowski, and Wolfe 2019 [T2], Berlekamp, Conway, and Guy, second edition, 2001–2004 [T4], and Siegel 2013 [T6]. Full bibliographic details appear in [*Monographs and Primary Sources*](../专著与原始文献·Monographs%20and%20Primary%20Sources.md). Every proof in this chapter is a self-contained formal argument; no new historical priority is claimed for these standard facts.

## 1. Modeling Postulates

| ID | Postulate | Formal meaning |
|---|---|---|
| D2-A1 | Two players | The players are called Left and Right; in the impartial case they may also be called first and second player. Exactly one player moves at a time, after which play passes to the opponent. |
| D2-A2 | Perfect information and determinism | The rules, current position, and history are public to both players. Legal moves are determined by the position and the player to move; there is no hidden information, random outcome, or simultaneous action. |
| D2-A3 | Positions and legal options | At each position \(p\), player \(i\) has an option set \(O_i(p)\); every option is the position after one legal move. |
| D2-A4 | Finite reachability | The positions reachable from the initial position, together with the states recording which player is to move, form a finite set. |
| D2-A5 | Termination | No infinite legal play exists. Finite reachability alone does not exclude cycles and must be stated separately from termination. |
| D2-A6 | Normal play by default | If player \(i\) is to move and \(O_i(p)=\varnothing\), then \(i\) loses and the opponent wins. Misère play explicitly replaces this postulate and is never mixed silently with normal play. |

Impartiality is not a permanent postulate for the whole of B1; it is a checkable structural condition. If

\[
O_L(p)=O_R(p)
\]

for every \(p\), the game is **impartial**, and the common set is denoted simply by \(O(p)\). A framework permitting \(O_L\) and \(O_R\) to differ is called **partizan**; if they differ at at least one position, the game is **strictly partizan**. Thus an impartial game can be embedded in the partizan framework, but “strictly partizan” and “impartial” are mutually exclusive.

## 2. Positions, States, Histories, and Strategies

### 2.1 Positions and Play States

A **position** records all rule information that can still affect future play, such as pile sizes, remaining edges on a graph, and a shared allowance. A **play state** must also record the player to move and may be written \((p,i)\), where \(i\in\{L,R\}\).

If \(q\in O_i(p)\), the state transition is

\[
(p,i)\longrightarrow(q,\bar i),
\]

where \(\bar i\) denotes the opponent. For the same position \(p\), Left to move and Right to move are different states; this information is particularly indispensable in partizan games.

If \(O_i(p)=\varnothing\), then \(p\) is a **terminal position for player \(i\) to move**. Even if the opponent would have options on their own turn, the current player cannot override the terminal verdict of having no move. If \(O_L(p)=O_R(p)=\varnothing\), the position is absolutely terminal.

### 2.2 Histories and Legal Plays

Starting from an initial state \((p_0,i_0)\), a history is a finite sequence of states

\[
(p_0,i_0),(p_1,i_1),\ldots,(p_k,i_k),
\]

in which every step obeys the transition rule above. If the last player has no legal move, the history ends at that terminal state. Since infinite plays are excluded by default, this chapter does not assign winning values to infinite histories.

### 2.3 Pure Strategies and Winning Strategies

A **deterministic pure strategy** for player \(i\) is a rule specifying a legal option for \(i\) whenever an unfinished history gives \(i\) the move. If the rule depends only on the current state and not on earlier history, it is a **positional strategy**. The general definition permits dependence on history so as not to exclude in advance response strategies such as mirroring.

Under normal play, a strategy for player \(i\) is a **winning strategy** if, whenever \(i\) follows it, every choice by the opponent leads to a finite play ending with the opponent unable to move. Misère play changes only the terminal winning assignment; a strategy must still work against every choice by the opponent.

### 2.4 P-Positions and N-Positions

- **N-position (next-player win)**: The player to move has a winning strategy.
- **P-position (previous-player win)**: In play continued from this position, the opponent of the player to move has a winning strategy.

Under normal play, a terminal position is a P-position because the player to move has already lost. Under misère play, it is an N-position because the player to move has already won.

This round supplies only the strategic definitions; it does **not** assume without proof that every position is one and only one of P and N. Exhaustiveness and mutual exclusivity in finite impartial normal-play games will be proved by backward induction in Round 3.

## 3. Rank in Finite Terminating Impartial Games

### 3.1 The Position Graph

The position graph of an impartial game has positions as vertices, and \(p\to q\) means \(q\in O(p)\). Finite reachability gives a finite vertex set, while termination excludes infinite paths. Since legal impartial moves do not depend on the player, if a play returns to an earlier position, the intervening cycle can be repeated indefinitely, contradicting termination. The position graph is therefore a directed acyclic graph.

### 3.2 Proposition D2-A: A Finite Bound and Rank

**Proposition D2-A (standard fact; background in Albert–Nowakowski–Wolfe 2019 [T2] and Siegel 2013 [T6]).** If a finite impartial game has \(m\) reachable positions from its initial position and is guaranteed to terminate, then every play contains at most \(m-1\) moves, and a position rank can be defined recursively by

\[
\rho(p)=
\begin{cases}
0,&O(p)=\varnothing,\\[2pt]
1+\displaystyle\max_{q\in O(p)}\rho(q),&O(p)\neq\varnothing.
\end{cases}
\]

Here \(\rho(p)\) equals the number of moves in a longest legal play from \(p\).

**Proof.** If a play contains \(m\) or more moves, its position sequence contains at least \(m+1\) entries. Since there are only \(m\) reachable positions, the pigeonhole principle forces a repeated position. Impartiality ensures that the options after the repeated position do not change with the player to move, so the sequence between the two occurrences can be repeated indefinitely, forming an infinite legal play and yielding a contradiction. Hence there are at most \(m-1\) moves, and the position graph is acyclic.

On a directed acyclic graph, every successor lies strictly closer to a terminal vertex. Thus \(\rho\) can be computed in reverse topological order: terminal vertices have rank 0, and every other vertex has rank one more than the maximum rank of its successors. A longest successor chain attains this value, and no play can exceed it, so \(\rho(p)\) is exactly the length of a longest play. This completes the proof.

**Caution.** Rank is the graph-theoretic height of a longest possible play. It does not mean that both players would choose to play that long, and it is not the number of moves forced under optimal play.

### 3.3 Rank of a One-Pile Nim Game

Let \(G_n\) be one Nim pile of \(n\) stones, where a move removes any positive number of stones. Its options are \(G_0,G_1,\ldots,G_{n-1}\). On the one hand, removing exactly one stone at each move produces a play of exactly \(n\) moves. On the other hand, every move removes at least one stone, so no play can contain more than \(n\) moves. Therefore

\[
\rho(G_n)=n.
\]

### 3.4 Why Finiteness Cannot Be Omitted

The absence of infinite plays alone does not imply a uniform finite bound on play length. Consider a root position having, for every positive integer \(n\), an option leading to a finite chain of length \(n\). Every individual play terminates, but the root has infinitely many options and there is no common bound on play length. This object also violates finite reachability and lies outside Proposition D2-A.

## 4. Disjunctive Sums and Independence

### 4.1 Definition

The **disjunctive sum** of two games \(G,H\) is denoted \(G+H\). For player \(i\in\{L,R\}\), its option set is defined by

\[
O_i(G+H)=
\{G'+H:G'\in O_i(G)\}
\;\cup\;
\{G+H':H'\in O_i(H)\}.
\]

Thus each move occurs in exactly one component and leaves the other unchanged. In the impartial case, omit the subscript \(i\). If the current player has no option in either component, that player faces a terminal position.

Independence is already part of this definition: a move in one component must not change the options of the other. A shared move allowance, cross-component resource, or global coupling rule must be incorporated into the overall position; the resulting object cannot still be called an ordinary disjunctive sum.

### 4.2 Proposition D2-B: Disjunctive Sums Preserve Finite Termination

**Proposition D2-B (standard fact; background in Berlekamp–Conway–Guy 2001–2004 [T4] and Siegel 2013 [T6]).** If \(G,H\) are finite, terminating, impartial games, then \(G+H\) is also finite and terminating, and every play contains at most

\[
\rho(G)+\rho(H)
\]

moves.

**Proof.** Every reachable position is an ordered pair consisting of a reachable position of \(G\) and one of \(H\), so the total number is finite. Define the nonnegative integer measure

\[
\mu(g,h)=\rho(g)+\rho(h).
\]

If a move in \(G\) leads to \(g'\), the definition of rank gives \(\rho(g')\leq\rho(g)-1\), while the rank of the other component is unchanged; hence \(\mu\) decreases by at least 1. The same argument applies to a move in \(H\). A nonnegative integer cannot strictly decrease forever. Play therefore terminates and contains at most the initial measure \(\rho(G)+\rho(H)\) moves. This completes the proof.

The proposition concerns termination only and is independent of the normal-play or misère terminal assignment. It also does not assert that the bound can always be realized by actual play; attainment must be checked for each particular game.

## 5. Identical Positions, Graph Isomorphism, and Equal Outcomes

Two game graphs are **isomorphic**, written \(G\cong H\), if there is a bijection between their position sets under which \(p\mapsto p'\) gives a one-to-one correspondence of all options and preserves the player labels of impartial or partizan moves. Isomorphism preserves rank, terminal structure, and executable strategies.

Having the same outcome at the root is a weaker statement. Let \(G_0\) be the absolutely terminal Nim position and let \(G_1+G_1\) be the two-pile position \((1,1)\). Both are P-positions under normal play, but

\[
\rho(G_0)=0,
\qquad
\rho(G_1+G_1)=2,
\]

so their graphs cannot be isomorphic. In particular, “both are P-positions” does not justify writing \(G_0\cong G_1+G_1\). The game equivalence used later in Sprague–Grundy theory and Conway equality in partizan theory require separate definitions and must not be conflated with graph isomorphism here.

## 6. Basic Exercises

**Exercise D2-1.** Determine which modeling conditions hold or fail for each object:  
(a) finite two-pile Nim under normal play;  
(b) finite two-pile Nim under misère play;  
(c) two markers that only Left may delete, under normal play;  
(d) an impartial game with one position and a legal move back to itself.

**Exercise D2-2.** Without invoking any winning theorem for Nim, prove that a one-pile Nim game satisfies \(\rho(G_n)=n\), and give a longest play from \(G_4\).

**Exercise D2-3.** Regard \((2,1)\) in two-pile Nim as an ordered pair. List all its immediate options, and use the Mirror Theorem from Round 1 to prove that \((2,1)\) is an N-position.

**Exercise D2-4.** Under normal play, both \(G_0\) and \(G_1+G_1\) are P-positions. Why is this insufficient to conclude that their graphs are isomorphic? Give a reason using a preserved invariant.

**Exercise D2-5.** Apply Proposition D2-B to \(G_2+G_3\) to obtain an upper bound on the longest play. Can this bound be attained? If so, describe a play attaining it; if not, explain why.

## 7. Solutions

**Solution D2-1.**  
(a) It satisfies D2-A1—D2-A6 and is impartial.  
(b) It remains finite, terminating, and impartial, but misère play replaces D2-A6, so the player to move at a terminal position wins.  
(c) It is finite, terminating, and normal-play, but Left and Right have different option sets, so it is strictly partizan.  
(d) It may be impartial and have only one position, yet the self-loop permits an infinite play. It violates D2-A5, so neither the finite rank from this chapter nor the winning conclusion of Round 1 mirroring may be used.

**Solution D2-2.** Every move removes at least one stone, so a play from \(G_n\) contains at most \(n\) moves. Removing exactly one stone each time produces \(G_{n-1},G_{n-2},\ldots,G_0\), using exactly \(n\) moves. Hence the longest play has length \(n\), that is, \(\rho(G_n)=n\). One longest play from \(G_4\) is \(G_4\to G_3\to G_2\to G_1\to G_0\). This argument counts moves only and determines no winner.

**Solution D2-3.** The immediate options are

\[
(0,1),\qquad(1,1),\qquad(2,0).
\]

The first two arise by removing 2 or 1 stones from the first pile, respectively, and the third by emptying the second pile. After the move to \((1,1)\), the opponent faces two identical independent components. By the Mirror Theorem from Round 1, \((1,1)\) is a P-position. Thus the current player has a legal move into a P-position, and \((2,1)\) is an N-position. There is no need to enumerate every continuation.

**Solution D2-4.** Graph isomorphism must preserve the entire position and move structure, not merely the root's P/N label. The rank of \(G_0\) is 0, while the rank of \(G_1+G_1\) is 2. Rank is an isomorphism invariant, so the two graphs are not isomorphic. This is precisely why “same root outcome,” “graph isomorphism,” and the later notion of “game equivalence” must be kept at separate levels.

**Solution D2-5.** Since \(\rho(G_2)=2\) and \(\rho(G_3)=3\), Proposition D2-B gives an upper bound of \(2+3=5\) moves. The bound is attainable: if each player removes exactly one stone from a nonempty pile on every move until all five stones are gone, the resulting play contains five moves. Hence the longest play in this instance of two-pile Nim has exactly five moves. This does not mean that either player should adopt that line when trying to win.

## 8. Boundary of This Chapter and the Interface to Round 3

This chapter has not proved backward induction, a Zermelo-type determinacy theorem, Bouton's theorem, mex, or the Sprague–Grundy theorem. Exhaustiveness and mutual exclusivity of P and N, recursive outcome computation, and the existence of optimal strategies are reserved for Round 3. Rank supplies a measure of finite termination, not a winning value; the definition of disjunctive sum likewise supplies neither nim-addition nor Conway numbers by itself.

The definitions here agree with [Mirror Strategy](方法目录·Method%20Catalog.md) from Round 1: the \(G+G\) used in the Mirror Theorem now has an explicit disjunctive-sum meaning, and its termination follows from Proposition D2-B. Finite recomputation appears in the [*Axioms and Definitions Verification Log*](../验证·Verification/公理与定义验证记录·Axioms%20and%20Definitions%20Verification%20Log.md).
