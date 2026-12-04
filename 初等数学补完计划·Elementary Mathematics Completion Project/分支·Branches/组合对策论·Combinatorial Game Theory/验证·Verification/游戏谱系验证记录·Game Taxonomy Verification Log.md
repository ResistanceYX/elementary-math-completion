# 游戏谱系验证记录·Game Taxonomy Verification Log

## 中文版

### 0. 验证对象与证据边界

本记录对应 B1 第 7 轮[《游戏谱系与分类：限定范围内的 L1 登记》](../专著·Treatise/游戏谱系与分类·Game%20Taxonomy%20and%20Classification.md)。验证日期为 2026-12-04。随附程序为 `游戏谱系独立验算·Game Taxonomy Independent Checks.py`，只使用 Python 标准库。

程序验证的是：登记坐标是否使用规范值、 十六个代表对象是否唯一、判定规程是否按预定顺序路由，以及共享额度与自环反例是否能由独立计算复现。程序不从游戏名称猜测规则，不判断局部 L1 的学术充分性，也不把路由结果当作胜负或复杂度结论。

### 1. 验算方法

#### 1.1 登记表与路由一致性

每条记录显式保存八坐标

\[
\mathfrak C(G)=(N,I,A,M,T,O,S,R)
\]

及一个预期 `route`。程序先检查坐标值均属于冻结词表，再按规则冻结状态、玩家数、信息、行动时序、终止性、结局规则、行动权和资源结构的顺序重新计算路线。只有计算路线与登记预期一致，该记录才通过。

对 `IMPARTIAL_SUM`、`PARTIZAN_NORMAL` 与 `IMPARTIAL_COUPLED`，程序额外断言二人、完全信息、无随机、轮流、短、正规玩法等共同前提。对无偏和路线另查 `disjunctive`，对有偏路线另查 `partizan`，对耦合路线另查 `coupled`。这些检查防止把“名称看起来相似”误当成定理假设已经满足。

#### 1.2 共享额度与自环反例

共享额度位置记为 \((a,b,k)\)。每步从非空堆取一枚，同时令 \(k\) 减一；若无剩余棋子或 \(k=0\)，当前行动者负。程序直接递归当前行动者是否有进入对手必败位置的行动，不调用 Nim 异或。

对

\[
0\leq a,b,k\leq4
\]

的 \(125\) 个位置，程序逐一对照实际胜负与

\[
L=\min(k,a+b)
\]

的奇偶，并单独核对 \((1,1,1)\) 当前行动者胜、\((1,1,2)\) 当前行动者负，而局部异或仍有 \(1\oplus1=0\)。

图检查使用一个单位置自环和一个两位置无环对照。深度优先搜索识别回边，只用于确认 `loopy` 与普通无环递归的结构差异；它不建立一般 loopy 博弈理论。

### 2. 有限覆盖范围与实际结果

| 验算族 | 有限范围 | 实际结果 |
|---|---|---|
| 代表对象登记 | G01—G16，共 \(16\) 条 | 名称唯一、坐标合法、全部进入预期路线 |
| 核心路线前提 | 无偏和、有偏正规、耦合无偏三类 | 共同前提与各自区别断言全部通过 |
| 共享额度 Nim | \(0\leq a,b,k\leq4\)，共 \(125\) 个位置 | 直接胜负递归与 \(L\) 的奇偶完全一致 |
| 两个关键额度位置 | \((1,1,1)\)、\((1,1,2)\) | 前者当前行动者胜，后者当前行动者负 |
| 图终止性对照 | 一个自环图、一个无环图 | 前者检出循环，后者未检出循环 |

程序最终输出 `ALL ASSERTIONS PASSED / 全部断言通过`。其中共享额度的奇偶核对只覆盖上述 \(125\) 个有限位置；正文中的一般析取和边界由独立分量定义与显式反例支持，而不是由枚举数量支持。

### 3. 与既有验证的交叉回指

G07 的无和局与非构造性先手必胜来自 M3 的 Ramsey 染色论证和策略窃取证明；G08 的和局与静态配对不存在来自 M2 的计数及完整有限求解。本轮回跑既有方法策略程序，不新增一份假装独立的 \(K_6\) 或井字棋求解器。

G10 的正规／misère 对照继承第 4 轮记录。G04 的四结局与小型 Domineering 等式继承第 6 轮直接行动递归。第七轮程序只增加谱系登记、路由和耦合反例，避免重复代码造成多份口径漂移。

### 4. 局部 L1 裁决的证据边界

程序通过并不等于自动取得 L1。局部裁决还依赖正文逐项完成八坐标登记、定理回指、规则变体标记、失效反例和未知项说明。本章把裁决严格限制在 G01—G16 的冻结登记表及判定规程 D7-A。

因此，本章没有证明任何代表游戏的所有位置均可快速求解，没有给出 Amazons、Kayles 或其他参数族的复杂度与开放问题状态，也没有把局部 L1 扩大为 B1 整支 L1 或教程 L2。相关问题图谱留给第 8 轮。

### 5. 全树文档、旧文件完整性与复跑

连同本轮新增文件，完整 B1 树现有 \(15\) 份 Markdown 正式文档与 \(7\) 个独立验算程序。最终检查覆盖双语标题相对层级、表格形状、展示及行内公式多重集合、文献键回指、本地相对链接、未完成标记、Pandoc 实际解析出的 Math／Link 节点，以及七个程序的语法和实际运行。

本章使用的 [P1]、[T2]、[T4]、[T5a]、[T5b]、[T6] 均回指既有共享书目。本轮没有新增或改写书目条目，也没有修改第 1—6 轮任何既有文件。施工前记录的 \(19\) 个既有文件 SHA256 在第七轮完成后逐一复核保持一致。第 7 轮增量包只包含本章、独立验算程序和本验证记录。

在本文件所在目录执行：

```bash
python3 '游戏谱系独立验算·Game Taxonomy Independent Checks.py'
```

程序不生成所有可能游戏规则，不推断未冻结变体，不提供一般游戏自动分类器，不解决 loopy、misère 或大规模游戏，也不证明参数族的计算复杂度。后续若修改登记对象、坐标、路由顺序、共享额度规则或反例，必须同步更新并复跑程序。

# English Version

## 0. Objects of Verification and Evidentiary Boundary

This log accompanies the Round 7 B1 chapter [Game Taxonomy and Classification: L1 Registration within a Frozen Scope](../专著·Treatise/游戏谱系与分类·Game%20Taxonomy%20and%20Classification.md). The verification date is 2026-12-04. The accompanying program is `游戏谱系独立验算·Game Taxonomy Independent Checks.py`, using only the Python standard library.

The program verifies that registry coordinates use canonical values, that the sixteen representative objects are unique, that the decision protocol routes them in the prescribed order, and that the shared-allowance and self-loop counterexamples can be reproduced independently. It does not guess rules from game names, judge the scholarly sufficiency of local L1, or interpret a routing result as an outcome or complexity conclusion.

## 1. Verification Methods

### 1.1 Registry and Routing Consistency

Every record explicitly stores the eight coordinates

\[
\mathfrak C(G)=(N,I,A,M,T,O,S,R)
\]

and an expected `route`. The program first checks that every coordinate belongs to the frozen vocabulary and then recomputes the route in the order of rules freezing, player count, information, timing, termination, outcome rule, move rights, and resource structure. A record passes only if the computed route agrees with its registered expectation.

For `IMPARTIAL_SUM`, `PARTIZAN_NORMAL`, and `IMPARTIAL_COUPLED`, the program additionally asserts the shared hypotheses of two players, perfect information, no chance, alternating moves, short play, and normal play. It separately checks `disjunctive` for the impartial-sum route, `partizan` for the partizan route, and `coupled` for the coupled route. These checks prevent superficial name similarity from being mistaken for satisfaction of theorem hypotheses.

### 1.2 Shared-Allowance and Self-Loop Counterexamples

A shared-allowance position is denoted \((a,b,k)\). A move removes one stone from a nonempty heap and decreases \(k\) by one. If no stones remain or \(k=0\), the player to move loses. The program directly computes whether the current player can enter a losing position for the opponent and does not invoke Nim XOR.

For the \(125\) positions with

\[
0\leq a,b,k\leq4
\]

the program compares every recursively computed outcome with the parity of

\[
L=\min(k,a+b)
\]

It separately checks that the current player wins at \((1,1,1)\) and loses at \((1,1,2)\), while the local XOR remains \(1\oplus1=0\).

The graph check uses a one-position self-loop and a two-position acyclic control. Depth-first search detects a back edge, confirming only the structural difference between `loopy` and ordinary acyclic recursion. It does not establish a general theory of loopy games.

## 2. Finite Coverage and Actual Results

| Verification family | Finite scope | Actual result |
|---|---|---|
| Representative registry | G01—G16, \(16\) records | Unique names, valid coordinates, and every expected route confirmed |
| Core-route hypotheses | Impartial sums, partizan normal play, coupled impartial play | All shared and distinguishing hypothesis assertions pass |
| Shared-allowance Nim | \(125\) positions with \(0\leq a,b,k\leq4\) | Direct outcome recursion agrees throughout with the parity of \(L\) |
| Two key allowance positions | \((1,1,1)\), \((1,1,2)\) | Current player wins the former and loses the latter |
| Graph-termination controls | One self-loop and one acyclic graph | Cycle detected in the former and absent in the latter |

The program ends with `ALL ASSERTIONS PASSED / 全部断言通过`. The parity check for shared allowances covers only the \(125\) finite positions above. The general disjunctive-sum boundary in the chapter is supported by the definition of independent components and an explicit counterexample, not by the enumeration count.

## 3. Cross-References to Existing Verification

The no-draw result and nonconstructive first-player win for G07 come from M3's Ramsey-coloring argument and strategy-stealing proof. The draw and nonexistence of the static pairing for G08 come from M2's counting argument and exhaustive finite solution. This round reruns the existing method-strategy program rather than adding a purportedly independent \(K_6\) or tic-tac-toe solver.

The normal/misère contrast for G10 inherits the Round 4 record. The four outcome classes and small Domineering identities for G04 inherit the direct move recursion of Round 6. The Round 7 program adds only the taxonomy registry, routing, and coupling counterexample, avoiding duplicated code whose conventions could drift apart.

## 4. Evidentiary Boundary of the Local L1 Verdict

Passing the program does not automatically confer L1. The local verdict also requires the chapter's explicit eight-coordinate registration, theorem back-references, rule-variant markers, failure counterexamples, and treatment of unknowns. The verdict is strictly limited to the frozen registry G01—G16 and Protocol D7-A.

Accordingly, this chapter does not prove that every position of a representative game can be solved quickly, gives no complexity or open-problem status for Amazons, Kayles, or any other parametrized family, and does not expand local L1 into whole-branch L1 or treatise-level L2. The associated problem map is reserved for Round 8.

## 5. Whole-Tree Integrity and Reproduction

Including this round's additions, the complete B1 tree contains \(15\) formal Markdown documents and \(7\) independent-check programs. Final checks cover relative bilingual heading hierarchies, table shapes, multisets of display and inline formulas, source-key back-references, local relative links, unfinished markers, Math/Link nodes actually parsed by Pandoc, and syntax and actual execution of all seven programs.

Every source key used in the chapter—[P1], [T2], [T4], [T5a], [T5b], and [T6]—resolves to the existing shared bibliography. This round neither adds nor rewrites a bibliographic entry and does not modify any existing file from Rounds 1–6. The SHA256 values of the \(19\) existing files recorded before construction were checked individually after Round 7 and remained unchanged. The Round 7 increment contains only this chapter, its independent-check program, and this verification log.

Run the following command in this file's directory:

```bash
python3 '游戏谱系独立验算·Game Taxonomy Independent Checks.py'
```

The program does not generate every possible game ruleset, infer unfrozen variants, provide a general automatic game classifier, solve loopy, misère, or large-scale games, or prove computational complexity for a parametrized family. Any later change to registered objects, coordinates, routing order, shared-allowance rules, or counterexamples requires a synchronized update and rerun of the program.
