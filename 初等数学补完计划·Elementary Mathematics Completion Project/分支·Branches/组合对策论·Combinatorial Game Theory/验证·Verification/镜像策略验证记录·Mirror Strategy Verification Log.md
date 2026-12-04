# 镜像策略验证记录·Mirror Strategy Verification Log

## 中文版

### 0. 验证对象与证据层级

本记录对应 B1 第 1 轮《方法目录》M1。验证日期为 2026-12-04。分析证明、有限计算与反例分开记录：有限程序只检查明确列出的实例，定理 M1 的全称结论由正文中的不变量证明支持。

随附程序：`镜像策略独立验算·Mirror Strategy Independent Checks.py`。程序只使用合法行动生成与递归胜负定义，不调用 Bouton 定理、二进制异或、Nim 和或 Sprague–Grundy 公式。

### 1. 独立递归定义

设 \(O(p)\) 为位置 \(p\) 的合法后继集合。正规玩法下，当前行动者的胜负递归为

\[
W(p)=\bigvee_{q\in O(p)}\neg W(q),
\qquad O(p)=\varnothing\Rightarrow W(p)=\mathrm{False}.
\]

misère 玩法只改变终端赋值：

\[
W_m(p)=\bigvee_{q\in O(p)}\neg W_m(q),
\qquad O(p)=\varnothing\Rightarrow W_m(p)=\mathrm{True}.
\]

\(W(p)=\mathrm{False}\) 表示当前行动者负，即该位置为 P 位；\(W(p)=\mathrm{True}\) 表示当前行动者胜，即该位置为 N 位。程序对 Nim、取子集合为 \(\{1,2\}\) 的取子博弈以及共享行动额度模型分别生成合法后继。

### 2. 实际复算结果

| 实例 | 程序结果 | 对应正文结论 |
|---|---|---|
| 正规 Nim \((3,3)\) | 当前行动者不胜 | P 位，后手镜像获胜 |
| 正规 Nim \((1,2)\) | 当前行动者胜 | N 位，可移至 \((1,1)\) |
| 正规 Nim \((2,2,2)\) | 当前行动者胜 | N 位，可取完一堆留下 \((2,2)\) |
| 正规 Nim \((1,1)\) | 当前行动者不胜 | P 位 |
| misère Nim \((1,1)\) | 当前行动者胜 | N 位，与正规玩法不同 |
| 取子集合 \(\{1,2\}\) 的 \((3,3)\) | 当前行动者不胜 | \(G_3+G_3\) 为 P 位 |
| 共享额度状态 \((1,1,1)\) | 当前行动者胜 | 一次行动耗尽额度，对手无行动 |

正文具体对局路径也逐步核对了合法后继关系：

\[
(3,3)\to(1,3)\to(1,1)\to(0,1)\to(0,0).
\]

额外有限范围为：正规双堆 Nim 的 \((n,n)\)，\(0\leq n\leq6\)，全部计算为 P 位；正规三堆 Nim 的 \((n,n,n)\)，\(1\leq n\leq4\)，全部计算为 N 位；两个相同的 \(\{1,2\}\) 取子分量，\(0\leq n\leq8\)，全部计算为 P 位。所有这些范围陈述都只是计算快照，不被写成新的全称定理。

程序最终输出为 `ALL ASSERTIONS PASSED / 全部断言通过`。

### 3. 未交由有限递归替代的论证

- **任意 \(G+G\)**：由正文的合法性、不变量与有限终止证明处理，不由 Nim 枚举外推。
- **有偏反例**：Right 在两个 Left 专用标记上都没有合法行动，这是行动集的直接检查，不需要给有偏位置赋 Conway 数。
- **非终止反例**：单位置自环允许无限镜像，不能用声称“所有对局终止”的递归器处理；正文只据此否定定理的越界使用。
- **misère 反例**：终端赋值已经改为当前行动者胜，程序结果确认 \((1,1)\) 与正规玩法相反。

### 4. 文档与链接检查

最终检查覆盖四份 Markdown 正式文档：施工校准与勘误、专著与原始文献、方法目录及本验证记录。检查项目包括：双语包装标题、对应标题序列、表格形状、展示及行内公式多重集合、参考文献键、TODO／占位符、Pandoc 解析和本地相对链接。

验收结果为：四份文档均可由 Pandoc 完整解析；中英文公式与表格结构一致；方法单元中的文献键均能在 B1 书目中回指；本地链接目标存在；未发现 TODO、待补或英文摘要代替完整译文的情况。外部 DOI 与原典入口的核准状态记录于书目，不把单次 HTTP 访问状态扩大解释为文献真伪。

### 5. 复跑方式与限制

在本文件所在目录执行：

```bash
python3 '镜像策略独立验算·Mirror Strategy Independent Checks.py'
```

验算使用 Python 标准库，无需第三方包。递归枚举只覆盖第 2 节列出的有限范围；它不能证明任意无偏博弈的镜像定理，也不能解决一般 misère、有偏或 loopy 博弈。后续若修改正文规则、数值或反例，必须同步修改并复跑程序。

# English Version

## 0. Objects of Verification and Evidentiary Levels

This log accompanies unit M1 of the B1 *Method Catalog*, Round 1. The verification date is 2026-12-04. Analytic proofs, finite computations, and counterexamples are recorded separately: the finite program checks only the explicitly listed instances, while the universal assertion of Theorem M1 is supported by the invariant proof in the main text.

Accompanying program: `镜像策略独立验算·Mirror Strategy Independent Checks.py`. It uses only legal-move generation and recursive winning definitions, never Bouton's theorem, binary XOR, nim-addition, or a Sprague–Grundy formula.

## 1. Independent Recursive Definitions

Let \(O(p)\) be the set of legal successors of position \(p\). Under normal play, the winning status of the player to move satisfies

\[
W(p)=\bigvee_{q\in O(p)}\neg W(q),
\qquad O(p)=\varnothing\Rightarrow W(p)=\mathrm{False}.
\]

Misère play changes only the terminal assignment:

\[
W_m(p)=\bigvee_{q\in O(p)}\neg W_m(q),
\qquad O(p)=\varnothing\Rightarrow W_m(p)=\mathrm{True}.
\]

Here \(W(p)=\mathrm{False}\) means that the player to move loses, so the position is a P-position; \(W(p)=\mathrm{True}\) means that the player to move wins, so it is an N-position. The program generates legal successors separately for Nim, the subtraction game with subtraction set \(\{1,2\}\), and the shared-move-allowance model.

## 2. Actual Recomputed Results

| Instance | Program result | Corresponding conclusion in the text |
|---|---|---|
| Normal-play Nim \((3,3)\) | Player to move does not win | P-position; the second player wins by mirroring |
| Normal-play Nim \((1,2)\) | Player to move wins | N-position; can move to \((1,1)\) |
| Normal-play Nim \((2,2,2)\) | Player to move wins | N-position; can empty one pile and leave \((2,2)\) |
| Normal-play Nim \((1,1)\) | Player to move does not win | P-position |
| Misère Nim \((1,1)\) | Player to move wins | N-position, unlike normal play |
| \((3,3)\) with subtraction set \(\{1,2\}\) | Player to move does not win | \(G_3+G_3\) is a P-position |
| Shared-allowance state \((1,1,1)\) | Player to move wins | One move exhausts the allowance and leaves the opponent without a move |

The concrete line in the main text was also checked one legal successor at a time:

\[
(3,3)\to(1,3)\to(1,1)\to(0,1)\to(0,0).
\]

Additional finite ranges are as follows: \((n,n)\) in normal-play two-pile Nim for \(0\leq n\leq6\), all computed as P-positions; \((n,n,n)\) in normal-play three-pile Nim for \(1\leq n\leq4\), all computed as N-positions; and two identical \(\{1,2\}\)-subtraction components for \(0\leq n\leq8\), all computed as P-positions. Every range statement is only a computational snapshot and is not presented as a new universal theorem.

The program's final output is `ALL ASSERTIONS PASSED / 全部断言通过`.

## 3. Arguments Not Replaced by Finite Recursion

- **Arbitrary \(G+G\)**: Handled by the legality, invariant, and finite-termination proof in the main text, not extrapolated from Nim enumeration.
- **Partizan counterexample**: Right has no legal move on either Left-only marker. This is a direct check of the option sets and requires no Conway-number value.
- **Nonterminating counterexample**: A one-position self-loop permits endless mirroring and cannot be handled by a recursor that presupposes termination. The text uses it only to reject an out-of-scope application of the theorem.
- **Misère counterexample**: The terminal value is changed so that the player to move wins. The program confirms that \((1,1)\) has the opposite status from normal play.

## 4. Document and Link Checks

The final check covers four formal Markdown documents: *Construction Calibration and Corrections*, *Monographs and Primary Sources*, *Method Catalog*, and this verification log. It checks bilingual wrapper headings, corresponding heading sequences, table shapes, multisets of display and inline formulas, bibliographic keys, TODOs/placeholders, Pandoc parsing, and local relative links.

The acceptance result is that all four documents parse completely with Pandoc; Chinese and English formulas and table structures agree; every source key in the method unit resolves to the B1 bibliography; all local link targets exist; and no TODO, unfinished marker, or English abstract substituted for a full translation was found. Verification of external DOIs and primary-source entry points is recorded in the bibliography; a single HTTP access result is not inflated into a judgment about a source's authenticity.

## 5. Reproduction and Limitations

Run the following command in this file's directory:

```bash
python3 '镜像策略独立验算·Mirror Strategy Independent Checks.py'
```

The checks use only the Python standard library and require no third-party package. Recursive enumeration covers only the finite ranges in Section 2. It can neither prove the Mirror Theorem for an arbitrary impartial game nor solve general misère, partizan, or loopy games. Any later change to rules, numbers, or counterexamples in the main text requires a synchronized update and rerun of the program.
