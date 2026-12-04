# 核心定理 I 验证记录·Core Theorems I Verification Log

## 中文版

### 0. 验证对象与证据边界

本记录对应 B1 第 3 轮《核心定理 I：后向归纳、Bouton Nim 与 mex》。验证日期为 2026-12-04。随附程序为 `核心定理 I 独立验算·Core Theorems I Independent Checks.py`，只使用 Python 标准库。

程序分别实现后向胜负递归、mex、单位置图 Grundy 递归与整数二进制异或。它没有把第四轮公式 \(g(G+H)=g(G)\oplus g(H)\) 当作前提；多堆 Nim 只检查 Bouton 的 P／N 判据及获胜行动。有限计算支持明确列出的实例，不替代定理 D3-A、D3-B、D3-C、D3-D 的一般证明。

### 1. 验算方法

对每次可取 1 或 2 枚的取子博弈，程序分别递归计算当前行动者是否获胜与 Grundy 值。对 Nim，程序生成所有合法后继，同时独立计算

\[
x=a_1\oplus\cdots\oplus a_k.
\]

非零位置的构造行动使用 \(b_i=a_i\oplus x\)，只有在 \(b_i<a_i\) 时才接受，并逐步验证新位置满足零异或。零异或位置则穷举所有直接后继，确认每个后继都非零。

mex 基础断言为

\[
\operatorname{mex}(\varnothing)=0,
\quad
\operatorname{mex}(\{1,2\})=0,
\quad
\operatorname{mex}(\{0,2\})=1,
\quad
\operatorname{mex}(\{0,1,2\})=3.
\]

### 2. 实际复算结果

取子博弈的前五项为：

| \(n\) | 当前行动者胜 | Grundy 值 |
|---:|---|---:|
| 0 | False | 0 |
| 1 | True | 1 |
| 2 | True | 2 |
| 3 | False | 0 |
| 4 | True | 1 |

程序进一步核对了 \(0\leq n\leq20\) 的 \(g(n)=n\bmod3\) 与胜负关系，并核对单堆 Nim 的 \(0\leq n\leq8\) 均有 \(g(G_n)=n\)。

| Nim 实例 | Nim 和 | 程序核到的结论或构造行动 |
|---|---:|---|
| \((3,3)\) | 0 | 当前行动者不胜 |
| \((2,1)\) | 3 | N 位；行动到 \((1,1)\) |
| \((2,2,2)\) | 2 | N 位；可取完一堆留下 \((2,2)\) |
| \((3,5,6)\) | 0 | P 位；构造器不给出零异或获胜行动 |
| \((3,5,2)\) | 4 | 行动到 \((3,1,2)\)，新 Nim 和为 0 |
| \((7,12,5)\) | 14 | 行动到 \((7,2,5)\)，新 Nim 和为 0 |

程序还检查了零异或位置 \((0,0)\)、\((1,1)\)、\((2,2)\)、\((3,5,6)\)、\((1,2,3)\) 的全部直接后继，均具有非零 Nim 和。

misère 边界得到相反结果：正规 \((1,1)\) 的当前行动者不胜，而 misère \((1,1)\) 的当前行动者胜。单位置自环被直接识别为循环，没有对它调用本章的秩递归。

### 3. 有限覆盖范围

递归胜负与 Bouton 判据的对照覆盖：

- 有序双堆 \(0\leq a,b\leq6\)，共 \(49\) 个位置；
- 排序三堆 \(0\leq a\leq b\leq c\leq4\)，共 \(35\) 个位置。

合计 \(84\) 个位置，全部满足“当前行动者胜当且仅当 Nim 和非零”。这只是有限对照，不被写成 Bouton 定理的证明来源。

程序最终输出为 `ALL ASSERTIONS PASSED / 全部断言通过`。

### 4. 文献修订与全树文档检查

本轮共享书目新增 Zermelo 1913 [P4] 与 Schwalbe–Walker 2001 [T7]，并扩展 Grundy 1939 [P3] 在第 3 轮 mex 递归中的用途。原典会议年 1912、出版年 1913 以及 IMU 扫描地址的 SSL 访问故障均分开记录；没有用访问故障推断原文缺失。

连同既有文件，完整 B1 树现有八份 Markdown 正式文档。最终检查覆盖双语标题层级、表格形状、展示及行内公式多重集合、文献键回指、本地相对链接、未完成标记和 Pandoc 解析。八份文档均通过；本章使用的 [P1]、[P3]、[P4]、[T2]、[T6]、[T7] 均能在共享书目中回指。

除共享书目因新增 [P4]、[T7] 和更新映射而发生本轮修订外，第 1、2 轮其余文件均保持字节不变。第 3 轮增量包因此包含更新后的书目、本章、独立验算程序和本验证记录。

### 5. 复跑方式与限制

在本文件所在目录执行：

```bash
python3 '核心定理 I 独立验算·Core Theorems I Independent Checks.py'
```

程序不证明一般确定性，不计算一般博弈的 SG 和分解，不解决 misère 或有偏博弈，也不对隐式大规模位置图提供多项式时间保证。后续若修改定理中的数值、异或行动或取子规则，必须同步更新并复跑程序。

# English Version

## 0. Objects of Verification and Evidentiary Boundary

This log accompanies the Round 3 B1 chapter *Core Theorems I: Backward Induction, Bouton Nim, and mex*. The verification date is 2026-12-04. The accompanying program is `核心定理 I 独立验算·Core Theorems I Independent Checks.py`, using only the Python standard library.

The program separately implements backward outcome recursion, mex, Grundy recursion on a single position graph, and integer binary XOR. It does not assume the Round 4 formula \(g(G+H)=g(G)\oplus g(H)\). For multi-pile Nim it checks only Bouton's P/N criterion and winning moves. Finite computation supports the explicitly listed instances and does not replace the general proofs of Theorems D3-A, D3-B, D3-C, and D3-D.

## 1. Verification Methods

For the subtraction game allowing removal of 1 or 2 stones, the program recursively computes both whether the player to move wins and the Grundy value. For Nim, it generates every legal successor while independently computing

\[
x=a_1\oplus\cdots\oplus a_k.
\]

For a nonzero position, the constructive move uses \(b_i=a_i\oplus x\) and is accepted only when \(b_i<a_i\); the new position is then checked to have XOR zero. For a zero-XOR position, every immediate successor is enumerated and checked to be nonzero.

The elementary mex assertions are

\[
\operatorname{mex}(\varnothing)=0,
\quad
\operatorname{mex}(\{1,2\})=0,
\quad
\operatorname{mex}(\{0,2\})=1,
\quad
\operatorname{mex}(\{0,1,2\})=3.
\]

## 2. Actual Recomputed Results

The first five subtraction-game values are:

| \(n\) | Player to move wins | Grundy value |
|---:|---|---:|
| 0 | False | 0 |
| 1 | True | 1 |
| 2 | True | 2 |
| 3 | False | 0 |
| 4 | True | 1 |

The program additionally checked \(g(n)=n\bmod3\) and the corresponding outcome relation for \(0\leq n\leq20\), and verified \(g(G_n)=n\) for one-pile Nim with \(0\leq n\leq8\).

| Nim instance | Nim-sum | Conclusion or constructed move checked by the program |
|---|---:|---|
| \((3,3)\) | 0 | Player to move does not win |
| \((2,1)\) | 3 | N-position; move to \((1,1)\) |
| \((2,2,2)\) | 2 | N-position; can empty one pile and leave \((2,2)\) |
| \((3,5,6)\) | 0 | P-position; the constructor gives no zero-XOR winning move |
| \((3,5,2)\) | 4 | Move to \((3,1,2)\), whose new nim-sum is 0 |
| \((7,12,5)\) | 14 | Move to \((7,2,5)\), whose new nim-sum is 0 |

The program also checked every immediate successor of the zero-XOR positions \((0,0)\), \((1,1)\), \((2,2)\), \((3,5,6)\), and \((1,2,3)\); every successor has nonzero nim-sum.

The misère boundary gives the opposite result: the player to move does not win at normal-play \((1,1)\), but does win at misère \((1,1)\). The one-position self-loop was directly identified as a cycle, and this chapter's rank recursion was not applied to it.

## 3. Finite Coverage

The comparison between recursive outcomes and Bouton's criterion covers:

- Ordered pairs with \(0\leq a,b\leq6\), totaling \(49\) positions;
- Sorted triples with \(0\leq a\leq b\leq c\leq4\), totaling \(35\) positions.

The total is \(84\) positions, all satisfying “the player to move wins if and only if the nim-sum is nonzero.” This is only a finite comparison and is not presented as the source of the proof of Bouton's theorem.

The program's final output is `ALL ASSERTIONS PASSED / 全部断言通过`.

## 4. Bibliographic Revision and Whole-Tree Document Checks

In this round, the shared bibliography adds Zermelo 1913 [P4] and Schwalbe–Walker 2001 [T7], and extends the stated use of Grundy 1939 [P3] to mex recursion in Round 3. The original paper's congress year 1912, publication year 1913, and the SSL access failure at the IMU scan address are recorded separately; no inference of nonexistence is drawn from the access failure.

Including the existing files, the complete B1 tree now contains eight formal Markdown documents. The final checks cover bilingual heading hierarchies, table shapes, multisets of display and inline formulas, bibliographic-key back-references, local relative links, unfinished markers, and Pandoc parsing. All eight documents pass; every key used in this chapter—[P1], [P3], [P4], [T2], [T6], and [T7]—resolves to the shared bibliography.

Except for the shared bibliography, revised in this round by adding [P4] and [T7] and updating the map, all other Round 1 and Round 2 files remain byte-for-byte unchanged. The Round 3 increment therefore contains the updated bibliography, this chapter, the independent-check program, and this verification log.

## 5. Reproduction and Limitations

Run the following command in this file's directory:

```bash
python3 '核心定理 I 独立验算·Core Theorems I Independent Checks.py'
```

The program proves neither general determinacy nor SG sum decomposition for general games. It solves neither misère nor partizan games and gives no polynomial-time guarantee for implicitly described large position graphs. Any later change to numerical values, XOR moves, or subtraction rules in the theorem chapter requires a synchronized program update and rerun.
