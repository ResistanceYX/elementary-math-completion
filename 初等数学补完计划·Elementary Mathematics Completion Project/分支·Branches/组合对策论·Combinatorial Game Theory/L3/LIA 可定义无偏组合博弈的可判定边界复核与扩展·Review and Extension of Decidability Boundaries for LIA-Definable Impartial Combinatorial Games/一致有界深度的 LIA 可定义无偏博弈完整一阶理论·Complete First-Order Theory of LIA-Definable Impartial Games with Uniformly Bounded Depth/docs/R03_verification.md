# 第三轮可复现验证与闭合后审计·Round 3 Reproducible Verification and Post-Closure Audit

## 中文版

### 0. 状态、范围与结果

- **方向**：一致有界深度的 LIA 可定义无偏博弈之完整胜负一阶理论。
- **轮次与核查日**：新方向第 3 轮，2026-12-05。
- **任务**：闭合后敌对复核、参考判定器实现、A0—A9 回归、完整一阶句子验证、后端故障纪律和独立目录复现。
- **实现状态**：`R3_REFERENCE_IMPLEMENTATION_PASS`。
- **回归状态**：`R3_REGRESSION_73_OF_73_PASS`。
- **复现状态**：`R3_STANDALONE_REPRODUCTION_PASS`。
- **数学评级**：维持 `UBD_SCOPED_L3_PASS`，对象和语言均不扩大。
- **论文状态**：维持 `PAPER_ORIGINALITY_NOT_ESTABLISHED`。

第三轮没有新增数学定理，也没有用软件结果替换第二轮证明。新增内容是：一个操作一般公式语法树的参考实现、一份完整回归日志，以及一份对算法接口和边界措辞的闭合后审计。

### 1. 第二轮证明的闭合后审计

#### 1.1 一般证明保持成立

逐项复查 P0—P8 后，没有发现需要撤回 UBD-L1、UBD-Cov、UBD-R 或 UBD-T1(a)—(c) 的漏洞。特别是：

1. 获胜步实际使用失败后继深度的最小值，而不是只检查某个失败后继；
2. 失败步在无限分支下使用非空深度值集合包含于 \(\{0,\ldots,i-1\}\)，没有使用有限分支；
3. 覆盖的反向证明使用胜负互斥，没有把覆盖当成单状态命中；
4. 翻译正确性对自由变量赋值和量词交错作结构归纳；
5. 未知上界模式的停机结论仅用于 \(\mathfrak U\) 承诺类。

第二轮第 1.2 节对部分深度的读取只澄清承诺类外的边界；在 \(\mathfrak U\) 内所有深度均有定义，因此不影响主定理。

#### 1.2 审计注记：覆盖成功与承诺识别

第二轮已经强调覆盖算法不是一般承诺识别器。第三轮进一步明确一个更细的事实：

> 若一个输入已经由独立前提满足 S1—S5，则 \(\operatorname{Cov}_i\) 成功由 UBD-Cov 精确证明所有合法状态深度至多 \(i\)，因此确实是 \(\Pi\in\mathfrak U_i\) 的有效证书。

这与“不是一般承诺识别器”并不冲突：

- 对任意输入，算法不保证停机，也不判定终止性；
- 覆盖失败只说明当前层不足，不能推出不存在更高成功层；
- 达到测试上限返回 `SEARCH_LIMIT`，不是“不属于 \(\mathfrak U\)”；
- 对未独立满足 S1—S5 的输入，偶然行为不能用来验证终止性或其他前提。

该注记只是精确化证据边界，不扩大第二轮定理。

### 2. 参考判定器实现

#### 2.1 一般语法树

程序位于 `验证·Verification/一致有界深度博弈完整理论判定器·Bounded-Depth Full-Theory Decider.txt`，是单文件、自包含实现。项支持：

\[
c,\qquad x,\qquad t+u,\qquad t-u,\qquad c\cdot t,
\]

其中 \(c\) 是固定整数常量，不允许两个变量相乘。公式支持等式、\(\le\)、固定模数同余、真值常量、否定、合取、析取、蕴涵、等价和整数上的存在／全称量词。

对象语言另含任意元数检查的

\[
\mathsf{Win}(\bar t),\qquad \mathsf{Lose}(\bar t),
\]

以及定义性扩张原子 \(C(\bar t)\)、\(E(\bar t)\)、\(M(\bar t,\bar u)\)。游戏公式本身禁止这些对象原子，防止把语义谓词循环地放进输入规则。

#### 2.2 合法迁移、层公式与覆盖

输入保存 \(C,E,T\)，程序构造

\[
M(\bar x,\bar x')=C(\bar x)\land T(\bar x,\bar x')\land C(\bar x').
\]

随后直接实现 (NF)、累积 \(W_i,L_i\)、\(\operatorname{Cov}_i\) 和 \(\operatorname{Disj}_i\)。层构造使用缓存共享不可变子公式；缓存只减少重复构造，不改变任何公式语义或测试内容。

#### 2.3 捕捉规避翻译

所有代入都是同时、捕捉规避的自由变量代入。若待代入项含当前约束变量，且该变量在量词体内有自由出现，程序先换成新鲜约束变量，再代入。内外同名量词通过词法作用域遮蔽，后端每个量词节点另取唯一内部变量。

翻译后自动检查：

1. 输出不含任何胜负或博弈原子；
2. 输出自由变量集合与输入完全相同；
3. 后端输入必须为闭句；
4. 后端绑定变量数量与源公式量词数量一致，且名称互不冲突。

#### 2.4 真值传播

对编译后的纯 LIA 闭句 \(\Psi\)，后端实际查询 \(\neg\Psi\)：

| 后端原始响应 | 程序状态 | 句子真值 |
|---|---|---|
| `unsat` | `TRUE` | `true` |
| `sat` | `FALSE` | `false` |
| `unknown` | `UNKNOWN` | `null` |
| 异常、错误或无法识别 | `BACKEND_ERROR` | `null` |
| 达到人工搜索上限 | `SEARCH_LIMIT` | `null` |

已知上界模式还可能返回 `INVALID_NF` 或 `INVALID_BOUND`；二者均不是对象句的真假。数学上的 Presburger 判定器是总算法，而具体 Z3 后端的资源限制和异常不被隐藏。

### 3. A0—A9 解析回归

#### 3.1 正常形式与覆盖矩阵

下表的“观察结果”全部来自真实程序运行；预期值来自第二轮的解析计算，而不是由程序输出反填。

| 样例 | (NF) 预期／观察 | 覆盖预期／观察 | 算法边界 |
|---|---|---|---|
| A0 空合法状态集 | 真／真 | \(\operatorname{Cov}_0\) 真／真 | 第 0 层停机 |
| A1 全终端 | 真／真 | \(\operatorname{Cov}_0\) 真／真 | 第 0 层停机 |
| A2 捷径链 | 真／真 | 第 0 层假／假，第 1 层真／真 | 已知 \(K=0\) 返回 `INVALID_BOUND` |
| A3 单步链 | 真／真 | 第 0—3 层均假／均假 | capped 搜索返回 `SEARCH_LIMIT` |
| A4 无限分支失败根 | 真／真 | 第 0、1 层假／假，第 2 层真／真 | 已知 \(K=1\) 返回 `INVALID_BOUND` |
| A5 非终端死状态 | 假／假 | 不进入覆盖 | 返回 `INVALID_NF` |
| A6 自环非终止 | 真／真 | 第 0—3 层均假／均假 | capped 搜索返回 `SEARCH_LIMIT` |
| A9 无界奇数深度后继 | 真／真 | 第 0—3 层均假／均假 | capped 搜索返回 `SEARCH_LIMIT` |

A7 是变量捕捉探针，A8 是正规玩法隔离，不需要伪造为两个新博弈。二者分别在第 4 节和第 3.2 节验证。

对所有通过 (NF) 的解析样例，还在其最高测试层检查了 \(\operatorname{Disj}_i\)，共 7 项，均为真。该结果与定理一致，但不替代定理。

#### 3.2 A8 正规玩法终端探针

在全终端博弈 A1 上，参考实现得到

\[
\mathsf{Win}(0)\mapsto\text{FALSE},
\qquad
\mathsf{Lose}(0)\mapsto\text{TRUE}.
\]

这确认程序使用 \(W_0=\bot\)、\(L_0=C\land E\)。实现没有 misère 开关，也没有把终端自动解释为获胜。

### 4. 完整一阶句子与算法回归

#### 4.1 手工语义锚点

对 A2 捷径链，第二轮已经解析得到

\[
\mathcal W=\{n:n\ge1\},
\qquad
\mathcal L=\{0\}.
\]

15 个完整一阶句子的预期真值均由这一简单语义手工确定，再与“翻译后判定”的结果比较。预言机不是翻译器自身，也不是求解器输出。

#### 4.2 十五个完整一阶句子

| 探针 | 检查内容 | 预期／观察 |
|---|---|---|
| `FO_win_exact` | \(\forall x\,(\mathsf{Win}(x)\leftrightarrow x\ge1)\) | 真／真 |
| `FO_lose_exact` | \(\forall x\,(\mathsf{Lose}(x)\leftrightarrow x=0)\) | 真／真 |
| `FO_legal_partition` | 合法状态上胜负穷尽且互斥 | 真／真 |
| `FO_coverage_requires_legality` | 不加合法条件就要求所有整数有胜负归属 | 假／假 |
| `FO_win_exists` | 存在获胜状态 | 真／真 |
| `FO_not_all_win` | 所有整数均获胜 | 假／假 |
| `FO_unbounded_winning_above` | 任意整数上方仍有获胜状态 | 真／真 |
| `FO_no_unbounded_losing_above` | 任意整数上方仍有失败状态 | 假／假 |
| `FO_nested_terms_quantifier_alternation` | 任意量词交错及项 \(y+x\) | 真／真 |
| `FO_capture_forall` | 外层 \(\forall y\) 与层公式内部同名约束变量 | 真／真 |
| `FO_capture_exists` | 外层 \(\exists y\) 与层公式内部同名约束变量 | 真／真 |
| `FO_shadowed_quantifier` | 内层同名量词正确遮蔽外层变量 | 真／真 |
| `FO_congruence` | 固定模 \(2\) 同余进入后端 | 真／真 |
| `FO_definitional_NF` | 使用 \(C,E,M\) 原子写出正常形式 | 真／真 |
| `FO_definitional_move_to_terminal` | 任意正状态可直接迁移到终端 | 真／真 |

两个捕捉探针的输出都实际含新鲜约束变量标记；检查不只是“答案碰巧正确”。完整回归日志保存每个翻译的节点数、量词数、自由变量检查和原始后端状态。

#### 4.3 两种输入模式的端到端结果

| 端到端探针 | 状态 | 真值 | 成功／停止层 |
|---|---|---|---|
| A2 已知 \(K=0\) | `INVALID_BOUND` | `null` | 0 |
| A2 已知 \(K=1\) | `TRUE` | `true` | 1 |
| A2 未知上界 | `TRUE` | `true` | 1 |
| A4 已知 \(K=1\) | `INVALID_BOUND` | `null` | 1 |
| A4 未知上界 | `TRUE` | `true` | 2 |
| A0 未知上界 | `TRUE` | `true` | 0 |
| A1 未知上界 | `TRUE` | `true` | 0 |
| A5 未知上界 | `INVALID_NF` | `null` | 不适用 |
| A3 capped 搜索 | `SEARCH_LIMIT` | `null` | 检查 0—3 层 |
| A6 capped 搜索 | `SEARCH_LIMIT` | `null` | 检查 0—3 层 |
| A9 capped 搜索 | `SEARCH_LIMIT` | `null` | 检查 0—3 层 |

A3、A6、A9 均保留在测试册中，没有通过截断状态集或提高覆盖预期来制造成功。

### 5. 后端纪律、纯算术锚点与故障注入

三个纯 Presburger 锚点分别验证后继存在、并非所有整数都是偶数、模 \(2\) 奇偶划分，观察结果均与手工答案一致。

另用人工后端执行 6 项故障注入：

1. `unsat` 正确映射为 `TRUE`；
2. `sat` 正确映射为 `FALSE`；
3. `unknown` 保持 `UNKNOWN`；
4. 错误响应保持 `BACKEND_ERROR`；
5. 格式错误响应保持 `BACKEND_ERROR`；
6. 抛出异常保持 `BACKEND_ERROR`。

人工故障探针不计入真实后端查询。真实 Z3 运行中没有 `unknown`，因此本轮没有启用任何后备求解器，也没有删除困难句。

### 6. 总体统计与复现验收

#### 6.1 检查构成

| 类别 | 检查数 |
|---|---:|
| A0—A9 正常形式 | 8 |
| 覆盖矩阵 | 19 |
| 不交性 | 7 |
| A8 正规玩法基例 | 2 |
| 端到端算法 | 11 |
| 完整一阶句子 | 15 |
| 纯 Presburger 锚点 | 3 |
| 后端故障注入 | 6 |
| 新鲜变量换名证书 | 2 |
| **合计** | **73** |

最终结果为 **73／73 通过，0 失败**。真实后端共查询 92 次，其中 `unsat` 53 次、`sat` 39 次，`unknown` 和异常均为 0 次。

#### 6.2 文件与独立复跑

- 参考程序：1194 行，43,773 字节；SHA-256 `9b3b630dfd5e585d47fa07a0db9775fe8b544cf516dbe0faaa6b3ce0b654abff`。
- 完整回归日志：33,230 字节；SHA-256 `8d38219645c8fbb76b8bc7d310ff340ed8bc82d6348eb09f9eb1827dc53ffb66`。
- 实测后端：Z3 5.4.2。
- 程序通过语法编译检查。
- 将单个源码文件复制到另一目录后从头执行，73 项结果与首次运行逐字节一致；程序不依赖原目录中的其他文件。

#### 6.3 实施过程勘误

初稿曾留下一个无效的缓存装饰器占位，正式运行前已改为标准库 `functools.lru_cache`。首次外层计时命令因环境没有 `time` 而终止，尚未执行自测；随后直接运行判定器完成测试。这两个实施问题均未造成测试预言机修改、样例删除或真值猜测。最终自测和独立复跑均无失败。

### 7. 第三轮裁决与不变边界

本轮新增状态为

\[
\boxed{
\texttt{R3\_REFERENCE\_IMPLEMENTATION\_PASS},\quad
\texttt{R3\_REGRESSION\_73\_OF\_73\_PASS},\quad
\texttt{R3\_STANDALONE\_REPRODUCTION\_PASS}.}
\]

它们表示参考实现与有限回归通过，不表示：

- 第二轮证明被有限测试“证明”；
- 完成外部独立审稿、Lean 形式化或第二个数学证明；
- 解决一般终止性、承诺识别或复杂度问题；
- 将局部 L3 扩展到新语言、新博弈类或 L3-A 整体；
- 完成查新或建立三区以上论文原创性。

**最终裁决：第三轮可复现验证完成，第二轮的严格限定局部 L3 维持不变。** 本方向不需要因增加轮数而继续制造测试变体；任何后续工作都应有新的明确数学或审稿目标。

## English Version

### 0. Status, Scope, and Results

- **Direction**: the full first-order win/loss theory of LIA-definable impartial games with uniformly bounded depth.
- **Round and verification date**: Round 3 of the new direction, 5 December 2026.
- **Tasks**: post-closure adversarial review, a reference decider, A0—A9 regressions, full first-order sentence checks, backend-failure discipline, and standalone-directory reproduction.
- **Implementation status**: `R3_REFERENCE_IMPLEMENTATION_PASS`.
- **Regression status**: `R3_REGRESSION_73_OF_73_PASS`.
- **Reproduction status**: `R3_STANDALONE_REPRODUCTION_PASS`.
- **Mathematical rating**: `UBD_SCOPED_L3_PASS` is maintained without enlarging its object or language.
- **Paper status**: `PAPER_ORIGINALITY_NOT_ESTABLISHED` is maintained.

Round 3 adds no new mathematical theorem and does not replace the Round 2 proof with software output. Its additions are a reference implementation operating on general formula syntax trees, a complete regression log, and a post-closure audit of algorithmic interfaces and boundary wording.

### 1. Post-Closure Audit of the Round 2 Proof

#### 1.1 The General Proof Remains in Force

An item-by-item review of P0—P8 found no gap requiring withdrawal of UBD-L1, UBD-Cov, UBD-R, or UBD-T1(a)—(c). In particular:

1. the winning step uses the minimum depth of losing successors, not merely the existence of one losing successor;
2. the losing step uses nonemptiness and inclusion of the depth-value set in \(\{0,\ldots,i-1\}\), even under infinite branching;
3. the reverse coverage argument uses outcome disjointness and does not confuse global coverage with a single-state hit;
4. translation correctness is structural induction over formulas with assignments and arbitrary quantifier alternation; and
5. halting in unknown-bound mode is asserted only on the promise class \(\mathfrak U\).

The partial-depth reading in Round 2, Section 1.2, clarifies only behavior outside the promise class. Every depth is defined within \(\mathfrak U\), so the main theorem is unaffected.

#### 1.2 Audit Note: Coverage Success versus Promise Recognition

Round 2 emphasized that the coverage algorithm is not a general promise recognizer. Round 3 makes the following more precise observation:

> If an input is already known independently to satisfy S1—S5, successful \(\operatorname{Cov}_i\) proves by UBD-Cov that every legal state has depth at most \(i\), and is therefore a valid certificate of \(\Pi\in\mathfrak U_i\).

This is fully compatible with not being a general promise recognizer:

- the algorithm need not halt on arbitrary inputs and does not decide termination;
- coverage failure at one layer does not rule out success at a higher layer;
- reaching a test cap yields `SEARCH_LIMIT`, not “outside \(\mathfrak U\)”; and
- without independently established S1—S5, accidental behavior cannot verify termination or any other premise.

This note sharpens the evidential boundary without enlarging the Round 2 theorem.

### 2. The Reference Decider

#### 2.1 General Syntax Trees

The program is the self-contained single file `Verification/Bounded-Depth Full-Theory Decider`, stored under the formally named bilingual verification directory. Terms support

\[
c,\qquad x,\qquad t+u,\qquad t-u,\qquad c\cdot t,
\]

where \(c\) is a fixed integer constant; multiplication of two variables is forbidden. Formulas support equality, \(\le\), congruences with fixed moduli, truth constants, negation, conjunction, disjunction, implication, equivalence, and existential/universal quantification over integers.

The object language additionally contains arity-checked

\[
\mathsf{Win}(\bar t),\qquad \mathsf{Lose}(\bar t),
\]

and definitional-expansion atoms \(C(\bar t)\), \(E(\bar t)\), and \(M(\bar t,\bar u)\). These object atoms are forbidden inside the game's own defining formulas, preventing circular placement of semantic predicates in the input rules.

#### 2.2 Legal Moves, Layers, and Coverage

The input stores \(C,E,T\), and the program constructs

\[
M(\bar x,\bar x')=C(\bar x)\land T(\bar x,\bar x')\land C(\bar x').
\]

It then directly implements (NF), cumulative \(W_i,L_i\), \(\operatorname{Cov}_i\), and \(\operatorname{Disj}_i\). Layer construction uses cached sharing of immutable subformulas. Caching only avoids duplicate construction; it changes neither formula semantics nor test content.

#### 2.3 Capture-Avoiding Translation

Every substitution is simultaneous, capture-avoiding substitution of free variables. If an inserted term contains the current bound variable and that variable occurs free in the quantifier body, the program renames the bound variable to a fresh one before substitution. Lexical scoping handles identically named inner and outer quantifiers, while every backend quantifier node receives a unique internal variable.

After translation, the implementation checks that:

1. no outcome or game atom remains in the output;
2. the output has exactly the same free-variable set as the input;
3. backend input is closed; and
4. the number of backend binders equals the source quantifier count, with no name collision.

#### 2.4 Truth Propagation

For a compiled pure LIA sentence \(\Psi\), the backend is queried with \(\neg\Psi\):

| Raw backend response | Program status | Sentence truth |
|---|---|---|
| `unsat` | `TRUE` | `true` |
| `sat` | `FALSE` | `false` |
| `unknown` | `UNKNOWN` | `null` |
| exception, error, or unrecognised response | `BACKEND_ERROR` | `null` |
| artificial search cap reached | `SEARCH_LIMIT` | `null` |

Known-bound mode may also return `INVALID_NF` or `INVALID_BOUND`; neither is a truth value of the object sentence. Mathematically, Presburger decision is total, while resource limits and exceptions of the concrete Z3 backend are not hidden.

### 3. Analytic A0—A9 Regressions

#### 3.1 Normal-Form and Coverage Matrix

All “observed” values below come from actual program execution. Expected values come from the analytic computations in Round 2, not from backfilling program output.

| Example | (NF) expected/observed | Coverage expected/observed | Algorithmic boundary |
|---|---|---|---|
| A0 empty legal state set | true/true | \(\operatorname{Cov}_0\) true/true | halts at layer 0 |
| A1 all terminal | true/true | \(\operatorname{Cov}_0\) true/true | halts at layer 0 |
| A2 shortcut chain | true/true | layer 0 false/false; layer 1 true/true | known \(K=0\) gives `INVALID_BOUND` |
| A3 unit chain | true/true | layers 0—3 all false/all false | capped search gives `SEARCH_LIMIT` |
| A4 infinite-branch losing root | true/true | layers 0,1 false/false; layer 2 true/true | known \(K=1\) gives `INVALID_BOUND` |
| A5 nonterminal dead state | false/false | coverage not entered | returns `INVALID_NF` |
| A6 self-loop nontermination | true/true | layers 0—3 all false/all false | capped search gives `SEARCH_LIMIT` |
| A9 unbounded odd-depth successors | true/true | layers 0—3 all false/all false | capped search gives `SEARCH_LIMIT` |

A7 is the variable-capture probe and A8 is normal-play isolation; neither is artificially presented as another game. They are checked in Section 4 and Section 3.2, respectively.

For every analytic example passing (NF), \(\operatorname{Disj}_i\) was also checked at its highest tested layer. All seven checks were true. This agrees with, but does not replace, the theorem.

#### 3.2 A8 Normal-Play Terminal Probe

On the all-terminal game A1, the reference implementation returns

\[
\mathsf{Win}(0)\mapsto\text{FALSE},
\qquad
\mathsf{Lose}(0)\mapsto\text{TRUE}.
\]

This confirms the use of \(W_0=\bot\) and \(L_0=C\land E\). There is no misère switch, and terminal states are not automatically interpreted as winning.

### 4. Full First-Order Sentences and Algorithm Regressions

#### 4.1 Manual Semantic Anchor

Round 2 established analytically for the A2 shortcut chain that

\[
\mathcal W=\{n:n\ge1\},
\qquad
\mathcal L=\{0\}.
\]

The expected truth values of all 15 full first-order sentences were fixed manually from this simple semantics before comparison with translation-and-decision. The oracle is neither the translator itself nor solver output.

#### 4.2 Fifteen Full First-Order Sentences

| Probe | Content checked | Expected/observed |
|---|---|---|
| `FO_win_exact` | \(\forall x\,(\mathsf{Win}(x)\leftrightarrow x\ge1)\) | true/true |
| `FO_lose_exact` | \(\forall x\,(\mathsf{Lose}(x)\leftrightarrow x=0)\) | true/true |
| `FO_legal_partition` | exhaustive and exclusive outcomes on legal states | true/true |
| `FO_coverage_requires_legality` | outcome totality on every integer without a legality condition | false/false |
| `FO_win_exists` | existence of a winning state | true/true |
| `FO_not_all_win` | every integer is winning | false/false |
| `FO_unbounded_winning_above` | arbitrarily large winning states | true/true |
| `FO_no_unbounded_losing_above` | arbitrarily large losing states | false/false |
| `FO_nested_terms_quantifier_alternation` | arbitrary quantifier alternation and the term \(y+x\) | true/true |
| `FO_capture_forall` | outer \(\forall y\) versus identically named layer binders | true/true |
| `FO_capture_exists` | outer \(\exists y\) versus identically named layer binders | true/true |
| `FO_shadowed_quantifier` | an inner identically named quantifier correctly shadows the outer variable | true/true |
| `FO_congruence` | fixed-modulus \(2\) congruence reaching the backend | true/true |
| `FO_definitional_NF` | normal form expressed with \(C,E,M\) atoms | true/true |
| `FO_definitional_move_to_terminal` | every positive state can move directly to the terminal | true/true |

Both capture probes produce actual fresh-binder markers; the check is not merely a coincidentally correct answer. The complete log records translation node counts, quantifier counts, free-variable checks, and raw backend status for every sentence.

#### 4.3 End-to-End Results in Both Input Modes

| End-to-end probe | Status | Truth | Success/stopping layer |
|---|---|---|---|
| A2 known \(K=0\) | `INVALID_BOUND` | `null` | 0 |
| A2 known \(K=1\) | `TRUE` | `true` | 1 |
| A2 unknown bound | `TRUE` | `true` | 1 |
| A4 known \(K=1\) | `INVALID_BOUND` | `null` | 1 |
| A4 unknown bound | `TRUE` | `true` | 2 |
| A0 unknown bound | `TRUE` | `true` | 0 |
| A1 unknown bound | `TRUE` | `true` | 0 |
| A5 unknown bound | `INVALID_NF` | `null` | not applicable |
| A3 capped search | `SEARCH_LIMIT` | `null` | layers 0—3 checked |
| A6 capped search | `SEARCH_LIMIT` | `null` | layers 0—3 checked |
| A9 capped search | `SEARCH_LIMIT` | `null` | layers 0—3 checked |

A3, A6, and A9 remain in the test suite. No state set was truncated and no coverage expectation was raised to manufacture success.

### 5. Backend Discipline, Pure Arithmetic Anchors, and Fault Injection

Three pure Presburger anchors check existence of a successor, that not every integer is even, and the parity partition modulo \(2\). Every observed result agrees with its manual answer.

Six further checks use an artificial backend:

1. `unsat` maps correctly to `TRUE`;
2. `sat` maps correctly to `FALSE`;
3. `unknown` remains `UNKNOWN`;
4. an error response remains `BACKEND_ERROR`;
5. a malformed response remains `BACKEND_ERROR`; and
6. a raised exception remains `BACKEND_ERROR`.

Artificial fault probes are not counted as real backend queries. There was no real Z3 `unknown`, so no fallback solver was enabled and no difficult sentence was removed.

### 6. Overall Counts and Reproduction Acceptance

#### 6.1 Composition of Checks

| Category | Checks |
|---|---:|
| A0—A9 normal forms | 8 |
| Coverage matrix | 19 |
| Disjointness | 7 |
| A8 normal-play base cases | 2 |
| End-to-end algorithms | 11 |
| Full first-order sentences | 15 |
| Pure Presburger anchors | 3 |
| Backend fault injection | 6 |
| Fresh-binder renaming certificates | 2 |
| **Total** | **73** |

The final result is **73 of 73 passed, 0 failed**. The real backend was queried 92 times: 53 `unsat`, 39 `sat`, and no `unknown` or exception.

#### 6.2 Files and Standalone Reproduction

- Reference program: 1194 lines and 43,773 bytes; SHA-256 `9b3b630dfd5e585d47fa07a0db9775fe8b544cf516dbe0faaa6b3ce0b654abff`.
- Full regression log: 33,230 bytes; SHA-256 `8d38219645c8fbb76b8bc7d310ff340ed8bc82d6348eb09f9eb1827dc53ffb66`.
- Tested backend: Z3 5.4.2.
- The program passed syntax compilation.
- After copying the single source file into another directory and executing it from scratch, all 73 results were byte-for-byte identical to the first run. It does not depend on other files in the original directory.

#### 6.3 Implementation-Process Errata

The initial draft contained an invalid placeholder cache decorator; before any formal run it was replaced with the standard-library `functools.lru_cache`. The first outer timing command stopped because the environment lacked `time`, before self-tests ran. Direct execution of the decider then completed the tests. Neither implementation issue caused an oracle change, example deletion, or truth-value guess. The final self-test and standalone rerun both completed without failure.

### 7. Round 3 Decision and Invariant Boundaries

The newly justified statuses are

\[
\boxed{
\texttt{R3\_REFERENCE\_IMPLEMENTATION\_PASS},\quad
\texttt{R3\_REGRESSION\_73\_OF\_73\_PASS},\quad
\texttt{R3\_STANDALONE\_REPRODUCTION\_PASS}.}
\]

They mean that a reference implementation and a finite regression suite passed. They do **not** mean that:

- finite tests “proved” the Round 2 theorem;
- external independent review, Lean formalization, or a second mathematical proof was completed;
- general termination, promise recognition, or complexity was solved;
- scoped L3 was extended to a new language, game class, or all of L3-A; or
- novelty was established or third-quartile-or-better paper originality was demonstrated.

**Final decision: Round 3 reproducible verification is complete, and Round 2's strictly scoped local L3 closure remains unchanged.** Further rounds should not manufacture test variants merely to increase the round count; any later work needs a distinct new mathematical or reviewing objective.
