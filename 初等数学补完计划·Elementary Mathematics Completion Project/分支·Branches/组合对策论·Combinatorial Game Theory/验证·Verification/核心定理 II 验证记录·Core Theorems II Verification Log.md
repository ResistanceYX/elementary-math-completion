# 核心定理 II 验证记录·Core Theorems II Verification Log

## 中文版

### 0. 验证对象与证据边界

本记录对应 B1 第 4 轮《核心定理 II：Sprague–Grundy 定理与和博弈分解》。验证日期为 2026-12-04。随附程序为 `核心定理 II 独立验算·Core Theorems II Independent Checks.py`，只使用 Python 标准库。

程序分别实现合法后继生成、后向胜负递归与单位置图 mex 递归。对多堆 Nim、多个取子分量以及异规则混合和，Grundy 值都直接在**整体和位置**上计算；异或只在断言中作为独立对照，没有写入这些递归的定义。有限计算支持明确列出的实例，不替代定理 D4-A、推论 D4-B1／D4-B2、定理 D4-C 的一般证明。

### 1. 验算方法

对排序后的 Nim 位置 \((a,b,c)\)，程序逐堆生成所有 \(0\leq a'<a\) 的合法行动；对取子和位置，程序逐分量生成取 1 或 2 枚后的位置；对混合和 \(G_a+S_n\)，程序分别生成 Nim 分量与取子分量的行动。随后直接计算

\[
g(p)=\operatorname{mex}\{g(q):q\in O(p)\},
\]

并分别对照

\[
g(a_1,\ldots,a_k)=a_1\oplus\cdots\oplus a_k,
\]

\[
g(S_{n_1}+\cdots+S_{n_k})
=(n_1\bmod3)\oplus\cdots\oplus(n_k\bmod3),
\]

以及

\[
g(G_a+S_n)=a\oplus(n\bmod3).
\]

每个位置还独立递归计算当前行动者是否获胜，并检查其等价于总 Grundy 值非零。对总值为零的位置，程序确认没有进入零值的直接后继；对总值非零的位置，程序确认最高位／较小目标构造至少给出一个合法零值后继。

程序另行枚举**全部**零值直接后继，与构造器输出比较。这专门检查“保证存在的构造”与“所有获胜行动”不能混为一谈：目标值小于原值是最高位构造所用充分条件，不是所有获胜行动都必须满足的条件。

### 2. 有限覆盖范围与实际结果

| 验算族 | 有限范围 | 位置数 | 全部通过的断言 |
|---|---|---:|---|
| 排序三堆 Nim | \(0\leq a\leq b\leq c\leq6\) | 84 | 直接 mex 值等于三堆异或；胜负与零值判据一致；构造行动合法且进入零值 |
| 排序三取子分量 | \(0\leq a\leq b\leq c\leq12\) | 455 | 直接 mex 值等于三个模 3 值的异或；胜负、构造与全部零值后继一致 |
| Nim 与取子混合和 | \(0\leq a\leq7\)，\(0\leq n\leq12\) | 104 | 直接 mex 值等于 \(a\oplus(n\bmod3)\)；胜负与构造断言通过 |

合计直接复算 \(643\) 个和位置。混合和还分别在同样的 \(104\) 个有限外加上下文 \(G_a\) 中，对照 \(G_a+S_n\) 与 \(G_a+G_{n\bmod3}\) 的递归胜负，结果全部一致。这只是定理 D4-C 的有限实例检查，不被写成“所有博弈、所有外加分量”的计算证明。

书中重点例子的程序结果如下：

| 实例 | 直接复算总值 | 进入 P 位的行动或结论 |
|---|---:|---|
| Nim \((3,5,6)\) | 0 | P 位，无零值直接后继 |
| Nim \((3,5,2)\) | 4 | 可行动到 \((3,1,2)\)，新总值为 0 |
| \((S_4,S_7)\) | 0 | P 位，无零值直接后继 |
| \((S_4,S_8)\) | 3 | 全部获胜行动为 \(S_4\to S_2\) 与 \(S_8\to S_7\)；最高位构造只给出后者 |
| \((S_4,S_8,S_{11})\) | 1 | 唯一获胜行动为 \(S_4\to S_3\) |
| \(G_5+S_4\) | 4 | 行动到 \(G_1+S_4\)，新总值为 0 |
| \(G_2+S_2\) | 0 | P 位，无零值直接后继 |

镜像实例中，程序对 \(0\leq n\leq12\) 核对 \(G_n+G_n\) 与 \(S_n+S_n\) 的直接 Grundy 值都为 0。另核对 \(G_0\) 与 \(G_1+G_1\) 的值均为 0，但后者确有合法后继，且 Nim 最长对局数分别为 0 与 2，支持“等价不等于同构、零值不等于终端”的正文说明。

### 3. 失效边界的复算

正规 \((1,1)\) 的当前行动者不胜，而 misère \((1,1)\) 的当前行动者胜；二者局部单堆值的异或都为 \(1\oplus1=0\)。这确认终端规则不能被暗中替换。

共享额度模型设为：两个一堆分量，每步只能取 1 枚，全局只允许一次行动。当前行动者取完任一堆后，对方因共享额度耗尽而无行动，故当前行动者胜。若误把两个局部值作异或，却会预测 0；该对象因分量耦合而不是普通析取和。

对自环方程

\[
g=\operatorname{mex}\{g\},
\]

程序核对 \(0\leq n\leq64\) 均不满足 \(n=\operatorname{mex}\{n\}\)。正文另行给出对所有非负整数的直接证明；这 \(65\) 个数值检查只作程序一致性复核。

### 4. 全树文档与旧文件完整性检查

连同本轮新增文件，完整 B1 树现有十份 Markdown 正式文档与四个独立验算程序。最终检查覆盖双语标题相对层级、表格形状、展示及行内公式多重集合、文献键回指、本地相对链接、未完成标记、Pandoc 实际解析出的 Math／Link 节点，以及四个程序的语法和实际运行。

本章使用的 [P1]、[P2]、[P3]、[T2]、[T4]、[T6] 均回指既有共享书目。本轮没有新增或改写书目条目，也没有修改第 1—3 轮任何既有文件；施工前记录的既有文件 SHA256 在第四轮完成后逐一复核保持一致。第 4 轮增量包因此只包含本章、独立验算程序和本验证记录。

### 5. 复跑方式与限制

在本文件所在目录执行：

```bash
python3 '核心定理 II 独立验算·Core Theorems II Independent Checks.py'
```

程序最终输出为 `ALL ASSERTIONS PASSED / 全部断言通过`。程序不证明一般 SG 定理，不计算任意有限无偏博弈的通用规范化，不解决 misère、有偏或 loopy 博弈，也不对隐式大规模位置图提供多项式时间保证。后续若修改正文中的数值、分量规则、获胜行动或失效反例，必须同步更新并复跑程序。

# English Version

## 0. Objects of Verification and Evidentiary Boundary

This log accompanies the Round 4 B1 chapter *Core Theorems II: The Sprague–Grundy Theorem and Decomposition of Sums*. The verification date is 2026-12-04. The accompanying program is `核心定理 II 独立验算·Core Theorems II Independent Checks.py`, using only the Python standard library.

The program separately implements legal-successor generation, backward outcome recursion, and mex recursion on a single position graph. For multi-pile Nim, several subtraction components, and mixed-rule sums, every Grundy value is computed directly on the **overall sum position**. XOR appears only as an independent comparison in assertions and is not built into those recursive definitions. Finite computation supports the explicitly listed instances and does not replace the general proofs of Theorem D4-A, Corollaries D4-B1/D4-B2, or Theorem D4-C.

## 1. Verification Methods

For a sorted Nim position \((a,b,c)\), the program generates every legal move \(0\leq a'<a\) pile by pile. For a subtraction sum, it generates the position after removing 1 or 2 stones component by component. For a mixed sum \(G_a+S_n\), it separately generates moves in the Nim component and the subtraction component. It then directly computes

\[
g(p)=\operatorname{mex}\{g(q):q\in O(p)\},
\]

and compares respectively with

\[
g(a_1,\ldots,a_k)=a_1\oplus\cdots\oplus a_k,
\]

\[
g(S_{n_1}+\cdots+S_{n_k})
=(n_1\bmod3)\oplus\cdots\oplus(n_k\bmod3),
\]

and

\[
g(G_a+S_n)=a\oplus(n\bmod3).
\]

At every position, the program also independently computes by recursion whether the player to move wins and checks equivalence to a nonzero total Grundy value. For a zero-total position, it confirms that no immediate successor has value zero. For a nonzero-total position, it confirms that the highest-bit/smaller-target construction supplies at least one legal zero-valued successor.

The program separately enumerates **every** immediate successor of value zero and compares that set with the constructor's output. This specifically checks that “a construction guaranteed to exist” and “all winning moves” cannot be conflated: a target smaller than the original value is a sufficient condition used by the highest-bit construction, not a condition that every winning move must satisfy.

## 2. Finite Coverage and Actual Results

| Verification family | Finite range | Positions | Assertions passing throughout |
|---|---|---:|---|
| Sorted three-pile Nim | \(0\leq a\leq b\leq c\leq6\) | 84 | Direct mex equals three-pile XOR; outcomes agree with the zero-value criterion; constructed moves are legal and enter zero |
| Sorted triples of subtraction components | \(0\leq a\leq b\leq c\leq12\) | 455 | Direct mex equals XOR of the three residues modulo 3; outcomes, construction, and all zero-valued successors agree |
| Mixed Nim and subtraction sums | \(0\leq a\leq7\), \(0\leq n\leq12\) | 104 | Direct mex equals \(a\oplus(n\bmod3)\); outcome and construction assertions pass |

The total is \(643\) directly recomputed sum positions. In the same \(104\) finite added contexts \(G_a\), mixed sums also compare the recursive outcomes of \(G_a+S_n\) and \(G_a+G_{n\bmod3}\), with agreement throughout. These are only finite instance checks for Theorem D4-C, not a computational proof for “every game and every added component.”

The program's results for the principal examples in the chapter are:

| Instance | Directly recomputed total value | Moves into P or conclusion |
|---|---:|---|
| Nim \((3,5,6)\) | 0 | P-position; no immediate successor of value zero |
| Nim \((3,5,2)\) | 4 | Can move to \((3,1,2)\), whose new total value is 0 |
| \((S_4,S_7)\) | 0 | P-position; no immediate successor of value zero |
| \((S_4,S_8)\) | 3 | All winning moves are \(S_4\to S_2\) and \(S_8\to S_7\); the highest-bit construction gives only the latter |
| \((S_4,S_8,S_{11})\) | 1 | The unique winning move is \(S_4\to S_3\) |
| \(G_5+S_4\) | 4 | Move to \(G_1+S_4\), whose new total value is 0 |
| \(G_2+S_2\) | 0 | P-position; no immediate successor of value zero |

For mirror instances, the program checks for \(0\leq n\leq12\) that both \(G_n+G_n\) and \(S_n+S_n\) have direct Grundy value 0. It also checks that \(G_0\) and \(G_1+G_1\) both have value 0, while the latter does have legal successors and their longest Nim plays have respective lengths 0 and 2. This supports the chapter's statements that equivalence is not isomorphism and zero value is not terminality.

## 3. Recomputation of Failure Boundaries

The player to move does not win at normal-play \((1,1)\), but does win at misère \((1,1)\); the XOR of the local one-pile values is \(1\oplus1=0\) in both cases. This confirms that the terminal rule cannot be replaced silently.

The shared-allowance model has two one-pile components, removes exactly 1 stone per move, and permits only one global move. After the player to move empties either pile, the opponent has no move because the shared allowance is exhausted, so the initial player wins. Incorrectly XORing the two local values would predict 0; component coupling prevents this object from being an ordinary disjunctive sum.

For the self-loop equation

\[
g=\operatorname{mex}\{g\},
\]

the program checks that \(n=\operatorname{mex}\{n\}\) fails for every \(0\leq n\leq64\). The chapter separately gives a direct proof for every nonnegative integer; these \(65\) numerical checks only cross-check program consistency.

## 4. Whole-Tree Document and Existing-File Integrity Checks

Including this round's additions, the complete B1 tree now contains ten formal Markdown documents and four independent-check programs. Final checks cover relative bilingual heading hierarchies, table shapes, multisets of display and inline formulas, source-key back-references, local relative links, unfinished markers, Math/Link nodes actually parsed by Pandoc, and syntax and actual execution of all four programs.

Every key used in the chapter—[P1], [P2], [P3], [T2], [T4], and [T6]—resolves to the existing shared bibliography. This round neither adds nor rewrites a bibliographic entry and does not modify any existing file from Rounds 1–3. The SHA256 values of existing files recorded before construction were checked individually after Round 4 and remained unchanged. The Round 4 increment therefore contains only this chapter, its independent-check program, and this verification log.

## 5. Reproduction and Limitations

Run the following command in this file's directory:

```bash
python3 '核心定理 II 独立验算·Core Theorems II Independent Checks.py'
```

The program's final output is `ALL ASSERTIONS PASSED / 全部断言通过`. It does not prove the general SG theorem, compute a universal normal form for arbitrary finite impartial games, solve misère, partizan, or loopy games, or give a polynomial-time guarantee for implicitly described large position graphs. Any later change to numerical values, component rules, winning moves, or failure counterexamples in the chapter requires a synchronized program update and rerun.
