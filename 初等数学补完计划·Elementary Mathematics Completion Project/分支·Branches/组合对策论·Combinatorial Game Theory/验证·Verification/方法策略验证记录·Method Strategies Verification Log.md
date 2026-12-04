# 方法策略验证记录·Method Strategies Verification Log

## 中文版

### 0. 验证对象与证据边界

本记录对应 B1 第 5 轮扩写的《方法目录》M2“配对策略”、M3“策略窃取”与 M4“权重／势函数”。验证日期为 2026-12-04。随附程序为 `方法策略独立验算·Method Strategies Independent Checks.py`，只使用 Python 标准库。

强位置博弈的求解器直接记录双方已占集合与轮到谁行动，终端值采用甲胜 \(1\)、和局 \(0\)、甲负 \(-1\)。它在每次占格后立即检查获胜集，不把强位置博弈误写成正规玩法 P／N 递归。有限计算支持明确列出的实例，不替代定理 M2、M3、M4-A、M4-B 的一般证明。

### 1. 验算方法

对配对策略，程序先检查配对是否划分棋盘，以及每个获胜集是否完整包含某一对。对两行占格博弈，程序固定乙总回应配对另一格，同时穷举甲的全部合法选择，检查甲从未完成获胜集并记录最终结局。对遗漏 \(\{a,c\}\) 的反例，程序另行运行完整三结局后向归纳，而不是沿用已经失效的配对回应。

对三乘三井字棋，程序分别做两件事：一是穷举至多四对互不相交且位于获胜线上的候选配对，确认八条线不能被全部覆盖；二是对完整规则做含和局的后向归纳。两件事分别对应“静态配对不存在”和“最优结果为和局”，不互相替代。

对 \(K_6\) 同色三角博弈，程序穷举 15 条边的全部最终二染色，并检查 20 个三角形是否至少有一个同色。它没有枚举先手行动策略，也不声称程序已经构造出定理 M3 所保证的获胜策略。

对搬运—消耗博弈，程序直接生成

\[
(a,b)\to(a-1,b),
\qquad
(a,b)\to(a+1,b-1)
\]

的合法后继，分别递归计算胜负与每条路径的最短、最长行动数，并核对

\[
\Phi(a,b)=a+2b.
\]

对单堆取子博弈，程序直接递归计算胜负，再对照 \(n\bmod3\)；对 \(S_1+S_1\) 则生成整体和位置的后继，不把局部权重普通相加当作递归规则。

### 2. 实际复算结果

| 验算对象 | 有限范围 | 程序结果 |
|---|---|---|
| 两行占格与固定配对回应 | 四格、两个获胜行 | 配对覆盖成立；穷举的 8 条完整策略路径全部为和局；独立求解值也为 0 |
| 遗漏 \(\{a,c\}\) 的四格博弈 | 三个获胜集 | 配对覆盖失败；完整后向归纳给出甲胜值 1 |
| 三乘三井字棋静态配对 | 至多四对互不相交候选配对 | 检查 714 个候选配对集合；最多覆盖 4 条线，无法覆盖 8 条线 |
| 三乘三井字棋完整求解 | 全部有限行动状态 | 缓存 3,980 个状态；初始最优值为 0，即和局 |
| \(K_6\) 最终二染色 | 15 条边、20 个三角形 | 全部 32,768 种染色均含同色三角形；无和局染色数为 0 |
| 搬运—消耗博弈 | \(0\leq a,b\leq8\) | 共 81 个状态；每局势函数恰减 1，胜负奇偶与最短＝最长路径长度断言全部通过 |
| 单堆取子与独立和 | \(0\leq n\leq30\) 及 \(S_1+S_1\) | 单堆胜负与模 3 权重一致；独立和直接递归为 P 位，而普通局部权重和为 2 |

搬运—消耗例题的文档路径被逐行动确认：

\[
(2,1)\to(1,1)\to(2,0)\to(1,0)\to(0,0).
\]

在全部 81 个受检状态中，每条合法路径的最短与最长行动数都等于初始 \(\Phi(a,b)\)，所以该例中的奇偶胜负判断并非只由步数上界推出。程序也复核 \((2,1)\) 为 P 位、\((1,1)\) 为 N 位。

### 3. 失效边界与证明分工

三乘三井字棋的计算确认：允许和局时，“乙没有强制获胜策略”与“甲具有强制获胜策略”之间确实存在逻辑差别。\(K_6\) 的穷举只验证无和局前提，先手必胜的一般推理由定理 M3 给出，不由 32,768 个最终染色反推具体策略。

自环被直接记录为允许无限重复而势函数不增的反例。程序另核对序列 \(1/(k+1)\) 在 \(1\leq k\leq1000\) 的正值严格下降关系；正文的一般反例则说明其下降量没有统一正下界。有限序列检查本身不承担无限结论的证明。

### 4. 全树文档与旧文件完整性检查

连同本轮新增文件，完整 B1 树现有十一份 Markdown 正式文档与五个独立验算程序。最终检查覆盖双语标题相对层级、表格形状、展示及行内公式多重集合、文献键回指、本地相对链接、未完成标记、Pandoc 实际解析出的 Math／Link 节点，以及五个程序的语法和实际运行。

本轮有意修订《方法目录》的文档状态并加入 M2—M4；M1 的既有定理、例题、习题与解答保持原样。共享书目没有新增或改写，前三轮及第四轮其余 13 个既有文件均按施工前 SHA256 复核为逐字节不变。第 5 轮增量包因此包含更新后的《方法目录》、本轮独立验算程序和本验证记录。

### 5. 复跑方式与限制

在本文件所在目录执行：

```bash
python3 '方法策略独立验算·Method Strategies Independent Checks.py'
```

程序最终输出为 `ALL ASSERTIONS PASSED / 全部断言通过`。它不构造 \(K_6\) 博弈的显式获胜策略，不证明任意强位置博弈的配对或策略窃取定理，不解决有偏、misère 或无限博弈，也不把势函数上界普遍升级为最优路径长度。后续若修改正文中的棋盘、获胜集、势函数或数值例题，必须同步更新并复跑程序。

# English Version

## 0. Objects of Verification and Evidentiary Boundary

This log accompanies the Round 5 B1 expansion of the *Method Catalog*: M2 “Pairing Strategy,” M3 “Strategy Stealing,” and M4 “Weights and Potential Functions.” The verification date is 2026-12-04. The accompanying program is `方法策略独立验算·Method Strategies Independent Checks.py`, using only the Python standard library.

The solver for strong positional games directly records each player's claimed set and the player to move. Terminal values are an A win \(1\), a draw \(0\), and an A loss \(-1\). It checks winning sets immediately after every claim and does not miswrite a strong positional game as a normal-play P/N recursion. Finite computation supports the explicitly listed instances and does not replace the general proofs of Theorems M2, M3, M4-A, and M4-B.

## 1. Verification Methods

For pairing, the program first checks whether the pairs partition the board and whether every winning set completely contains a pair. In the two-row claiming game, B always claims the mate in the pairing while the program exhausts every legal choice by A, checks that A never completes a winning set, and records the final outcomes. For the counterexample omitting \(\{a,c\}\), it separately runs full three-outcome backward induction rather than retaining the invalid pairing response.

For three-by-three tic-tac-toe, the program performs two separate tasks. First, it exhausts sets of at most four disjoint candidate pairs lying on winning lines and confirms that all eight lines cannot be covered. Second, it performs backward induction with draws for the complete rules. These correspond respectively to “no static pairing exists” and “the optimal result is a draw”; neither substitutes for the other.

For the monochromatic-triangle game on \(K_6\), the program exhausts every final two-coloring of the 15 edges and checks whether at least one of the 20 triangles is monochromatic. It does not enumerate a first-player move strategy or claim to have constructed the winning strategy guaranteed by Theorem M3.

For the transfer-and-consume game, the program directly generates the legal successors

\[
(a,b)\to(a-1,b),
\qquad
(a,b)\to(a+1,b-1)
\]

and separately computes outcomes and the minimum and maximum numbers of moves along all paths, while checking

\[
\Phi(a,b)=a+2b.
\]

For the one-pile subtraction game, it computes outcomes by direct recursion and compares them with \(n\bmod3\). For \(S_1+S_1\), it generates successors of the overall sum position rather than treating ordinary addition of local weights as a recursive rule.

## 2. Actual Recomputed Results

| Object checked | Finite range | Program result |
|---|---|---|
| Two-row claiming with fixed pairing responses | Four cells and two winning rows | Pairing cover holds; all 8 exhaustive complete strategy paths are draws; independent solving also gives value 0 |
| Four-cell game omitting \(\{a,c\}\) | Three winning sets | Pairing cover fails; full backward induction gives A-winning value 1 |
| Static pairing for three-by-three tic-tac-toe | Sets of at most four disjoint candidate pairs | 714 candidate pair sets checked; at most 4 lines covered, so all 8 cannot be covered |
| Full solving of three-by-three tic-tac-toe | All finite play states | 3,980 cached states; initial optimal value is 0, a draw |
| Final two-colorings of \(K_6\) | 15 edges and 20 triangles | All 32,768 colorings contain a monochromatic triangle; zero colorings without one |
| Transfer-and-consume game | \(0\leq a,b\leq8\) | 81 states; every move decreases potential by exactly 1, and outcome parity plus equal minimum/maximum path lengths pass throughout |
| One-pile subtraction and an independent sum | \(0\leq n\leq30\) and \(S_1+S_1\) | One-pile outcomes agree with the modulo-3 weight; direct recursion makes the independent sum P, while ordinary local weights sum to 2 |

Every move on the documented transfer-and-consume path is confirmed:

\[
(2,1)\to(1,1)\to(2,0)\to(1,0)\to(0,0).
\]

In all 81 checked states, the minimum and maximum numbers of moves over all legal paths both equal the initial \(\Phi(a,b)\). Thus the parity verdict in this example is not inferred merely from a move bound. The program also confirms that \((2,1)\) is P and \((1,1)\) is N.

## 3. Failure Boundaries and Division of Proof Labor

The three-by-three tic-tac-toe computation confirms that, when draws are allowed, there is a genuine logical difference between “B has no forcing winning strategy” and “A has a forcing winning strategy.” The \(K_6\) enumeration verifies only the no-draw hypothesis. The general inference to a first-player win comes from Theorem M3, not from reverse-engineering an explicit strategy out of 32,768 final colorings.

The self-loop is recorded directly as a counterexample allowing infinite repetition with a nonincreasing potential. The program also checks the positive strict decreases of \(1/(k+1)\) for \(1\leq k\leq1000\); the general counterexample in the text explains why its decreases have no uniform positive lower bound. The finite sequence check itself does not carry the proof of the infinite assertion.

## 4. Whole-Tree Document and Existing-File Integrity Checks

Including this round's additions, the complete B1 tree now contains eleven formal Markdown documents and five independent-check programs. Final checks cover relative bilingual heading hierarchies, table shapes, multisets of display and inline formulas, source-key back-references, local relative links, unfinished markers, Math/Link nodes actually parsed by Pandoc, and syntax and actual execution of all five programs.

This round intentionally revises the *Method Catalog* status and adds M2–M4. M1's existing theorem, example, exercises, and solutions remain unchanged. The shared bibliography has no addition or revision. The other 13 existing files from Rounds 1–4 were checked against their pre-construction SHA256 values and remain byte-for-byte unchanged. The Round 5 increment therefore contains the updated *Method Catalog*, this round's independent-check program, and this verification log.

## 5. Reproduction and Limitations

Run the following command in this file's directory:

```bash
python3 '方法策略独立验算·Method Strategies Independent Checks.py'
```

The program's final output is `ALL ASSERTIONS PASSED / 全部断言通过`. It does not construct an explicit winning strategy for the \(K_6\) game, prove pairing or strategy stealing for arbitrary strong positional games, solve partizan, misère, or infinite games, or universally upgrade a potential bound to an optimal path length. Any later change to boards, winning sets, potentials, or numerical examples in the chapter requires a synchronized program update and rerun.
