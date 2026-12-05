# 有限状态与函数图验证记录·Finite States and Functional Graphs Verification Log

## 中文版

### 0. 验证对象与证据边界

本记录对应 B2 第 3 轮《有限状态与函数图》，验证日期为 2026-12-05。随附程序为 `有限状态与函数图独立验算·Finite States and Functional Graphs Independent Checks.py`，只使用 Python 标准库和任意精度整数，不使用浮点轨道、随机采样或外部计算机辅助证明。

所有穷举和固定实例结果均登记为 **`FINITE_COMPUTED local`**。它们不替代 D3-P1—D3-P10 的一般证明，不把“状态数不超过 5”外推为任意有限集合，也不用 \(x\mapsto x+1\) 的有限前缀证明无限无重复定理。

### 1. 独立方法与检查范围

1. **首次重复参考算法**：用关联表保存完整状态的首次下标，独立返回 \((\mu,\lambda,x_\mu)\)，并核对 \(\mu+\lambda\le m\)。
2. **Floyd／Brent 独立性**：两种算法只用各自的指针推进和带计数的后继求值生成答案，不调用首次重复参考算法；参考参数只在返回后用于断言比较。
3. **Brent 块不变量**：每次进入循环条件判断时，另由起点直接递推计算 \(x_{P-1}\) 与 \(x_{P-1+\ell}\)，与两个指针对照；不复用算法自己的答案。
4. **轨道相等判据**：每个“映射—起点”实例生成到下标 \(\mu+3\lambda\) 的直接轨道，逐一检查所有 \(0\le i<j\le\mu+3\lambda\) 的相等关系与 D3-P3 的右端条件一致。
5. **函数图独立性**：循环状态通过反复删除入度零顶点得到；弱分量通过忽略方向的遍历得到；有向环通过沿循环状态的后继边追踪得到；深度通过从全部循环状态沿反向边广度优先搜索得到。这些图算法不调用轨道参数。
6. **输出误报**：固定状态序列和输出序列分别计算，不把输出序列解释成一个新的状态转移系统。
7. **无限平移警示**：对 \(x\mapsto x+1\) 只检查三个起点的有限精确整数前缀；一般结论由正文对全部下标作归纳证明。

穷举范围为状态数 \(m=1,2,3,4,5\) 的全部 \(m^m\) 个自映射及全部起点：

| 状态数 \(m\) | 映射数 \(m^m\) | 映射—起点实例数 \(m^m\cdot m\) |
|---:|---:|---:|
| 1 | 1 | 1 |
| 2 | 4 | 8 |
| 3 | 27 | 81 |
| 4 | 256 | 1,024 |
| 5 | 3,125 | 15,625 |
| 合计 | **3,413** | **16,739** |

### 2. 实际核对结果

- 全部 **3,413** 个映射完成弱分量、唯一环、循环状态、深度和双射性检查；共检查 **5,483** 个弱分量及其中 **5,483** 个唯一有向环。
- 全部 **16,739** 个“映射—起点”实例中，首次重复参考算法、Floyd 和 Brent 返回的 \((\mu,\lambda,x_\mu)\) 完全一致。
- 每个实例均核对 Floyd 的相遇时刻公式、求值公式和 \(5(\mu+\lambda)\) 上界；核对 Brent 的终止块、检测阶段求值数、总求值公式和 \(4(\mu+\lambda)+1\) 严格上界。
- 本有限范围内实际观察到的最大求值数为 Floyd **21** 次、Brent **17** 次；这只是所列穷举范围的观察值，不是跨所有有限映射的全局最大值。
- 统一例题从 0 出发得到 \(\mu=3,\lambda=3,x_\mu=3\)，深度向量为 \((3,2,1,0,0,0,2,3,0)\)；Floyd 在 \(t_*=3\) 相遇并用 18 次求值，Brent 在 \(P_*=4\) 终止，检测用 6 次、总计 15 次求值。
- 从 6 出发得到 \(\mu=2,\lambda=3\)；Floyd 在 \(t_*=3\) 相遇并用 16 次求值，Brent 在 \(P_*=4\) 终止并用 13 次求值。
- 输出误报例的真实参数为 \((2,1)\)，只对输出作首次重复会得到错误的 \((0,2)\)。
- 对起点 \(-2,0,3\)，平移轨道各实际检查 101 个两两不同的精确整数状态；这只是有限前缀记录。

程序最终实际输出为：

```text
small_maps_checked: 3413
map_start_instances_checked: 16739
weak_components_checked: 5483
unique_cycles_checked: 5483
max_floyd_evaluations_observed: 21
max_brent_evaluations_observed: 17
running_example_parameters: mu=3, lambda=3, entrance=3
running_example_depths: [3, 2, 1, 0, 0, 0, 2, 3, 0]
running_example_floyd: meeting=3, evaluations=18
running_example_brent: terminal_power=4, detection_evaluations=6, evaluations=15
from_six: mu=2, lambda=3, Floyd meeting=3/evaluations=16, Brent block=4/evaluations=13
output_false_positive: actual=(mu=2, lambda=1), output-only=(mu=0, lambda=2)
integer_translation_distinct_prefix_length: 101 states per start
FINITE_COMPUTED local only; finite prefixes do not prove the infinite nonrepetition theorem.
ALL ASSERTIONS PASSED / 全部断言通过
ALL ROUND-3 CHECKS PASSED / 第3轮全部检查通过
```

### 3. 正文回读、双语结构与解析

本章实际检查了：

- 中文、英文各有 D3-P1—D3-P10 共 10 个命题、12 道习题和 12 份同步解答；
- 两种语言各有 10 个三级编号节和 14 个四级小节；
- 35 组显示公式和 421 组行内公式在规范化 `\text{...}` 内语言说明后逐项匹配；没有合并不同数学符号；
- 4 处本地 `.md` 链接引用均能解析到实际文件；
- 本章和共享《专著与原始文献》均由 Pandoc 完整解析；
- 文献 v0.3 的中英文 Higgins、Knuth、Brent 条目、证据等级和修订记录同时存在，Floyd 1967 误引只出现在明确的排除说明中。

证明回读还修复了 D3-P1 初稿的组织漏洞：不再把“最小尾长”和“最小周期”分别独立最小化后直接配对，而是由首次重复构造参数，并在 D3-P2 同时证明全局最小周期、最小尾长及唯一性。双语公式回读中发现的少量语言侧排版差异也已同步。

本轮文件在封装前的 SHA256 为：

| 文件 | SHA256 |
|---|---|
| 《有限状态与函数图》 | `255039a2bc8306a6682f6fb4dd75416dbdd86b2a45448fc6454057d770552762` |
| 独立验算程序 | `4a4cbc114bd8d203de779528a224490be6106992b79f89b5ccb2ec3106825961` |
| 《专著与原始文献》v0.3 | `8b4657260836e7c20ef9456b20eaf43e99a54c3a62cea1950545bf1085c32c4c` |

### 4. 旧文件与保护基线

- 第 1 轮《施工校准与勘误》保持 SHA256 `a224e77bd3565a07ab27092688f5d955ad658c92cdf7208fe4192cfba15f8098`；第 2 轮正文、程序和验证记录也保持原哈希。
- B1 第 9 轮完整包的 26 份正式文件与当前磁盘文件逐字节一致。当前 B1 目录另有 20 份后续工作档案，本轮只枚举而未写入；其路径—哈希清单汇总 SHA256 为 `b4fd0f4457060a17b1db8e64a61deba643721533a2cabcdaa7d31a3cd298eeee`。
- B2 旧《测绘》保持 SHA256 `05c725c63beb3226d203cf0c11163a38628cf009b801864ba530cc6430d2957c`。
- 总 README、章程 v0.3、封闭分支登记册和交接文档 v3 均保持本轮开始时哈希；它们不在第 3 轮写入范围内。
- 前两轮增量 ZIP 的 SHA256 分别为 `5bd42844cf4a9abeb3ee4db088408aee7b93f53a26426d5430bef531795a736b` 和 `3ef288437c361ddde4178de46d084acf56d952723cf45f1a04c1622c685b2225`，CRC 检查通过。

### 5. 复跑方式与限制

在本文件所在目录执行：

```bash
PYTHONDONTWRITEBYTECODE=1 python3 '有限状态与函数图独立验算·Finite States and Functional Graphs Independent Checks.py'
```

交付增量包时，还必须按第 1、2、3 轮顺序实际分层解压，并从解压后的 B2 验证目录复跑第 2、3 轮程序；源目录运行不能替代该验收步骤。不得以 Python 的 `-O` 选项关闭断言后再把运行称为本次验收。

程序只核对明确列出的有限实例、固定轨道前缀和精确求值次数。它不证明任意有限映射的一般定理，不证明无限平移轨道永不重复，也不比较未穷举输入上的普遍快慢。后续若修改状态模型、算法伪代码、统一例题、成本公式或输出函数，必须同步更新正文、程序和本记录。

## English Version

### 0. Objects of Verification and Evidentiary Boundary

This log accompanies the Round-3 B2 chapter *Finite States and Functional Graphs* and is dated 5 December 2026. The accompanying program is `有限状态与函数图独立验算·Finite States and Functional Graphs Independent Checks.py`. It uses only the Python standard library and arbitrary-precision integers, with no floating-point orbit, random sampling, or external computer-assisted proof.

Every exhaustive or fixed-instance result is classified as **`FINITE_COMPUTED local`**. These computations replace none of the general proofs D3-P1–D3-P10, do not extrapolate from at most 5 states to an arbitrary finite set, and do not use a finite prefix of \(x\mapsto x+1\) to prove the infinite nonrepetition theorem.

### 1. Independent Methods and Checking Ranges

1. **First-repetition reference algorithm**: Store the first index of every complete state in an associative table and independently return \((\mu,\lambda,x_\mu)\), while checking \(\mu+\lambda\le m\).
2. **Independence of Floyd/Brent**: Each algorithm generates its answer solely through its own pointer advances and counted successor evaluations. Neither calls the first-repetition reference algorithm; reference parameters are used only in assertions after the algorithms return.
3. **Brent block invariant**: At every loop-condition evaluation, \(x_{P-1}\) and \(x_{P-1+\ell}\) are recomputed directly from the initial state and compared with the two pointers, without reusing the algorithm's answer.
4. **Orbit-equality criterion**: For every map–initial-state instance, generate the direct orbit through index \(\mu+3\lambda\), and check for every \(0\le i<j\le\mu+3\lambda\) that equality agrees with the right-hand condition in D3-P3.
5. **Independent functional-graph methods**: Obtain cyclic states by repeatedly deleting indegree-zero vertices, weak components by traversal with directions ignored, directed cycles by following successors from cyclic states, and depths by reverse breadth-first search from all cyclic states. None of these graph algorithms calls an orbit-parameter routine.
6. **Output false positive**: Compute the fixed state sequence and output sequence separately; do not interpret the output sequence as a new state-transition system.
7. **Infinite-translation warning**: For \(x\mapsto x+1\), inspect only finite exact-integer prefixes from three initial states. The general conclusion is proved in the chapter by induction over all indices.

The exhaustive range comprises all \(m^m\) self-maps and every initial state on \(m=1,2,3,4,5\) states:

| State count \(m\) | Number of maps \(m^m\) | Map–initial-state instances \(m^m\cdot m\) |
|---:|---:|---:|
| 1 | 1 | 1 |
| 2 | 4 | 8 |
| 3 | 27 | 81 |
| 4 | 256 | 1,024 |
| 5 | 3,125 | 15,625 |
| Total | **3,413** | **16,739** |

### 2. Actual Checking Results

- All **3,413** maps passed checks of weak components, unique cycles, cyclic states, depths, and bijectivity. The checks covered **5,483** weak components and their **5,483** unique directed cycles.
- In all **16,739** map–initial-state instances, the first-repetition reference algorithm, Floyd, and Brent returned exactly the same \((\mu,\lambda,x_\mu)\).
- Every instance verified Floyd's meeting-time formula, evaluation formula, and \(5(\mu+\lambda)\) bound, as well as Brent's terminal block, detection-phase evaluations, total-evaluation formula, and strict \(4(\mu+\lambda)+1\) bound.
- The largest evaluation counts actually observed in this finite range were **21** for Floyd and **17** for Brent. These are observations over the stated enumeration, not global maxima over all finite maps.
- From 0 in the running example, the checks give \(\mu=3,\lambda=3,x_\mu=3\) and depth vector \((3,2,1,0,0,0,2,3,0)\). Floyd meets at \(t_*=3\) and uses 18 evaluations; Brent terminates at \(P_*=4\), using 6 evaluations for detection and 15 in total.
- From 6, the checks give \(\mu=2,\lambda=3\). Floyd meets at \(t_*=3\) and uses 16 evaluations; Brent terminates at \(P_*=4\) and uses 13 evaluations.
- In the output-false-positive example, the actual parameters are \((2,1)\), whereas first repetition on outputs alone gives the incorrect \((0,2)\).
- From each initial state \(-2,0,3\), the translation-orbit check inspected 101 pairwise-distinct exact integer states. This is only a finite-prefix record.

The program's actual final output is:

```text
small_maps_checked: 3413
map_start_instances_checked: 16739
weak_components_checked: 5483
unique_cycles_checked: 5483
max_floyd_evaluations_observed: 21
max_brent_evaluations_observed: 17
running_example_parameters: mu=3, lambda=3, entrance=3
running_example_depths: [3, 2, 1, 0, 0, 0, 2, 3, 0]
running_example_floyd: meeting=3, evaluations=18
running_example_brent: terminal_power=4, detection_evaluations=6, evaluations=15
from_six: mu=2, lambda=3, Floyd meeting=3/evaluations=16, Brent block=4/evaluations=13
output_false_positive: actual=(mu=2, lambda=1), output-only=(mu=0, lambda=2)
integer_translation_distinct_prefix_length: 101 states per start
FINITE_COMPUTED local only; finite prefixes do not prove the infinite nonrepetition theorem.
ALL ASSERTIONS PASSED / 全部断言通过
ALL ROUND-3 CHECKS PASSED / 第3轮全部检查通过
```

### 3. Text Review, Bilingual Structure, and Parsing

The chapter was actually checked for the following:

- Chinese and English each contain the 10 propositions D3-P1–D3-P10, 12 exercises, and 12 synchronized solutions;
- Each language has 10 numbered third-level sections and 14 fourth-level subsections;
- After normalizing language-specific explanations inside `\text{...}`, all 35 display-formula groups and 421 inline-formula groups match item by item; distinct mathematical symbols were not merged;
- All four local `.md` link occurrences resolve to actual files;
- The chapter and shared *Monographs and Primary Sources* parse completely with Pandoc;
- The bilingual Higgins, Knuth, and Brent entries, evidence levels, and revision records are all present in bibliography v0.3. Floyd 1967 occurs only in an explicit rejection of the misattribution.

Proof review also repaired an organizational gap in the initial D3-P1 draft. It no longer minimizes “tail length” and “period” independently and then pairs them without argument. Instead, the first repetition constructs the parameters, and D3-P2 establishes the global least period, least tail length, and uniqueness together. The small language-side typographical discrepancies found during bilingual formula review were synchronized as well.

The SHA256 values of this round's files before packaging are:

| File | SHA256 |
|---|---|
| *Finite States and Functional Graphs* | `255039a2bc8306a6682f6fb4dd75416dbdd86b2a45448fc6454057d770552762` |
| Independent checking program | `4a4cbc114bd8d203de779528a224490be6106992b79f89b5ccb2ec3106825961` |
| *Monographs and Primary Sources*, v0.3 | `8b4657260836e7c20ef9456b20eaf43e99a54c3a62cea1950545bf1085c32c4c` |

### 4. Old Files and Protected Baselines

- Round-1 *Construction Calibration and Corrections* retains SHA256 `a224e77bd3565a07ab27092688f5d955ad658c92cdf7208fe4192cfba15f8098`; the Round-2 chapter, program, and verification log also retain their original hashes.
- All 26 formal files in B1's Round-9 complete package are byte-identical to the current files on disk. The current B1 directory additionally contains 20 subsequent-work files, which were enumerated but not written this round. Their path-and-hash manifest has aggregate SHA256 `b4fd0f4457060a17b1db8e64a61deba643721533a2cabcdaa7d31a3cd298eeee`.
- The old B2 *Survey* retains SHA256 `05c725c63beb3226d203cf0c11163a38628cf009b801864ba530cc6430d2957c`.
- The main README, charter v0.3, registry of closed branches, and handover document v3 all retain their hashes from the start of this round; none is in Round 3's write scope.
- The first two incremental ZIPs have respective SHA256 values `5bd42844cf4a9abeb3ee4db088408aee7b93f53a26426d5430bef531795a736b` and `3ef288437c361ddde4178de46d084acf56d952723cf45f1a04c1622c685b2225`, and both pass CRC checks.

### 5. Reproduction and Limitations

Run the following command in this file's directory:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 '有限状态与函数图独立验算·Finite States and Functional Graphs Independent Checks.py'
```

For delivery, the Round-1, Round-2, and Round-3 packages must additionally be extracted in that order, and the Round-2 and Round-3 programs must be rerun from the extracted B2 verification directory. A source-directory run does not replace that acceptance step. Running Python with `-O` to disable assertions may not be presented as this acceptance run.

The program checks only the explicitly listed finite instances, fixed orbit prefixes, and exact evaluation counts. It proves no general theorem about arbitrary finite maps, does not prove that the infinite translation orbit never repeats, and does not compare universal speed on inputs outside the enumeration. Any later change to the state model, algorithm pseudocode, running example, cost formulas, or output function requires synchronized updates to the chapter, program, and this log.
