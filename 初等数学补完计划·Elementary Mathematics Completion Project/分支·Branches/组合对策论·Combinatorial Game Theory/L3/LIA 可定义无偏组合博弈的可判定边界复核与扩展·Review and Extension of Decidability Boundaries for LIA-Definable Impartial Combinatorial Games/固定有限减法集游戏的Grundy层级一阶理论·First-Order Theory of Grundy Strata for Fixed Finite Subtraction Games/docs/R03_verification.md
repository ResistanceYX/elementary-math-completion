# 第三轮验证与最终登记

## 中文版

- **对象**：L3-A-S 固定有限减法集游戏的 Grundy 层级一阶理论
- **轮次**：R3
- **日期**：2026-12-05
- **本轮范围**：独立可复现有限验证、回归检查、最终登记；不扩大理论
- **数学证明状态**：`PROVED`，依据第二轮完整证明
- **有限验证状态**：`REPRODUCIBLE_FINITE_VERIFICATION_PASS`
- **限定片段裁决**：`L3_A_S_RESTRICTED_CLOSURE_PASS`
- **成果归属**：复核型、精确化整理型、非原创
- **L3-A 整体与 B1**：均不因本结果升级
- **主线状态**：`COMPLETE_STOP`

### 1. 第三轮交付物

1. 《L3-A-S 有限验证器》：仅使用 Python 标准库的可执行文本源码，支持完整自测与单规则集证书查询。
2. 本报告：记录实际测试数量、命令、摘要值、修复记录、证据边界和最终项目状态。
3. 第二轮《L3-A-S 完整证明》与《第二轮敌对复核与闭合裁决》继续是一般数学证明和评级依据；第三轮程序没有取代它们。

### 2. 验证器实际覆盖与明确不覆盖

| 验证器覆盖 | 验证器不覆盖 |
|---|---|
| 非空有限正整数规则集的严格递增编码检查 | 无限、非正、重复或未排序规则编码的接受 |
| 按需计算 Grundy 有限前缀 | 一次计算完整无限序列 |
| 从 \(n=M-1\) 起寻找第一次重复窗口，含 \(M=1\) 的 \(n=0\) | 对一般自动序列或一般 LIA 游戏寻找周期 |
| 检查 \(b\le M-1+(m+1)^M\)、窗口相等和 \(N,p\) 偏移 | 证明所有合法输入的一般定理 |
| 在有限 horizons 上检查 \(g(j+p)=g(j)\) | 把有限周期检查当成无限周期证明 |
| 双向比较原 Grundy 层级与有限前缀＋残差类公式 | 任意一阶公式语法树的完整翻译器 |
| 在样例项 \(t=x+y+1\) 上检查谓词替换语义 | 一般项替换、变量捕获和量词归纳的软件验证 |
| 固定一元、二元、三元规则族的 XOR 真值表，含变量 \(k\) | 可变堆数、堆列表量化或耦合移动 |
| 非法输入、无参数及冲突选项的拒绝 | Presburger 求解器、Lean 形式化或复杂度分析 |

因此，验证器是**独立有限排错工具**，不是完整理论判定软件。完整理论的可判定性来自第二轮关于所有句子的数学证明。

### 3. 可复现运行方式

环境：Python 3.10 或更高版本，仅标准库；本次在 Python 3.12 环境执行。`.txt` 扩展名不妨碍由 Python 解释器直接运行。

在 `L3逻辑闭合·Logical Closure` 目录执行：

```bash
python3 "验证·Verification/L3-A-S有限验证器·Finite Verifier.txt" --self-test
python3 "验证·Verification/L3-A-S有限验证器·Finite Verifier.txt" --ruleset 1,3
```

验证器源码 SHA-256：

```text
c49fd62b0a7fe0ea3ed9438cd8b4909aba3bc787729462aceb9611558f830f5d
```

完整自测连续运行两次，输出逐字节一致。自测 JSON 的 SHA-256 为：

```text
3a6226b074aa07bbd3bb89901749f9e28b4fbd150508ab43d70332b4c4d8d829
```

这些摘要用于识别本轮实际运行的源码与输出，不构成外部签名或安全审计。

### 4. 实际自测结果

| 项目 | 实际结果 |
|---|---:|
| 总体状态 | `PASS` |
| 验证器版本 | `R3.0` |
| 非空 \(S\subseteq\{1,\ldots,7\}\) | 127 个，全部通过 |
| 周期等式有限检查 | 9,427 次 |
| 原层级与翻译公式成员对照 | 42,882 次 |
| 手算回归样例 | 3 个，全部通过 |
| 任意项 \(t=x+y+1\) 检查 | 448 次 |
| 非法编码拒绝 | 6 类，全部拒绝 |
| 固定 XOR 常数／变量 \(k\) 语义检查 | 385,088 次 |
| 样本中最大观察 \(N\) | 8 |
| 样本中最大观察 \(p\) | 22 |
| 一般一阶公式翻译器 | `false`，未实现 |
| Presburger 求解器 | `false`，未实现 |
| Lean 形式化 | `false`，未实现 |

所有周期与成员检查均在显式有限区间内完成；区间额外计算 \(p\) 项，确保被检查的 \(j+p\) 不越界。

### 5. 单规则集查询回归

对 `S={1,3}`，验证器返回：

- \(M=3,m=2,B=27\)；
- 第一次重复窗口端点为 \(a=2,b=4\)；
- 证书 \(N=0,p=2\)；
- \(P_0=P_1=P_2=\varnothing\)；
- \(R_0=\{0\}\)、\(R_1=\{1\}\)、\(R_2=\varnothing\)；
- 空层级为 \(A_{S,2}\)；
- 在 \(0\le x\le24\) 上完成 75 次成员检查，在 \(0\le j\le24\) 上完成 25 次周期检查，全部通过。

这与手算序列 \(0,1,0,1,\ldots\) 及偶数／奇数层级解释一致。

### 6. 第三轮修复记录

自测器初版在回归样例中，直接把“第一次重复窗口出现时已经计算的短前缀”与六项预期序列比较。对于 \(S=\{1\}\)，首次重复在 \(b=2\)，此时只有三项，因而该测试写法不成立。

已修复为：证书仍在第一次重复时返回，六项回归序列则由独立的 `compute_upto(S,5)` 另行计算。修复后完整自测、单规则集查询、非法输入及确定性重跑全部通过。该问题只存在于测试代码，不影响第二轮窗口证明、证书偏移或闭合裁决。

### 7. 证据边界

1. 有限测试可能发现错误，但不能证明对所有自然数和所有有限规则集成立。
2. 测试覆盖与第二轮证明使用分开的直接递推实现，增强排错价值，但仍不是外部独立审稿。
3. 程序没有解析或判定任意一阶句子，没有实现 Presburger 算法，也没有生成 Lean 证书。
4. 不报告运行时间复杂度、多项式性、实际效率或最优性。
5. 第二轮的一般证明仍是 `L3_A_S_RESTRICTED_CLOSURE_PASS` 的唯一数学依据；测试数量不是评级依据。
6. 公开未检出同题不改变本成果的非原创归属。

### 8. 最终项目登记

**登记名称**：L3-A-S——固定有限减法集游戏的 Grundy 层级一阶理论。

**数学结论**：对第一轮冻结的一阶语言，\(\operatorname{Th}(\mathfrak M_S)\) 可判定；统一元算法 \(D(S,\varphi)\) 对所有合法输入停机，并返回与原结构句子真值一致的布尔答案。

**项目结论**：限定片段 L3 逻辑闭合证明通过，性质为复核型、精确化整理型、非原创。

**验证结论**：独立有限验证器可复现运行，全部自测通过；它不是完整理论软件。

**禁止扩张**：不升级为完整 L3-A、B1 L3、原创论文成果、一般 LIA 游戏结论、可变堆数结论或复杂度结论。

**轮次裁决**：预定 L3-A-S 目标已在第二、三轮完成证明与可复现验证。主线登记为 `COMPLETE_STOP`；不再自动开展第四轮。后续只有在用户明确指定新目标时才重新立项，不沿用本轮范围悄然扩张。

# Round 3 Verification and Final Registration

## English Version

- **Object**: L3-A-S, the first-order theory of Grundy strata for games with a fixed finite subtraction set
- **Round**: R3
- **Date**: 2026-12-05
- **Round scope**: independent reproducible finite verification, regression checks, and final registration; no theoretical enlargement
- **Mathematical proof status**: `PROVED`, based on the complete Round 2 proof
- **Finite-verification status**: `REPRODUCIBLE_FINITE_VERIFICATION_PASS`
- **Restricted-fragment verdict**: `L3_A_S_RESTRICTED_CLOSURE_PASS`
- **Attribution**: review-type, exactification-type, and non-original
- **L3-A as a whole and B1**: neither is upgraded by this result
- **Main-line status**: `COMPLETE_STOP`

### 1. Round 3 deliverables

1. *L3-A-S Finite Verifier*: executable text source using only the Python standard library, supporting the complete self-test and certificate queries for individual rulesets.
2. This report: records actual test counts, commands, digests, a repair record, evidentiary boundaries, and the final project status.
3. Round 2's *Complete Proofs for L3-A-S* and *Round 2 Adversarial Review and Closure Decision* remain the general mathematical proof and rating basis; the Round 3 program does not replace them.

### 2. What the verifier does and does not cover

| Verifier coverage | Explicit non-coverage |
|---|---|
| Strictly increasing encodings of nonempty finite positive-integer rulesets | Accepting infinite, nonpositive, duplicate, or unsorted ruleset encodings |
| On-demand computation of finite Grundy prefixes | Computing an entire infinite sequence at once |
| First-repeated-window search from \(n=M-1\), including \(n=0\) for \(M=1\) | Period search for general automatic sequences or general LIA games |
| Checks of \(b\le M-1+(m+1)^M\), window equality, and the \(N,p\) offsets | Proving the general theorem for all legal inputs |
| Finite-horizon checks of \(g(j+p)=g(j)\) | Treating finite period checks as an infinite-period proof |
| Two-way comparison of original Grundy strata with finite-prefix + residue formulas | A complete translator for arbitrary first-order syntax trees |
| Predicate-replacement semantics on sample terms \(t=x+y+1\) | Software verification of general term substitution, variable capture, or quantifier induction |
| XOR truth tables for fixed unary, binary, and ternary families, including variable \(k\) | Variable heap counts, heap-list quantification, or coupled moves |
| Rejection of malformed inputs, missing arguments, and conflicting options | A Presburger solver, Lean formalization, or complexity analysis |

The verifier is therefore an **independent finite error-seeking tool**, not software deciding the complete theory. Decidability of the complete theory comes from the Round 2 mathematical proof covering every sentence.

### 3. Reproducible execution

Environment: Python 3.10 or later, standard library only; this run used Python 3.12. The `.txt` extension does not prevent direct execution by the Python interpreter.

From the `L3逻辑闭合·Logical Closure` directory, run:

```bash
python3 "验证·Verification/L3-A-S有限验证器·Finite Verifier.txt" --self-test
python3 "验证·Verification/L3-A-S有限验证器·Finite Verifier.txt" --ruleset 1,3
```

Verifier-source SHA-256:

```text
c49fd62b0a7fe0ea3ed9438cd8b4909aba3bc787729462aceb9611558f830f5d
```

Two consecutive full self-tests produced byte-identical output. The self-test JSON has SHA-256:

```text
3a6226b074aa07bbd3bb89901749f9e28b4fbd150508ab43d70332b4c4d8d829
```

These digests identify the source and output actually used in this round; they are neither an external signature nor a security audit.

### 4. Actual self-test results

| Item | Actual result |
|---|---:|
| Overall status | `PASS` |
| Validator version | `R3.0` |
| Nonempty \(S\subseteq\{1,\ldots,7\}\) | 127, all passed |
| Finite period-equality checks | 9,427 |
| Original-stratum versus translated-membership comparisons | 42,882 |
| Hand-computed regression examples | 3, all passed |
| Arbitrary-term checks for \(t=x+y+1\) | 448 |
| Malformed-encoding rejection | 6 classes, all rejected |
| Fixed XOR constant-/variable-\(k\) semantic checks | 385,088 |
| Maximum observed \(N\) in the sample | 8 |
| Maximum observed \(p\) in the sample | 22 |
| General first-order formula translator | `false`, not implemented |
| Presburger solver | `false`, not implemented |
| Lean formalization | `false`, not implemented |

Every period and membership check was performed on an explicit finite interval. The interval computation included an additional \(p\) values so that every checked \(j+p\) remained within the table.

### 5. Single-ruleset query regression

For `S={1,3}`, the verifier returned:

- \(M=3,m=2,B=27\);
- first repeated-window endpoints \(a=2,b=4\);
- certificate \(N=0,p=2\);
- \(P_0=P_1=P_2=\varnothing\);
- \(R_0=\{0\}\), \(R_1=\{1\}\), and \(R_2=\varnothing\);
- empty stratum \(A_{S,2}\);
- 75 membership checks on \(0\le x\le24\) and 25 period checks on \(0\le j\le24\), all passing.

This agrees with the hand-computed sequence \(0,1,0,1,\ldots\) and its even/odd stratum interpretation.

### 6. Round 3 repair record

In the first test-harness version, a regression example directly compared the short prefix already computed when the first repeated window appeared against a six-term expected sequence. For \(S=\{1\}\), the first repetition occurs at \(b=2\), when only three terms exist, so that test formulation was invalid.

The repair keeps certificate return at the first repetition, while the six-term regression sequence is computed separately by independent `compute_upto(S,5)`. After the repair, the full self-test, single-ruleset query, malformed-input checks, and deterministic rerun all passed. The issue existed only in the test code and did not affect the Round 2 window proof, certificate offsets, or closure decision.

### 7. Evidentiary boundaries

1. Finite tests can reveal errors but cannot prove statements for every natural and every finite ruleset.
2. The tests use a direct recurrence implementation separate from the Round 2 proof-checking calculations, improving error-seeking value without becoming external independent review.
3. The program neither parses nor decides arbitrary first-order sentences, implements no Presburger algorithm, and generates no Lean certificate.
4. No runtime complexity, polynomiality, practical efficiency, or optimality is reported.
5. The Round 2 general proof remains the sole mathematical basis for `L3_A_S_RESTRICTED_CLOSURE_PASS`; test counts are not a rating basis.
6. Failure to find the exact proposition in public project searches does not change the result's non-original attribution.

### 8. Final project registration

**Registered name**: L3-A-S—the first-order theory of Grundy strata for games with a fixed finite subtraction set.

**Mathematical conclusion**: for the first-order language frozen in Round 1, \(\operatorname{Th}(\mathfrak M_S)\) is decidable; the uniform meta-algorithm \(D(S,\varphi)\) halts on every legal input and returns a Boolean answer agreeing with sentence truth in the original structure.

**Project conclusion**: the restricted-fragment L3 logical-closure proof passes, with review-type, exactification-type, non-original attribution.

**Verification conclusion**: the independent finite verifier runs reproducibly and every self-test passes; it is not complete-theory software.

**Forbidden extensions**: no upgrade to all of L3-A, B1 L3, an original paper result, general LIA games, variable heap counts, or complexity claims.

**Round decision**: the scheduled L3-A-S targets were completed through proof in Round 2 and reproducible verification in Round 3. The main line is registered as `COMPLETE_STOP`; Round 4 does not start automatically. Any later work requires a separately specified user goal and must not silently enlarge this round's scope.

