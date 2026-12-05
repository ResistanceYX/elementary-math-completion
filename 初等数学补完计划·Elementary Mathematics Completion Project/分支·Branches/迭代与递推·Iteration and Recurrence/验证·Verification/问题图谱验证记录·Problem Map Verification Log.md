# 问题图谱验证记录·Problem Map Verification Log

## 中文版

### 0. 验证对象与结论

- **轮次**：B2《迭代与递推》第 8 轮。
- **正文**：[《问题图谱与研究边界》](../专著·Treatise/问题图谱与研究边界·Problem%20Map%20and%20Research%20Boundaries.md)。
- **程序**：[《问题图谱独立验算》](问题图谱独立验算·Problem%20Map%20Independent%20Checks.py)。
- **共享文献**：[《专著与原始文献》](../专著与原始文献·Monographs%20and%20Primary%20Sources.md) v0.8，实质修订 §§5—6 及后续使用规则。
- **源目录实际结论**：完成下述数学回读和测试装置修复后，程序从头完整运行，全部断言通过。中英文各登记 12 个七字段问题单元，D8-P1—D8-P9、M8-1—M8-4 和 R8-1—R8-12 均同步就位；双语公式多重集合、Pandoc 解析、HTML 表形、本地链接和保护基线通过。所有有限计算保持 `FINITE_COMPUTED local`，不替代一般证明，不重现外部超级计算，不解决原始 Collatz，也不授予 B2 整支 L1／L2／L3／L4。

### 1. 独立性与覆盖范围

| 对象 | 被测实现 | 独立参照或交叉检查 | 实际范围 |
|---|---|---|---|
| 七字段登记表 | 逐行解析中英文 Markdown，检查编号、八列非空和日期 | 程序另行检查 D8-P1—D8-P9、M8-1—M8-4、状态标签及边界词；不从表生成数学预期答案 | 每种语言 P01—P12 共 12 行，核查日期均为 2026-12-05 |
| 显式有限函数图 | 字典记录最早下标，预登记初态；周期公式求第 \(k\) 项 | 不使用字典的列表嵌套扫描；逐步求值和有限可达参照 | \(N=1,2,3,4\) 的 288 个映射、1,114 个起点、4,356 个可达端点对、13,168 次第 \(k\) 项检查 |
| 紧凑函数图 | PATH 中点递归 | 显式首次重复可达算法；另含固定负例和不同深度比较 | 一、二比特全部函数图及八个三比特选定图，共 268 图、4,624 个端点对；只核可达等价，不证 PSPACE 困难性 |
| 精确与模递推 | 逐步 Fibonacci、快速倍增、二阶矩阵模幂 | 三种实现交叉比较；另检查整数上下界和模重复不等于整数重复 | \(F_0,\ldots,F_{500}\)；9 个指标乘 5 个模数的 45 组矩阵／倍增检查，另 501 个直接模剩余；\(F_{100}\) 位长 69 |
| FRACTRAN 二计数器模拟 | `Fraction` 精确分数、有序分支和状态编码 \(2^a3^bq_i\) | 独立机器状态转移逐同步步比较；反转条件减法分支作必须失败的负例 | 七步加法／清零／停机例，终态 2,673；R8-7 的 99、42；100 步循环只作截断负边界 |
| Goodstein 有限前缀 | 遗传项、底数替换、CNF 序数元组与独立比较器 | 每步重新求整数值，并分别比较换底后的相等性和减 1 后的严格下降 | 数值前缀 \([4,26,41,60,83,109]\)，五次序数严格下降；不推出全称终止或 PA 不可证 |
| 原始 Collatz | 原始 \(C\) 与合并奇偶步的 \(T\) 两种任意精度整数实现 | 同范围双实现均实际到 1；另核 27 的 111 步和峰值 9,232 | 所有 \(1\le n<100000\)，共 99,999 个起点；原始转移总计 10,753,712，合并转移总计 7,188,863 |

独立性要点：有限图参照不复用字典，PATH 参照不调用 PATH 自身，模递推参照使用独立矩阵乘法，FRACTRAN 参照直接执行机器指令，Goodstein 的数值求值与序数比较分开，Collatz 两实现采用不同转移规则。所有集合均非空并有精确计数。有限通过只覆盖上述实例，不能证明任意参数、无限后缀、外部定理、不可判定归约或开放问题解答。

### 2. 实际程序输出

以下为最终源目录从头重跑的原样输出；此前任何失败运行均不拼入这份通过记录：

```text
registry: 12 units per language; eight nonempty columns including ID and all seven required fields; dates aligned
logical_accounts: D8-P1--D8-P9 and M8-1--M8-4 present; external/open/preprint labels remain distinct
explicit_graphs: 288 maps; 1114 starts; 4356 reachability pairs; 13168 exact kth-value checks
R8-2: (mu,lambda)=(2,3); F^10(0)=4
succinct_graphs: 268 circuit-successor maps; 4624 endpoint pairs; PATH agrees with explicit reachability
R8-4: PATH(0,3,2) true; PATH(0,3,1) false; no hardness claim
exact_recurrences: 501 Fibonacci values by step/doubling; F_100 bit_length=69; input_100 bit_length=7
modular_recurrences: 45 large-index matrix/doubling checks plus 501 direct residues; no integer-period inference
FRACTRAN_counter_simulation: 7 synchronous steps; halt_state=2673; R8-7 values 99 and 42
FRACTRAN_negative_probe: reversed decrement branches rejected; 100-step loop prefix is not an unbounded proof
Goodstein_finite_prefix: [4, 26, 41, 60, 83, 109]; five strict ordinal descents despite numerical growth
Goodstein_boundary: finite prefix supports neither universal termination nor PA-unprovability by itself
Collatz_local: all 1<=n<100000 reached 1 in both implementations; 99999 starts
Collatz_totals: direct_transitions=10753712; combined_transitions=7188863; max_steps=(350, 77031); global_peak=(1570824736, 77671)
Collatz_external_boundary: 2^71 record not rerun; strict n<2^71; 2^75/2^77 remain preprint plans
FINITE_COMPUTED local is separate from PROVED, EXTERNAL_THEOREM, FINITE_COMPUTED external, and PREPRINT_CLAIM.
NO L1/L2/L3/L4 RATING AWARDED / 未授予 L1/L2/L3/L4 级别
ALL ROUND-8 CHECKS PASSED / 第8轮全部检查通过; elapsed_seconds=1.234
```

该次完整运行实测耗时约 1.234 秒。计时只描述本次环境，不是算法复杂度、外部计算成本或性能保证。输出中的 `max_steps=(350, 77031)` 与 `global_peak=(1570824736, 77671)` 是本地范围内的首次达到最大值记录，不替代全称命题；27 的 111 步只是固定习题证书，不是该范围最大值。

### 3. 双语、格式与数学回读

1. 中文和英文各有 14 个三级标题，编号 0—13 一致；每种语言均有 12 行 P01—P12 登记、D8-P1—D8-P9、M8-1—M8-4，以及 12 道习题和 12 份同步解答，编号均为 R8-1—R8-12。
2. 两种语言各有 12 组显示公式和 335 组行内公式。规范化空白后，显示公式与行内公式多重集合分别完全一致；变量、指标、常数和运算没有豁免。Gödel–Rosser 显示公式已移除语言相关的连接词，两种语言使用同一形式。
3. 最终数学回读修正 D8-P9 的过强表述。逐项模拟只给到 1 集合的半判定；若范围内含永不到 1 的起点，扫描可能不终止。现改成：对另给的逐起点有限到 1 证书表，覆盖性和每条轨道合法性可在有限步内判定，完整合法表严格证明有限范围命题。没有把有限范围的真值存在性、证书核验和通用否定算法混为一谈。
4. P08 明确先固定 Goodstein 初始底数 2，再把从任意 \(n>1\) 开始的推广另列，避免把不同量词的命题统称为同一句。D8-P8 已补入中英文，分隔算法不可判定、理论内不可证和带日期的开放状态。
5. D8-P4 的初等 Fibonacci 界现已固定为所有 \(n\ge1\)：下界用 \(F_{n+2}\ge2F_n\) 隔项归纳，上界用 \(F_{n+2}\le2F_{n+1}\) 逐项归纳。初稿把 \(F_{100}\) 位长误写为 79，实际应为 69；正文、解答、程序断言和输出均已更正，输入 100 的位长仍为 7。
6. Tao 摘要的精确符号保留为 \(\operatorname{Col}_{\min}(N)\le f(N)\)，未误写为严格小于；相关散文统一为“不超过／at most”。R8-11 的例子使用对所有正整数 \(N\) 都有实数值且趋于无穷的 \(f(N)=\log\log(N+2)\)，避免原式在 \(N=1\) 的定义缺口。
7. Conway 的 P04 采用 \(k\ge1\)，并明确记录重印推论未另写下界；改用 \(k\ge0\) 只增加 \(n=1\) 的零步平凡情形，不影响不可判定性。P05 保留“\(f(n)\) 无定义时不到达 2 的幂”的条件句，没有把只对有定义值登记的公式静默补成无条件等价。
8. 程序初稿曾把嵌套二阶矩阵误作扁平元组，触发 `TypeError`；现使用完整二维索引并重跑。模周期负例由错误的 \(F_3,F_1\) 改为 \(F_4,F_1\)：二者模 2 相同但整数不同。另删除对大范围最大步数的无依据预期，最终按实跑记录 `(350, 77031)`，没有为符合旧猜测修改事实。
9. Pandoc 对正文和共享文献的 `markdown → native` 解析成功，输出分别为 481,030 和 469,496 字节。正文 HTML 有 8 张表：每种语言的登记表连表头均为 13 行、每行 8 单元格；状态表每行 2 格，账户表和失效矩阵每行 4 格。共享文献 4 张表均每行 3 格。程序通过 AST 解析，项目树未产生 `__pycache__` 或 `.pyc`。
10. 正文有 6 条实际本地链接，均指向存在文件；共享文献没有本地文件链接。本验证记录另含 6 条本地链接，建立后一并复查。中英文失效矩阵各 12 条；没有 `L1_PASS` 或其他评级通过标签。

### 4. 文献与证据记录

共享文献从 v0.7 升至 v0.8，中英文同步修订 Conway、FRACTRAN、Collatz、Goodstein、Gödel–Rosser 和 Paris–Harrington 条目。实际取得并核读指定范围的三份 PDF 记录如下：

| 文件与版本 | 核读范围、页数与大小 | SHA256 |
|---|---|---|
| Conway 1972 的 2010 完整重印 | 重印 pp. 219—222 四页；PDF 五页双页扫描，其中两个跨页影像重复；172,046 字节 | `b8cb28578dd2b125235c827e9b4e37e0a1ef0252c83da62d40551f6885ca9bf2` |
| Kirby–Paris 1982 | Theorem 1、Goodstein 定义、§2 序数说明及不可证证明接口；9 页，474,468 字节 | `4d06fb0fea6453c75967d14e79535b493c6326bb31924a3950757aea1a31dd11` |
| Fernández-Duque–Weiermann 作者稿，arXiv:2004.09110v2 | 摘要、§1、§2 开头及经典过程／PA 独立性说明；231,113 字节 | `5c07012559c8f27487252bc736d7f53fcf9e4842db6cde393586a2d30ebd2a33` |

Conway 的 `PASSAGES` 只属于 2010 重印，不冒充 1972 原页。FRACTRAN 1987 原章页码由 Springer 元数据确定为 4—26，旧 3—27 不再作为同等可靠候选；但只核出版页与摘要，不声称核读原章完整通用性证明。二计数器通用性和无界停机不可判定性在正文中明确列为外部标准定理输入，逐步模拟则由本章自行给出。

Collatz 的外部记录、预印本和密度结果分账：Bařina 2025 登记所有 \(1\le n<2^{71}\) 的外部有限验证，不含端点且本轮未重现；Angeltveit 2026 的 \(2^{75}\)、\(2^{77}\) 是预印本目标或资源估计，不是新纪录；Tao 2022 是对数密度结果，不推出全称到 1。原始猜想的 `OPEN_AS_OF 2026-12-05` 只记录本日检索状态。

施工前共享文献 v0.7 的 SHA256 为 `e095db641a2b3732d05e4cefce27cdabeac54ede97d55f3f28ea579528e64180`，最终 v0.8 为 `c04838e425a246dcf048614f7d20605bd84d50c42bcaf75d8e1197d326d7703f`。这份有意更新的文件单独记录；不可变清单与工作保护清单各含 89 个路径，最终均以 SHA256 复核通过。没有改写 B1 冻结正文、B2 前七轮旧正文、历史日志、章程、登记册或交接文档。

一般证明、精确有限计算、外部定理、外部有限计算、预印本主张和开放状态分别登记。本轮没有浮点轨道实验；有限程序不证明 D8-P1—D8-P9 的全称结论，不独立复证 Conway、二计数器通用性、Kirby–Paris、Gödel–Rosser、Paris–Harrington 或 Tao 的外部结果，也不把本地 \(10^5\) 范围与外部 \(2^{71}\) 范围合并。

### 5. 复跑命令与分层验收边界

从 B2 根目录执行：

```bash
PYTHONDONTWRITEBYTECODE=1 python3 "验证·Verification/问题图谱独立验算·Problem Map Independent Checks.py"

pandoc -f markdown -t native \
  "专著·Treatise/问题图谱与研究边界·Problem Map and Research Boundaries.md" \
  -o /tmp/emcp-b2-r8-treatise.native

pandoc -f markdown -t native \
  "专著与原始文献·Monographs and Primary Sources.md" \
  -o /tmp/emcp-b2-r8-sources.native
```

**预封装分层重构演练已实际完成**：从新的空目录开始，依次覆盖第 1—7 轮正式包及第 8 轮暂定包，B2 恰好重构出 23 份文件，全部与当时源文件逐字节一致。第 2—8 轮程序均从这个实际解压目录复跑通过，末行分别包含 `ALL ROUND-2 CHECKS PASSED` 至 `ALL ROUND-8 CHECKS PASSED`。重构后的 16 份 Markdown 均再次通过 Pandoc 解析；AST 共给出 90 个 `Link` 节点，其中第 2 轮旧正文的两处 `[z^n](A+B)` 是生成函数系数记法而非文件链接，按冻结约束不回改，其余 88 条本地文件链接全部有效。目录未产生 `__pycache__` 或 `.pyc`。

本段记录正式封装前的完整演练，不预写正式包结果。正式 ZIP 生成后仍须另作成员、CRC、逐字节一致性、分层重构与复跑验收；源目录通过和暂定包演练均不替代正式 ZIP 验收。

### 6. 修订记录

- **2026-12-05，B2 第 8 轮，v0.1**：建立本验证记录；登记独立参照、最终真实输出、双语结构与公式检查、D8-P9 有限证书边界修正、Goodstein 量词澄清、Fibonacci 位长与初等归纳界修复、Tao 非严格符号、Conway 步数约定、矩阵和模负例修复、文献版本证据及保护基线。正文 SHA256 为 `6326eb628aef385b0d14d265dc92a9fe179273d9e7c79b16cabd0b5def7ef82d`，程序 SHA256 为 `7265ad06dea838cbeb31d4f9c54aca61e6b2c92d19996a86778cd5d7b77986c0`，共享文献 v0.8 SHA256 为 `c04838e425a246dcf048614f7d20605bd84d50c42bcaf75d8e1197d326d7703f`。

## English Version

### 0. Objects Verified and Outcome

- **Round**: B2, *Iteration and Recurrence*, Round 8.
- **Treatise**: [*Problem Map and Research Boundaries*](../专著·Treatise/问题图谱与研究边界·Problem%20Map%20and%20Research%20Boundaries.md).
- **Program**: [*Problem Map Independent Checks*](问题图谱独立验算·Problem%20Map%20Independent%20Checks.py).
- **Shared bibliography**: [*Monographs and Primary Sources*](../专著与原始文献·Monographs%20and%20Primary%20Sources.md), v0.8, with substantive revisions to §§5–6 and the subsequent usage rules.
- **Actual source-directory outcome**: After the mathematical rereading and test-harness repairs described below, the program reran from the beginning and every assertion passed. Chinese and English each register twelve seven-field problem units; D8-P1–D8-P9, M8-1–M8-4, and R8-1–R8-12 are present synchronously. Bilingual formula multisets, Pandoc parsing, HTML table shapes, local links, and protection baselines passed. Every finite computation remains `FINITE_COMPUTED local`: it replaces no general proof, reproduces no external supercomputer work, solves no original Collatz problem, and awards no branch-wide L1/L2/L3/L4 to B2.

### 1. Independence and Coverage

| Object | Tested implementation | Independent reference or cross-check | Actual range |
|---|---|---|---|
| Seven-field registry | Line-by-line parsing of Chinese and English Markdown, checking identifiers, eight nonempty cells, and dates | Separate program checks for D8-P1–D8-P9, M8-1–M8-4, status labels, and boundary wording; mathematical expected answers are not generated from the table | Twelve rows P01–P12 per language, all checked on 2026-12-05 |
| Explicit finite functional graphs | Dictionary of earliest indices with the initial state preregistered; cycle formula for the \(k\)th value | List-based nested scanning without a dictionary; stepwise evaluation and a finite reachability reference | All 288 maps for \(N=1,2,3,4\), 1,114 starts, 4,356 reachability pairs, and 13,168 exact \(k\)th-value checks |
| Succinct functional graphs | PATH midpoint recursion | Explicit first-repetition reachability, fixed negative examples, and comparisons at different depths | All one- and two-bit functional graphs plus eight selected three-bit graphs: 268 maps and 4,624 endpoint pairs; reachability equivalence only, no PSPACE-hardness proof |
| Exact and modular recurrences | Stepwise Fibonacci, fast doubling, and 2-by-2 modular matrix exponentiation | Three implementations cross-checked; integer bounds and modular repetition without integer repetition checked separately | \(F_0,\ldots,F_{500}\); 45 matrix/doubling checks over nine indices and five moduli, plus 501 direct residues; \(F_{100}\) has bit length 69 |
| FRACTRAN two-counter simulation | Exact `Fraction` arithmetic, ordered branches, and state code \(2^a3^bq_i\) | Independent machine-state transitions compared at every synchronous step; reversed conditional-decrement branches must fail | A seven-step add/clear/halt example ending at 2,673; values 99 and 42 for R8-7; a 100-step loop used only as a truncated negative boundary |
| Goodstein finite prefix | Hereditary terms, base replacement, CNF ordinal tuples, and an independent comparator | Integer reevaluation at each step, equality under base replacement, and strict ordinal descent after subtraction checked separately | Numerical prefix \([4,26,41,60,83,109]\) and five strict ordinal descents; neither universal termination nor PA-unprovability follows |
| Original Collatz | Two arbitrary-precision implementations using the original \(C\) and the combined odd/even map \(T\) | Both implementations actually reach 1 throughout the same range; 27 is separately checked at 111 steps and peak 9,232 | Every \(1\le n<100000\), totaling 99,999 starts; 10,753,712 direct transitions and 7,188,863 combined transitions |

The independence conditions are deliberate: the finite-graph reference does not reuse the dictionary, the PATH reference does not invoke PATH itself, the modular-recurrence reference uses independent matrix multiplication, the FRACTRAN reference directly executes machine instructions, Goodstein integer evaluation is separate from ordinal comparison, and the two Collatz implementations use different transition rules. Every collection is nonempty and exactly counted. Finite passage covers only these instances and proves nothing about arbitrary parameters, infinite suffixes, external theorems, undecidability reductions, or solutions to open problems.

### 2. Actual Program Output

The verbatim output of the final complete source-directory rerun follows. No earlier failed run is spliced into this passing record:

```text
registry: 12 units per language; eight nonempty columns including ID and all seven required fields; dates aligned
logical_accounts: D8-P1--D8-P9 and M8-1--M8-4 present; external/open/preprint labels remain distinct
explicit_graphs: 288 maps; 1114 starts; 4356 reachability pairs; 13168 exact kth-value checks
R8-2: (mu,lambda)=(2,3); F^10(0)=4
succinct_graphs: 268 circuit-successor maps; 4624 endpoint pairs; PATH agrees with explicit reachability
R8-4: PATH(0,3,2) true; PATH(0,3,1) false; no hardness claim
exact_recurrences: 501 Fibonacci values by step/doubling; F_100 bit_length=69; input_100 bit_length=7
modular_recurrences: 45 large-index matrix/doubling checks plus 501 direct residues; no integer-period inference
FRACTRAN_counter_simulation: 7 synchronous steps; halt_state=2673; R8-7 values 99 and 42
FRACTRAN_negative_probe: reversed decrement branches rejected; 100-step loop prefix is not an unbounded proof
Goodstein_finite_prefix: [4, 26, 41, 60, 83, 109]; five strict ordinal descents despite numerical growth
Goodstein_boundary: finite prefix supports neither universal termination nor PA-unprovability by itself
Collatz_local: all 1<=n<100000 reached 1 in both implementations; 99999 starts
Collatz_totals: direct_transitions=10753712; combined_transitions=7188863; max_steps=(350, 77031); global_peak=(1570824736, 77671)
Collatz_external_boundary: 2^71 record not rerun; strict n<2^71; 2^75/2^77 remain preprint plans
FINITE_COMPUTED local is separate from PROVED, EXTERNAL_THEOREM, FINITE_COMPUTED external, and PREPRINT_CLAIM.
NO L1/L2/L3/L4 RATING AWARDED / 未授予 L1/L2/L3/L4 级别
ALL ROUND-8 CHECKS PASSED / 第8轮全部检查通过; elapsed_seconds=1.234
```

The measured elapsed time for this complete run was approximately 1.234 seconds. This timing describes only the present environment and is not a complexity result, an external computation cost, or a performance guarantee. The output values `max_steps=(350, 77031)` and `global_peak=(1570824736, 77671)` record the first starts attaining the local maxima, not a universal statement. The 111 transitions for 27 are a fixed exercise certificate, not the maximum over this range.

### 3. Bilingual, Formatting, and Mathematical Rereading

1. Chinese and English each contain fourteen third-level headings numbered 0–13. Each language has twelve registry rows P01–P12, D8-P1–D8-P9, M8-1–M8-4, and twelve exercises with twelve immediate solutions numbered R8-1–R8-12.
2. Each language has twelve display formulas and 335 inline formulas. After whitespace normalization, the display-formula multisets coincide exactly, as do the inline-formula multisets. Variables, indices, constants, and operations receive no exemption. Language-specific connectives were removed from the Gödel–Rosser display so that both versions use the same formula.
3. Final mathematical rereading corrected an overstatement in D8-P9. Stepwise simulation only semidecides arrival at 1; if a range contains a start that never reaches 1, scanning may fail to halt. The revised proposition says that, given a separate table of finite arrival-at-1 certificates start by start, coverage and validity of every orbit are finitely decidable, and a complete valid table rigorously proves the finite-range proposition. Truth of a fixed finite proposition, certificate checking, and a general negative decision procedure are not conflated.
4. P08 now fixes Goodstein's initial base 2 first and lists the generalization from any \(n>1\) separately, avoiding the pretense that propositions with different quantifiers are one identical sentence. D8-P8 was added in both languages to separate algorithmic undecidability, unprovability in a theory, and date-stamped open status.
5. The elementary Fibonacci bounds in D8-P4 are now fixed for every \(n\ge1\): the lower bound uses \(F_{n+2}\ge2F_n\) by induction on indices of the same parity, while the upper bound uses \(F_{n+2}\le2F_{n+1}\) by ordinary induction. The draft incorrectly gave \(F_{100}\) bit length 79; the actual value is 69. The treatise, solution, program assertion, and output have all been corrected, while the input 100 still has bit length 7.
6. Tao's abstract retains the exact sign \(\operatorname{Col}_{\min}(N)\le f(N)\), not a strict inequality. Related prose uniformly says “at most.” R8-11 uses \(f(N)=\log\log(N+2)\), which is real-valued for every positive integer \(N\) and tends to infinity, avoiding the definition gap of the original expression at \(N=1\).
7. Conway's P04 uses \(k\ge1\) and expressly records that the reprint corollary does not separately state the lower bound. Allowing \(k\ge0\) adds only the trivial zero-step yes-instance \(n=1\) and leaves undecidability unchanged. P05 retains the conditional requirement that no power of 2 be reached when \(f(n)\) is undefined; a formula registered only for defined values is not silently completed into an unconditional equivalence.
8. The program draft treated a nested 2-by-2 matrix as a flat tuple and raised `TypeError`; full two-dimensional indexing is now used and the program rerun. The modular-period negative example changed from the incorrect pair \(F_3,F_1\) to \(F_4,F_1\): the latter agree modulo 2 but differ as integers. An unsupported expectation for the large-range maximum step count was deleted, and the actual result `(350, 77031)` is recorded without altering facts to fit an old guess.
9. Pandoc successfully parsed the treatise and shared bibliography from `markdown` to `native`, producing 481,030 and 469,496 bytes respectively. The treatise HTML contains eight tables: each language's registry, including its header, has thirteen rows with eight cells each; status tables have two cells per row, and account and failure-matrix tables have four. All four bibliography tables have three cells per row. The program passed AST parsing, and neither `__pycache__` nor `.pyc` occurs in the project tree.
10. The treatise contains six actual local links, all resolving to existing files; the shared bibliography has no local-file link. This verification log adds six local links, checked together after its creation. Each language has twelve failure-matrix rows. No `L1_PASS` or other rating-pass label occurs.

### 4. Source and Evidence Record

The shared bibliography advanced from v0.7 to v0.8 with synchronous Chinese and English revisions to the Conway, FRACTRAN, Collatz, Goodstein, Gödel–Rosser, and Paris–Harrington entries. Three PDFs were obtained and checked over the specified ranges:

| File and version | Reading range, pages, and size | SHA256 |
|---|---|---|
| Conway 1972 in the complete 2010 reprint | Four reprint pages, pp. 219–222; five PDF pages of double-page scans, with two spread images duplicated; 172,046 bytes | `b8cb28578dd2b125235c827e9b4e37e0a1ef0252c83da62d40551f6885ca9bf2` |
| Kirby–Paris 1982 | Theorem 1, the Goodstein definition, the ordinal discussion in §2, and the proof interface for unprovability; 9 pages, 474,468 bytes | `4d06fb0fea6453c75967d14e79535b493c6326bb31924a3950757aea1a31dd11` |
| Fernández-Duque–Weiermann author manuscript, arXiv:2004.09110v2 | Abstract, §1, the opening of §2, and the classical-process/PA-independence discussion; 231,113 bytes | `5c07012559c8f27487252bc736d7f53fcf9e4842db6cde393586a2d30ebd2a33` |

Conway's `PASSAGES` label belongs only to the 2010 reprint and is not represented as reading the 1972 original pages. Springer metadata fixes the 1987 FRACTRAN chapter at pp. 4–26, so the old 3–27 candidate is no longer equally reliable; only the publication page and abstract were checked, not the chapter's complete universality proof. Two-counter universality and undecidability of unbounded halting are explicitly listed as external standard-theorem inputs, while the chapter supplies its own stepwise simulation.

Collatz's external record, preprint, and density result remain separate. Bařina 2025 is registered as external finite verification for all \(1\le n<2^{71}\), excluding the endpoint and not reproduced here. Angeltveit 2026's \(2^{75}\) and \(2^{77}\) figures are preprint targets or resource estimates, not new records. Tao 2022 is a logarithmic-density result and does not imply universal arrival at 1. The original conjecture's `OPEN_AS_OF 2026-12-05` records only that day's search status.

The pre-construction v0.7 bibliography SHA256 was `e095db641a2b3732d05e4cefce27cdabeac54ede97d55f3f28ea579528e64180`; final v0.8 is `c04838e425a246dcf048614f7d20605bd84d50c42bcaf75d8e1197d326d7703f`. This intentionally updated file is recorded separately. The immutable and work-protection manifests each contain 89 paths, and both passed final SHA256 verification. No frozen B1 text, old B2 Round-1–7 treatise, historical log, charter, registry, or handover document was rewritten.

General proofs, exact finite computations, external theorems, external finite computations, preprint claims, and open status remain separately registered. This round contains no floating-orbit experiment. The finite program proves none of the universal conclusions D8-P1–D8-P9 and independently re-proves no external result of Conway, two-counter universality, Kirby–Paris, Gödel–Rosser, Paris–Harrington, or Tao. The local \(10^5\) range is not merged with the external \(2^{71}\) range.

### 5. Reproduction Commands and Layered-Acceptance Boundary

Run from the B2 root directory:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 "验证·Verification/问题图谱独立验算·Problem Map Independent Checks.py"

pandoc -f markdown -t native \
  "专著·Treatise/问题图谱与研究边界·Problem Map and Research Boundaries.md" \
  -o /tmp/emcp-b2-r8-treatise.native

pandoc -f markdown -t native \
  "专著与原始文献·Monographs and Primary Sources.md" \
  -o /tmp/emcp-b2-r8-sources.native
```

**The prepackaging layered-reconstruction rehearsal was actually completed**: starting from a new empty directory, the Round-1–7 formal packages and the provisional Round-8 package were overlaid in order. B2 reconstructed exactly 23 files, all byte-identical to the then-current source files. Every Round-2–8 program reran successfully from that actual extraction, with final lines containing `ALL ROUND-2 CHECKS PASSED` through `ALL ROUND-8 CHECKS PASSED`, respectively. All sixteen reconstructed Markdown files passed Pandoc parsing again. The AST yielded 90 `Link` nodes; two occurrences of `[z^n](A+B)` in the frozen Round-2 treatise are generating-function coefficient notation, not file links, and were not retroactively edited. The remaining 88 local file links all resolved. Neither `__pycache__` nor `.pyc` was produced.

This paragraph records the complete rehearsal before formal packaging and does not prewrite the formal-package result. After the formal ZIP is created, its members, CRC values, byte identity, layered reconstruction, and reruns must be checked separately; neither source-directory passage nor the provisional-package rehearsal substitutes for formal ZIP acceptance.

### 6. Revision History

- **5 December 2026, B2 Round 8, v0.1**: Created this verification log. Registered independent references, final actual output, bilingual structure and formula checks, the D8-P9 finite-certificate boundary correction, Goodstein quantifier clarification, the Fibonacci bit-length and elementary-induction repairs, Tao's non-strict sign, Conway's step-count convention, matrix and modular-negative-example repairs, bibliographic version evidence, and the protection baseline. Treatise SHA256: `6326eb628aef385b0d14d265dc92a9fe179273d9e7c79b16cabd0b5def7ef82d`; program SHA256: `7265ad06dea838cbeb31d4f9c54aca61e6b2c92d19996a86778cd5d7b77986c0`; shared bibliography v0.8 SHA256: `c04838e425a246dcf048614f7d20605bd84d50c42bcaf75d8e1197d326d7703f`.
