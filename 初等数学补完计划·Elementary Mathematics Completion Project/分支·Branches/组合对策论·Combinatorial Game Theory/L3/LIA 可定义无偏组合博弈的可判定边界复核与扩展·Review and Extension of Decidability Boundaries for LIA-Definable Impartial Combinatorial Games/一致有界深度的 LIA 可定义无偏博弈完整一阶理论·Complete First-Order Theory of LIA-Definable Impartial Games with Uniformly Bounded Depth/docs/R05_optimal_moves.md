# 第五轮最优迁移关系、完整证明与可复现验证·Round 5 Optimal-Move Relation, Complete Proofs, and Reproducible Verification

## 中文版

### 0. 状态、目标与裁决摘要

- **方向**：一致有界深度的 LIA 可定义无偏博弈之完整胜负一阶理论。
- **轮次与核查日**：新方向第 5 轮，2026-12-05。
- **新数学目标**：加入最优迁移关系 \(\mathsf{OptMove}(\bar x,\bar y)\)，闭合其与胜负、深度关系的完整一阶理论。
- **证明状态**：`UBD_O1_PROVED`、`UBD_O2_PROVED`、`UBD_T3_PROVED`。
- **实现状态**：`R5_OPTIMAL_MOVE_IMPLEMENTATION_PASS`。
- **回归状态**：`R5_REGRESSION_160_OF_160_PASS`。
- **复现状态**：`R5_STANDALONE_REPRODUCTION_PASS`。
- **新增评级**：`UBD_OPTIMAL_MOVE_SCOPED_L3_PASS`。
- **论文状态**：`PAPER_ORIGINALITY_NOT_ESTABLISHED` 保持不变。

第五轮不是把既有测试换名重跑。新结果包括：最优迁移的精确纯 LIA 公式、获胜方最快取胜与失败方最长拖延的双向刻画、最优路径的深度下降定理、带最优迁移任意一阶句的翻译正确性，以及一个专门区分“合法”与“最优”的解析样例 A10。

### 1. 最优迁移的语义与语言

#### 1.1 语义定义

固定 \(\Pi\in\mathfrak U\)，沿用合法迁移 \(M\) 和总合法状态上的深度 \(d_\Pi\)。定义

\[
\boxed{
\mathcal O_\Pi:=
\{(\bar x,\bar y):M(\bar x,\bar y)
\text{ 且 }d_\Pi(\bar y)=d_\Pi(\bar x)-1\}.}
\tag{O-sem}
\]

对象原子 \(\mathsf{OptMove}(\bar t,\bar u)\) 在赋值下为真，当且仅当两项的求值组成 \(\mathcal O_\Pi\) 中的有序对。前态项与后态项都可以是任意 LIA 项。

“最优”在同一正规玩法深度语义下同时表示：

- 获胜方选择能最快结束对局的失败后继；
- 失败方选择能最长拖延的获胜后继。

它不是任意获胜走法，也不是单纯“走向失败状态”或“走向获胜状态”。第五轮会证明这些概念之间的精确差别。

#### 1.2 扩张结构

在第四轮结构上增加最优迁移关系：

\[
\mathfrak A_\Pi^{\mathrm{WLDO}}=
(\mathbb Z,0,1,+,-,\le,(\equiv_q)_{q\ge2},
\mathcal W_\Pi,\mathcal L_\Pi,\mathcal D_\Pi,\mathcal O_\Pi).
\]

该语言能谈论状态、深度和单步最优迁移。它不含量化策略函数、策略集合或任意长度传递闭包；固定长度的最优路径可以逐边展开为一阶公式。

### 2. UBD-O1：最优迁移的有限层公式

#### 2.1 公式构造

设 \(\Pi\in\mathfrak U_K\)，使用第四轮精确深度公式 \(D_j\)，定义

\[
\boxed{
O_K(\bar x,\bar y):=
M(\bar x,\bar y)\land
\bigvee_{j=1}^{K}
\left(D_j(\bar x)\land D_{j-1}(\bar y)\right).}
\tag{O-layer}
\]

析取下标从一开始：最优迁移的前态必须非终端，深度至少为一。若 \(K=0\)，空析取为假，因此没有最优迁移。

#### 2.2 定理与证明

**定理 UBD-O1。** 若 \(\Pi\in\mathfrak U_K\)，则对全部整数状态 \(\bar x,\bar y\)，

\[
\boxed{
\bar x,\bar y\models O_K
\iff
(\bar x,\bar y)\in\mathcal O_\Pi.}
\]

**证明。** 若 \((\bar x,\bar y)\in\mathcal O_\Pi\)，则它是合法迁移。令 \(j=d_\Pi(\bar x)\)。非终端性给出 \(j\ge1\)，一致上界给出 \(j\le K\)。由 (O-sem)，\(d_\Pi(\bar y)=j-1\)。UBD-D1 因而给出 \(D_j(\bar x)\) 和 \(D_{j-1}(\bar y)\)，所以 \(O_K\) 成立。

反之，若 \(O_K\) 成立，则 \(M(\bar x,\bar y)\) 成立，并且某个析取项给出

\[
d_\Pi(\bar x)=j,
\qquad
d_\Pi(\bar y)=j-1.
\]

这正是 \(d_\Pi(\bar y)=d_\Pi(\bar x)-1\)，故属于 \(\mathcal O_\Pi\)。证明不需要有限分支，也不依赖不同析取项的优先顺序。∎

### 3. UBD-O2：极值选择、存在性与最优路径

#### 3.1 获胜方：最快取胜

**定理 UBD-O2(a)。** 若 \(\bar x\) 为获胜状态，则

\[
\boxed{
\mathsf{OptMove}(\bar x,\bar y)
\iff
M(\bar x,\bar y)\land
\bar y\in\mathcal L_\Pi\land
d_\Pi(\bar y)=
\min\{d_\Pi(\bar z):\bar z\in\mathcal L_\Pi\cap\sigma(\bar x)\}.}
\]

并且集合

\[
\{\bar y:\mathsf{OptMove}(\bar x,\bar y)\}
\]

非空。

**证明。** 获胜深度递归给出

\[
d_\Pi(\bar x)=1+
\min\{d_\Pi(\bar z):\bar z\in\mathcal L_\Pi\cap\sigma(\bar x)\}.
\]

若最优迁移成立，则 \(M\) 成立且 \(d_\Pi(\bar y)=d_\Pi(\bar x)-1\)，即上述最小值；UBD-D2 的奇偶性说明 \(\bar y\) 为失败状态。反向地，若 \(\bar y\) 是取得该最小深度的失败后继，则它合法且深度恰为 \(d_\Pi(\bar x)-1\)。最小值由非空自然数集合取得，故至少一个这样的后继存在。∎

因此，走向失败状态只是获胜的充分线索，却不一定最优：失败后继可能具有更大的深度。

#### 3.2 失败方：最长拖延

**定理 UBD-O2(b)。** 若 \(\bar x\) 为非终端失败状态，则

\[
\boxed{
\mathsf{OptMove}(\bar x,\bar y)
\iff
M(\bar x,\bar y)\land
\bar y\in\mathcal W_\Pi\land
d_\Pi(\bar y)=
\max\{d_\Pi(\bar z):\bar z\in\sigma(\bar x)\}.}
\]

最优后继集合仍非空。

**证明。** 失败状态的全部后继均获胜，深度递归为

\[
d_\Pi(\bar x)=1+
\max\{d_\Pi(\bar z):\bar z\in\sigma(\bar x)\}.
\]

最优迁移等价于后继深度等于 \(d_\Pi(\bar x)-1\)，即该最大值；奇偶定理已保证这些后继获胜。承诺类内深度有定义，最大值存在且被某个后继取得，所以存在性成立。∎

这里所有后继都获胜，但并非所有后继都同样能拖延。只有最大深度后继是最优迁移。

#### 3.3 最优路径定理

**定理 UBD-O2(c)。** 设 \(d_\Pi(\bar x_0)=n\)。

1. 若
   \[
   \bar x_0\mathrel{\mathcal O_\Pi}\bar x_1
   \mathrel{\mathcal O_\Pi}\cdots
   \mathrel{\mathcal O_\Pi}\bar x_k,
   \]
   则对每个 \(0\le\ell\le k\)，
   \[
   d_\Pi(\bar x_\ell)=n-\ell.
   \]
   因而 \(k\le n\)，最优迁移关系无环，且当 \(k=n\) 时 \(\bar x_n\) 为终端；
2. 从每个非终端合法状态都有最优迁移，故从 \(\bar x_0\) 可逐步构造一条长度恰为 \(n\) 的最优路径并到达终端；任何全由最优迁移组成且到达终端的路径，其长度都必为 \(n\)。

**证明。** 第 1 项对边数作有限归纳，每边由 (O-sem) 使深度恰减一。深度为零时到达终端，而深度不能为负，所以路径长度至多 \(n\)。第 2 项使用 UBD-O2(a)、(b) 的非空最优后继，在至多 \(n\) 步内逐步选择；第 \(n\) 步深度为零。若一条最优路径已到达终端，则终端深度为零，与 \(n-k=0\) 联立得 \(k=n\)。∎

这只是有限路径的数学定理，并没有向对象语言加入路径量词或传递闭包。

### 4. 新解析样例 A10：合法迁移不等于最优迁移

#### 4.1 状态、迁移与深度

A10 的合法状态为 \(\{0,1,2,3,4,5\}\)，唯一终端为 \(0\)，迁移为

\[
1\to0,\quad 2\to1,\quad
3\to0,\quad 3\to2,\quad
4\to1,\quad 4\to5,\quad 5\to2.
\]

它满足 (NF)、终止性和一致上界 \(K=4\)。解析计算如下：

| 状态 | 后继 | 胜负 | 深度 | 最优后继 |
|---|---|---|---:|---|
| 0 | 空 | 失败 | 0 | 空 |
| 1 | \(\{0\}\) | 获胜 | 1 | \(\{0\}\) |
| 2 | \(\{1\}\) | 失败 | 2 | \(\{1\}\) |
| 3 | \(\{0,2\}\) | 获胜 | 1 | \(\{0\}\) |
| 4 | \(\{1,5\}\) | 失败 | 4 | \(\{5\}\) |
| 5 | \(\{2\}\) | 获胜 | 3 | \(\{2\}\) |

状态 \(3\) 的两个后继都失败，但深度分别为 \(0,2\)，故只有 \(3\to0\) 最快。状态 \(4\) 的两个后继都获胜，但深度分别为 \(1,3\)，故只有 \(4\to5\) 最慢。这两个方向共同排除了把“正确胜负类别”误作“最优”的定义。

程序实际得到 \(\operatorname{Cov}_0\) 至 \(\operatorname{Cov}_3\) 全假、\(\operatorname{Cov}_4\) 为真，且 \(\operatorname{Disj}_4\) 为真。

#### 4.2 最优路径

A10 中从状态 \(4\) 的唯一最优路径为

\[
4\longrightarrow5\longrightarrow2\longrightarrow1\longrightarrow0,
\]

深度依次为

\[
4,3,2,1,0.
\]

这实际检验了 UBD-O2(c) 的长度四路径，而不只是孤立原子。

### 5. UBD-T3：含最优迁移的完整一阶理论

#### 5.1 翻译正确性

把第四轮翻译 \(\mathcal R_K^{\mathrm D}\) 扩张为 \(\mathcal R_K^{\mathrm O}\)，新增

\[
\boxed{
\mathcal R_K^{\mathrm O}
(\mathsf{OptMove}(\bar t,\bar u))
=O_K(\bar t,\bar u).}
\tag{R-Opt}
\]

右侧分别把前态变量、后态变量同时代入为 \(\bar t,\bar u\)，全部使用捕捉规避替换。其他算术、胜负、深度和定义性扩张原子保持第四轮规则。

**引理 UBD-RO。** 若 \(\Pi\in\mathfrak U_K\)，则对扩张语言中的任意公式 \(\Phi\) 和任意整数赋值 \(\alpha\)，

\[
\boxed{
\mathfrak A_\Pi^{\mathrm{WLDO}},\alpha\models\Phi
\iff
\mathfrak Z,\alpha\models\mathcal R_K^{\mathrm O}(\Phi).}
\]

**证明。** 对公式结构归纳。新增最优迁移原子情形由 UBD-O1 和标准代入引理得到；其余原子由 UBD-R、UBD-RD 处理。布尔连接词保持真值，量词在同一整数论域上使用赋值归纳假设，因此任意量词交错、复合项和重复最优迁移原子均被覆盖。∎

#### 5.2 主定理与算法

**定理 UBD-T3。** 对每个固定 \(\Pi\in\mathfrak U\)：

1. \(\operatorname{Th}(\mathfrak A_\Pi^{\mathrm{WLDO}})\) 可判定；
2. 已知上界模式在有效 \(K\) 上构造 \(\mathcal R_K^{\mathrm O}\) 并判定任意对象句；
3. 未知上界存在承诺模式在首次覆盖成功层进行同一翻译和判定，并在承诺类上保证停机；
4. 最优迁移关系是胜负—深度结构的定义性扩张，不引入不可判定的策略量化。

**证明。** 前两项由 UBD-RO 和 Presburger 可判定性直接得到。第三项沿用 UBD-Cov：首次覆盖成功层提供有效 \(K\)，随后使用 UBD-RO。第四项由 (O-layer) 的纯 LIA 构造得到。∎

覆盖失败仍为 `INVALID_BOUND`，搜索上限仍为 `SEARCH_LIMIT`，后端未决和异常不转成布尔答案。局部最优迁移为真也不能替代全局覆盖。本轮不给出关于 \(K\) 或公式大小的渐近复杂度界。

### 6. 敌对复核

| 编号 | 攻击点 | 复核结论 |
|---|---|---|
| C0 | 是否把获胜方的任意失败后继都当成最优 | 否。A10 的 \(3\to2\) 是合法且走向失败状态，但非最优 |
| C1 | 是否把失败方的任意获胜后继都当成最优 | 否。A10 的 \(4\to1\) 是合法且走向获胜状态，但非最优 |
| C2 | 终端是否被虚构出最优迁移 | 否。\(O_K\) 含 \(M\)，终端无合法后继 |
| C3 | 局部最优迁移为真是否绕过覆盖 | 否。A3、A10 的错误上界均返回 `INVALID_BOUND` |
| C4 | 最优迁移是否暗含有限分支 | 否。A4 的根有无限多个最优后继，全部通过解析与程序检查 |
| C5 | 最优路径是否可能形成环 | 否。每条最优边使深度严格减一 |
| C6 | 是否暗中量化任意策略或传递闭包 | 否。对象语言只有单步关系，固定路径仅作有限展开 |
| C7 | 前态或后态项是否被同名量词捕获 | 否。A2、A4 两个探针均产生实际新鲜变量证书 |
| C8 | 最终后端 `unknown` 是否变成真假 | 否。脚本故障保持 `UNKNOWN` 和空真值 |
| C9 | 是否推出复杂度或论文原创性 | 否。本轮只有有限构造、可判定性和局部 L3 评级 |

此外，A2 的 \(2\to1\) 虽不是最优，但其原因不同于 A10 的两个反例：它走向获胜状态且深度不降。三类样例共同覆盖“错误胜负类别”“同类但深度过大”和“同类但深度过小”的边界。

### 7. 第五轮参考实现

新程序为 `验证·Verification/一致有界深度博弈最优迁移判定器·Bounded-Depth Optimal-Move Decider.txt`，版本 `R5.0`。它保留第三、四轮全部 116 项回归，并新增：

1. `OptMove(predecessor, successor)` 语法节点及元数检查；
2. \(O_K\) 的直接有限层构造；
3. 前态、后态任意项的捕捉规避代入；
4. A10 的正常形式、五层覆盖和不交性解析回归；
5. 22 个完整最优迁移一阶句；
6. 9 个已知／未知上界端到端算法探针；
7. 无一致上界时的局部最优迁移、语法拒绝、最终故障和捕捉证书。

翻译输出仍强制为纯 LIA、自由变量集合不变。程序扩张不是外部独立审稿，也不替代第五轮的一般证明。

### 8. 回归结果

#### 8.1 二十二个完整最优迁移一阶句

| 探针 | 检查内容 | 预期／观察 |
|---|---|---|
| `O2_to_terminal_capture` | A2 最优迁移恰好是全部正状态走向终端，并测试同名捕捉 | 真／真 |
| `O2_unit_edge_not_optimal` | A2 的 \(2\to1\) 非最优 | 假／假 |
| `O2_no_move_from_terminal` | 终端无最优迁移 | 真／真 |
| `O2_depth_drops_one` | 最优迁移使深度恰降一层 | 真／真 |
| `O2_outcomes_alternate` | 最优迁移两端胜负交替 | 真／真 |
| `O4_root_to_every_middle_capture` | A4 根到全部无限中间状态均为最优，并测试捕捉 | 真／真 |
| `O4_root_to_terminal_is_not_a_move` | 根直接到终端不是合法迁移 | 假／假 |
| `O4_middle_to_terminal` | 全部中间状态到终端均为最优 | 真／真 |
| `O4_unbounded_optimal_successors` | 根的最优后继无上界且无限 | 真／真 |
| `O10_fastest_win` | A10 的 \(3\to0\) 最快取胜 | 真／真 |
| `O10_deeper_losing_successor_not_optimal` | A10 的 \(3\to2\) 虽走向失败但非最优 | 假／假 |
| `O10_slowest_loss` | A10 的 \(4\to5\) 最长拖延 | 真／真 |
| `O10_shallower_winning_successor_not_optimal` | A10 的 \(4\to1\) 虽走向获胜但非最优 | 假／假 |
| `O10_depth_three_move` | A10 的 \(5\to2\) 最优 | 真／真 |
| `O10_terminal_has_no_optimal_move` | A10 终端无最优迁移 | 真／真 |
| `O10_every_nonterminal_has_optimal_move` | 每个非终端合法状态存在最优后继 | 真／真 |
| `O10_unique_fastest_choice` | 状态三的唯一最优后继为零 | 真／真 |
| `O10_unique_slowing_choice` | 状态四的唯一最优后继为五 | 真／真 |
| `O10_optimal_path_length_four` | 展开并判定 \(4\to5\to2\to1\to0\) | 真／真 |
| `O10_some_legal_move_is_not_optimal` | 存在合法但非最优迁移 | 真／真 |
| `O1_all_terminal_has_no_optimal_move` | A1 没有最优迁移 | 真／真 |
| `O0_empty_has_no_optimal_move` | A0 没有最优迁移 | 真／真 |

#### 8.2 九个最优迁移算法探针

| 探针 | 状态 | 真值 | 层 |
|---|---|---|---|
| A2 已知 \(K=1\)，最优迁移 | `TRUE` | `true` | 1 |
| A2 未知上界，非最优迁移 | `FALSE` | `false` | 1 |
| A4 未知上界，根到中间状态 | `TRUE` | `true` | 2 |
| A10 已知 \(K=3\)，局部原子实际为真 | `INVALID_BOUND` | `null` | 3 |
| A10 只搜索至第 3 层 | `SEARCH_LIMIT` | `null` | 检查 0—3 层 |
| A10 搜索至第 4 层，最快取胜 | `TRUE` | `true` | 4 |
| A10 搜索至第 4 层，非最优迁移 | `FALSE` | `false` | 4 |
| A3 已知 \(K=3\)，局部最优迁移为真 | `INVALID_BOUND` | `null` | 3 |
| A9 capped 搜索 | `SEARCH_LIMIT` | `null` | 检查 0—3 层 |

另有一个 A3 局部公式检查，直接确认 \(O_3(3,2)\) 为真；该检查不是全局覆盖证书。两个元数错误均被拒绝。两个捕捉探针均实际出现新鲜变量，所有输出均无残留 `OptMove` 原子。

#### 8.3 总计与真值纪律

| 类别 | 检查数 |
|---|---:|
| 第三、四轮完整回归 | 116 |
| A10 正常形式、覆盖与不交 | 7 |
| 完整最优迁移一阶句 | 22 |
| 最优迁移端到端算法 | 9 |
| 无一致上界时的局部最优迁移 | 1 |
| 最优迁移语法拒绝 | 2 |
| 最优迁移最终阶段故障传播 | 1 |
| 最优迁移捕捉换名证书 | 2 |
| **合计** | **160** |

结果为 **160／160 通过，0 失败**。真实 Z3 查询共 223 次，其中 `unsat` 133 次、`sat` 90 次，没有真实 `unknown` 或异常。最终阶段的脚本 `unknown` 返回 `UNKNOWN`、空真值和 `FINAL`，没有变成最优迁移句的布尔答案。

### 9. 文件、复现与历史完整性

- 参考程序：1701 行，65,407 字节；SHA-256 `4f7951d753a11064f4e8bfe4c0c9e88111458d3ccd186f9398514626a36c019b`。
- 完整日志：3576 行，84,602 字节；SHA-256 `365eb926c34e61b0081ce04776e7b3ddfd3284415ab9c5e9a8e3f8221fdbda08`。
- 实测后端：Z3 5.4.2。
- 程序通过语法编译检查。
- 单个源码文件复制到另一目录后从头执行，完整 160 项结果逐字节一致。
- 第五轮开工时的 28 份既有文件保持逐字节不变；正式目录不含缓存或临时编译文件。

### 10. 第五轮正式裁决与边界

本轮授予

\[
\boxed{\texttt{UBD\_OPTIMAL\_MOVE\_SCOPED\_L3\_PASS}}
\]

其五项绑定为：

| 项目 | 裁决 |
|---|---|
| 对象 | 每个固定 \(\Pi\in\mathfrak U\) 的胜负—深度—最优迁移完整一阶理论 |
| 范围 | 与第二轮相同的正规玩法 LIA 无偏博弈承诺类；语言增加 \(\mathsf{OptMove}\) |
| 级别 | 局部 L3 逻辑闭合，不是 L4 |
| 依据 | UBD-O1、UBD-O2(a)—(c)、UBD-RO、UBD-T3 及经典 Presburger 判定 |
| 核查日 | 2026-12-05 |

本轮不覆盖任意策略函数或策略集合的量化、一般传递闭包、无一致上界的最优迁移完整理论、非终止博弈、misère、有偏博弈、Grundy 值、一般承诺识别或复杂度分类。固定有限路径可逐边展开，不等于加入任意路径逻辑。

最优迁移的有限层归约仍属较直接的定义性扩张，不据此主张三区以上论文原创性。此前文档未回写，`PAPER_ORIGINALITY_NOT_ESTABLISHED` 继续有效。

## English Version

### 0. Status, Objectives, and Decision Summary

- **Direction**: the full first-order win/loss theory of LIA-definable impartial games with uniformly bounded depth.
- **Round and verification date**: Round 5 of the new direction, 5 December 2026.
- **New mathematical objective**: add an optimal-move relation \(\mathsf{OptMove}(\bar x,\bar y)\) and close its full first-order theory together with outcomes and depth.
- **Proof status**: `UBD_O1_PROVED`, `UBD_O2_PROVED`, and `UBD_T3_PROVED`.
- **Implementation status**: `R5_OPTIMAL_MOVE_IMPLEMENTATION_PASS`.
- **Regression status**: `R5_REGRESSION_160_OF_160_PASS`.
- **Reproduction status**: `R5_STANDALONE_REPRODUCTION_PASS`.
- **Additional rating**: `UBD_OPTIMAL_MOVE_SCOPED_L3_PASS`.
- **Paper status**: `PAPER_ORIGINALITY_NOT_ESTABLISHED` remains unchanged.

Round 5 does not merely rename and rerun existing tests. Its new results are an exact pure LIA formula for optimal moves, bidirectional characterisations of fastest winning and slowest losing, a depth-descent theorem for optimal paths, translation correctness for arbitrary first-order sentences with optimal moves, and analytic game A10 designed specifically to distinguish legality from optimality.

### 1. The Semantics and Language of Optimal Moves

#### 1.1 Semantic Definition

Fix \(\Pi\in\mathfrak U\), retaining legal moves \(M\) and the depth \(d_\Pi\) total on legal states. Define

\[
\boxed{
\mathcal O_\Pi:=
\{(\bar x,\bar y):M(\bar x,\bar y)
\text{ and }d_\Pi(\bar y)=d_\Pi(\bar x)-1\}.}
\tag{O-sem}
\]

Under an assignment, the object atom \(\mathsf{OptMove}(\bar t,\bar u)\) is true exactly when the values of its two term tuples form an ordered pair in \(\mathcal O_\Pi\). Both predecessor and successor terms may be arbitrary LIA terms.

Under the same normal-play depth semantics, “optimal” simultaneously means:

- a winning player chooses a losing successor that ends play fastest; and
- a losing player chooses a winning successor that delays longest.

It is not an arbitrary winning move, nor merely “moving to a losing state” or “moving to a winning state.” This round proves the precise distinctions.

#### 1.2 The Expanded Structure

Add the optimal-move relation to the Round 4 structure:

\[
\mathfrak A_\Pi^{\mathrm{WLDO}}=
(\mathbb Z,0,1,+,-,\le,(\equiv_q)_{q\ge2},
\mathcal W_\Pi,\mathcal L_\Pi,\mathcal D_\Pi,\mathcal O_\Pi).
\]

This language talks about states, depth, and single optimal moves. It does not quantify over strategy functions, sets of strategies, or arbitrary-length transitive closure. A fixed-length optimal path can be unrolled edge by edge as a first-order formula.

### 2. UBD-O1: A Finite-Layer Formula for Optimal Moves

#### 2.1 Formula Construction

Let \(\Pi\in\mathfrak U_K\). Using Round 4's exact-depth formulas \(D_j\), define

\[
\boxed{
O_K(\bar x,\bar y):=
M(\bar x,\bar y)\land
\bigvee_{j=1}^{K}
\left(D_j(\bar x)\land D_{j-1}(\bar y)\right).}
\tag{O-layer}
\]

The disjunction starts at one: the predecessor of an optimal move must be nonterminal and have depth at least one. If \(K=0\), the empty disjunction is false, so there are no optimal moves.

#### 2.2 Theorem and Proof

**Theorem UBD-O1.** If \(\Pi\in\mathfrak U_K\), then for all integer states \(\bar x,\bar y\),

\[
\boxed{
\bar x,\bar y\models O_K
\iff
(\bar x,\bar y)\in\mathcal O_\Pi.}
\]

**Proof.** If \((\bar x,\bar y)\in\mathcal O_\Pi\), it is a legal move. Put \(j=d_\Pi(\bar x)\). Nonterminality gives \(j\ge1\), and the uniform bound gives \(j\le K\). By (O-sem), \(d_\Pi(\bar y)=j-1\). UBD-D1 therefore gives \(D_j(\bar x)\) and \(D_{j-1}(\bar y)\), so \(O_K\) holds.

Conversely, if \(O_K\) holds, then \(M(\bar x,\bar y)\) holds and some disjunct gives

\[
d_\Pi(\bar x)=j,
\qquad
d_\Pi(\bar y)=j-1.
\]

This is exactly \(d_\Pi(\bar y)=d_\Pi(\bar x)-1\), so the pair belongs to \(\mathcal O_\Pi\). The proof needs neither finite branching nor any priority among distinct disjuncts. ∎

### 3. UBD-O2: Extremal Choices, Existence, and Optimal Paths

#### 3.1 Winning Player: Fastest Victory

**Theorem UBD-O2(a).** If \(\bar x\) is winning, then

\[
\boxed{
\mathsf{OptMove}(\bar x,\bar y)
\iff
M(\bar x,\bar y)\land
\bar y\in\mathcal L_\Pi\land
d_\Pi(\bar y)=
\min\{d_\Pi(\bar z):\bar z\in\mathcal L_\Pi\cap\sigma(\bar x)\}.}
\]

Moreover, the set

\[
\{\bar y:\mathsf{OptMove}(\bar x,\bar y)\}
\]

is nonempty.

**Proof.** The winning-depth recursion gives

\[
d_\Pi(\bar x)=1+
\min\{d_\Pi(\bar z):\bar z\in\mathcal L_\Pi\cap\sigma(\bar x)\}.
\]

If an optimal move holds, then \(M\) holds and \(d_\Pi(\bar y)=d_\Pi(\bar x)-1\), namely the minimum above; UBD-D2 parity makes \(\bar y\) losing. Conversely, if \(\bar y\) is a losing successor attaining that minimum depth, it is legal and has depth exactly \(d_\Pi(\bar x)-1\). A nonempty set of natural numbers attains its minimum, so at least one such successor exists. ∎

Moving to a losing state is therefore evidence sufficient to win, but need not be optimal: a losing successor may have greater depth.

#### 3.2 Losing Player: Longest Delay

**Theorem UBD-O2(b).** If \(\bar x\) is a nonterminal losing state, then

\[
\boxed{
\mathsf{OptMove}(\bar x,\bar y)
\iff
M(\bar x,\bar y)\land
\bar y\in\mathcal W_\Pi\land
d_\Pi(\bar y)=
\max\{d_\Pi(\bar z):\bar z\in\sigma(\bar x)\}.}
\]

The set of optimal successors is again nonempty.

**Proof.** Every successor of a losing state is winning, and the depth recursion is

\[
d_\Pi(\bar x)=1+
\max\{d_\Pi(\bar z):\bar z\in\sigma(\bar x)\}.
\]

An optimal move is equivalent to successor depth \(d_\Pi(\bar x)-1\), namely that maximum; parity already makes these successors winning. Within the promise class, depths are defined, the maximum exists, and some successor attains it, proving existence. ∎

All successors are winning here, but not all delay equally. Only successors of maximum depth are optimal moves.

#### 3.3 The Optimal-Path Theorem

**Theorem UBD-O2(c).** Let \(d_\Pi(\bar x_0)=n\).

1. If
   \[
   \bar x_0\mathrel{\mathcal O_\Pi}\bar x_1
   \mathrel{\mathcal O_\Pi}\cdots
   \mathrel{\mathcal O_\Pi}\bar x_k,
   \]
   then for every \(0\le\ell\le k\),
   \[
   d_\Pi(\bar x_\ell)=n-\ell.
   \]
   Hence \(k\le n\), the optimal-move relation is acyclic, and if \(k=n\), then \(\bar x_n\) is terminal;
2. every nonterminal legal state has an optimal move, so from \(\bar x_0\) one can construct an optimal path of length exactly \(n\) reaching a terminal; every all-optimal path that reaches a terminal has length exactly \(n\).

**Proof.** Item 1 is finite induction on the number of edges, each of which decreases depth by exactly one according to (O-sem). Depth zero is terminal, and depth cannot become negative, so path length is at most \(n\). Item 2 uses nonemptiness from UBD-O2(a), (b) to choose successive optimal moves for at most \(n\) steps; step \(n\) has depth zero. If an optimal path has reached a terminal, terminal depth zero combined with \(n-k=0\) gives \(k=n\). ∎

This is a mathematical theorem about finite paths; no path quantifier or transitive closure has been added to the object language.

### 4. New Analytic Example A10: Legal Moves Are Not Necessarily Optimal

#### 4.1 States, Moves, and Depths

A10 has legal states \(\{0,1,2,3,4,5\}\), unique terminal \(0\), and moves

\[
1\to0,\quad 2\to1,\quad
3\to0,\quad 3\to2,\quad
4\to1,\quad 4\to5,\quad 5\to2.
\]

It satisfies (NF), termination, and uniform bound \(K=4\). The analytic computation is:

| State | Successors | Outcome | Depth | Optimal successors |
|---|---|---|---:|---|
| 0 | empty | losing | 0 | empty |
| 1 | \(\{0\}\) | winning | 1 | \(\{0\}\) |
| 2 | \(\{1\}\) | losing | 2 | \(\{1\}\) |
| 3 | \(\{0,2\}\) | winning | 1 | \(\{0\}\) |
| 4 | \(\{1,5\}\) | losing | 4 | \(\{5\}\) |
| 5 | \(\{2\}\) | winning | 3 | \(\{2\}\) |

Both successors of state \(3\) are losing, but their depths are \(0,2\), so only \(3\to0\) is fastest. Both successors of state \(4\) are winning, but their depths are \(1,3\), so only \(4\to5\) is slowest. The two directions jointly rule out defining optimality by the correct outcome class alone.

The program actually finds \(\operatorname{Cov}_0\) through \(\operatorname{Cov}_3\) false, \(\operatorname{Cov}_4\) true, and \(\operatorname{Disj}_4\) true.

#### 4.2 The Optimal Path

The unique optimal path from state \(4\) in A10 is

\[
4\longrightarrow5\longrightarrow2\longrightarrow1\longrightarrow0,
\]

with successive depths

\[
4,3,2,1,0.
\]

This actually tests the length-four path in UBD-O2(c), rather than only isolated atoms.

### 5. UBD-T3: The Full First-Order Theory with Optimal Moves

#### 5.1 Translation Correctness

Extend Round 4's translation \(\mathcal R_K^{\mathrm D}\) to \(\mathcal R_K^{\mathrm O}\) by adding

\[
\boxed{
\mathcal R_K^{\mathrm O}
(\mathsf{OptMove}(\bar t,\bar u))
=O_K(\bar t,\bar u).}
\tag{R-Opt}
\]

The right-hand side simultaneously substitutes \(\bar t,\bar u\) for predecessor and successor variables, using capture-avoiding replacement throughout. All other arithmetic, outcome, depth, and definitional-expansion atoms retain their Round 4 rules.

**Lemma UBD-RO.** If \(\Pi\in\mathfrak U_K\), then for every formula \(\Phi\) in the expanded language and every integer assignment \(\alpha\),

\[
\boxed{
\mathfrak A_\Pi^{\mathrm{WLDO}},\alpha\models\Phi
\iff
\mathfrak Z,\alpha\models\mathcal R_K^{\mathrm O}(\Phi).}
\]

**Proof.** Use structural induction. The new optimal-move atom follows from UBD-O1 and the standard substitution lemma; all other atoms are handled by UBD-R and UBD-RD. Boolean connectives preserve truth, while quantifiers use the assignment induction hypothesis over the same integer domain. Arbitrary quantifier alternation, composite terms, and repeated optimal-move atoms are therefore covered. ∎

#### 5.2 Main Theorem and Algorithms

**Theorem UBD-T3.** For every fixed \(\Pi\in\mathfrak U\):

1. \(\operatorname{Th}(\mathfrak A_\Pi^{\mathrm{WLDO}})\) is decidable;
2. known-bound mode constructs \(\mathcal R_K^{\mathrm O}\) at a valid \(K\) and decides any object sentence;
3. unknown-bound existential-promise mode performs the same translation and decision at the first successful coverage layer, and halts on the promise class; and
4. the optimal-move relation is a definitional expansion of the outcome–depth structure and introduces no undecidable strategy quantification.

**Proof.** The first two items follow directly from UBD-RO and Presburger decidability. The third reuses UBD-Cov: the first successful coverage layer provides a valid \(K\), after which UBD-RO applies. The fourth follows from the pure LIA construction (O-layer). ∎

Coverage failure still returns `INVALID_BOUND`, a search cap returns `SEARCH_LIMIT`, and backend indecision or exceptions do not become Boolean answers. A locally true optimal-move atom cannot replace global coverage. No asymptotic complexity bound in \(K\) or formula size is claimed.

### 6. Adversarial Review

| Identifier | Attack | Review conclusion |
|---|---|---|
| C0 | Is every losing successor optimal for a winning player? | No. A10's \(3\to2\) is legal and reaches a losing state, but is not optimal |
| C1 | Is every winning successor optimal for a losing player? | No. A10's \(4\to1\) is legal and reaches a winning state, but is not optimal |
| C2 | Are optimal moves fabricated at a terminal? | No. \(O_K\) contains \(M\), and a terminal has no legal successor |
| C3 | Does a locally true optimal move bypass coverage? | No. Incorrect bounds for A3 and A10 return `INVALID_BOUND` |
| C4 | Does optimality silently require finite branching? | No. A4's root has infinitely many optimal successors, all checked analytically and computationally |
| C5 | Can an optimal path contain a cycle? | No. Every optimal edge strictly decreases depth by one |
| C6 | Are arbitrary strategies or transitive closure quantified implicitly? | No. The object language has only the single-step relation; fixed paths receive finite unrollings |
| C7 | Can identically named quantifiers capture predecessor or successor terms? | No. Both A2 and A4 probes produce actual fresh-variable certificates |
| C8 | Does final backend `unknown` become true or false? | No. Scripted failure remains `UNKNOWN` with null truth |
| C9 | Does this establish complexity or paper originality? | No. This round gives finite construction, decidability, and a scoped L3 rating only |

In addition, A2's \(2\to1\) is non-optimal for a different reason from A10's two counterexamples: it reaches a winning state and fails to decrease depth. Together, the three kinds of examples cover a wrong outcome class, the same class with excessive depth, and the same class with insufficient depth.

### 7. The Round 5 Reference Implementation

The new program is `Verification/Bilingual Bounded-Depth Optimal-Move Decider`, stored under the formal bilingual verification directory, with version `R5.0`. It retains all 116 Round 3 and Round 4 regression checks and adds:

1. an `OptMove(predecessor, successor)` syntax node with arity checks;
2. direct finite-layer construction of \(O_K\);
3. capture-avoiding substitution of arbitrary predecessor and successor terms;
4. analytic normal-form, five-layer coverage, and disjointness regressions for A10;
5. 22 full first-order optimal-move sentences;
6. 9 end-to-end known-/unknown-bound algorithm probes; and
7. local optimal moves without a uniform bound, syntax rejection, final-stage failure, and capture certificates.

Translated output remains pure LIA with an unchanged free-variable set. Extending the program is not external independent review and does not replace Round 5's general proof.

### 8. Regression Results

#### 8.1 Twenty-Two Full First-Order Optimal-Move Sentences

| Probe | Content checked | Expected/observed |
|---|---|---|
| `O2_to_terminal_capture` | A2 optimal moves are exactly moves from positive states to the terminal, with capture testing | true/true |
| `O2_unit_edge_not_optimal` | A2's \(2\to1\) is not optimal | false/false |
| `O2_no_move_from_terminal` | no optimal move leaves a terminal | true/true |
| `O2_depth_drops_one` | an optimal move decreases depth by exactly one | true/true |
| `O2_outcomes_alternate` | outcomes alternate across an optimal move | true/true |
| `O4_root_to_every_middle_capture` | every move from A4's root to its infinitely many middle states is optimal, with capture testing | true/true |
| `O4_root_to_terminal_is_not_a_move` | a direct root-to-terminal transition is not legal | false/false |
| `O4_middle_to_terminal` | every middle-to-terminal move is optimal | true/true |
| `O4_unbounded_optimal_successors` | the root's optimal successors are unbounded and infinite | true/true |
| `O10_fastest_win` | A10's \(3\to0\) wins fastest | true/true |
| `O10_deeper_losing_successor_not_optimal` | A10's \(3\to2\) reaches a losing state but is not optimal | false/false |
| `O10_slowest_loss` | A10's \(4\to5\) delays longest | true/true |
| `O10_shallower_winning_successor_not_optimal` | A10's \(4\to1\) reaches a winning state but is not optimal | false/false |
| `O10_depth_three_move` | A10's \(5\to2\) is optimal | true/true |
| `O10_terminal_has_no_optimal_move` | A10's terminal has no optimal move | true/true |
| `O10_every_nonterminal_has_optimal_move` | every nonterminal legal state has an optimal successor | true/true |
| `O10_unique_fastest_choice` | state three has zero as its unique optimal successor | true/true |
| `O10_unique_slowing_choice` | state four has five as its unique optimal successor | true/true |
| `O10_optimal_path_length_four` | unroll and decide \(4\to5\to2\to1\to0\) | true/true |
| `O10_some_legal_move_is_not_optimal` | a legal but non-optimal move exists | true/true |
| `O1_all_terminal_has_no_optimal_move` | A1 has no optimal move | true/true |
| `O0_empty_has_no_optimal_move` | A0 has no optimal move | true/true |

#### 8.2 Nine Optimal-Move Algorithm Probes

| Probe | Status | Truth | Layer |
|---|---|---|---|
| A2 known \(K=1\), optimal move | `TRUE` | `true` | 1 |
| A2 unknown bound, non-optimal move | `FALSE` | `false` | 1 |
| A4 unknown bound, root to middle state | `TRUE` | `true` | 2 |
| A10 known \(K=3\), with a locally true atom | `INVALID_BOUND` | `null` | 3 |
| A10 searching only through layer 3 | `SEARCH_LIMIT` | `null` | layers 0—3 checked |
| A10 searching through layer 4, fastest win | `TRUE` | `true` | 4 |
| A10 searching through layer 4, non-optimal move | `FALSE` | `false` | 4 |
| A3 known \(K=3\), with a locally true optimal move | `INVALID_BOUND` | `null` | 3 |
| A9 capped search | `SEARCH_LIMIT` | `null` | layers 0—3 checked |

One additional A3 local-formula check directly confirms that \(O_3(3,2)\) is true; it is not a global coverage certificate. Both arity errors are rejected. Both capture probes contain actual fresh variables, and no output contains a residual `OptMove` atom.

#### 8.3 Totals and Truth Discipline

| Category | Checks |
|---|---:|
| Complete Round 3 and Round 4 regressions | 116 |
| A10 normal form, coverage, and disjointness | 7 |
| Full first-order optimal-move sentences | 22 |
| End-to-end optimal-move algorithms | 9 |
| Local optimal move without a uniform bound | 1 |
| Optimal-move syntax rejection | 2 |
| Final-stage optimal-move failure propagation | 1 |
| Optimal-move capture-renaming certificates | 2 |
| **Total** | **160** |

The result is **160 of 160 passed, 0 failed**. There were 223 real Z3 queries: 133 `unsat` and 90 `sat`, with no real `unknown` or exception. A scripted final-stage `unknown` returned `UNKNOWN`, null truth, and stage `FINAL`, rather than becoming a Boolean answer to the optimal-move sentence.

### 9. Files, Reproduction, and Historical Integrity

- Reference program: 1701 lines and 65,407 bytes; SHA-256 `4f7951d753a11064f4e8bfe4c0c9e88111458d3ccd186f9398514626a36c019b`.
- Full log: 3576 lines and 84,602 bytes; SHA-256 `365eb926c34e61b0081ce04776e7b3ddfd3284415ab9c5e9a8e3f8221fdbda08`.
- Tested backend: Z3 5.4.2.
- The program passed syntax compilation.
- After copying the single source file to another directory and executing it from scratch, all 160 results were byte-for-byte identical.
- All 28 files present at the start of Round 5 remain byte-for-byte unchanged. The formal directory contains no cache or temporary compilation files.

### 10. Formal Round 5 Decision and Boundaries

This round grants

\[
\boxed{\texttt{UBD\_OPTIMAL\_MOVE\_SCOPED\_L3\_PASS}}
\]

with the following five bindings:

| Item | Decision |
|---|---|
| Object | the full outcome–depth–optimal-move first-order theory of every fixed \(\Pi\in\mathfrak U\) |
| Scope | the same normal-play LIA impartial-game promise class as Round 2, with \(\mathsf{OptMove}\) added to the language |
| Level | scoped L3 logical closure, not L4 |
| Basis | UBD-O1, UBD-O2(a)—(c), UBD-RO, UBD-T3, and classical Presburger decision |
| Verification date | 2026-12-05 |

This round does not cover quantification over arbitrary strategy functions or sets of strategies, general transitive closure, a full optimal-move theory without a uniform bound, nonterminating games, misère play, partisan games, Grundy values, general promise recognition, or complexity classification. Fixed finite paths can be unrolled edge by edge, which is not arbitrary-path logic.

The finite-layer reduction for optimal moves remains a relatively direct definitional expansion and is not presented as third-quartile-or-better paper originality. No earlier document was rewritten, and `PAPER_ORIGINALITY_NOT_ESTABLISHED` remains in force.
