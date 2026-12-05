# 第八轮求解器接入与真值判定

## 中文版

- **项目**：初等数学补完计划／B1 组合对策论
- **轮次**：R8
- **日期**：2026-12-05
- **对象**：L3-A-S 与 L3-A-S-G 一般一阶句子的求解器支持真值判定
- **本轮性质**：把 R7 的纯 Presburger AST 接入真实外部后端；不引入新数学理论
- **实现版本**：`R8.0`
- **实现裁决**：`R8_SOLVER_BACKED_DECISION_PASS`
- **理论裁决**：`L3_A_S_RESTRICTED_CLOSURE_PASS` 与 `L3_A_S_G_RESTRICTED_CLOSURE_PASS` 均保持不变
- **实测后端**：Z3 `5.4.2`；Python 发行包 `z3-solver 5.4.2.0`
- **轮次状态**：`R8_SOLVER_INTEGRATION_COMPLETE_STOP`
- **成果归属**：软件接入、语义编码、可复现性维护和有限排错；非原创，不是新的 L3 授级依据

### 1. 本轮结果

第八轮新增一份程序：

`验证·Verification/L3-A-S-G求解器判定器·Solver-Backed Decider.txt`

它不改写 R7 源码，而是实际执行以下链路：
\[
(S,\varphi)
\xrightarrow{\text{R7 项扁平化与层级消去}}
\psi
\xrightarrow{\text{自然数到整数的守护编码}}
[\psi]
\xrightarrow{\text{后端查询 }\neg[\psi]}
\text{TRUE／FALSE／UNKNOWN／BACKEND_ERROR}.
\]

前两类结果分别携带布尔真值 `true` 与 `false`；后两类结果保持 `sentence_truth_decided=false`，不给出猜测。至此，**一般 AST 翻译和求解器支持的句子真值判定均已实际实现**。

本轮共测试 37 个预先独立确定真值的闭句，其中 21 个为真、16 个为假。每个句子均执行一次否定式判定查询和一次直接查询，共 74 次真实后端查询；全部返回预期的确定状态，没有真实 `unknown` 或后端错误。另有 4 类故障注入、2 个整数域对照和 10 类非法输入拒绝，全部通过。

三次完整自测的标准输出逐字节一致，三次 `S={1,3}` 示例查询的标准输出也逐字节一致。

### 2. 后端选择、依赖与能力边界

本轮开始时，本地没有可调用的 Z3、CVC5、CVC4 或 Yices 命令，也没有相应 Python 模块。随后实际安装并调用 `z3-solver 5.4.2.0`，运行时报告 Z3 版本 `5.4.2`。这里的版本号只记录本次实测环境，不声称它是最新版本。

程序使用 `z3.Solver()`，每次查询设置 `20,000` 毫秒超时。该数值是可复现实验配置，不是复杂度上界，不证明所有输入都能在此时间内完成，也不证明换一个后端会具有相同行为。

本轮的能力必须精确表述为：

- 已实现：R7 源码加载、纯 AST 校验、词法作用域编译、自然数守护、真实后端调用、确定真值返回和失败状态保留；
- 未实现：项目内部的 Presburger 判定算法、文本公式解析器、Lean 形式化、外部独立审稿；
- 未证明：后端对任意合法输入在任意资源下保证停机，或本软件具有某种最优复杂度。

因此，`solver_backed_sentence_truth_decision_implemented=true` 与 `internal_presburger_algorithm_implemented=false` 必须同时引用。

### 3. 自然数语义与词法作用域

R7 输出只含自然数常数、变量、加法、相等、小于、布尔联结词和自然数量词。Z3 后端变量遍历整数，所以适配器使用
\[
[\exists x\,\varphi]
=\exists z\,(z\ge0\land[\varphi]),
\]
\[
[\forall x\,\varphi]
=\forall z\,(z\ge0\Rightarrow[\varphi]).
\]
常数 \(\bar n\) 编译为整数值 \(n\)，加法保持为整数加法。非负守护不是可有可无的化简，而是从 \(\mathbb N\) 到 \(\mathbb Z\) 的语义组成部分。

每个量词语法节点都获得不同的内部名字 `__r8_nat_binder_i`。编译环境按子树复制，内层同名变量只遮蔽当前子树，不影响外层变量或兄弟分支。测试包含嵌套同名量词、兄弟分支复用同一名字，以及 R7 的显式新鲜变量碰撞样例。

后端入口只接受闭句。它先检查输出不含 \(g_S\) 或 \(A_{S,k}\)，再拒绝任何自由变量；不允许把含自由变量的公式默认解释成全称闭包或存在闭包。

### 4. 真值与可满足性的对应关系

设源句为 \(\varphi\)，R7 输出为 \(\psi\)，后端编码为 \([\psi]\)。R2／R4 的一般证明给出
\[
\mathfrak M_S\models\varphi
\iff
\mathfrak P\models\psi
\iff
(\mathbb Z,0,1,+,<)\models[\psi],
\]
最后一步使用第 3 节的守护编码。

判定器实际查询 \(\neg[\psi]\)，状态映射为：

| 否定式查询结果 | 数学含义 | 程序裁决 |
|---|---|---|
| `unsat` | 没有自然数模型满足 \(\neg\psi\)，故闭句 \(\psi\) 为真 | `TRUE`，`sentence_truth=true` |
| `sat` | 存在反模型满足 \(\neg\psi\)，故闭句 \(\psi\) 为假 | `FALSE`，`sentence_truth=false` |
| `unknown` | 后端未给出确定答案 | `UNKNOWN`，真值为 `null` |
| 异常或其他状态 | 后端故障或响应不可识别 | `BACKEND_ERROR`，真值为 `null` |

特别地，不能把这里的 `sat` 读成源句为真，因为被检查的是源句翻译的**否定**。本轮对每句再直接查询 \([\psi]\)：真句应返回 `sat`，假句应返回 `unsat`。37 句均符合这一反向关系。

正反查询共用同一编译结果和同一后端，只用于核对查询约定与结果记录；它们不是第二套独立数学语义实现，也不使有限测试升级为一般证明。

### 5. 真实判定套件与人工真值锚点

37 个闭句的构成为：

| 类别 | 数量 | 覆盖内容 |
|---|---:|---|
| `pure` | 2 | 基本真原子与假原子 |
| `quantifier` | 7 | 全称／存在、奇偶分解、反例、无最大自然数 |
| `natural_domain` | 4 | 零没有自然数前驱、零处无前驱、非空域、\(x<1\iff x=0\) |
| `binding` | 5 | 嵌套遮蔽、兄弟分支重名、三个 R7 碰撞样例 |
| `game` | 7 | 层级穷尽、周期与反周期 |
| `nested` | 7 | Grundy 函数幂等、二重与三重嵌套 |
| `empty_stratum` | 2 | 空层级的否定存在句与嵌套空层级 |
| `R7_demo` | 3 | 三个规则集上的 R7 全称—存在示例 |
| **合计** | **37** | **21 真、16 假** |

按规则集计，\(S=\{1\}\) 有 23 句，\(S=\{2\}\) 有 7 句，\(S=\{1,3\}\) 有 7 句。

关键预期真值并非由适配器自身生成，而是由以下独立事实预先固定：

1. 对 \(S=\{1\}\)，Grundy 序列为 \(0,1,0,1,\ldots\)，所以周期 2 为真、周期 1 为假，且 \(g(g(x))=g(x)\)。
2. 对 \(S=\{2\}\)，序列以 \(0,0,1,1\) 为周期，所以周期 4 为真、周期 2 为假；又因 \(g(0)=g(1)=0\)，有 \(g(g(x))=0\)，而 \(x=2\) 反驳 \(g(g(x))=g(x)\)。
3. 对 \(S=\{1,3\}\)，序列为 \(0,1,0,1,\ldots\)，\(A_{S,2}\) 为空，且 \(g\) 在值集 \(\{0,1\}\) 上幂等。
4. 对上述三个规则集，均有 \(g^3(x)=g^2(x)\)：前两者中 \(g\) 幂等；\(S=\{2\}\) 时二重和三重值均为 0。
5. R7 示例
   \[
   \forall q\,\exists x\left(A_{S,1}(g_S(x)+q)\land g_S(g_S(x)+1)=q\right)
   \]
   对三个规则集均为假：取 \(q=m+1\)，由 Grundy 值上界 \(g_S(t)\le m\)，第二个等式不可能成立。
6. R7 碰撞样例要求存在 \(z\) 同时满足 \(z=0\) 与 \(A_{S,1}(g_S(z))\)；但 \(z=0\) 时 \(g_S(g_S(0))=g_S(0)=0\)，故三个规则集上均为假。

两个整数域对照进一步检查自然数守护的必要性：\(\exists x(x+1=0)\) 在整数中可满足、在自然数中不可满足；\(\forall x\exists y(y<x)\) 在整数中可满足、在自然数中因 \(x=0\) 而不可满足。适配器对对应自然数源句均返回 `FALSE`。

### 6. 故障路径与非法输入

故障注入与真实数学判定分开统计。四个独立故障分支为：

1. 后端返回 `unknown`：程序返回 `UNKNOWN`；
2. 后端返回 `error`：程序返回 `BACKEND_ERROR`；
3. 后端返回无法识别的状态：程序返回 `BACKEND_ERROR`；
4. 后端抛出异常：程序返回 `BACKEND_ERROR`。

四种情况下 `sentence_truth` 均为 `null`，没有使用 `bool("unknown")`、有限枚举、默认布尔值或猜测补齐答案。故障注入只验证接口控制流，不被计作任何数学句子的真值证据。

十类非法输入拒绝覆盖：自由变量输入、纯后端中残留 \(g_S\)、残留 \(A_{S,k}\)、负自然常数、未知公式节点、未知项节点、零超时、布尔超时、空规则集和越界层级索引。

### 7. 可复现运行方式与最终摘要

环境：Python 3.12、同目录未修改的 R7 源码、`z3-solver 5.4.2.0`。安装固定发行版的命令为：

```bash
python3 -m pip install z3-solver==5.4.2.0
```

在 `L3逻辑闭合·Logical Closure` 目录运行：

```bash
python3 "验证·Verification/L3-A-S-G求解器判定器·Solver-Backed Decider.txt" --self-test
python3 "验证·Verification/L3-A-S-G求解器判定器·Solver-Backed Decider.txt" --ruleset 1,3
```

最终源码共 25,476 字节、620 行，SHA-256 为：

```text
a7994412901d06021e83a0a8c8e3b88eaac3bed0292c04a6bc93fd25b121b432
```

三次完整自测均返回 `PASS`，自测 JSON 的 SHA-256 均为：

```text
cac0759b892b35ced1a6465f2c3caa673f833a9273e6332d618867ff0681b409
```

三次示例查询的完整 JSON 的 SHA-256 均为：

```text
32e40294014204ef9b1ea91022c640ae6bbe05104bbc29e30e85c573c275500e
```

自测实际字段为：

| 字段 | 实际值 |
|---|---:|
| `end_to_end_sentence_cases` | 37 |
| `true_sentence_cases` | 21 |
| `false_sentence_cases` | 16 |
| `negated_real_backend_queries` | 37 |
| `direct_real_backend_crosschecks` | 37 |
| `natural_number_integer_domain_contrast_checks` | 2 |
| `backend_failure_path_checks` | 4 |
| `invalid_inputs_rejected` | 10 |
| `real_backend_unknown_results` | 0 |
| `real_backend_error_results` | 0 |
| `max_output_formula_nodes` | 359 |
| `max_output_quantifiers` | 28 |
| `max_backend_binders` | 28 |
| `external_presburger_backend_integrated` | `true` |
| `solver_backed_sentence_truth_decision_implemented` | `true` |
| `internal_presburger_algorithm_implemented` | `false` |
| `all_inputs_guaranteed_to_terminate_in_practice` | `false` |
| `text_formula_parser_implemented` | `false` |
| `lean_formalization` | `false` |

摘要只用于识别本次源码和输出，不构成外部签名、安全审计、求解器正确性证明或形式化证书。

### 8. 示例查询的真实结果

对 \(S=\{1,3\}\)，R7 示例的窗口证书为
\[
m=2,\quad M=3,\quad B=27,\quad a=2,\quad b=4,\quad N=0,\quad p=2.
\]
R7 输出含 175 个公式节点和 19 个量词；后端也使用 19 个互不相同的绑定变量。

本次真实判定结果为：

```text
status = FALSE
sentence_truth_decided = true
sentence_truth = false
backend_query_status = sat
```

这与第 5 节的人工反证 \(q=m+1=3\) 一致。翻译输出的 SHA-256 仍为
`5df13a278d1d3c47fed51c8f3379fa1e0f279b4f195610cb136554e7bea442e9`，与 R7 登记完全相同；后端表达式另有独立摘要 `09e58bac1de31adb4f4cf0c7a0c4160901de44283c9478799b36e843c5198f2b`。

R7 自测在本轮接入后重新执行，仍返回 `PASS`，其输出 SHA-256 仍为
`cc33664c964b4b8c7b8ae0b7ca3811ce774f144b6743337e06076cbe5c5f6cfb`。因此，本轮没有通过修改旧翻译器来迎合新测试结果。

### 9. 敌对复核与禁止推论

| 攻击或误读 | 本轮结论 |
|---|---|
| 是否自行实现了 Presburger 判定算法 | 没有；接入的是外部 Z3 后端 |
| 是否可以返回任意一阶句子的真值 | 对合法 AST 可执行完整链路；只有后端 `sat/unsat` 时才返回确定真值 |
| 是否证明所有实际输入保证停机 | 没有；超时、`unknown` 和异常均保留 |
| 自然数变量是否可直接当整数变量 | 不可以；存在与全称量词分别使用非负合取和非负蕴含 |
| 否定式查询的 `sat` 是否表示源句为真 | 不是；它表示翻译后的源句为假 |
| 同名量词是否会因后端名字碰撞而串扰 | 每个量词节点使用独立内部变量，并有遮蔽与重名回归 |
| 74 次真实查询是否证明一般翻译定理 | 不证明；一般性仍来自 R2／R4，测试只用于排错 |
| 正反查询是否构成独立双实现 | 不构成；二者共用同一编译结果与后端 |
| 故障注入是否说明真实后端失败 | 不说明；真实 74 次查询中失败数为 0，故障分支是单独单元测试 |
| 是否新增文本公式解析器 | 没有；用户仍须构造 AST |
| 是否形成 Lean 证明或外部审稿 | 没有 |
| 是否改变 L3-A、B1 或两项限定闭合 | 不改变；本轮是软件证据，不是新的数学授级 |

### 10. 跨轮次状态与当前交接

R7 文档中的“Presburger 求解及真值判定未实现”是第七轮时的历史状态；R8 现已实现**外部求解器支持的**真值判定。R7 正文不回改，以免把历史审计写成事后预知。

当前程序工件分工为：

| 工件 | 当前职责 |
|---|---|
| R3 基础验证器 | 窗口、层级、样例项和固定 XOR 的有限验证 |
| R6 嵌套项验证器 | 直接项值与 R4 扁平化关系的有限对照 |
| R7 一阶翻译器 | 一般基础／扩张 AST 到纯 Presburger AST 的确定性翻译 |
| R8 求解器判定器 | 自然数守护编译、真实后端真值查询和失败状态保留 |

加入本报告后，本目录共有十一份研究 Markdown 和四份验证／翻译／判定源码。R5 仍是历史全链路审计入口，R7 是一般翻译实现入口，本文件是求解器接入与真值判定的最新入口。

后续描述软件能力时，应写“**一般 AST 翻译与外部求解器支持的句子真值判定已实现**”；不得省略“外部求解器支持”，也不得扩张成“内部完整实现、任意输入实践保证停机”。

### 11. 第八轮最终登记

**新增交付：**一份 R7—Z3 端到端判定适配器及本双语报告。

**实现裁决：**`R8_SOLVER_BACKED_DECISION_PASS`。37 个独立预定真值闭句全部判定正确，74 次真实后端查询全部确定，2 个整数域对照、4 类故障路径和 10 类非法输入检查通过；三次自测与三次示例查询分别逐字节一致。

**理论状态：**两项限定 L3 闭合裁决及其依据保持不变。本轮不升级 L3-A 整体或 B1，不宣称新的学术成果。

**剩余边界：**没有文本解析器、内部 Presburger 算法、Lean 形式化、外部独立审稿，也没有实际完备性、复杂度或最优性结论。

**轮次裁决：**登记为 `R8_SOLVER_INTEGRATION_COMPLETE_STOP`。本轮完成既定求解器接入目标，不自动开始第九轮。

# Round 8 Solver Integration and Truth Decision

## English Version

- **Project**: Elementary Mathematics Completion Project / B1 Combinatorial Game Theory
- **Round**: R8
- **Date**: 2026-12-05
- **Object**: solver-backed truth decision for general first-order sentences in L3-A-S and L3-A-S-G
- **Nature of this round**: connect R7's pure Presburger ASTs to a real external backend; no new mathematical theory
- **Implementation version**: `R8.0`
- **Implementation verdict**: `R8_SOLVER_BACKED_DECISION_PASS`
- **Theoretical verdicts**: `L3_A_S_RESTRICTED_CLOSURE_PASS` and `L3_A_S_G_RESTRICTED_CLOSURE_PASS` remain unchanged
- **Backend actually tested**: Z3 `5.4.2`; Python distribution `z3-solver 5.4.2.0`
- **Round status**: `R8_SOLVER_INTEGRATION_COMPLETE_STOP`
- **Attribution**: software integration, semantic encoding, reproducibility maintenance, and finite error-seeking; non-original and not a new basis for conferring L3

### 1. Result of this round

Round 8 adds one program:

`验证·Verification/L3-A-S-G求解器判定器·Solver-Backed Decider.txt`

Without rewriting the R7 source, it executes the pipeline
\[
(S,\varphi)
\xrightarrow{\text{R7 term flattening and stratum elimination}}
\psi
\xrightarrow{\text{guarded natural-to-integer encoding}}
[\psi]
\xrightarrow{\text{backend query on }\neg[\psi]}
\text{TRUE／FALSE／UNKNOWN／BACKEND_ERROR}.
\]

The first two outcomes carry Boolean truth values `true` and `false`, respectively. The last two retain `sentence_truth_decided=false` and supply no guess. Thus **both general AST translation and solver-backed sentence-truth decision are now actually implemented**.

The round tested 37 closed sentences whose truth values had been independently fixed in advance: 21 true and 16 false. Every sentence received one negated decision query and one direct query, giving 74 real backend queries. All returned the expected definite status; no real `unknown` or backend error occurred. Four fault-injection paths, two integer-domain contrasts, and ten classes of invalid-input rejection also passed.

Three complete self-tests produced byte-identical standard output, as did three example queries with `S={1,3}`.

### 2. Backend choice, dependency, and capability boundary

At the start of this round, no callable Z3, CVC5, CVC4, or Yices command and no corresponding Python module was present locally. The distribution `z3-solver 5.4.2.0` was then actually installed and called; the runtime reported Z3 version `5.4.2`. These version strings document this experimental environment only and are not a claim that this is the latest release.

The program uses `z3.Solver()` with a `20,000` millisecond timeout per query. This is a reproducible test configuration, not a complexity bound. It proves neither that every input finishes within that time nor that another backend would behave identically.

Capabilities must be stated precisely:

- implemented: loading the R7 source, pure-AST validation, lexically scoped compilation, natural-number guards, real backend calls, definite truth return, and preservation of failure states;
- not implemented: a project-internal Presburger decision algorithm, a textual formula parser, Lean formalization, or external independent review;
- not proved: guaranteed termination of the backend on every legal input under arbitrary resources, or any optimal-complexity property of this software.

Consequently, `solver_backed_sentence_truth_decision_implemented=true` and `internal_presburger_algorithm_implemented=false` must always be reported together.

### 3. Natural-number semantics and lexical scope

R7 output contains only natural constants, variables, addition, equality, strict order, Boolean connectives, and natural-number quantifiers. Since Z3 backend variables range over integers, the adapter uses
\[
[\exists x\,\varphi]
=\exists z\,(z\ge0\land[\varphi]),
\]
\[
[\forall x\,\varphi]
=\forall z\,(z\ge0\Rightarrow[\varphi]).
\]
A constant \(\bar n\) compiles to integer value \(n\), and addition remains integer addition. Nonnegativity guards are not optional simplifications; they are part of the semantics of moving from \(\mathbb N\) to \(\mathbb Z\).

Every quantifier syntax node receives a distinct internal name `__r8_nat_binder_i`. The compilation environment is copied by subtree, so an inner variable with the same source name shadows only its own subtree and affects neither an outer occurrence nor a sibling branch. Tests cover nested shadowing, sibling reuse of a name, and R7's explicit fresh-name collision example.

The backend entry accepts closed sentences only. It first verifies that the output contains neither \(g_S\) nor \(A_{S,k}\), and then rejects every free variable. A formula with free variables is not silently interpreted as its universal or existential closure.

### 4. Correspondence between truth and satisfiability

Let \(\varphi\) be the source sentence, \(\psi\) its R7 output, and \([\psi]\) the backend encoding. The general R2/R4 proofs give
\[
\mathfrak M_S\models\varphi
\iff
\mathfrak P\models\psi
\iff
(\mathbb Z,0,1,+,<)\models[\psi],
\]
where the final step uses the guarded encoding from Section 3.

The decider actually queries \(\neg[\psi]\), with the following status map:

| Negated-query result | Mathematical meaning | Program decision |
|---|---|---|
| `unsat` | No natural-number model satisfies \(\neg\psi\), so the closed sentence \(\psi\) is true | `TRUE`, `sentence_truth=true` |
| `sat` | A countermodel satisfies \(\neg\psi\), so the closed sentence \(\psi\) is false | `FALSE`, `sentence_truth=false` |
| `unknown` | The backend supplied no definite answer | `UNKNOWN`, truth is `null` |
| Exception or any other state | Backend failure or unrecognisable response | `BACKEND_ERROR`, truth is `null` |

In particular, `sat` here must not be read as truth of the source sentence, because the object checked is the **negation** of its translation. The round also directly queries \([\psi]\) for every sentence: a true sentence should return `sat`, and a false one `unsat`. All 37 sentences satisfy this inverse relation.

The positive and negative queries share the same compilation and backend. They check the query convention and result bookkeeping only; they are not a second independent implementation of mathematical semantics and do not turn finite tests into a general proof.

### 5. Real decision suite and manual truth anchors

The 37 closed sentences comprise:

| Family | Count | Coverage |
|---|---:|---|
| `pure` | 2 | Basic true and false atoms |
| `quantifier` | 7 | Universal/existential structure, parity decomposition, counterexamples, and absence of a largest natural |
| `natural_domain` | 4 | No natural predecessor of zero, no predecessor at zero, nonempty domain, and \(x<1\iff x=0\) |
| `binding` | 5 | Nested shadowing, sibling name reuse, and three R7 collision examples |
| `game` | 7 | Exhaustive strata, periods, and period counterexamples |
| `nested` | 7 | Grundy-function idempotence, double nesting, and triple nesting |
| `empty_stratum` | 2 | Negated existence over an empty stratum and a nested empty-stratum example |
| `R7_demo` | 3 | R7's universal-existential example under three rulesets |
| **Total** | **37** | **21 true and 16 false** |

By ruleset, 23 sentences use \(S=\{1\}\), seven use \(S=\{2\}\), and seven use \(S=\{1,3\}\).

Expected truth values were not generated by the adapter itself; they were fixed independently in advance from the following facts:

1. For \(S=\{1\}\), the Grundy sequence is \(0,1,0,1,\ldots\). Period two is therefore true, period one false, and \(g(g(x))=g(x)\).
2. For \(S=\{2\}\), the sequence has period \(0,0,1,1\). Period four is true and period two false. Since \(g(0)=g(1)=0\), one has \(g(g(x))=0\), while \(x=2\) refutes \(g(g(x))=g(x)\).
3. For \(S=\{1,3\}\), the sequence is \(0,1,0,1,\ldots\), \(A_{S,2}\) is empty, and \(g\) is idempotent on its value set \(\{0,1\}\).
4. For all three rulesets, \(g^3(x)=g^2(x)\): \(g\) is idempotent in the first and third cases, while both iterates are zero for \(S=\{2\}\).
5. The R7 example
   \[
   \forall q\,\exists x\left(A_{S,1}(g_S(x)+q)\land g_S(g_S(x)+1)=q\right)
   \]
   is false under all three rulesets: take \(q=m+1\). The bound \(g_S(t)\le m\) makes the second equation impossible.
6. R7's collision example asks for some \(z\) satisfying both \(z=0\) and \(A_{S,1}(g_S(z))\). But \(z=0\) gives \(g_S(g_S(0))=g_S(0)=0\), so it is false under all three rulesets.

Two integer-domain contrasts further demonstrate why the natural-number guards are necessary: \(\exists x(x+1=0)\) is satisfiable over the integers but not over the naturals; \(\forall x\exists y(y<x)\) is satisfiable over the integers but fails over the naturals at \(x=0\). The adapter returns `FALSE` for both corresponding natural-number source sentences.

### 6. Failure paths and invalid inputs

Fault injection is counted separately from real mathematical decisions. Four independent failure branches are tested:

1. backend returns `unknown`: the program returns `UNKNOWN`;
2. backend returns `error`: the program returns `BACKEND_ERROR`;
3. backend returns an unrecognisable status: the program returns `BACKEND_ERROR`;
4. backend raises an exception: the program returns `BACKEND_ERROR`.

In all four cases, `sentence_truth` is `null`. There is no `bool("unknown")`, finite enumeration, default Boolean, or guessed answer. Fault injection checks interface control flow only and is not counted as truth evidence for any mathematical sentence.

The ten rejected invalid-input classes cover a free-variable input, residual \(g_S\) at the pure backend, residual \(A_{S,k}\), a negative natural constant, an unknown formula node, an unknown term node, zero timeout, Boolean timeout, an empty ruleset, and an out-of-range stratum index.

### 7. Reproducible execution and final digests

Environment: Python 3.12, the unchanged sibling R7 source, and `z3-solver 5.4.2.0`. The fixed distribution can be installed with:

```bash
python3 -m pip install z3-solver==5.4.2.0
```

From the `L3逻辑闭合·Logical Closure` directory, run:

```bash
python3 "验证·Verification/L3-A-S-G求解器判定器·Solver-Backed Decider.txt" --self-test
python3 "验证·Verification/L3-A-S-G求解器判定器·Solver-Backed Decider.txt" --ruleset 1,3
```

The final source contains 25,476 bytes and 620 lines. Its SHA-256 is:

```text
a7994412901d06021e83a0a8c8e3b88eaac3bed0292c04a6bc93fd25b121b432
```

All three complete self-tests returned `PASS`. The SHA-256 of each self-test JSON was:

```text
cac0759b892b35ced1a6465f2c3caa673f833a9273e6332d618867ff0681b409
```

The SHA-256 of each of the three complete example-query JSON outputs was:

```text
32e40294014204ef9b1ea91022c640ae6bbe05104bbc29e30e85c573c275500e
```

Actual self-test fields are:

| Field | Actual value |
|---|---:|
| `end_to_end_sentence_cases` | 37 |
| `true_sentence_cases` | 21 |
| `false_sentence_cases` | 16 |
| `negated_real_backend_queries` | 37 |
| `direct_real_backend_crosschecks` | 37 |
| `natural_number_integer_domain_contrast_checks` | 2 |
| `backend_failure_path_checks` | 4 |
| `invalid_inputs_rejected` | 10 |
| `real_backend_unknown_results` | 0 |
| `real_backend_error_results` | 0 |
| `max_output_formula_nodes` | 359 |
| `max_output_quantifiers` | 28 |
| `max_backend_binders` | 28 |
| `external_presburger_backend_integrated` | `true` |
| `solver_backed_sentence_truth_decision_implemented` | `true` |
| `internal_presburger_algorithm_implemented` | `false` |
| `all_inputs_guaranteed_to_terminate_in_practice` | `false` |
| `text_formula_parser_implemented` | `false` |
| `lean_formalization` | `false` |

The digests identify this source and these outputs. They are not an external signature, security audit, solver-correctness proof, or formal certificate.

### 8. Actual result of the example query

For \(S=\{1,3\}\), the R7 example has window certificate
\[
m=2,\quad M=3,\quad B=27,\quad a=2,\quad b=4,\quad N=0,\quad p=2.
\]
The R7 output contains 175 formula nodes and 19 quantifiers; the backend likewise uses 19 pairwise-distinct binders.

The real decision result is:

```text
status = FALSE
sentence_truth_decided = true
sentence_truth = false
backend_query_status = sat
```

This agrees with the manual counterexample \(q=m+1=3\) in Section 5. The translated-output SHA-256 remains
`5df13a278d1d3c47fed51c8f3379fa1e0f279b4f195610cb136554e7bea442e9`, exactly as registered in R7. The backend expression has the separate digest `09e58bac1de31adb4f4cf0c7a0c4160901de44283c9478799b36e843c5198f2b`.

The R7 self-test was rerun after this integration and still returned `PASS`, with output SHA-256
`cc33664c964b4b8c7b8ae0b7ca3811ce774f144b6743337e06076cbe5c5f6cfb`. The new tests were therefore not made to pass by modifying the old translator.

### 9. Adversarial review and prohibited conclusions

| Attack or misreading | Conclusion for this round |
|---|---|
| Is a Presburger decision algorithm implemented internally? | No. The integrated backend is external Z3 |
| Can truth be returned for an arbitrary first-order sentence? | The full pipeline accepts legal ASTs; definite truth is returned only when the backend says `sat/unsat` |
| Is practical termination guaranteed for every input? | No. Timeout, `unknown`, and exceptions remain visible |
| Can natural variables simply be treated as integer variables? | No. Existential and universal quantifiers respectively require nonnegative conjunction and implication |
| Does `sat` for the negated query mean the source is true? | No. It means that the translated source sentence is false |
| Can equal source names cause backend-name interference? | Each quantifier node uses a separate internal variable; shadowing and name reuse are regression-tested |
| Do 74 real queries prove the general translation theorem? | No. Generality still comes from R2/R4; tests seek errors only |
| Are positive and negative queries two independent implementations? | No. They share the same compilation and backend |
| Does fault injection show that the real backend failed? | No. There were zero failures in the 74 real queries; fault branches are separate unit tests |
| Is a textual formula parser added? | No. The caller must still construct an AST |
| Is a Lean proof or external review supplied? | No |
| Does this change L3-A, B1, or either restricted closure? | No. This round supplies software evidence, not a new mathematical conferral |

### 10. Cross-round state and current handoff

R7's statement that Presburger solving and truth decision were unimplemented is a historical seventh-round state. R8 now implements truth decision **supported by an external solver**. The R7 text is not retroactively edited, since doing so would rewrite a historical audit as though it had anticipated the later result.

The current program-artifact division is:

| Artifact | Current role |
|---|---|
| R3 base verifier | Finite verification of windows, strata, sample terms, and fixed XOR |
| R6 nested-term verifier | Finite comparison of direct term values with R4 flattening relations |
| R7 first-order translator | Deterministic translation of general base/expanded ASTs into pure Presburger ASTs |
| R8 solver-backed decider | Guarded natural-number compilation, real backend truth queries, and preservation of failure states |

Including this report, the directory contains eleven research Markdown documents and four verification, translation, or decision source files. R5 remains the historical end-to-end audit entry point, R7 the general translation implementation entry point, and this file the current entry for solver integration and truth decision.

Later descriptions of software capability should state that **general AST translation and external-solver-backed sentence-truth decision are implemented**. The qualification “external-solver-backed” must not be dropped, and the statement must not be expanded into “a complete internal implementation with guaranteed practical termination on every input.”

### 11. Final Round 8 registration

**New deliverables:** one end-to-end R7–Z3 decision adapter and this bilingual report.

**Implementation verdict:** `R8_SOLVER_BACKED_DECISION_PASS`. All 37 closed sentences with independently predetermined truth values were decided correctly; all 74 real backend queries were definite; two integer-domain contrasts, four failure paths, and ten invalid-input checks passed; and three self-tests and three example queries were respectively byte-identical.

**Theoretical state:** both restricted L3 closure verdicts and their grounds remain unchanged. This round upgrades neither L3-A as a whole nor B1 and claims no new academic result.

**Remaining boundaries:** no textual parser, internal Presburger algorithm, Lean formalization, or external independent review is supplied; there is no practical-completeness, complexity, or optimality conclusion.

**Round decision:** registered as `R8_SOLVER_INTEGRATION_COMPLETE_STOP`. The specified solver-integration target is complete, and Round 9 does not start automatically.
