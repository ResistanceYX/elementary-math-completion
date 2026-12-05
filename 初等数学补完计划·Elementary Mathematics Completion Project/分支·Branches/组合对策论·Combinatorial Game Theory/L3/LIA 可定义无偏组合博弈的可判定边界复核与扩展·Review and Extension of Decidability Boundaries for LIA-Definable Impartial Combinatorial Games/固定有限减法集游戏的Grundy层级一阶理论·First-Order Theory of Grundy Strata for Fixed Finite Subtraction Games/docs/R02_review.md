# 第二轮敌对复核与闭合裁决

## 中文版

- **对象**：L3-A-S 及《L3-A-S 完整证明》
- **轮次**：R2
- **日期**：2026-12-05
- **复核方式**：单独的敌对复核流程与独立重算；不冒充外部同行审稿
- **主定理状态**：`PROVED`
- **限定片段裁决**：`L3_A_S_RESTRICTED_CLOSURE_PASS`
- **成果性质**：`REVIEW_AND_EXACTIFICATION_TYPE_CLOSURE__NOT_ORIGINAL`
- **L3-A 整体**：`NOT_CLOSED_BY_THIS_RESULT`
- **B1 冻结评级**：不修改；既有九轮仍只在原范围内保持 L1／L2
- **Lean／外部审稿／复杂度**：均未完成或未声称

### 1. 裁决摘要

《L3-A-S 完整证明》已经给出以下完整链条：
\[
\text{mex 有界性}
\Rightarrow\text{有限窗口搜索终止}
\Rightarrow\text{重复窗口的周期保持}
\Rightarrow\text{层级谓词的双向 Presburger 定义}
\Rightarrow\text{任意一阶公式的真值保持消去}
\Rightarrow\text{固定理论与统一元算法可判定}.
\]
第二轮敌对复核未发现使该链条失效的反例或隐藏量词。按照项目“明确界定的形式理论可判定”的 L3 定义，**L3-A-S 限定片段的逻辑闭合证明通过**。

该裁决只绑定第一轮冻结的结构、语言与语义。由于核心数学由经典周期性与 Presburger 方法直接组成，本成果登记为**复核型、精确化整理型的局部闭合**，不登记为原创学术定理或原创 L3 研究成果。

### 2. 第一轮验收清单逐项核销

| 验收义务 | 结果 | 证据位置 |
|---|---|---|
| 证明有界性并处理空层级 | `PASS` | 完整证明第 2 节；第 6 节空析取；第 11 节 \(S=\{1,3\}\) 的空 \(A_{S,2}\) |
| 从 \(n=M-1\) 搜索并给出终止界 | `PASS` | 第 3 节：\(B+1\) 个窗口，\(b\le M-1+B\)，含 \(M=1\) 的 \(n=0\) |
| 完整写出窗口基例、归纳步和下标 | `PASS` | 第 4 节逐坐标基例及 \(N\le j-M\le j-s<j\) |
| 对任意项与任意一阶公式证明真值保持 | `PASS` | 第 6—7 节，含新鲜变量、任意赋值、存在与全称量词归纳 |
| 明确 Presburger 结构、编码与外部定理 | `PASS` | 第 1、8、9 节：\(\mathfrak P=(\mathbb N,0,1,+,<)\)，有限 AST 与 \(\mathrm{PRES}\) |
| 证明统一算法终止、soundness、completeness | `PASS` | 第 9 节的停机证明与三等价链 |
| 证明固定析取和推论并处理变量 \(k\) | `PASS` | 第 10 节常数公式与有限集合 \(C\) 的外层枚举，两个方向均证 |
| 单独敌对复核范围、归属与禁止推论 | `PASS_INTERNAL` | 本文第 3—6 节；外部独立审稿未进行 |
| 不把局部结果扩张为 L3-A／B1 或学术原创 | `PASS` | 完整证明第 12 节与本文第 6 节 |

### 3. 第二轮敌对攻击记录

| 编号 | 攻击点 | 复核结论 |
|---|---|---|
| B01 | mex 是否可能超过 \(m=|S|\) | 若超过，则输入集合须含 \(0,\ldots,m\) 共 \(m+1\) 个值，与至多 \(m\) 个后继矛盾 |
| B02 | 基例是否恰好覆盖整个窗口 | 写 \(j=N+i\)，\(0\le i<M\)，两个坐标分别为 \(a-M+1+i\) 与 \(b-M+1+i\)，覆盖完整且无负下标 |
| B03 | 归纳步是否有规则尚未开放 | \(j>a\) 蕴含 \(j\ge M\)，故所有 \(s\in S\) 在 \(j\) 与 \(j+p\) 均合法 |
| B04 | 所有 mex 前驱是否满足归纳假设 | \(N\le j-M\le j-s<j\)，逐条规则成立，不只是某一个后继成立 |
| B05 | 从一次周期能否推出 \(q\) 次周期 | 完整证明第 5 节对 \(q\) 归纳，且每次 \(y+qp\ge N\) |
| B06 | 层级定义是否只证了必要性 | 第 6 节分别证明左到右与右到左；周期分支的逆方向由引理 4 闭合 |
| B07 | 前缀与周期分支是否遗漏位置 | 分别处理 \(x<N\) 与 \(x\ge N\)，带余除法给出唯一 \(q,r\) |
| B08 | 空层级是否破坏公式 | 两个空析取统一为 \(x\ne x\)；\(S=\{1,3\}\) 提供实际空层级回归样例 |
| B09 | 任意项与量词赋值是否可能失真 | 第 7 节先证明项值一致，再对公式结构及所有修改赋值使用归纳假设 |
| B10 | 新 \(\exists q\) 是否捕获原变量 | 每次原子出现均使用全公式新鲜变量；量词归纳不重用该名字 |
| B11 | 首次重复前是否可能不停机 | 至多 \((m+1)^M\) 种窗口，考察 \((m+1)^M+1\) 个必重复 |
| B12 | 构造周期表是否还需未知后缀 | \(N+p-1=b-M<b\)，且前缀下标也小于 \(b\)，全部值已算得 |
| B13 | 统一输入是否偷换成规则集量化 | 元算法编码 \(S\)；对象语言只有自然数量词，二者在主定理后再次分隔 |
| B14 | 变量目标 \(k\) 的 XOR 是否漏值 | 外层枚举所有实际可能值组成的有限集合 \(C\)，并用 \(k=\bar c\) 固定分支 |
| B15 | 是否误称完备公理化、复杂度或形式化 | 定理只声称语义理论可判定；未给出有效公理集、效率结论或 Lean 证书 |

本轮未发现新的数学反例。第一轮关于单值重复不足、\(M=1\) 初始窗口和 F1 `finite-depth` 的纠偏均保留，没有被证明文本回滚。

### 4. 独立重算与有限语义检查

第二轮使用与第一轮证书辅助函数分开的直接递推实现，对所有非空 \(S\subseteq\{1,\ldots,7\}\) 共 127 个规则集重新计算：

1. 检查首次重复满足 \(b\le M-1+(m+1)^M\)；
2. 检查两个长度 \(M\) 窗口逐坐标相等；
3. 对 \(N\le j<N+8p+M+5\) 检查 \(g(j+p)=g(j)\)，并额外计算 \(+p\) 个值以保证右端不越界；
4. 检查 \(N+p-1<b\)，确认周期表不依赖未知后缀；
5. 对所有 \(0\le k\le m\) 与覆盖该有限前缀的 \(x\)，双向比较原层级和“有限前缀＋残差类”公式。

全部通过。

固定析取和另外选取五个规则集，分别组成固定一元、二元、三元族；对位置与目标值的 385,088 个有限语义实例，直接比较真实 XOR 与有限真值表公式，包含变量 \(k\) 的外层枚举，全部通过。

这些结果只标为 `FINITE_ERROR_SEEKING_ONLY`。它们不证明无限命题，不扩大规则集范围，也不是授予 L3 的原因；授予依据仍是第 2—10 节的一般证明。

### 5. 为什么这是完整理论判定，而非实例求值

1. 输入不是单个位置，而是该签名下的任意有限一阶句子。
2. 翻译保留所有布尔结构与全称／存在量词，不局限于无数量词或胜负原子。
3. 引理 6 对任意赋值成立，因此量词修改赋值后仍可应用归纳假设。
4. 所有 \(A_{S,k}(t)\) 均被消去，输出是纯 Presburger 句子，而不是另一个含未处理游戏谓词的公式。
5. 算法对任意合法 \((S,\varphi)\) 停机，并满足返回值与原句真值的双向等价。

因此，本结果超过 WinState 或单实例求值；但它仍只覆盖冻结的单结构族，不能扩张成“所有 LIA 游戏共享的某个更强对象语言理论”。

### 6. 正式闭合裁决

**裁决对象：**
\[
\mathfrak M_S=(\mathbb N,0,1,+,<,(A_{S,k})_{0\le k\le |S|}),
\quad S\subseteq\mathbb Z_{>0}\ \text{非空有限}.
\]

**裁决：** `L3_A_S_RESTRICTED_CLOSURE_PASS`。

其准确含义是：

- 对第一轮冻结的一阶语言，\(\operatorname{Th}(\mathfrak M_S)\) 的可判定性已经由一般数学证明建立；
- 统一元层算法 \(D(S,\varphi)\) 的终止性、soundness 与 completeness 已建立；
- 固定有限析取和的 XOR 数值关系也在明确扩展结构中可判定；
- 该结果可登记为项目内“限定 L3 片段闭合证明／闭合复核”，对应用户允许的“补上可补的 L3 部分”目标。

其明确不包含：

- 完整 L3-A、L3-B、L3-C、L3-D 或 B1 的 L3 升级；
- 原创数学定理、三区以上论文或 AI for Math 独立论文成果；
- 外部独立审稿、Lean 证书、实际 Presburger 软件实现或复杂度结论。

若采用任务书中“只能复现已知结果时不登记为原创 L3 新成果”的更严格归属口径，则本成果名称固定为**限定片段闭合复核**，而非“原创 L3 新成果”；这不影响其数学可判定性证明成立。

### 7. 轮次控制与后续建议

L3-A-S 的预定第二轮证明目标已经完成。为避免重现无核心成果的轮次扩张，**本轮后停止该主线，不自动开始第三轮，不增加新游戏族或新逻辑算子**。

只有在用户另行授权时，才考虑以下非必需维护工作：把证明纳入教程式补充、制作可复现验证程序、进行 Lean 形式化，或交给外部审稿。任何一项都不改变当前结果的归属与范围。

# Round 2 Adversarial Review and Closure Decision

## English Version

- **Object**: L3-A-S and *Complete Proofs for L3-A-S*
- **Round**: R2
- **Date**: 2026-12-05
- **Review method**: a separate adversarial-review pass and independent recomputation; not represented as external peer review
- **Main theorem status**: `PROVED`
- **Restricted-fragment verdict**: `L3_A_S_RESTRICTED_CLOSURE_PASS`
- **Result type**: `REVIEW_AND_EXACTIFICATION_TYPE_CLOSURE__NOT_ORIGINAL`
- **L3-A as a whole**: `NOT_CLOSED_BY_THIS_RESULT`
- **Frozen B1 rating**: unchanged; the existing nine rounds retain L1/L2 only within their original scope
- **Lean / external review / complexity**: not completed or not claimed

### 1. Decision summary

*Complete Proofs for L3-A-S* supplies the full chain
\[
\text{mex boundedness}
\Rightarrow\text{termination of finite-window search}
\Rightarrow\text{period persistence from a repeated window}
\Rightarrow\text{two-way Presburger definitions of strata}
\Rightarrow\text{truth-preserving elimination for every first-order formula}
\Rightarrow\text{decidability of fixed theories and the uniform meta-algorithm}.
\]
The Round 2 adversarial review found neither a counterexample defeating this chain nor a hidden quantifier. Under the project's L3 definition, “a clearly delimited formal theory is decidable,” **the logical-closure proof for the restricted fragment L3-A-S passes**.

This verdict is tied only to the structure, language, and semantics frozen in Round 1. Because the core mathematics follows directly from classical periodicity and Presburger methods, the result is registered as a **review-type, exactification-type local closure**, not as an original academic theorem or original L3 research result.

### 2. Discharge of the Round 1 acceptance checklist

| Acceptance obligation | Result | Evidence location |
|---|---|---|
| Prove boundedness and handle empty strata | `PASS` | Complete Proofs §2; empty disjunctions in §6; empty \(A_{S,2}\) for \(S=\{1,3\}\) in §11 |
| Search from \(n=M-1\) with a termination bound | `PASS` | §3: \(B+1\) windows, \(b\le M-1+B\), including \(n=0\) for \(M=1\) |
| Write window base cases, induction, and indices in full | `PASS` | §4 coordinatewise base cases and \(N\le j-M\le j-s<j\) |
| Prove truth preservation for arbitrary terms and first-order formulas | `PASS` | §§6–7, including fresh variables, arbitrary assignments, and existential/universal induction |
| Specify the Presburger structure, encoding, and external theorem | `PASS` | §§1, 8, 9: \(\mathfrak P=(\mathbb N,0,1,+,<)\), finite ASTs, and \(\mathrm{PRES}\) |
| Prove termination, soundness, and completeness of the uniform algorithm | `PASS` | Halting proof and three-equivalence chain in §9 |
| Prove the fixed disjunctive-sum corollary, including variable \(k\) | `PASS` | Constant formula and outer enumeration of the finite set \(C\) in §10, with both directions proved |
| Conduct a separate adversarial review of scope, attribution, and forbidden consequences | `PASS_INTERNAL` | §§3–6 below; no external independent refereeing |
| Do not extend the local result to L3-A/B1 or academic originality | `PASS` | Complete Proofs §12 and §6 below |

### 3. Round 2 adversarial-attack log

| ID | Attack | Review conclusion |
|---|---|---|
| B01 | Can mex exceed \(m=|S|\)? | If so, its input would contain all \(m+1\) values \(0,\ldots,m\), contradicting at most \(m\) successors |
| B02 | Do the base cases cover exactly the full window? | Writing \(j=N+i\), \(0\le i<M\), gives coordinates \(a-M+1+i\) and \(b-M+1+i\), with complete coverage and no negative index |
| B03 | Could a rule remain unavailable in the induction step? | \(j>a\) implies \(j\ge M\), so every \(s\in S\) is legal at both \(j\) and \(j+p\) |
| B04 | Does every mex predecessor satisfy the induction hypothesis? | \(N\le j-M\le j-s<j\); equality holds rule by rule, not merely for one successor |
| B05 | Does one period imply \(q\) iterations? | Complete Proofs §5 inducts on \(q\), with \(y+qp\ge N\) at every step |
| B06 | Is only necessity proved for the stratum definition? | §6 proves both left-to-right and right-to-left; Lemma 4 closes the converse for periodic branches |
| B07 | Do prefix and periodic branches omit positions? | They handle \(x<N\) and \(x\ge N\), and division with remainder gives unique \(q,r\) |
| B08 | Does an empty stratum break the formula? | Two empty disjunctions become \(x\ne x\); \(S=\{1,3\}\) supplies an actual empty-stratum regression example |
| B09 | Can arbitrary terms or quantified assignments lose truth? | §7 first proves term values agree, then applies structural induction and the induction hypothesis to every modified assignment |
| B10 | Can a new \(\exists q\) capture an original variable? | Every atomic occurrence uses a variable fresh for the whole formula; quantifier induction never reuses that name |
| B11 | Can search fail to stop before the first repetition? | At most \((m+1)^M\) windows exist, so \((m+1)^M+1\) inspected windows force a repetition |
| B12 | Does constructing the period table require an unknown suffix? | \(N+p-1=b-M<b\), and prefix indices are also below \(b\), so every value is already computed |
| B13 | Does uniform input become ruleset quantification? | The meta-algorithm encodes \(S\); the object language quantifies only over naturals, separated again after the main theorem |
| B14 | Does variable target \(k\) omit XOR values? | An outer disjunction enumerates the finite set \(C\) of all actual possible values and fixes each branch with \(k=\bar c\) |
| B15 | Are complete axiomatization, complexity, or formalization misclaimed? | The theorem claims only decidability of a semantic theory; no effective axiom set, efficiency conclusion, or Lean certificate is supplied |

No new mathematical counterexample was found this round. The Round 1 corrections concerning insufficient single-value repetition, the initial window for \(M=1\), and F1 `finite-depth` all remain in force and were not rolled back by the proof text.

### 4. Independent recomputation and finite semantic checks

Round 2 used a direct recurrence implementation separate from the Round 1 certificate helper, recomputing all 127 nonempty rulesets \(S\subseteq\{1,\ldots,7\}\):

1. check that the first repetition satisfies \(b\le M-1+(m+1)^M\);
2. check coordinatewise equality of the two length-\(M\) windows;
3. check \(g(j+p)=g(j)\) for \(N\le j<N+8p+M+5\), computing an additional \(+p\) values so the right side never exceeds the table;
4. check \(N+p-1<b\), confirming that the period table needs no unknown suffix;
5. for every \(0\le k\le m\) and every \(x\) covering that finite prefix, compare in both directions the original stratum and the “finite prefix + residue classes” formula.

All checks passed.

For fixed disjunctive sums, five rulesets were selected and assembled into fixed unary, binary, and ternary families. Across 385,088 finite semantic instances of positions and target values, actual XOR was compared directly with the finite truth-table formula, including the outer enumeration for variable \(k\). All checks passed.

These results are labeled `FINITE_ERROR_SEEKING_ONLY`. They prove no infinite statement, enlarge no ruleset scope, and are not the reason for granting L3; the verdict rests on the general proofs in Sections 2–10 of the proof document.

### 5. Why this decides a complete theory rather than evaluating instances

1. The input is an arbitrary finite first-order sentence in the signature, not a single position.
2. The translation preserves every Boolean connective and every universal/existential quantifier; it is not restricted to quantifier-free or winning-state atoms.
3. Lemma 6 holds for every assignment, so the induction hypothesis remains applicable after a quantifier modifies an assignment.
4. Every \(A_{S,k}(t)\) is eliminated, producing a pure Presburger sentence rather than another formula with unprocessed game predicates.
5. The algorithm halts on every legal \((S,\varphi)\) and satisfies a two-way equivalence between its return value and the truth of the original sentence.

Thus the result exceeds WinState or single-instance evaluation. It still covers only the frozen single-structure family and cannot be enlarged into “one stronger object-language theory shared by all LIA games.”

### 6. Formal closure decision

**Object of the verdict:**
\[
\mathfrak M_S=(\mathbb N,0,1,+,<,(A_{S,k})_{0\le k\le |S|}),
\quad S\subseteq\mathbb Z_{>0}\ \text{nonempty and finite}.
\]

**Verdict:** `L3_A_S_RESTRICTED_CLOSURE_PASS`.

Its exact meaning is:

- for the first-order language frozen in Round 1, decidability of \(\operatorname{Th}(\mathfrak M_S)\) has been established by a general mathematical proof;
- termination, soundness, and completeness of the uniform meta-level algorithm \(D(S,\varphi)\) have been established;
- XOR numerical relations for fixed finite disjunctive sums are also decidable in the explicitly expanded structure;
- the result may be registered project-internally as a “restricted L3-fragment closure proof/audit,” corresponding to the user's permitted goal of “completing an L3 part that can be completed.”

It expressly excludes:

- any L3 upgrade for all of L3-A, L3-B, L3-C, L3-D, or B1;
- an original mathematical theorem, a Q3-or-better paper, or an independent AI for Math paper;
- external independent review, a Lean certificate, an actual Presburger software implementation, or a complexity result.

Under the brief's stricter attribution rule that a reconstruction of known results must not be registered as an original new L3 result, the fixed name of this result is **restricted-fragment closure audit**, not “original new L3 result.” This does not affect the validity of its mathematical decidability proof.

### 7. Round control and follow-up recommendation

The scheduled Round 2 proof target for L3-A-S is complete. To avoid reproducing uncontrolled round growth without a core result, **the main line stops after this round; Round 3 does not start automatically, and no new game family or logical operator is added**.

Only with separate user authorization would the following nonessential maintenance be considered: incorporating the proof as a tutorial supplement, producing reproducible verification software, performing Lean formalization, or seeking external review. None would change the attribution or scope of the present result.

