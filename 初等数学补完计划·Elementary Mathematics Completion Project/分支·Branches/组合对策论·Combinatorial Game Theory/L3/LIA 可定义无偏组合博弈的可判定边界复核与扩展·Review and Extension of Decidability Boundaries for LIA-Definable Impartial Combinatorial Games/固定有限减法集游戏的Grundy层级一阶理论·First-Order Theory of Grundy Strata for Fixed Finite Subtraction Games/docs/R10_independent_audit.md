# 第十轮独立翻译复核

## 中文版

- **项目**：初等数学补完计划／B1 组合对策论
- **轮次**：R10
- **日期**：2026-12-05
- **对象**：L3-A-S 与 L3-A-S-G 一阶翻译链的第二套项目内实现及双后端复核
- **本轮性质**：补足 R9 留下的共享翻译器单点；不引入新数学理论
- **实现版本**：`R10.0`
- **实现裁决**：`R10_INDEPENDENT_TRANSLATION_PASS_WITH_RECORDED_FALLBACK`
- **理论裁决**：`L3_A_S_RESTRICTED_CLOSURE_PASS` 与 `L3_A_S_G_RESTRICTED_CLOSURE_PASS` 均保持不变
- **实测后端**：Z3 `5.4.2`／`z3-solver 5.4.2.0`；CVC5 `1.4.2-modified`／`cvc5 1.4.2`
- **轮次状态**：`R10_INDEPENDENT_TRANSLATION_COMPLETE_STOP`
- **成果归属**：项目内第二翻译实现、等价回归、有限排错与可复现性维护；不是外部独立审稿，也不是新的 L3 授级依据

### 1. 本轮结果

第十轮新增一份程序：

`验证·Verification/L3-A-S-G独立翻译复核器·Independent-Translation Auditor.txt`

它不再让两个后端只消费同一份 R7 输出，而是从同一源公式分别构造两种纯 Presburger 翻译：
\[
(S,\varphi)
\begin{cases}
\xrightarrow{\text{R7}}\psi_7,\\
\xrightarrow{\text{R10 第二实现}}\psi_{10},
\end{cases}
\qquad
\psi_7,\psi_{10}
\begin{cases}
\xrightarrow{\text{R8 编译器}}\text{Z3},\\
\xrightarrow{\text{R9 独立编译器}}\text{CVC5}.
\end{cases}
\]
因此，每个闭句都有 R7／R10 × Z3／CVC5 四路真值判定；同时另行检查两种翻译本身的等价性，而不只比较它们是否碰巧给出同一个布尔答案。

对闭句，程序查询
\[
\neg(\psi_7\iff\psi_{10}).
\]
对带自由变量的无数量词样例，先构造全称闭包，再查询其否定：
\[
\neg\forall\bar x\,(\psi_7\iff\psi_{10}).
\]
两个后端均以 `unsat` 作为该等价回归的成功状态。若首次等价查询返回 `unknown`，程序保留原始状态，并且只走代码中公开声明的一次后备路径；未知状态不会被改写为真或假。

最终结果为：45 个闭句的四路判定全部符合人工预定真值；45 个闭句翻译等价样例和 28 个无数量词全称闭包等价样例，在声明后备后均获双后端有效 `unsat`。初始真实查询共 326 次，后备复核 1 次，总计 327 次；真实 `unknown=1`，真实错误数为 0，后备后的未决数为 0。最终自测状态因此准确保留为 `PASS_WITH_RECORDED_UNKNOWN_AND_FALLBACK`，而不是声称“从未出现未知状态”。

### 2. 第二实现的独立范围与共用部分

R10 的独立翻译核心另行实现了以下部分：

- 规则集、项和公式的合法性校验；
- 全名集合与自由变量集合的递归计算；
- Grundy 递推、有界性检查、长度 \(M\) 窗口登记和首次重复证书搜索；
- 前缀层级表与周期残差层级表构造；
- 独立的新鲜变量供应器，统一使用 `__r10_` 前缀并避开源公式已占名字；
- Grundy 项关系与层级原子的一遍式消去；
- 纯输出检查、自由变量保持检查和新鲜名字碰撞检查。

第二实现路径不调用 R7 的 `build_certificate`、`flatten_term`、`eliminate_g`、`eliminate_strata` 或 `translate` 来生成自己的证书或输出。R7 翻译器只作为被比较的基线运行，不替代 R10 的构造。

仍然共用的部分也必须明示：AST 节点类型、45 个闭句与无数量词测试集、人工真值锚点、序列化与节点计数工具、有限语义求值工具、Z3／CVC5 后端，以及 R2／R4 的一般数学证明。有限直接语义对照还使用同一张 R7 直接 mex 预言机，因此它不是递推语义本身的第二套独立数学实现。

所以，本轮补上的是**项目内翻译代码的第二实现**，不是外部独立审稿、第三方复现、形式化正确性证书或新的数学证明。两种翻译由同一项目编写并共用若干基础设施，共同错误的可能性不能由本轮有限回归彻底排除。

### 3. 第二翻译器的构造

#### 3.1 独立证书搜索

对非空有限规则集 \(S\)，记
\[
m=|S|,\qquad M=\max S,\qquad B=(m+1)^M.
\]
R10 自行按
\[
g_S(0)=0,\qquad
 g_S(n)=\operatorname{mex}\{g_S(n-s):s\in S,\ s\le n\}
\]
递推，并在 \(n\ge M-1\) 时登记完整窗口
\[
W_S(n)=(g_S(n-M+1),\ldots,g_S(n)).
\]
首次发现 \(W_S(a)=W_S(b)\)（\(a<b\)）时返回
\[
p=b-a,\qquad N=a-M+1,
\]
并检查 \(b\le M-1+B\)、\(p>0\)、\(N\ge0\)。R7 与 R10 的证书字典在全部 73 个登记样例上逐项一致；这是一种实现交叉检查，不替代 R2 的窗口终止与周期保持证明。

#### 3.2 层级与 Grundy 项的一遍式关系翻译

R10 不生成含 \(A_{S,k}\) 的中间公式。它先由证书构造有限前缀表和周期残差表，再直接写出纯 Presburger 层级公式 \(\sigma_k(t)\)：前缀位置使用有限等式析取，周期位置使用存在量词和固定次数重复加法；空层级写为 \(t\ne t\)。与 R7 的一个具体构造差异是，\(N+r\) 在 AST 构造时即合并成一个自然数常数。

对项关系 \(\rho(t,o)\)（意为“项 \(t\) 的值为 \(o\)”），变量和自然数常数直接给出等式，加法引入左右值变量。对 Grundy 项，核心构造为
\[
\rho(g_S(u),o)=\exists a\left(
 \bigvee_{k=0}^{m}(\sigma_k(a)\land o=k)
 \land \rho(u,a)
\right).
\]
该式同时表达 \(a\) 是 \(u\) 的值、\(a\) 落在第 \(k\) 层级以及 \(o=k\)，从而把任意有限嵌套 Grundy 项递归扁平化。等式和严格小于原子分别绑定左右项值后再比较；原公式的布尔连接词和量词结构递归保留。

两种实现还采用不同的析取结合顺序和新鲜变量命名，因此输出不是简单复制。翻译结束后，R10 检查输出不含 \(g_S\) 或 \(A_{S,k}\)，自由变量集合恰与源公式相同，且所有新名字均未占用源公式名字。

### 4. 三层证据与完整统计

本轮证据分为三层，不能相互冒充：

| 层次 | 样例与检查 | 实际结果 |
|---|---|---|
| 四路真值判定 | 45 个闭句，R7／R10 × Z3／CVC5 | 27 真、18 假；180 个“路径—句子”判定全部符合人工锚点，四路逐句一致 |
| 两种翻译的后端等价 | 45 个闭句，各在 Z3／CVC5 查询否定等价式 | 90 次初始查询；声明后备后有效结果全部为 `unsat` |
| 无数量词全称闭包等价 | 27 个“QF 套件 × 规则集”样例，加 1 个空层级样例 | 28 样例、56 次初始查询；声明后备后有效结果全部为 `unsat` |
| 直接源语义对照 | 27 个 QF 样例各取 \(36\) 个 \((x,y)\) 赋值，另加空层级的 6 个赋值 | \(27\times36+6=978\) 次，R10 纯输出与原公式直接递推语义全部一致 |
| 确定性与结构检查 | 45 个闭句加 28 个 QF 样例 | 73 次确定性翻译、73 次证书一致性、73 次自由变量保持登记全部通过 |
| 捕获避免 | 源公式显式占用 `__r10_stratum_value_0` | 新变量从 `__r10_stratum_value_1` 开始，探针通过 |
| 非法输入 | 12 类畸形输入 | 全部拒绝 |

45 个闭句完整重放 R9 集合，没有删除或替换困难样例。28 个无数量词样例来自 R7 的 9 个 QF 公式分别作用于 \(S=\{1\}\)、\(S=\{2\}\)、\(S=\{1,3\}\)，再加入 \(S=\{1,3\}\) 上的空层级原子 \(A_{S,2}(x)\)。后者在所有测试赋值上均为假，用于检查空析取不能被误译为真。

查询账为
\[
\underbrace{4\times45}_{\text{闭句真值判定}}
+\underbrace{2\times45}_{\text{闭句翻译等价}}
+\underbrace{2\times28}_{\text{QF 全称闭包等价}}
=326,
\]
再加 1 次 Z3 等价后备，得到 327 次真实后端查询。`four_way_manual_truth_agreement_checks=180` 统计的是四路与 45 句的乘积，不表示存在 180 个不同闭句。

### 5. 困难样例、真实超时与声明后备

唯一触发后备的是 \(S=\{2\}\) 上的 `QF_8_2`：
\[
 g\bigl(g(x+y)+(g(g(x))+y)\bigr)=g(x+g(y)).
\]
R7 输出含 475 个公式节点和 40 个量词，R10 输出含 427 个公式节点和 40 个量词；两者翻译摘要分别为
`67a29fbc6fbf0b957f2f2d55f1e140b3498935b36e4dbd52155ae1cafff7604d` 与
`b1cf05cdb9a1a0ecacbcf8230175d52f373c1267ee50a13c3af367f21fdc338c`。两套独立证书均为 \(m=1,M=2,B=4,a=1,b=5,N=0,p=4\)。

该样例的两个翻译先取全称闭包，再检查双蕴含的否定。最终记录原样保留为：

```text
z3_query = unknown
z3_reason = timeout
cvc5_query = unsat
z3_retry.strategy = qe_smt
z3_retry.query = unsat
z3_retry.reason = [[False]]
z3_effective_query = unsat
cvc5_effective_query = unsat
```

首次 Z3 查询在 20,000 ms 配置下真实返回 `unknown (timeout)`。这不是翻译反例，也不能被解释为等价式为真或为假。CVC5 首次直接返回 `unsat`，无需延长时限。随后，声明的 Z3 `qe_smt` 后备把否定目标归约为单一 `False` 子目标，即 `[[False]]`，程序据此记录后备 `unsat`。

后备只接受单一 `False`／`True` 子目标；非单子目标、非布尔剩余或异常仍分别保持 `unknown` 或错误。CVC5 的 120,000 ms 延长时限路径保留在代码中，但本轮没有触发。最终统计中的 `real_backend_unknown_results=1` 正是上述首次超时，`real_backend_unresolved_after_declared_retry=0` 只表示这个已声明后备解决了本次回归中的未决项，不表示任意输入保证停机，也不表示所有后端查询永不超时。

### 6. 失败口径、非法输入与捕获避免

本轮继续执行保守失败口径：对真值判定的否定查询，`unsat` 映射为 `TRUE`，`sat` 映射为 `FALSE`，`unknown` 保持 `UNKNOWN` 且真值为 `null`，异常或未识别响应保持错误且真值为 `null`。等价回归只有有效 `unsat` 才通过；任何非预期状态都会使自测失败，程序不会删除样例或把未知状态转换成布尔猜测。

12 类被拒绝的非法输入为：

1. 空规则集；
2. 含非正元素的规则集；
3. 含重复元素的规则集；
4. 未严格递增排列的规则集；
5. 未知项节点；
6. 负自然数常数；
7. 越界层级索引；
8. 未知公式节点；
9. 空量词变量名；
10. 要求闭句时仍含自由变量；
11. 纯输出校验中残留 \(g_S\)；
12. 纯输出校验中残留 \(A_{S,k}\)。

捕获避免探针使用源公式
\[
\exists z\,(A_{S,1}(g_S(z))\land z=0),
 \qquad z=\text{`__r10_stratum_value_0`},\quad S=\{1\}.
\]
由于该内部候选名已被源公式占用，R10 不得复用它；实际首个层级值变量为 `__r10_stratum_value_1`，探针通过。这检查的是实现中的具体命名攻击，不是对所有可能变量捕获问题的一般形式化证明。

### 7. 可复现运行方式与最终摘要

环境：Python 3.12、同目录未修改的 R7／R8／R9 源码、`z3-solver 5.4.2.0` 和 `cvc5 1.4.2`。固定发行版安装命令为：

```bash
python3 -m pip install z3-solver==5.4.2.0 cvc5==1.4.2
```

在 `L3逻辑闭合·Logical Closure` 目录运行：

```bash
python3 "验证·Verification/L3-A-S-G独立翻译复核器·Independent-Translation Auditor.txt" --self-test
python3 "验证·Verification/L3-A-S-G独立翻译复核器·Independent-Translation Auditor.txt" --ruleset 1,3
```

最终源码共 35,093 字节、828 行，SHA-256 为：

```text
212a411e10a1b62cfd20586d454cbf6479ff18ff5ea8cf5c5f6a5c22e1993ae7
```

三次最终完整自测逐字节一致，自测 JSON 的 SHA-256 均为：

```text
16b09245e44443146d29f97caf56b5faf12e56de3e309107a429d65491b62e59
```

三次最终 \(S=\{1,3\}\) 示例查询逐字节一致，完整 JSON 的 SHA-256 均为：

```text
45f7ae6283b5fcc536ad6bf159748de5a39646ca52478019a974a66d6ab2f529
```

主要实际字段为：

| 字段 | 实际值 |
|---|---:|
| `status` | `PASS_WITH_RECORDED_UNKNOWN_AND_FALLBACK` |
| `closed_sentence_cases` | 45 |
| `true_sentence_cases` | 27 |
| `false_sentence_cases` | 18 |
| `four_way_manual_truth_agreement_checks` | 180 |
| `sentence_decision_queries` | 180 |
| `sentence_translation_equivalence_queries` | 90 |
| `qf_universal_equivalence_cases` | 28 |
| `qf_universal_equivalence_queries` | 56 |
| `initial_real_backend_queries` | 326 |
| `equivalence_retry_queries` | 1 |
| `total_real_backend_queries` | 327 |
| `r10_direct_source_semantic_checks` | 978 |
| `r10_deterministic_translation_checks` | 73 |
| `certificate_agreement_checks` | 73 |
| `free_variable_preservation_checks` | 73 |
| `invalid_inputs_rejected` | 12 |
| `real_backend_unknown_results` | 1 |
| `real_backend_error_results` | 0 |
| `real_backend_unresolved_after_declared_retry` | 0 |
| `max_r7_formula_nodes` | 359 |
| `max_r10_formula_nodes` | 319 |
| `second_project_internal_translator_implemented` | `true` |
| `r7_certificate_or_translation_functions_called_by_r10` | `false` |
| `ast_node_classes_shared` | `true` |
| `external_independent_translation_review` | `false` |
| `new_mathematical_proof` | `false` |
| `all_inputs_guaranteed_to_terminate_in_practice` | `false` |
| `l3_mathematical_verdicts_changed` | `false` |
| `text_formula_parser_implemented` | `false` |
| `lean_formalization` | `false` |

其中 `max_r7_formula_nodes=359` 与 `max_r10_formula_nodes=319` 是 **45 个闭句集**上的最大值，不包含第 5 节单独报告的 QF 困难样例；后者的 475／427 节点不与这两个字段冲突。

R9 自测在第十轮后重新执行，仍返回 `PASS`，180 次真实查询保持 `unknown=0`、错误数 0，输出 SHA-256 仍为：

```text
558b948316bec15ed39358e22cfc066021e1d0c3bb655bbe1f0428003bdd5bfe
```

R7、R8、R9 源码摘要分别保持为
`f45b66ead01d35fce12d0172e7c7f4a894df7dff65c4a661a3394dc0cc749194`、
`a7994412901d06021e83a0a8c8e3b88eaac3bed0292c04a6bc93fd25b121b432`、
`56803b4665de9f68db7e2e87c624cf221bc10d1e4207d84414ff7a0befaa7a92`。本轮没有回改旧程序来制造一致性。

摘要用于识别最终源码和输出，不构成外部签名、安全审计、求解器正确性证明或 Lean 证书。

### 8. 四路示例查询结果

对 \(S=\{1,3\}\)，示例源句为
\[
\forall q\exists x\left(
 A_{S,1}(g_S(x)+q)
 \land g_S(g_S(x)+1)=q
\right).
\]
人工预定真值为假：取 \(q=m+1=3\)，而固定有限减法游戏的 Grundy 值不超过 \(m=2\)，故第二个合取支不可能成立。四路结果均为：

```text
r7_z3_decision = FALSE
r7_cvc5_decision = FALSE
r10_z3_decision = FALSE
r10_cvc5_decision = FALSE
r7_z3_negated_query = sat
r7_cvc5_negated_query = sat
r10_z3_negated_query = sat
r10_cvc5_negated_query = sat
four_way_definite_agreement = true
```

两种翻译的等价查询在 Z3、CVC5 上首次均为 `unsat`，无需后备。R7 翻译含 175 个公式节点，R10 翻译含 161 个公式节点；两者均含 19 个量词。翻译摘要分别为：

```text
R7  = 5df13a278d1d3c47fed51c8f3379fa1e0f279b4f195610cb136554e7bea442e9
R10 = 41a8a6801c033bbc7274ba6d85c3421ea928cec044b2c2b617731ea6ba59810a
```

这一示例同时展示两点：两种翻译可以有不同 AST 大小和结构；四路真值一致之外，还可以直接对两种翻译的等价性发起后端查询。

### 9. 敌对复核与禁止推论

| 攻击或误读 | 本轮结论 |
|---|---|
| R9 已有双后端，是否已有双翻译器 | 没有；R9 的两后端共用 R7 输出，R10 才新增第二套项目内翻译核心 |
| 四路真值一致是否足以证明翻译等价 | 不足；所以另做 45 个闭句与 28 个 QF 全称闭包的等价查询 |
| 双后端等价 `unsat` 是否是一般数学证明 | 不是；它是有限样例上的外部求解器回归证据，一般性仍来自 R2／R4 |
| 是否完全独立重写了所有基础设施 | 没有；AST、测试、若干求值与序列化工具、后端仍共用 |
| 是否可称外部独立审稿或第三方复现 | 不可；第二实现仍由本项目内部编写 |
| 出现真实 `unknown` 后是否删除困难样例 | 没有；`QF_8_2` 的首次超时、CVC5 结果和 Z3 后备全部保留 |
| 后备后未决数为 0 是否等于从未超时 | 不等于；首次真实 `unknown=1` 被单独记账 |
| 后备成功是否证明任意输入实践停机 | 不证明；它只处理本次一个等价查询 |
| 978 次语义对照是否独立证明了 mex 递推 | 不是；直接语义预言机仍共用 R7 工具，且只覆盖有限赋值 |
| 是否实现文本解析器、内部 Presburger 判定器或 Lean | 均未实现 |
| 是否证明复杂度、效率或最优性 | 没有；节点数差异只是样例记录，不是渐进结论 |
| 是否改变两项限定 L3 裁决 | 不改变；也不升级为 L3-A 整体或 B1 的闭合 |

### 10. 跨轮次状态与历史完整性

R8 解决单个真实外部后端的真值判定；R9 排除单一后端编译与求解路径的单点；R10 进一步排除“只有一份翻译实现”的项目内单点。三者提供的都是实现与回归证据，数学定理的一般性仍由既有证明承担。

当前程序工件分工为：

| 工件 | 当前职责 |
|---|---|
| R3 基础验证器 | 窗口、层级、样例项和固定 XOR 的有限验证 |
| R6 嵌套项验证器 | 直接项值与 R4 扁平化关系的有限对照 |
| R7 一阶翻译器 | 第一套一般基础／扩张 AST 到纯 Presburger AST 的翻译 |
| R8 求解器判定器 | Z3 自然数守护编译、真值查询和失败状态保留 |
| R9 双后端交叉验证器 | 独立 CVC5 编译与 Z3／CVC5 逐句对照 |
| R10 独立翻译复核器 | 第二套单遍翻译、四路真值判定、双后端等价与直接源语义回归 |

交付前按既有 SHA-256 清单逐一复核 R1—R9 的 12 份研究 Markdown 和 5 份程序源码，共 17 份历史工件，全部逐字节不变。加入 R10 源码和本报告后，本目录共有 13 份研究 Markdown 和 6 份程序源码。R5 仍是历史全链路审计入口，R9 是双后端交叉验证入口，本文件是第二翻译实现与等价复核的最新入口。

后续可准确表述为：“**一般 AST 翻译已有两套项目内实现；Z3 与 CVC5 支持的四路句子真值判定、有限双后端翻译等价回归及无数量词全称闭包回归已实现；一个真实首次超时及其声明后备已公开记录。**”不得省略项目内部性、有限性和后备记录。

### 11. L3 与独立论文边界

本轮没有修改 L3-A-S 或 L3-A-S-G 的定义、定理或限定闭合裁决。项目内“补上可补的 L3 部分”已经由此前数学证明和随后软件链完成，本轮只是对该链的翻译实现再做交叉复核；它不构成新的学术成果授级依据。

既有独立论文评估同样不变：该工作适合作为项目内限定 L3 闭合复核，不适合作为独立三区以上 AI for Math 论文。公开项目未检出同题不构成原创性证明，经典周期性与 Presburger 理论对创新高度的限制也没有因增加一套实现和更多求解器查询而改变。

### 12. 第十轮最终登记

**新增交付：**一份第二套项目内单遍翻译与双后端复核程序，以及本中英双语报告。

**实现裁决：**`R10_INDEPENDENT_TRANSLATION_PASS_WITH_RECORDED_FALLBACK`。45 个闭句四路判定全部符合人工真值；90 次闭句等价初始查询与 56 次 QF 全称闭包等价初始查询完成，唯一真实 Z3 超时经一次声明 `qe_smt` 后备得到有效 `unsat`；978 次直接源语义对照、73 次确定性／证书／自由变量检查、12 类非法输入拒绝和 1 个捕获避免探针全部通过。初始 326 次查询加 1 次后备共 327 次，真实 `unknown=1`、错误数 0、后备后未决数 0。

**理论状态：**两项限定 L3 闭合裁决及其依据保持不变。本轮不是新的数学证明，不形成新学术成果归属。

**剩余边界：**没有外部独立审稿、文本解析器、项目内部 Presburger 判定算法或 Lean 形式化，也没有任意输入实践保证停机、复杂度、效率或最优性结论。

**轮次裁决：**登记为 `R10_INDEPENDENT_TRANSLATION_COMPLETE_STOP`。本轮完成第二翻译实现与最终复核目标，不自动开始第十一轮。

# Round 10 Independent Translation Audit

## English Version

- **Project**: Elementary Mathematics Completion Project / B1 Combinatorial Game Theory
- **Round**: R10
- **Date**: 2026-12-05
- **Object**: a second project-internal implementation of the first-order translation chain for L3-A-S and L3-A-S-G, with dual-backend cross-checking
- **Nature of this round**: close the shared-translator single point left by R9; no new mathematical theory
- **Implementation version**: `R10.0`
- **Implementation verdict**: `R10_INDEPENDENT_TRANSLATION_PASS_WITH_RECORDED_FALLBACK`
- **Theoretical verdicts**: `L3_A_S_RESTRICTED_CLOSURE_PASS` and `L3_A_S_G_RESTRICTED_CLOSURE_PASS` remain unchanged
- **Backends actually tested**: Z3 `5.4.2` / `z3-solver 5.4.2.0`; CVC5 `1.4.2-modified` / `cvc5 1.4.2`
- **Round status**: `R10_INDEPENDENT_TRANSLATION_COMPLETE_STOP`
- **Attribution**: a second project-internal translator, equivalence regression, finite error-seeking, and reproducibility maintenance; neither external independent review nor a new basis for conferring L3

### 1. Result of this round

Round 10 adds one program:

`验证·Verification/L3-A-S-G独立翻译复核器·Independent-Translation Auditor.txt`

Rather than letting both backends consume only the same R7 output, it constructs two pure Presburger translations separately from the same source formula:
\[
(S,\varphi)
\begin{cases}
\xrightarrow{\text{R7}}\psi_7,\\
\xrightarrow{\text{second R10 implementation}}\psi_{10},
\end{cases}
\qquad
\psi_7,\psi_{10}
\begin{cases}
\xrightarrow{\text{R8 compiler}}\text{Z3},\\
\xrightarrow{\text{independent R9 compiler}}\text{CVC5}.
\end{cases}
\]
Every closed sentence therefore receives four truth decisions, namely R7/R10 × Z3/CVC5. The program also checks equivalence of the two translations themselves instead of merely checking whether they happen to return the same Boolean answer.

For a closed sentence, it queries
\[
\neg(\psi_7\iff\psi_{10}).
\]
For a quantifier-free sample with free variables, it first forms the universal closure and then queries its negation:
\[
\neg\forall\bar x\,(\psi_7\iff\psi_{10}).
\]
For both backends, `unsat` is the successful status for this equivalence regression. If an initial equivalence query returns `unknown`, the original status remains visible and the program takes only the single fallback path explicitly declared in the code. An unknown status is never rewritten as true or false.

The final results are as follows. All four-way decisions on 45 closed sentences match their manually predetermined truths. The 45 closed-sentence translation-equivalence cases and 28 universal-closure equivalence cases for quantifier-free formulas all receive effective dual-backend `unsat` results after the declared fallback. There are 326 initial real queries and one fallback query, giving 327 in total. There is one real `unknown`, zero real errors, and zero unresolved items after the fallback. The final self-test status is therefore accurately retained as `PASS_WITH_RECORDED_UNKNOWN_AND_FALLBACK`, rather than claiming that no unknown ever occurred.

### 2. Exact independent scope and shared components

The independent R10 translation core separately implements:

- validation of rulesets, terms, and formulas;
- recursive computation of all variable names and free variable names;
- the Grundy recurrence, boundedness check, length-\(M\) window registration, and first-repetition certificate search;
- construction of prefix-stratum and periodic-residue-stratum tables;
- an independent fresh-variable supply with the uniform `__r10_` prefix, avoiding every name occupied by the source formula;
- one-pass elimination of Grundy-term relations and stratum atoms;
- pure-output checks, free-variable preservation checks, and fresh-name collision checks.

The second implementation path does not call R7's `build_certificate`, `flatten_term`, `eliminate_g`, `eliminate_strata`, or `translate` to generate its own certificate or output. The R7 translator runs only as the baseline being compared and does not replace R10's construction.

The shared components must also be explicit: AST node classes, the 45 closed sentences and quantifier-free test set, manual truth anchors, serialization and node-counting utilities, finite semantic-evaluation utilities, the Z3/CVC5 backends, and the general R2/R4 mathematical proofs. The finite direct-semantic comparisons also use the same direct R7 mex oracle, so they are not a second independent mathematical implementation of the recurrence semantics itself.

Thus this round supplies a **second project-internal implementation of the translation code**, not external independent review, third-party reproduction, a formal correctness certificate, or a new mathematical proof. Both implementations were authored within the same project and share infrastructure; finite regression cannot eliminate every possibility of a common error.

### 3. Construction of the second translator

#### 3.1 Independent certificate search

For a nonempty finite ruleset \(S\), write
\[
m=|S|,\qquad M=\max S,\qquad B=(m+1)^M.
\]
R10 independently computes
\[
g_S(0)=0,\qquad
 g_S(n)=\operatorname{mex}\{g_S(n-s):s\in S,\ s\le n\},
\]
and, whenever \(n\ge M-1\), registers the complete window
\[
W_S(n)=(g_S(n-M+1),\ldots,g_S(n)).
\]
On the first repetition \(W_S(a)=W_S(b)\) with \(a<b\), it returns
\[
p=b-a,\qquad N=a-M+1,
\]
and checks \(b\le M-1+B\), \(p>0\), and \(N\ge0\). The R7 and R10 certificate dictionaries agree field by field on all 73 registered cases. This is an implementation cross-check and does not replace R2's proof of window termination and period preservation.

#### 3.2 One-pass relational translation of strata and Grundy terms

R10 generates no intermediate formula containing \(A_{S,k}\). It first constructs finite-prefix and periodic-residue tables from the certificate, then directly writes a pure Presburger stratum formula \(\sigma_k(t)\): prefix positions use a finite disjunction of equalities, periodic positions use an existential quantifier and fixed repeated addition, and an empty stratum is written as \(t\ne t\). One concrete difference from R7 is that \(N+r\) is folded into a single natural-number constant during AST construction.

For the term relation \(\rho(t,o)\), meaning “term \(t\) has value \(o\)”, variables and natural constants give direct equalities, while addition introduces variables for the left and right values. For a Grundy term, the central construction is
\[
\rho(g_S(u),o)=\exists a\left(
 \bigvee_{k=0}^{m}(\sigma_k(a)\land o=k)
 \land \rho(u,a)
\right).
\]
This simultaneously states that \(a\) is the value of \(u\), that \(a\) lies in stratum \(k\), and that \(o=k\), thereby recursively flattening arbitrarily finitely nested Grundy terms. Equality and strict-order atoms bind the values of their left and right terms before comparing them; Boolean connectives and quantifier structure are recursively preserved.

The two implementations also use different disjunction associations and fresh-variable names, so their outputs are not literal copies. After translation, R10 checks that its output contains neither \(g_S\) nor \(A_{S,k}\), that its free-variable set is exactly that of the source, and that none of its fresh names was occupied in the source formula.

### 4. Three levels of evidence and complete statistics

The evidence has three levels, which must not be substituted for one another:

| Level | Cases and checks | Actual result |
|---|---|---|
| Four-way truth decision | 45 closed sentences, R7/R10 × Z3/CVC5 | 27 true and 18 false; all 180 route-sentence decisions match the manual anchors and agree sentence by sentence |
| Backend equivalence of the two translations | 45 closed sentences, querying the negated biconditional on each of Z3/CVC5 | 90 initial queries; every effective result after the declared fallback is `unsat` |
| Universal-closure equivalence for quantifier-free formulas | 27 QF-suite/ruleset cases plus one empty-stratum case | 28 cases and 56 initial queries; every effective result after the declared fallback is `unsat` |
| Direct source-semantic comparison | Each of 27 QF cases at 36 assignments \((x,y)\), plus six assignments for the empty stratum | \(27\times36+6=978\) checks; every pure R10 output agrees with direct source-recurrence semantics |
| Determinism and structural checks | 45 closed sentences plus 28 QF cases | 73 deterministic-translation checks, 73 certificate-agreement checks, and 73 registered free-variable preservation checks pass |
| Capture avoidance | The source explicitly occupies `__r10_stratum_value_0` | Fresh names begin with `__r10_stratum_value_1`; the probe passes |
| Invalid inputs | Twelve malformed-input classes | All are rejected |

The 45 closed sentences replay the entire R9 set without deleting or replacing difficult cases. The 28 quantifier-free cases comprise R7's nine QF formulas under each of \(S=\{1\}\), \(S=\{2\}\), and \(S=\{1,3\}\), followed by the empty-stratum atom \(A_{S,2}(x)\) for \(S=\{1,3\}\). The latter is false at every tested assignment and checks that an empty disjunction is not mistranslated as true.

The query account is
\[
\underbrace{4\times45}_{\text{closed-sentence truth decisions}}
+\underbrace{2\times45}_{\text{closed-sentence translation equivalence}}
+\underbrace{2\times28}_{\text{QF universal-closure equivalence}}
=326,
\]
plus one Z3 equivalence fallback, giving 327 real backend queries. The field `four_way_manual_truth_agreement_checks=180` counts the product of four routes and 45 sentences; it does not mean that there are 180 distinct closed sentences.

### 5. The difficult case, real timeout, and declared fallback

The only case triggering a fallback is `QF_8_2` for \(S=\{2\}\):
\[
 g\bigl(g(x+y)+(g(g(x))+y)\bigr)=g(x+g(y)).
\]
The R7 output has 475 formula nodes and 40 quantifiers; the R10 output has 427 formula nodes and 40 quantifiers. Their respective translation digests are
`67a29fbc6fbf0b957f2f2d55f1e140b3498935b36e4dbd52155ae1cafff7604d` and
`b1cf05cdb9a1a0ecacbcf8230175d52f373c1267ee50a13c3af367f21fdc338c`. Both independent certificates give \(m=1,M=2,B=4,a=1,b=5,N=0,p=4\).

For this case, the two translations are universally closed before the negation of their biconditional is checked. The final record is retained verbatim as:

```text
z3_query = unknown
z3_reason = timeout
cvc5_query = unsat
z3_retry.strategy = qe_smt
z3_retry.query = unsat
z3_retry.reason = [[False]]
z3_effective_query = unsat
cvc5_effective_query = unsat
```

The initial Z3 query genuinely returns `unknown (timeout)` under the 20,000 ms configuration. This is not a translation counterexample, and it cannot be interpreted as either truth or falsity of the equivalence. CVC5 directly returns `unsat` on its first query and needs no extended timeout. The declared Z3 `qe_smt` fallback then reduces the negated goal to a single `False` subgoal, namely `[[False]]`, from which the program records fallback `unsat`.

The fallback accepts only a single `False`/`True` subgoal; a non-singleton result, a remaining non-Boolean goal, or an exception remains `unknown` or an error, respectively. A 120,000 ms extended-timeout path for CVC5 remains in the code but was not triggered in this round. The final `real_backend_unknown_results=1` is precisely the initial timeout above. The value `real_backend_unresolved_after_declared_retry=0` says only that the declared fallback resolved the pending item in this regression; it does not guarantee practical termination on arbitrary inputs or imply that backend queries never time out.

### 6. Failure policy, invalid inputs, and capture avoidance

The conservative failure policy remains in force. For a negated truth-decision query, `unsat` maps to `TRUE`, `sat` maps to `FALSE`, `unknown` remains `UNKNOWN` with truth `null`, and an exception or unrecognised response remains an error with truth `null`. An equivalence regression passes only with effective `unsat`; any unexpected status fails the self-test. The program neither deletes cases nor converts an unknown status into a Boolean guess.

The twelve rejected invalid-input classes are:

1. an empty ruleset;
2. a ruleset containing a nonpositive element;
3. a ruleset containing duplicate elements;
4. a ruleset not arranged in strictly increasing order;
5. an unknown term node;
6. a negative natural-number constant;
7. an out-of-range stratum index;
8. an unknown formula node;
9. an empty quantifier variable name;
10. free variables when a sentence is required;
11. residual \(g_S\) during pure-output validation;
12. residual \(A_{S,k}\) during pure-output validation.

The capture-avoidance probe uses the source formula
\[
\exists z\,(A_{S,1}(g_S(z))\land z=0),
 \qquad z=\text{`__r10_stratum_value_0`},\quad S=\{1\}.
\]
Because this candidate internal name is already occupied by the source, R10 must not reuse it; the actual first stratum-value variable is `__r10_stratum_value_1`, and the probe passes. This checks a concrete naming attack on the implementation, not a general formal proof against every possible variable-capture defect.

### 7. Reproducible execution and final digests

Environment: Python 3.12, unchanged sibling R7/R8/R9 sources, `z3-solver 5.4.2.0`, and `cvc5 1.4.2`. The fixed distributions can be installed with:

```bash
python3 -m pip install z3-solver==5.4.2.0 cvc5==1.4.2
```

From the `L3逻辑闭合·Logical Closure` directory, run:

```bash
python3 "验证·Verification/L3-A-S-G独立翻译复核器·Independent-Translation Auditor.txt" --self-test
python3 "验证·Verification/L3-A-S-G独立翻译复核器·Independent-Translation Auditor.txt" --ruleset 1,3
```

The final source contains 35,093 bytes and 828 lines. Its SHA-256 is:

```text
212a411e10a1b62cfd20586d454cbf6479ff18ff5ea8cf5c5f6a5c22e1993ae7
```

The three final complete self-tests were byte-identical. The SHA-256 of each self-test JSON was:

```text
16b09245e44443146d29f97caf56b5faf12e56de3e309107a429d65491b62e59
```

The three final example queries with \(S=\{1,3\}\) were byte-identical. The SHA-256 of each complete JSON output was:

```text
45f7ae6283b5fcc536ad6bf159748de5a39646ca52478019a974a66d6ab2f529
```

Principal actual fields are:

| Field | Actual value |
|---|---:|
| `status` | `PASS_WITH_RECORDED_UNKNOWN_AND_FALLBACK` |
| `closed_sentence_cases` | 45 |
| `true_sentence_cases` | 27 |
| `false_sentence_cases` | 18 |
| `four_way_manual_truth_agreement_checks` | 180 |
| `sentence_decision_queries` | 180 |
| `sentence_translation_equivalence_queries` | 90 |
| `qf_universal_equivalence_cases` | 28 |
| `qf_universal_equivalence_queries` | 56 |
| `initial_real_backend_queries` | 326 |
| `equivalence_retry_queries` | 1 |
| `total_real_backend_queries` | 327 |
| `r10_direct_source_semantic_checks` | 978 |
| `r10_deterministic_translation_checks` | 73 |
| `certificate_agreement_checks` | 73 |
| `free_variable_preservation_checks` | 73 |
| `invalid_inputs_rejected` | 12 |
| `real_backend_unknown_results` | 1 |
| `real_backend_error_results` | 0 |
| `real_backend_unresolved_after_declared_retry` | 0 |
| `max_r7_formula_nodes` | 359 |
| `max_r10_formula_nodes` | 319 |
| `second_project_internal_translator_implemented` | `true` |
| `r7_certificate_or_translation_functions_called_by_r10` | `false` |
| `ast_node_classes_shared` | `true` |
| `external_independent_translation_review` | `false` |
| `new_mathematical_proof` | `false` |
| `all_inputs_guaranteed_to_terminate_in_practice` | `false` |
| `l3_mathematical_verdicts_changed` | `false` |
| `text_formula_parser_implemented` | `false` |
| `lean_formalization` | `false` |

The values `max_r7_formula_nodes=359` and `max_r10_formula_nodes=319` are maxima over the **45-closed-sentence set** and exclude the difficult QF case reported separately in Section 5. Its 475/427 node counts therefore do not conflict with these fields.

The R9 self-test was rerun after Round 10 and still returned `PASS`. Its 180 real queries again yielded `unknown=0` and zero errors, with output SHA-256:

```text
558b948316bec15ed39358e22cfc066021e1d0c3bb655bbe1f0428003bdd5bfe
```

The R7, R8, and R9 source digests remain
`f45b66ead01d35fce12d0172e7c7f4a894df7dff65c4a661a3394dc0cc749194`,
`a7994412901d06021e83a0a8c8e3b88eaac3bed0292c04a6bc93fd25b121b432`, and
`56803b4665de9f68db7e2e87c624cf221bc10d1e4207d84414ff7a0befaa7a92`, respectively. No old program was retroactively edited to manufacture agreement.

The digests identify the final source and outputs. They are not an external signature, security audit, solver-correctness proof, or Lean certificate.

### 8. Result of the four-way example query

For \(S=\{1,3\}\), the source sentence is
\[
\forall q\exists x\left(
 A_{S,1}(g_S(x)+q)
 \land g_S(g_S(x)+1)=q
\right).
\]
Its manually predetermined truth is false: take \(q=m+1=3\), whereas a fixed finite subtraction game has Grundy values at most \(m=2\), so the second conjunct cannot hold. All four routes return:

```text
r7_z3_decision = FALSE
r7_cvc5_decision = FALSE
r10_z3_decision = FALSE
r10_cvc5_decision = FALSE
r7_z3_negated_query = sat
r7_cvc5_negated_query = sat
r10_z3_negated_query = sat
r10_cvc5_negated_query = sat
four_way_definite_agreement = true
```

The equivalence query for the two translations is immediately `unsat` on both Z3 and CVC5, with no fallback. The R7 translation has 175 formula nodes and the R10 translation has 161; both contain 19 quantifiers. Their translation digests are:

```text
R7  = 5df13a278d1d3c47fed51c8f3379fa1e0f279b4f195610cb136554e7bea442e9
R10 = 41a8a6801c033bbc7274ba6d85c3421ea928cec044b2c2b617731ea6ba59810a
```

This example demonstrates two points: the translations can have different AST sizes and structures, and their equivalence can be queried directly in addition to comparing four-way truth decisions.

### 9. Adversarial review and prohibited conclusions

| Attack or misreading | Conclusion for this round |
|---|---|
| Did R9's dual backends already provide two translators? | No. R9's backends shared the R7 output; R10 adds the second project-internal translation core |
| Does four-way truth agreement alone establish translation equivalence? | No. Separate equivalence queries were therefore run for 45 closed sentences and 28 QF universal closures |
| Is dual-backend equivalence `unsat` a general mathematical proof? | No. It is external-solver regression evidence on finite cases; generality still comes from R2/R4 |
| Was every piece of infrastructure independently rewritten? | No. AST classes, tests, several evaluation and serialization utilities, and the backends remain shared |
| Can this be called external independent review or third-party reproduction? | No. The second implementation was still written within this project |
| Was a difficult case deleted after a real `unknown`? | No. The initial timeout, CVC5 result, and Z3 fallback for `QF_8_2` are all retained |
| Does zero unresolved after fallback mean that no timeout occurred? | No. The initial real `unknown=1` is accounted separately |
| Does fallback success prove practical termination on arbitrary inputs? | No. It handles only this one equivalence query |
| Do 978 semantic comparisons independently prove the mex recurrence? | No. The direct semantic oracle still shares R7 utilities and covers only finite assignments |
| Are a textual parser, internal Presburger decision procedure, or Lean implementation supplied? | No |
| Are complexity, efficiency, or optimality proved? | No. Node-count differences are sample records, not asymptotic conclusions |
| Does this change either restricted L3 verdict? | No. It upgrades neither L3-A as a whole nor B1 |

### 10. Cross-round state and historical integrity

R8 established truth decision through one real external backend. R9 addressed the single point of one backend-compilation and solving path. R10 further addresses the project-internal single point of having only one translation implementation. All three provide implementation and regression evidence; the generality of the mathematical theorems remains carried by the existing proofs.

The current program-artifact division is:

| Artifact | Current role |
|---|---|
| R3 base verifier | Finite verification of windows, strata, sample terms, and fixed XOR |
| R6 nested-term verifier | Finite comparison of direct term values with R4 flattening relations |
| R7 first-order translator | First general translation of base/expanded ASTs into pure Presburger ASTs |
| R8 solver-backed decider | Guarded Z3 natural-number compilation, truth queries, and preservation of failure states |
| R9 dual-backend cross-validator | Independent CVC5 compilation and sentence-by-sentence Z3/CVC5 comparison |
| R10 independent-translation auditor | Second one-pass translator, four-way truth decisions, dual-backend equivalence, and direct source-semantic regression |

Before delivery, all 17 historical artifacts from R1—R9—twelve research Markdown documents and five program sources—were checked one by one against their existing SHA-256 inventory. Every file remained byte-identical. Including the R10 source and this report, the directory now contains thirteen research Markdown documents and six program source files. R5 remains the historical end-to-end audit entry point, R9 the dual-backend cross-validation entry point, and this file the current entry point for the second translation implementation and equivalence review.

The accurate later description is: **general AST translation now has two project-internal implementations; Z3- and CVC5-supported four-way sentence-truth decisions, finite dual-backend translation-equivalence regression, and quantifier-free universal-closure regression are implemented; one real initial timeout and its declared fallback are openly recorded**. The project-internal nature, finite scope, and fallback record must not be omitted.

### 11. L3 and standalone-paper boundaries

This round changes neither the definitions, theorems, nor restricted closure verdicts for L3-A-S or L3-A-S-G. The project-internal target of completing the completable L3 portion had already been met by the earlier mathematical proofs and subsequent software chain; this round merely cross-checks that chain's translation implementation again. It supplies no new basis for academic-result attribution.

The earlier standalone-paper assessment also remains unchanged: the work is suitable as a project-internal restricted L3 closure review, not as a standalone Q3-or-better AI for Math paper. Failure to find the same topic in public projects is not proof of originality, and the limits imposed by classical periodicity and Presburger theory on its innovative height are not altered by adding an implementation and more solver queries.

### 12. Final Round 10 registration

**New deliverables:** one second project-internal one-pass translation and dual-backend review program, together with this Chinese-English bilingual report.

**Implementation verdict:** `R10_INDEPENDENT_TRANSLATION_PASS_WITH_RECORDED_FALLBACK`. Four-way decisions on all 45 closed sentences match the manual truths. Ninety initial closed-sentence equivalence queries and 56 initial QF universal-closure equivalence queries were completed; the sole real Z3 timeout received an effective `unsat` through one declared `qe_smt` fallback. All 978 direct source-semantic comparisons, 73 determinism/certificate/free-variable checks, twelve invalid-input rejections, and one capture-avoidance probe passed. There were 326 initial queries plus one fallback, giving 327 in total, with one real `unknown`, zero errors, and zero unresolved after fallback.

**Theoretical state:** both restricted L3 closure verdicts and their grounds remain unchanged. This round is not a new mathematical proof and receives no new academic-result attribution.

**Remaining boundaries:** no external independent review, textual parser, project-internal Presburger decision algorithm, or Lean formalization is supplied; there is no guaranteed practical termination on arbitrary inputs and no complexity, efficiency, or optimality conclusion.

**Round decision:** registered as `R10_INDEPENDENT_TRANSLATION_COMPLETE_STOP`. The second translation implementation and final-review target is complete, and Round 11 does not start automatically.
