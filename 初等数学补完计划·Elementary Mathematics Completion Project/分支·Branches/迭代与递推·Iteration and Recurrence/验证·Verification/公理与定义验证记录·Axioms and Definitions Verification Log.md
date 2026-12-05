# 公理与定义验证记录·Axioms and Definitions Verification Log

## 中文版

### 0. 验证对象与证据边界

本记录对应 B2 第 2 轮《公理与定义》，验证日期为 2026-12-05。随附程序为 `公理与定义独立验算·Axioms and Definitions Independent Checks.py`，只使用 Python 标准库、任意精度整数和 `Fraction` 精确有理数；没有使用浮点轨道。

程序复核正文中的部分映射、Fibonacci 记忆状态、有理轨道、共轭、小有限映射的重复延伸、二阶递推、形式生成函数系数、有限差分和 Josephus 规则。所有结果均登记为 **`FINITE_COMPUTED local`**：它们不替代 D2-P1—D2-P11 的一般证明，不证明任意轨道周期或收敛，也不把形式级数截断升级为解析恒等式。

### 1. 验算定义与独立方法

1. **轨道**：由当前状态反复应用同一转移生成；有理数全程使用分子／分母精确表示。
2. **递推**：按冻结的系数和初值逐项计算，不使用待核公式作为递推器的内部捷径。
3. **形式级数**：只用明确截断的系数列表、逐系数加法和 Cauchy 乘积；没有给形式变量赋值。
4. **差分**：\(\Delta^ka_0\) 独立按交错二项式和计算，再与 Newton 前向公式对照。
5. **Josephus**：分别实现 D2-P10 的递归、D2-P11 的二进制幂闭式，以及每轮实际删除列表元素的逐步模拟。逐步模拟不复用递推或闭式。
6. **有限映射重复**：穷举状态数 1—4 的全部转移表和全部起点，检测首次完整状态重复，再核对 D2-P3 的后续等式。

### 2. 正文与习题实例的实际结果

| 检查对象 | 实际结果 | 对应正文 |
|---|---|---|
| 部分映射最大已定义段 | \((0,1,2)\)，随后进入吸收停止记录 | R2-1 |
| Fibonacci 状态 | \(s_3=(2,3)\) | R2-2 |
| 有理轨道前四项 | \(0,\frac12,\frac34,\frac78\) | R2-3 |
| 共轭系统 | \(g(y)=(y+2)/2\)，\(y_3=7/4\) | R2-4 |
| 正文二阶例题 | \(a_{10}=1025=1+2^{10}\) | D2-P6 例题 |
| 习题 R2-5 | \(a_{10}=60073=2^{10}+3^{10}\) | 二阶相异根 |
| 重根习题 | 前 101 项与 \(a_n=n\) 一致，且前三项互异 | R2-6；常数形式不可能匹配 |
| 形式生成函数例题 | 截断至 80 次，\(a_{10}=1025\) | D2-P7 例题 |
| 一阶生成函数习题 | \(a_{10}=1023=2^{10}-1\) | R2-7 |
| 平方和 | \(a_{80}=173880\) | D2-P9 例题 |
| Josephus | \(J(13)=11\)，\(J(16)=1\) | R2-9 |
| 恒定输出例子 | 状态在 0、1 间交替，输出恒为 0 | R2-10 |

编写过程中曾把 \(s_3\) 误写为 \((3,5)\)。独立验算首次运行即在 Fibonacci 状态断言处失败；依据 \(a_3=2,a_4=3\)，中英文正文和程序均已修正为 \((2,3)\)，随后全部检查通过。这是一处下标平移错误，不影响 D2-P2 的状态构造本身。

### 3. 额外有限范围

- 对状态数 \(m=1,2,3,4\)，穷举所有 \(m^m\) 个转移表及所有起点，共 **1,114 个有限实例**；首次重复后，实际轨道段满足 D2-P3 的逐项等式。
- 有理轨道 \(x_{n+1}=(x_n+1)/2\) 与共轭轨道均核对 \(0\le n\le99\)；这些计算与全称归纳证明分开记录。
- 两个二阶相异根例题及重根例题均核对 \(0\le n\le100\)。
- 形式几何级数分别取 \(r=-2,0,\frac12,2\)，核对到 80 次系数；正文生成函数的分母乘积和 R2-7 的部分分式也在同一截断范围内复核。
- 平方和核对 \(0\le N\le80\)，并另对 Fibonacci 前 20 项核对 Newton 前向公式。
- Josephus 递推与闭式核对 \(1\le n\le1000\)；独立逐步淘汰模拟核对 \(1\le n\le60\)。两种范围有意分开，不把未模拟到 1000 写成已模拟。

程序最终实际输出：

```text
ALL ASSERTIONS PASSED / 全部断言通过
ALL ROUND-2 CHECKS PASSED / 第2轮全部检查通过
```

### 4. 文档、回指与旧文件检查

本章及共享文献底座检查了双语标题层级、命题／习题／解答数量、表格形状、公式多重集合和本地相对链接。公式比较只规范化 `\text{...}` 内的语言说明及句末标点，不合并不同数学符号。全部文档可由 Pandoc 完整解析。

第 1 轮《施工校准与勘误》的 SHA256 保持为

```text
a224e77bd3565a07ab27092688f5d955ad658c92cdf7208fe4192cfba15f8098
```

《专著与原始文献》由 v0.1 有意升级为 v0.2，新增正典教材及版本差异，修订记录已同步。B1 的 26 份正式文件仍与第 9 轮冻结完整包逐字节一致；B1 后续任务书、C0—C5 补档、章程、登记册和交接文档不在本轮写入范围。

### 5. 复跑方式与限制

在本文件所在目录执行：

```bash
python3 '公理与定义独立验算·Axioms and Definitions Independent Checks.py'
```

交付增量包时，还须从实际解压目录复跑，不能只在本源目录运行。程序只验证明确列出的有限实例和截断系数。它不证明一般轨道的存在唯一性、最小周期整除性、共轭定理、线性递推通解、Newton 公式或 Josephus 闭式；这些全称结论由正文证明承担。后续若修改模型、递推系数、实例、形式系数或 Josephus 规则，必须同步更新程序、正文和本记录。

## English Version

### 0. Objects of Verification and Evidentiary Boundary

This log accompanies the Round-2 B2 chapter *Axioms and Definitions* and is dated 5 December 2026. The accompanying program is `公理与定义独立验算·Axioms and Definitions Independent Checks.py`. It uses only the Python standard library, arbitrary-precision integers, and exact rational numbers represented by `Fraction`; no floating-point orbit is used.

The program checks the chapter's partial map, Fibonacci memory state, rational orbits, conjugacy, repetition in small finite maps, second-order recurrences, formal-generating-function coefficients, finite differences, and the Josephus rule. Every result is classified as **`FINITE_COMPUTED local`**. These computations replace none of the general proofs D2-P1–D2-P11, prove neither periodicity nor convergence of an arbitrary orbit, and do not promote a truncated formal series into an analytic identity.

### 1. Definitions and Independent Methods Used in the Checks

1. **Orbits**: Repeatedly apply the same transition to the current state; rational values retain exact numerators and denominators throughout.
2. **Recurrences**: Generate terms directly from frozen coefficients and initial values, without using the formula being checked as a shortcut inside the generator.
3. **Formal series**: Use explicitly truncated coefficient lists, coefficientwise addition, and the Cauchy product only; no value is assigned to the formal variable.
4. **Differences**: Compute \(\Delta^ka_0\) independently as an alternating binomial sum and compare it with Newton's forward formula.
5. **Josephus**: Implement separately the recurrence D2-P10, the binary-power closed form D2-P11, and a simulation that actually deletes list elements at each step. The simulation reuses neither the recurrence nor the closed form.
6. **Repetition in finite maps**: Exhaustively enumerate every transition table on one through four states and every initial state, detect the first repetition of a complete state, and check the subsequent equalities asserted by D2-P3.

### 2. Actual Results for Chapter and Exercise Instances

| Checked object | Actual result | Location in the text |
|---|---|---|
| Maximal defined segment of the partial map | \((0,1,2)\), followed by the absorbing halt record | R2-1 |
| Fibonacci state | \(s_3=(2,3)\) | R2-2 |
| First four rational-orbit terms | \(0,\frac12,\frac34,\frac78\) | R2-3 |
| Conjugate system | \(g(y)=(y+2)/2\), \(y_3=7/4\) | R2-4 |
| Main second-order example | \(a_{10}=1025=1+2^{10}\) | Example after D2-P6 |
| Exercise R2-5 | \(a_{10}=60073=2^{10}+3^{10}\) | Distinct second-order roots |
| Repeated-root exercise | First 101 terms agree with \(a_n=n\), and the first three are distinct | R2-6; no constant form can match |
| Formal-generating-function example | Through degree 80, \(a_{10}=1025\) | Example after D2-P7 |
| First-order generating-function exercise | \(a_{10}=1023=2^{10}-1\) | R2-7 |
| Sum of squares | \(a_{80}=173880\) | Example after D2-P9 |
| Josephus | \(J(13)=11\), \(J(16)=1\) | R2-9 |
| Constant-output example | States alternate between 0 and 1 while output is identically 0 | R2-10 |

During drafting, \(s_3\) was mistakenly written as \((3,5)\). The first independent run failed precisely at the Fibonacci-state assertion. Since \(a_3=2,a_4=3\), both language versions and the program were corrected to \((2,3)\), after which every check passed. This was an index-shift error and does not affect the state construction D2-P2 itself.

### 3. Additional Finite Ranges

- For each state count \(m=1,2,3,4\), all \(m^m\) transition tables and all initial states were enumerated, giving **1,114 finite instances**. After the first repetition, every checked orbit segment satisfied the pointwise equalities in D2-P3.
- The rational orbit \(x_{n+1}=(x_n+1)/2\) and its conjugate were checked for \(0\le n\le99\). These computations are recorded separately from the universal induction proof.
- Both distinct-root examples and the repeated-root example were checked for \(0\le n\le100\).
- Formal geometric series with \(r=-2,0,\frac12,2\) were checked through degree 80. The denominator product in the main example and the partial fractions in R2-7 were checked over the same truncation range.
- The sum of squares was checked for \(0\le N\le80\), and Newton's forward formula was additionally checked on the first 20 Fibonacci terms.
- Josephus recurrence and closed form were checked for \(1\le n\le1000\); the independent elimination simulation was checked for \(1\le n\le60\). The ranges are deliberately distinct, and no simulation through 1000 is claimed.

The program's actual final output is:

```text
ALL ASSERTIONS PASSED / 全部断言通过
ALL ROUND-2 CHECKS PASSED / 第2轮全部检查通过
```

### 4. Documents, Back-References, and Old-File Checks

The chapter and shared bibliography were checked for bilingual heading levels, proposition/exercise/solution counts, table shapes, multisets of formulas, and local relative links. Formula comparison normalizes only language-specific text inside `\text{...}` and sentence-final punctuation; it does not identify different mathematical symbols. All documents parse completely with Pandoc.

The SHA256 of the Round-1 *Construction Calibration and Corrections* remains

```text
a224e77bd3565a07ab27092688f5d955ad658c92cdf7208fe4192cfba15f8098
```

*Monographs and Primary Sources* was intentionally upgraded from v0.1 to v0.2, adding canonical textbooks and edition discrepancies with a synchronized revision record. B1's 26 formal files remain byte-identical to its frozen Round-9 complete package. B1's subsequent brief, the C0–C5 supplements, charter, registry, and handover document are outside this round's write scope.

### 5. Reproduction and Limitations

Run the following command in this file's directory:

```bash
python3 '公理与定义独立验算·Axioms and Definitions Independent Checks.py'
```

For delivery, the program must also be rerun from the actual extraction directory rather than only in the source directory. It verifies only the explicitly listed finite instances and truncated coefficients. It proves neither existence and uniqueness of general orbits, divisibility of periods, the conjugacy theorem, the general linear-recurrence solution, Newton's formula, nor the Josephus closed form; those universal conclusions rest on the proofs in the chapter. Any later change to models, recurrence coefficients, examples, formal coefficients, or the Josephus rule requires synchronized updates to the program, chapter, and this log.
