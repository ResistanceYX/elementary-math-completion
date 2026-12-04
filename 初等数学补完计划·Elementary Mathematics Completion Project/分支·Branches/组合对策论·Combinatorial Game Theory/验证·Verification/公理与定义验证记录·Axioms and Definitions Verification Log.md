# 公理与定义验证记录·Axioms and Definitions Verification Log

## 中文版

### 0. 验证对象与证据边界

本记录对应 B1 第 2 轮《公理与定义》。验证日期为 2026-12-04。随附程序为 `公理与定义独立验算·Axioms and Definitions Independent Checks.py`，只使用 Python 标准库。

程序处理有序多堆 Nim 的有限位置图，独立检查合法可选项、最长路径秩、具体正规／misère 终端结果和可达位置数。它不使用 Bouton 定理、异或 Nim 和、mex 或 Sprague–Grundy 公式。有限枚举不替代命题 D2-A、D2-B 的一般证明，也不提前证明所有位置的 P／N 穷尽互斥性。

### 1. 验算定义

有序位置写为 \(p=(a_0,\ldots,a_{k-1})\)。直接可选项由程序逐堆生成：选择一个非空堆，把它变为任意更小的非负整数，其余堆不变。

秩按有限有向无环图递归计算：

\[
\rho(p)=
\begin{cases}
0,&O(p)=\varnothing,\\[2pt]
1+\displaystyle\max_{q\in O(p)}\rho(q),&O(p)\neq\varnothing.
\end{cases}
\]

正规玩法把无行动位置赋为当前行动者负，misère 玩法把同一位置赋为当前行动者胜。非终端实例只按合法后继递归求值；该计算不承担第三轮的一般确定性定理证明。

### 2. 习题实例的实际结果

| 检查对象 | 程序结果 | 对应正文 |
|---|---|---|
| \(G_4\) 的秩 | \(\rho(G_4)=4\) | 最长路径为 \(G_4\to G_3\to G_2\to G_1\to G_0\) |
| \((2,1)\) 的全部直接可选项 | \((0,1),(1,1),(2,0)\) | 与习题 D2-3 列表一致 |
| 正规 \((2,1)\) | 当前行动者胜 | N 位，可进入 \((1,1)\) |
| 正规 \((1,1)\) | 当前行动者不胜 | P 位，与镜像定理一致 |
| 正规绝对终端位置 | 当前行动者负 | 符合 D2-A6 |
| misère 绝对终端位置 | 当前行动者胜 | 与正规终端赋值相反 |
| \(G_0\) 与 \(G_1+G_1\) | 根位置均为 P；秩分别为 0、2 | 结果相同不能推出图同构 |
| \(G_2+G_3\) | 秩为 5 | 秩和上界可由一条 5 步对局达到 |

\(G_2+G_3\) 的达标路径由程序逐步验证为

\[
(2,3)\to(1,3)\to(1,2)\to(0,2)\to(0,1)\to(0,0).
\]

自环模型直接检查到一条从位置返回自身的边，因此不属于有限终止有向无环图。Left 专用标记模型中 Left 与 Right 的行动集合分别为非空与空集，直接验证了严格有偏性；这两项不需要 Conway 数或 SG 值。

### 3. 额外有限范围

程序核对了单堆 Nim 的 \(0\leq n\leq6\)：均有 \(\rho(G_n)=n\)，可达位置数为 \(n+1\)，且满足 \(\rho(G_n)\leq(n+1)-1\)。

程序还核对了有序双堆 Nim 的 \(0\leq a,b\leq4\)：

\[
|V_{a,b}|=(a+1)(b+1),
\qquad
\rho(a,b)=a+b,
\qquad
\rho(a,b)\leq|V_{a,b}|-1.
\]

这些等式与不等式只是在所列有限范围内的计算快照。正文命题 D2-A、D2-B 的全称结论来自各自的图论证明，而非这些枚举。

程序最终输出为 `ALL ASSERTIONS PASSED / 全部断言通过`。

### 4. 文档、回指与旧文件检查

本轮新增《公理与定义》和本验证记录，连同第 1 轮文件，在完整 B1 树上共检查六份 Markdown 文档。检查项目包括双语包装标题、对应标题层级、表格形状、展示及行内公式多重集合、文献键回指、本地相对链接、未完成标记和 Pandoc 解析。

最终验收结果为：六份文档均可完整解析；本轮中英文公式和表格结构一致；[T2]、[T4]、[T6] 均能在 B1 书目中回指；本章指向第 1 轮镜像策略及本验证记录的相对链接均存在。第 1 轮五个文件的 SHA256 与第 1 轮交付时保持一致，本轮未修改旧文件。

### 5. 复跑方式与限制

在本文件所在目录执行：

```bash
python3 '公理与定义独立验算·Axioms and Definitions Independent Checks.py'
```

程序只验证有限 Nim 实例和明确写出的结构条件。它不计算一般无偏博弈的 SG 值，不处理有偏游戏值，也不证明后向归纳或 Zermelo 型确定性。后续若修改本章的可选项、秩、路径或胜负实例，必须同步更新程序并复跑。

# English Version

## 0. Objects of Verification and Evidentiary Boundary

This log accompanies the Round 2 B1 chapter *Axioms and Definitions*. The verification date is 2026-12-04. The accompanying program is `公理与定义独立验算·Axioms and Definitions Independent Checks.py`, which uses only the Python standard library.

It treats finite position graphs of ordered multi-pile Nim and independently checks immediate legal options, longest-path rank, particular normal-play and misère terminal outcomes, and reachable-position counts. It uses neither Bouton's theorem, XOR nim-addition, mex, nor a Sprague–Grundy formula. Finite enumeration does not replace the general proofs of Propositions D2-A and D2-B, nor does it prove in advance that every position is one and only one of P and N.

## 1. Definitions Used in the Checks

An ordered position is written \(p=(a_0,\ldots,a_{k-1})\). The program generates each immediate option by choosing one nonempty pile, replacing it by any smaller nonnegative integer, and leaving all other piles unchanged.

Rank is computed recursively on the finite directed acyclic graph:

\[
\rho(p)=
\begin{cases}
0,&O(p)=\varnothing,\\[2pt]
1+\displaystyle\max_{q\in O(p)}\rho(q),&O(p)\neq\varnothing.
\end{cases}
\]

Normal play assigns a position with no move as a loss for the player to move, while misère play assigns the same position as a win for that player. Nonterminal instances are evaluated recursively through their legal successors; this computation does not carry the burden of proving the general determinacy theorem reserved for Round 3.

## 2. Actual Results for the Exercise Instances

| Checked object | Program result | Corresponding statement in the text |
|---|---|---|
| Rank of \(G_4\) | \(\rho(G_4)=4\) | A longest path is \(G_4\to G_3\to G_2\to G_1\to G_0\) |
| All immediate options of \((2,1)\) | \((0,1),(1,1),(2,0)\) | Agrees with the list in Exercise D2-3 |
| Normal-play \((2,1)\) | Player to move wins | N-position; can move to \((1,1)\) |
| Normal-play \((1,1)\) | Player to move does not win | P-position, agreeing with the Mirror Theorem |
| Absolutely terminal position under normal play | Player to move loses | Agrees with D2-A6 |
| Absolutely terminal position under misère play | Player to move wins | Opposite terminal assignment from normal play |
| \(G_0\) and \(G_1+G_1\) | Both roots are P; their ranks are 0 and 2 respectively | Equal outcomes do not imply graph isomorphism |
| \(G_2+G_3\) | Rank is 5 | The rank-sum bound is attained by a five-move play |

The attaining path for \(G_2+G_3\) was verified one legal move at a time:

\[
(2,3)\to(1,3)\to(1,2)\to(0,2)\to(0,1)\to(0,0).
\]

The self-loop model directly exhibits an edge from its position back to itself and therefore is not a finite terminating directed acyclic graph. In the Left-only-marker model, Left's and Right's option sets are respectively nonempty and empty, directly verifying strict partizanship. Neither item requires Conway numbers or SG values.

## 3. Additional Finite Ranges

The program checked one-pile Nim for \(0\leq n\leq6\): in every case \(\rho(G_n)=n\), the number of reachable positions is \(n+1\), and \(\rho(G_n)\leq(n+1)-1\).

It also checked ordered two-pile Nim for \(0\leq a,b\leq4\):

\[
|V_{a,b}|=(a+1)(b+1),
\qquad
\rho(a,b)=a+b,
\qquad
\rho(a,b)\leq|V_{a,b}|-1.
\]

These equations and inequalities are computational snapshots only over the listed finite ranges. The universal assertions of Propositions D2-A and D2-B come from their graph-theoretic proofs, not from these enumerations.

The program's final output is `ALL ASSERTIONS PASSED / 全部断言通过`.

## 4. Documents, Back-References, and Old-File Checks

This round adds *Axioms and Definitions* and this verification log. Together with the Round 1 files, six Markdown documents were checked on the complete B1 tree. Checks covered bilingual wrapper headings, corresponding heading hierarchies, table shapes, multisets of display and inline formulas, bibliographic-key back-references, local relative links, unfinished markers, and Pandoc parsing.

The final acceptance result is that all six documents parse completely; this round's Chinese and English formulas and table structures agree; [T2], [T4], and [T6] all resolve to the B1 bibliography; and the chapter's relative links to Round 1 mirror strategy and to this verification log exist. The SHA256 hashes of all five Round 1 files agree with their values at the Round 1 delivery, confirming that this round did not modify old files.

## 5. Reproduction and Limitations

Run the following command in this file's directory:

```bash
python3 '公理与定义独立验算·Axioms and Definitions Independent Checks.py'
```

The program verifies only finite Nim instances and explicitly stated structural conditions. It computes neither SG values for general impartial games nor values of partizan games, and it proves neither backward induction nor Zermelo-type determinacy. Any later change to options, ranks, paths, or outcome examples in this chapter requires a synchronized program update and rerun.
