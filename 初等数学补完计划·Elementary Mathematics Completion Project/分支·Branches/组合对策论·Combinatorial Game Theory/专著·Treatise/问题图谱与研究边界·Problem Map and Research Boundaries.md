# 问题图谱与研究边界：编码、复杂度与开放状态·Problem Map and Research Boundaries: Encodings, Complexity, and Open Status

## 中文版

### 0. 本章任务、核查日期与证据口径

本章属于 B1 第 8 轮，任务是把前几章的数学结论转化为一份可审计的问题图谱：每个问题必须写明对象、所求答案、输入编码、参数推广、证据类型和不能推出的结论。开放状态的核查截止日为 **2026-12-04**；该日期不是“永远未知”的保证，后续复核必须更新来源和日期。

本章使用[《游戏谱系与分类》](游戏谱系与分类·Game%20Taxonomy%20and%20Classification.md)的模型路由，并回指[《核心定理 I》](核心定理%20I·Core%20Theorems%20I.md)、[《核心定理 II》](核心定理%20II·Core%20Theorems%20II.md)、[《核心定理 III》](核心定理%20III·Core%20Theorems%20III.md)与[《方法目录》](方法目录·Method%20Catalog.md)。新增文献键及修订记录见[《专著与原始文献》](../专著与原始文献·Monographs%20and%20Primary%20Sources.md)。随附[验证记录](../验证·Verification/问题图谱验证记录·Problem%20Map%20Verification%20Log.md)区分一般证明、有限计算和外部文献登记。

本章不把“本书未计算”写成“学界未知”，不把“某固定棋盘已求解”写成参数族的渐近复杂度，也不把一般图推广的困难性强加给特殊行游戏。局部问题登记完成不授予 B1 整支 L1 或 L2。

### 1. 状态词表与登记规则

#### 1.1 七种主状态

| 状态 | 含义 | 最低证据要求 | 明确不代表 |
|---|---|---|---|
| `PROVED` | 本书给出完整证明；可含公开、可复跑的有限计算证书 | 假设、论证和有限证书边界齐全 | 不自动给出高效算法 |
| `COMPLEXITY_KNOWN` | 指定编码和推广下的复杂度结论有原始文献支持 | 写明决策问题、归约或算法来源 | 不等于每个位置都有闭式值 |
| `FINITE_COMPUTED` | 一个或多个明确有限实例已经计算 | 写明实例、程序范围及本地／外部来源 | 不等于无穷参数族已经解决 |
| `OPEN_AS_OF` | 截至核查日，所指定问题仍开放 | 原始或近期来源及持续维护记录交叉核查 | 不等于永久不可解 |
| `PREPRINT_CLAIM` | 预印本给出新证明主张，但本轮不按同行评审定论处理 | 预印本版本、日期和具体主张 | 不等于本书已独立复核全部证明 |
| `UNFROZEN` | 规则、输入或推广方式尚未固定 | 列出缺失字段 | 不等于学术上的开放问题 |
| `NOT_CHECKED` | 本书本轮没有完成状态核查 | 写明未核查对象 | 不等于学界未知 |

`FINITE_COMPUTED` 另设 `local` 与 `external` 证据属性：前者由本分支程序实际复算，后者只登记原始文献报道，不能伪称已经重现其搜索。一个条目可以有附加的已知上界，但只能有一个主状态；例如“已知属于 PSPACE、精确完备性仍开放”的主状态是 `OPEN_AS_OF`，上界另列。

#### 1.2 问题登记的七个必填字段

每条登记依次回答：

1. **对象与规则**：哪个游戏或位置族，采用正规玩法、misère、强位置还是其他结局；
2. **精确问题**：判胜负、求 Grundy 值、求有偏博弈值、找一步获胜行动，还是求完整策略；
3. **输入编码**：显式位置图、二进制堆大小、显式图、任意棋盘位置，还是仅给二进制棋盘边长；
4. **推广方式**：固定有限实例、单行长度、任意图、任意 \(n\times n\) 棋盘或其他参数族；
5. **主状态与证据**：使用上述词表并给出来源键；
6. **核查日期**：现时状态统一登记到 2026-12-04；
7. **不可推出项**：明确该证据不支持哪些更强结论。

缺少前三项时，复杂度记号往往没有确定含义。例如，一个固定的 \(K_6\) 或三乘三井字棋只有有限答案；只有另行规定棋盘和参数如何增长，才可以讨论渐近复杂度。

### 2. 显式图、隐式图与紧凑输入

#### 2.1 定理 D8-A：显式有限 DAG 上的线性算法

**模型与输入。** 给定有限无偏正规玩法的位置有向无环图 \((V,E)\)，边 \(v\to w\) 表示一个合法行动；全部顶点和边均由输入显式列出。无行动者负。令 \(W(v)\) 表示当前行动者在 \(v\) 是否必胜，\(g(v)\) 为 Grundy 值，则

\[
W(v)=\bigvee_{(v,w)\in E}\neg W(w),
\qquad
g(v)=\operatorname{mex}\{g(w):(v,w)\in E\}.
\]

**算法与证明。** 先求一个拓扑序，再按逆拓扑序处理顶点。处理 \(v\) 时，所有后继 \(w\) 均已完成，因此可以直接由上述递归求值。终端的 \(W\) 为假、Grundy 值为零；归纳步恰好是 D3-A 与 D3-C 的定义，故全部值正确。

每条边在胜负扫描和 Grundy 后继集收集中只处理常数次；每个顶点的 mex 可从零开始扫描，并在不超过出度加一次尝试后停止。因此总时间为

\[
O(|V|+|E|),
\]

拓扑队列、胜负数组、Grundy 数组及 mex 标记所需额外工作空间为 \(O(|V|)\)，不计只读输入的存储。这里的“线性”是相对于**显式图编码长度**，不是相对于某个隐式游戏名称或紧凑参数的二进制长度。证毕。

**适用与失效。** 共享额度 Nim 的整体位置图若被完整展开，也可以使用 D8-A；这仍不授权对各局部分量直接异或。若图含自环，则没有覆盖全部顶点的上述逆拓扑递归，D8-A 不适用。若规则只给一个紧凑棋盘而位置图可能指数大，构造并列出 \(V,E\) 的成本不能省略。

#### 2.2 引理 D8-B：多项式有界对局的 PSPACE 上界

**假设。** 一个位置编码长度为 \(s\)；当前位置及搜索栈单帧可用 \(s\) 的多项式空间表示，合法后继可在多项式空间内逐个生成，并且从初始位置出发的对局长度有 \(s\) 的多项式上界。

**结论与证明。** 深度优先搜索只保存当前路径上的多项式多层栈帧，逐层枚举后继并递归计算当前行动者是否有获胜行动。搜索可耗费指数时间，但工作空间仍是多项式，所以该胜负判定属于 PSPACE。证毕。

这是上界而非完备性。要得到 PSPACE-完备，还必须另有 PSPACE-困难性归约。对显式给出的 \(N\) 格 Domineering 棋盘，每步消耗两格，至多进行 \(\lfloor N/2\rfloor\) 步，因此 D8-B 给出 PSPACE 上界。若输入只含二进制边长 \(m,n\)，则 \(N=mn\) 可能相对于输入长度是指数，上述论证不能直接改写成关于 \(\log(mn)\) 的多项式空间结论。

#### 2.3 定理 D8-C：二进制 Nim 输入的紧凑算法

**输入与结论。** 给定 \(k\) 个以二进制表示的非负堆大小 \(a_1,\ldots,a_k\)，令

\[
s=a_1\oplus\cdots\oplus a_k,
\qquad
b=a_i\oplus s.
\]

Bouton 定理给出当前行动者必胜当且仅当 \(s\ne0\)。若 \(s\ne0\)，取其最高非零位，至少一个 \(a_i\) 在该位为一；对这个堆有 \(b<a_i\)，把它减到 \(b\) 就使新异或值为零。因此判定胜负并输出一步获胜行动，不需展开堆的全部位置。

在堆大小占常数个机器字的字 RAM 模型中，这需要 \(O(k)\) 次运算。若明确采用比特复杂度，令输入长度满足

\[
L=\Theta\!\left(k+\sum_{i=1}^{k}\log(2+a_i)\right),
\]

则按字块求异或、找最高位及扫描各堆合计为 \(O(L)\) 比特运算。证毕。

逐堆检查 \(b<a_i\) 还能枚举全部“把哪一堆减到多少”的获胜行动；每堆至多一个这样的目标值。该结论依赖 Nim 的特殊行动结构，不能由 D8-A 或 SG 定理自动推广到 Kayles、Node-Kayles 或有偏博弈。

### 3. Kayles 主线及其不同推广

#### 3.1 定理 D8-D：标准行 Kayles 的周期解

**规则与递归。** 一行有 \(n\) 根木柱，每步移除一根或相邻两根；剩余各段形成独立析取和，正规玩法。定义

\[
\mathcal S_r(n)=\{g(a)\oplus g(b):a,b\geq0,\ a+b=n-r\},
\]

其中只在 \(n-r\geq0\) 时采用相应集合，否则视为空集。于是

\[
g(0)=0,
\qquad
g(n)=\operatorname{mex}\bigl(\mathcal S_1(n)\cup\mathcal S_2(n)\bigr).
\]

这里 \(a,b\) 是移除位置两侧的剩余行长，无序对不会增加新的异或值。该递归来自直接行动描述与 D4-A，不把 Nim 的堆大小公式当作前提。

**有限前缀。** 下表逐项列出所需初值；每行按相应 \(n\) 的递增顺序给出 Grundy 值。

| \(n\) 范围 | Grundy 值 |
|---|---|
| 0–11 | 0，1，2，3，1，4，3，2，1，4，2，6 |
| 12–23 | 4，1，2，7，1，4，3，2，1，4，6，7 |
| 24–35 | 4，1，2，8，5，4，7，2，1，8，6，7 |
| 36–47 | 4，1，2，3，1，4，7，2，1，8，2，7 |
| 48–59 | 4，1，2，8，1，4，7，2，1，4，2，7 |
| 60–70 | 4，1，2，8，1，4，7，2，1，8，6 |
| 71–82 | 7，4，1，2，8，1，4，7，2，1，8，2 |

**周期结论。** 对一切 \(n\geq71\)，

\[
g(n+12)=g(n),
\qquad
g(n)=g\bigl(71+(n-71)\bmod12\bigr).
\]

最后的周期前例外位于 \(n=70\)，因为 \(g(70)=6\)，而 \(g(82)=2\)。这一历史结果见 Guy–Smith [P5]；本书另给出以下可复算的归纳证书。

**证明。** 直接按递归计算 \(g(0),\ldots,g(166)\)，并核验

\[
g(n)=g(n-12)
\qquad(83\leq n\leq166).
\]

对 \(n\geq167\) 作强归纳，假设对所有 \(83\leq j<n\) 已有 \(g(j)=g(j-12)\)。固定 \(r\in\{1,2\}\)。

若一个 \(n\) 行位置的行动分裂为 \(a+b=n-r\)，则 \(a+b\geq165\)，所以至少一个下标不小于 \(83\)。不妨设 \(a\geq83\)。把它换成 \(a-12\)，便得到 \(n-12\) 行位置的合法行动；归纳假设保证 \(g(a-12)=g(a)\)，故异或值不变。

反过来，若一个 \(n-12\) 行位置的行动满足 \(a+b=n-12-r\)，则 \(a+b\geq153\)，所以至少一个下标不小于 \(71\)。不妨设 \(a\geq71\)。把它换成 \(a+12\)，便得到 \(n\) 行位置的合法行动；此时 \(83\leq a+12<n\)，归纳假设仍保证 Grundy 值不变。

因此 \(n\) 与 \(n-12\) 的后继 Grundy 值集合完全相同，mex 也相同。结合有限基段，周期关系对所有 \(n\geq83\) 成立；再覆盖 \(71\leq n\leq82\) 的基段等式，即得所有 \(n\geq71\) 的结论。证毕。

这段证明中，有限枚举只负责可复核的基段，无穷延伸由归纳完成，二者不可缺一。对以二进制给出的单个 \(n\)，先与有限阈值比较，必要时做一次模 \(12\) 约化再查表；对二进制行长的析取和，逐行查表后异或。按总输入比特长度计，这为正规玩法行 Kayles 给出多项式时间算法。它不对 misère Kayles 作同样的周期声明。

#### 3.2 Node-Kayles 与一般图推广

Node-Kayles 的输入是显式有限无向图。每步选择一个剩余顶点，并删除该顶点及其全部邻居；无法行动者负。Schaefer 证明其胜负判定为 PSPACE-完备；同一原始论文还给出 Directed Generalized Geography 的 PSPACE-完备性 [P6]。这两项登记为 `COMPLEXITY_KNOWN`，并不提供每个图的简洁 Grundy 公式。

一般图困难性与标准行 Kayles 的多项式算法不矛盾，因为后者是高度受限的不同规则对象。特别是，路径上的 Node-Kayles 也不是标准行 Kayles：在两顶点路径上，Node-Kayles 任选一个顶点都会删除两个顶点，而标准 Kayles 还允许只移除一根木柱。因此

\[
g_{\mathrm{NK}}(P_2)=1,
\qquad
g_{\mathrm{Kayles}}(2)=2.
\]

即使另有一种规则恰好把原游戏表示为推广的特例，一般推广的 PSPACE-困难性也不会自动证明该特例困难；归约方向必须另行给出。

#### 3.3 Arc-Kayles 的 2026 年预印本状态

Arc-Kayles 在一般无向图上进行：每步选择一条剩余边并删除其两个端点。Bonnet 于 2026 年发布的预印本给出 Arc-Kayles 为 PSPACE-完备的证明主张 [P12]。本章将其登记为 `PREPRINT_CLAIM`，核查日为 2026-12-04；本书没有把整套归约逐行复写成自己的定理，也不把预印本状态改写成同行评审结论。

网格 Cram 是把无向骨牌放置限制到网格图，Domineering 还进一步区分双方可用的方向。一般图 Arc-Kayles 的新结果不会自动给出这两个受限对象的 PSPACE-困难性；“推广困难”与“特例困难”不是同一个命题。

### 4. 有偏棋盘：已知完备性、开放精确复杂度与有限求解

#### 4.1 Amazons：一般位置与常数棋子限制均已关闭

问题输入为任意 \(n\times n\) Amazons 位置及当前行动方，问题是该方是否有必胜策略。Hearn 给出 PSPACE-困难性，并用对局步数的多项式界得到 PSPACE 成员资格，因此广义 Amazons 为 PSPACE-完备 [P7]。Furtak、Kiyomi、Uno 与 Buro 在同年的 IJCAI 论文中给出两条独立归约路线，也得到 PSPACE-完备性 [P8]。

Hearn 的 2005 年预印本摘要曾把“只使用常数个 amazons”列为剩余开放问题；但 [P8] 的 Geography 归约只产生黑白各一枚 Amazon 的位置，并证明该受限问题仍 PSPACE-完备。因此截至本轮核查日，这一特定限制不能继续登记为开放。一般位置和每方一枚的版本均为 `COMPLEXITY_KNOWN`，而不是 `OPEN_AS_OF`。

这些结论针对任意广义位置的胜负判定。它们不给出标准固定初始棋盘的答案，也不说明每个残局的 Conway 值容易计算。

#### 4.2 Domineering：PSPACE 上界与精确复杂度缺口

冻结的问题版本是：输入一个显式给出的有限网格子棋盘，允许有空缺格，并指定当前由 Vertical 还是 Horizontal 行动；双方分别只能竖放或横放骨牌，正规玩法，问当前行动方是否必胜。

由 D8-B，该版本属于 PSPACE。可是近期同行评审论文仍把一般 Domineering 的时间复杂度记为未知 [P11]，持续维护的复杂度图谱也把精确复杂度列为开放、只登记 PSPACE 上界 [D3]。故本章给它的主状态为 `OPEN_AS_OF`，核查日为 2026-12-04；不能写成 PSPACE-完备，也不能因为某些窄棋盘有多项式算法就写成属于 P。

这里的开放对象不包括“所有已经发表的固定棋盘答案都未知”。例如，\(8\times8\) 标准棋盘已被计算为先手必胜 [P9]，\(11\times11\) 初始棋盘也已被求解为先手必胜，且无论 Vertical 或 Horizontal 谁先都成立 [P10]。这两项是 `FINITE_COMPUTED` 的外部证据，不是本章程序重现的结果，更不改变一般参数族的精确复杂度状态。

#### 4.3 Grundy's game：有限前缀与周期性开放

Grundy's game 要求把一堆拆成两个**大小不同**的非空堆；不能再拆时当前行动者负。其单行递归为

\[
h(0)=h(1)=h(2)=0,
\]

\[
h(n)=\operatorname{mex}\{h(a)\oplus h(n-a):1\leq a<n-a\}
\qquad(n\geq3).
\]

条件 \(a<n-a\) 同时排除了相等拆分和重复无序对。OEIS A002188 登记了该序列及原始书目 [D2]，Flammenkamp 的持续维护表在本轮访问时仍把 Grundy's Game 列在未解决对象中 [D1]。因此“序列 \(h(n)\) 是否最终周期”登记为 `OPEN_AS_OF`，核查日为 2026-12-04。

随附程序独立计算 \(h(0),\ldots,h(511)\) 并与 OEIS 初值交叉核对。这个有限前缀既没有证明最终周期，也没有证明永不最终周期；无论在其中观察到多少次重复块，都不能替代 D8-D 那样的全归纳证书。

### 5. 问题总表与失效矩阵

#### 5.1 七字段问题登记

下表的“核查日”统一指本书本轮完成该条登记的时间，不声称其他日期也自动有效。复杂度结论总与同行的对象、编码和推广方式绑定。

| 编号 | 对象与规则 | 精确问题 | 输入编码与推广 | 主状态与证据 | 核查日 | 不可推出项 |
|---|---|---|---|---|---|---|
| Q01 | 显式有限无偏正规 DAG | 求全部位置的胜负与 Grundy 值 | 邻接表，遍历全部有限 DAG | `PROVED`；D8-A | 2026-12-04 | 不推出隐式棋盘同样线性 |
| Q02 | 正规 Nim | 判定胜负并枚举减堆型获胜行动 | 二进制堆长，任意有限堆数 | `PROVED`；D8-C | 2026-12-04 | 不推广到耦合额度或任意无偏游戏 |
| Q03 | 正规标准行 Kayles | 求单行及行析取和的 Grundy 值 | 二进制行长，任意有限行数 | `PROVED`；D8-D、[P5] | 2026-12-04 | 不覆盖 misère 或一般图规则 |
| Q04 | 正规 Grundy's game | 序列是否最终周期 | 二进制下标，单行无限序列 | `OPEN_AS_OF`；[D1]、[D2] | 2026-12-04 | 有限前缀不证明周期或非周期 |
| Q05 | 一般无向图 Node-Kayles | 当前行动方是否必胜 | 显式图，推广到全部有限图 | `COMPLEXITY_KNOWN`；PSPACE-完备，[P6] | 2026-12-04 | 不推出标准行 Kayles 困难 |
| Q06 | Directed Generalized Geography | 当前行动方是否必胜 | 显式有向图与起点，全部有限实例 | `COMPLEXITY_KNOWN`；PSPACE-完备，[P6] | 2026-12-04 | 不给出任意位置图的多项式算法 |
| Q07 | 一般无向图 Arc-Kayles | 当前行动方是否必胜 | 显式图，推广到全部有限图 | `PREPRINT_CLAIM`；PSPACE-完备证明主张，[P12] | 2026-12-04 | 不升级为同行评审定论，不转移到 Cram |
| Q08 | 广义 Amazons，含每方一枚 | 当前行动方是否必胜 | 任意方阵位置，含 AMAZONS-2 | `COMPLEXITY_KNOWN`；PSPACE-完备，[P7]、[P8] | 2026-12-04 | 不求解所有固定初始棋盘或全部 Conway 值 |
| Q09 | 正规 Domineering | 当前行动方是否必胜，精确复杂度为何 | 显式任意有限网格子棋盘与行动方 | `OPEN_AS_OF`；PSPACE 上界，D8-B、[P11]、[D3] | 2026-12-04 | 不宣称 PSPACE-困难、完备或属于 P |
| Q10 | 固定 \(8\times8\) 与 \(11\times11\) Domineering | 标准初始棋盘先手是否必胜 | 两个固定实例，无渐近推广 | `FINITE_COMPUTED external`；[P9]、[P10] | 2026-12-04 | 不推出参数族复杂度，不由本书复现 |
| Q11 | 正规一般网格 Cram | 当前行动方是否必胜，精确复杂度为何 | 显式任意有限网格子棋盘 | `OPEN_AS_OF`；PSPACE 上界，D8-B、[P11]、[D3] | 2026-12-04 | 不宣称 PSPACE-困难、完备或属于 P，也不借 Q07 推断 |
| Q12 | 本书有限证书 | 指定算法、前缀与全部获胜行动是否吻合 | 本章程式列明的有限实例集 | `FINITE_COMPUTED local`；随附验算与日志 | 2026-12-04 | 不替代无穷定理、外部大型搜索或原始归约 |

Q09 与 Q11 都有 PSPACE 上界而精确复杂度开放，但二者的行动权不同，任何一方的困难性都不能由另一方自动得到。`NOT_CHECKED` 仍保留给本书确实未核查的其他对象，绝不解释为学界未知。Q12 则把本书实际运行过的有限计算与外部文献结果分开。

#### 5.2 失效矩阵

| 表面推断 | 失效原因 | 合法替代 |
|---|---|---|
| 显式位置图可线性求解，所以紧凑棋盘也可线性求解 | 显式图可能相对棋盘编码指数膨胀 | 先写清编码，再使用 D8-A 或专门算法 |
| Nim 有异或公式，所以共享总额度的分量也能逐分量异或 | 一步可消耗多个分量的共同资源，破坏析取和 | 展开整体状态图，或另证独立分解 |
| 行 Kayles 有周期解，所以 Node-Kayles 容易 | 行动规则与输入族均不同 | 分别使用 D8-D 与一般图复杂度结果 |
| 一般图游戏困难，所以它的每个受限特例都困难 | 一般归约未必落入该特例 | 构造保留于特例内的归约，或给出特例算法 |
| 固定大棋盘被计算机求解，所以参数族属于 P | 单个实例没有渐近输入长度 | 另登记 `FINITE_COMPUTED external` |
| 对局在 PSPACE，所以它是 PSPACE-完备的 | 成员资格不含困难性 | 另找从已知困难问题的归约 |
| 预印本写了证明，所以可登记为同行评审定论 | 发表状态与证明复核是额外证据维度 | 保留 `PREPRINT_CLAIM` 和版本日期 |
| 有限 Grundy 前缀重复多次，所以永远周期 | 有限模式可以被后续例外打断 | 像 D8-D 一样补足双向归纳 |

### 6. 习题、解答与本章闭合边界

#### 习题

1. 在五个位置的显式 DAG 中，边为 \(0\to1\)、\(0\to2\)、\(1\to3\)、\(2\to3\)、\(2\to4\)，而 \(3,4\) 无出边。按逆拓扑序求每个位置的胜负与 Grundy 值，并核验位置 \(0\) 的 mex 两项性质。
2. 对 Nim 位置 \((14,11,7)\) 求异或值，并用 D8-C 枚举**全部**“选择一堆并减到某值”的获胜行动。
3. 用 D8-D 求 \(g(167)\)，再判定三行 Kayles 位置 \((72,83,70)\) 是 P 位置还是 N 位置。
4. 分别解释两顶点路径上的 Node-Kayles 与两根木柱的标准 Kayles 为什么 Grundy 值不同，并说明这为何不与 SG 定理矛盾。
5. 为下列登记选择状态并写出不可推出项：已发表的固定 \(8\times8\) Domineering 先手胜；任意显式 Domineering 子棋盘的精确复杂度；2026 年 Arc-Kayles 完备性预印本；一般网格 Cram 的精确复杂度。
6. 从 Grundy's game 递归手算 \(h(3),\ldots,h(8)\)。若某段有限输出连续重复，能否据此把 Q04 改为 `PROVED`？

#### 解答

1. 终端 \(3,4\) 都是先手负且 Grundy 值为 \(0\)。位置 \(1,2\) 都能到终端，故先手胜；各自的后继 Grundy 值集合都是 \(\{0\}\)，所以值均为 \(1\)。位置 \(0\) 的两个后继都是先手胜位置，故位置 \(0\) 先手负，并且

\[
g(0)=\operatorname{mex}\{1\}=0.
\]

这里 \(0\notin\{1\}\)，且没有小于 \(0\) 的非负整数需要由后继实现，所以 mex 的两项性质都成立。这也说明必须逐项查看当前位置的后继，不能借用其他位置的集合。
2. 异或值为 \(14\oplus11\oplus7=2\neq0\)，故当前行动方必胜。三个目标分别为

\[
14\oplus2=12<14,
\qquad
11\oplus2=9<11,
\qquad
7\oplus2=5<7.
\]

所以全部获胜行动是 \(14\to12\)、\(11\to9\)、\(7\to5\)，每一步都使新异或值为零。
3. 因 \(167-71=96\) 是 \(12\) 的倍数，\(g(167)=g(71)=7\)。同理 \(g(72)=4\)、\(g(83)=7\)，而有限表给出 \(g(70)=6\)。总和值为

\[
4\oplus7\oplus6=5\neq0,
\]

故 \((72,83,70)\) 是 N 位置。
4. 在 \(P_2\) 上，Node-Kayles 第一步必删去两个顶点，唯一后继是终端，所以 \(g_{\mathrm{NK}}(P_2)=1\)。标准 Kayles 的两柱行既可删一根而留下一个非终端单柱，也可删两根到终端，所以后继值为 \(\{0,1\}\)，故 \(g_{\mathrm{Kayles}}(2)=2\)。两者不是同一游戏，当然无须具有相同 Grundy 值；SG 定理只要求每个游戏内部的选项和和博弈分解定义一致。
5. 固定 \(8\times8\) 结果是 `FINITE_COMPUTED external`，不能推出参数族复杂度；任意显式 Domineering 子棋盘与一般网格 Cram 的精确复杂度均为 `OPEN_AS_OF`，已知上界是 PSPACE，不能补写困难性；Arc-Kayles 条目为 `PREPRINT_CLAIM`，不能升级为同行评审定理，也不能转移到 Cram 或 Domineering。
6. 依次由不等拆分得到

\[
h(3)=1,
\quad h(4)=0,
\quad h(5)=2,
\quad h(6)=1,
\quad h(7)=0,
\quad h(8)=2.
\]

例如 \(h(8)=\operatorname{mex}\{0,1,3\}=2\)。有限输出中的重复只产生一个待检验猜想，不能覆盖任意大的下标，所以不能把 Q04 改为 `PROVED`；还需要像 D8-D 那样的全归纳证明或新的数学论证。

#### 本章闭合边界

本章完成的是指定问题版本的登记、四个本书算法／周期命题的证明、有限计算证书以及来源边界，不宣称已经求解 Q04、Q09 或 Q11，也不独立复现 Q10 的外部搜索。Q07 保留预印本证据等级。对第 7 章已登记的游戏，复杂度或固定实例结果只补充相应坐标，不回写为整支游戏的 L1／L2 成熟度提升。

从“会计算一个小例子”到“掌握一类问题”，至少还要依次通过模型冻结、编码说明、证明或来源、反例边界和状态日期五道检查。缺少任何一道，都应缩小结论，而不是扩大措辞。

# English Version

## 0. Scope, Verification Date, and Evidential Policy

This chapter belongs to Round 8 of B1. Its task is to turn the mathematical conclusions of earlier chapters into an auditable problem map: every problem must state its object, requested answer, input encoding, parameterized generalization, evidence type, and prohibited conclusions. The verification cutoff for open status is **2026-12-04**. This date is no guarantee of permanent ignorance; later review must update both sources and date.

The chapter uses the model routing of [Game Taxonomy and Classification](游戏谱系与分类·Game%20Taxonomy%20and%20Classification.md) and refers back to [Core Theorems I](核心定理%20I·Core%20Theorems%20I.md), [Core Theorems II](核心定理%20II·Core%20Theorems%20II.md), [Core Theorems III](核心定理%20III·Core%20Theorems%20III.md), and the [Method Catalog](方法目录·Method%20Catalog.md). New source keys and revision records appear in [Monographs and Primary Sources](../专著与原始文献·Monographs%20and%20Primary%20Sources.md). The accompanying [verification log](../验证·Verification/问题图谱验证记录·Problem%20Map%20Verification%20Log.md) separates general proofs, finite computations, and external-literature registrations.

The chapter never rewrites “not computed by this book” as “unknown to the research community,” never turns a solved fixed board into an asymptotic complexity statement about a parameterized family, and never imposes the hardness of a general graph extension on a special row game. Completing local problem registrations grants neither L1 nor L2 to the whole B1 branch.

## 1. Status Vocabulary and Registration Rules

### 1.1 Seven Main Statuses

The status vocabulary is:

| Status | Meaning | Minimum evidence requirement | Explicitly does not mean |
|---|---|---|---|
| `PROVED` | This book gives a complete proof, possibly including a public rerunnable finite certificate | Assumptions, argument, and finite-certificate boundary are complete | No efficient algorithm is automatic |
| `COMPLEXITY_KNOWN` | A complexity conclusion under a specified encoding and generalization has primary-source support | State the decision problem and the reduction or algorithm source | Not every position has a closed-form value |
| `FINITE_COMPUTED` | One or more specified finite instances have been computed | State the instances, program scope, and local/external attribution | An infinite parameterized family has not thereby been solved |
| `OPEN_AS_OF` | The specified problem remains open as of the verification date | Cross-check primary or recent sources and continuously maintained records | It is not permanently unsolvable |
| `PREPRINT_CLAIM` | A preprint states a new proof claim but is not treated here as a peer-reviewed settled theorem | Preprint version, date, and precise claim | The book has not independently checked the entire proof |
| `UNFROZEN` | Rules, input, or generalization are not yet fixed | List the missing fields | It is not an academic open problem |
| `NOT_CHECKED` | This book did not complete a status check in this round | Identify the unchecked object | It is not unknown to the research community |

`FINITE_COMPUTED` additionally carries the evidential attribute `local` or `external`: the former is actually recomputed by a branch program, while the latter only registers a result reported in primary literature and must not pretend to reproduce its search. An entry may have an additional known upper bound but only one main status. For example, “known to belong to PSPACE, with exact completeness still open” has main status `OPEN_AS_OF`, with the upper bound listed separately.

### 1.2 Seven Mandatory Fields in a Problem Registration

Each registration answers the following in order:

1. **Object and rules**: which game or position family, and whether it uses normal play, misère, strong-position, or another outcome convention;
2. **Exact question**: deciding the winner, computing a Grundy value, computing a partizan game value, finding one winning move, or finding a complete strategy;
3. **Input encoding**: an explicit position graph, binary heap sizes, an explicit graph, an arbitrary board position, or only binary board dimensions;
4. **Generalization**: a fixed finite instance, a single-row length, an arbitrary graph, an arbitrary \(n\times n\) board, or another parameterized family;
5. **Main status and evidence**: the vocabulary above together with source keys;
6. **Verification date**: current statuses are uniformly registered to 2026-12-04;
7. **Prohibited conclusions**: which stronger assertions the evidence does not support.

Without the first three items, complexity notation often has no definite meaning. For example, a fixed \(K_6\) or three-by-three tic-tac-toe board has only a finite answer; asymptotic complexity becomes discussable only after separately specifying how the board and parameters grow.

## 2. Explicit Graphs, Implicit Graphs, and Compact Inputs

### Proposition D8-A: Linear Algorithms on an Explicit Finite DAG

**Model and input.** Given a finite impartial normal-play position directed acyclic graph \((V,E)\), an edge \(v\to w\) denotes a legal move, and all vertices and edges are explicitly listed in the input. A player with no move loses. Let \(W(v)\) state whether the player to move at \(v\) wins and let \(g(v)\) be the Grundy value. Then

\[
W(v)=\bigvee_{(v,w)\in E}\neg W(w),
\qquad
g(v)=\operatorname{mex}\{g(w):(v,w)\in E\}.
\]

**Algorithm and proof.** First compute a topological order, then process vertices in reverse topological order. When \(v\) is processed, every successor \(w\) has already been completed, so the recurrences above can be evaluated directly. At a terminal, \(W\) is false and the Grundy value is zero. The induction step is exactly the definitions in D3-A and D3-C, so all values are correct.

Every edge is processed only constantly many times in the outcome scan and the collection of Grundy successors. At each vertex, the mex search starts at zero and stops after at most outdegree-plus-one trials. The total time is therefore

\[
O(|V|+|E|),
\]

and the additional workspace for the topological queue, outcome array, Grundy array, and mex markers is \(O(|V|)\), excluding storage of the read-only input. Here “linear” is relative to the **explicit graph encoding length**, not to an implicit game name or the binary length of a compact parameter. This completes the proof.

**Scope and failure.** D8-A also applies to a shared-budget Nim position if its entire position graph is fully expanded; this still does not authorize XORing its local components directly. If the graph contains a self-loop, there is no reverse-topological recursion covering every vertex as above, so D8-A does not apply. If the rules supply only a compact board and the position graph may be exponentially large, the cost of constructing and listing \(V,E\) cannot be omitted.

### Lemma D8-B: A Polynomial-Space Upper Bound for Polynomially Bounded Plays

**Assumptions.** A position encoding has length \(s\). The current position and one search-stack frame are representable in space polynomial in \(s\), legal successors can be generated one by one in polynomial space, and the length of every play from the initial position has a polynomial upper bound in \(s\).

**Conclusion and proof.** Depth-first search stores only the polynomially many stack frames on the current path, enumerates successors level by level, and recursively computes whether the player to move has a winning move. The search may take exponential time, but its workspace remains polynomial, so winner determination belongs to PSPACE. This completes the proof.

This is an upper bound, not completeness. PSPACE-completeness additionally requires a PSPACE-hardness reduction. For an explicitly given Domineering board with \(N\) cells, every move consumes two cells, so there are at most \(\lfloor N/2\rfloor\) moves, and D8-B gives a PSPACE upper bound. If the input contains only the binary dimensions \(m,n\), then \(N=mn\) may be exponential in the input length, and the argument cannot directly be rewritten as polynomial space in \(\log(mn)\).

### Proposition D8-C: A Compact Algorithm for Binary Nim Inputs

**Input and conclusion.** Given \(k\) nonnegative heap sizes \(a_1,\ldots,a_k\) in binary, define

\[
s=a_1\oplus\cdots\oplus a_k,
\qquad
b=a_i\oplus s.
\]

Bouton's theorem says that the player to move wins if and only if \(s\ne0\). If \(s\ne0\), take its highest set bit. At least one \(a_i\) has that bit set, and for this heap \(b<a_i\); reducing it to \(b\) makes the new XOR zero. Winner determination and output of one winning move therefore require no expansion of all heap positions.

In a word-RAM model where each heap occupies a constant number of machine words, this takes \(O(k)\) operations. For explicit bit complexity, let the input length satisfy

\[
L=\Theta\!\left(k+\sum_{i=1}^{k}\log(2+a_i)\right),
\]

and XOR by word blocks, highest-bit location, and scanning the heaps together take \(O(L)\) bit operations. This completes the proof.

Checking \(b<a_i\) heap by heap also enumerates every winning move of the form “reduce this heap to that value”; each heap has at most one such target. The conclusion depends on the special move structure of Nim and does not extend automatically to Kayles, Node-Kayles, or partizan games from D8-A or the SG theorem.

## 3. The Kayles Trunk and Distinct Generalizations

### 3.1 Theorem D8-D: The Periodic Solution of Standard Row Kayles

**Rules and recurrence.** A row contains \(n\) pins. A move removes one pin or two adjacent pins, and the remaining segments form an independent disjunctive sum under normal play. Define

\[
\mathcal S_r(n)=\{g(a)\oplus g(b):a,b\geq0,\ a+b=n-r\},
\]

where the relevant set is used only when \(n-r\geq0\), and is empty otherwise. Then

\[
g(0)=0,
\qquad
g(n)=\operatorname{mex}\bigl(\mathcal S_1(n)\cup\mathcal S_2(n)\bigr).
\]

Here \(a,b\) are the remaining row lengths on the two sides of the removal, and an unordered pair adds no new XOR value. The recurrence follows from the direct move description and D4-A; it does not assume the heap-size formula for Nim.

**Finite prefix.** The table lists the required initial values in increasing order of \(n\) within each row.

| Range of \(n\) | Grundy values |
|---|---|
| 0–11 | 0, 1, 2, 3, 1, 4, 3, 2, 1, 4, 2, 6 |
| 12–23 | 4, 1, 2, 7, 1, 4, 3, 2, 1, 4, 6, 7 |
| 24–35 | 4, 1, 2, 8, 5, 4, 7, 2, 1, 8, 6, 7 |
| 36–47 | 4, 1, 2, 3, 1, 4, 7, 2, 1, 8, 2, 7 |
| 48–59 | 4, 1, 2, 8, 1, 4, 7, 2, 1, 4, 2, 7 |
| 60–70 | 4, 1, 2, 8, 1, 4, 7, 2, 1, 8, 6 |
| 71–82 | 7, 4, 1, 2, 8, 1, 4, 7, 2, 1, 8, 2 |

**Periodic conclusion.** For every \(n\geq71\),

\[
g(n+12)=g(n),
\qquad
g(n)=g\bigl(71+(n-71)\bmod12\bigr).
\]

The last pre-periodic exception is at \(n=70\), because \(g(70)=6\), whereas \(g(82)=2\). This classical result appears in Guy–Smith [P5]; the following independently rerunnable induction certificate is also given here.

**Proof.** Compute \(g(0),\ldots,g(166)\) directly from the recurrence and verify

\[
g(n)=g(n-12)
\qquad(83\leq n\leq166).
\]

For \(n\geq167\), use strong induction and assume \(g(j)=g(j-12)\) for all \(83\leq j<n\). Fix \(r\in\{1,2\}\).

If a move from the row of length \(n\) splits it as \(a+b=n-r\), then \(a+b\geq165\), so at least one index is at least \(83\). Suppose \(a\geq83\). Replacing it by \(a-12\) gives a legal move from the row of length \(n-12\), and the induction hypothesis gives \(g(a-12)=g(a)\), so the XOR value is unchanged.

Conversely, if a move from the row of length \(n-12\) satisfies \(a+b=n-12-r\), then \(a+b\geq153\), so at least one index is at least \(71\). Suppose \(a\geq71\). Replacing it by \(a+12\) gives a legal move from the row of length \(n\); now \(83\leq a+12<n\), and the induction hypothesis again preserves the Grundy value.

Thus the rows of lengths \(n\) and \(n-12\) have exactly the same set of successor Grundy values, hence the same mex. Together with the finite base segment, the periodic relation holds for all \(n\geq83\); adding the base equalities for \(71\leq n\leq82\) proves the conclusion for all \(n\geq71\). This completes the proof.

Finite enumeration handles only the rerunnable base segment, while induction handles the infinite extension; neither can replace the other. For a single \(n\) in binary, compare it with the finite threshold, reduce modulo \(12\) when necessary, and consult the table. For a disjunctive sum of binary row lengths, consult the table row by row and XOR the values. Measured by total input bit length, this gives a polynomial-time algorithm for normal-play row Kayles. It makes no corresponding periodicity claim for misère Kayles.

### 3.2 Node-Kayles and General Graph Extensions

The input to Node-Kayles is an explicit finite undirected graph. A move selects a remaining vertex and deletes it together with all its neighbors; a player unable to move loses. Schaefer proved that deciding the winner is PSPACE-complete; the same primary paper also proves PSPACE-completeness of Directed Generalized Geography [P6]. Both entries are `COMPLEXITY_KNOWN`, but neither supplies a short Grundy formula for every graph.

General-graph hardness does not contradict the polynomial algorithm for standard row Kayles, because the latter is a highly restricted and different rules object. In particular, Node-Kayles on a path is not standard row Kayles: on the two-vertex path, either Node-Kayles move deletes both vertices, whereas standard Kayles also permits removing just one pin. Therefore

\[
g_{\mathrm{NK}}(P_2)=1,
\qquad
g_{\mathrm{Kayles}}(2)=2.
\]

Even when another ruleset happens to represent an original game as a special case of a generalization, PSPACE-hardness of the generalization does not automatically prove hardness of that special case; a reduction in the required direction must be supplied separately.

### 3.3 The 2026 Preprint Status of Arc-Kayles

Arc-Kayles is played on a general undirected graph: a move selects a remaining edge and deletes its two endpoints. A 2026 preprint by Bonnet states a proof that Arc-Kayles is PSPACE-complete [P12]. This chapter records it as `PREPRINT_CLAIM`, checked on 2026-12-04. The book neither rewrites the entire reduction line by line as its own theorem nor upgrades preprint status into a peer-reviewed conclusion.

Grid Cram restricts undirected domino placement to grid graphs, while Domineering additionally separates the directions available to the two players. The new general-graph Arc-Kayles result does not automatically establish PSPACE-hardness for either restricted object; hardness of a generalization and hardness of a special case are different propositions.

## 4. Partizan Boards: Known Completeness, Open Exact Complexity, and Finite Solutions

### 4.1 Amazons: Both General Positions and the Constant-Piece Restriction Are Closed

The input is an arbitrary \(n\times n\) Amazons position together with the player to move, and the question is whether that player has a winning strategy. Hearn gave PSPACE-hardness and obtained PSPACE membership from a polynomial bound on the number of moves, so generalized Amazons is PSPACE-complete [P7]. In an IJCAI paper from the same year, Furtak, Kiyomi, Uno, and Buro supplied two independent reduction routes and also obtained PSPACE-completeness [P8].

The abstract of Hearn's 2005 preprint once listed “only a constant number of amazons” as a remaining open problem. However, the Geography reduction in [P8] produces positions with exactly one black and one white Amazon and proves that this restricted problem remains PSPACE-complete. Consequently, as of this round's verification date, that particular restriction must not still be registered as open. Both the general version and the one-piece-per-player version are `COMPLEXITY_KNOWN`, not `OPEN_AS_OF`.

These statements concern winner determination on arbitrary generalized positions. They neither answer every standard fixed initial board nor show that every endgame Conway value is easy to compute.

### 4.2 Domineering: The Gap Between a PSPACE Upper Bound and Exact Complexity

The frozen version is: an explicitly given finite grid subboard, possibly with missing cells, is supplied together with Vertical or Horizontal as the player to move; the players may place only vertical or horizontal dominoes respectively, normal play is used, and the question is whether the player to move wins.

By D8-B, this version belongs to PSPACE. However, a recent peer-reviewed paper still records the time complexity of general Domineering as unknown [P11], and a continuously maintained complexity atlas also lists its exact complexity as open with only a PSPACE upper bound [D3]. Its main status here is therefore `OPEN_AS_OF`, checked on 2026-12-04. It must not be called PSPACE-complete, nor placed in P merely because some narrow boards have polynomial algorithms.

This open entry does not assert that every published fixed-board answer is unknown. For example, the standard \(8\times8\) board has been computed to be a first-player win [P9], and the \(11\times11\) initial board has also been solved as a first-player win, regardless of whether Vertical or Horizontal moves first [P10]. These are external `FINITE_COMPUTED` results, not computations reproduced by this chapter's program, and they do not change the exact-complexity status of the general parameterized family.

### 4.3 Grundy's Game: A Finite Prefix and Open Periodicity

Grundy's game requires a heap to be split into two nonempty heaps of **different sizes**; the player unable to split loses. Its one-row recurrence is

\[
h(0)=h(1)=h(2)=0,
\]

\[
h(n)=\operatorname{mex}\{h(a)\oplus h(n-a):1\leq a<n-a\}
\qquad(n\geq3).
\]

The condition \(a<n-a\) excludes both equal splits and repeated unordered pairs. OEIS A002188 records this sequence and its original bibliography [D2], while Flammenkamp's continuously maintained table still listed Grundy's Game among unsettled objects when consulted in this round [D1]. The question whether the sequence \(h(n)\) is eventually periodic is therefore `OPEN_AS_OF`, checked on 2026-12-04.

The accompanying program independently computes \(h(0),\ldots,h(511)\) and cross-checks the initial values against OEIS. This finite prefix proves neither eventual periodicity nor non-periodicity; no matter how many repeated blocks occur in it, they cannot replace a complete induction certificate such as that in D8-D.

## 5. Problem Table and Failure Matrix

### 5.1 Seven-Field Problem Registrations

The verification date in the table is the date on which this book completed the entry in this round; validity on other dates is not automatic. A complexity statement is always bound to the object, encoding, and generalization in the same row.

| ID | Object and rules | Exact question | Input encoding and generalization | Main status and evidence | Checked | Prohibited conclusions |
|---|---|---|---|---|---|---|
| Q01 | Explicit finite impartial normal-play DAG | Compute every outcome and Grundy value | Adjacency lists, ranging over all finite DAGs | `PROVED`; D8-A | 2026-12-04 | Does not imply linear time for implicit boards |
| Q02 | Normal-play Nim | Decide the winner and enumerate heap-reduction winning moves | Binary heap sizes, any finite number of heaps | `PROVED`; D8-C | 2026-12-04 | Does not extend to coupled budgets or arbitrary impartial games |
| Q03 | Normal-play standard row Kayles | Compute Grundy values of a row and a disjunctive sum of rows | Binary row lengths, any finite number of rows | `PROVED`; D8-D, [P5] | 2026-12-04 | Does not cover misère or general-graph rules |
| Q04 | Normal-play Grundy's game | Is the sequence eventually periodic? | Binary index, one infinite one-row sequence | `OPEN_AS_OF`; [D1], [D2] | 2026-12-04 | A finite prefix proves neither periodicity nor non-periodicity |
| Q05 | Node-Kayles on a general undirected graph | Does the player to move win? | Explicit graph, ranging over all finite graphs | `COMPLEXITY_KNOWN`; PSPACE-complete, [P6] | 2026-12-04 | Does not make standard row Kayles hard |
| Q06 | Directed Generalized Geography | Does the player to move win? | Explicit directed graph and start vertex, all finite instances | `COMPLEXITY_KNOWN`; PSPACE-complete, [P6] | 2026-12-04 | Does not give a polynomial algorithm for arbitrary position graphs |
| Q07 | Arc-Kayles on a general undirected graph | Does the player to move win? | Explicit graph, ranging over all finite graphs | `PREPRINT_CLAIM`; PSPACE-completeness proof claim, [P12] | 2026-12-04 | Not a peer-reviewed settled theorem and not transferred to Cram |
| Q08 | Generalized Amazons, including one piece per player | Does the player to move win? | Arbitrary square-board positions, including AMAZONS-2 | `COMPLEXITY_KNOWN`; PSPACE-complete, [P7], [P8] | 2026-12-04 | Does not solve every fixed initial board or all Conway values |
| Q09 | Normal-play Domineering | Does the player to move win, and what is the exact complexity? | Explicit arbitrary finite grid subboard and player to move | `OPEN_AS_OF`; PSPACE upper bound, D8-B, [P11], [D3] | 2026-12-04 | No assertion of PSPACE-hardness, completeness, or membership in P |
| Q10 | Fixed \(8\times8\) and \(11\times11\) Domineering | Is the standard initial board a first-player win? | Two fixed instances, no asymptotic generalization | `FINITE_COMPUTED external`; [P9], [P10] | 2026-12-04 | No parameterized complexity conclusion and no book reproduction |
| Q11 | Normal-play general grid Cram | Does the player to move win, and what is the exact complexity? | Explicit arbitrary finite grid subboard | `OPEN_AS_OF`; PSPACE upper bound, D8-B, [P11], [D3] | 2026-12-04 | No assertion of PSPACE-hardness, completeness, or membership in P; no inference from Q07 |
| Q12 | Finite certificates in this book | Do the specified algorithms, prefixes, and sets of winning moves agree? | Finite instance sets listed in this chapter's programs | `FINITE_COMPUTED local`; accompanying checks and log | 2026-12-04 | No substitute for infinite theorems, external large searches, or primary reductions |

Both Q09 and Q11 have a PSPACE upper bound and open exact complexity, but their action rights differ, so hardness of either one does not follow automatically from the other. `NOT_CHECKED` remains reserved for other objects genuinely unchecked by this book and never means unknown to the research community. Q12 separates finite computations actually run for this book from results in external literature.

### 5.2 Failure Matrix

| Apparent inference | Why it fails | Valid replacement |
|---|---|---|
| An explicit position graph is linear-time solvable, so a compact board is too | The explicit graph can be exponentially larger than the board encoding | State the encoding first, then use D8-A or a specialized algorithm |
| Nim has an XOR formula, so components sharing a total budget can also be XORed independently | One move can consume common resources from several components, destroying disjunctive sum | Expand the whole state graph or prove a separate independent decomposition |
| Row Kayles has a periodic solution, so Node-Kayles is easy | Both the move rules and input family differ | Use D8-D and the general-graph complexity result separately |
| A general graph game is hard, so every restricted special case is hard | A general reduction need not land inside that special case | Construct a reduction staying inside the special case or give a specialized algorithm |
| A fixed large board was solved by computer, so its parameterized family belongs to P | One instance has no asymptotic input length | Register `FINITE_COMPUTED external` separately |
| A game is in PSPACE, so it is PSPACE-complete | Membership contains no hardness assertion | Find a separate reduction from a known hard problem |
| A preprint contains a proof, so it can be registered as a peer-reviewed settled theorem | Publication status and proof verification are additional evidential dimensions | Preserve `PREPRINT_CLAIM` and the version date |
| A finite Grundy prefix repeats many times, so it is periodic forever | A finite pattern can be interrupted by later exceptions | Supply a two-way induction as in D8-D |

## 6. Exercises, Solutions, and the Chapter Boundary

### Exercises

1. In an explicit DAG on five positions, the edges are \(0\to1\), \(0\to2\), \(1\to3\), \(2\to3\), and \(2\to4\), while \(3,4\) have no outgoing edges. In reverse topological order, compute every outcome and Grundy value and verify both mex properties at position \(0\).
2. For the Nim position \((14,11,7)\), compute the XOR and use D8-C to enumerate **all** winning moves of the form “choose a heap and reduce it to a value.”
3. Use D8-D to compute \(g(167)\), then decide whether the three-row Kayles position \((72,83,70)\) is a P-position or an N-position.
4. Explain separately why Node-Kayles on the two-vertex path and standard Kayles with two pins have different Grundy values, and why this does not contradict the SG theorem.
5. Assign a status and state the prohibited conclusions for each entry: the published first-player win on fixed \(8\times8\) Domineering; the exact complexity of an arbitrary explicit Domineering subboard; the 2026 Arc-Kayles completeness preprint; and the exact complexity of general grid Cram.
6. Calculate \(h(3),\ldots,h(8)\) by hand from the Grundy's game recurrence. If a finite output segment repeats consecutively, can Q04 accordingly be changed to `PROVED`?

### Solutions

1. The terminals \(3,4\) are losses for the player to move and have Grundy value \(0\). Positions \(1,2\) can each move to a terminal and are therefore wins; each has successor Grundy set \(\{0\}\), so both values are \(1\). Both successors of position \(0\) are wins for the player to move, so position \(0\) is a loss, and

\[
g(0)=\operatorname{mex}\{1\}=0.
\]

Here \(0\notin\{1\}\), and there is no nonnegative integer below \(0\) that must be realized by a successor, so both mex properties hold. This also shows why the successors of the current position must be inspected directly rather than borrowing a set from another position.
2. The XOR is \(14\oplus11\oplus7=2\neq0\), so the player to move wins. The three targets are

\[
14\oplus2=12<14,
\qquad
11\oplus2=9<11,
\qquad
7\oplus2=5<7.
\]

Thus all winning moves are \(14\to12\), \(11\to9\), and \(7\to5\), and each makes the new XOR zero.
3. Since \(167-71=96\) is a multiple of \(12\), \(g(167)=g(71)=7\). Likewise \(g(72)=4\) and \(g(83)=7\), while the finite table gives \(g(70)=6\). The total value is

\[
4\oplus7\oplus6=5\neq0,
\]

so \((72,83,70)\) is an N-position.
4. On \(P_2\), the first Node-Kayles move necessarily deletes both vertices, and the only successor is terminal, so \(g_{\mathrm{NK}}(P_2)=1\). In standard Kayles, a two-pin row permits either removing one pin and leaving a nonterminal one-pin row, or removing both pins and reaching the terminal, so the successor values are \(\{0,1\}\) and \(g_{\mathrm{Kayles}}(2)=2\). These are not the same game and need not have the same Grundy value; the SG theorem only requires internally consistent options and disjunctive-sum definitions within each game.
5. The fixed \(8\times8\) result is `FINITE_COMPUTED external` and implies no parameterized complexity statement. The exact complexities of an arbitrary explicit Domineering subboard and of general grid Cram are both `OPEN_AS_OF`, with PSPACE as the known upper bound and no added hardness claim. The Arc-Kayles entry is `PREPRINT_CLAIM`, which cannot be upgraded to a peer-reviewed theorem or transferred to Cram or Domineering.
6. Successive unequal splits give

\[
h(3)=1,
\quad h(4)=0,
\quad h(5)=2,
\quad h(6)=1,
\quad h(7)=0,
\quad h(8)=2.
\]

For example, \(h(8)=\operatorname{mex}\{0,1,3\}=2\). Repetition in a finite output only proposes a conjecture for testing and does not cover arbitrarily large indices, so Q04 cannot be changed to `PROVED`; a complete induction as in D8-D or another mathematical argument is still required.

### Chapter Closure Boundary

This chapter completes registrations for specified problem versions, proofs of four algorithmic or periodic propositions in this book, finite computational certificates, and source boundaries. It does not claim to solve Q04, Q09, or Q11, and does not independently reproduce the external searches in Q10. Q07 retains its preprint evidential level. For games registered in Chapter 7, complexity or fixed-instance results supplement the corresponding coordinates but are not retroactively converted into an L1/L2 maturity upgrade for an entire game family.

To move from “able to compute a small example” to “command of a problem class,” one must pass at least five checks in order: frozen model, encoding statement, proof or source, counterexample boundary, and status date. If any check is absent, the conclusion must be narrowed rather than the wording broadened.
