# 第六轮嵌套项复现补档

## 中文版

- **项目**：初等数学补完计划／B1 组合对策论
- **轮次**：R6
- **日期**：2026-12-05
- **对象**：L3-A-S-G 的任意有限嵌套项有限语义检查
- **本轮性质**：R4 程序证据缺口的独立复现补档；不恢复原始源码，不引入新理论
- **验证器版本**：`R6.0`
- **有限验证裁决**：`R6_NESTED_TERM_REPRODUCTION_PASS`
- **理论裁决**：`L3_A_S_RESTRICTED_CLOSURE_PASS` 与 `L3_A_S_G_RESTRICTED_CLOSURE_PASS` 均保持不变
- **成果归属**：可复现性维护、有限排错、非原创；不是新的 L3 授级依据
- **轮次状态**：`R6_REPRODUCTION_COMPLETE_STOP`

### 1. 本轮结果

第五轮指出：R4 报告了 648 项嵌套项检查，却没有单独交付相应源码，因此这些检查只能视为文字记录的有限排错经历。第六轮针对这一项缺口，新增了一份完全公开、仅使用 Python 标准库的独立实现：

`验证·Verification/L3-A-S-G嵌套项验证器·Nested-Term Verifier.txt`

该程序对六个显式核心项、24 个固定种子生成项和一个 64 层嵌套项执行直接求值与扁平化关系求值对照。实际完成 **3,258 项语义检查**，全部通过；另有 30 项手算锚点、648 项反证控制和 15 类非法输入拒绝，全部符合预期。

完整自测连续运行三次，标准输出逐字节一致。至此，R4 的嵌套项检查已有可复现的后续实现，但**R4 原始测试源码仍未恢复，也不能声称本轮测试向量与原始 648 项逐项相同**。

本轮没有修改 R1—R5 的历史文档，没有改变任何数学定理、闭合范围或成果归属。

### 2. 两条求值路径及其独立性边界

程序接收由变量、自然数常数、加法和一元 \(g_S\) 组成的有限抽象语法树。自然数常数只是 \(0,1,+\) 的语法缩写。对每个输入，程序使用两条分别编写的路径：

1. **直接路径。** 按变量、常数、加法和函数应用的通常语义递归计算项值；遇到 \(g_S(u)\) 时查询已计算的 Grundy 表。
2. **扁平化路径。** 直接实现 R4 的关系 \(\operatorname{Fl}_t(v)\)，返回满足关系的有限值集：
   \[
   \operatorname{Fl}_x(v):=v=x,\qquad
   \operatorname{Fl}_c(v):=v=c,
   \]
   \[
   \operatorname{Fl}_{t_1+t_2}(v)
   \iff
   \exists u_1,u_2\bigl(
   \operatorname{Fl}_{t_1}(u_1)\land
   \operatorname{Fl}_{t_2}(u_2)\land v=u_1+u_2
   \bigr),
   \]
   \[
   \operatorname{Fl}_{g_S(t)}(v)
   \iff
   \exists u\left(
   \operatorname{Fl}_t(u)\land
   \bigvee_{k=0}^{m}(v=\bar k\land g_S(u)=k)
   \right).
   \]

为保证检查只涉及有限枚举，程序按项树计算上界
\[
U(x)=x^\sigma,\qquad U(c)=c,
\]
\[
U(t_1+t_2)=U(t_1)+U(t_2),\qquad U(g_S(t))=m,
\]
并取所有子项上界的最大值 \(B\)。由 \(0\le g_S(n)\le m\)，每个实际子项值与证人都不超过 \(B\)，故可在有限域 \(0,\ldots,B\) 上求关系值集。若该集合不是恰好等于直接值的单值集，程序立即失败。

**独立性边界：**两条项求值路径独立，但它们共用同一张由直接 mex 递推计算的 Grundy 表。因此，本程序独立检查的是 R4 的项扁平化语义，不是 Grundy 递推或周期证书的第二套独立实现；后者仍以 R3 验证器及其报告为可复现工件。

### 3. 确定性测试套件

六个核心项固定为
\[
\begin{aligned}
t_1&=g(x),\\
t_2&=g(g(x)+1),\\
t_3&=g(g(g(x))),\\
t_4&=g(x+y),\\
t_5&=g(x)+g(y),\\
t_6&=g\bigl(g(x+y)+(g(g(x))+y)\bigr).
\end{aligned}
\]
此处省略规则集下标，所有项均在同一固定 \(S\) 下解释。

| 测试层 | 精确范围 | 实际数量 |
|---|---|---:|
| 核心语义检查 | \(S\in\{\{1\},\{2\},\{1,3\}\}\)，\(x,y\in\{0,\ldots,5\}\)，六个核心项 | \(3\times36\times6=648\) |
| 生成项语义检查 | 固定种子 `20261205` 生成 24 个不同项；每项至少含二层 \(g\) 嵌套；同样遍历三个规则集和 36 个赋值 | \(3\times36\times24=2,592\) |
| 深层嵌套检查 | \(g^{64}(x)\)，三个规则集，\(x\in\{0,\ldots,5\}\) | \(3\times6=18\) |
| **语义检查合计** | 核心、生成项与深层嵌套 | **3,258** |
| 手算锚点 | 对 \(S=\{1\},\{2\},\{1,3\}\) 的五个项—规则组合，逐项比较手算期望 | 30 |
| 反证控制 | 核心关系集不得等于“直接值加一”的单值集 | 648 |
| 非法输入拒绝 | 非法规则、项节点、赋值及递推上标 | 15 |

24 个生成项由源码中的固定算法和种子完全确定。核心项文本与生成项文本的 SHA-256 分别为：

```text
78cd9ca7f6d6ef5ba42b4ebb1ddeb11209dd2285ab6f9acb7e6f6c0f4175dcf1
5473cf9809f88f83b99a8b79bf33a11c7f95aeba05aae2e61365dfc9300f2ca6
```

这里的文本摘要以各项规范字符串按换行连接、末尾不额外换行计算，用于识别测试套件，不是数学正确性签名。

### 4. 可复现运行方式

环境：Python 3.10 或更高版本，仅标准库；本次在 Python 3.12 环境执行。在 `L3逻辑闭合·Logical Closure` 目录运行：

```bash
python3 "验证·Verification/L3-A-S-G嵌套项验证器·Nested-Term Verifier.txt" --self-test
python3 "验证·Verification/L3-A-S-G嵌套项验证器·Nested-Term Verifier.txt" --ruleset 1,3 --x 2 --y 3
```

源码共 17,686 字节、483 行，SHA-256 为：

```text
6f34bf7c94830f5a49289e87db1a896984f4d0069502cc4c94b71c18e7c99c22
```

三次完整自测均返回 `PASS`，自测 JSON 的 SHA-256 均为：

```text
b5d143e3d1fcfe98d0e7ef588ba519dd7f8937a0f3ff7f1148332e1235af9b01
```

单规则集查询也返回 `PASS`，其 JSON 的 SHA-256 为：

```text
6728a3ad452cbe5c2f890bfd2119076a062284d275325ebdcbf7ec0f46295149
```

这些摘要用于识别本轮实际运行的源码和输出，不构成外部签名、安全审计或数学证明。

### 5. 实际输出摘要与查询回归

| 输出字段 | 实际值 |
|---|---:|
| `validator_version` | `R6.0` |
| `core_semantic_checks` | 648 |
| `generated_term_count` | 24 |
| `generated_semantic_checks` | 2,592 |
| `deep_nesting_depth` | 64 |
| `deep_nesting_checks` | 18 |
| `semantic_checks_total` | 3,258 |
| `hand_computed_anchor_checks` | 30 |
| `negative_control_checks` | 648 |
| `invalid_inputs_rejected` | 15 |
| `max_finite_witness_bound` | 23 |
| `max_term_nodes` | 65 |
| `max_g_nesting` | 64 |
| `finite_term_ast_evaluator_implemented` | `true` |
| `text_term_parser_implemented` | `false` |
| `general_first_order_formula_translator_implemented` | `false` |
| `presburger_solver_implemented` | `false` |
| `lean_formalization` | `false` |
| `r4_original_test_source_recovered` | `false` |

对 `S={1,3}, x=2, y=3`，六个核心项的直接值依次为
\[
0,\ 1,\ 0,\ 1,\ 1,\ 0.
\]
每一项的扁平化关系都恰好返回对应的单值集。非法编码 `--ruleset 1,1` 由命令行拒绝，退出码为 2。

### 6. 敌对复核与证据边界

| 攻击或误读 | 本轮结论 |
|---|---|
| 是否找回了 R4 原始测试源码 | 没有；这是 R6 新写的独立实现，输出字段也明确记录 `r4_original_test_source_recovered=false` |
| 648 项核心检查是否证明与原测试逐项相同 | 不能；数量相同不等于测试向量相同，本报告不作此断言 |
| 两项求值路径是否共用 Grundy 表 | 是；它们独立检查项扁平化，不构成递推实现的独立双份验证 |
| 有限证人域是否遗漏真实证人 | 对测试项不会；所有子项上界的最大值给出充分有限域，但这只是测试构造，不替代 R4 全称归纳证明 |
| 是否覆盖所有有限项 | 没有逐项覆盖所有有限项；程序接口可接受有限 AST，但测试只覆盖明确列出的样本与生成套件 |
| 是否验证了任意公式与变量捕获 | 没有；程序没有文本项解析器、任意一阶公式翻译器或显式新鲜重命名算法 |
| 有限测试是否成为 L3-A-S-G 的新授级依据 | 不是；闭合依据仍是 R2 与 R4 的一般数学证明 |
| 是否实现 Presburger 或 Lean | 均未实现 |
| 是否推出效率、复杂度或最优性 | 不推出；证人域上界不是实际复杂度结论 |

因此，本轮提升的是**证据可复现性**，不是定理强度。3,258 项通过不能排除所有实现错误，更不能证明所有自然数赋值和所有有限项上的全称命题。

### 7. 跨轮次状态更新

第五轮写作时，“只有 R3 基础验证器属于直接可复现程序工件”是准确的历史状态。第六轮新增源码后，当前状态变为：

- **R3 基础验证器**：继续支持 Grundy 窗口、层级翻译、样例项和 XOR 的有限复现；
- **R6 嵌套项验证器**：支持 R4 任意有限嵌套项语义的有限复现；
- **R4 的 648 项原始检查**：仍只有历史文字记录，原始源码未恢复；
- **R6 的 3,258 项检查**：具有独立源码、确定性套件、实际输出摘要和复现命令。

这不是对第五轮文本的追溯性修改，而是后续工件导致的当前状态更新。后续引用证据状态时，应同时保留“R4 原始源码未恢复”和“R6 已提供新实现”两句话，不能只保留其中一句。

两项限定闭合裁决不变，L3-A 整体、L3-B、L3-C、L3-D 与 B1 均不升级；原创性、论文价值和外部审稿状态也不变。

### 8. 最新交接口径

加入本报告后，本目录共有九份研究 Markdown 和两份验证器源码。R5 仍是 R1—R5 全链路审计入口；本文件是 R4 嵌套项复现补档及 R6 当前状态的入口。

后续核对顺序为：

1. 用 R5《第五轮全链路复核与交接》确认理论范围、历史状态和基线摘要；
2. 用 R4《第四轮 Grundy 函数符号扩张》核对扁平化定理的一般证明；
3. 用本文件和 R6 验证器重跑有限语义检查；
4. 需要基础窗口、层级或 XOR 复现时，再使用 R3 验证器。

后续助手不得把 R6 写成新数学定理，不得把有限 AST 求值器称为完整一阶理论软件，也不得把 R6 的新源码冒充 R4 原始源码。

### 9. 第六轮最终登记

**新增交付：**一份可执行、确定性、仅使用标准库的 L3-A-S-G 嵌套项验证器，以及本双语报告。

**验证裁决：**`R6_NESTED_TERM_REPRODUCTION_PASS`。3,258 项语义对照、30 项手算锚点、648 项反证控制和 15 类非法输入检查全部通过，三次完整自测输出一致。

**理论状态：**两项限定 L3 闭合裁决保持，依据不变；本轮不是新的授级事件。

**剩余边界：**R4 原始测试源码未恢复；一般一阶公式翻译器、文本项解析器、Presburger 求解器、Lean 形式化与外部独立审稿均未提供。

**轮次裁决：**登记的程序证据缺口已由后续独立实现补足，本轮登记为 `R6_REPRODUCTION_COMPLETE_STOP`。没有必须继续的维护义务，不自动开始第七轮。

# Round 6 Nested-Term Reproduction Supplement

## English Version

- **Project**: Elementary Mathematics Completion Project / B1 Combinatorial Game Theory
- **Round**: R6
- **Date**: 2026-12-05
- **Object**: finite semantic checks of arbitrary finite nested terms in L3-A-S-G
- **Nature of this round**: an independent reproduction supplement for the R4 program-evidence gap; it neither recovers the original source nor introduces new theory
- **Verifier version**: `R6.0`
- **Finite-verification verdict**: `R6_NESTED_TERM_REPRODUCTION_PASS`
- **Theoretical verdicts**: `L3_A_S_RESTRICTED_CLOSURE_PASS` and `L3_A_S_G_RESTRICTED_CLOSURE_PASS` remain unchanged
- **Attribution**: reproducibility maintenance and finite error-seeking; non-original and not a new basis for conferring L3
- **Round status**: `R6_REPRODUCTION_COMPLETE_STOP`

### 1. Result of this round

Round 5 observed that R4 reported 648 nested-term checks without separately delivering their source, so those checks could be treated only as a textually recorded finite error-seeking episode. Round 6 addresses precisely this gap by adding a fully disclosed, independent implementation using only the Python standard library:

`验证·Verification/L3-A-S-G嵌套项验证器·Nested-Term Verifier.txt`

The program compares direct evaluation with flattening-relation evaluation for six explicit core terms, 24 deterministic generated terms, and one term with 64 layers of nesting. It performed **3,258 semantic checks**, all passing. In addition, 30 hand-computed anchors, 648 negative controls, and 15 classes of malformed-input rejection all behaved as required.

Three consecutive full self-tests produced byte-identical standard output. The R4 nested-term checks now have a reproducible successor implementation, but **the original R4 test source remains unrecovered, and no claim is made that this round's vectors coincide item by item with the original 648 checks**.

No historical R1–R5 document was modified, and no mathematical theorem, closure scope, or attribution was changed.

### 2. Two evaluation paths and the boundary of their independence

The program accepts finite abstract syntax trees built from variables, natural-number constants, addition, and unary \(g_S\). Natural constants are syntactic abbreviations using \(0,1,+\). Each input is processed by two separately written paths:

1. **Direct path.** Recursively evaluate the term under the usual semantics of variables, constants, addition, and function application; for \(g_S(u)\), look up the already computed Grundy table.
2. **Flattening path.** Directly implement R4's relation \(\operatorname{Fl}_t(v)\), returning its finite value set:
   \[
   \operatorname{Fl}_x(v):=v=x,\qquad
   \operatorname{Fl}_c(v):=v=c,
   \]
   \[
   \operatorname{Fl}_{t_1+t_2}(v)
   \iff
   \exists u_1,u_2\bigl(
   \operatorname{Fl}_{t_1}(u_1)\land
   \operatorname{Fl}_{t_2}(u_2)\land v=u_1+u_2
   \bigr),
   \]
   \[
   \operatorname{Fl}_{g_S(t)}(v)
   \iff
   \exists u\left(
   \operatorname{Fl}_t(u)\land
   \bigvee_{k=0}^{m}(v=\bar k\land g_S(u)=k)
   \right).
   \]

To keep every check finitary, the program computes the syntactic bounds
\[
U(x)=x^\sigma,\qquad U(c)=c,
\]
\[
U(t_1+t_2)=U(t_1)+U(t_2),\qquad U(g_S(t))=m,
\]
and takes their maximum \(B\) over all subterms. Since \(0\le g_S(n)\le m\), every actual subterm value and witness is at most \(B\), so the relation can be evaluated over the finite domain \(0,\ldots,B\). The program fails immediately unless this set is exactly the singleton containing the direct value.

**Independence boundary:** the two term-evaluation paths are independent, but both share one Grundy table computed by the direct mex recurrence. The program therefore independently checks R4's term-flattening semantics, not a second implementation of the Grundy recurrence or its period certificate. The R3 verifier and report remain the reproducible artifacts for the latter.

### 3. Deterministic test suite

The six core terms are fixed as
\[
\begin{aligned}
t_1&=g(x),\\
t_2&=g(g(x)+1),\\
t_3&=g(g(g(x))),\\
t_4&=g(x+y),\\
t_5&=g(x)+g(y),\\
t_6&=g\bigl(g(x+y)+(g(g(x))+y)\bigr).
\end{aligned}
\]
Ruleset subscripts are suppressed; every term is interpreted under the same fixed \(S\).

| Test layer | Exact range | Actual count |
|---|---|---:|
| Core semantic checks | \(S\in\{\{1\},\{2\},\{1,3\}\}\), \(x,y\in\{0,\ldots,5\}\), six core terms | \(3\times36\times6=648\) |
| Generated-term semantic checks | 24 distinct terms from seed `20261205`, each with at least two layers of \(g\)-nesting, over the same three rulesets and 36 assignments | \(3\times36\times24=2,592\) |
| Deep-nesting checks | \(g^{64}(x)\), three rulesets, \(x\in\{0,\ldots,5\}\) | \(3\times6=18\) |
| **Total semantic checks** | Core, generated, and deep-nesting suites | **3,258** |
| Hand-computed anchors | Five term–ruleset combinations for \(S=\{1\},\{2\},\{1,3\}\), compared with hand-computed expectations | 30 |
| Negative controls | No core relation set may equal the singleton containing the direct value plus one | 648 |
| Malformed-input rejection | Invalid rules, term nodes, assignments, and recurrence bounds | 15 |

The 24 generated terms are fully determined by the algorithm and seed in the source. The SHA-256 digests of the core-term and generated-term texts are respectively:

```text
78cd9ca7f6d6ef5ba42b4ebb1ddeb11209dd2285ab6f9acb7e6f6c0f4175dcf1
5473cf9809f88f83b99a8b79bf33a11c7f95aeba05aae2e61365dfc9300f2ca6
```

Each text digest is computed by joining canonical term strings with newlines, without an additional trailing newline. These digests identify the test suites; they are not signatures of mathematical correctness.

### 4. Reproducible execution

Environment: Python 3.10 or later, standard library only; this run used Python 3.12. From the `L3逻辑闭合·Logical Closure` directory, run:

```bash
python3 "验证·Verification/L3-A-S-G嵌套项验证器·Nested-Term Verifier.txt" --self-test
python3 "验证·Verification/L3-A-S-G嵌套项验证器·Nested-Term Verifier.txt" --ruleset 1,3 --x 2 --y 3
```

The source contains 17,686 bytes and 483 lines. Its SHA-256 is:

```text
6f34bf7c94830f5a49289e87db1a896984f4d0069502cc4c94b71c18e7c99c22
```

All three full self-tests returned `PASS`. The SHA-256 of each self-test JSON was:

```text
b5d143e3d1fcfe98d0e7ef588ba519dd7f8937a0f3ff7f1148332e1235af9b01
```

The single-ruleset query also returned `PASS`; its JSON has SHA-256:

```text
6728a3ad452cbe5c2f890bfd2119076a062284d275325ebdcbf7ec0f46295149
```

These digests identify the source and output actually used in this round. They are neither an external signature, a security audit, nor a mathematical proof.

### 5. Actual output summary and query regression

| Output field | Actual value |
|---|---:|
| `validator_version` | `R6.0` |
| `core_semantic_checks` | 648 |
| `generated_term_count` | 24 |
| `generated_semantic_checks` | 2,592 |
| `deep_nesting_depth` | 64 |
| `deep_nesting_checks` | 18 |
| `semantic_checks_total` | 3,258 |
| `hand_computed_anchor_checks` | 30 |
| `negative_control_checks` | 648 |
| `invalid_inputs_rejected` | 15 |
| `max_finite_witness_bound` | 23 |
| `max_term_nodes` | 65 |
| `max_g_nesting` | 64 |
| `finite_term_ast_evaluator_implemented` | `true` |
| `text_term_parser_implemented` | `false` |
| `general_first_order_formula_translator_implemented` | `false` |
| `presburger_solver_implemented` | `false` |
| `lean_formalization` | `false` |
| `r4_original_test_source_recovered` | `false` |

For `S={1,3}, x=2, y=3`, the six direct core-term values are respectively
\[
0,\ 1,\ 0,\ 1,\ 1,\ 0.
\]
Every flattening relation returned exactly the corresponding singleton. The malformed encoding `--ruleset 1,1` was rejected by the command line with exit code 2.

### 6. Adversarial review and evidentiary boundaries

| Attack or misreading | Conclusion in this round |
|---|---|
| Was the original R4 test source recovered? | No. This is a new independent R6 implementation, and the output explicitly records `r4_original_test_source_recovered=false` |
| Do 648 core checks prove item-by-item identity with the original tests? | No. Equal counts do not imply equal vectors, and this report makes no such assertion |
| Do the two evaluation paths share a Grundy table? | Yes. They independently check term flattening, not duplicate implementations of the recurrence |
| Can the finite witness domain omit a real witness? | Not for the tested terms: the maximum syntactic subterm bound supplies a sufficient finite domain. This testing construction does not replace R4's universal inductive proof |
| Are all finite terms covered? | Not one by one. The interface accepts finite ASTs, but testing covers only the stated samples and generated suite |
| Are arbitrary formulas and variable capture verified? | No. The program has no textual term parser, general first-order formula translator, or explicit fresh-renaming algorithm |
| Do finite tests become a new basis for conferring L3-A-S-G? | No. Closure still rests on the general mathematical proofs in R2 and R4 |
| Are Presburger or Lean implemented? | Neither is implemented |
| Are efficiency, complexity, or optimality established? | No. A witness-domain bound is not an empirical complexity result |

This round therefore improves **evidentiary reproducibility**, not theorem strength. Even 3,258 passing checks cannot exclude every implementation error or prove universal statements over all natural assignments and all finite terms.

### 7. Cross-round status update

When Round 5 was written, it was historically accurate that only the R3 base verifier was a directly reproducible program artifact. After the new source delivered in Round 6, the current state is:

- **R3 base verifier**: continues to support finite reproduction of Grundy windows, stratum translation, sample terms, and XOR;
- **R6 nested-term verifier**: supports finite reproduction of R4's arbitrary finite nested-term semantics;
- **R4's original 648 checks**: still survive only as a historical textual report; their original source has not been recovered;
- **R6's 3,258 checks**: have independent source, a deterministic suite, actual output digests, and reproduction commands.

This is a current-state update caused by a later artifact, not a retroactive edit of Round 5. Later accounts of the evidence must retain both statements—“the original R4 source was not recovered” and “R6 supplies a new implementation”—rather than only one of them.

Both restricted closure verdicts remain unchanged. L3-A as a whole, L3-B, L3-C, L3-D, and B1 are not upgraded; originality, paper value, and external-review status are likewise unchanged.

### 8. Current handoff reading

Including this report, the directory now contains nine research Markdown documents and two verifier source files. R5 remains the entry point for the end-to-end R1–R5 audit; this file is the entry point for the R4 nested-term reproduction supplement and the current R6 state.

The later checking order is:

1. use R5's *Round 5 End-to-End Audit and Handoff* for theoretical scope, historical states, and baseline digests;
2. use R4's *Round 4 Grundy Function-Symbol Extension* for the general proof of the flattening theorem;
3. use this report and the R6 verifier to rerun finite semantic checks;
4. when base-window, stratum, or XOR reproduction is needed, use the R3 verifier.

A later assistant must not describe R6 as a new mathematical theorem, call the finite AST evaluator complete first-order theory software, or present R6's new source as the original R4 source.

### 9. Final Round 6 registration

**New deliverables:** an executable, deterministic, standard-library-only L3-A-S-G nested-term verifier and this bilingual report.

**Verification verdict:** `R6_NESTED_TERM_REPRODUCTION_PASS`. All 3,258 semantic comparisons, 30 hand-computed anchors, 648 negative controls, and 15 classes of malformed-input checks passed; three full self-tests produced identical output.

**Theoretical state:** both restricted L3 closure verdicts remain, with unchanged grounds; this round is not a new rating event.

**Remaining boundaries:** the original R4 test source is unrecovered; no general first-order formula translator, textual term parser, Presburger solver, Lean formalization, or external independent review is supplied.

**Round decision:** the registered program-evidence gap has been filled by a later independent implementation. This round is registered as `R6_REPRODUCTION_COMPLETE_STOP`. No maintenance obligation requires continuation, and Round 7 does not start automatically.
