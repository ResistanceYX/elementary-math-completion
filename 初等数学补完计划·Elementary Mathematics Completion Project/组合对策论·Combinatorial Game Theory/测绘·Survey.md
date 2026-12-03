# 测绘 · 组合对策论（B1）· Survey: Combinatorial Game Theory

> 状态：测绘完成，待施工 | 目标：L1–L2 | 测绘日期：2026-12-03 | v1.1（2026-12-03）按章程 v0.2 增补英文版并迁移至本分支文件夹

---

# 中文版本

## 1. 对象定义

组合对策论（Combinatorial Game Theory, CGT）研究：**二人、零和、完全信息、无随机、无同时行动**的博弈。约定：

- **正规玩法（normal play）**：无法行动者负（默认）；**misère 玩法**：无法行动者胜（单列，理论难得多）；
- **无偏（impartial）**：双方可用行动集相同；**有偏（partizan）**：可不同；
- **和博弈（析取和，disjunctive sum）**：多个子博弈并存，每步任选一个子博弈行动。

## 2. 历史与语料地图

- 1901 Bouton 给出 Nim 的完备解（二进制异或判据）；
- 1913 Zermelo 定理：有限无和棋的完全信息二人博弈，必有一方持有必胜策略（后向归纳的存在性基础）；
- 1935 / 1939 Sprague 与 Grundy 各自独立建立无偏博弈约化理论；
- 1976 Conway《On Numbers and Games》：博弈即数——有偏博弈代数与超现实数；
- 1982 Berlekamp–Conway–Guy《Winning Ways for your Mathematical Plays》：百科全书级语料；
- 2000s Plambeck–Siegel：misère 理论现代化（接轨区）。

**语料评估**：英文教学级教材存在（如 *Lessons in Play*）；**中文系统教材稀缺**——L2 闭合的主要缺口在这里。竞赛圈有大量 Nim 类题目，但属习题而非正典。

## 3. 核心定理地图（已 L1 的部分）

1. **Zermelo 定理**：有限、无和棋的完全信息二人博弈，恰有一方存在必胜策略；
2. **Sprague–Grundy 定理**：任一有限无偏博弈在和运算下等价于一个 Nim 堆；其值由 mex（最小除外数）递归刻画；
3. **Nim 的 Bouton 解**：nim 和 = 各堆大小的按位异或；无偏理论中唯一"完全可手算"的完备解；
4. **有偏博弈代数**：Conway 的序 ≤、和、共轭；博弈的数构造出超现实数，进而还原实数——**本定理链的终点即接轨区起点**。

**复杂度警告（登记）**：有限博弈树理论上可判定（后向归纳），但广义博弈的求解被证明为 PSPACE 完全乃至更难——"可判定"不等于"可实际求解"，L2 教材必须向读者声明此区别。

## 4. 方法目录候选（体系化的灵魂）

散落于各处、待整理为正典的方法：

- 镜像策略（Tweedledum–Tweedledee）；
- 借策略论证（strategy stealing：Hex 先手必胜的 Nash 论证）；
- 配对策略（pairing strategy，位置博弈）；
- mex 归纳法与冷启动计算；
- 和博弈的分解（"只动一个分量"分析）；
- 权重 / 势函数论证（Nim 的二进制位论证即其原型）；
- 有偏初步：冷游戏、温度直觉（深入即接轨区）。

## 5. 具体游戏谱系（L1 的分类对象）

- 无偏：Nim、取子博弈（subtraction games）、Kayles、Grundy's game、Welter's game；
- 有偏：Domineering、Hackenbush、Clobber、Amazons、Cutcake；
- 接轨：围棋（完全求解超出本分支范围）。

## 6. 开放问题（施工时须录入"问题图谱"）

- **Grundy's game 的 nim 序列周期性猜想**：计算验证已推进到天文规模的 n，周期性仍无证明——本分支最著名的"计算型开放问题"；
- Kayles 等游戏的 nim 值渐近行为；
- misère 玩法的统一代数（接轨区）；
- 有偏博弈温度理论的软件化分析（接轨区）。

## 7. 边界登记（初稿）

| 区域 | 级别 | 依据 |
|---|---|---|
| 有限无偏博弈理论 | L1 已达成，L2 可达成 | Sprague–Grundy 完备 + 教材缺口 |
| 有偏博弈至 Conway 数 | L2 可达，之外为接轨区 | ONAG（1976） |
| misère 统一理论 | 接轨区（研究前沿） | Plambeck–Siegel（2000s） |
| 具体博弈的完全求解 | 复杂度警告区 | PSPACE 完全类结果 |
| 哥德尔区 | 本分支不存在 | 有限对象 |

## 8. 施工建议（下一步）

按章程四模块撰写 B1 专著初稿；优先"方法目录"与"游戏谱系"两章（缺口最大）；核心定理章大量引用 *Winning Ways* 与 *Lessons in Play*，避免重复造轮。

---

# English Version

## 1. Objects of Study

Combinatorial Game Theory (CGT) studies **two-player, zero-sum, perfect-information games without randomness or simultaneous moves**. Conventions:

- **Normal play**: the player unable to move loses (default); **misère play**: the player unable to move wins (treated separately; far harder);
- **Impartial**: both players have the same set of available moves; **partizan**: otherwise;
- **Disjunctive sum**: several component games are on the table; each move consists of choosing one component and moving in it.

## 2. History and Corpus Map

- 1901 Bouton's complete solution of Nim (bitwise XOR criterion);
- 1913 Zermelo's theorem: in every finite two-player perfect-information game without draws, one player has a winning strategy (existential basis of backward induction);
- 1935 / 1939 Sprague and Grundy independently founded the reduction theory of impartial games;
- 1976 Conway, *On Numbers and Games*: games are numbers—the algebra of partizan games and the surreal numbers;
- 1982 Berlekamp–Conway–Guy, *Winning Ways for your Mathematical Plays*: encyclopedic corpus;
- 2000s Plambeck–Siegel: modernization of misère theory (junction zone).

**Corpus assessment**: English pedagogical texts exist (e.g., *Lessons in Play*); **systematic Chinese material is scarce**—the principal gap for L2 closure. The competition circuit has abundant Nim-type problems, but they are exercises, not canon.

## 3. Map of Core Theorems (parts already at L1)

1. **Zermelo's theorem**: in every finite two-player perfect-information game without draws, exactly one player has a winning strategy;
2. **Sprague–Grundy theorem**: every finite impartial game is equivalent, under disjunctive sum, to a Nim heap; its value is characterized recursively by the mex (minimal excludant);
3. **Bouton's solution of Nim**: nim-sum equals the bitwise XOR of heap sizes—the only "fully hand-computable" complete solution in impartial theory;
4. **Algebra of partizan games**: Conway's order ≤, sum, and conjugacy; the numbers constructed from games yield the surreal numbers, and thereby reconstruct the real numbers—**the end of this theorem chain is the start of the junction zone**.

**Complexity warning (registered)**: finite game trees are decidable in principle (backward induction), but solving generalized games is PSPACE-complete or worse—"decidable" does not mean "actually solvable"; an L2 textbook must declare this distinction.

## 4. Candidate Method Catalog (the soul of systematization)

Methods scattered across the literature, awaiting canonization:

- Mirror strategy (Tweedledum–Tweedledee);
- Strategy stealing (Nash's argument that Hex is a first-player win);
- Pairing strategies (positional games);
- mex-induction and cold-start computation;
- Decomposition of sums ("move in exactly one component" analysis);
- Weight / potential-function arguments (the binary argument for Nim is the prototype);
- Partizan basics: cold games, temperature intuition (deeper = junction zone).

## 5. Game Genealogy (objects of L1 classification)

- Impartial: Nim, subtraction games, Kayles, Grundy's game, Welter's game;
- Partizan: Domineering, Hackenbush, Clobber, Amazons, Cutcake;
- Junction: Go (complete solving lies beyond this branch).

## 6. Open Problems (to be entered into the problem atlas during construction)

- **The periodicity conjecture for Grundy's game**: verified computationally up to astronomically large n, still unproved—the branch's most famous "computational open problem";
- Asymptotic behavior of nim-values in Kayles and relatives;
- A unified algebra of misère play (junction zone);
- Computerized temperature analysis of partizan games (junction zone).

## 7. Boundary Register (draft)

| Region | Level | Reference |
|---|---|---|
| Finite impartial game theory | L1 attained, L2 attainable | Sprague–Grundy completeness + textbook gap |
| Partizan games up to Conway's numbers | L2 attainable; beyond = junction zone | ONAG (1976) |
| Unified misère theory | Junction zone (research frontier) | Plambeck–Siegel (2000s) |
| Complete solving of specific games | Complexity warning zone | PSPACE-completeness results |
| Gödelian region | Absent from this branch | Finite objects |

## 8. Construction Advice (Next Step)

Draft the B1 treatise in the four charter modules; prioritize the method catalog and the game genealogy (largest gaps); the core-theorems module should cite *Winning Ways* and *Lessons in Play* extensively rather than reinventing the wheel.
