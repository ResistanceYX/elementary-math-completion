# 迭代谱系验证记录·Iteration Taxonomy Verification Log

## 中文版

### 0. 验证对象与结论

- **轮次**：B2《迭代与递推》第 7 轮。
- **正文**：[《迭代谱系与分类》](../专著·Treatise/迭代谱系与分类·Iteration%20Taxonomy%20and%20Classification.md)。
- **程序**：[《迭代谱系独立验算》](迭代谱系独立验算·Iteration%20Taxonomy%20Independent%20Checks.py)。
- **共享文献**：[《专著与原始文献》](../专著与原始文献·Monographs%20and%20Primary%20Sources.md) v0.7，新增 §1.13。
- **源目录实际结论**：修正测试装置复杂度瓶颈和正文习题索引笔误后，程序从头完整运行，全部断言及限定范围 L1 候选结构检查通过。26 个中英文登记行与程序内独立编码逐字段一致；双语结构、公式多重集合、既有定理回指和 Pandoc 解析通过。所有有限计算与浮点前缀均保持局部证据等级，不替代 D7-P1—D7-P5 的一般证明，不验证外部分析定理，也不授予 B2 整支 L1／L2／L3／L4。

### 1. 独立性与覆盖范围

| 对象 | 被测实现 | 独立参照或交叉检查 | 实际范围 |
|---|---|---|---|
| 登记表与路由 | 程序内独立编码 26 个单元，按坐标派生路由 | 另行解析中英文 Markdown 表，逐行比较区属、八坐标和路由 | I01—I26；区计数 A=2、B=13、C=6、D=1、E=4；另以非周期问题负例拒绝 `CORE_FINITE` |
| 有限函数图 | 字典保存最早下标并预登记初态 | 列表加嵌套扫描，不复用字典实现 | 九状态映射的全部 9 个起点；从 0、6、7 分别为 \((3,3)\)、\((2,3)\)、\((3,3)\) |
| 仿射模映射 | 逐步模运算与首次重复 | 按 \(\gcd(a,m)\) 检查全局纯周期判据，并核对两个固定例 | 1,495 个映射、18,495 个起点；固定例为 \((0,8)\) 与 \((2,1)\) |
| 有限记忆窗口 | Fibonacci 与奇异窗口逐步转移 | 标量递推、窗口转移和首次重复三向对照 | 9,454 个初始状态对、189,080 个 Fibonacci 窗口项；奇异窗口尾长二分检查 |
| 自治化与有限时钟 | 直接非自治轨道、自然数时钟和模 \(p\) 时钟 | 三种投影逐项比较；首次重复另核约化上界 | 240 项投影一致；约化上界 84；固定例正典参数 \((0,42)\) |
| 整数与部分映射 | 后继、折半、到 0 停止的部分轨道 | 位长、严格下降和显式反向整数列表 | 1,001 个后继项；5,001 个折半起点、56,822 次严格下降；501 条部分轨道 |
| 非自治闭式 | 逐步变系数递推 | 加权伸缩公式与阶乘固定例 | 阶乘例至 \(n=30\)；465 个一般有理闭式项 |
| 帐篷网格 | 有理分支函数 | 直接整数分子公式及双实现首次重复 | 分母 1—40 的 860 个非空网格点；分母 1—20 的 230 条有限网格轨道 |
| 有理旋转 | 双分支跳跃公式 | 有理小数部分与整数地板公式；检查最小回返 | 213 个参数—起点组合、2,415 个精确项；最小周期均为 \(q\) |
| 条件压缩与有理缺口 | 精确仿射轨道、残差及有理网格 | 闭式误差、残差界、自映射和成对压缩分别核对 | 66 条轨道、1,122 个闭式／误差检查、1,122 个残差界；140 个网格点、19,600 个有序点对 |
| 有理 Cauchy 与正典接口 | 线性函数、二阶递推和 Josephus 递推 | 加性代入、闭式 \(1+2^n\) 与二进制公式分别对照 | 19,446 组有理加性代入；61 个线性递推项；Josephus \(n=1,\ldots,5000\) |
| 随机核与浮点分界 | 有理分布更新、binary64 与精确实数短前缀 | 独立列向更新公式；机器值与精确轨道舍入值逐步比较 | 25 个有理分布；12 个机器项；首次显示差异在 \(n=2\)，不作实轨道结论 |
| D7-P3—D7-P5 边界 | 精确折半、成对截断模型和常值输出 | 两两不同、有界、公共前缀后分歧及状态／输出分离 | 2,001 个精确折半项；\(N=1,\ldots,100\) 共 5,150 个公共前缀项；1,001 个不同状态对应同一输出 |

独立性要点：程序不从 Markdown 表生成自己的预期答案；Markdown 对账由另一套解析执行。首次重复参照使用列表扫描，帐篷参照直接计算整数分子，旋转参照不调用跳跃分支，非自治递推另算加权伸缩，随机分布另按列向公式生成。所有有限集合均有精确计数或非空断言。有限通过只覆盖上述实例，不能证明任意参数、无限后缀、外部定理或分类穷尽性。

### 2. 实际程序输出

以下为最终源目录从头重跑的原样输出；此前超过 300 秒的部分运行不被采信为通过记录：

```text
registry_units: 26; zone_counts: {'A': 2, 'B': 13, 'C': 6, 'D': 1, 'E': 4}
coordinate_schema: eight fields per unit; all routes compatible; D2--D6 back-references present
unknowns_retained: I24=PENDING_SOURCE; I25=DEFERRED_TO_ROUND8; no current open/preprint claim
negative_route_probe: CORE_FINITE rejects a CLOSED_FORM question
I01_functional_graph: 9 starts checked by two implementations; from_0=(3,3), from_6=(2,3), from_7=(3,3)
I02_I03_affine_modular: 1495 maps and 18495 starts; gcd criterion matched; examples=(0,8),(2,1)
I04_I05_memory_states: 9454 initial pairs; 189080 Fibonacci window terms; singular-tail dichotomy checked
D7-P1_autonomization: 240 direct/augmented/reduced projections agree; reduced_bound=84; canonical=(0,42)
I06_I07_I08_integer_examples: 1001 successor terms; 5001 halving starts and 56822 strict drops; 501 partial orbits
I09_nonautonomous_telescoping: factorial example through n=30; 465 generic exact closed-form terms
I10_tent_grids: 860 nonempty grid points with denominators 1..40; 230 finite-grid orbits
I11_rational_rotation: 213 parameter/start combinations; 2415 exact terms; least period=q throughout
I12_contraction: 66 exact orbits; 1122 closed-form/error checks; 1122 residual bounds
I13_rational_gap: 140 nonempty grid points and 19600 ordered pairs; no universal nonexistence claim from enumeration
I14_rational_Cauchy: 19446 additive substitutions over a nonempty exact grid
I15_I16_canonical_interfaces: 61 linear-recurrence terms; Josephus recurrence/closed form for n=1..5000
I22_stochastic_distributions: 25 rational distributions; row and total mass checks only
I23_float_prefix: 12 machine terms; first float/exact-rational display difference at n=2; no real-orbit conclusion
D7-P3_exact_bounded_nonrepeating: 2001 exact terms; all distinct and bounded
D7-P4_truncation_pairs: N=1..100; 5150 shared prefix terms; later divergence checked
D7-P5_output_state_separation: 1001 distinct states with constant output; no converse inference
FINITE_COMPUTED local and FLOAT_EXPERIMENT remain distinct from GENERAL_PROOF and EXTERNAL_THEOREM.
ALL ASSERTIONS PASSED / 全部断言通过
SCOPED L1 CANDIDATE STRUCTURE CHECKS PASSED / 限定范围 L1 候选结构检查通过
NO L1/L2/L3/L4 RATING AWARDED / 未授予 L1/L2/L3/L4 级别
ALL ROUND-7 CHECKS PASSED / 第7轮全部检查通过
```

该次完整运行实测耗时约 0.792 秒。计时只描述本次环境，不是算法复杂度或性能保证。

### 3. 双语、格式与数学回读

1. 中文和英文各有 12 个三级标题、20 个四级标题；D7-P1—D7-P5、M7-1—M7-3 均按顺序出现，每种语言有 12 道习题和 12 份同步解答，编号均为 R7-1—R7-12。
2. 两种语言各有 8 组显示公式和 156 组行内公式。规范化空白后，显示公式与行内公式多重集合分别完全一致；变量、指标、常数和运算没有豁免。早期摘要中的 152 组行内公式只是旧检查常数，最终检查以当前文件实测的 156 组为准，没有为符合旧数字删改正文。
3. 中英文各识别 26 个登记行，与程序内独立编码逐行对齐；区属、全部八坐标和路由完全一致，区计数为 2、13、6、1、4。规范值表与程序允许值逐坐标作集合相等检查，`SEQUENCE` 和 `ORDERED_REAL` 均保留。
4. 程序列出的 30 个显式 D2—D6 命题或接轨标记均能在对应旧章找到。链接存在不代替假设审查；I24 的 `PENDING_SOURCE` 和 I25 的 `DEFERRED_TO_ROUND8` 不被默认填成现时结论。
5. 中英文失效矩阵各有 13 条，候选审查表各有 7 项。全文没有 `L1_PASS` 或其他通过标签，只形成 26 个冻结单元及其八坐标谱系的 `L1_CANDIDATE`。
6. 数学回读修正 R7-4 的索引与措辞：\(N=3\) 时两轨道只共享前四项 \(0,1,2,3\)，第五项分别为 \(3\) 与 \(4\)。原稿“前五项均相同”和“判断全局终止”均不准确；现改为比较公共有限前缀与全局命运，中英文同步。
7. 首次重复装置在静态回读中补入 `seen = {x0: 0}`，避免一步不动点漏检；另删除只重复计算同一函数值的无效断言。`CORE_FINITE` 现显式要求 `Q == PERIOD`，并加入把该坐标改为 `CLOSED_FORM` 后必须拒绝的负例探针。
8. 首次完整运行超过 300 秒，停在随机核／浮点检查之前。根因是 65 步精确实数 logistic 对照使有理数分子、分母规模爆炸，而不是正文命题被证伪。现将对照保留为变量控制的 12 项，仍实际观察机器轨道与精确轨道的显示差异，再从程序开头完整重跑；没有删除浮点／精确分界测试，也没有把部分输出拼接成通过。
9. Pandoc 对正文和共享文献的 `markdown → native` 解析成功，输出分别为 440,112 和 393,310 字节。另将正文转为 HTML 检查表形：52 个登记表数据行加 2 个表头均为 6 单元格，没有出现 7 单元格误拆；I17 的绝对值竖线未破坏表格。
10. 正文共有 16 个实际本地链接；本验证记录建立后全部可解析。程序使用 AST 解析检查，完整运行时设置 `PYTHONDONTWRITEBYTECODE=1`，项目树未产生 `__pycache__` 或 `.pyc`。

### 4. 文献与证据记录

共享文献从 v0.6 升至 v0.7，中英文同步新增 Elaydi 2005 第 3 版条目、使用规则和修订记录。实际核查范围仅为 Springer 官方出版页的作者、题名、丛书、出版日期和书籍介绍，证据等级为 `META`＋`ABSTRACT／CONTENTS`；没有声称读过全书或具体定理。该书只提供差分方程教材接口及非穷尽性警示，不为八坐标、26 个单元或 L1 候选背书。

施工前共享文献 v0.6 的 SHA256 为 `e5531118698a2d3cb662e45e678fd974c96b2b9dd8f52af9bfd03a75e4dbbc24`，最终 v0.7 为 `e095db641a2b3732d05e4cefce27cdabeac54ede97d55f3f28ea579528e64180`。这份有意更新的文件单独记录；其余不可变清单与工作保护清单各含 80 个路径，最终均以 SHA256 复核通过。没有改写 B1 冻结正文、B2 前六轮旧正文、历史日志、章程、登记册或交接文档。

一般证明、精确有限计算、浮点实验和外部定理分别登记。程序不证明 D7-P1—D7-P5 的全称结论，不验证 Sharkovskii forcing／realization、实数完备性、选择工具或 Hamel 基存在性，不决定 Conway 1972 的待核精确陈述，也不对原始 Collatz 的开放状态作现时断言。

### 5. 复跑命令与分层验收边界

从 B2 根目录执行：

```bash
PYTHONDONTWRITEBYTECODE=1 python3 "验证·Verification/迭代谱系独立验算·Iteration Taxonomy Independent Checks.py"

pandoc -f markdown -t native \
  "专著·Treatise/迭代谱系与分类·Iteration Taxonomy and Classification.md" \
  -o /tmp/emcp-b2-r7-treatise.native

pandoc -f markdown -t native \
  "专著与原始文献·Monographs and Primary Sources.md" \
  -o /tmp/emcp-b2-r7-sources.native
```

本节只记录源目录复跑方法，不以源目录通过替代正式 ZIP 验收。正式增量包仍须另行检查四个成员的完整路径、CRC、与源文件逐字节一致性，并从空目录按第 1—7 轮顺序重构，再从实际解压目录复跑第 2—7 轮程序、解析全部 Markdown 和检查本地链接。上述正式包结果不由本段预写。

### 6. 修订记录

- **2026-12-05，B2 第 7 轮，v0.1**：建立本验证记录；登记独立参照、最终真实输出、双语结构与公式检查、26 行表程对账、R7-4 索引修正、首次重复与路由负例防护、精确实数对照的复杂度修复及保护基线。正文 SHA256 为 `224571133a44b32eae132194ac66d0fd455635cffd100224fce6364d580cd4e7`，程序 SHA256 为 `3039386505180680488ea81e134216ad06fa03804b2ad72e4118f383b0d016c1`，共享文献 v0.7 SHA256 为 `e095db641a2b3732d05e4cefce27cdabeac54ede97d55f3f28ea579528e64180`。

## English Version

### 0. Objects Verified and Outcome

- **Round**: B2, *Iteration and Recurrence*, Round 7.
- **Treatise**: [*Iteration Taxonomy and Classification*](../专著·Treatise/迭代谱系与分类·Iteration%20Taxonomy%20and%20Classification.md).
- **Program**: [*Iteration Taxonomy Independent Checks*](迭代谱系独立验算·Iteration%20Taxonomy%20Independent%20Checks.py).
- **Shared bibliography**: [*Monographs and Primary Sources*](../专著与原始文献·Monographs%20and%20Primary%20Sources.md), v0.7, with the new §1.13.
- **Actual source-directory outcome**: After correction of the test-harness complexity bottleneck and an indexing error in an exercise, the program reran from the beginning and every assertion and scoped L1-candidate structural check passed. The 26 Chinese and 26 English registry rows match the independently encoded program registry field by field. Bilingual structure, formula multisets, prior-theorem back-references, and Pandoc parsing also passed. All finite computations and floating-point prefixes retain their local evidence status. They replace none of the general proofs D7-P1–D7-P5, verify no external analytic theorem, and award no branch-wide L1/L2/L3/L4 to B2.

### 1. Independence and Coverage

| Object | Tested implementation | Independent reference or cross-check | Actual range |
|---|---|---|---|
| Registry and routing | Twenty-six units encoded independently in the program, with routes derived from coordinates | Separate parsing of the Chinese and English Markdown tables and row-wise comparison of zone, eight coordinates, and route | I01–I26; zone counts A=2, B=13, C=6, D=1, E=4; a negative nonperiod-question probe is rejected by `CORE_FINITE` |
| Finite functional graph | Dictionary of earliest indices, with the initial state registered in advance | A list with nested scans that does not reuse the dictionary implementation | All nine starts of a nine-state map; starts 0, 6, and 7 give \((3,3)\), \((2,3)\), and \((3,3)\), respectively |
| Affine modular maps | Stepwise modular arithmetic and first repetition | The global pure-periodicity criterion checked through \(\gcd(a,m)\), plus two fixed examples | 1,495 maps and 18,495 starts; fixed examples \((0,8)\) and \((2,1)\) |
| Finite-memory windows | Stepwise Fibonacci and singular-window transitions | Three-way comparison of scalar recurrence, window transition, and first repetition | 9,454 initial pairs and 189,080 Fibonacci window terms; singular-tail dichotomy checked |
| Autonomization and finite clock | Direct nonautonomous, natural-number-clock, and modulo-\(p\)-clock orbits | Termwise comparison of the three projections and an independent reduced-bound repetition check | 240 projections agree; reduced bound 84; canonical parameters \((0,42)\) for the fixed example |
| Integer and partial maps | Successor, halving, and partial orbits halting at zero | Bit length, strict descent, and explicit reverse integer lists | 1,001 successor terms; 5,001 halving starts and 56,822 strict drops; 501 partial orbits |
| Nonautonomous closed form | Stepwise variable-coefficient recurrence | Weighted telescoping and a fixed factorial example | Factorial example through \(n=30\); 465 generic exact closed-form terms |
| Tent grids | Rational branch function | Direct integer-numerator formulas and first repetition by both implementations | 860 nonempty grid points with denominators 1–40; 230 finite-grid orbits with denominators 1–20 |
| Rational rotations | Two-branch jump formula | Rational fractional part with integer floor; least return time checked | 213 parameter/start combinations and 2,415 exact terms; least period \(q\) throughout |
| Conditional contraction and rational gap | Exact affine orbits, residuals, and a rational grid | Closed-form errors, residual bounds, self-mapping, and pairwise contraction checked separately | 66 orbits, 1,122 closed-form/error checks, and 1,122 residual bounds; 140 grid points and 19,600 ordered pairs |
| Rational Cauchy and canonical interfaces | Linear functions, a second-order recurrence, and the Josephus recurrence | Additive substitutions, the closed form \(1+2^n\), and the binary formula checked separately | 19,446 rational additive substitutions; 61 linear-recurrence terms; Josephus \(n=1,\ldots,5000\) |
| Stochastic kernel and floating-point boundary | Rational distribution updates and short binary64/exact-real prefixes | Independent column-wise update formula; termwise comparison of machine values with rounded exact-orbit values | 25 rational distributions; 12 machine terms; first displayed difference at \(n=2\), with no real-orbit conclusion |
| D7-P3–D7-P5 boundaries | Exact halving, paired truncation models, and constant output | Pairwise distinctness, boundedness, divergence after a common prefix, and state/output separation | 2,001 exact halving terms; 5,150 shared-prefix terms over \(N=1,\ldots,100\); 1,001 distinct states with one output |

The independence conditions are deliberate: the program does not read the Markdown table to generate its own expected answers, and the table audit uses a separate parser. The first-repetition reference uses list scans, the tent reference computes integer numerators directly, the rotation reference does not call the jump branches, the nonautonomous recurrence is independently evaluated by weighted telescoping, and stochastic distributions are generated by a separate column-wise formula. Every finite collection has an exact-count or nonempty assertion. Finite passage covers only the listed instances and proves nothing about arbitrary parameters, infinite suffixes, external theorems, or taxonomic exhaustiveness.

### 2. Actual Program Output

The verbatim output of the final complete source-directory rerun follows. The earlier partial run exceeding 300 seconds is not accepted as a passing record:

```text
registry_units: 26; zone_counts: {'A': 2, 'B': 13, 'C': 6, 'D': 1, 'E': 4}
coordinate_schema: eight fields per unit; all routes compatible; D2--D6 back-references present
unknowns_retained: I24=PENDING_SOURCE; I25=DEFERRED_TO_ROUND8; no current open/preprint claim
negative_route_probe: CORE_FINITE rejects a CLOSED_FORM question
I01_functional_graph: 9 starts checked by two implementations; from_0=(3,3), from_6=(2,3), from_7=(3,3)
I02_I03_affine_modular: 1495 maps and 18495 starts; gcd criterion matched; examples=(0,8),(2,1)
I04_I05_memory_states: 9454 initial pairs; 189080 Fibonacci window terms; singular-tail dichotomy checked
D7-P1_autonomization: 240 direct/augmented/reduced projections agree; reduced_bound=84; canonical=(0,42)
I06_I07_I08_integer_examples: 1001 successor terms; 5001 halving starts and 56822 strict drops; 501 partial orbits
I09_nonautonomous_telescoping: factorial example through n=30; 465 generic exact closed-form terms
I10_tent_grids: 860 nonempty grid points with denominators 1..40; 230 finite-grid orbits
I11_rational_rotation: 213 parameter/start combinations; 2415 exact terms; least period=q throughout
I12_contraction: 66 exact orbits; 1122 closed-form/error checks; 1122 residual bounds
I13_rational_gap: 140 nonempty grid points and 19600 ordered pairs; no universal nonexistence claim from enumeration
I14_rational_Cauchy: 19446 additive substitutions over a nonempty exact grid
I15_I16_canonical_interfaces: 61 linear-recurrence terms; Josephus recurrence/closed form for n=1..5000
I22_stochastic_distributions: 25 rational distributions; row and total mass checks only
I23_float_prefix: 12 machine terms; first float/exact-rational display difference at n=2; no real-orbit conclusion
D7-P3_exact_bounded_nonrepeating: 2001 exact terms; all distinct and bounded
D7-P4_truncation_pairs: N=1..100; 5150 shared prefix terms; later divergence checked
D7-P5_output_state_separation: 1001 distinct states with constant output; no converse inference
FINITE_COMPUTED local and FLOAT_EXPERIMENT remain distinct from GENERAL_PROOF and EXTERNAL_THEOREM.
ALL ASSERTIONS PASSED / 全部断言通过
SCOPED L1 CANDIDATE STRUCTURE CHECKS PASSED / 限定范围 L1 候选结构检查通过
NO L1/L2/L3/L4 RATING AWARDED / 未授予 L1/L2/L3/L4 级别
ALL ROUND-7 CHECKS PASSED / 第7轮全部检查通过
```

The measured elapsed time for this complete run was approximately 0.792 seconds. This timing describes only the present environment and is neither a complexity result nor a performance guarantee.

### 3. Bilingual, Formatting, and Mathematical Rereading

1. Chinese and English each contain 12 third-level and 20 fourth-level headings. D7-P1–D7-P5 and M7-1–M7-3 occur in order, and each language has twelve exercises and twelve synchronous solutions numbered R7-1–R7-12.
2. Each language has eight display formulas and 156 inline formulas. After whitespace normalization, the display-formula multisets coincide exactly, as do the inline-formula multisets. Variables, indices, constants, and operations receive no exemption. The 152-inline figure in an earlier summary was a stale checker constant; final checking uses the measured 156 in the current file, and no text was deleted to fit the old number.
3. Exactly 26 registry rows were recognized in each language and aligned row by row with the independently encoded program registry. Zone, all eight coordinates, and route coincide, with zone counts 2, 13, 6, 1, and 4. Canonical-value tables and program vocabularies satisfy set equality coordinate by coordinate, including `SEQUENCE` and `ORDERED_REAL`.
4. All 30 explicit D2–D6 proposition or junction tokens listed by the program occur in their corresponding prior chapters. Link resolution does not replace hypothesis review. I24's `PENDING_SOURCE` and I25's `DEFERRED_TO_ROUND8` are not filled with current-status defaults.
5. Each language has thirteen failure-matrix rows and seven candidate-checklist rows. No `L1_PASS` or other pass label occurs. The only status is `L1_CANDIDATE` for the 26 frozen units and their eight-coordinate taxonomy.
6. Mathematical rereading corrected indexing and wording in R7-4. For \(N=3\), the orbits share only the first four terms \(0,1,2,3\); their fifth terms are respectively \(3\) and \(4\). The draft statements “the first five terms agree” and “decide global termination” were both inaccurate. Both languages now compare a common finite prefix with global fate.
7. Static rereading added `seen = {x0: 0}` to the first-repetition implementation, preventing a one-step fixed point from being missed. A vacuous assertion that merely recomputed the same function value was removed. `CORE_FINITE` now expressly requires `Q == PERIOD`, with a negative probe requiring rejection after changing that coordinate to `CLOSED_FORM`.
8. The first complete run exceeded 300 seconds and stopped before the stochastic/float check. The cause was the explosive numerator and denominator growth in a 65-step exact-real logistic comparison, not a refutation of a proposition in the treatise. The comparison now retains a variable-controlled twelve-term prefix, still observes an actual displayed difference between the machine orbit and exact orbit, and was rerun from the beginning. The float/exact boundary test was not deleted, and partial output was not spliced into a pass claim.
9. Pandoc successfully parsed the treatise and shared bibliography from `markdown` to `native`, producing 440,112 and 393,310 bytes respectively. An additional HTML table-shape check found exactly six cells in each of the 52 registry body rows and two header rows, with no seven-cell split row. The absolute-value bars in I17 do not break the table.
10. The treatise has sixteen actual local links, all resolving after creation of this verification log. The program passed AST parsing. Complete runs used `PYTHONDONTWRITEBYTECODE=1`, and neither `__pycache__` nor `.pyc` occurs in the project tree.

### 4. Source and Evidence Record

The shared bibliography advanced from v0.6 to v0.7 with synchronous Chinese and English entries for Elaydi's third edition of 2005, usage rules, and revision histories. The actual checking scope is limited to the author, title, series, publication date, and book description on Springer's official publication page, at `META` plus `ABSTRACT／CONTENTS` level. No reading of the whole book or of a particular theorem is claimed. The book serves only as a difference-equations textbook interface and a warning against exhaustiveness; it endorses neither the eight coordinates, the 26 units, nor the L1 candidate.

The pre-construction v0.6 bibliography SHA256 was `e5531118698a2d3cb662e45e678fd974c96b2b9dd8f52af9bfd03a75e4dbbc24`; final v0.7 is `e095db641a2b3732d05e4cefce27cdabeac54ede97d55f3f28ea579528e64180`. This intentionally updated file is recorded separately. The remaining immutable and work-protection manifests each contain eighty paths, and both passed final SHA256 verification. No frozen B1 text, old B2 Round-1–6 treatise, historical log, charter, registry, or handover document was rewritten.

General proofs, exact finite computations, floating-point experiments, and external theorems remain separately registered. The program proves none of the universal conclusions D7-P1–D7-P5, verifies neither Sharkovskii forcing/realization nor real completeness, choice machinery, or Hamel-basis existence, decides no pending precise statement of Conway 1972, and makes no current open-status assertion about the original Collatz problem.

### 5. Reproduction Commands and Layered-Acceptance Boundary

Run from the B2 root directory:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 "验证·Verification/迭代谱系独立验算·Iteration Taxonomy Independent Checks.py"

pandoc -f markdown -t native \
  "专著·Treatise/迭代谱系与分类·Iteration Taxonomy and Classification.md" \
  -o /tmp/emcp-b2-r7-treatise.native

pandoc -f markdown -t native \
  "专著与原始文献·Monographs and Primary Sources.md" \
  -o /tmp/emcp-b2-r7-sources.native
```

This section records only the source-directory reproduction method; source-directory passage is not a substitute for formal ZIP acceptance. The formal increment must separately pass checks of its four full member paths, CRC values, and byte identity with the source files. A fresh directory must then be reconstructed in Round-1 through Round-7 order, followed by reruns of the Round-2 through Round-7 programs from that actual extraction, parsing of every Markdown file, and local-link checks. This paragraph does not prewrite those formal-package results.

### 6. Revision History

- **5 December 2026, B2 Round 7, v0.1**: Created this verification log. Registered independent references, final actual output, bilingual structure and formula checks, 26-row table/program alignment, the R7-4 indexing correction, first-repetition and negative-route guards, the complexity repair for the exact-real comparison, and the protection baseline. Treatise SHA256: `224571133a44b32eae132194ac66d0fd455635cffd100224fce6364d580cd4e7`; program SHA256: `3039386505180680488ea81e134216ad06fa03804b2ad72e4118f383b0d016c1`; shared bibliography v0.7 SHA256: `e095db641a2b3732d05e4cefce27cdabeac54ede97d55f3f28ea579528e64180`.
