# 第九轮双后端交叉验证

## 中文版

- **项目**：初等数学补完计划／B1 组合对策论
- **轮次**：R9
- **日期**：2026-12-05
- **对象**：L3-A-S 与 L3-A-S-G 求解器支持判定链的独立后端交叉验证
- **本轮性质**：排除单一后端、单一后端编译器和查询记账的单点故障；不引入新数学理论
- **实现版本**：`R9.0`
- **实现裁决**：`R9_DUAL_BACKEND_CROSS_VALIDATION_PASS`
- **理论裁决**：`L3_A_S_RESTRICTED_CLOSURE_PASS` 与 `L3_A_S_G_RESTRICTED_CLOSURE_PASS` 均保持不变
- **实测后端**：Z3 `5.4.2`／`z3-solver 5.4.2.0`；CVC5 `1.4.2-modified`／`cvc5 1.4.2`
- **轮次状态**：`R9_CROSS_VALIDATION_COMPLETE_STOP`
- **成果归属**：独立后端接入、作用域对抗测试、可复现性维护和有限排错；非原创，不是新的 L3 授级依据

### 1. 本轮结果

第九轮新增一份程序：

`验证·Verification/L3-A-S-G双后端交叉验证器·Dual-Backend Cross-Validator.txt`

它对同一输入执行两条后端路径：
\[
(S,\varphi)\xrightarrow{\text{R7}}\psi
\quad\begin{cases}
\psi\xrightarrow{\text{R8 编译器}}[\psi]_{\mathrm{Z3}},\\
\psi\xrightarrow{\text{R9 独立编译器}}[\psi]_{\mathrm{CVC5}}.
\end{cases}
\]
两个后端分别接受否定式判定查询和直接查询。程序逐句比较人工预定真值、Z3 真值、CVC5 真值及四种原始 `sat/unsat` 状态。

本轮完整重放 R8 的 37 个锚点，没有删除、替换或降低任何样例；另加入 8 个作用域与量词对抗句，共 45 句，其中 27 真、18 假。两个后端各执行 90 次真实查询，合计 180 次。45 句全部符合人工预期，且两个后端全部给出一致的确定真值；真实 `unknown` 和后端错误均为 0。

三次完整自测逐字节一致，三次 `S={1,3}` 双后端示例查询也逐字节一致。

### 2. 独立性究竟覆盖到哪里

本轮的独立性是**后端编译与求解层的独立性**，具体包括：

- CVC5 编译器直接从 R7 的纯 AST 递归构造项和公式，不读取 Z3 表达式；
- CVC5 使用自己的绑定变量、变量环境、整数值、布尔节点和量词节点；
- 两个后端分别调用各自的 Python API 和求解过程；
- R9 对两种原始响应另行执行状态到真值的映射，没有调用 R8 的裁决函数；
- 每句记录两个不同的后端表达式摘要、两套绑定变量数量和四个原始查询状态。

仍然共用的部分是：R7 翻译器、同一份翻译输出、同一组人工真值锚点，以及 R2／R4 的一般数学证明。因此，本轮**不是 R7 的第二份独立实现**，也不是外部独立审稿。两个编译器虽分别实现，仍由本项目编写，不能冒充形式化正确性证书。

### 3. CVC5 后端编码与运行配置

CVC5 与 Z3 一样使用整数排序，所以自然数语义仍编码为
\[
[\exists x\,\varphi]
=\exists z\,(z\ge0\land[\varphi]),
\qquad
[\forall x\,\varphi]
=\forall z\,(z\ge0\Rightarrow[\varphi]).
\]
R9 使用 CVC5 的 `mkVar` 构造绑定变量，使用 `VARIABLE_LIST` 与 `EXISTS/FORALL` 构造量词。每个量词节点获得独立内部名字 `__r9_cvc5_nat_binder_i`，环境按子树复制。

程序设置逻辑 `LIA`，每次查询使用 `tlimit=20000` 毫秒。版本信息按实际运行时返回记录为 `1.4.2-modified`，Python 发行包版本为 `1.4.2`；`modified` 字段没有被隐去，也不据此推断具体修改内容。版本记录不表示最新版本断言。

后端只接受无自由变量的纯 Presburger 闭句，并检查绑定变量数等于 R7 输出量词数、所有内部绑定名互不相同。超时配置是实验参数，不是完备性或复杂度证明。

### 4. 完整样例集与八个新增对抗句

45 句按规则集分布为：\(S=\{1\}\) 31 句，\(S=\{2\}\) 7 句，\(S=\{1,3\}\) 7 句。R8 原有类别与数量全部保留，新增八句如下。

| 新增样例 | 公式或攻击点 | 人工预期与理由 |
|---|---|---|
| `R9_addition_commutative` | \(\forall x\forall y\,(x+y=y+x)\) | 真；自然数加法交换律 |
| `R9_addition_total` | \(\forall x\forall y\exists z\,(z=x+y)\) | 真；取 \(z=x+y\) |
| `R9_additive_zero_exists` | \(\exists x\forall y\,(x+y=y)\) | 真；取 \(x=0\) |
| `R9_no_universal_natural_additive_inverse` | \(\forall x\exists y\,(x+y=0)\) | 假；\(x=1\) 时无自然数 \(y\) |
| `R9_strict_order_asymmetric` | \(\forall x\forall y\,(x<y\Rightarrow\neg(y<x))\) | 真；严格小于的非对称性 |
| `R9_shadowing_restores_outer_variable` | \(\forall x((\exists x\,(x=1))\land(\exists y\,(y=x)))\) | 真；第一个存在句恒真，第二个 \(x\) 必须恢复为外层变量，并取 \(y=x\) |
| `R9_inner_shadowing_can_falsify` | \(\exists x(x=0\land\forall x\,(x=1))\) | 假；内层全称句本身为假，且不得与外层 \(x=0\) 混同 |
| `R9_quantifier_duality` | \((\exists x\,A_{S,0}(x))\iff\neg\forall x\neg A_{S,0}(x)\) | 真；经典量词对偶，与具体层级表无关 |

第六句专门攻击环境恢复：若编译内层 \(\exists x\) 后错误地把变量环境留给兄弟分支，第二个合取支中的 \(x\) 就会错误指向已经离开作用域的内层变量。第八句同时迫使 R7 对两个层级原子分别生成翻译，再经两个后端处理双蕴含、存在、全称和否定。

所有预期均由上述人工理由预先固定，不是先观察求解器答案再回填标签。

### 5. 真实查询结果与一致性判据

对每个闭句 \(\psi\)，两个后端均查询 \(\neg[\psi]\) 与 \([\psi]\)。预期关系为：

| 人工真值 | 否定式查询 | 直接查询 | 否定式判定 |
|---|---|---|---|
| 真 | `unsat` | `sat` | `TRUE` |
| 假 | `sat` | `unsat` | `FALSE` |

本轮实际结果：

- 45 次人工锚点—Z3 一致性检查通过；
- 45 次人工锚点—CVC5 一致性检查通过；
- 45 次 Z3—CVC5 确定真值一致性检查通过；
- 每句的两个后端绑定变量数都等于翻译输出量词数；
- 每个后端均完成 90 次查询，共 180 次；
- 180 次真实查询中，`unknown=0`、错误状态 \(=0\)。

直接查询与否定查询共享相应后端的编译表达式，用于检查真值记账；跨后端比较则使用两套编译器和两套求解调用。两者都不把有限样本升级为所有合法输入的一般证明。

### 6. 故障路径、非法输入与整数域对照

CVC5 故障注入覆盖四条路径：

1. 模拟 `unknown` 结果：返回 `UNKNOWN`，真值为 `null`；
2. 模拟无法识别的 `bogus` 结果：归一为错误并返回 `BACKEND_ERROR`，真值为 `null`；
3. 模拟求解器抛出异常：返回 `BACKEND_ERROR`，真值为 `null`；
4. 模拟返回 `None` 的畸形响应：异常被隔离，返回 `BACKEND_ERROR`，真值为 `null`。

这些故障只测试控制流，不计入 180 次真实查询，也不被解释为真实 CVC5 在这些样例上失败。

11 类非法输入拒绝包括：CVC5 入口的自由变量、残留 \(g_S\)、残留 \(A_{S,k}\)、负常数、未知公式节点、未知项节点、零超时、布尔超时，以及完整交叉管线中的自由变量、空规则集和越界层级索引。

两个 CVC5 整数域对照再次确认：\(\exists x(x+1=0)\) 与 \(\forall x\exists y(y<x)\) 在未加自然数守护的整数域中均可满足；对应自然数源句在完整管线中均由两个后端判假。

### 7. 可复现运行方式与最终摘要

环境：Python 3.12、同目录未修改的 R7／R8 源码、`z3-solver 5.4.2.0` 和 `cvc5 1.4.2`。固定发行版安装命令为：

```bash
python3 -m pip install z3-solver==5.4.2.0 cvc5==1.4.2
```

在 `L3逻辑闭合·Logical Closure` 目录运行：

```bash
python3 "验证·Verification/L3-A-S-G双后端交叉验证器·Dual-Backend Cross-Validator.txt" --self-test
python3 "验证·Verification/L3-A-S-G双后端交叉验证器·Dual-Backend Cross-Validator.txt" --ruleset 1,3
```

最终源码共 24,518 字节、616 行，SHA-256 为：

```text
56803b4665de9f68db7e2e87c624cf221bc10d1e4207d84414ff7a0befaa7a92
```

三次完整自测均返回 `PASS`，自测 JSON 的 SHA-256 均为：

```text
558b948316bec15ed39358e22cfc066021e1d0c3bb655bbe1f0428003bdd5bfe
```

三次双后端示例查询的完整 JSON 的 SHA-256 均为：

```text
bacc41d0e49d80996bab3ccc57ff46829a01a9da5830c384c9f307276663ba2b
```

主要实际字段为：

| 字段 | 实际值 |
|---|---:|
| `r8_anchor_cases_replayed` | 37 |
| `r9_new_adversarial_cases` | 8 |
| `total_closed_sentence_cases` | 45 |
| `true_sentence_cases` | 27 |
| `false_sentence_cases` | 18 |
| `manual_anchor_agreement_checks` | 45 |
| `definite_dual_backend_agreement_checks` | 45 |
| `real_queries_per_backend` | 90 |
| `total_real_backend_queries` | 180 |
| `integer_domain_contrast_checks` | 2 |
| `invalid_inputs_rejected` | 11 |
| `real_backend_unknown_results` | 0 |
| `real_backend_error_results` | 0 |
| `max_output_formula_nodes` | 359 |
| `max_output_quantifiers` | 28 |
| `max_cvc5_binders` | 28 |
| `independent_backend_compilers` | `true` |
| `independent_r7_translator_implementations` | `false` |
| `new_mathematical_proof` | `false` |
| `all_inputs_guaranteed_to_terminate_in_practice` | `false` |
| `text_formula_parser_implemented` | `false` |
| `lean_formalization` | `false` |

摘要用于识别最终源码和输出，不构成外部签名、安全审计、求解器正确性证明或 Lean 证书。

### 8. 双后端示例查询结果

对 \(S=\{1,3\}\) 的 R7 示例，两个后端均返回：

```text
z3_decision = FALSE
cvc5_decision = FALSE
z3_truth = false
cvc5_truth = false
z3_negated_query = sat
cvc5_negated_query = sat
z3_direct_query = unsat
cvc5_direct_query = unsat
definite_backend_agreement = true
```

翻译仍含 175 个公式节点和 19 个量词，Z3 与 CVC5 均使用 19 个绑定变量。翻译输出摘要保持为
`5df13a278d1d3c47fed51c8f3379fa1e0f279b4f195610cb136554e7bea442e9`；Z3 表达式摘要保持为
`09e58bac1de31adb4f4cf0c7a0c4160901de44283c9478799b36e843c5198f2b`；独立 CVC5 表达式摘要为
`9697cb195098f418d6a874987cabcd543610df2d723e8c19e7621c04c192da01`。

R8 自测在第九轮后重新执行，仍返回 `PASS`，输出 SHA-256 仍为
`cac0759b892b35ced1a6465f2c3caa673f833a9273e6332d618867ff0681b409`。R7 与 R8 源码摘要亦保持原值，本轮没有回改旧程序来制造一致性。

### 9. 敌对复核与禁止推论

| 攻击或误读 | 本轮结论 |
|---|---|
| 双后端一致是否证明翻译定理 | 不证明；一般性仍来自 R2／R4 |
| 是否有两份独立的 R7 翻译器 | 没有；两个后端共用同一份 R7 输出 |
| 后端编译是否完全独立 | 编译器、变量和求解调用分开；源码、测试设计和人工审阅仍属本项目内部 |
| 是否只重跑容易成功的样例 | 不是；R8 的 37 句全部保留，另增 8 个对抗句 |
| 新增遮蔽样例是否只检查内层绑定 | 不是；还检查离开内层后外层变量在兄弟分支中的恢复 |
| 真实查询没有 `unknown` 是否说明永不出现 | 不说明；180 次有限观察不能推出任意输入结论 |
| 故障注入是否代表真实后端失败 | 不代表；它是独立故障分支测试 |
| 两个求解器是否由项目内部重新实现 | 不是；二者都是外部依赖 |
| 是否证明实际完备性、复杂度或最优性 | 没有 |
| 是否新增文本解析器或 Lean 形式化 | 没有 |
| 是否改变两项限定 L3 裁决 | 不改变；也没有升级 L3-A 整体或 B1 |

### 10. 跨轮次状态与当前交接

R8 解决的是“单个真实外部后端能否完成真值判定”；R9 解决的是“同一翻译经另一套后端编译和求解后是否仍符合人工锚点”。两者都是软件证据，不改变数学授级依据。

当前程序工件分工为：

| 工件 | 当前职责 |
|---|---|
| R3 基础验证器 | 窗口、层级、样例项和固定 XOR 的有限验证 |
| R6 嵌套项验证器 | 直接项值与 R4 扁平化关系的有限对照 |
| R7 一阶翻译器 | 一般基础／扩张 AST 到纯 Presburger AST 的确定性翻译 |
| R8 求解器判定器 | Z3 自然数守护编译、真值查询和失败状态保留 |
| R9 双后端交叉验证器 | 独立 CVC5 编译、Z3／CVC5 逐句对照和新增作用域对抗测试 |

加入本报告后，本目录共有十二份研究 Markdown 和五份程序源码。R5 是历史全链路审计入口，R8 是单后端真值判定入口，本文件是双后端交叉验证的最新入口。

后续可准确表述为“**一般 AST 翻译已实现，Z3 与 CVC5 支持的句子真值判定及有限双后端交叉验证已实现**”。不得省略有限性，不得声称 R7 已有双实现，也不得声称任意输入在实践中保证停机。

### 11. 第九轮最终登记

**新增交付：**一份独立 CVC5 编译与 Z3／CVC5 双后端交叉验证程序，以及本双语报告。

**实现裁决：**`R9_DUAL_BACKEND_CROSS_VALIDATION_PASS`。37 个 R8 锚点全部重放，8 个新增对抗句全部通过；45 句均符合人工预期并获双后端确定一致真值，180 次真实查询无 `unknown` 或错误；4 类 CVC5 故障路径、2 个整数域对照和 11 类非法输入检查通过；三次自测与三次示例查询分别逐字节一致。

**理论状态：**两项限定 L3 闭合裁决及其依据保持不变。本轮不是新的数学证明，不形成新学术成果归属。

**剩余边界：**没有独立 R7 翻译实现、文本解析器、内部 Presburger 算法、Lean 形式化、外部独立审稿，也没有实际完备性、复杂度或最优性结论。

**轮次裁决：**登记为 `R9_CROSS_VALIDATION_COMPLETE_STOP`。本轮完成独立后端交叉验证与最终复核目标，不自动开始第十轮。

# Round 9 Dual-Backend Cross-Validation

## English Version

- **Project**: Elementary Mathematics Completion Project / B1 Combinatorial Game Theory
- **Round**: R9
- **Date**: 2026-12-05
- **Object**: independent-backend cross-validation of the solver-backed decision chain for L3-A-S and L3-A-S-G
- **Nature of this round**: seek single-point failures in the backend, backend compiler, and query bookkeeping; no new mathematical theory
- **Implementation version**: `R9.0`
- **Implementation verdict**: `R9_DUAL_BACKEND_CROSS_VALIDATION_PASS`
- **Theoretical verdicts**: `L3_A_S_RESTRICTED_CLOSURE_PASS` and `L3_A_S_G_RESTRICTED_CLOSURE_PASS` remain unchanged
- **Backends actually tested**: Z3 `5.4.2` / `z3-solver 5.4.2.0`; CVC5 `1.4.2-modified` / `cvc5 1.4.2`
- **Round status**: `R9_CROSS_VALIDATION_COMPLETE_STOP`
- **Attribution**: independent backend integration, scope-focused adversarial tests, reproducibility maintenance, and finite error-seeking; non-original and not a new basis for conferring L3

### 1. Result of this round

Round 9 adds one program:

`验证·Verification/L3-A-S-G双后端交叉验证器·Dual-Backend Cross-Validator.txt`

For every input it executes two backend paths:
\[
(S,\varphi)\xrightarrow{\text{R7}}\psi
\quad\begin{cases}
\psi\xrightarrow{\text{R8 compiler}}[\psi]_{\mathrm{Z3}},\\
\psi\xrightarrow{\text{independent R9 compiler}}[\psi]_{\mathrm{CVC5}}.
\end{cases}
\]
Each backend receives both a negated decision query and a direct query. The program compares, sentence by sentence, the manually predetermined truth, Z3 truth, CVC5 truth, and four raw `sat/unsat` statuses.

All 37 R8 anchors were replayed without deleting, replacing, or weakening any case. Eight new scope and quantifier adversarial sentences bring the total to 45: 27 true and 18 false. Each backend executed 90 real queries, giving 180 in total. All 45 sentences matched their manual expectations, and both backends returned the same definite truth for every sentence. There were zero real `unknown` results and zero backend errors.

Three complete self-tests were byte-identical, as were three dual-backend example queries with `S={1,3}`.

### 2. Exact extent of the independence

Independence in this round belongs to **backend compilation and solving**, specifically:

- the CVC5 compiler recursively constructs terms and formulas directly from R7's pure AST and never reads a Z3 expression;
- CVC5 uses its own bound variables, variable environment, integer values, Boolean nodes, and quantifier nodes;
- the two backends are invoked through their respective Python APIs and solving procedures;
- R9 separately maps both kinds of raw response to truth rather than calling R8's verdict function;
- every sentence records two distinct backend-expression digests, two binder counts, and four raw query statuses.

The shared components remain the R7 translator, the same translated output, the same manual truth anchors, and the general R2/R4 mathematical proofs. Thus this round supplies **no second independent implementation of R7** and no external independent review. Although the compilers are separate implementations, both were written within this project and are not formal correctness certificates.

### 3. CVC5 encoding and runtime configuration

CVC5, like Z3, uses an integer sort, so natural-number semantics is still encoded by
\[
[\exists x\,\varphi]
=\exists z\,(z\ge0\land[\varphi]),
\qquad
[\forall x\,\varphi]
=\forall z\,(z\ge0\Rightarrow[\varphi]).
\]
R9 uses CVC5 `mkVar` for bound variables and `VARIABLE_LIST` together with `EXISTS/FORALL` for quantifiers. Every quantifier node receives a separate internal name `__r9_cvc5_nat_binder_i`, and the environment is copied by subtree.

The program sets logic `LIA` and uses `tlimit=20000` milliseconds per query. The runtime version is recorded exactly as `1.4.2-modified`, while the Python distribution version is `1.4.2`. The `modified` field is not concealed, and no inference is made about the nature of the modification. These version records are not latest-release claims.

The backend accepts only closed pure Presburger sentences without free variables. It checks that the number of bound variables equals the number of R7 output quantifiers and that all internal binder names are distinct. Timeout configuration is an experimental parameter, not a completeness or complexity proof.

### 4. Full case set and eight new adversarial sentences

By ruleset, the 45 sentences comprise 31 with \(S=\{1\}\), seven with \(S=\{2\}\), and seven with \(S=\{1,3\}\). Every R8 family and count is retained. The eight additions are:

| New case | Formula or attack | Manual expectation and reason |
|---|---|---|
| `R9_addition_commutative` | \(\forall x\forall y\,(x+y=y+x)\) | True; commutativity of natural addition |
| `R9_addition_total` | \(\forall x\forall y\exists z\,(z=x+y)\) | True; take \(z=x+y\) |
| `R9_additive_zero_exists` | \(\exists x\forall y\,(x+y=y)\) | True; take \(x=0\) |
| `R9_no_universal_natural_additive_inverse` | \(\forall x\exists y\,(x+y=0)\) | False; no natural \(y\) works when \(x=1\) |
| `R9_strict_order_asymmetric` | \(\forall x\forall y\,(x<y\Rightarrow\neg(y<x))\) | True; asymmetry of strict order |
| `R9_shadowing_restores_outer_variable` | \(\forall x((\exists x\,(x=1))\land(\exists y\,(y=x)))\) | True; the first existential is always true, while the second \(x\) must refer again to the outer variable, taking \(y=x\) |
| `R9_inner_shadowing_can_falsify` | \(\exists x(x=0\land\forall x\,(x=1))\) | False; the inner universal is itself false and must not be conflated with the outer \(x=0\) |
| `R9_quantifier_duality` | \((\exists x\,A_{S,0}(x))\iff\neg\forall x\neg A_{S,0}(x)\) | True; classical quantifier duality, independently of the particular stratum table |

The sixth sentence specifically attacks environment restoration. If compiling the inner \(\exists x\) incorrectly left its environment in place for a sibling branch, the \(x\) in the second conjunct would wrongly refer to an inner variable whose scope had ended. The eighth forces R7 to translate two stratum atoms separately, after which both backends process biconditional, existential, universal, and negation nodes.

Every expectation was fixed in advance from the manual reasons above; labels were not backfilled after observing solver answers.

### 5. Real query results and agreement criteria

For every closed sentence \(\psi\), both backends query \(\neg[\psi]\) and \([\psi]\). The expected relation is:

| Manual truth | Negated query | Direct query | Decision from negation |
|---|---|---|---|
| True | `unsat` | `sat` | `TRUE` |
| False | `sat` | `unsat` | `FALSE` |

Actual results are:

- 45 manual-anchor/Z3 agreement checks passed;
- 45 manual-anchor/CVC5 agreement checks passed;
- 45 definite Z3/CVC5 truth-agreement checks passed;
- for every sentence, each backend's binder count equals the translated-output quantifier count;
- each backend completed 90 queries, giving 180 in total;
- among those 180 real queries, `unknown=0` and error status \(=0\).

Direct and negated queries share the compiled expression within each backend and check truth bookkeeping. Cross-backend comparison uses two compilers and two solving implementations. Neither mechanism upgrades finite samples into a general proof for all legal inputs.

### 6. Failure paths, invalid inputs, and integer-domain contrasts

CVC5 fault injection covers four paths:

1. simulated `unknown` result: return `UNKNOWN` with truth `null`;
2. simulated unrecognisable `bogus` result: normalise to an error and return `BACKEND_ERROR` with truth `null`;
3. simulated solver exception: return `BACKEND_ERROR` with truth `null`;
4. simulated malformed `None` response: contain the exception and return `BACKEND_ERROR` with truth `null`.

These faults test control flow only. They are not included among the 180 real queries and do not mean that real CVC5 failed on these samples.

The eleven rejected invalid-input classes are free variables at the CVC5 entry, residual \(g_S\), residual \(A_{S,k}\), a negative constant, an unknown formula node, an unknown term node, zero timeout, Boolean timeout, and, through the full cross-validation pipeline, free variables, an empty ruleset, and an out-of-range stratum index.

Two CVC5 integer-domain contrasts again confirm that \(\exists x(x+1=0)\) and \(\forall x\exists y(y<x)\) are satisfiable over unguarded integers, while both corresponding natural-number source sentences are judged false by both backends in the full pipeline.

### 7. Reproducible execution and final digests

Environment: Python 3.12, unchanged sibling R7/R8 sources, `z3-solver 5.4.2.0`, and `cvc5 1.4.2`. The fixed distributions can be installed with:

```bash
python3 -m pip install z3-solver==5.4.2.0 cvc5==1.4.2
```

From the `L3逻辑闭合·Logical Closure` directory, run:

```bash
python3 "验证·Verification/L3-A-S-G双后端交叉验证器·Dual-Backend Cross-Validator.txt" --self-test
python3 "验证·Verification/L3-A-S-G双后端交叉验证器·Dual-Backend Cross-Validator.txt" --ruleset 1,3
```

The final source contains 24,518 bytes and 616 lines. Its SHA-256 is:

```text
56803b4665de9f68db7e2e87c624cf221bc10d1e4207d84414ff7a0befaa7a92
```

All three complete self-tests returned `PASS`. The SHA-256 of each self-test JSON was:

```text
558b948316bec15ed39358e22cfc066021e1d0c3bb655bbe1f0428003bdd5bfe
```

The SHA-256 of each of the three complete dual-backend example-query JSON outputs was:

```text
bacc41d0e49d80996bab3ccc57ff46829a01a9da5830c384c9f307276663ba2b
```

Principal actual fields are:

| Field | Actual value |
|---|---:|
| `r8_anchor_cases_replayed` | 37 |
| `r9_new_adversarial_cases` | 8 |
| `total_closed_sentence_cases` | 45 |
| `true_sentence_cases` | 27 |
| `false_sentence_cases` | 18 |
| `manual_anchor_agreement_checks` | 45 |
| `definite_dual_backend_agreement_checks` | 45 |
| `real_queries_per_backend` | 90 |
| `total_real_backend_queries` | 180 |
| `integer_domain_contrast_checks` | 2 |
| `invalid_inputs_rejected` | 11 |
| `real_backend_unknown_results` | 0 |
| `real_backend_error_results` | 0 |
| `max_output_formula_nodes` | 359 |
| `max_output_quantifiers` | 28 |
| `max_cvc5_binders` | 28 |
| `independent_backend_compilers` | `true` |
| `independent_r7_translator_implementations` | `false` |
| `new_mathematical_proof` | `false` |
| `all_inputs_guaranteed_to_terminate_in_practice` | `false` |
| `text_formula_parser_implemented` | `false` |
| `lean_formalization` | `false` |

The digests identify the final source and outputs. They are not an external signature, security audit, solver-correctness proof, or Lean certificate.

### 8. Result of the dual-backend example query

For the R7 example with \(S=\{1,3\}\), both backends return:

```text
z3_decision = FALSE
cvc5_decision = FALSE
z3_truth = false
cvc5_truth = false
z3_negated_query = sat
cvc5_negated_query = sat
z3_direct_query = unsat
cvc5_direct_query = unsat
definite_backend_agreement = true
```

The translation still contains 175 formula nodes and 19 quantifiers, and both Z3 and CVC5 use 19 binders. The translated-output digest remains
`5df13a278d1d3c47fed51c8f3379fa1e0f279b4f195610cb136554e7bea442e9`; the Z3 expression digest remains
`09e58bac1de31adb4f4cf0c7a0c4160901de44283c9478799b36e843c5198f2b`; and the independent CVC5 expression digest is
`9697cb195098f418d6a874987cabcd543610df2d723e8c19e7621c04c192da01`.

The R8 self-test was rerun after Round 9 and still returned `PASS`, with output SHA-256
`cac0759b892b35ced1a6465f2c3caa673f833a9273e6332d618867ff0681b409`. The R7 and R8 source digests likewise remain unchanged; no old program was retroactively edited to manufacture agreement.

### 9. Adversarial review and prohibited conclusions

| Attack or misreading | Conclusion for this round |
|---|---|
| Does dual-backend agreement prove the translation theorem? | No. Generality still comes from R2/R4 |
| Are there two independent R7 translator implementations? | No. Both backends consume the same R7 output |
| Is backend compilation completely independent? | Compilers, variables, and solver calls are separate; source authorship, test design, and manual review remain internal to this project |
| Were only easy successful cases replayed? | No. All 37 R8 sentences remain, with eight additional adversarial sentences |
| Do the new shadowing cases check only inner binding? | No. They also check restoration of the outer variable in a sibling branch after leaving the inner scope |
| Does no observed real `unknown` imply it can never occur? | No. A finite set of 180 observations yields no arbitrary-input conclusion |
| Does fault injection represent real backend failure? | No. It is a separate fault-branch test |
| Were either solver reimplemented internally by the project? | No. Both are external dependencies |
| Are practical completeness, complexity, or optimality proved? | No |
| Are a textual parser or Lean formalization added? | No |
| Does this change either restricted L3 verdict? | No. It upgrades neither L3-A as a whole nor B1 |

### 10. Cross-round state and current handoff

R8 addressed whether one real external backend could complete truth decision. R9 addresses whether the same translation still agrees with manual anchors after independent backend compilation and solving. Both supply software evidence and leave the mathematical grounds unchanged.

The current program-artifact division is:

| Artifact | Current role |
|---|---|
| R3 base verifier | Finite verification of windows, strata, sample terms, and fixed XOR |
| R6 nested-term verifier | Finite comparison of direct term values with R4 flattening relations |
| R7 first-order translator | Deterministic translation of general base/expanded ASTs into pure Presburger ASTs |
| R8 solver-backed decider | Guarded Z3 natural-number compilation, truth queries, and preservation of failure states |
| R9 dual-backend cross-validator | Independent CVC5 compilation, sentence-by-sentence Z3/CVC5 comparison, and new scope-focused adversarial tests |

Including this report, the directory contains twelve research Markdown documents and five program source files. R5 is the historical end-to-end audit entry point, R8 the single-backend truth-decision entry point, and this file the current dual-backend cross-validation entry point.

The accurate later description is: **general AST translation is implemented, as are Z3- and CVC5-supported sentence-truth decision and finite dual-backend cross-validation**. The finite qualification must not be dropped, no dual implementation of R7 may be claimed, and guaranteed practical termination on arbitrary inputs remains unclaimed.

### 11. Final Round 9 registration

**New deliverables:** one independent CVC5 compiler and Z3/CVC5 dual-backend cross-validation program, together with this bilingual report.

**Implementation verdict:** `R9_DUAL_BACKEND_CROSS_VALIDATION_PASS`. All 37 R8 anchors were replayed and all eight new adversarial sentences passed. All 45 sentences matched their manual expectations and received the same definite truth from both backends; 180 real queries produced no `unknown` or error. Four CVC5 failure paths, two integer-domain contrasts, and eleven invalid-input checks passed. Three self-tests and three example queries were respectively byte-identical.

**Theoretical state:** both restricted L3 closure verdicts and their grounds remain unchanged. This round is not a new mathematical proof and receives no new academic-result attribution.

**Remaining boundaries:** no independent R7 translation implementation, textual parser, internal Presburger algorithm, Lean formalization, or external independent review is supplied; there is no practical-completeness, complexity, or optimality conclusion.

**Round decision:** registered as `R9_CROSS_VALIDATION_COMPLETE_STOP`. The independent-backend cross-validation and final-review target is complete, and Round 10 does not start automatically.
