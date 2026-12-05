# 方法目录验证记录·Method Catalog Verification Log

## 中文版

### 0. 验证对象与结论

- **轮次**：B2《迭代与递推》第 5 轮。
- **正文**：[《方法目录》](../专著·Treatise/方法目录·Method%20Catalog.md)。
- **程序**：[《方法目录独立验算》](方法目录独立验算·Method%20Catalog%20Independent%20Checks.py)。
- **共享文献**：[《专著与原始文献》](../专著与原始文献·Monographs%20and%20Primary%20Sources.md) v0.5，§§1.11—1.12。
- **源目录实际结论**：下列有限范围内的全部断言通过；双语结构、规范化公式多重集合和 Pandoc 解析通过。所有计算结果均为 `FINITE_COMPUTED local`，不替代 D5-P1—D5-P9 的一般证明。

### 1. 独立性与覆盖范围

| 对象 | 被测实现 | 独立参照或交叉检查 | 实际范围 |
|---|---|---|---|
| 不变量与水壶状态图 | 六种操作的 `min` 形式 | 六种操作分案形式；BFS 与 DFS 分别遍历 | 全部 40 个合法状态；可达集合恰为 8 个三倍数坐标状态 |
| 有限整数稳定 | 逐轨道寻找首次不动时刻 | 分别穷举非减与非增映射，不用反射捷径复用界 | 576 个映射、2,784 个起点；另核对两个固定例题 |
| 有理固定映射反例 | 反复应用 \(x\mapsto(x+1)/2\) | 与 \(1-2^{-n}\) 的精确有理值逐项对照 | 前 20 次严格上升及 \(0\le n\le20\) 的闭式；仅作有限前缀核对 |
| 自然数下降与势函数 | 整数折半、每次减 3 | 逐步轨道、实际步数与向下取整界对照 | 折半固定轨道；减 3 的 151 个初值，含 \(100\) 的 33 步 |
| 相邻交换排序 | 朴素逆序对计数与全部合法相邻后继 | 最前／最后两种策略；含重复值的短序列 | 873 个排列、2,083 条转移、1,746 次双策略运行；另测 81 个多重集序列 |
| 字典序 | 按第一个不同坐标手工比较 | 与 Python 元组精确序对照；逐步检查机器轨道 | 69,904 次比较、49 个机器起点；另核对重置后长度 1—9 的执行 |
| Euclid | 带余除法状态转移 | 朴素公因数扫描，不调用被测算法求参照值 | 5,050 组输入、22,538 个状态；固定例返回 21 |
| 加权有限伸缩 | 累积乘积归一化闭式 | 逐步 `Fraction` 精确迭代；另算阶乘有限和 | 260 个递推—初值—下标组合、21 个阶乘恒等式实例 |
| 仿射归一化与半共轭 | 不动点闭式、倒数平方闭式 | 逐步精确迭代；模 6 扫描全部剩余并用首次重复求参数 | 5,040 个仿射组合、48 个半共轭组合及固定习题轨道 |

独立性要点：水壶参照不使用同一个 `min` 公式；Euclid 参照不调用 Euclid；排序逆序数由定义直接计数；递推闭式均与逐步精确迭代对照。有限通过可以反驳错误公式、下标或状态规则，但不构成任意参数的全称证明。

### 2. 实际程序输出

以下为源目录本次运行原样输出：

```text
jug_states_compared: 40
jug_reachable_states: 8; sorted: [(0, 0), (0, 3), (3, 0), (3, 3), (6, 0), (6, 3), (9, 0), (9, 3)]
integer_monotone_maps_checked: 576; starts: 2784
fixed_integer_stabilization: N10=10; N20=10; R5-3 trajectory=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 20, 20]
rational_fixed_map_prefix: 20 strict increases checked; x_n=1-2^(-n) for n=0,...,20
natural_halving_orbit: [37, 18, 9, 4, 2, 1, 0]; steps=6
subtract_three_starts_checked: 151; x0=100 steps=33; potential_bound=33
sorting_permutations_checked: 873; transitions: 2083; two_strategy_runs: 1746
sorting_multiset_sequences_checked: 81; fixed_example_steps=4
lexicographic_comparisons_checked: 69904
lexicographic_machine_starts_checked: 49; (2,1) steps=10; orbit=[(2, 1), (2, 0), (1, 4), (1, 3), (1, 2), (1, 1), (1, 0), (0, 3), (0, 2), (0, 1), (0, 0)]
lexicographic_reset_lengths_checked: [1, 2, 3, 4, 5, 6, 7, 8, 9]
euclid_input_pairs_checked: 5050; state_checks: 22538
euclid_fixed_example: [(252, 105), (105, 42), (42, 21), (21, 0)]; steps=3; gcd=21
weighted_recurrence_closed_form_checks: 260
factorial_telescoping_identities_checked: 21; fixed_orbit=[Fraction(2, 1), Fraction(3, 1), Fraction(8, 1), Fraction(30, 1), Fraction(144, 1), Fraction(840, 1), Fraction(5760, 1)]
affine_closed_form_checks: 5040; fixed_orbit=[Fraction(0, 1), Fraction(2, 1), Fraction(8, 1), Fraction(26, 1), Fraction(80, 1), Fraction(242, 1), Fraction(728, 1)]
affine_exercise_R5-10: x_n=2+5^n checked for n=0,...,19
semiconjugacy_closed_form_checks: 48; fixed_orbit=[Fraction(5, 2), Fraction(17, 4), Fraction(257, 16), Fraction(65537, 256)]
modular_R5-11: orbit=[0, 1, 4, 1, 4]; canonical_parameters=(1, 2); all 6 residues checked for absence of fixed points
FINITE_COMPUTED local only; finite enumeration and truncated orbits do not prove universal statements.
ALL ASSERTIONS PASSED / 全部断言通过
ALL ROUND-5 CHECKS PASSED / 第5轮全部检查通过
```

这些输出直接对应正文固定实例表和 R5-3、R5-5—R5-12 的数值结论。`rational_fixed_map_prefix` 与 `lexicographic_reset_lengths_checked` 只核对选定前缀和选定长度；相应全称断言仍由正文归纳与字典序证明承担。

### 3. 双语、格式与数学回读

1. 中文和英文各有 34 个三级／四级标题，其中三级标题 10 个、四级标题 24 个；编号与层级序列一致。
2. 两种语言各有 83 组显示公式和 371 组行内公式。规范化空白、公式行末的中英文标点差异、布尔值翻译及 `\text{等价于}`／`\text{equivalently}` 后，两侧公式多重集合完全一致；变量、指标、运算和常数未作豁免。
3. D5-P1—D5-P9、M5-1—M5-9、R5-1—R5-12 均按顺序出现；每种语言均有 12 道习题和 12 份同步解答。
4. 正文没有 fenced code block、NUL 或替换字符；所有本地 Markdown 链接经百分号解码后均指向现存文件。
5. Pandoc 对正文和共享文献的 `markdown → native` 解析成功，输出分别为 404,553 和 350,570 字节。
6. 运行时设置 `PYTHONDONTWRITEBYTECODE=1`；当前 B2 树未产生 `__pycache__` 或 `.pyc`。
7. 回读修正了 R5-8 代入时漏加一项的初稿错误。另发现字典序“任意长有限执行”例子原先漏写低坐标下降边，以及有理反例原先用时变递推而未严格对准固定映射模型；现已分别补全转移规则并改用 \(f(x)=(x+1)/2\)。这两处修正加强模型对齐，不改变 D5-P2 或 D5-P5 的结论。
8. 程序首次运行前已删除非增情形的错误反射捷径，改为分别穷举两类映射并使用各自界；首次实际运行及修订后复跑均通过。公式镜像还统一了 \(P_{j+1}\)／\(P_j\) 的指标和模 \(m\) 的写法。

### 4. 文献与证据记录

实际完整核读的两份公开教学 PDF 为：

| 文件 | 页数与大小 | SHA256 |
|---|---|---|
| Lehman–Leighton–Meyer，2015 §5.4 官方节录 | 16 页，1,044,852 字节 | `853145ba70b7dcfddc92e35faef67c71d89df4a108404d869fdf14297dcc9730` |
| Abel–Chapman–Demaine，2024 Lecture 04 | 6 页，220,285 字节 | `8e90eb31572a03a8e50cd83d139c27e1190ac4dbc467adda2ad0325a15ec0e95` |

前者 PDF 元数据的创建／修改时间为 2016-08，后者元数据还显示 2024-10-24 的后续修改；两者均不与教材或讲义正文标注的修订日期混同。2018 年大教材下载曾在 300 秒超时，只得到 839,680 字节的残缺文件；该文件未被视为已核读来源，也未参与本条目的 `PASSAGES` 声明。

一般证明、精确有限计算与文献背景分别登记。本轮没有浮点实验、外部计算机辅助证明、预印本主张、开放状态判断或随机平均性能结论。有限输出不证明任意容量、任意状态机、任意递推参数或任意执行长度下的全称结论。

### 5. 复跑命令

从 B2 根目录执行：

```bash
PYTHONDONTWRITEBYTECODE=1 python3 "验证·Verification/方法目录独立验算·Method Catalog Independent Checks.py"

pandoc -f markdown -t native \
  "专著·Treatise/方法目录·Method Catalog.md" \
  -o /tmp/emcp-b2-r5-treatise.native

pandoc -f markdown -t native \
  "专著与原始文献·Monographs and Primary Sources.md" \
  -o /tmp/emcp-b2-r5-sources.native
```

分层重构验收已实际执行：从新的空目录开始，用 `unzip -oq` 按第 1、2、3、4、5 轮顺序非交互覆盖解压，B2 恰好重构出 14 份文件，且全部与当前源文件逐字节一致。第 2、3、4、5 轮程序均从这个实际解压目录复跑通过，末行分别包含 `ALL ROUND-2 CHECKS PASSED`、`ALL ROUND-3 CHECKS PASSED`、`ALL ROUND-4 CHECKS PASSED` 和 `ALL ROUND-5 CHECKS PASSED`；第 5 轮完整输出与第 2 节一致。重构后的 10 份 Markdown 均再次通过 Pandoc 解析，重构目录未产生 `__pycache__` 或 `.pyc`。施工前保护清单中的 README、章程、封闭分支登记册、交接文档、B2 旧正文／旧验证文件、B1 完整包及 B2 第 1—4 轮 ZIP 均通过 SHA256 复核。因此本记录区分并同时完成了源目录运行与分层重构运行。

### 6. 修订记录

- **2026-12-05，B2 第 5 轮，v0.1**：建立本验证记录；登记独立参照、真实有限输出、双语公式与结构检查、数学回读修正、Pandoc 解析、两份教学 PDF 的哈希和证据边界。正文 SHA256 为 `ecfe34de80fa88fb0704cf74d8cccfd753ffc5a37ac76a50512e0581768317fd`，程序 SHA256 为 `fdb56567bb298d441bdb6dafb0477b284f02357d048725ffcf86236b66e37567`，共享文献 v0.5 SHA256 为 `4fc8b84584a6af39ed38706ce32be64126a2c4e7905122416b5d4d3cc070b1ca`。

## English Version

### 0. Objects Verified and Outcome

- **Round**: B2, *Iteration and Recurrence*, Round 5.
- **Treatise**: [*Method Catalog*](../专著·Treatise/方法目录·Method%20Catalog.md).
- **Program**: [*Method Catalog Independent Checks*](方法目录独立验算·Method%20Catalog%20Independent%20Checks.py).
- **Shared bibliography**: [*Monographs and Primary Sources*](../专著与原始文献·Monographs%20and%20Primary%20Sources.md), v0.5, §§1.11–1.12.
- **Actual source-directory outcome**: Every assertion in the finite ranges below passed. Bilingual structure, normalized formula multisets, and Pandoc parsing also passed. Every computational result is `FINITE_COMPUTED local` and replaces none of the general proofs of D5-P1–D5-P9.

### 1. Independence and Coverage

| Object | Tested implementation | Independent reference or cross-check | Actual range |
|---|---|---|---|
| Invariants and the jug graph | The `min` form of the six actions | A separate case-based form; independent BFS and DFS traversals | All 40 legal states; exactly 8 reachable states, namely those with both coordinates divisible by 3 |
| Finite integer stabilization | Find the first fixed time along each orbit | Enumerate nondecreasing and nonincreasing maps separately, without reusing a bound through reflection | 576 maps and 2,784 initial states; two additional fixed examples |
| The rational fixed-map counterexample | Iterate \(x\mapsto(x+1)/2\) | Compare term by term with exact rational values of \(1-2^{-n}\) | Twenty strict increases and the closed form for \(0\le n\le20\); a finite-prefix check only |
| Natural descent and potentials | Integer halving and subtraction by 3 | Compare stepwise orbits, actual counts, and the floor bound | The fixed halving orbit; 151 initial values for subtraction by 3, including 33 steps from \(100\) |
| Adjacent-swap sorting | Naive inversion counting and every legal adjacent successor | First/last-choice strategies; short sequences with repeated values | 873 permutations, 2,083 transitions, and 1,746 two-strategy runs; a further 81 multiset sequences |
| Lexicographic order | Manual comparison at the first differing coordinate | Compare with exact Python tuple ordering; check machine orbits step by step | 69,904 comparisons and 49 machine starts; selected post-reset executions of lengths 1–9 |
| Euclid | Division-with-remainder state transitions | A naive common-divisor scan that does not call the tested algorithm | 5,050 inputs and 22,538 states; the fixed example returns 21 |
| Weighted finite telescoping | The cumulative-product normalized closed form | Stepwise exact `Fraction` iteration; separate finite factorial sums | 260 recurrence/initial-value/index combinations and 21 factorial-identity instances |
| Affine normalization and semiconjugacy | Fixed-point and reciprocal-square closed forms | Stepwise exact iteration; a full residue scan and first repetition modulo 6 | 5,040 affine combinations, 48 semiconjugacy combinations, and the fixed exercise orbits |

The independence conditions are deliberate: the jug reference does not reuse the same `min` formula; the Euclid reference does not call Euclid; inversions are counted directly from their definition; and recurrence closed forms are checked against stepwise exact iteration. Finite passage can refute an incorrect formula, index, or state rule, but it is not a universal proof for arbitrary parameters.

### 2. Actual Program Output

The verbatim output of this source-directory run is:

```text
jug_states_compared: 40
jug_reachable_states: 8; sorted: [(0, 0), (0, 3), (3, 0), (3, 3), (6, 0), (6, 3), (9, 0), (9, 3)]
integer_monotone_maps_checked: 576; starts: 2784
fixed_integer_stabilization: N10=10; N20=10; R5-3 trajectory=[1, 3, 5, 7, 9, 11, 13, 15, 17, 19, 20, 20]
rational_fixed_map_prefix: 20 strict increases checked; x_n=1-2^(-n) for n=0,...,20
natural_halving_orbit: [37, 18, 9, 4, 2, 1, 0]; steps=6
subtract_three_starts_checked: 151; x0=100 steps=33; potential_bound=33
sorting_permutations_checked: 873; transitions: 2083; two_strategy_runs: 1746
sorting_multiset_sequences_checked: 81; fixed_example_steps=4
lexicographic_comparisons_checked: 69904
lexicographic_machine_starts_checked: 49; (2,1) steps=10; orbit=[(2, 1), (2, 0), (1, 4), (1, 3), (1, 2), (1, 1), (1, 0), (0, 3), (0, 2), (0, 1), (0, 0)]
lexicographic_reset_lengths_checked: [1, 2, 3, 4, 5, 6, 7, 8, 9]
euclid_input_pairs_checked: 5050; state_checks: 22538
euclid_fixed_example: [(252, 105), (105, 42), (42, 21), (21, 0)]; steps=3; gcd=21
weighted_recurrence_closed_form_checks: 260
factorial_telescoping_identities_checked: 21; fixed_orbit=[Fraction(2, 1), Fraction(3, 1), Fraction(8, 1), Fraction(30, 1), Fraction(144, 1), Fraction(840, 1), Fraction(5760, 1)]
affine_closed_form_checks: 5040; fixed_orbit=[Fraction(0, 1), Fraction(2, 1), Fraction(8, 1), Fraction(26, 1), Fraction(80, 1), Fraction(242, 1), Fraction(728, 1)]
affine_exercise_R5-10: x_n=2+5^n checked for n=0,...,19
semiconjugacy_closed_form_checks: 48; fixed_orbit=[Fraction(5, 2), Fraction(17, 4), Fraction(257, 16), Fraction(65537, 256)]
modular_R5-11: orbit=[0, 1, 4, 1, 4]; canonical_parameters=(1, 2); all 6 residues checked for absence of fixed points
FINITE_COMPUTED local only; finite enumeration and truncated orbits do not prove universal statements.
ALL ASSERTIONS PASSED / 全部断言通过
ALL ROUND-5 CHECKS PASSED / 第5轮全部检查通过
```

These lines directly correspond to the fixed-instance table and the numerical conclusions of R5-3 and R5-5–R5-12. The `rational_fixed_map_prefix` and `lexicographic_reset_lengths_checked` lines cover only selected prefixes and lengths; the corresponding universal assertions remain the work of induction and the lexicographic proof in the treatise.

### 3. Bilingual, Formatting, and Mathematical Rereading

1. Chinese and English each have 34 third-/fourth-level headings: 10 third-level and 24 fourth-level. Their numbering and level sequences coincide.
2. Each language has 83 display formulas and 371 inline formulas. After normalizing whitespace, language-specific terminal punctuation in displayed formulas, Boolean-value translations, and `\text{等价于}`/`\text{equivalently}`, the two formula multisets coincide exactly. Variables, indices, operations, and constants receive no exemption.
3. D5-P1–D5-P9, M5-1–M5-9, and R5-1–R5-12 all occur in order. Each language contains 12 exercises and 12 synchronous solutions.
4. The treatise has no fenced code block, NUL, or replacement character. Every local Markdown link, after percent-decoding, points to an existing file.
5. Pandoc successfully parsed the treatise and shared bibliography from `markdown` to `native`, producing 404,553 and 350,570 bytes respectively.
6. The run used `PYTHONDONTWRITEBYTECODE=1`; neither `__pycache__` nor `.pyc` appears in the current B2 tree.
7. Rereading corrected an omitted additive term in the draft substitution for R5-8. It also exposed two model-alignment problems: the example of arbitrarily long finite lexicographic executions had omitted the lower-coordinate descent edges, and the rational counterexample had used a time-dependent recurrence rather than the fixed-map model of D5-P2. The transition rule is now complete, and the counterexample uses \(f(x)=(x+1)/2\). These corrections strengthen the models without changing the conclusions of D5-P2 or D5-P5.
8. Before its first run, the program's incorrect reflection shortcut for the nonincreasing case was removed; the two map types are now enumerated separately with their respective bounds. Both the first actual run and the revised rerun passed. Formula mirroring also standardized the indices in \(P_{j+1}\)/\(P_j\) and the notation for modulus \(m\).

### 4. Source and Evidence Record

The two public instructional PDFs actually checked in full were:

| File | Pages and size | SHA256 |
|---|---|---|
| Lehman–Leighton–Meyer, official 2015 §5.4 excerpt | 16 pages, 1,044,852 bytes | `853145ba70b7dcfddc92e35faef67c71d89df4a108404d869fdf14297dcc9730` |
| Abel–Chapman–Demaine, 2024 Lecture 04 | 6 pages, 220,285 bytes | `8e90eb31572a03a8e50cd83d139c27e1190ac4dbc467adda2ad0325a15ec0e95` |

The first PDF's metadata dates its creation/modification to August 2016; the second's metadata also records a later modification on 24 October 2024. Neither metadata field is conflated with the revision date printed in the corresponding text. The download of the large 2018 textbook timed out after 300 seconds and produced only an incomplete 839,680-byte file. That file was not treated as a checked source and plays no role in the `PASSAGES` claim here.

General proofs, exact finite computations, and bibliographic background are registered separately. This round contains no floating-point experiment, external computer-assisted proof, preprint claim, open-status judgment, or randomized average-case performance conclusion. Finite output proves no universal statement about arbitrary capacities, state machines, recurrence parameters, or execution lengths.

### 5. Reproduction Commands

Run from the B2 root directory:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 "验证·Verification/方法目录独立验算·Method Catalog Independent Checks.py"

pandoc -f markdown -t native \
  "专著·Treatise/方法目录·Method Catalog.md" \
  -o /tmp/emcp-b2-r5-treatise.native

pandoc -f markdown -t native \
  "专著与原始文献·Monographs and Primary Sources.md" \
  -o /tmp/emcp-b2-r5-sources.native
```

The layered-reconstruction check was actually performed. Starting from a new empty directory, Rounds 1, 2, 3, 4, and 5 were extracted in order with noninteractive overwriting by `unzip -oq`. The reconstructed B2 tree contained exactly 14 files, every one byte-identical to the current source file. The Round-2, Round-3, Round-4, and Round-5 programs were rerun from that actual extracted directory and passed; their final lines respectively contain `ALL ROUND-2 CHECKS PASSED`, `ALL ROUND-3 CHECKS PASSED`, `ALL ROUND-4 CHECKS PASSED`, and `ALL ROUND-5 CHECKS PASSED`. The complete Round-5 output agreed with §2. All ten reconstructed Markdown files again passed Pandoc parsing, and neither `__pycache__` nor `.pyc` appeared in the reconstructed directory. SHA256 verification also passed for every item on the pre-construction protection list: the README, charter, registry of closed branches, handover document, earlier B2 treatises and verification files, the complete B1 package, and the Round-1–4 B2 ZIPs. This log therefore distinguishes and completes both the source-directory run and the layered-reconstruction run.

### 6. Revision History

- **5 December 2026, B2 Round 5, v0.1**: Created this verification log. Registered independent references, actual finite output, bilingual formula and structure checks, mathematical rereading corrections, Pandoc parsing, the hashes of the two instructional PDFs, and the evidence boundaries. The treatise SHA256 is `ecfe34de80fa88fb0704cf74d8cccfd753ffc5a37ac76a50512e0581768317fd`; the program SHA256 is `fdb56567bb298d441bdb6dafb0477b284f02357d048725ffcf86236b66e37567`; and shared bibliography v0.5 has SHA256 `4fc8b84584a6af39ed38706ce32be64126a2c4e7905122416b5d4d3cc070b1ca`.
