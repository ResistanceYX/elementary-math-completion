# 游戏谱系与分类：限定范围内的 L1 登记·Game Taxonomy and Classification: L1 Registration within a Frozen Scope

## 中文版

### 0. 本章任务与分类口径

本章属于 B1 第 7 轮，任务是把前六轮分散的模型、定理和方法放入同一张谱系图，并冻结一份可复核的代表对象登记表。本章不因某游戏著名就猜测其规则，不把分类当成求解，也不宣称穷尽所有组合游戏。

本章所说的**局部 L1 分类闭合**仅指：对明确冻结的代表对象，分类坐标完整、规则变体状态明确、可用理论有回指、禁用路径有反例或接口说明。它不表示这些游戏的所有位置已经解决，不表示所有参数族已有复杂度结论，也不授予 B1 整支 L1 或 L2。

分类依据回指 Bouton [P1]、Albert–Nowakowski–Wolfe [T2]、Berlekamp–Conway–Guy [T4]、Conway [T5a]、[T5b] 与 Siegel [T6]；完整书目信息见[《专著与原始文献》](../专著与原始文献·Monographs%20and%20Primary%20Sources.md)。具体定理仍见[《核心定理 I》](核心定理%20I·Core%20Theorems%20I.md)、[《核心定理 II》](核心定理%20II·Core%20Theorems%20II.md)、[《核心定理 III》](核心定理%20III·Core%20Theorems%20III.md)和[《方法目录》](方法目录·Method%20Catalog.md)。随附[独立验算与验证记录](../验证·Verification/游戏谱系验证记录·Game%20Taxonomy%20Verification%20Log.md)只复核明确列出的登记和有限反例。

### 1. 分类坐标与判定规程

#### 1.1 八坐标分类法

对一个规则对象 \(G\)，登记

\[
\mathfrak C(G)=(N,I,A,M,T,O,S,R).
\]

八个坐标依次如下。代码是程序使用的规范值；中文说明不能被流行游戏名称替代。

| 坐标 | 含义 | 规范值及判定重点 |
|---|---|---|
| \(N\) | 玩家数 | `two`、`other`、`variant` |
| \(I\) | 信息与随机性 | `perfect_deterministic`、`chance_hidden`、`variant` |
| \(A\) | 行动时序 | `alternating`、`simultaneous`、`variant` |
| \(M\) | 行动权与目标结构 | `impartial`、`partizan`、`symmetric_claiming`、`asymmetric_goals`、`not_applicable`、`variant` |
| \(T\) | 终止性 | `short`、`loopy`、`infinite`、`variant` |
| \(O\) | 结局规则 | `normal`、`misere`、`strong_no_draw`、`strong_draw`、`maker_breaker`、`scoring`、`not_applicable`、`variant` |
| \(S\) | 分量与资源结构 | `disjunctive`、`coupled`、`not_canonical`、`not_applicable`、`variant` |
| \(R\) | 规则冻结状态 | `frozen`、`variant` |

`short` 要求有限选项和有限终止递归，不只是“位置名称有限”。`disjunctive` 要求每步恰在一个独立分量行动，且该步不改变其他分量的合法行动或资源。`variant` 是有意的未知标记，不得被程序悄悄改成默认可解模型。

#### 1.2 判定规程 D7-A：先检查模型，再选择理论

**规程 D7-A（模型路由；依据 D3-A、D4-A、D6-A、M2、M3 的假设）。** 按以下顺序判定，顺序不可任意颠倒：

1. 若 \(R\) 为 `variant`，先登记 `UNFROZEN`，要求补全规则，不分配唯一理论路线。
2. 若玩家数、信息或行动时序不属于二人、完全信息、无随机、轮流行动，则分别进入 `OTHER_PLAYERS`、`CHANCE_HIDDEN` 或 `SIMULTANEOUS`。
3. 若 \(T\) 为 `loopy` 或 `infinite`，不得使用普通有限秩、后向归纳、SG 或有限 Conway 数结论。
4. 若 \(O\) 为 `normal`，再按 \(M\) 区分无偏与有偏；若 \(O\) 为强位置、misère、Maker–Breaker 或计分规则，则进入各自路线，不能先套正规玩法。
5. 只有在分量确实独立时，才把单分量结论提升为析取和公式。`coupled` 不排除整体位置图求解，但排除直接的分量异或分解。

**相容性证明。** 若规程进入无偏和分解路线，则前述检查已经逐项给出有限、终止、无偏、正规玩法与独立析取和，正是 D3-A 和 D4-A 的假设；若进入有偏正规玩法路线，则假设恰与 D6-A 相同。强位置路线另行保留获胜集、单调性、和局和先后手条件，只在其假设满足时使用 M2 或 M3。其余路线都发生在相应定理的假设之外，因此“不能用本定理”是逻辑结论，而不是计算能力不足的主观判断。证毕。

本规程只保证**理论与模型的相容性**。一个对象被路由到某理论，不等于该理论的算法已在可接受时间内求出所需位置。

### 2. 三条核心谱系

#### 2.1 有限、无偏、正规玩法与独立和

Nim、取子博弈与 Kayles 都属于这一主线。Nim 的每堆、取子博弈的各分量以及 Kayles 被行动分割出的各行，都可在规则确认后组成独立析取和。

Kayles 的一行木柱可一次击倒一根，或击倒相邻两根；被移除位置把剩余行分割为更短的独立行。双方行动集合相同，且每次行动减少剩余对象，所以该对象进入无偏正规玩法路线。此分类只说明可以使用逐位置 Grundy 递归与和分解，不在本章伪造所有行长的闭式解。

这一路线的理论链为

\[
\mathrm{D3-A}
\Longrightarrow
\mathrm{D3-C}
\Longrightarrow
\mathrm{D4-A}.
\]

对应 D3-A、D3-C、D4-A 与 D4-C。Nim 另由 D3-B 给出堆大小异或的专门公式；该公式不能无证明地搬到 Kayles。

#### 2.2 有限、有偏、正规玩法与独立和

Domineering、Blue–Red Hackenbush 与 Amazons 属于这一主线。Domineering 的竖／横行动权、Hackenbush 的蓝／红边所有权、Amazons 的各方亚马逊控制权都使双方选项可以不同。

Hackenbush 每步移除一条边，Amazons 每步还射出一个此后不可用的格子，Domineering 每步移除被覆盖格子；在各自有限棋盘或有限图上，这些规则都给出有限终止性。独立区域能否作为析取和，仍须检查行动是否跨区域耦合，不能只凭图形在视觉上分离。

这一路线使用四结局、负博弈、差位置比较与有限 Conway 数：

\[
\mathcal L,\mathcal R,\mathcal N,\mathcal P,
\qquad
G-H=G+(-H).
\]

D6-D 的有限数表示只适用于数字形式，不能据此断言 Domineering、Hackenbush 或 Amazons 的每个位置都是数。

#### 2.3 对称强位置博弈与 Maker–Breaker

强位置博弈的核心是占领棋盘元素并完成获胜集，不是“无法行动者负”。\(K_6\) 同色三角博弈和三乘三井字棋都有对称占格行动，但结局规则与正规玩法不同。

在 \(K_6\) 例中，M3 已用 Ramsey 有限论证排除和局，再由策略窃取推出先手必胜；该结论不提供显式首步。井字棋允许和局，M2 已证明本节所要求的静态配对不存在，而完整有限求解给出和局。二者说明“对称占格”并不自动意味着无和局，也不自动意味着存在配对方案。

Maker–Breaker 进一步允许双方目标不对称：Maker 试图完成获胜集，Breaker 只需阻止。M2 的配对条件可以直接支持 Breaker 的阻止策略，但“阻止对方”不能被改写成“自己完成获胜集”。这条谱系因此不能并入普通无偏 P／N 分类。

### 3. 接轨区与相邻谱系

#### 3.1 misère：同一行动图，不同终端规则

misère Nim 保留 Nim 的取堆行动，但把“无法行动者负”改为“无法行动者胜”。行动图没有变化，结局递归的终端值却发生变化，因此普通 SG 结论不能原样搬运。

第 4 轮已经复核：正规玩法下 \((1,1)\) 的当前行动者负，而 misère 下当前行动者胜；两边的局部单堆标记若仍机械写成 \(1\)，都会得到

\[
1\oplus1=0.
\]

这个相同异或值不能掩盖相反胜负。misère 对象应进入单独理论和问题登记，而不是被标成“已经由正规 Nim 解决”。

#### 3.2 共享额度：整体可解不等于分量可分解

设两堆各有一枚棋子，每步取一枚，但全局只剩一次行动额度。当前行动者取走任一堆后，对方因额度耗尽而无行动，所以当前行动者胜。若把两堆误当独立 Nim 分量，却会由

\[
(1,1)\mapsto(0,1),
\qquad
1\oplus1=0
\]

得到错误的 P 位预测。

共享额度对象的完整位置必须包含剩余额度。它仍是有限、无偏、正规玩法位置图，因而可以对**整体图**进行后向归纳或 Grundy 递归；被否定的是直接对局部分量值作异或，而不是一切无偏方法。随附程序直接复算 \(0\leq a,b,k\leq4\) 的 \(125\) 个位置，并核对每条对局长度恰为

\[
L=\min(k,a+b).
\]

在该有限范围内，当前行动者胜当且仅当 \(L\) 为奇数；这一计算不被提升为任意耦合资源的通用公式。

#### 3.3 loopy 与无限对象

单位置自环

\[
p\to p
\]

只有有限个位置，却允许无限对局，因此不是 `short`。另一端，

\[
n\to n+1
\qquad(n\in\mathbb N)
\]

给出无限位置链。二者都不能因“规则很简单”而获得普通有限秩。loopy 或无限理论需要另行定义终止、平局、确定性或其他结局语义，本章不提前展开。

#### 3.4 同时行动、随机隐藏信息与未冻结规则

石头剪刀布是同时行动对象，不进入轮流行动的组合博弈路线。含发牌随机性或隐藏手牌的计分牌戏进入 `CHANCE_HIDDEN`，不能仅因玩家轮流行动就称为完全信息组合博弈。

“Chess”若只写名称而不指定重复局面、五十回合、和局及终局规则，就不能冻结唯一的 \(T,O,R\) 坐标。此处不作任何现行规则状态断言；正确动作是标为 `UNFROZEN`，待规则变体明确后再分类。相同原则也适用于其他存在多种竞赛规则或地方规则的游戏。

### 4. 冻结的代表对象登记表

下表冻结 \(16\) 个代表对象。`route` 是理论路线，不是胜负答案；“已知依据”只回指本书已经证明的内容或共享书目，不添加未核的开放问题状态。

| 编号 | 对象 | 决定性坐标 | route | 已知依据与边界 |
|---|---|---|---|---|
| G01 | Nim | 短、无偏、正规、独立和 | `IMPARTIAL_SUM` | D3-B、D4-A；有完备异或判据 |
| G02 | 取 1 或 2 枚的取子博弈 | 短、无偏、正规、独立和 | `IMPARTIAL_SUM` | M4-B、D4-A；单堆模权重不等于和博弈权重 |
| G03 | Kayles | 短、无偏、正规、独立行 | `IMPARTIAL_SUM` | [T4]；可递归，未声称任意行长闭式解 |
| G04 | Domineering | 短、有偏、正规、独立区域 | `PARTIZAN_NORMAL` | D6-A—D6-D；小型位置已验算，不宣称全游戏求解 |
| G05 | Blue–Red Hackenbush | 短、有偏、正规、独立图分量 | `PARTIZAN_NORMAL` | [T4]、[T6]；数字形式只是特殊子类 |
| G06 | Amazons | 短、有偏、正规、独立区域 | `PARTIZAN_NORMAL` | [T2]；分类不代表具体局面已解 |
| G07 | \(K_6\) 同色三角博弈 | 短、对称占格、无和局 | `STRONG_NO_DRAW` | M3；非构造性先手必胜 |
| G08 | 三乘三井字棋 | 短、对称占格、允许和局 | `STRONG_DRAW` | M2、M3；完整有限求解为和局，静态配对不存在 |
| G09 | 配对型 Maker–Breaker | 短、目标不对称 | `MAKER_BREAKER` | M2；Breaker 阻止不等于 Maker 自己完成 |
| G10 | misère Nim | 短、无偏、misère | `MISERE` | 第 4 轮反例；普通 SG 不原样适用 |
| G11 | 共享额度 Nim | 短、无偏、正规、资源耦合 | `IMPARTIAL_COUPLED` | 整体图可递归，分量异或失效 |
| G12 | 单位置自环 | 有限位置、loopy | `LOOPY` | 无普通有限秩；有限位置不等于终止 |
| G13 | 无限位置链 | 无限、非终止 | `INFINITE` | D2 的有限性假设不满足 |
| G14 | 石头剪刀布 | 同时行动 | `SIMULTANEOUS` | 不属于本书交替行动模型 |
| G15 | 随机隐藏计分牌戏 | 随机、隐藏、计分 | `CHANCE_HIDDEN` | 不属于完全信息确定性模型 |
| G16 | 未指定规则的 Chess | 规则变体未冻结 | `UNFROZEN` | 先补规则，不能给唯一分类 |

### 5. 限定范围内的 L1 闭合裁决

#### 5.1 闭合清单

本轮对 G01—G16 的登记表作局部 L1 裁决，检查项如下。

| 检查项 | 本轮证据 | 未包含的过度结论 |
|---|---|---|
| 坐标完整 | 每对象均登记八坐标，未知项保留 `variant` | 不凭名称猜规则 |
| 路由相容 | 判定规程 D7-A 与程序输出一致 | 路由不等于求解完成 |
| 定理回指 | 核心路线回指 D3、D4、D6、M2、M3 | 不把书目当成新定理证明 |
| 失效反例 | 共享额度、自环、misère、和局均有登记 | 不把有限反例夸大为全领域否定 |
| 未知项处理 | 未冻结规则和未展开问题保留接口标记 | 不编造复杂度或未解状态 |

因此可以宣称：**这份冻结的十六对象谱系及其分类规程达到局部 L1 登记闭合**。不能宣称：B1 整支已经达到 L1；本书教程已经达到 L2；所有组合游戏已被穷尽；表中任一参数化游戏族已经因本次分类而全部解决。

#### 5.2 与第 8 轮的分工

本章只回答“对象是什么、应进入哪个模型、哪些定理可以合法使用”。“问题的输入如何编码、求解复杂度是什么、哪些参数族或开放问题截至何时仍未知”属于第 8 轮。把这些问题提前写成无来源的确定答案，会重新引入 B1-E03 与 B1-E04 已排除的错误。

### 6. 失效分析矩阵

| 错误推断 | 反例或问题根源 | 正确做法 |
|---|---|---|
| 凭游戏名称直接分配理论 | G16 的规则变体未冻结 | 先固定规则与 \(R\) 坐标 |
| 位置数有限就使用有限秩 | G12 的自环仍允许无限对局 | 检查 `short`，而非只数位置 |
| 双方合法行动相同就属于无偏正规玩法 | G07、G08 的占格行动相同，但获胜规则是强位置型 | 分别检查 \(M\) 与 \(O\) |
| 有偏正规玩法仍只有 P／N | G04 可产生 \(\mathcal L\) 或 \(\mathcal R\) | 使用四结局 |
| 图形分开就一定是析取和 | G11 的分量共享额度 | 检查一步是否改变其他分量资源 |
| 策略窃取总是直接推出先手必胜 | G08 允许和局 | 先排除和局，并保留非构造性边界 |
| 已分类就等于已求解 | G06 的分类不给出具体局面策略 | 把求解与复杂度问题留给相应单元 |
| 局部 L1 等于整支 L1／L2 | 本表只有 \(16\) 个代表对象，且教程尚有后续轮次 | 把裁决限定在冻结登记表内 |

### 7. 习题

1. 为 Kayles 写出八坐标中的关键坐标，并说明为什么可以使用 Grundy 递归，却不能直接照搬 Nim 的堆大小异或公式。
2. 比较 G07、G08、G09：三者的行动权与目标结构有何差别？策略窃取和配对策略分别能解决什么、不能解决什么？
3. 对共享额度 Nim，直接分析 \((a,b,k)=(1,1,1)\) 与 \((1,1,2)\) 的胜负，并解释为什么二者不矛盾于同一个局部分量异或式。
4. 构造一个只有有限个位置但不属于 `short` 的对象，再构造一个位置无限的对象。说明普通秩递归为何分别失效。
5. 为什么 G16 不能仅凭“Chess”这个名称获得唯一的 `route`？至少需要补哪些类型的规则信息？
6. 本轮对 G01—G16 宣告的局部 L1 闭合包含什么，又明确不包含什么？

### 8. 习题解答

1. Kayles 在规则冻结后为二人、完全信息、轮流行动、无偏、短、正规玩法，并可按独立行组成析取和。因此可对整行或和位置直接计算 Grundy 值。Nim 的公式依赖“可把任意正堆减小到任意更小非负堆”的专门行动结构；Kayles 的行动与分裂规则不同，必须先重新计算其位置图。
2. G07 与 G08 都是对称占格，但 G07 无和局，G08 允许和局；G09 的 Maker 与 Breaker 目标不对称。策略窃取对对称强位置博弈只能先排除后手强制获胜，另有无和局结论才能推出先手必胜；配对可以给出阻止对手完成获胜集的充分条件，但不是和局的必要条件，也不等于自己完成目标。
3. 当 \(k=1\) 时，当前行动者取一枚后全局额度耗尽，对方无行动，当前行动者胜。当 \(k=2\) 时，双方各取一枚后先手无行动，所以先手负。两例的局部单堆都可标记为 \(1\)，但 \(1\oplus1=0\) 描述的是独立 Nim 和，不包含共享额度 \(k\)，故不能用于这两个耦合位置。
4. 单位置自环 \(p\to p\) 只有有限位置却有无限对局；无限链 \(n\to n+1\) 则没有终端。前者违反无循环终止要求，后者连有限位置集也不满足。普通秩需要从终端向上作有限递归，这两种对象都不能直接获得该秩。
5. 需要固定重复局面与五十回合等终止细则、和局与终局规则、适用竞赛或地方规则版本。未固定这些信息时，\(T,O,R\) 均不能唯一确定，正确路线只能是 `UNFROZEN`，而不是猜测正规玩法或有限确定性。
6. 闭合内容包括十六个冻结对象的八坐标、理论路由、既有定理回指、失效反例与未知项标记。不包括所有游戏的穷尽列表、任意具体局面的求解、参数族复杂度结论、完整超现实数或 misère 理论，也不包括 B1 整支 L1 或 L2 评级。

### 9. 本轮闭合与后续接口

本轮建立了八坐标谱系、模型优先的判定规程、十六对象冻结登记表和局部 L1 闭合裁决。三条核心路线分别是有限无偏正规玩法、有限有偏正规玩法和强位置博弈；misère、资源耦合、loopy、无限、同时行动、随机隐藏信息及未冻结规则均被明确分流。

本轮没有新增具体游戏的大规模求解，没有给出开放问题或复杂度的现时状态，也没有修改既有定理。第 8 轮将在这个谱系上登记问题类型、复杂度证据与研究边界；该轮仍需单独开工，不因本章完成而自动启动。

# English Version

## 0. Purpose and Classification Criteria

This chapter belongs to Round 7 of B1. Its task is to place the models, theorems, and methods developed in the first six rounds into one taxonomy and to freeze a reproducible registry of representative objects. It does not guess rules merely because a game is well known, identify classification with solution, or claim to exhaust every combinatorial game.

**Local L1 classification closure** here means only that, for explicitly frozen representative objects, the classification coordinates are complete, the status of rule variants is explicit, applicable theory has a back-reference, and forbidden routes have counterexamples or interface notes. It does not mean that every position of these games has been solved, that every parametrized family has a complexity result, or that the whole B1 branch receives an L1 or L2 label.

The classification refers back to Bouton [P1], Albert–Nowakowski–Wolfe [T2], Berlekamp–Conway–Guy [T4], Conway [T5a], [T5b], and Siegel [T6]. Full bibliographic records appear in [Monographs and Primary Sources](../专著与原始文献·Monographs%20and%20Primary%20Sources.md). The actual theorems remain in [Core Theorems I](核心定理%20I·Core%20Theorems%20I.md), [Core Theorems II](核心定理%20II·Core%20Theorems%20II.md), [Core Theorems III](核心定理%20III·Core%20Theorems%20III.md), and the [Method Catalog](方法目录·Method%20Catalog.md). The accompanying [independent checks and verification log](../验证·Verification/游戏谱系验证记录·Game%20Taxonomy%20Verification%20Log.md) cover only the explicitly listed registrations and finite counterexamples.

## 1. Classification Coordinates and Decision Protocol

### 1.1 The Eight-Coordinate Classification

For a rules object \(G\), register

\[
\mathfrak C(G)=(N,I,A,M,T,O,S,R).
\]

The eight coordinates are as follows. The codes are the canonical values used by the program; a popular game name cannot replace the descriptive checks.

| Coordinate | Meaning | Canonical values and principal check |
|---|---|---|
| \(N\) | Number of players | `two`, `other`, `variant` |
| \(I\) | Information and chance | `perfect_deterministic`, `chance_hidden`, `variant` |
| \(A\) | Timing of actions | `alternating`, `simultaneous`, `variant` |
| \(M\) | Move rights and goal structure | `impartial`, `partizan`, `symmetric_claiming`, `asymmetric_goals`, `not_applicable`, `variant` |
| \(T\) | Termination | `short`, `loopy`, `infinite`, `variant` |
| \(O\) | Outcome rule | `normal`, `misere`, `strong_no_draw`, `strong_draw`, `maker_breaker`, `scoring`, `not_applicable`, `variant` |
| \(S\) | Component and resource structure | `disjunctive`, `coupled`, `not_canonical`, `not_applicable`, `variant` |
| \(R\) | Rules-freezing status | `frozen`, `variant` |

`short` requires finite options and finitely terminating recursion, not merely a finite-looking name for a position. `disjunctive` requires each move to occur in exactly one independent component without changing the legal moves or resources of other components. `variant` is an intentional unknown marker; the program must not silently replace it with a default solvable model.

### 1.2 Protocol D7-A: Check the Model before Choosing a Theory

**Protocol D7-A (Model routing; based on the hypotheses of D3-A, D4-A, D6-A, M2, and M3).** Apply the following decisions in order; the order is not freely interchangeable:

1. If \(R\) is `variant`, register `UNFROZEN` and request a completed ruleset instead of assigning a unique theoretical route.
2. If player count, information, or timing differs from two-player, perfect-information, chance-free, alternating play, route respectively to `OTHER_PLAYERS`, `CHANCE_HIDDEN`, or `SIMULTANEOUS`.
3. If \(T\) is `loopy` or `infinite`, do not invoke ordinary finite rank, backward induction, SG, or finite-Conway-number conclusions.
4. If \(O\) is `normal`, use \(M\) to distinguish impartial from partizan play. If \(O\) is strong-positional, misère, Maker–Breaker, or scoring, enter the corresponding route rather than applying normal play first.
5. Only when components are genuinely independent may a one-component result be promoted to a disjunctive-sum formula. `coupled` does not rule out solving the overall position graph, but it does rule out direct componentwise XOR decomposition.

**Compatibility proof.** If the protocol enters the impartial sum-decomposition route, the preceding checks have supplied exactly finiteness, termination, impartiality, normal play, and independent disjunctive sums, which are the hypotheses of D3-A and D4-A. If it enters the partizan normal-play route, the hypotheses are exactly those of D6-A. The strong-positional route separately retains winning sets, monotonicity, draws, and first-/second-player conditions and uses M2 or M3 only when their hypotheses hold. Every other route lies outside the hypotheses of the corresponding theorem. “This theorem does not apply” is therefore a logical conclusion, not a subjective judgment about computational ability. QED.

This protocol guarantees only **compatibility between theory and model**. Routing an object to a theory does not imply that the theory's algorithm has produced the desired position within an acceptable running time.

## 2. Three Core Lineages

### 2.1 Finite, Impartial, Normal-Play Games with Independent Sums

Nim, subtraction games, and Kayles belong to this main line. Individual Nim heaps, separate subtraction components, and the rows created by moves in Kayles can all form independent disjunctive sums after the rules have been checked.

In Kayles, a player knocks down either one pin in a row or two adjacent pins; removing them splits the remaining row into shorter independent rows. Both players have the same move sets, and every move reduces the remaining objects, so this object enters the impartial normal-play route. The classification only licenses position-by-position Grundy recursion and sum decomposition. It does not fabricate a closed-form solution for every row length in this chapter.

The theoretical chain for this route is

\[
\mathrm{D3-A}
\Longrightarrow
\mathrm{D3-C}
\Longrightarrow
\mathrm{D4-A}.
\]

These correspond to D3-A, D3-C, D4-A, and D4-C. Nim additionally has the heap-size XOR formula D3-B; that specialized formula cannot be transferred to Kayles without a new proof.

### 2.2 Finite, Partizan, Normal-Play Games with Independent Sums

Domineering, Blue–Red Hackenbush, and Amazons belong to this main line. Vertical/horizontal move rights in Domineering, blue/red edge ownership in Hackenbush, and control of one's own amazons in Amazons all allow the players' option sets to differ.

Every Hackenbush move removes an edge, every Amazons move also shoots an arrow onto a square that becomes unavailable thereafter, and every Domineering move removes covered cells. On their respective finite boards or graphs, these rules give finite termination. Whether separate regions form a disjunctive sum still requires checking that moves do not couple regions; visual separation alone is insufficient.

This route uses the four outcome classes, negatives, comparison through differences, and finite Conway numbers:

\[
\mathcal L,\mathcal R,\mathcal N,\mathcal P,
\qquad
G-H=G+(-H).
\]

The finite-number representation D6-D applies only to numeric forms. It does not imply that every position of Domineering, Hackenbush, or Amazons is a number.

### 2.3 Symmetric Strong Positional Games and Maker–Breaker

The defining feature of a strong positional game is claiming board elements and completing a winning set, not “the player unable to move loses.” Both the monochromatic-triangle game on \(K_6\) and three-by-three tic-tac-toe have symmetric claiming moves, but their outcome rules differ from normal play.

In the \(K_6\) example, M3 used a finite Ramsey argument to exclude draws and then strategy stealing to prove a first-player win; that conclusion supplies no explicit opening move. Tic-tac-toe permits draws. M2 proved that the static pairing required there does not exist, while exhaustive finite solution gives a draw. Together they show that symmetric claiming implies neither automatic exclusion of draws nor automatic existence of a pairing.

Maker–Breaker goes further by allowing asymmetric goals: Maker seeks to complete a winning set, while Breaker need only prevent this. The pairing condition in M2 directly supports Breaker's blocking strategy, but “preventing the opponent” cannot be rewritten as “completing one's own winning set.” This lineage therefore cannot be absorbed into the ordinary impartial P/N classification.

## 3. Interface Regions and Adjacent Lineages

### 3.1 Misère: The Same Move Graph with a Different Terminal Rule

Misère Nim retains Nim's heap-reducing moves but changes “the player unable to move loses” to “the player unable to move wins.” The move graph is unchanged, but the terminal values of the outcome recursion change, so ordinary SG conclusions cannot be transferred verbatim.

Round 4 already checked that the player to move loses at normal-play \((1,1)\) but wins under misère play. If the local one-heap labels are still mechanically written as \(1\) on both sides, either convention produces

\[
1\oplus1=0.
\]

This identical XOR value cannot hide the opposite outcomes. Misère objects belong in a separate theory and problem register rather than being marked “already solved by normal-play Nim.”

### 3.2 Shared Allowances: Whole-Graph Solvability Does Not Imply Component Decomposition

Consider two heaps of one stone each. A move removes one stone, but only one global move allowance remains. After the current player empties either heap, the opponent has no move because the allowance is exhausted, so the current player wins. Treating the heaps as independent Nim components would instead use

\[
(1,1)\mapsto(0,1),
\qquad
1\oplus1=0
\]

and incorrectly predict a P-position.

A complete position for the shared-allowance object must include the remaining allowance. It is still a finite, impartial, normal-play position graph, so backward induction or Grundy recursion can be applied to the **overall graph**. What fails is direct XOR of component values, not every impartial method. The accompanying program directly recomputes the \(125\) positions with \(0\leq a,b,k\leq4\) and checks that every play has length exactly

\[
L=\min(k,a+b).
\]

Within this finite range, the current player wins exactly when \(L\) is odd. This computation is not promoted to a universal formula for arbitrarily coupled resources.

### 3.3 Loopy and Infinite Objects

The one-position self-loop

\[
p\to p
\]

has finitely many positions but permits infinite play, so it is not `short`. At the other extreme,

\[
n\to n+1
\qquad(n\in\mathbb N)
\]

gives an infinite chain of positions. Neither acquires an ordinary finite rank merely because its rules are simple. Loopy or infinite theories require separate definitions of termination, draws, determinacy, or other outcome semantics, which this chapter does not develop prematurely.

### 3.4 Simultaneous Actions, Chance and Hidden Information, and Unfrozen Rules

Rock-paper-scissors is a simultaneous-action object and does not enter the alternating-move combinatorial-game route. A scoring card game with random dealing or hidden hands enters `CHANCE_HIDDEN`; alternating turns alone do not make it a perfect-information combinatorial game.

If “Chess” is given only as a name without specifying repetition, the fifty-move rule, draws, and terminal rules, then no unique \(T,O,R\) coordinates have been frozen. No assertion about the current state of any rules code is made here. The correct action is to mark the object `UNFROZEN` and classify it only after the rules variant is explicit. The same principle applies to every other game with multiple tournament or local rulesets.

## 4. Frozen Registry of Representative Objects

The following table freezes \(16\) representative objects. A `route` is a theoretical route, not an outcome answer. “Available basis” refers only to results already proved in this treatise or to the shared bibliography; no unverified open-problem status is added.

| ID | Object | Decisive coordinates | route | Available basis and boundary |
|---|---|---|---|---|
| G01 | Nim | Short, impartial, normal, independent sums | `IMPARTIAL_SUM` | D3-B, D4-A; complete XOR criterion available |
| G02 | Subtraction game removing 1 or 2 | Short, impartial, normal, independent sums | `IMPARTIAL_SUM` | M4-B, D4-A; one-heap modular weight is not a sum-game weight |
| G03 | Kayles | Short, impartial, normal, independent rows | `IMPARTIAL_SUM` | [T4]; recursion available, no closed form for arbitrary row lengths claimed |
| G04 | Domineering | Short, partizan, normal, independent regions | `PARTIZAN_NORMAL` | D6-A—D6-D; small positions checked, no whole-game solution claimed |
| G05 | Blue–Red Hackenbush | Short, partizan, normal, independent graph components | `PARTIZAN_NORMAL` | [T4], [T6]; numeric forms are only a special subclass |
| G06 | Amazons | Short, partizan, normal, independent regions | `PARTIZAN_NORMAL` | [T2]; classification does not solve particular positions |
| G07 | Monochromatic-triangle game on \(K_6\) | Short, symmetric claiming, no draws | `STRONG_NO_DRAW` | M3; nonconstructive first-player win |
| G08 | Three-by-three tic-tac-toe | Short, symmetric claiming, draws allowed | `STRONG_DRAW` | M2, M3; exhaustive finite solution is a draw, and the static pairing does not exist |
| G09 | Pairing-based Maker–Breaker | Short, asymmetric goals | `MAKER_BREAKER` | M2; Breaker blocking is not Maker completing a set |
| G10 | Misère Nim | Short, impartial, misère | `MISERE` | Round 4 counterexample; ordinary SG does not apply verbatim |
| G11 | Shared-allowance Nim | Short, impartial, normal, coupled resources | `IMPARTIAL_COUPLED` | Overall graph recursion available; componentwise XOR fails |
| G12 | One-position self-loop | Finite positions, loopy | `LOOPY` | No ordinary finite rank; finitely many positions do not imply termination |
| G13 | Infinite position chain | Infinite, nonterminating | `INFINITE` | The finiteness hypothesis of D2 fails |
| G14 | Rock-paper-scissors | Simultaneous actions | `SIMULTANEOUS` | Outside this treatise's alternating-play model |
| G15 | Random hidden scoring card game | Chance, hidden information, scoring | `CHANCE_HIDDEN` | Outside the perfect-information deterministic model |
| G16 | Chess with unspecified rules | Rules variant not frozen | `UNFROZEN` | Complete the rules first; no unique classification is available |

## 5. L1 Closure Verdict within the Frozen Scope

### 5.1 Closure Checklist

This round issues a local L1 verdict for the registry G01—G16 using the following checks.

| Check | Evidence in this round | Overreach not included |
|---|---|---|
| Complete coordinates | Every object has eight coordinates, with unknowns retained as `variant` | No guessing rules from names |
| Compatible routing | Protocol D7-A agrees with the program output | A route does not mean that solving is complete |
| Theorem back-references | Core routes point to D3, D4, D6, M2, and M3 | A bibliography is not treated as a new theorem proof |
| Failure counterexamples | Shared allowances, self-loops, misère, and draws are registered | Finite counterexamples are not exaggerated into a universal negation |
| Treatment of unknowns | Unfrozen rules and undeveloped problems retain interface markers | No complexity or open status is fabricated |

It is therefore legitimate to claim: **this frozen sixteen-object taxonomy and its classification protocol achieve local L1 registry closure**. It is not legitimate to claim that the whole B1 branch has reached L1, that the treatise has reached L2, that every combinatorial game has been exhausted, or that any parametrized game family in the table has been completely solved merely by this classification.

### 5.2 Division of Labor with Round 8

This chapter answers only: what the object is, which model it enters, and which theorems may legitimately be used. Questions about input encoding, solution complexity, and which parametrized families or open problems remain unknown as of a specified date belong to Round 8. Writing premature, unsourced answers would reintroduce exactly the errors excluded by B1-E03 and B1-E04.

## 6. Failure-Analysis Matrix

| Invalid inference | Counterexample or source of the defect | Correct practice |
|---|---|---|
| Assign a theory directly from a game's name | G16 has no frozen rules variant | Fix the rules and the \(R\) coordinate first |
| Use finite rank merely because there are finitely many positions | The self-loop G12 still permits infinite play | Check `short`, not just the number of positions |
| Treat identical legal moves as impartial normal play | G07 and G08 have identical claiming moves but strong-positional winning rules | Check \(M\) and \(O\) separately |
| Assume that partizan normal play still has only P/N | G04 can produce \(\mathcal L\) or \(\mathcal R\) | Use all four outcome classes |
| Assume that visually separate graphs form a disjunctive sum | Components in G11 share an allowance | Check whether a move changes resources in other components |
| Assume that strategy stealing always directly proves a first-player win | G08 permits draws | Exclude draws first and retain the nonconstructive boundary |
| Treat classification as solution | Classification of G06 gives no strategy for a particular position | Leave solving and complexity to the appropriate units |
| Identify local L1 with whole-branch L1/L2 | This table contains only \(16\) representatives, and later construction rounds remain | Restrict the verdict to the frozen registry |

## 7. Exercises

1. Give the decisive coordinates among the eight coordinates for Kayles, and explain why Grundy recursion is valid while Nim's heap-size XOR formula cannot simply be copied.
2. Compare G07, G08, and G09. How do their move rights and goal structures differ? What can strategy stealing and pairing respectively establish, and what can they not establish?
3. For shared-allowance Nim, analyze directly the outcomes at \((a,b,k)=(1,1,1)\) and \((1,1,2)\). Explain why the two results are not contradicted by one and the same local-component XOR expression.
4. Construct an object with finitely many positions that is not `short`, and then construct an object with infinitely many positions. Explain why ordinary rank recursion fails in each case.
5. Why cannot G16 receive a unique `route` from the name “Chess” alone? What types of rules information must at least be supplied?
6. What is included in this round's declaration of local L1 closure for G01—G16, and what is explicitly excluded?

## 8. Solutions

1. Once its rules are frozen, Kayles has two players, perfect information, alternating moves, impartiality, short play, normal play, and disjunctive sums formed by independent rows. Grundy values can therefore be computed directly for whole rows or sum positions. Nim's formula depends on the special move structure allowing any positive heap to be reduced to any smaller nonnegative heap. Kayles has different removal and splitting rules, so its position graph must first be recomputed.
2. G07 and G08 both use symmetric claiming, but G07 excludes draws while G08 permits them. In G09, Maker and Breaker have asymmetric goals. In a symmetric strong positional game, strategy stealing first excludes only a forced second-player win; a separate no-draw result is needed to conclude a first-player win. Pairing gives a sufficient condition for preventing the opponent from completing a winning set, but it is not necessary for a draw and does not amount to completing one's own goal.
3. When \(k=1\), the current player removes one stone, the global allowance is exhausted, and the opponent has no move, so the current player wins. When \(k=2\), the two players each remove one stone and the first player then has no move, so the first player loses. Each local one-stone heap can be labeled \(1\), but \(1\oplus1=0\) describes an independent Nim sum and contains no shared allowance \(k\). It therefore cannot be applied to these coupled positions.
4. The one-position self-loop \(p\to p\) has finitely many positions but infinite play; the infinite chain \(n\to n+1\) has no terminal position. The former violates acyclic termination, while the latter does not even satisfy a finite position set. Ordinary rank requires finite upward recursion from terminal positions and is not directly available in either object.
5. The termination details for repetition and the fifty-move rule, draw and terminal rules, and the applicable tournament or local rules version must be fixed. Until then, \(T,O,R\) cannot be uniquely determined. The only correct route is `UNFROZEN`, rather than guessing normal play or finite determinacy.
6. Closure includes the eight coordinates, theoretical routes, existing-theorem back-references, failure counterexamples, and unknown-item markers for the sixteen frozen objects. It excludes an exhaustive list of all games, solutions of arbitrary particular positions, complexity conclusions for parametrized families, the full surreal or misère theories, and an L1 or L2 rating for the whole B1 branch.

## 9. Round Closure and Later Interfaces

This round establishes the eight-coordinate taxonomy, the model-first decision protocol, the frozen sixteen-object registry, and the local L1 closure verdict. The three core routes are finite impartial normal play, finite partizan normal play, and strong positional games. Misère, coupled resources, loopy and infinite objects, simultaneous actions, chance and hidden information, and unfrozen rules are all routed separately.

No large-scale solution of a particular game, current open-problem status, or complexity result has been added, and no existing theorem has been modified. Round 8 will use this taxonomy to register problem types, complexity evidence, and research boundaries. That round still requires a separate start instruction and does not begin automatically upon completion of this chapter.
