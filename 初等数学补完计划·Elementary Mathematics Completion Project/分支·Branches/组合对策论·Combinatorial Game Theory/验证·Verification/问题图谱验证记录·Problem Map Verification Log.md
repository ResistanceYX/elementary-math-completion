# 问题图谱验证记录·Problem Map Verification Log

## 中文版

### 0. 验证对象与证据边界

本记录对应 B1 第 8 轮[《问题图谱与研究边界：编码、复杂度与开放状态》](../专著·Treatise/问题图谱与研究边界·Problem%20Map%20and%20Research%20Boundaries.md)。验证日期为 2026-12-04。随附程序为 `问题图谱独立验算·Problem Map Independent Checks.py`，只使用 Python 标准库。

程序复核显式 DAG 算法、Nim 紧凑算法、Kayles 有限基段与直接子集分解、Grundy's game 有限前缀，以及问题登记的字段形状。程序不重新证明外部 PSPACE 归约，不重现固定 \(8\times8\) 或 \(11\times11\) Domineering 的大型搜索，也不把有限前缀升级为无限周期结论。

### 1. 验算方法

#### 1.1 显式 DAG 与 Nim

DAG 检查枚举五个标号顶点且只允许小编号指向大编号的全部图。可能边共十条，所以

\[
2^{10}=1024,
\qquad
5\cdot1024=5120
\]

分别给出图数和逐图顶点位置数。对每个图，程序用逆拓扑算法计算胜负和 Grundy 值，再用无备忘朴素递归独立计算同一答案；此外逐位置检查 mex 的目标值不在后继集中、每个更小非负整数均由后继实现，并核对先手胜当且仅当 Grundy 值非零。

Nim 检查覆盖一堆、两堆、三堆且每堆大小在 0 至 15 内的全部有序堆组，共

\[
16+256+4096=4368
\]

个位置。程序直接枚举每堆可减到的所有较小值，与公式

\[
s=a_1\oplus\cdots\oplus a_k,
\qquad
b=a_i\oplus s
\]

给出的全部获胜行动逐一比较，并检查每个公式行动确实把新异或值变为零。另用三个含大整数或全零堆的实例检查任意精度运算；这些实例不伪装成穷举。

#### 1.2 Kayles 与 Grundy's game

Kayles 程序按移除一根或相邻两根后的行分裂递归计算 \(g(0),\ldots,g(400)\)。它核对正文的 0 至 82 初值表、83 至 166 的周期基段、167 至 400 的额外有限延伸、\(g(70)=6\neq2=g(82)\)，以及所算范围内最后一个周期失配下标为 70。

对至多八根木柱的全部 256 个子集位置，另一路递归直接枚举“删去当前一根木柱”与“删去当前相邻两根木柱”的行动；独立分解器则先把子集分成极大连续行，再对各行 Grundy 值求异或。两路结果必须一致。正文中的无限结论

\[
g(n+12)=g(n),
\qquad n\geq71
\]

由 D8-D 的双向强归纳证明，不能由上述有限计算替代。

Grundy's game 程序按不等分裂递归计算前 512 项，并与 OEIS A002188 的 43 项公开前缀交叉核对。该检查既不搜索一个有限重复块就宣布周期，也不因未见周期就宣布永不周期。

### 2. 有限覆盖范围与实际结果

| 验算族 | 有限范围 | 实际结果 |
|---|---|---|
| 显式 DAG | 1024 个图、5120 个顶点位置 | 快速算法、朴素递归、mex 两项性质和胜负—Grundy 对照全部通过 |
| 小型 Nim | 4368 个有序位置 | 公式行动集与全部减堆行动的暴力枚举完全一致 |
| 大整数 Nim | 3 个附加实例 | 公式行动合法且新异或值为零；全零实例无获胜行动 |
| Kayles 初值与基段 | 0 至 166 | 正文初值、周期基段和最后例外 70 全部吻合 |
| Kayles 有限延伸 | 167 至 400 | 所算范围内继续满足周期公式，仅作有限延伸证书 |
| Kayles 直接状态 | 至多八根木柱的 256 个子集 | 直接删柱递归与独立行异或分解完全一致 |
| Grundy's game | 前 512 项及 OEIS 前 43 项 | 前缀完全一致；开放状态不变 |
| 问题登记形状 | Q01—Q12，共 12 条 | 七字段、核查日期、开放证据属性和 local／external 标记齐全 |

程序最终输出 `ALL ASSERTIONS PASSED / 全部断言通过` 与 `ALL ROUND-8 CHECKS PASSED`。本次实际运行没有断言失败。

### 3. 可复跑摘要与输出边界

为便于逐字节之外的序列复核，程序输出以下摘要：

| 序列 | 范围 | SHA256 |
|---|---|---|
| Kayles Grundy 值 | \(g(0),\ldots,g(400)\) | `6e3d735cc17f271be1622d785596126173a494c244f0f232ef6415f7cf1be5f7` |
| Grundy's game 值 | \(h(0),\ldots,h(511)\) | `5d57d19dd2bb33f1950642423c60bedd63bf3df65eb03759faab0e5e953fa583` |

摘要只用于识别本次计算的序列内容，不是数学正确性的密码学证明。数学正确性仍来自递归定义、独立对照和正文证明；摘要本身也不证明外部大型计算或开放状态。

### 4. 外部结果与开放状态的证据边界

- D8-A、D8-B、D8-C、D8-D 是本书正文证明；程序只复核其指定有限实例或有限基段。
- Node-Kayles、Directed Generalized Geography、Amazons 与 AMAZONS-2 的 PSPACE-完备性由 [P6]—[P8] 支持，本书不声称独立复现其全部归约。
- 固定 \(8\times8\) 与 \(11\times11\) Domineering 结果登记为 `FINITE_COMPUTED external`，来源为 [P9]、[P10]；本轮没有重跑原始大型搜索。
- 一般 Domineering 与一般网格 Cram 的精确复杂度登记为 `OPEN_AS_OF`，附加 PSPACE 上界；Grundy's game 最终周期性同样登记为 `OPEN_AS_OF`。
- Arc-Kayles 的 2026 年完备性证明登记为 `PREPRINT_CLAIM`，来源为 [P12]，不升级为同行评审定论，也不转移到 Cram 或 Domineering。
- 上述来源键均在[共享书目](../专著与原始文献·Monographs%20and%20Primary%20Sources.md)中，第 8 轮修订记录与防污染规则同步保留。

### 5. 全树文档、旧文件完整性与复跑

连同本轮新增文件，完整 B1 树现有 \(17\) 份 Markdown 正式文档与 \(8\) 个独立验算程序。最终检查覆盖双语标题相对层级、表格形状、展示及行内公式多重集合、文献键回指、本地相对链接、未完成标记、Pandoc 实际解析出的 Math／Link 节点，以及八个程序的语法和实际运行。

施工前基线记录 \(22\) 份旧文件。本轮仅按授权修订共享书目；其余 \(21\) 份旧文件必须保持 SHA256 不变。第 8 轮增量包只包含新正文、新独立验算、本验证记录和修订后的共享书目，共四份文件。

在本文件所在目录执行：

```bash
python3 '问题图谱独立验算·Problem Map Independent Checks.py'
```

程序不提供任意隐式棋盘的多项式求解器，不证明 Grundy's game 的无限周期性质，不决定 Domineering 或 Cram 的精确复杂度，也不替代外部论文的同行评审状态。后续若修改规则、有限范围、状态日期或文献结论，必须同步更新正文、程序和本记录并重新验收。

# English Version

## 0. Objects of Verification and Evidentiary Boundary

This log accompanies the Round 8 B1 chapter [Problem Map and Research Boundaries: Encodings, Complexity, and Open Status](../专著·Treatise/问题图谱与研究边界·Problem%20Map%20and%20Research%20Boundaries.md). The verification date is 2026-12-04. The accompanying program is `问题图谱独立验算·Problem Map Independent Checks.py`, using only the Python standard library.

The program checks the explicit-DAG algorithm, the compact Nim algorithm, the finite Kayles base segment and direct subset decomposition, the finite Grundy's game prefix, and the field shapes of the problem registrations. It does not reprove external PSPACE reductions, reproduce the large searches for fixed \(8\times8\) or \(11\times11\) Domineering, or upgrade a finite prefix into an infinite periodicity conclusion.

## 1. Verification Methods

### 1.1 Explicit DAGs and Nim

The DAG check enumerates every graph on five labeled vertices whose edges may point only from a smaller label to a larger label. There are ten possible edges, so

\[
2^{10}=1024,
\qquad
5\cdot1024=5120
\]

give respectively the number of graphs and the number of vertex positions counted graph by graph. For every graph, the program computes outcomes and Grundy values by the reverse-topological algorithm and independently computes the same answers by naive recursion without memoization. It also checks at every position that the mex target is absent from the successor set and every smaller nonnegative integer is realized by a successor, and that the player to move wins exactly when the Grundy value is nonzero.

The Nim check covers every ordered tuple with one, two, or three heaps and every heap size from 0 through 15, for a total of

\[
16+256+4096=4368
\]

positions. The program directly enumerates every smaller value to which each heap can be reduced and compares the resulting set with all winning moves given by

\[
s=a_1\oplus\cdots\oplus a_k,
\qquad
b=a_i\oplus s
\]

It also checks that every formula move makes the new XOR zero. Three additional examples containing large integers or all-zero heaps check arbitrary-precision arithmetic; these examples are not presented as exhaustive enumeration.

### 1.2 Kayles and Grundy's Game

The Kayles program computes \(g(0),\ldots,g(400)\) by the row-splitting recurrence after removing one pin or two adjacent pins. It checks the chapter's initial-value table from 0 through 82, the periodic base segment from 83 through 166, an additional finite extension from 167 through 400, \(g(70)=6\neq2=g(82)\), and that the last periodicity mismatch in the computed range is at index 70.

For all 256 subset positions on at most eight pins, a second recursion directly enumerates moves deleting one currently present pin or two currently adjacent pins. An independent decomposer first splits each subset into maximal consecutive rows and then XORs their Grundy values. The two routes must agree. The infinite conclusion in the chapter,

\[
g(n+12)=g(n),
\qquad n\geq71
\]

is proved by the two-way strong induction in D8-D and cannot be replaced by the finite computations above.

The Grundy's game program computes the first 512 values by the unequal-split recurrence and cross-checks them against the public 43-value prefix of OEIS A002188. It neither declares periodicity upon seeing a finite repeated block nor declares non-periodicity upon failing to see one.

## 2. Finite Coverage and Actual Results

| Verification family | Finite scope | Actual result |
|---|---|---|
| Explicit DAGs | 1024 graphs and 5120 vertex positions | Fast algorithm, naive recursion, both mex properties, and outcome–Grundy comparison all pass |
| Small Nim | 4368 ordered positions | Formula move sets agree exactly with brute enumeration of all heap-reduction moves |
| Large-integer Nim | 3 additional examples | Formula moves are legal and make the new XOR zero; the all-zero example has no winning move |
| Kayles initial values and base | 0 through 166 | Chapter initial values, periodic base segment, and last exception 70 all agree |
| Kayles finite extension | 167 through 400 | The periodic formula continues throughout the computed range, solely as a finite extension certificate |
| Kayles direct states | 256 subsets on at most eight pins | Direct pin-deletion recursion and independent row-XOR decomposition agree exactly |
| Grundy's game | First 512 values and the OEIS first 43 | Prefixes agree exactly; open status is unchanged |
| Problem-registration shapes | Q01–Q12, 12 entries | Seven fields, verification dates, open-evidence attributes, and local/external markers are present |

The program ends with `ALL ASSERTIONS PASSED / 全部断言通过` and `ALL ROUND-8 CHECKS PASSED`. No assertion failed in the actual run.

## 3. Rerunnable Digests and Output Boundaries

For sequence comparison beyond byte-level file checks, the program prints these digests:

| Sequence | Range | SHA256 |
|---|---|---|
| Kayles Grundy values | \(g(0),\ldots,g(400)\) | `6e3d735cc17f271be1622d785596126173a494c244f0f232ef6415f7cf1be5f7` |
| Grundy's game values | \(h(0),\ldots,h(511)\) | `5d57d19dd2bb33f1950642423c60bedd63bf3df65eb03759faab0e5e953fa583` |

A digest only identifies the sequence content produced by this computation; it is not a cryptographic proof of mathematical correctness. Correctness still rests on the recursive definitions, independent comparisons, and chapter proofs. The digests also prove neither external large computations nor open status.

## 4. Evidentiary Boundaries for External Results and Open Status

- D8-A, D8-B, D8-C, and D8-D are proved in this book; the program checks only their specified finite instances or finite base segments.
- PSPACE-completeness of Node-Kayles, Directed Generalized Geography, Amazons, and AMAZONS-2 is supported by [P6]–[P8]; the book does not claim independent reproduction of every reduction.
- Fixed \(8\times8\) and \(11\times11\) Domineering results are registered as `FINITE_COMPUTED external`, with sources [P9] and [P10]; this round did not rerun the original large searches.
- The exact complexities of general Domineering and general grid Cram are `OPEN_AS_OF`, with an additional PSPACE upper bound; eventual periodicity of Grundy's game is likewise `OPEN_AS_OF`.
- The 2026 Arc-Kayles completeness proof is registered as `PREPRINT_CLAIM`, with source [P12]. It is not upgraded to a peer-reviewed settled theorem and is not transferred to Cram or Domineering.
- All source keys above resolve in the [shared bibliography](../专著与原始文献·Monographs%20and%20Primary%20Sources.md), where the Round 8 revision record and contamination-exclusion rules are preserved.

## 5. Whole-Tree Documents, Old-File Integrity, and Reproduction

Including this round's additions, the complete B1 tree contains \(17\) formal Markdown documents and \(8\) independent-check programs. Final checks cover relative bilingual heading hierarchies, table shapes, multisets of display and inline formulas, source-key back-references, local relative links, unfinished markers, Math/Link nodes actually parsed by Pandoc, and syntax and actual execution of all eight programs.

The preconstruction baseline records \(22\) old files. This round revises only the shared bibliography as authorized; the other \(21\) old files must retain unchanged SHA256 values. The Round 8 increment contains only the new chapter, new independent-check program, this verification log, and the revised shared bibliography: four files in total.

Run the following command in this file's directory:

```bash
python3 '问题图谱独立验算·Problem Map Independent Checks.py'
```

The program supplies no polynomial solver for arbitrary implicit boards, proves no infinite periodicity property of Grundy's game, decides no exact complexity of Domineering or Cram, and does not replace the peer-review status of external papers. Any later change to rules, finite ranges, status dates, or literature conclusions requires synchronized updates to the chapter, program, and this log, followed by fresh acceptance checks.
