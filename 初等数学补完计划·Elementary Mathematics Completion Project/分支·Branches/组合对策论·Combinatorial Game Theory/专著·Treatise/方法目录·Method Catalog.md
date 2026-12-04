# 方法目录·Method Catalog

## 中文版

### 文档状态

本文件属于 B1《组合对策论·Combinatorial Game Theory》专著模块。当前版本包含第 1 轮完成的 M1“镜像策略”与第 5 轮完成的 M2“配对策略”、M3“策略窃取”、M4“权重／势函数”。M1 保持原有正规无偏模型；M2、M3 使用明确另行定义的强位置博弈模型；M4 分别处理终止性与胜负权重。各单元闭合不表示整个方法目录或整支 B1 已经完工。术语与范围遵循《施工校准与勘误》，尤其是 B1-E05 的模型分离要求；文献键见[《专著与原始文献》](../专著与原始文献·Monographs%20and%20Primary%20Sources.md)。

### M1　镜像策略·Mirror Strategy

#### M1.1　方法陈述

**适用模型。** 本节只讨论二人轮流行动、完全信息、无随机、有限且终止的无偏博弈，采用正规玩法：无法行动者负。一个位置若轮到行动者在对手最优应对下必败，称为 **P 位（后手胜位）**；若轮到行动者存在获胜策略，称为 **N 位（先手胜位）**。

**析取和。** 在 \(G+H\) 中，行动者恰选一个尚有合法行动的分量行动，另一分量不动。两个分量必须独立：在一个分量中行动，不得消耗或改变另一个分量的行动权利。

**定理 M1（镜像定理）。** 若 \(G\) 是有限、终止、无偏、正规玩法博弈，则

\[
G+G
\]

是 P 位。后手的获胜策略是：每当先手在一个分量中行动，后手就在另一个分量中作出完全相同的行动。

**证明。** 初始位置为 \(G+G\)。若在某一时刻轮到先手行动，且位置为 \(H+H\)，则有两种情形：

1. 若 \(H\) 没有合法行动，则 \(H+H\) 也没有合法行动，先手按正规玩法立即失败。
2. 若先手能把某个 \(H\) 变为 \(H'\)，则行动前另一个分量也是同一个 \(H\)。无偏性保证双方具有相同的局部行动集合，独立性保证该行动在另一分量中仍然合法。后手在另一分量执行 \(H\to H'\)，得到 \(H'+H'\)。

因此，每次后手回应后都恢复两个相同分量的形式，且下一次仍由先手先行动。镜像回应不会因“另一个分量没有这一步”而中断。有限终止性排除了无限重复，所以对局最终到达无合法行动的位置；该位置总是在后手完成最后一次回应后交给先手，故先手无法行动并失败。证毕。

**操作清单。** 实际使用时只保留一个不变量：

> 在后手每次行动之前，不需要对称；在后手每次行动之后，必须重新得到 \(H+H\)。

更具体地：

1. 等先手在某一分量行动；
2. 找出另一分量中与之相同的行动；
3. 执行该行动并检查两个分量再次相同；
4. 重复，直至先手面对终端位置。

本节证明完全由合法性和终止性推出，**不需要** Bouton 定理、Nim 和或 Sprague–Grundy 函数。Nim 的一般理论见原典 [P1]，理论背景可参照 [T2]、[T4]、[T6]，但它们不是本证明的隐藏前提。

#### M1.2　经典例题：双堆 Nim

**规则。** 两堆石子，双方轮流从恰一堆中取走任意正整数枚石子；可以一次取完一堆。无法行动者负。以 \((a,b)\) 表示两堆当前的石子数，顺序不影响位置。

**结论。** 对任意 \(n\geq 0\)，\((n,n)\) 都是 P 位。单堆 \(n\) 枚石子的 Nim 记作 \(G_n\)，则 \((n,n)\) 正是 \(G_n+G_n\)，直接适用定理 M1。

**应对公式。** 若先手把一堆从 \(n\) 枚变为 \(k\) 枚，其中 \(0\leq k<n\)，后手就把另一堆也从 \(n\) 枚变为 \(k\) 枚，恢复 \((k,k)\)。

**一条具体对局。** 从 \((3,3)\) 开始：

| 步骤 | 行动者 | 合法行动 | 行动后的位置 |
|---:|---|---|---|
| 0 | — | 初始位置 | \((3,3)\) |
| 1 | 甲（先手） | 从第一堆取 2 枚 | \((1,3)\) |
| 2 | 乙（后手） | 从第二堆取 2 枚，镜像甲 | \((1,1)\) |
| 3 | 甲 | 取完第一堆 | \((0,1)\) |
| 4 | 乙 | 取完第二堆，镜像甲 | \((0,0)\) |
| 5 | 甲 | 无合法行动 | 甲负，乙胜 |

这只是其中一条对局，不是策略的全部。甲第一步也可以留下 \((0,3)\) 或 \((2,3)\)，乙分别回应为 \((0,0)\) 或 \((2,2)\)。镜像策略的力量在于用一个不变量覆盖所有合法选择，而不是枚举整棵博弈树。

#### M1.3　方法何时失效

镜像不是“看起来对称就能抄对手”的口号。下列每个反例都对应一个不可省略的假设。

| 缺失或改变的条件 | 明确反例 | 失败原因与正确结论 |
|---|---|---|
| 两个分量不相等 | 正规玩法双堆 Nim 的 \((1,2)\) | 先手把 2 枚的一堆取到 1 枚，留下 \((1,1)\)。此后先手在新的 \((1,1)\) 对局中充当回应方并获胜，所以初始位置是 N 位，不能直接套 \(G+G\)。 |
| 分量不独立 | 两个各含 1 枚石子的堆，另加全局规则“整局最多行动一次” | 先手取走一枚后，全局行动额度耗尽；虽然另一堆仍在，后手却无合法行动并失败。图形相同不等于析取和独立。 |
| 相同分量是奇数个 | 正规玩法三堆 Nim 的 \((2,2,2)\) | 先手一次取完其中一堆，留下 \((2,2)\) 给后手行动。由定理 M1，接下来轮到行动的后手处于 P 位，故初始先手胜。奇数分量不能直接配成一对镜像。 |
| 改为 misère 规则 | misère 双堆 Nim 的 \((1,1)\)，即作出最后行动者负 | 先手取完一堆，留下 \((0,1)\)。后手若镜像取完最后一堆，就自己作出了最后行动并立即失败，所以先手胜。正规玩法证明不能原样搬运。 |
| 改为有偏博弈 | 每个分量只有一个 Left 可删除、Right 不可删除的标记；取两个这样的分量，仍用正规玩法 | Left 先删除一个标记后，Right 对两个分量本来就没有合法行动，不能复制 Left 的行动，于是 Right 负。几何或外观相同不保证双方行动集相同。 |
| 不保证终止 | 令 \(G\) 只有一个位置，并有一个回到自身的合法行动 | 在 \(G+G\) 中双方可以永远互相镜像，始终有合法行动。有限终止证明无法给出“后手最终迫使先手无子可动”的结论；无限对局须另定胜负规则。 |

这些例子只否定越界套用，不表示每个不满足条件的对称位置都必定是先手胜，也不替代各模型自身的理论。

#### M1.4　使用前的六项检查

只有下列问题全部回答“是”，定理 M1 才直接适用：

1. 是否只有两名玩家轮流行动，且当前要证明的是同一回应方的策略？
2. 是否不存在无限行动序列，并且可达位置系统有限？
3. 是否采用正规玩法，即无法行动者负？
4. 是否在每个位置双方都有相同的合法行动集合？
5. 整体是否确为两个独立分量的析取和，而没有共享额度、跨分量行动或耦合规则？
6. 在后手每次准备回应时，未被动过的分量是否恰与对手行动前的分量相同？

第 6 项是合法性的关键，第 2 项是把策略转化为“最终获胜”的关键。若只满足前六项中的一部分，应回到具体规则重新证明，而不是修补一句“由对称性显然”。

#### M1.5　习题

**习题 M1-1。** 在正规玩法双堆 Nim 的 \((4,4)\) 中，甲先把一堆从 4 枚取到 2 枚。乙应如何回应？随后甲把一堆从 2 枚取到 1 枚，乙又应如何回应？写出不变量并判定胜者。

**习题 M1-2。** 定义单堆取子博弈 \(G_3\)：堆中有 3 枚石子，每步可以取 1 或 2 枚，取完后该堆不再有合法行动。采用正规玩法。证明 \(G_3+G_3\) 是 P 位，要求不使用 Sprague–Grundy 定理，也不必求出单堆所有一般位置的分类。

**习题 M1-3。** 判定正规玩法三堆 Nim 的 \((2,2,2)\) 是 P 位还是 N 位，并给出第一步及后续策略。解释这一结论为什么不与“相同分量可镜像”矛盾。

#### M1.6　习题解答

**解 M1-1。** 乙把另一堆也从 4 枚取到 2 枚，得到 \((2,2)\)。甲随后把一堆从 2 枚取到 1 枚时，乙在另一堆执行同一行动，得到 \((1,1)\)。每次乙回应后，位置都恢复 \((k,k)\)；有限对局最终在乙回应后到达 \((0,0)\)，由甲面对终端位置。因此乙胜。

**解 M1-2。** 初始两个分量完全相同且独立。若甲在一个分量中取 \(s\in\{1,2\}\) 枚，乙就在另一个分量中取同样的 \(s\) 枚。行动前两个分量相同，所以这一步必合法；行动后仍相同。每次行动都减少石子，故对局必终止。终端位置在乙最后一次回应后交给甲，甲无合法行动并失败。因此 \(G_3+G_3\) 是 P 位。整个论证没有计算 mex 或 Grundy 值。

**解 M1-3。** \((2,2,2)\) 是 N 位。甲第一步取完任意一堆，留下 \((2,2)\) 给乙行动。由定理 M1，\((2,2)\) 对轮到行动者乙是 P 位；甲随后在余下两堆中采用镜像策略即可获胜。这不与镜像定理矛盾，因为初始位置有三个而不是两个相同分量，不能直接写成定理所要求的 \(G+G\)。

#### M1.7　证据、出处与复核边界

- 定理 M1 的证明由本单元自足给出，不声称对镜像思想的历史优先权作新考据。
- 基本模型与经典理论背景见 [T2]、[T4]、[T6]；Nim 原典为 [P1]。完整书目信息见[《专著与原始文献》](../专著与原始文献·Monographs%20and%20Primary%20Sources.md)。
- \((3,3)\)、\((2,2,2)\)、misère \((1,1)\)、取子博弈和全局额度反例均可由随附的独立程序复算。有限枚举只验证所列实例，定理 M1 的全称结论来自上述证明。
- 验证结果见[《镜像策略验证记录》](../验证·Verification/镜像策略验证记录·Mirror%20Strategy%20Verification%20Log.md)。

### M2　配对策略·Pairing Strategy

#### M2.1　方法陈述

**适用模型：对称强位置博弈。** 给定有限棋盘 \(B\) 和获胜集族 \(\mathcal W\subseteq 2^B\)。甲、乙轮流占据尚未被占的格子，甲先手；若一方刚行动后，其已占格子集合包含某个 \(W\in\mathcal W\)，该方立即获胜。若棋盘占满仍无人获胜，则为和局。双方使用同一个 \(\mathcal W\)，所以额外占有己方格子不会破坏己方已经完成的获胜集。

这个模型不是 M1 的“无法行动者负”，也不预先等同于正规玩法 P／N 分类。它允许和局，并以完成指定图案为胜利条件。

**定理 M2（标准静态配对论证；一般理论背景 [T4]，本单元自足证明）。** 设 \(B\) 被划分为互不相交的二元配对

\[
\mathcal P=\{\{x_i,y_i\}:i=1,\ldots,m\},
\]

并设每个获胜集 \(W\in\mathcal W\) 都至少完整包含一对 \(\{x_i,y_i\}\)。则乙作为后手可以保证甲永不完成任何获胜集，从而至少取得和局。若采用的是 Maker–Breaker 规则，且乙作为 Breaker 的目标恰为永久阻止甲，则乙获胜。

**证明。** 乙的策略是：甲若占据某对中的一格，乙立即占据该对的另一格。归纳不变量为：每次乙行动后，每一对要么完全未被触及，要么已被甲、乙各占一格。

初始时所有配对均未被触及。设不变量在甲某次行动前成立。已被触及的配对都已占满，所以甲只能选择某个尚未触及的配对；其另一格必仍空着，乙的回应合法。回应后该对由双方分占，不变量恢复。

考察任意 \(W\in\mathcal W\)。其中完整包含的一对若在此前已被触及，则乙已在其中占格，甲不能完成 \(W\)；若它在甲当前行动前未被触及，则甲当前至多占其中一格，也不能在该次行动后立即完成 \(W\)。因此甲永远不会在乙回应前抢先完成获胜集。有限棋盘最终占满，故乙至少获得和局；在题设的 Maker–Breaker 目标下，这就构成乙的获胜。证毕。

**操作清单。** 先列出全部获胜集，再寻找配对覆盖，而不是先画对称图案。必须逐集验证“包含一整对”，并逐回合验证回应格仍为空。

#### M2.2　经典例题：两行占格博弈

取四格棋盘 \(B=\{a,b,c,d\}\)，获胜集族只有两行：

\[
\mathcal W=\{\{a,b\},\{c,d\}\}.
\]

采用配对

\[
\mathcal P=\{\{a,b\},\{c,d\}\}.
\]

每个获胜集恰好是一整对，故定理 M2 适用。甲的第一步及乙的回应如下：

| 甲占据的格子 | 乙的合法回应 | 回应后的配对状态 |
|---|---|---|
| \(a\) | \(b\) | 第一对由双方分占 |
| \(b\) | \(a\) | 第一对由双方分占 |
| \(c\) | \(d\) | 第二对由双方分占 |
| \(d\) | \(c\) | 第二对由双方分占 |

两次甲行动与两次乙回应后棋盘占满，甲在每行至多占一格，乙也同样没有完整一行，所以结果是和局。若把规则改为甲是 Maker、乙是 Breaker，且乙只需阻止甲，则同一策略是乙的获胜策略。这个例子同时说明：“阻止对手获胜”与“自己完成获胜集”不是同一个结论。

#### M2.3　方法何时失效

| 越界方式 | 明确反例或缺失条件 | 正确处置 |
|---|---|---|
| 只配对了部分获胜集 | 四格上取 \(\mathcal W=\{\{a,b\},\{c,d\},\{a,c\}\}\)，仍用 \(\{a,b\},\{c,d\}\) 配对 | 甲依次占 \(a,c\)，第二次行动即完成 \(\{a,c\}\)；必须补配或放弃该配对 |
| 有未配对格却机械要求回应 | 奇数棋盘或带额外格的规则中，甲可能先占未配对格 | 另行证明额外格处置规则，不能默认乙可以“跳过” |
| 把阻止甲获胜升级为乙必定获胜 | 两行占格博弈中，配对只保证双方均无完整行，最终为和局 | 按实际胜负规则区分“至少和局”与“Breaker 获胜” |
| 把强位置配对当成正规玩法镜像 | 两行占格没有“无法行动者负”的终端规则，结论也不是 P 位 | 保留模型标签；正规无偏博弈的镜像另用 M1 |
| 把配对存在当成和局的必要条件 | 三乘三井字棋有 8 条获胜线，互不相交的配对至多 4 对，而任一对格子至多属于一条获胜线 | 本节静态配对不存在，但有限后向归纳仍给出初始和局；配对是充分工具，不是必要条件 |

三乘三井字棋一行的计数只否定本节所要求的静态配对：九格至多形成四对，而四对至多覆盖八条获胜线中的四条。它不排除其他动态封锁策略，也不与最优对局为和局相矛盾。

#### M2.4　习题

**习题 M2-1。** 在两行占格博弈中，甲先占 \(c\)，随后占 \(a\)。写出乙的两次回应、每轮后的不变量与最终结果。

**习题 M2-2。** 对 \(\mathcal W=\{\{a,b\},\{c,d\},\{a,c\}\}\)，说明配对 \(\{a,b\},\{c,d\}\) 为何不满足定理 M2，并写出甲的一条两步获胜路径。

**习题 M2-3。** 不用求解三乘三井字棋全部策略，证明它不存在能覆盖全部八条获胜线的静态互不相交配对方案。为什么这不否定“最优对局可为和局”？

#### M2.5　习题解答

**解 M2-1。** 甲占 \(c\) 后，乙占 \(d\)；甲再占 \(a\) 后，乙占 \(b\)。每次乙回应后，被触及的配对都由双方各占一格，另一对仍未触及或保持同样分占结构。最终甲占 \(\{a,c\}\)，乙占 \(\{b,d\}\)，双方都未完整占有 \(\{a,b\}\) 或 \(\{c,d\}\)，故为和局。

**解 M2-2。** 获胜集 \(\{a,c\}\) 不完整包含任一给定配对，所以覆盖假设失败。甲先占 \(a\) 时乙按旧策略占 \(b\)；甲再占 \(c\)，立即完成 \(\{a,c\}\) 并获胜，乙不能再靠占 \(d\) 撤销这一结果。问题本质是获胜集族增加后，旧配对不再提供不变量。

**解 M2-3。** 九格中互不相交的二元配对至多四对。两条不同的井字棋获胜线不可能同时包含同一对格子，因为两格唯一确定一条直线；因此每一对至多覆盖一条获胜线。四对至多覆盖四条，不可能覆盖全部八条。这个计数只排除静态配对这一充分工具，并不排除其他策略保证和局，故与有限求解得到的和局结果不矛盾。

### M3　策略窃取·Strategy Stealing

#### M3.1　方法陈述与定理

沿用 M2 的有限对称强位置博弈模型：双方共用获胜集族，轮流占格，甲先手，己方额外格子单调有益或至少无害，允许把占满棋盘无人获胜记为和局。

有限性和完全信息给出含和局的后向归纳：终端按甲胜、乙胜或和局标记，甲节点按“胜优于和、和优于负”选择，乙节点相反。因此每个初始位置都有确定的最优结果及相应保证策略；这一步是第 3 轮二结局归纳的三结局扩展，而不是直接套用无偏 P／N 定理。

**定理 M3（标准策略窃取论证；相邻模型背景 [T4]，本单元自足证明）。** 在上述有限对称强位置博弈中：

1. 乙没有保证自己获胜的策略；
2. 若规则还排除和局，则甲具有获胜策略；
3. 该证明本身不给出甲的首步或后续显式行动表。

**证明。** 反设乙有获胜策略 \(\sigma\)。甲先任意占一格，把它视为额外格。此后甲假想自己是采用 \(\sigma\) 的后手，用 \(\sigma\) 回应乙的实际行动。若 \(\sigma\) 指向甲已经占有的格子，包括最初的额外格，甲就另任选一个空格作为新的额外格，然后继续按 \(\sigma\) 进行。

把实际对局与假想对局逐步对照。设在同一回合阶段，实际甲、乙的己占集合为 \(A,B\)，假想后手、先手的己占集合为 \(I_A,I_B\)。需要保持的不变量是
\[
I_B=B,\qquad I_A\subseteq A,\qquad
|A\cup B|=|I_A\cup I_B|+1.
\]
甲的首次占格建立该不变量。由于实际已占集合包含假想已占集合，乙的每个实际合法行动也都是假想先手的合法行动，因而可以送入 \(\sigma\)。若 \(\sigma\) 指向实际空格，实际与假想的后手就加入同一格；若它指向 \(A\) 中已有格，假想后手执行该要求，实际甲则改占任一空格。两种情形都保持上述包含与计数关系，但多出的那一格的身份可以改变，不必始终是最初的额外格。额外己方格不会删除已有获胜集，因此包含关系足以把假想后手的获胜集转交给实际甲。

若在需要替换时实际棋盘已无空格，则由计数不变量，假想棋盘此时恰有一格空着；\(\sigma\) 的合法要求只能是这一格，而它已属于实际 \(A\)。把该要求在假想中执行后，假想棋盘占满。若假想后手仍未完成获胜集，则假想先手也没有完成，否则与 \(\sigma\) 保证后手获胜矛盾；于是该假想对局以和局结束，仍与这一保证矛盾。故假想后手已经完成获胜集，由 \(I_A\subseteq A\)，实际甲也已完成。一般情形下，乙每次实际行动后都有 \(I_B=B\)，故乙若完成获胜集，假想先手也完成，违背 \(\sigma\)；而假想后手一旦完成，实际甲由包含关系已经完成。因此实际甲获胜，与“乙的 \(\sigma\) 能对抗甲的一切策略”矛盾，故乙不存在获胜策略。

若和局被排除，三结局后向归纳退化为甲胜或乙胜；刚才已排除乙胜，所以甲有获胜策略。论证从假想的 \(\sigma\) 出发，只证明其不可能存在，并没有在真实规则中构造出 \(\sigma\) 或甲的获胜策略，因此结论是非构造性的。证毕。

#### M3.2　经典例题：\(K_6\) 同色三角博弈

棋盘是完全图 \(K_6\) 的 15 条边。甲、乙轮流把一条尚未选择的边据为己有；一方若首先占有某个三角形的全部三条边，就立即获胜。双方获胜集族相同，额外己方边不会破坏已有三角形，故单调性成立。

该博弈没有最终和局。任取一个顶点 \(v\)，其五条关联边在最终染色中至少有三条同属一方，设它们连接 \(v\) 到顶点 \(x,y,z\)。若 \(xy,yz,zx\) 中有一条也属于这一方，就与相应的两条关联边组成该方三角形；若三条都不属于这一方，则它们全属另一方，并组成另一方的三角形。因此棋盘占满时必有一方早已完成三角形，实际对局会在那时或更早已经结束。

由定理 M3，甲必有获胜策略。证明没有指出甲第一步应选哪条边，也不需要枚举这个博弈的全部策略树；它只用了有限性、单调性、无和局和策略窃取。

#### M3.3　方法何时失效

| 越界方式 | 明确反例或缺失条件 | 正确结论 |
|---|---|---|
| 把“乙无获胜策略”直接写成“甲必胜” | 三乘三井字棋允许和局，有限求解的初始最优结果为和局 | 只能排除乙强制获胜；要推出甲胜，还须另证无和局 |
| 额外己方格子可能有害 | 单格棋盘上，占满指定集合者改为失败，甲被迫占格并立即失败 | misère 型终端破坏单调性，不能使用 M3 |
| 双方获胜条件不对称 | 若双方具有不同目标，不能直接使用共同 \(\mathcal W\) 的证明 | 需要额外对称性或专门论证；Hex 等模型不得未经校准直接套入 |
| 要求输出显式首步 | M3 的反证只排除假想的乙策略 | 非构造性获胜不等于已求出行动表，须另行求解或构造策略 |
| 忽略有限后向归纳 | 若允许无限对局或未给无限历史胜负，三结局确定性不在本章假设内 | 另行建立无限博弈的胜负与确定性理论 |

#### M3.4　习题

**习题 M3-1。** 用顶点关联边的多数论证，完整证明 \(K_6\) 同色三角博弈在棋盘占满时不可能无人完成三角形。

**习题 M3-2。** 对允许和局的三乘三井字棋，定理 M3 能直接排除哪种结果？为什么不能直接推出先手必胜？已知最优结果为和局是否与定理矛盾？

**习题 M3-3。** 构造一个只有一个格子、无和局但后手获胜的占格博弈，并指出它违反定理 M3 的哪项假设。

#### M3.5　习题解答

**解 M3-1。** 取顶点 \(v\)。五条关联边由两方分占，至少三条属于同一方，记其另一端为 \(x,y,z\)。若 \(xy,yz,zx\) 中有一条属于这一方，就产生这一方的三角形；否则这三条边全属另一方，并构成另一方的三角形。两种情况都排除最终和局。论证只使用有限计数，不依赖具体对局顺序。

**解 M3-2。** 定理直接排除的是乙具有强制获胜策略。由于和局未被排除，三结局后向归纳还允许初始值为和局，所以不能升级成甲必胜。最优对局为和局恰好展示了这一逻辑间隙，不与“乙无获胜策略”矛盾。

**解 M3-3。** 棋盘只有一格，规定占有该格并完成唯一获胜集的一方立即失败，另一方获胜。甲先手被迫占格，于是甲负、乙胜，且无和局。这里“额外己方格子”会促成失败，破坏了定理所要求的单调无害性；因此它不是 M3 适用范围内的反例。

### M4　权重与势函数·Weights and Potential Functions

#### M4.1　定理 M4-A：严格下降势函数保证终止

**定理 M4-A（标准势函数／单调量论证；背景 [T2]、[T6]，本单元自足证明）。** 设每个位置 \(p\) 都配有非负整数 \(\Phi(p)\)，并存在固定正整数 \(c\)，使每个合法行动 \(p\to q\) 都满足

\[
\Phi(q)\leq\Phi(p)-c.
\]

则从初始位置 \(p_0\) 出发不存在无限合法对局，且任意对局的行动数 \(m\) 满足

\[
m\leq\left\lfloor\frac{\Phi(p_0)}{c}\right\rfloor.
\]

这里不要求事先列出全部位置；势函数本身即可证明终止。但它不自动给出 P／N 类型或获胜行动。

**证明。** 每次行动至少使非负整数减少 \(c\)，所以 \(m\) 次行动后

\[
0\leq\Phi(p_m)\leq\Phi(p_0)-mc.
\]

故 \(mc\leq\Phi(p_0)\)，得到所述上界。若存在无限对局，行动数将突破任何有限上界，矛盾。证毕。

势函数只控制“还能走多久”。若要进一步判断“谁会胜”，必须增加路径长度、终端标签或胜负不变量等条件。

#### M4.2　经典例题：搬运—消耗博弈

位置为 \((a,b)\)，其中 \(a,b\) 是非负整数。每步恰选一种合法行动：

\[
(a,b)\to(a-1,b)\quad(a>0),
\]

或

\[
(a,b)\to(a+1,b-1)\quad(b>0).
\]

采用正规玩法。单看 \(a+b\)，第二种行动会使它不变，不能证明终止；取加权势函数

\[
\Phi(a,b)=a+2b.
\]

第一种行动使 \(\Phi\) 减少 1；第二种行动后有

\[
(a+1)+2(b-1)=a+2b-1,
\]

所以也恰好减少 1。由定理 M4-A，行动数至多 \(a+2b\)。更强的是：只要 \(a+2b>0\)，就有 \(a>0\) 或 \(b>0\)，至少一种行动合法。因此不存在提前终端，每条对局都恰含

\[
L=a+2b
\]

次行动。

正规玩法中，若 \(L\) 为奇数，先手作出最后行动，后手随后无行动并失败；若 \(L\) 为偶数，后手作出最后行动。故初始位置为 N 位当且仅当 \(a+2b\) 为奇数，为 P 位当且仅当它为偶数。这个奇偶结论使用了“每条路径等长”的额外结构，不是任何严格下降势函数都具有的推论。

例如 \((2,1)\) 的 \(L=4\)，是 P 位。一条具体对局为

\[
(2,1)\to(1,1)\to(2,0)\to(1,0)\to(0,0),
\]

四次行动后由先手面对终端，故先手负。\((1,1)\) 的 \(L=3\)，则是 N 位。

#### M4.3　定理 M4-B：模权重判定单堆取子博弈

令 \(S_n\) 仍表示每次可取 1 或 2 枚的单堆取子博弈，并定义

\[
w(n)=n\bmod3.
\]

**定理 M4-B。** 在正规玩法下，

\[
S_n\in P\quad\Longleftrightarrow\quad w(n)=0.
\]

若 \(w(n)=1\)，取 1 枚进入 P 位；若 \(w(n)=2\)，取 2 枚进入 P 位。

**证明。** 对 \(n\) 作强归纳。\(n=0\) 是终端 P 位且 \(w(0)=0\)。设所有更小下标已满足结论。

若 \(w(n)=0\)，则 \(n\geq3\) 时的合法后继为 \(n-1,n-2\)，其权重分别为 2、1；由归纳假设它们都是 N 位，所以 \(n\) 为 P 位。若 \(w(n)=1\)，取 1 枚得到权重 0 的后继；若 \(w(n)=2\)，取 2 枚得到权重 0 的后继。两种情形都由归纳假设进入 P 位，故原位置为 N 位。三种权重穷尽所有情形。证毕。

本例中 \(w(n)\) 与第三轮算得的 \(g(S_n)\) 数值相同，但这是该游戏的特殊结果，不是“权重”一词的一般定义。尤其不能把多个分量的模权重按普通加法直接当成和博弈的胜负判据：两个 \(S_1\) 的独立和是 P 位，而局部权重普通相加为 \(1+1=2\)；第四轮给出的正确总值是

\[
g(S_1+S_1)=1\oplus1=0.
\]

因此，单分量权重、多个分量的 SG 值与一般终止势函数必须分层使用。

#### M4.4　方法何时失效

| 越界方式 | 明确反例或缺失条件 | 正确处置 |
|---|---|---|
| 只要求势函数不增 | 单位置自环使 \(\Phi\) 保持不变，却允许无限对局 | 每次行动必须有固定正下降量 |
| 严格下降但没有统一正下界 | 正实数序列 \(1,1/2,1/3,\ldots\) 可无限下降，而相邻差趋于 0 | 使用非负整数或另给固定 \(c>0\)，不能只写“越来越小” |
| 把步数上界当成最优对局长度 | Nim 中总石子数给出上界，但玩家可一次取完一堆而提前结束 | 区分上界、最长路径与实际策略路径 |
| 把终止性当成胜负结论 | 同一终止博弈可因合法行动结构不同而改变 P／N 类型 | 另用后向归纳、胜负不变量或 SG 理论 |
| 省略“所有路径等长”却套奇偶 | 一般势函数只限制最大步数，不保证每条路径同长 | 逐条证明提前终端不可能且每步下降量恒定 |
| 把局部模权重普通相加用于和博弈 | \(S_1+S_1\) 是 P 位，但局部权重和为 2 | 对有限无偏正规和采用第四轮异或分解 |

#### M4.5　习题

**习题 M4-1。** 对搬运—消耗博弈计算 \((2,1)\) 与 \((1,1)\) 的势函数和 P／N 类型；为 \((2,1)\) 写出一条四步对局并标明先手为何失败。

**习题 M4-2。** 用定理 M4-B 列出 \(S_0,\ldots,S_8\) 的权重，并对每个非零权重位置给出一步进入 P 位的行动。

**习题 M4-3。** 证明 \(S_1+S_1\) 是 P 位，但两个局部模权重的普通和为 2。说明正确总值应如何计算。

**习题 M4-4。** 分别构造例子说明：（a）“不增”不足以保证终止；（b）正实数“严格下降”但没有统一正下降量也不足以保证有限步终止。

#### M4.6　习题解答

**解 M4-1。** \(\Phi(2,1)=4\)，故 \((2,1)\) 是 P 位；\(\Phi(1,1)=3\)，故 \((1,1)\) 是 N 位。一条四步对局是

\[
(2,1)\to(1,1)\to(2,0)\to(1,0)\to(0,0).
\]

先手依次作第 1、3 步，后手作第 2、4 步；随后先手在 \((0,0)\) 无合法行动并失败。其他合法选择也只改变路径，不改变总步数 4。

**解 M4-2。** 权重依次为

\[
0,1,2,0,1,2,0,1,2.
\]

对 \(n\equiv1\pmod3\)，取 1 枚到 \(n-1\)；对 \(n\equiv2\pmod3\)，取 2 枚到 \(n-2\)。所得下标的权重均为 0，由定理 M4-B 为 P 位；权重为 0 的位置没有进入 P 位的直接行动。

**解 M4-3。** 两个 \(S_1\) 完全独立且相同。先手取完其中一堆后，后手取完另一堆，先手无行动并失败，所以 \(S_1+S_1\) 是 P 位。局部模权重的普通和为 \(1+1=2\)，不能解释这个零值。正确做法是用 \(g(S_1)=1\) 与第四轮异或公式，得到 \(1\oplus1=0\)。

**解 M4-4。**  
（a）令唯一位置有一个回到自身的行动，并令该位置的势函数恒为 0。它不增，但对局可无限重复。  
（b）取第 \(k\) 个状态的势函数为 \(1/(k+1)\)，每次转移到下一个下标。它始终为正且严格下降，但下降量 \(1/(k+1)-1/(k+2)\) 随 \(k\) 增大而趋于 0，不存在统一固定正数 \(c\)，所以可无限继续。两例分别说明“不增”和“无统一正下界的严格下降”都不满足定理 M4-A。

#### M4.7　证据、出处与复核边界

- M2、M3、M4 的定理均在本单元给出自足证明；[T2]、[T4]、[T6] 只作理论背景，不代替具体假设与论证，也不作未核页码的逐页转录。
- 两行占格、遗漏获胜集、三乘三井字棋和局、\(K_6\) 无和局染色、搬运—消耗博弈与取子权重均可由随附程序独立复算。有限枚举只支持所列有限事实，不替代定理 M2、M3、M4-A、M4-B 的一般证明。
- 验证结果见[《方法策略验证记录》](../验证·Verification/方法策略验证记录·Method%20Strategies%20Verification%20Log.md)。
- 本轮不进入有偏结果类、Conway 数或 misère 一般理论；相关内容仍属第六轮及后续接轨边界。

# English Version

## Document Status

This file belongs to the treatise module of B1, *Combinatorial Game Theory*. The present version contains M1 “Mirror Strategy” from Round 1 and M2 “Pairing Strategy,” M3 “Strategy Stealing,” and M4 “Weights and Potential Functions” from Round 5. M1 retains its original impartial normal-play model; M2 and M3 use an explicitly and separately defined strong-positional-game model; M4 treats termination and outcome weights separately. Closure of these units does not mean that the method catalog or the whole B1 branch is complete. Terminology and scope follow *Construction Calibration and Corrections*, especially the model-separation requirement in B1-E05. Source keys are resolved in [*Monographs and Primary Sources*](../专著与原始文献·Monographs%20and%20Primary%20Sources.md).

## M1　Mirror Strategy

### M1.1　Statement of the Method

**Applicable model.** This unit considers only two-player, alternating, perfect-information, impartial games with no chance, finitely many positions, and guaranteed termination. It uses the normal-play convention: a player unable to move loses. A position is a **P-position (previous-player win)** if the player to move loses against optimal play by the opponent; it is an **N-position (next-player win)** if the player to move has a winning strategy.

**Disjunctive sum.** In \(G+H\), the player moves in exactly one component that still has a legal option, leaving the other component unchanged. The components must be independent: moving in one must not consume or alter the other's move rights.

**Theorem M1 (Mirror Theorem).** If \(G\) is a finite, terminating, impartial, normal-play game, then

\[
G+G
\]

is a P-position. The second player's winning strategy is to make, in the other component, exactly the move that the first player has just made.

**Proof.** The initial position is \(G+G\). Suppose that at some point the first player is to move and the position is \(H+H\). There are two cases:

1. If \(H\) has no legal move, then \(H+H\) has none either, and the first player loses immediately under normal play.
2. If the first player can move one copy of \(H\) to \(H'\), then immediately before that move the other component is the same \(H\). Impartiality gives both players the same local option set, and independence ensures that the move remains legal in the other component. The second player performs \(H\to H'\) there, producing \(H'+H'\).

Thus, after every response by the second player, the position again consists of two identical components, and the first player is again the next to move. A mirror response cannot fail because “the same move is unavailable in the other component.” Finite termination excludes endless repetition. Play therefore reaches a position with no legal move; that position is always handed to the first player after the second player's last response, so the first player is unable to move and loses. This completes the proof.

**Operational checklist.** In practice, maintain one invariant:

> The position need not be symmetric before the second player's response; after every such response, it must again have the form \(H+H\).

Explicitly:

1. Wait for the first player to move in one component;
2. Find the identical move in the other component;
3. Play it and check that the two components are again identical;
4. Repeat until the first player faces a terminal position.

The proof uses only legality and termination. It requires **neither** Bouton's theorem, nim-addition, nor Sprague–Grundy values. See [P1] for the primary source on general Nim theory and [T2], [T4], and [T6] for theoretical background; none is a hidden premise of this proof.

### M1.2　Classical Example: Two-Pile Nim

**Rules.** Two piles of stones are given. The players alternate, and a move removes any positive number of stones from exactly one pile; an entire pile may be removed. A player unable to move loses. Write \((a,b)\) for the current pile sizes, with order disregarded.

**Conclusion.** For every \(n\geq 0\), \((n,n)\) is a P-position. If \(G_n\) denotes a single Nim pile of \(n\) stones, then \((n,n)\) is precisely \(G_n+G_n\), and Theorem M1 applies directly.

**Response formula.** If the first player reduces one pile from \(n\) stones to \(k\), where \(0\leq k<n\), the second player reduces the other pile from \(n\) to \(k\) as well, restoring \((k,k)\).

**One concrete line of play.** Start from \((3,3)\):

| Step | Player | Legal move | Position after the move |
|---:|---|---|---|
| 0 | — | Initial position | \((3,3)\) |
| 1 | A (first player) | Remove 2 stones from the first pile | \((1,3)\) |
| 2 | B (second player) | Remove 2 stones from the second pile, mirroring A | \((1,1)\) |
| 3 | A | Empty the first pile | \((0,1)\) |
| 4 | B | Empty the second pile, mirroring A | \((0,0)\) |
| 5 | A | No legal move | A loses; B wins |

This is only one line of play, not the whole strategy. A could instead leave \((0,3)\) or \((2,3)\) on the first move, and B would answer with \((0,0)\) or \((2,2)\), respectively. The strength of mirroring is that one invariant covers every legal choice without enumerating the entire game tree.

### M1.3　When the Method Fails

Mirroring is not the slogan “copy your opponent whenever the picture looks symmetric.” Each counterexample below corresponds to an indispensable hypothesis.

| Missing or altered condition | Explicit counterexample | Why the method fails, and the correct conclusion |
|---|---|---|
| The two components are unequal | \((1,2)\) in normal-play two-pile Nim | The first player reduces the pile of 2 to 1, leaving \((1,1)\). The first player then becomes the responding player in the new \((1,1)\) game and wins. The initial position is therefore an N-position, and \(G+G\) does not apply directly. |
| The components are not independent | Two piles of one stone each, plus the global rule “at most one move may be made in the entire game” | After the first player removes one stone, the global move allowance is exhausted. Although the other pile remains, the second player has no legal move and loses. Identical pictures do not make an independent disjunctive sum. |
| There is an odd number of identical components | \((2,2,2)\) in normal-play three-pile Nim | The first player empties one pile in a single move, leaving \((2,2)\) for the second player. By Theorem M1, the second player is now the player to move in a P-position, so the initial first player wins. An odd number of components cannot simply be paired into one mirror pair. |
| The rule is changed to misère play | \((1,1)\) in misère two-pile Nim, where making the last move loses | The first player empties one pile, leaving \((0,1)\). If the second player mirrors by emptying the last pile, the second player makes the last move and loses immediately; hence the first player wins. The normal-play proof cannot be transported unchanged. |
| The game is partizan | Each component consists of one marker that Left may delete but Right may not; take two such components, still under normal play | After Left deletes one marker, Right has no legal move in either component and cannot copy Left. Right therefore loses. Geometric or visual identity does not imply identical option sets for the two players. |
| Termination is not guaranteed | Let \(G\) have a single position with a legal move back to itself | In \(G+G\), the players can mirror one another forever while always retaining a legal move. The finite-termination argument cannot conclude that the second player eventually leaves the first without a move; infinite play requires a separate winning convention. |

These examples refute only out-of-scope applications. They do not assert that every symmetric position violating a hypothesis is an N-position, and they do not replace the theories appropriate to those other models.

### M1.4　Six Checks before Use

Theorem M1 applies directly only when every answer below is “yes”:

1. Are there exactly two alternating players, and is the strategy being proved for one designated responding player?
2. Are infinite plays impossible and the reachable position system finite?
3. Is normal play in force, so that inability to move loses?
4. Do both players have the same legal option set at every position?
5. Is the whole genuinely a disjunctive sum of two independent components, without shared allowances, cross-component moves, or coupling rules?
6. Whenever the second player is about to respond, is the untouched component exactly the same as the opponent's component was immediately before its move?

The sixth item supplies legality, while the second turns the strategy into an eventual win. If only some of the conditions hold, return to the actual rules and construct a new proof rather than patching the gap with “obvious by symmetry.”

### M1.5　Exercises

**Exercise M1-1.** In normal-play two-pile Nim at \((4,4)\), A first reduces one pile from 4 stones to 2. How should B respond? If A then reduces a pile from 2 stones to 1, how should B respond? State the invariant and determine the winner.

**Exercise M1-2.** Define the one-pile subtraction game \(G_3\): a pile contains 3 stones, and a move removes either 1 or 2 stones; once empty, the pile has no legal move. Use normal play. Prove that \(G_3+G_3\) is a P-position without using the Sprague–Grundy theorem and without classifying every possible one-pile position.

**Exercise M1-3.** Decide whether \((2,2,2)\) in normal-play three-pile Nim is a P-position or an N-position. Give a first move and a subsequent strategy, and explain why the answer does not contradict the statement that identical components can be mirrored.

### M1.6　Solutions

**Solution M1-1.** B reduces the other pile from 4 stones to 2, producing \((2,2)\). When A then reduces one pile from 2 stones to 1, B makes the same move in the other pile, producing \((1,1)\). After every response by B, the position again has the form \((k,k)\). Finite play eventually reaches \((0,0)\) immediately after a response by B, leaving A at the terminal position. Therefore B wins.

**Solution M1-2.** Initially, the two components are identical and independent. If A removes \(s\in\{1,2\}\) stones in one component, B removes the same \(s\) stones in the other. This move is certainly legal because the two components were identical before A's move, and they are identical again after B's response. Every move removes stones, so play terminates. The terminal position is handed to A after B's last response, and A loses because no legal move remains. Hence \(G_3+G_3\) is a P-position. The argument computes neither mex nor Grundy values.

**Solution M1-3.** \((2,2,2)\) is an N-position. A first empties any one pile, leaving \((2,2)\) for B. By Theorem M1, \((2,2)\) is a P-position for B as the player to move; A then wins by mirroring in the two remaining piles. There is no contradiction with the Mirror Theorem, because the initial position has three identical components rather than two and therefore cannot be written in the required form \(G+G\).

### M1.7　Evidence, Sources, and Limits of Verification

- The proof of Theorem M1 is self-contained in this unit. No new historical-priority claim is made for the idea of mirroring.
- See [T2], [T4], and [T6] for the basic model and classical theoretical background, and [P1] for the primary source on Nim. Full bibliographic details appear in [*Monographs and Primary Sources*](../专著与原始文献·Monographs%20and%20Primary%20Sources.md).
- The examples \((3,3)\), \((2,2,2)\), misère \((1,1)\), the subtraction game, and the global-allowance counterexample can be recomputed with the accompanying independent program. Finite enumeration verifies only the listed instances; the universal assertion of Theorem M1 comes from the proof above.
- See the [*Mirror Strategy Verification Log*](../验证·Verification/镜像策略验证记录·Mirror%20Strategy%20Verification%20Log.md) for the results.


## M2　Pairing Strategy

### M2.1　Statement of the Method

**Applicable model: symmetric strong positional games.** A finite board \(B\) and a family \(\mathcal W\subseteq 2^B\) of winning sets are given. A and B alternately claim unoccupied cells, with A moving first. If immediately after a player's move that player's claimed set contains some \(W\in\mathcal W\), that player wins at once. If the board fills without a winner, the result is a draw. Both players use the same \(\mathcal W\), so an additional own cell cannot destroy a winning set already completed by that player.

This is not M1's convention that “a player unable to move loses,” and it is not automatically identified with normal-play P/N classification. Draws are allowed, and victory consists in completing a specified pattern.

**Theorem M2 (standard static-pairing argument; general theoretical background [T4], with a self-contained proof here).** Suppose \(B\) is partitioned into disjoint two-cell pairs

\[
\mathcal P=\{\{x_i,y_i\}:i=1,\ldots,m\},
\]

and suppose every winning set \(W\in\mathcal W\) completely contains at least one pair \(\{x_i,y_i\}\). Then B, as the second player, can prevent A from ever completing a winning set and can therefore secure at least a draw. Under Maker–Breaker rules in which B, as Breaker, wins precisely by preventing A permanently, B wins.

**Proof.** B's strategy is that whenever A claims one cell of a pair, B immediately claims its other cell. The inductive invariant is that after every move by B, each pair is either completely untouched or split between A and B, one cell each.

Initially every pair is untouched. Assume the invariant holds before a move by A. Every pair already touched is fully occupied, so A must choose an untouched pair. Its other cell is necessarily still vacant, and B's response is legal. After that response the pair is split, restoring the invariant.

Consider any \(W\in\mathcal W\). If a pair completely contained in it was touched earlier, B already occupies a cell in it and A cannot complete \(W\). If the pair was untouched immediately before A's current move, A occupies at most one of its cells on that move and still cannot complete \(W\) immediately afterward. Thus A can never complete a winning set before B's response. The finite board eventually fills, so B secures at least a draw; under the stated Maker–Breaker objective, this constitutes a win for B. This completes the proof.

**Operational checklist.** List every winning set first, and only then seek a pairing cover; do not start from a visually symmetric pattern. Verify “contains a complete pair” for every winning set, and verify in every round that the response cell remains vacant.

### M2.2　Classical Example: The Two-Row Claiming Game

Take the four-cell board \(B=\{a,b,c,d\}\), with only the two rows as winning sets:

\[
\mathcal W=\{\{a,b\},\{c,d\}\}.
\]

Use the pairing

\[
\mathcal P=\{\{a,b\},\{c,d\}\}.
\]

Every winning set is exactly one complete pair, so Theorem M2 applies. A's first move and B's response are:

| Cell claimed by A | Legal response by B | Pair state after the response |
|---|---|---|
| \(a\) | \(b\) | The first pair is split between the players |
| \(b\) | \(a\) | The first pair is split between the players |
| \(c\) | \(d\) | The second pair is split between the players |
| \(d\) | \(c\) | The second pair is split between the players |

After two moves by A and two responses by B, the board is full. A has at most one cell in each row, and B likewise has no complete row, so the result is a draw. If the rules instead make A the Maker and B the Breaker, with B required only to prevent A, the same strategy wins for B. The example also shows that “prevent the opponent from winning” and “complete one's own winning set” are not the same conclusion.

### M2.3　When the Method Fails

| Out-of-scope use | Explicit counterexample or missing condition | Correct treatment |
|---|---|---|
| Pairing only some winning sets | On four cells take \(\mathcal W=\{\{a,b\},\{c,d\},\{a,c\}\}\), while retaining the pairs \(\{a,b\},\{c,d\}\) | A claims \(a,c\) successively and completes \(\{a,c\}\) on the second move; supplement or abandon the pairing |
| Mechanically demanding a response when unpaired cells exist | On an odd board or under rules with an extra cell, A may first claim an unpaired cell | Prove a separate rule for handling extra cells; B cannot be assumed to “pass” |
| Upgrading prevention of A's win to a guaranteed win for B | In the two-row claiming game, pairing only guarantees that neither side has a complete row and ends in a draw | Distinguish “at least a draw” from “Breaker wins” according to the actual rules |
| Treating strong-positional pairing as normal-play mirroring | The two-row game has no terminal rule “unable to move loses,” and its conclusion is not a P-position | Retain the model label; use M1 separately for impartial normal-play mirroring |
| Treating the existence of a pairing as necessary for a draw | Three-by-three tic-tac-toe has 8 winning lines, at most 4 disjoint pairs fit on its board, and any one pair of cells belongs to at most one winning line | The static pairing of this section does not exist, yet finite backward induction still gives an initial draw; pairing is a sufficient tool, not a necessary condition |

The counting in the three-by-three tic-tac-toe row rejects only the static pairing required here: nine cells form at most four pairs, and four pairs cover at most four of the eight winning lines. It rules out neither other dynamic blocking strategies nor a draw under optimal play.

### M2.4　Exercises

**Exercise M2-1.** In the two-row claiming game, A first claims \(c\) and then claims \(a\). Give B's two responses, the invariant after each round, and the final result.

**Exercise M2-2.** For \(\mathcal W=\{\{a,b\},\{c,d\},\{a,c\}\}\), explain why the pairs \(\{a,b\},\{c,d\}\) fail Theorem M2, and give a two-move winning path for A.

**Exercise M2-3.** Without solving every strategy of three-by-three tic-tac-toe, prove that it has no static disjoint-pair scheme covering all eight winning lines. Why does this not refute the statement that optimal play can produce a draw?

### M2.5　Solutions

**Solution M2-1.** After A claims \(c\), B claims \(d\); after A then claims \(a\), B claims \(b\). After every response by B, each touched pair is split one cell each, while the other pair remains untouched or retains the same split structure. Finally A has \(\{a,c\}\) and B has \(\{b,d\}\). Neither side completely owns \(\{a,b\}\) or \(\{c,d\}\), so the game is a draw.

**Solution M2-2.** The winning set \(\{a,c\}\) completely contains neither given pair, so the covering hypothesis fails. When A first claims \(a\), B follows the old strategy and claims \(b\). A then claims \(c\), immediately completing \(\{a,c\}\) and winning; B cannot undo this by claiming \(d\). The essential problem is that after the winning family expands, the old pairing no longer supplies the invariant.

**Solution M2-3.** At most four disjoint two-cell pairs fit into nine cells. Two distinct tic-tac-toe winning lines cannot both contain the same pair of cells, because two cells determine a unique straight line. Hence each pair covers at most one winning line. Four pairs cover at most four lines and cannot cover all eight. This count excludes only the sufficient tool of static pairing; it does not exclude other strategies that force a draw, so it is consistent with the drawn result obtained by finite solving.


## M3　Strategy Stealing

### M3.1　Statement of the Method and Theorem

Continue with M2's model of a finite symmetric strong positional game: both players use the same winning family, alternately claim cells, and A moves first. Additional own cells are monotonically helpful or at least harmless, and a full board with no winner may be recorded as a draw.

Finiteness and perfect information provide backward induction with draws: label terminals as an A win, a B win, or a draw; at an A node choose according to “win is better than draw, and draw is better than loss,” with B choosing in the opposite order. Consequently, every initial position has a determined optimal result and a corresponding guaranteeing strategy. This step extends Round 3's two-outcome induction to three outcomes rather than directly applying the impartial P/N theorem.

**Theorem M3 (standard strategy-stealing argument; background for adjacent models in [T4], with a self-contained proof here).** In the finite symmetric strong positional game above:

1. B has no strategy that guarantees a win for B;
2. If the rules also exclude draws, A has a winning strategy;
3. The proof itself supplies neither an explicit first move nor an explicit subsequent move table for A.

**Proof.** Suppose instead that B has a winning strategy \(\sigma\). A first claims an arbitrary cell and regards it as an extra cell. Thereafter A imagines being the second player using \(\sigma\), and responds to B's actual moves according to \(\sigma\). If \(\sigma\) points to a cell already owned by A, including the initial extra cell, A chooses another arbitrary vacant cell as a new extra cell and then continues with \(\sigma\).

Compare actual and imaginary play step by step. At the same stage of a round, let \(A,B\) be the sets owned by the actual A and B, and let \(I_A,I_B\) be the sets owned by the imaginary second and first players. The invariant to maintain is
\[
I_B=B,\qquad I_A\subseteq A,\qquad
|A\cup B|=|I_A\cup I_B|+1.
\]
A's initial claim establishes this invariant. Since the actually occupied set contains the imaginarily occupied set, every legal actual move by B is also legal for the imaginary first player and can therefore be fed to \(\sigma\). If \(\sigma\) indicates an actually vacant cell, the actual and imaginary second players add that same cell. If it indicates a cell already in \(A\), the imaginary second player executes that request, while actual A instead claims any vacant cell. Both cases preserve the containment and cardinality relations above, but the identity of the one additional cell may change; it need not remain the initial extra cell. An additional own cell cannot delete an existing winning set, so containment suffices to transfer every winning set of the imaginary second player to actual A.

If a replacement is required when the actual board has no vacant cell, the cardinality invariant says that exactly one cell is vacant on the imaginary board. The legal request made by \(\sigma\) must be that cell, which already belongs to actual \(A\). Executing the request in the imagination fills the imaginary board. If the imaginary second player has still not completed a winning set, neither has the imaginary first player, since that would contradict the guarantee that \(\sigma\) makes the second player win. The imaginary play would then end in a draw, again contradicting that guarantee. Hence the imaginary second player has completed a winning set, and \(I_A\subseteq A\) shows that actual A has completed one as well. In the general situation, immediately after every actual move by B we have \(I_B=B\). Thus if B completed a winning set, so would the imaginary first player, contrary to \(\sigma\); and whenever the imaginary second player completes one, containment shows that actual A has already done so. Actual A therefore wins, contradicting the assertion that B's \(\sigma\) succeeds against every strategy of A. Hence B has no winning strategy.

If draws are excluded, three-outcome backward induction reduces to an A win or a B win. A B win has just been excluded, so A has a winning strategy. The argument starts from an imaginary \(\sigma\) and proves only that it cannot exist. It constructs neither \(\sigma\) nor a winning strategy for A in the actual rules, so the conclusion is nonconstructive. This completes the proof.

### M3.2　Classical Example: The Monochromatic-Triangle Game on \(K_6\)

The board consists of the 15 edges of the complete graph \(K_6\). A and B alternately claim an unselected edge. A player who first owns all three edges of a triangle wins immediately. Both players have the same winning family, and an additional own edge cannot destroy an existing triangle, so monotonicity holds.

This game has no final draw. Choose any vertex \(v\). In the final coloring, at least three of its five incident edges belong to the same player; say they join \(v\) to vertices \(x,y,z\). If one of \(xy,yz,zx\) also belongs to that player, it forms a triangle in that player's color with the corresponding two incident edges. If all three do not belong to that player, they all belong to the other player and form a triangle in the other color. Thus, by the time the board is full, some player must already have completed a triangle, and actual play ends then or earlier.

By Theorem M3, A must have a winning strategy. The proof identifies neither which edge A should choose first nor any need to enumerate the game's full strategy tree. It uses only finiteness, monotonicity, exclusion of draws, and strategy stealing.

### M3.3　When the Method Fails

| Out-of-scope use | Explicit counterexample or missing condition | Correct conclusion |
|---|---|---|
| Rewriting “B has no winning strategy” directly as “A must win” | Three-by-three tic-tac-toe permits draws, and finite solving gives draw as the initial optimal result | Exclude only a forced B win; to infer an A win, separately prove that draws are impossible |
| Additional own cells may be harmful | On a one-cell board, completing the designated set instead loses; A is forced to claim the cell and loses immediately | A misère-type terminal rule destroys monotonicity, so M3 does not apply |
| The players' winning conditions are asymmetric | If the players have different objectives, the proof using a common \(\mathcal W\) cannot be applied directly | Additional symmetry or a dedicated argument is needed; models such as Hex must not be inserted without calibration |
| An explicit first move is demanded | M3's contradiction excludes only the imaginary strategy for B | A nonconstructive win is not a computed move table; a separate solution or explicit strategy construction is required |
| Finite backward induction is ignored | With infinite play, or without a winning assignment for infinite histories, three-outcome determinacy is outside this chapter's hypotheses | Develop a separate theory of winning conditions and determinacy for infinite games |

### M3.4　Exercises

**Exercise M3-1.** Use the majority argument on edges incident to a vertex to prove fully that the monochromatic-triangle game on \(K_6\) cannot end with a full board and no completed triangle.

**Exercise M3-2.** For three-by-three tic-tac-toe, which result does Theorem M3 directly exclude? Why does it not directly yield a first-player win? Does the known drawn result under optimal play contradict the theorem?

**Exercise M3-3.** Construct a one-cell claiming game with no draws in which the second player wins, and identify which hypothesis of Theorem M3 it violates.

### M3.5　Solutions

**Solution M3-1.** Choose a vertex \(v\). Its five incident edges are owned by two players, so at least three belong to one player; call their other endpoints \(x,y,z\). If one of \(xy,yz,zx\) belongs to that player, it produces a triangle in that player's color. Otherwise all three belong to the other player and form a triangle in that player's color. Both cases exclude a final draw. The argument uses only finite counting and does not depend on the order of play.

**Solution M3-2.** The theorem directly excludes a strategy by which B forces a win. Since draws are not excluded, three-outcome backward induction also permits an initial value of draw, so the result cannot be upgraded to a forced A win. A draw under optimal play exhibits precisely this logical gap and does not contradict “B has no winning strategy.”

**Solution M3-3.** The board has one cell, and the player who claims it and completes the unique winning set immediately loses, while the other player wins. A, moving first, is forced to claim it, so A loses and B wins; no draw exists. Here an “additional own cell” causes defeat, violating the monotone-harmlessness required by the theorem. Thus this is not a counterexample within M3's scope.


## M4　Weights and Potential Functions

### M4.1　Theorem M4-A: A Strictly Decreasing Potential Guarantees Termination

**Theorem M4-A (standard potential-function/mono-variant argument; background in [T2], [T6], with a self-contained proof here).** Assign to every position \(p\) a nonnegative integer \(\Phi(p)\), and suppose there is a fixed positive integer \(c\) such that every legal move \(p\to q\) satisfies

\[
\Phi(q)\leq\Phi(p)-c.
\]

Then no infinite legal play starts from the initial position \(p_0\), and the number \(m\) of moves in any play satisfies

\[
m\leq\left\lfloor\frac{\Phi(p_0)}{c}\right\rfloor.
\]

There is no need to list every position in advance; the potential itself proves termination. It does not automatically supply a P/N type or a winning move.

**Proof.** Every move decreases the nonnegative integer by at least \(c\), so after \(m\) moves,

\[
0\leq\Phi(p_m)\leq\Phi(p_0)-mc.
\]

Hence \(mc\leq\Phi(p_0)\), giving the stated bound. An infinite play would make the number of moves exceed every finite bound, a contradiction. This completes the proof.

A potential controls only “how much longer play can last.” To decide further “who wins,” additional information about path lengths, terminal labels, or an outcome invariant is required.

### M4.2　Classical Example: A Transfer-and-Consume Game

A position is \((a,b)\), where \(a,b\) are nonnegative integers. Each move chooses exactly one legal action:

\[
(a,b)\to(a-1,b)\quad(a>0),
\]

or

\[
(a,b)\to(a+1,b-1)\quad(b>0).
\]

Normal play is used. The second action leaves \(a+b\) unchanged, so that unweighted sum cannot prove termination. Instead take the weighted potential

\[
\Phi(a,b)=a+2b.
\]

The first action decreases \(\Phi\) by 1. After the second action,

\[
(a+1)+2(b-1)=a+2b-1,
\]

so it also decreases by exactly 1. By Theorem M4-A, there are at most \(a+2b\) moves. More strongly, whenever \(a+2b>0\), either \(a>0\) or \(b>0\), and at least one action is legal. Thus no early terminal exists, and every play contains exactly

\[
L=a+2b
\]

moves.

Under normal play, if \(L\) is odd, the first player makes the last move and the second player then has no move and loses. If \(L\) is even, the second player makes the last move. Hence the initial position is N exactly when \(a+2b\) is odd and P exactly when it is even. This parity conclusion uses the additional structure that every path has the same length; it is not a consequence of every strictly decreasing potential.

For example, \((2,1)\) has \(L=4\) and is a P-position. One concrete play is

\[
(2,1)\to(1,1)\to(2,0)\to(1,0)\to(0,0),
\]

after four moves the first player faces the terminal position and loses. \((1,1)\) has \(L=3\) and is an N-position.

### M4.3　Theorem M4-B: A Modular Weight for a One-Pile Subtraction Game

Let \(S_n\) continue to denote the one-pile subtraction game in which a move removes 1 or 2 stones, and define

\[
w(n)=n\bmod3.
\]

**Theorem M4-B.** Under normal play,

\[
S_n\in P\quad\Longleftrightarrow\quad w(n)=0.
\]

If \(w(n)=1\), remove 1 stone to enter a P-position; if \(w(n)=2\), remove 2 stones to enter a P-position.

**Proof.** Use strong induction on \(n\). The position \(n=0\) is terminal P and satisfies \(w(0)=0\). Assume the claim for every smaller index.

If \(w(n)=0\), then for \(n\geq3\) the legal successors are \(n-1,n-2\), whose weights are respectively 2 and 1. By the induction hypothesis both are N-positions, so \(n\) is P. If \(w(n)=1\), removing 1 stone gives a successor of weight 0; if \(w(n)=2\), removing 2 stones gives a successor of weight 0. In both cases the induction hypothesis says that the successor is P, so the original position is N. The three weights exhaust all cases. This completes the proof.

In this example \(w(n)\) has the same numerical value as \(g(S_n)\), computed in Round 3, but that is a special fact about this game, not a general definition of “weight.” In particular, ordinary addition of modular weights of several components cannot directly serve as the outcome criterion for their sum. The independent sum of two copies of \(S_1\) is a P-position, while ordinary addition of the local weights gives \(1+1=2\). The correct total value from Round 4 is

\[
g(S_1+S_1)=1\oplus1=0.
\]

One-component weights, SG values of multiple components, and general termination potentials must therefore be used at separate levels.

### M4.4　When the Method Fails

| Out-of-scope use | Explicit counterexample or missing condition | Correct treatment |
|---|---|---|
| Requiring the potential only not to increase | A one-position self-loop leaves \(\Phi\) unchanged but permits infinite play | Every move must have a fixed positive decrease |
| Strict decrease without a uniform positive lower bound | The positive real sequence \(1,1/2,1/3,\ldots\) can decrease forever while consecutive differences tend to 0 | Use nonnegative integers or supply a separate fixed \(c>0\); “getting smaller” alone is insufficient |
| Treating a move bound as the length of optimal play | In Nim, the total number of stones gives a bound, but a player may empty a pile at once and finish earlier | Distinguish upper bounds, longest paths, and actual strategic paths |
| Treating termination as an outcome verdict | Terminating games with different legal-move structures can have different P/N types | Use backward induction, an outcome invariant, or SG theory separately |
| Omitting “all paths have equal length” but invoking parity | A general potential bounds only the maximum number of moves and does not make every path equally long | Prove separately that early termination is impossible and every move has a constant decrease |
| Adding local modular weights ordinarily in a sum game | \(S_1+S_1\) is a P-position, but the sum of its local weights is 2 | Use Round 4's XOR decomposition for finite impartial normal-play sums |

### M4.5　Exercises

**Exercise M4-1.** For the transfer-and-consume game, compute the potentials and P/N types of \((2,1)\) and \((1,1)\). Give a four-move play from \((2,1)\) and identify why the first player loses.

**Exercise M4-2.** Use Theorem M4-B to list the weights of \(S_0,\ldots,S_8\), and for every position of nonzero weight give a move into a P-position.

**Exercise M4-3.** Prove that \(S_1+S_1\) is a P-position although ordinary addition of its two local modular weights gives 2. Explain how to compute the correct total value.

**Exercise M4-4.** Construct examples showing separately that (a) “nonincreasing” does not guarantee termination, and (b) “strictly decreasing” positive reals without a uniform positive decrease also do not guarantee termination in finitely many moves.

### M4.6　Solutions

**Solution M4-1.** \(\Phi(2,1)=4\), so \((2,1)\) is a P-position; \(\Phi(1,1)=3\), so \((1,1)\) is an N-position. One four-move play is

\[
(2,1)\to(1,1)\to(2,0)\to(1,0)\to(0,0).
\]

The first player makes moves 1 and 3, while the second makes moves 2 and 4. The first player then has no legal move at \((0,0)\) and loses. Other legal choices change only the path, not the total of 4 moves.

**Solution M4-2.** The successive weights are

\[
0,1,2,0,1,2,0,1,2.
\]

For \(n\equiv1\pmod3\), remove 1 stone to reach \(n-1\); for \(n\equiv2\pmod3\), remove 2 stones to reach \(n-2\). Every resulting index has weight 0 and is P by Theorem M4-B. A position of weight 0 has no immediate move into P.

**Solution M4-3.** The two copies of \(S_1\) are completely independent and identical. After the first player empties one pile, the second empties the other, leaving the first player without a move and therefore losing. Thus \(S_1+S_1\) is a P-position. Ordinary addition of local modular weights gives \(1+1=2\), which cannot explain this zero value. The correct method uses \(g(S_1)=1\) and Round 4's XOR formula, obtaining \(1\oplus1=0\).

**Solution M4-4.**  
(a) Give a unique position one legal move back to itself, and assign it the constant potential 0. The potential does not increase, yet play may repeat forever.  
(b) Assign the \(k\)-th state potential \(1/(k+1)\), and move each time to the next index. The values remain positive and strictly decrease, but the decrease \(1/(k+1)-1/(k+2)\) tends to 0 as \(k\) increases. No uniformly fixed positive \(c\) exists, so play can continue forever. The examples show respectively that “nonincreasing” and “strictly decreasing without a uniform positive lower bound” both fail Theorem M4-A's hypothesis.

### M4.7　Evidence, Sources, and Limits of Verification

- Theorems M2, M3, M4-A, and M4-B are proved self-containedly in their units. [T2], [T4], and [T6] provide theoretical background only; they replace neither hypotheses nor arguments, and no page-by-page transcription with unverified page references is claimed.
- The two-row claiming game, omitted winning set, three-by-three tic-tac-toe draw, \(K_6\) colorings without draws, transfer-and-consume game, and subtraction weights can all be independently recomputed with the accompanying program. Finite enumeration supports only the listed finite facts and does not replace the general proofs of Theorems M2, M3, M4-A, and M4-B.
- See the [*Method Strategies Verification Log*](../验证·Verification/方法策略验证记录·Method%20Strategies%20Verification%20Log.md) for the results.
- This round enters neither partizan outcome classes, Conway numbers, nor a general theory of misère play; those remain interfaces for Round 6 and later boundaries.
