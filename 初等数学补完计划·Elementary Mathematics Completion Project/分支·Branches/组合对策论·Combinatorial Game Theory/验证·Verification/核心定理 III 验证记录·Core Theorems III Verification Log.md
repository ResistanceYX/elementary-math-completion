# 核心定理 III 验证记录·Core Theorems III Verification Log

## 中文版

### 0. 验证对象与证据边界

本记录对应 B1 第 6 轮[《核心定理 III：有偏博弈与有限 Conway 数》](../专著·Treatise/核心定理%20III·Core%20Theorems%20III.md)。验证日期为 2026-12-04。随附程序为 `核心定理 III 独立验算·Core Theorems III Independent Checks.py`，只使用 Python 标准库。

程序直接表示有限的左右选项集，递归计算双方分别先手时的胜者、四结局、负博弈、析取和、生日与差位置比较。二进有理数标签只用于构造待比较对象和书写断言，不参与胜负递归。程序没有用“简单性规则应当成立”来计算它所检查的简单性等式；每个等式都通过差位置是否为后手胜另行复核。

有限计算只支持本记录列出的实例，不替代定理 D6-A—D6-D 的一般证明，也不证明所有短博弈都能由当前枚举规模有效规范化。

### 1. 验算方法

#### 1.1 结局与比较

程序分别实现

\[
W_L(G)=L
\quad\Longleftrightarrow\quad
\exists H\in G^L:\ W_R(H)=L,
\]

\[
W_R(G)=R
\quad\Longleftrightarrow\quad
\exists H\in G^R:\ W_L(H)=R.
\]

终端、和与负均按正文定义直接生成。比较 \(G,H\) 时，程序先构造

\[
G-H=G+(-H),
\]

再由差位置的四结局判定 \(G>H\)、\(G<H\)、\(G=H\) 或 \(G\parallel H\)。因此数值等式、星号混淆和 Domineering 等式都经过独立行动递归，而不是把两边的人类标签相同当作通过。

#### 1.2 低生日形式与数字性

以 \(-1,0,1\) 为可用选项，左右两侧分别枚举所有子集，得到

\[
2^3\times2^3=64
\]

个结构形式。它们的生日至多为 \(2\)。程序逐一检查取负两次结构还原、负博弈的结局对偶、加法逆元、加零保持值，以及四结局同与零比较的一致性。

对其中每个数字形式，程序另行检查所有左选项小于该形式、该形式小于所有右选项，并在

\[
-2,-1,-\frac12,0,\frac12,1,2
\]

中找出唯一相等值。随后只用这些选项的有理数值和典范形式的生日，独立检查最早满足严格约束的值恰为直接比较所得的值。

#### 1.3 Domineering 与终端规则对照

Domineering 位置由剩余格集合直接生成：Left 移除相邻竖对，Right 移除相邻横对。程序不使用正文声称的棋盘值来生成行动。它复核全部 \(16\) 个二乘二方盘子棋盘上的加法逆元与取负对偶，并单独比较竖板、横板、方板及竖横和位置。

misère 对照只改变终端规则为“无法行动者胜”，随后重新执行递归；正规玩法结果没有被复用。

### 2. 有限覆盖范围与实际结果

| 验算族 | 有限范围 | 实际结果 |
|---|---|---|
| 基本有偏形式 | \(\mathbf0,\mathbf1,\mathbf{-1},*,\{1\mid-1\}\) | 结局依次为 \(\mathcal P,\mathcal L,\mathcal R,\mathcal N,\mathcal N\) |
| 低生日结构形式 | 选项取自 \(-1,0,1\) 的 \(64\) 个形式 | 全部通过逆元、取负、加零和符号检查；其中 \(20\) 个为数字形式 |
| 低生日数字值 | \(-2,-1,-\frac12,0,\frac12,1,2\) | 每个数字形式恰匹配一个值；选项界与简单性复核全部通过 |
| 有序二进实例 | \(15\) 个从 \(-2\) 到 \(2\) 的实例 | 相邻比较均与有理数顺序一致 |
| 生日断言 | \(0,1,2,\frac12,\frac34,\frac58,-\frac34,\frac98\) 共 \(8\) 组 | 直接递归生日分别为 \(0,1,2,2,3,4,3,5\) |
| Domineering | 二乘二方盘的全部 \(16\) 个子棋盘 | 逆元与取负对偶全部通过；书中四个基本等式另行通过 |
| misère 对照 | 两格竖板与两格横板 | 正规玩法下的 \(\mathcal L,\mathcal R\) 分别反转为 \(\mathcal R,\mathcal L\) |

低生日形式中的星号满足

\[
-*=*,
\qquad
*+*=0,
\qquad
*\parallel0.
\]

程序还确认 \(\{\frac12\mid\frac14\}\) 不是数字形式但属于 \(\mathcal L\)，所以“非数字”与“当前行动者胜”不能互相推出。

### 3. 书中重点等式的直接复算

| 等式或位置 | 直接递归结论 |
|---|---|
| \(\{0\mid1\}=\frac12\) | 通过 |
| \(\{0\mid2\}=1\) | 通过 |
| \(\{-1\mid1\}=0\) | 通过 |
| \(\{0\mid\frac12\}=\frac14\) | 通过 |
| \(\{\frac12\mid1\}=\frac34\) | 通过 |
| \(\{0\mid\frac34\}=\frac12\) | 通过 |
| \(\frac12+\frac12=1\) | 通过 |
| \(\frac14+\frac14=\frac12\) | 通过 |
| \(\frac34+\frac14=1\) | 通过 |
| \(V_2=1,\ H_2=-1\) | 通过 |
| \(Q_2=\{1\mid-1\}\) | 通过，且结局为 \(\mathcal N\) |
| \(V_2+H_2=0\) | 通过，且结局为 \(\mathcal P\) |

程序最终输出 `ALL ASSERTIONS PASSED / 全部断言通过`。上述“通过”只指程序中的差位置递归、行动生成和相应断言一致，不把有限复算升级为任意数字或任意棋盘的一般定理。

### 4. 全树文档与旧文件完整性检查

连同本轮新增文件，完整 B1 树现有 \(13\) 份 Markdown 正式文档与 \(6\) 个独立验算程序。最终检查覆盖双语标题相对层级、表格形状、展示及行内公式多重集合、文献键回指、本地相对链接、未完成标记、Pandoc 实际解析出的 Math／Link 节点，以及六个程序的语法和实际运行。

本章使用的 [T2]、[T4]、[T5a]、[T5b]、[T6] 均回指既有共享书目。本轮没有新增或改写书目条目，也没有修改第 1—5 轮任何既有文件。施工前记录的 \(16\) 个既有文件 SHA256 在第六轮完成后逐一复核保持一致。第 6 轮增量包因此只包含本章、独立验算程序和本验证记录。

### 5. 复跑方式与限制

在本文件所在目录执行：

```bash
python3 '核心定理 III 独立验算·Core Theorems III Independent Checks.py'
```

程序不证明一般有偏博弈的比较定理或简单性规则，不生成所有有限 Conway 数，不构造完整超现实数中的 \(\frac13\)，不解决 loopy、misère 或大规模 Domineering，也不提供一般有偏博弈的多项式时间规范化。后续若修改正文中的数字形式、生日、Domineering 规则、结局或失效反例，必须同步更新并复跑程序。

# English Version

## 0. Objects of Verification and Evidentiary Boundary

This log accompanies the Round 6 B1 chapter [Core Theorems III: Partizan Games and Finite Conway Numbers](../专著·Treatise/核心定理%20III·Core%20Theorems%20III.md). The verification date is 2026-12-04. The accompanying program is `核心定理 III 独立验算·Core Theorems III Independent Checks.py`, using only the Python standard library.

The program directly represents finite left and right option sets and recursively computes the winners under either starting player, the four outcome classes, negatives, disjunctive sums, birthdays, and comparison through difference positions. Dyadic-rational labels are used only to construct objects for comparison and to write assertions; they do not enter the outcome recursion. The program does not compute the simplicity identities it checks by assuming that the simplicity rule holds. Every identity is separately verified by testing whether its difference position is a second-player win.

Finite computation supports only the instances listed here. It replaces neither the general proofs of Theorems D6-A—D6-D nor a proof that every short game can be canonically simplified efficiently at the present enumeration scale.

## 1. Verification Methods

### 1.1 Outcomes and Comparison

The program separately implements

\[
W_L(G)=L
\quad\Longleftrightarrow\quad
\exists H\in G^L:\ W_R(H)=L,
\]

\[
W_R(G)=R
\quad\Longleftrightarrow\quad
\exists H\in G^R:\ W_L(H)=R.
\]

Terminal positions, sums, and negatives are generated directly from the definitions in the chapter. To compare \(G,H\), the program first constructs

\[
G-H=G+(-H),
\]

and then uses the four outcome classes of the difference to decide \(G>H\), \(G<H\), \(G=H\), or \(G\parallel H\). Numerical identities, confusion with star, and the Domineering identities therefore pass through independent move recursion rather than being accepted because their human-readable labels agree.

### 1.2 Low-Birthday Forms and Numericity

Taking \(-1,0,1\) as the available options, every subset is enumerated independently on the left and right, giving

\[
2^3\times2^3=64
\]

structural forms. Their birthdays are at most \(2\). For every form, the program checks structural restoration under double negation, outcome duality under negation, the additive inverse, preservation under addition of zero, and consistency between the four outcomes and comparison with zero.

For each numeric form among them, the program separately checks that every left option is smaller than the form and that the form is smaller than every right option. It then finds the unique equal value in

\[
-2,-1,-\frac12,0,\frac12,1,2
\]

Finally, using only the rational values of the options and the birthdays of canonical forms, it independently checks that the earliest value satisfying the strict constraints is exactly the value obtained by direct comparison.

### 1.3 Domineering and the Terminal-Rule Contrast

Domineering positions are generated directly from sets of remaining cells: Left removes an adjacent vertical pair and Right removes an adjacent horizontal pair. The program does not use the board values asserted in the chapter to generate moves. It checks additive inverses and negation duality for all \(16\) subboards of the two-by-two square and separately compares the vertical board, horizontal board, square, and vertical-horizontal sum.

The misère contrast changes only the terminal rule to “the player unable to move wins” and then reruns the recursion. Normal-play outcomes are not reused.

## 2. Finite Coverage and Actual Results

| Verification family | Finite scope | Actual result |
|---|---|---|
| Basic partizan forms | \(\mathbf0,\mathbf1,\mathbf{-1},*,\{1\mid-1\}\) | Outcomes are respectively \(\mathcal P,\mathcal L,\mathcal R,\mathcal N,\mathcal N\) |
| Low-birthday structural forms | \(64\) forms with options drawn from \(-1,0,1\) | All inverse, negation, zero-addition, and sign checks pass; \(20\) forms are numeric |
| Low-birthday numerical values | \(-2,-1,-\frac12,0,\frac12,1,2\) | Every numeric form matches exactly one value; option bounds and simplicity checks pass |
| Ordered dyadic examples | \(15\) instances from \(-2\) through \(2\) | Every adjacent comparison agrees with rational order |
| Birthday assertions | \(8\) groups for \(0,1,2,\frac12,\frac34,\frac58,-\frac34,\frac98\) | Direct recursive birthdays are respectively \(0,1,2,2,3,4,3,5\) |
| Domineering | All \(16\) subboards of the two-by-two square | All inverse and negation-duality checks pass; the four basic board identities also pass separately |
| Misère contrast | Two-cell vertical and horizontal boards | The normal-play classes \(\mathcal L,\mathcal R\) respectively reverse to \(\mathcal R,\mathcal L\) |

Within the low-birthday forms, star satisfies

\[
-*=*,
\qquad
*+*=0,
\qquad
*\parallel0.
\]

The program also confirms that \(\{\frac12\mid\frac14\}\) is nonnumeric but belongs to \(\mathcal L\). Thus “nonnumeric” and “a win for the player to move” do not imply one another.

## 3. Direct Recomputation of the Chapter's Principal Identities

| Identity or position | Direct recursive conclusion |
|---|---|
| \(\{0\mid1\}=\frac12\) | Pass |
| \(\{0\mid2\}=1\) | Pass |
| \(\{-1\mid1\}=0\) | Pass |
| \(\{0\mid\frac12\}=\frac14\) | Pass |
| \(\{\frac12\mid1\}=\frac34\) | Pass |
| \(\{0\mid\frac34\}=\frac12\) | Pass |
| \(\frac12+\frac12=1\) | Pass |
| \(\frac14+\frac14=\frac12\) | Pass |
| \(\frac34+\frac14=1\) | Pass |
| \(V_2=1,\ H_2=-1\) | Pass |
| \(Q_2=\{1\mid-1\}\) | Pass, with outcome \(\mathcal N\) |
| \(V_2+H_2=0\) | Pass, with outcome \(\mathcal P\) |

The program ends with `ALL ASSERTIONS PASSED / 全部断言通过`. “Pass” above means only that difference-position recursion, move generation, and the relevant assertions agree. Finite recomputation is not promoted to a universal theorem about arbitrary numbers or boards.

## 4. Whole-Tree Document and Existing-File Integrity Checks

Including this round's additions, the complete B1 tree contains \(13\) formal Markdown documents and \(6\) independent-check programs. Final checks cover relative bilingual heading hierarchies, table shapes, multisets of display and inline formulas, source-key back-references, local relative links, unfinished markers, Math/Link nodes actually parsed by Pandoc, and syntax and actual execution of all six programs.

Every source key used in the chapter—[T2], [T4], [T5a], [T5b], and [T6]—resolves to the existing shared bibliography. This round neither adds nor rewrites a bibliographic entry and does not modify any existing file from Rounds 1–5. The SHA256 values of the \(16\) existing files recorded before construction were checked individually after Round 6 and remained unchanged. The Round 6 increment therefore contains only this chapter, its independent-check program, and this verification log.

## 5. Reproduction and Limitations

Run the following command in this file's directory:

```bash
python3 '核心定理 III 独立验算·Core Theorems III Independent Checks.py'
```

The program proves neither the general comparison theorems for partizan games nor the simplicity rule. It does not generate every finite Conway number, construct \(\frac13\) in the full surreal numbers, solve loopy, misère, or large-scale Domineering games, or provide polynomial-time canonicalization for general partizan games. Any later change to numerical forms, birthdays, Domineering rules, outcomes, or failure counterexamples in the chapter requires a synchronized update and rerun of the program.
