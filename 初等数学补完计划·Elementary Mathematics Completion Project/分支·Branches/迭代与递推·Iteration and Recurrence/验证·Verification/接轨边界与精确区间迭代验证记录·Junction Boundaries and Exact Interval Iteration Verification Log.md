# 接轨边界与精确区间迭代验证记录·Junction Boundaries and Exact Interval Iteration Verification Log

## 中文版

### 0. 验证对象与结论

- **轮次**：B2《迭代与递推》第 6 轮。
- **正文**：[《接轨边界与精确区间迭代》](../专著·Treatise/接轨边界与精确区间迭代·Junction%20Boundaries%20and%20Exact%20Interval%20Iteration.md)。
- **程序**：[《接轨边界与精确区间迭代独立验算》](接轨边界与精确区间迭代独立验算·Junction%20Boundaries%20and%20Exact%20Interval%20Iteration%20Independent%20Checks.py)。
- **共享文献**：[《专著与原始文献》](../专著与原始文献·Monographs%20and%20Primary%20Sources.md) v0.6，新增 §4.2。
- **源目录实际结论**：修正下述测试装置问题后，全部非空有限断言通过；双语结构、规范化公式多重集合和 Pandoc 解析通过。所有计算均为 `FINITE_COMPUTED local`，不替代 D6-P1—D6-P7 的一般证明，也不验证 D6-J1—D6-J5 的外部分析与选择工具。

### 1. 独立性与覆盖范围

| 对象 | 被测实现 | 独立参照或交叉检查 | 实际范围 |
|---|---|---|---|
| 有限映射首次重复 | 字典保存最早下标 | 列表加嵌套扫描；逐条转移、最小尾长与最小周期断言 | 四点集合全部 256 个映射、1,024 个起点、2,272 条轨道内转移 |
| 帐篷映射与网格 | 有理分支函数 | 整数分子公式；首次重复另由上述双实现复核 | 分母 1—40 的 860 个网格点；分母 1—25 的 350 条轨道 |
| 有理旋转 | 双分支跳跃公式 | 有理小数部分与整数地板公式；检查最小回返时刻 | 381 个参数—起点组合、10,845 个精确项检查 |
| 蛛网图 | 由轨道逐点生成 \(V_n,W_n\) | 与正文固定顶点列表逐点对照 | 仿射例 6 点、反射例 5 点，共 11 点；无收敛断言 |
| 条件压缩 | 逐步精确仿射轨道 | 直接误差闭式、有限几何和、后验残差分别对照 | 110 条轨道、16,830 个有穷差界、1,870 个残差界 |
| 有理存在性缺口 | 多项式映射与双分支无关的网格 | 因式分解恒等式、范围、压缩及 \(f(x)\ne x\) 分别核对 | 246 个网格点、60,516 个有序点对；另有 20 步轨道 |
| 无对数停止界 | 有理上取整公式 | Bernoulli 不等式、三个后续指标和 R6-7 独立线性扫描 | 240 个证书、205 个 Bernoulli 检查；999 与最小指标 10 分开 |
| 有理 Cauchy | 线性函数逐点求值 | 加性、奇性、正负整数倍及 R6-11 固定值 | 30,276 组加性代入；不作实数或 Hamel 基测试 |
| Sharkovskii 序 | 仅实现有限算术比较器 | 固定列表排序与 forcing 方向例子 | 只核顺序算术，不核 forcing 或 realization 定理 |

独立性要点：首次重复参照不复用字典；帐篷参照直接计算整数分子；旋转参照不调用跳跃分支；有穷差等式直接由精确轨道计算；R6-7 的最小指标从 0 开始独立扫描。所有集合均有非空或精确计数检查。有限通过可以反驳错误分支、公式和下标，但不构成任意参数、无限轨道或外部定理的证明。

### 2. 实际程序输出

以下为修正后源目录运行的原样输出；第一次含空网格的运行不被采信：

```text
finite_maps_checked: 256; starts: 1024; transitions: 2272
R6-3_first_repetition: from_0=(1,2); from_1=(0,2); noninjective map checked
tent_grid_points_checked: 860; denominators: 1..40; every grid invariant
tent_finite_grid_orbits_checked: 350; R6-1 orbit=[Fraction(1, 5), Fraction(2, 5), Fraction(4, 5), Fraction(2, 5)]; canonical=(1,2)
rational_rotation_starts_checked: 381; exact_term_checks: 10845; least period=q in every case
R6-2_rotation: alpha=2/5; x0=1/10; period=5; x7=9/10
cobweb_vertices_checked: 11; affine_prefix=[Fraction(0, 1), Fraction(1, 2), Fraction(3, 4), Fraction(7, 8)]; R6-4_orbit=[Fraction(1, 4), Fraction(3, 4), Fraction(1, 4)]
cobweb_scope: exact vertices only; no convergence assertion
conditional_contraction_orbits_checked: 110; finite_tail_bounds: 16830; residual_bounds: 1870
R6-5_residual: 1/4 with equality; M6-4_stopping_certificate_at_99/100: residual=1/200
rational_gap_grid_points_checked: 246; ordered_pairs: 60516; 20-step orbit remains in S
R6-8_gap_endpoints: f(1)=5/4; f(3/2)=23/16; finite f(x)!=x checks only
rational_gap_scope: no-fixed-point universality is proved by parity in the treatise, not by enumeration
log_free_stopping_certificates_checked: 240; Bernoulli_checks: 205
R6-7_stopping_bound: sufficient_N=999; independently_scanned_minimum=10
rational_cauchy_additivity_checks: 30276; R6-11 value=-10/3
cauchy_scope: finite rational substitutions only; no real-regularity or Hamel-basis test
sharkovskii_arithmetic_order_checked: [3, 5, 7, 6, 10, 12, 20, 24, 16, 8, 4, 2, 1]
sharkovskii_scope: order arithmetic only; forcing and realization are not program-verified
FINITE_COMPUTED local only; exact finite checks do not prove universal, analytic, or choice-based statements.
ALL ASSERTIONS PASSED / 全部断言通过
ALL ROUND-6 CHECKS PASSED / 第6轮全部检查通过
```

### 3. 双语、格式与数学回读

1. 中文和英文各有 10 个三级标题、17 个四级标题，编号与层级序列一致；D6-P1—D6-P7、D6-J1—D6-J5、M6-1—M6-5 均按顺序出现，每种语言有 12 道习题和 12 份同步解答。
2. 两种语言各有 75 组显示公式和 345 组行内公式。规范化空白及公式行末中英文标点后，公式多重集合完全一致；变量、指标、常数和运算没有豁免。
3. 数学回读修正了 D6-P2 初稿中由同一像反推前驱相同的错误：映射不必单射，现证明只使用首次性、确定性和周期环，不反推前驱。R6-3 特意保留一个非单射映射作回归。
4. 帐篷网格初稿误称并非所有分母不变；实际上两支分别为 \(2k/m\) 与 \(2(m-k)/m\)，故所有正整数 \(m\) 均不变。正文已改为全称证明，程序核对分母 1—40。
5. 测试装置首次运行前修正了压缩轨道数组长度和蛛网默认终点；首次真实运行又发现有理反例网格的分子下界错误导致 0 点、0 点对“空通过”。现修正生成范围，加入网格非空及两个端点成员断言，并重跑全程序。最终输出为 246 点、60,516 个有序点对。
6. 双语检查器自身的初版正则曾因英文编号后有空格而漏识别习题；改正的是检查器，不是正文编号。最终按完整加粗标题分别识别，24 个中英文习题／解答标题均各就位。
7. Pandoc 对正文和共享文献的 `markdown → native` 解析成功，输出分别为 330,061 和 374,360 字节。运行时设置 `PYTHONDONTWRITEBYTECODE=1`，B2 树未产生 `__pycache__` 或 `.pyc`。
8. 首次暂定包重构发现第 6 轮成员缺少历史包使用的完整 B2 目录前缀，造成 14 份旧文件位于完整路径、4 份新文件位于相对根路径的错误双树，共 18 份文件。该问题属于封装路径对齐，不是正文差异；修正成员名后从空目录重做，恢复为同一 B2 根下恰好 17 份文件。

### 4. 文献与证据记录

实际取得并核读指定页的新增公开材料为：

| 文件 | 页数与大小 | SHA256 |
|---|---|---|
| UC Berkeley MA128A，2017 秋第 3 周讲义 | 100 页，2,124,497 字节 | `d648966335c083ab9364140ce8441ff60a5927ea36d5c528dadcfce908d7e7a4` |

核读范围为 PDF pp. 11—12、54—55。前者使用连续函数的介值定理与中值定理处理不动点存在和唯一性；后者明确使用导数连续性、中值定理和 \(g'(\xi_k)\to g'(p)\)。首次下载 120 秒超时，只得到 1,474,282 字节残缺文件；断点续传后完整文件通过 `pdfinfo` 和文本提取。只有完整文件支持 `PASSAGES`，且 PDF 内未找到可独立确认的作者署名，故共享文献没有猜测作者。

共享文献从 v0.5 升至 v0.6，中英文修订记录同步。施工前 v0.5 的 SHA256 `4fc8b84584a6af39ed38706ce32be64126a2c4e7905122416b5d4d3cc070b1ca` 单独保留；最终不可变保护清单排除这一份被有意更新的文件，其余 23 个路径均已通过 SHA256 复核。没有改写 B1 冻结正文、B2 前五轮旧正文、历史日志、章程、登记册或交接文档。

一般证明、精确有限计算和外部接口分别登记。本轮没有浮点实验、外部计算机辅助证明、预印本主张或开放状态判断。Sharkovskii 全定理、实数完备性和 Hamel 基存在性不由本程序验证。

### 5. 复跑命令与分层重构状态

从 B2 根目录执行：

```bash
PYTHONDONTWRITEBYTECODE=1 python3 "验证·Verification/接轨边界与精确区间迭代独立验算·Junction Boundaries and Exact Interval Iteration Independent Checks.py"

pandoc -f markdown -t native \
  "专著·Treatise/接轨边界与精确区间迭代·Junction Boundaries and Exact Interval Iteration.md" \
  -o /tmp/emcp-b2-r6-treatise.native

pandoc -f markdown -t native \
  "专著与原始文献·Monographs and Primary Sources.md" \
  -o /tmp/emcp-b2-r6-sources.native
```

**分层重构演练已实际完成**：正式封装前，从新的空目录开始，用 `unzip -oq` 按第 1、2、3、4、5 轮正式包及第 6 轮修正后暂定包的顺序非交互覆盖解压。B2 恰好重构出 17 份文件，全部与当时源文件逐字节一致；第 2、3、4、5、6 轮程序均从这个实际解压目录复跑通过，末行分别包含 `ALL ROUND-2 CHECKS PASSED`、`ALL ROUND-3 CHECKS PASSED`、`ALL ROUND-4 CHECKS PASSED`、`ALL ROUND-5 CHECKS PASSED` 和 `ALL ROUND-6 CHECKS PASSED`。重构后的 12 份 Markdown 均再次通过 Pandoc 解析，54 个实际本地链接全部有效，目录未产生 `__pycache__` 或 `.pyc`。本段记录的是正式封装前的完整演练；正式 ZIP 生成后另作同等的成员、CRC、分层重构与复跑验收，不以本段预代替正式包检查。

### 6. 修订记录

- **2026-12-05，B2 第 6 轮，v0.1**：建立本验证记录；登记独立参照、真实有限输出、双语公式与结构检查、数学回读修正、空测试修复、新增讲义核读范围和保护基线。正文 SHA256 为 `a29f74cb2e8fe5c165e335f6751b67dd15561834fb80d8919fd33ada3cc10c84`，程序 SHA256 为 `0a15d395d8ffc12035195416f1a0e48d28ac3aafe540aaa32f8a3c6e2e395dab`，共享文献 v0.6 SHA256 为 `e5531118698a2d3cb662e45e678fd974c96b2b9dd8f52af9bfd03a75e4dbbc24`。

## English Version

### 0. Objects Verified and Outcome

- **Round**: B2, *Iteration and Recurrence*, Round 6.
- **Treatise**: [*Junction Boundaries and Exact Interval Iteration*](../专著·Treatise/接轨边界与精确区间迭代·Junction%20Boundaries%20and%20Exact%20Interval%20Iteration.md).
- **Program**: [*Junction Boundaries and Exact Interval Iteration Independent Checks*](接轨边界与精确区间迭代独立验算·Junction%20Boundaries%20and%20Exact%20Interval%20Iteration%20Independent%20Checks.py).
- **Shared bibliography**: [*Monographs and Primary Sources*](../专著与原始文献·Monographs%20and%20Primary%20Sources.md), v0.6, with the new §4.2.
- **Actual source-directory outcome**: After correction of the test-harness issues described below, every nonempty finite assertion passed. Bilingual structure, normalized formula multisets, and Pandoc parsing also passed. Every computation is `FINITE_COMPUTED local`; it replaces none of the general proofs D6-P1–D6-P7 and verifies none of the external analytic or choice tools in D6-J1–D6-J5.

### 1. Independence and Coverage

| Object | Tested implementation | Independent reference or cross-check | Actual range |
|---|---|---|---|
| First repetition for finite maps | Dictionary of earliest indices | A list with nested scans; separate assertions for transitions, least tail, and least period | All 256 maps on a four-point set, 1,024 initial states, and 2,272 within-orbit transitions |
| Tent map and grids | Rational branch function | Integer-numerator formulas; first repetition additionally checked by both implementations above | 860 grid points with denominators 1–40; 350 orbits with denominators 1–25 |
| Rational rotation | Two-branch jump formula | Rational fractional part with integer floor; least return time checked | 381 parameter/initial-point combinations and 10,845 exact term checks |
| Cobweb diagrams | Pointwise generation of \(V_n,W_n\) from an orbit | Direct comparison with the fixed vertex lists in the treatise | Six affine-example points and five reflection-example points, 11 in total; no convergence assertion |
| Conditional contraction | Stepwise exact affine orbits | Direct closed-form errors, finite geometric sums, and a posteriori residuals checked separately | 110 orbits, 16,830 finite-difference bounds, and 1,870 residual bounds |
| The rational existence gap | Polynomial map on a grid independent of any branch implementation | Factored identity, range, contraction, and \(f(x)\ne x\) checked separately | 246 grid points and 60,516 ordered pairs, plus a 20-step orbit |
| Logarithm-free stopping bound | Exact rational ceiling formula | Bernoulli's inequality, three subsequent indices, and an independent linear scan for R6-7 | 240 certificates and 205 Bernoulli checks; the sufficient 999 and least index 10 are separate |
| Rational Cauchy | Pointwise evaluation of linear functions | Additivity, oddness, positive/negative integer multiples, and the fixed value in R6-11 | 30,276 additive substitutions; no real or Hamel-basis test |
| Sharkovskii order | A finite arithmetic comparator only | Sorting a fixed list and checking forcing-direction examples | Order arithmetic only; neither forcing nor realization is checked as a theorem |

The independence conditions are deliberate: the first-repetition reference does not reuse the dictionary; the tent reference computes integer numerators directly; the rotation reference does not call the jump branches; finite differences are computed directly from exact orbits; and the least index in R6-7 is scanned independently from zero. Every collection has a nonempty or exact-count assertion. Finite passage can refute incorrect branches, formulas, and indices, but proves nothing universal about arbitrary parameters, infinite orbits, or external theorems.

### 2. Actual Program Output

The verbatim output of the corrected source-directory run follows. The first run containing an empty grid is not accepted as evidence:

```text
finite_maps_checked: 256; starts: 1024; transitions: 2272
R6-3_first_repetition: from_0=(1,2); from_1=(0,2); noninjective map checked
tent_grid_points_checked: 860; denominators: 1..40; every grid invariant
tent_finite_grid_orbits_checked: 350; R6-1 orbit=[Fraction(1, 5), Fraction(2, 5), Fraction(4, 5), Fraction(2, 5)]; canonical=(1,2)
rational_rotation_starts_checked: 381; exact_term_checks: 10845; least period=q in every case
R6-2_rotation: alpha=2/5; x0=1/10; period=5; x7=9/10
cobweb_vertices_checked: 11; affine_prefix=[Fraction(0, 1), Fraction(1, 2), Fraction(3, 4), Fraction(7, 8)]; R6-4_orbit=[Fraction(1, 4), Fraction(3, 4), Fraction(1, 4)]
cobweb_scope: exact vertices only; no convergence assertion
conditional_contraction_orbits_checked: 110; finite_tail_bounds: 16830; residual_bounds: 1870
R6-5_residual: 1/4 with equality; M6-4_stopping_certificate_at_99/100: residual=1/200
rational_gap_grid_points_checked: 246; ordered_pairs: 60516; 20-step orbit remains in S
R6-8_gap_endpoints: f(1)=5/4; f(3/2)=23/16; finite f(x)!=x checks only
rational_gap_scope: no-fixed-point universality is proved by parity in the treatise, not by enumeration
log_free_stopping_certificates_checked: 240; Bernoulli_checks: 205
R6-7_stopping_bound: sufficient_N=999; independently_scanned_minimum=10
rational_cauchy_additivity_checks: 30276; R6-11 value=-10/3
cauchy_scope: finite rational substitutions only; no real-regularity or Hamel-basis test
sharkovskii_arithmetic_order_checked: [3, 5, 7, 6, 10, 12, 20, 24, 16, 8, 4, 2, 1]
sharkovskii_scope: order arithmetic only; forcing and realization are not program-verified
FINITE_COMPUTED local only; exact finite checks do not prove universal, analytic, or choice-based statements.
ALL ASSERTIONS PASSED / 全部断言通过
ALL ROUND-6 CHECKS PASSED / 第6轮全部检查通过
```

### 3. Bilingual, Formatting, and Mathematical Rereading

1. Chinese and English each contain 10 third-level and 17 fourth-level headings with identical numbering and level sequences. D6-P1–D6-P7, D6-J1–D6-J5, and M6-1–M6-5 occur in order; each language contains 12 exercises and 12 synchronous solutions.
2. Each language has 75 display formulas and 345 inline formulas. After normalizing whitespace and language-specific terminal punctuation in displayed formulas, the formula multisets coincide exactly. Variables, indices, constants, and operations receive no exemption.
3. Mathematical rereading corrected an invalid draft inference in D6-P2 from equality of images to equality of predecessors: a map need not be injective. The proof now uses only firstness, determinism, and the periodic cycle, never backward inference. R6-3 deliberately retains a noninjective map as a regression case.
4. The draft tent-grid discussion falsely said that not every denominator was invariant. In fact, the two branches give \(2k/m\) and \(2(m-k)/m\), so invariance holds for every positive integer \(m\). The treatise now proves this universally, and the program checks denominators 1–40.
5. Before the first run, the test harness's contraction-orbit array length and default terminal cobweb vertex were corrected. The first actual run then exposed a wrong numerator lower bound in the rational-gap grid, producing a vacuous pass with zero points and zero pairs. The range has been corrected, nonempty and endpoint-membership assertions have been added, and the entire program rerun. Final output covers 246 points and 60,516 ordered pairs.
6. The first version of the bilingual checker itself missed exercises because of a space after an English exercise number. The checker, not the document numbering, was corrected. Final recognition uses complete bold headings and locates all 24 exercise/solution headings in each language separately.
7. Pandoc successfully parsed the treatise and shared bibliography from `markdown` to `native`, producing 330,061 and 374,360 bytes respectively. Runs used `PYTHONDONTWRITEBYTECODE=1`, and neither `__pycache__` nor `.pyc` occurs in the B2 tree.
8. The first provisional-package reconstruction exposed missing full B2 directory prefixes in the Round-6 member names. Fourteen old files occupied the historical full path while four new files occupied a relative root, producing an erroneous split tree with 18 files. This was a packaging-path alignment problem, not a treatise discrepancy. After correction of the member names and a fresh extraction, one B2 root contained exactly 17 files.

### 4. Source and Evidence Record

The newly obtained public source whose designated pages were actually checked is:

| File | Pages and size | SHA256 |
|---|---|---|
| UC Berkeley MA128A, Week 3, Fall 2017 | 100 pages, 2,124,497 bytes | `d648966335c083ab9364140ce8441ff60a5927ea36d5c528dadcfce908d7e7a4` |

The reading range is PDF pp. 11–12 and 54–55. The former uses the intermediate value theorem for a continuous function and the mean value theorem for fixed-point existence and uniqueness; the latter expressly uses derivative continuity, the mean value theorem, and \(g'(\xi_k)\to g'(p)\). The first download timed out after 120 seconds and left only a 1,474,282-byte incomplete file. The resumed transfer completed, and the complete file passed `pdfinfo` and text extraction. Only that complete file supports `PASSAGES`. No independently confirmable author byline was found in the PDF, so the shared bibliography does not guess an author.

The shared bibliography advanced from v0.5 to v0.6 with synchronous Chinese and English revision records. The pre-construction v0.5 SHA256 `4fc8b84584a6af39ed38706ce32be64126a2c4e7905122416b5d4d3cc070b1ca` is retained separately. The final immutable-protection manifest excludes this intentionally updated file; the other 23 paths all passed SHA256 verification. No frozen B1 text, old B2 Round-1–5 treatise, historical log, charter, registry, or handover document was rewritten.

General proofs, exact finite computations, and external interfaces are registered separately. This round contains no floating-point experiment, external computer-assisted proof, preprint claim, or open-status judgment. The full Sharkovskii theorem, real completeness, and Hamel-basis existence are not program-verified.

### 5. Reproduction Commands and Layered-Reconstruction Status

Run from the B2 root directory:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 "验证·Verification/接轨边界与精确区间迭代独立验算·Junction Boundaries and Exact Interval Iteration Independent Checks.py"

pandoc -f markdown -t native \
  "专著·Treatise/接轨边界与精确区间迭代·Junction Boundaries and Exact Interval Iteration.md" \
  -o /tmp/emcp-b2-r6-treatise.native

pandoc -f markdown -t native \
  "专著与原始文献·Monographs and Primary Sources.md" \
  -o /tmp/emcp-b2-r6-sources.native
```

**The layered-reconstruction rehearsal has actually been completed**: Before formal packaging, a new empty directory was populated by noninteractive `unzip -oq` extraction in the order of the formal Round-1, 2, 3, 4, and 5 packages followed by the corrected provisional Round-6 package. B2 reconstructed to exactly 17 files, all byte-identical to the then-current source files. The Round-2, 3, 4, 5, and 6 programs all reran from that actual extraction directory, with final lines containing `ALL ROUND-2 CHECKS PASSED`, `ALL ROUND-3 CHECKS PASSED`, `ALL ROUND-4 CHECKS PASSED`, `ALL ROUND-5 CHECKS PASSED`, and `ALL ROUND-6 CHECKS PASSED`, respectively. All 12 reconstructed Markdown files again passed Pandoc parsing, all 54 actual local links resolved, and neither `__pycache__` nor `.pyc` appeared. This paragraph records the complete pre-formal-packaging rehearsal. After the formal ZIP is created, equivalent member, CRC, layered-reconstruction, and rerun checks are performed separately; this paragraph is not a prewritten substitute for those formal-package checks.

### 6. Revision History

- **5 December 2026, B2 Round 6, v0.1**: Created this verification log. Registered independent references, actual finite output, bilingual formula and structure checks, mathematical rereading corrections, the vacuous-test repair, the new handout's reading range, and the protection baseline. Treatise SHA256: `a29f74cb2e8fe5c165e335f6751b67dd15561834fb80d8919fd33ada3cc10c84`; program SHA256: `0a15d395d8ffc12035195416f1a0e48d28ac3aafe540aaa32f8a3c6e2e395dab`; shared bibliography v0.6 SHA256: `e5531118698a2d3cb662e45e678fd974c96b2b9dd8f52af9bfd03a75e4dbbc24`.
