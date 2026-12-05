# 第七轮一阶公式翻译器

## 中文版

- **项目**：初等数学补完计划／B1 组合对策论
- **轮次**：R7
- **日期**：2026-12-05
- **对象**：L3-A-S 与 L3-A-S-G 的一般一阶公式 AST 翻译
- **本轮性质**：把 R2／R4 的一般翻译证明落实为可执行软件；不引入新理论
- **实现版本**：`R7.0`
- **实现裁决**：`R7_FIRST_ORDER_AST_TRANSLATION_PASS`
- **理论裁决**：`L3_A_S_RESTRICTED_CLOSURE_PASS` 与 `L3_A_S_G_RESTRICTED_CLOSURE_PASS` 均保持不变
- **仍未实现**：文本公式解析器、Presburger 求解器、句子真值判定、Lean 形式化
- **成果归属**：软件实现、可复现性维护、有限排错、非原创；不是新的 L3 授级依据
- **轮次状态**：`R7_TRANSLATION_COMPLETE_STOP`

### 1. 本轮结果

第七轮新增一份自包含程序：

`验证·Verification/L3-A-S-G一阶翻译器·First-Order Translator.txt`

它对任意合法的一阶公式抽象语法树执行以下完整翻译链：
\[
\varphi
\ \xmapsto{\text{嵌套项扁平化}}\
\varphi^\flat
\ \xmapsto{\text{层级谓词消去}}\
\tau_S(\varphi^\flat),
\]
其中输入既可属于 R1 的基础层级语言，也可属于 R4 加入任意有限 \(g_S\) 嵌套项的扩张语言；输出经程序检查，不再含 \(g_S\) 或 \(A_{S,k}\)。

这标志着“一般一阶公式 AST 翻译器”已经实现。它不等于完整理论判定软件：最后一步经典 Presburger 算法仍只是数学证明中的外部依赖，程序没有实现它，也不返回输入句子的真值。

本轮完成 36 次结构翻译、36 次确定性重译、36 次捕获避免检查、36 次自由变量保持检查、3 次句子翻译和 978 次无数量词语义对照，全部通过。三次完整自测的标准输出逐字节一致。

### 2. 实际实现的语言与算法

程序支持的项为
\[
t::=x\mid\bar n\mid t_1+t_2\mid g_S(t),
\]
其中自然数常数 \(\bar n\) 仍是 \(0,1,+\) 的有限语法缩写。公式支持
\[
t_1=t_2,\qquad t_1<t_2,\qquad A_{S,k}(t),
\]
以及否定、合取、析取、蕴含、双蕴含、存在量词和全称量词。变量只遍历自然数。

翻译分为五步：

1. 校验规则集、项树、公式树及层级索引；需要句子时拒绝自由变量；
2. 从 \(n=M-1\) 起搜索第一次重复的长度 \(M\) 窗口，构造 \(N,p\) 和有限表 \(P_{S,k},R_{S,k}\)；
3. 按 R4 的 \(\operatorname{Fl}_t(v)\) 递归消去每个原子中的 \(g_S\)，包括任意有限嵌套；
4. 把每个 \(A_{S,k}(t)\) 替换为有限前缀与残差类公式；两个析取均为空时输出 \(t\ne t\)；
5. 检查输出是纯 Presburger AST，并核对翻译前后的自由变量集合完全一致。

程序同时给出规范化 S 表达式用于识别和审阅输出。该表示法是本项目便于检查的序列化形式，不声称是 SMT-LIB 或其他外部求解器格式。

### 3. 量词、自由变量与捕获避免

实现使用全公式新鲜变量供应器：

- 开始时收集原公式中的所有变量出现名和量词名；
- 每个扁平化证人、原子值变量与带余除法变量都取得未使用的新名字；
- 新名字立即进入占用集合，后续生成不得复用；
- 原有全称／存在量词保持其绑定结构，翻译只对子公式同态递归。

测试套件包含显式占用 `__stratum_term_0` 的碰撞样例，强制供应器跳过该名字。每次结构翻译均检查：所有新生成名字与原公式名字集合不相交，且输出自由变量与输入自由变量完全相同。

对句子模式，程序要求输入自由变量为空，并再次检查输出自由变量为空。对带自由变量的公式，则允许翻译但不把它冒充句子。

### 4. 无数量词语义对照为何使用有限域

结构检查证明程序在样本上执行了预期语法变换，但还需要比较实际语义。本轮使用九个无数量词公式，覆盖基础项、嵌套项、全部二元联结词和空层级；三个规则集分别为
\[
\{1\},\qquad\{2\},\qquad\{1,3\},
\]
并遍历 \(x,y\in\{0,\ldots,5\}\)。这给出
\[
9\times3\times36=972
\]
次对照；另对 \(S=\{1,3\}\) 的空层级 \(A_{S,2}(x)\) 检查六个赋值，合计 978 次。

对每个具体赋值，程序按所有原子项的子树计算上界
\[
U(x)=x^\sigma,\quad U(\bar n)=n,\quad
U(t_1+t_2)=U(t_1)+U(t_2),\quad U(g_S(t))=m,
\]
取其最大值 \(B\)。扁平化所需证人都是实际子项值，故不超过 \(B\)。对周期原子，若实际值 \(v\ge N\)，带余分解 \(v=N+r+qp\) 的证人满足 \(q\le v\le B\)。因此，在 \(0,\ldots,B\) 上枚举足以覆盖翻译后公式的全部新增存在证人。

这些语义检查**不是把原公式的自然数量词截断为有限域**：原公式无数量词；有限域只用于翻译后新增证人，并有上述充分性理由。含量词公式的测试仍是结构与确定性检查，不声称通过有限枚举判定其真值。

### 5. 可复现运行方式与摘要

环境：Python 3.10 或更高版本，仅标准库；本次在 Python 3.12 环境执行。在 `L3逻辑闭合·Logical Closure` 目录运行：

```bash
python3 "验证·Verification/L3-A-S-G一阶翻译器·First-Order Translator.txt" --self-test
python3 "验证·Verification/L3-A-S-G一阶翻译器·First-Order Translator.txt" --ruleset 1,3
```

最终源码共 34,833 字节、918 行，SHA-256 为：

```text
f45b66ead01d35fce12d0172e7c7f4a894df7dff65c4a661a3394dc0cc749194
```

三次完整自测均返回 `PASS`，自测 JSON 的 SHA-256 均为：

```text
cc33664c964b4b8c7b8ae0b7ca3811ce774f144b6743337e06076cbe5c5f6cfb
```

对 `S={1,3}` 的示例查询返回 `TRANSLATION_PASS`，完整查询 JSON 的 SHA-256 为：

```text
689b0860419371364724d5203cd766191a0409348a72d76c02168bcff7188f99
```

摘要用于识别最终源码与输出，不构成外部签名、安全审计或形式化正确性证书。

### 6. 实际测试输出与示例翻译

| 输出字段 | 实际值 |
|---|---:|
| `validator_version` | `R7.0` |
| `structural_formula_count_per_ruleset` | 12 |
| `structural_translation_checks` | 36 |
| `deterministic_retranslation_checks` | 36 |
| `capture_avoidance_checks` | 36 |
| `free_variable_preservation_checks` | 36 |
| `quantified_sentence_translation_checks` | 3 |
| `quantifier_free_semantic_checks` | 978 |
| `invalid_inputs_rejected` | 14 |
| `max_output_formula_nodes` | 475 |
| `max_output_quantifiers` | 40 |
| `max_fresh_variables` | 40 |
| `max_semantic_witness_bound` | 10 |
| `general_first_order_ast_translator_implemented` | `true` |
| `base_and_g_expanded_languages_supported` | `true` |
| `text_formula_parser_implemented` | `false` |
| `presburger_solver_implemented` | `false` |
| `sentence_truth_decision_implemented` | `false` |
| `lean_formalization` | `false` |

示例输入同时含有全称量词、存在量词、嵌套 \(g_S\)、层级谓词和既有变量 \(q\)：
\[
\forall q\,\exists x\left(
 A_{S,1}(g_S(x)+q)
 \land g_S(g_S(x)+1)=q
\right).
\]

| 规则集 | 输出规范 S 表达式的 SHA-256 |
|---|---|
| \(S=\{1\}\) | `4030aecb125fc002bbcca7ffa81ecaecb10c668a02c4f873f918198042d02603` |
| \(S=\{2\}\) | `f98dda21cbeea5910d144be1372380f14ab8052f9af8c3c7e4309e6eae9a1c18` |
| \(S=\{1,3\}\) | `5df13a278d1d3c47fed51c8f3379fa1e0f279b4f195610cb136554e7bea442e9` |

对 \(S=\{1,3\}\)，程序返回 \(N=0,p=2\)；输出含 175 个公式节点、19 个量词和 17 个新鲜变量，输入与输出自由变量均为空。`sentence_truth_decided=false`，即只完成翻译，没有判定这个句子的真假。

### 7. 本轮修复记录

**修复一：测试预言机的层级语义。** 初版直接求值器误把 \(A_{S,k}(t)\) 算成 \(t=k\)，正确语义是 \(g_S(t)=k\)。首个失败样例为 \(S=\{1\}\)、\(A_{S,0}(x+y)\)、\(x=0,y=2\)：由于 \(g_S(2)=0\)，原原子应为真。修正测试预言机后从头重跑。该错误不在翻译函数中，也未影响 R2／R4 的数学证明。

**修复二：有限求值的重复计算。** 初版对翻译后公式的所有存在证人直接递归枚举，在完整测试中超过 300 秒。最终版本按“子公式身份＋其实际自由变量赋值”缓存求值结果，避免重复计算相同子公式。测试数量和枚举域均未缩减。该修复只影响测试执行，不改变翻译输出，也不构成复杂度结论。

两项修复均发生在第七轮最终源码交付前；最终摘要只对应修复后的版本。

### 8. 敌对复核与禁止推论

| 攻击或误读 | 结论 |
|---|---|
| 是否实现任意一阶句子翻译 | 对合法 AST 输入已实现；没有文本解析器 |
| 是否只处理 \(g(x)\) 一层 | 不是；项扁平化按任意有限语法树递归 |
| 是否保留量词结构 | 是；全称与存在量词均同态保留，并检查自由变量 |
| 是否处理变量捕获 | 构造上使用全公式新鲜名字，并有显式碰撞回归；没有独立证明助手证书 |
| 是否实现完整理论判定软件 | 没有；缺少 Presburger 求解器，示例真值未判定 |
| 978 次语义检查是否覆盖所有公式 | 不覆盖；它们是固定无数量词套件、三个规则集和有限赋值 |
| 含量词样例是否通过有限枚举证明 | 不是；它们只接受结构、自由变量和确定性检查 |
| 输出是否经过化简或优化 | 不声称；节点数只描述实际输出，不是复杂度或最优性结果 |
| 是否改变闭合裁决 | 不改变；数学依据仍是 R2／R4 的一般证明 |
| 是否形成新学术成果 | 不这样归属；这是既定翻译算法的软件实现 |

程序可以处理一般合法 AST，不代表软件在任何资源限制下都能完成任意规模输入。公式增长、运行时间、空间复杂度及外部求解器兼容性均未作定理声明。

### 9. 跨轮次状态与最新交接

R3 文档中的“一般一阶公式翻译器未实现”是第三轮时的历史状态；R7 现已实现一般 AST 翻译。R6 文档中的“文本项解析器未实现”仍然成立，R7 也没有新增文本公式解析器。

当前程序工件分工为：

| 工件 | 当前职责 |
|---|---|
| R3 基础验证器 | 窗口、层级、样例项和固定 XOR 的有限验证 |
| R6 嵌套项验证器 | 直接项值与 R4 扁平化关系的有限对照 |
| R7 一阶翻译器 | 基础／扩张语言的一般 AST 公式到纯 Presburger AST 的实际翻译 |
| 完整理论判定软件 | 仍未实现；需要另行接入并验证 Presburger 求解器 |

加入本报告后，本目录共有十份研究 Markdown 和三份验证器源码。R5 仍是全链路审计入口，R6 仍是嵌套项复现补档，本文件是一般公式翻译实现的最新入口。历史文件均未回改。

后续引用软件能力时，必须同时写明“**一般 AST 翻译已实现**”与“**Presburger 求解及真值判定未实现**”，不得只写其中一句。

### 10. 第七轮最终登记

**新增交付：**一份自包含的一般一阶公式 AST 翻译器及本双语报告。

**实现裁决：**`R7_FIRST_ORDER_AST_TRANSLATION_PASS`。36 次结构翻译及其确定性、捕获避免和自由变量检查通过，3 次句子翻译通过，978 次无数量词语义对照通过，14 类非法输入均被拒绝；三次完整自测输出一致。

**理论状态：**两项限定 L3 闭合裁决保持，授级依据不变；本轮不是新的数学闭合事件。

**剩余边界：**没有文本解析器、Presburger 求解器、句子真值判定、Lean 形式化或外部独立审稿；有限语义测试不替代全称证明。

**轮次裁决：**登记为 `R7_TRANSLATION_COMPLETE_STOP`。若未来要形成完整判定软件，必须把求解器接入作为独立目标另行验收；本轮不自动开始第八轮。

# Round 7 First-Order Formula Translator

## English Version

- **Project**: Elementary Mathematics Completion Project / B1 Combinatorial Game Theory
- **Round**: R7
- **Date**: 2026-12-05
- **Object**: general first-order formula-AST translation for L3-A-S and L3-A-S-G
- **Nature of this round**: turn the general R2/R4 translation proofs into executable software; no new theory
- **Implementation version**: `R7.0`
- **Implementation verdict**: `R7_FIRST_ORDER_AST_TRANSLATION_PASS`
- **Theoretical verdicts**: `L3_A_S_RESTRICTED_CLOSURE_PASS` and `L3_A_S_G_RESTRICTED_CLOSURE_PASS` remain unchanged
- **Still not implemented**: textual formula parsing, a Presburger solver, sentence-truth decision, and Lean formalization
- **Attribution**: software implementation, reproducibility maintenance, finite error-seeking, and non-original; not a new basis for conferring L3
- **Round status**: `R7_TRANSLATION_COMPLETE_STOP`

### 1. Result of this round

Round 7 adds a self-contained program:

`验证·Verification/L3-A-S-G一阶翻译器·First-Order Translator.txt`

For every legal first-order formula abstract syntax tree, it performs the complete translation chain
\[
\varphi
\ \xmapsto{\text{nested-term flattening}}\
\varphi^\flat
\ \xmapsto{\text{stratum elimination}}\
\tau_S(\varphi^\flat).
\]
The input may belong either to R1's base stratum language or to R4's expansion by arbitrary finite \(g_S\)-nested terms. The program verifies that its output contains neither \(g_S\) nor \(A_{S,k}\).

A general first-order formula-AST translator is thereby implemented. This is not complete-theory decision software: the final classical Presburger algorithm remains an external dependency of the mathematical proof, is not implemented here, and no truth value for the input sentence is returned.

The round completed 36 structural translations, 36 deterministic retranslations, 36 capture-avoidance checks, 36 free-variable preservation checks, three sentence translations, and 978 quantifier-free semantic comparisons, all passing. Three full self-tests produced byte-identical standard output.

### 2. Language and algorithm actually implemented

Supported terms are
\[
t::=x\mid\bar n\mid t_1+t_2\mid g_S(t),
\]
where a natural constant \(\bar n\) remains a finite syntactic abbreviation using \(0,1,+\). Formulas support
\[
t_1=t_2,\qquad t_1<t_2,\qquad A_{S,k}(t),
\]
together with negation, conjunction, disjunction, implication, biconditional, existential quantification, and universal quantification. Every variable ranges over naturals.

Translation has five stages:

1. validate the ruleset, term trees, formula tree, and stratum indices; in sentence mode, reject free variables;
2. search from \(n=M-1\) for the first repeated length-\(M\) window and construct \(N,p\) and the finite tables \(P_{S,k},R_{S,k}\);
3. eliminate \(g_S\) from every atom by recursion on R4's \(\operatorname{Fl}_t(v)\), including arbitrary finite nesting;
4. replace each \(A_{S,k}(t)\) by its finite-prefix and residue-class formula; if both disjunctions are empty, output \(t\ne t\);
5. verify that the output is a pure Presburger AST and that its free-variable set exactly equals that of the input.

The program also emits a canonical S-expression for identifying and reviewing its output. This notation is a project-local serialization for inspection; it is not claimed to be SMT-LIB or another external solver format.

### 3. Quantifiers, free variables, and capture avoidance

The implementation uses a whole-formula fresh-variable supply:

- initially collect every variable occurrence and quantifier name in the source formula;
- give every flattening witness, atomic-value variable, and division witness an unused new name;
- immediately add each new name to the occupied set, preventing later reuse;
- preserve all original universal and existential binders while recursing homomorphically through their bodies.

The test suite includes an explicit collision example occupying `__stratum_term_0`, forcing the supply to skip that name. Every structural translation checks that all generated names are disjoint from the source-name set and that output free variables exactly equal input free variables.

In sentence mode, the program requires the input to have no free variables and checks that the output likewise has none. Formulas with free variables may still be translated, but are not represented as sentences.

### 4. Why the quantifier-free semantic comparisons can use a finite domain

Structural checks show that the intended syntactic transformation occurred on samples, but actual semantics must also be compared. This round uses nine quantifier-free formulas covering base terms, nested terms, every binary connective, and an empty stratum. It takes the three rulesets
\[
\{1\},\qquad\{2\},\qquad\{1,3\},
\]
and enumerates \(x,y\in\{0,\ldots,5\}\). This gives
\[
9\times3\times36=972
\]
comparisons. Six additional assignments for the empty stratum \(A_{S,2}(x)\) with \(S=\{1,3\}\) bring the total to 978.

For each concrete assignment, the program computes bounds over every subterm of every atom:
\[
U(x)=x^\sigma,\quad U(\bar n)=n,\quad
U(t_1+t_2)=U(t_1)+U(t_2),\quad U(g_S(t))=m,
\]
and takes their maximum \(B\). Every witness required by flattening is an actual subterm value, hence at most \(B\). For a periodic atom whose actual value \(v\ge N\), the division \(v=N+r+qp\) has \(q\le v\le B\). Enumeration over \(0,\ldots,B\) therefore covers every new existential witness in the translated formula.

These semantic checks **do not truncate the source formula's natural-number quantifiers to a finite domain**: the source formulas are quantifier-free. The finite domain applies only to newly generated witnesses, with the sufficiency argument above. Quantified formulas receive structural and determinism checks only; finite enumeration is not claimed to decide their truth.

### 5. Reproducible execution and digests

Environment: Python 3.10 or later, standard library only; this run used Python 3.12. From the `L3逻辑闭合·Logical Closure` directory, run:

```bash
python3 "验证·Verification/L3-A-S-G一阶翻译器·First-Order Translator.txt" --self-test
python3 "验证·Verification/L3-A-S-G一阶翻译器·First-Order Translator.txt" --ruleset 1,3
```

The final source contains 34,833 bytes and 918 lines. Its SHA-256 is:

```text
f45b66ead01d35fce12d0172e7c7f4a894df7dff65c4a661a3394dc0cc749194
```

All three full self-tests returned `PASS`. The SHA-256 of each self-test JSON was:

```text
cc33664c964b4b8c7b8ae0b7ca3811ce774f144b6743337e06076cbe5c5f6cfb
```

The example query for `S={1,3}` returned `TRANSLATION_PASS`. The SHA-256 of its complete query JSON is:

```text
689b0860419371364724d5203cd766191a0409348a72d76c02168bcff7188f99
```

The digests identify the final source and outputs. They are neither an external signature, a security audit, nor a formal correctness certificate.

### 6. Actual test output and example translations

| Output field | Actual value |
|---|---:|
| `validator_version` | `R7.0` |
| `structural_formula_count_per_ruleset` | 12 |
| `structural_translation_checks` | 36 |
| `deterministic_retranslation_checks` | 36 |
| `capture_avoidance_checks` | 36 |
| `free_variable_preservation_checks` | 36 |
| `quantified_sentence_translation_checks` | 3 |
| `quantifier_free_semantic_checks` | 978 |
| `invalid_inputs_rejected` | 14 |
| `max_output_formula_nodes` | 475 |
| `max_output_quantifiers` | 40 |
| `max_fresh_variables` | 40 |
| `max_semantic_witness_bound` | 10 |
| `general_first_order_ast_translator_implemented` | `true` |
| `base_and_g_expanded_languages_supported` | `true` |
| `text_formula_parser_implemented` | `false` |
| `presburger_solver_implemented` | `false` |
| `sentence_truth_decision_implemented` | `false` |
| `lean_formalization` | `false` |

The example input contains universal and existential quantifiers, nested \(g_S\), a stratum predicate, and an existing variable \(q\):
\[
\forall q\,\exists x\left(
 A_{S,1}(g_S(x)+q)
 \land g_S(g_S(x)+1)=q
\right).
\]

| Ruleset | SHA-256 of the output canonical S-expression |
|---|---|
| \(S=\{1\}\) | `4030aecb125fc002bbcca7ffa81ecaecb10c668a02c4f873f918198042d02603` |
| \(S=\{2\}\) | `f98dda21cbeea5910d144be1372380f14ab8052f9af8c3c7e4309e6eae9a1c18` |
| \(S=\{1,3\}\) | `5df13a278d1d3c47fed51c8f3379fa1e0f279b4f195610cb136554e7bea442e9` |

For \(S=\{1,3\}\), the program returns \(N=0,p=2\). Its output contains 175 formula nodes, 19 quantifiers, and 17 fresh variables; both input and output have no free variables. The field `sentence_truth_decided=false` records that translation was completed without deciding whether the sentence is true.

### 7. Repair record for this round

**Repair 1: stratum semantics in the test oracle.** The first direct evaluator incorrectly treated \(A_{S,k}(t)\) as \(t=k\), whereas its correct meaning is \(g_S(t)=k\). The first failing sample was \(S=\{1\}\), \(A_{S,0}(x+y)\), \(x=0,y=2\): the atom is true because \(g_S(2)=0\). The test oracle was corrected and the entire suite restarted. This error was not in the translation functions and did not affect the R2/R4 mathematical proofs.

**Repair 2: repeated computation in finite evaluation.** The first version recursively enumerated every existential witness in the translated formula without caching and exceeded 300 seconds on the full tests. The final version memoizes by “subformula identity + its actual free-variable assignment,” avoiding recomputation of identical subformulas. Neither the test count nor the enumeration domain was reduced. This repair affects only test execution, does not alter translation output, and supplies no complexity claim.

Both repairs occurred before delivery of the final R7 source; every final digest identifies the repaired version only.

### 8. Adversarial review and prohibited conclusions

| Attack or misreading | Conclusion |
|---|---|
| Is arbitrary first-order sentence translation implemented? | Yes for legal AST input; no textual parser is supplied |
| Is only one layer \(g(x)\) handled? | No. Term flattening recurses over arbitrary finite syntax trees |
| Is quantifier structure preserved? | Yes. Universal and existential quantifiers are preserved homomorphically, and free variables are checked |
| Is variable capture addressed? | Construction uses whole-formula fresh names and an explicit collision regression; there is no independent proof-assistant certificate |
| Is complete-theory decision software implemented? | No. A Presburger solver is absent, and example truth is not decided |
| Do 978 semantic checks cover every formula? | No. They cover a fixed quantifier-free suite, three rulesets, and finite assignments |
| Are quantified examples proved by finite enumeration? | No. They receive structural, free-variable, and determinism checks only |
| Is the output simplified or optimized? | No such claim. Node counts describe actual output, not complexity or optimality |
| Are the closure verdicts changed? | No. The mathematical basis remains the general R2/R4 proofs |
| Is this a new academic result? | No such attribution is made; it is software implementing an established translation algorithm |

Accepting general legal ASTs does not guarantee completion of inputs of arbitrary size under every resource limit. Formula growth, runtime, space complexity, and external-solver compatibility are not stated as theorems.

### 9. Cross-round state and current handoff

The R3 statement that a general first-order formula translator was unimplemented is a historical third-round state; R7 now implements general AST translation. R6's statement that no textual term parser was implemented remains true, and R7 adds no textual formula parser either.

The current program-artifact division is:

| Artifact | Current role |
|---|---|
| R3 base verifier | Finite verification of windows, strata, sample terms, and fixed XOR |
| R6 nested-term verifier | Finite comparison of direct term values with R4 flattening relations |
| R7 first-order translator | Actual translation of general base/expanded formula ASTs into pure Presburger ASTs |
| Complete-theory decision software | Still unimplemented; separately connecting and validating a Presburger solver would be required |

Including this report, the directory contains ten research Markdown documents and three verifier source files. R5 remains the end-to-end audit entry point, R6 the nested-term reproduction supplement, and this file the current entry for general formula-translation implementation. No historical file was retroactively edited.

Later descriptions of software capability must state both that **general AST translation is implemented** and that **Presburger solving and truth decision are not**, rather than retaining only one half.

### 10. Final Round 7 registration

**New deliverables:** a self-contained general first-order formula-AST translator and this bilingual report.

**Implementation verdict:** `R7_FIRST_ORDER_AST_TRANSLATION_PASS`. All 36 structural translations and their determinism, capture-avoidance, and free-variable checks passed; all three sentence translations and 978 quantifier-free semantic comparisons passed; all 14 classes of malformed input were rejected; and three full self-tests produced identical output.

**Theoretical state:** both restricted L3 closure verdicts remain with unchanged grounds; this round is not a new mathematical closure event.

**Remaining boundaries:** no textual parser, Presburger solver, sentence-truth decision, Lean formalization, or external independent review is supplied; finite semantic tests do not replace universal proofs.

**Round decision:** registered as `R7_TRANSLATION_COMPLETE_STOP`. If complete decision software is wanted later, solver integration must be independently specified and accepted as its own target; Round 8 does not start automatically.
