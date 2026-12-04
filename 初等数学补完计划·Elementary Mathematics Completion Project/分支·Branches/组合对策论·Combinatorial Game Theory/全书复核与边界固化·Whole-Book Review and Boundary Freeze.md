# 全书复核与边界固化·Whole-Book Review and Boundary Freeze

## 中文版

### 0. 复核授权与最终裁决

本文件对应 B1《组合对策论·Combinatorial Game Theory》第 9 轮，复核日期为 2026-12-04。工作顺序为“全书复核→问题修复→边界固化→完整包验收”。施工前基线含 17 份 Markdown 与 8 个独立验算程序，共 25 份文件；本轮只实质修订《方法目录》M3，并新增本复核记录。

**最终裁决：在章程与本分支已经冻结的范围内，B1 的游戏谱系与指定问题类型达到 L1，四模块教程达到 L2，九轮施工闭合。** L1 的对象是 G01—G16 的八坐标谱系、判定规程 D7-A、Q01—Q12 的七字段登记及其状态词表；L2 的对象是公理与定义、核心定理及证明、方法与失效分析、习题与解答、文献回指和研究边界共同组成的教程闭环。

这项裁决不表示整个组合对策论已经封闭，不表示所有组合游戏均已分类或求解，也不表示开放问题被消除。第 7、8 轮中“局部完成不授予整支评级”的句子是各轮当时的历史边界；本轮评级来自完整交付复核，而不是由目录或轮次自动推出。

### 1. 全章实质复核

| 对象 | 依赖与模型检查 | 第 9 轮结论 |
|---|---|---|
| M1 镜像策略 | 直接证明相同独立分量的回应不变量，不预用 Bouton 或 SG | 通过；有限终止、无偏、正规玩法与析取和假设完整 |
| D2 公理与定义 | 位置、对局状态、行动方、秩、同构和析取和分别定义 | 通过；秩上界与可达位置数界方向正确 |
| D3 后向归纳、Bouton 与 mex | 依赖 D2 的有限秩；胜负递归、零异或判据和单图 Grundy 递归分层 | 通过；无循环引用，获胜行动构造合法 |
| D4 SG 与和分解 | 使用 mex 的“不在后继集”和“实现每个更小值”两项信息 | 通过；和中等价、图同构、终端性及全部获胜行动没有混淆 |
| M2—M4 方法 | 强位置博弈与正规玩法分开；势函数、局部模权重和和博弈分解分开 | M2、M4 通过；M3 按第 2 节修复后通过 |
| D6 有偏博弈与有限数 | 从 D2 的析取和扩展到有偏形式，不把一般有偏位置压入 SG | 通过；四结局、差位置比较、选项界、简单性规则及二进表示方向一致 |
| D7 游戏谱系 | 先冻结规则，再检查玩家、信息、时序、终止、结局、行动权和资源 | 通过；十六个代表对象的路由与八坐标程序登记一致 |
| D8 问题图谱 | 复杂度绑定输入编码和推广；有限基段与无限归纳分开 | 通过；D8-A—D8-D、Q01—Q12 及习题答案相互一致 |

D6-C1 的差位置方向在第 9 轮另行逐步推演：证明 \(x\leq y\) 时检查的是 Left 在 \(x-y\) 中的首步，与 \(x-y\leq0\) 的定义一致，未作误改。D8-D 的正向与反向分裂都把待比较下标压入已证区间，有限基段和强归纳各自承担不同部分，不能把程序输出单独当成无限定理。

### 2. 第 9 轮勘误 B1-R9-C01

#### 2.1 原证明的问题

[《方法目录》](专著·Treatise/方法目录·Method%20Catalog.md)原先把实际对局与假想对局的差别写成“始终只多一个初始额外格”。但策略要求命中实际已占格时，实际甲会另选空格，假想后手则把命中格加入其集合；多出一格的身份因而可以变化。原满盘收尾还把最后一格的行动权写得不准确。问题在证明不变量，而不在 M3 的定理结论。

#### 2.2 修复后的不变量

中英文正文现已同步改为：在同一回合阶段，实际甲、乙的己占集合为 \(A,B\)，假想后手、先手的己占集合为 \(I_A,I_B\)，并保持

\[
I_B=B,\qquad I_A\subseteq A,\qquad
|A\cup B|=|I_A\cup I_B|+1.
\]

普通回应与替换回应都逐步保持这三项关系。实际已占集合包含假想已占集合，所以乙的每个实际合法行动都能送入假想策略；假想后手的任何获胜集也由包含关系转交给实际甲。修复不再要求多出的格子始终是最初那一格。

若实际棋盘已满而需要替换，计数关系给出假想棋盘恰剩一格。假想执行该合法要求后即占满；若后手仍未获胜，在先手不可能依假想获胜策略取胜的前提下只能形成和局，仍与“该策略保证后手获胜”矛盾。因此假想后手已经完成获胜集，实际甲由包含关系同样获胜。乙也不能更早完成获胜集，因为其集合始终与假想先手一致。

#### 2.3 证据等级与修订轨迹

这是一般证明的文字修复，不由有限枚举承担。既有方法程序继续只验证配对、井字棋、满盘二染色、势函数及模权重的明确有限实例；它没有也不声称证明任意强位置博弈的 M3。

- 修订前《方法目录》SHA256：`3db575dcfa3ea392c93d8db6caab64909d2c1e3cc9f59303d835d911e356fe12`。
- 修订后《方法目录》SHA256：`8bf634a2f27f2158e9716b61dfc1b66a3fed8d8d8052e5e4012b6abc0e3b41cf`。
- 其余 24 份基线文件的 SHA256 均与第 9 轮施工前一致；第 5 轮验证日志不含上述错误不变量，故保留为历史记录，不另行改写。

### 3. 习题、程序与有限证据复核

| 单元 | 习题数 | 复核重点与结果 |
|---|---:|---|
| D2 | 5 | 五个定义与秩习题均有对应解答；选项、路径和可达数复算一致 |
| D3 | 5 | 五个后向归纳、取子、Bouton 与 mex 习题均有解答；84 个有限 Nim 对照位置通过 |
| D4 | 5 | 五个 SG 与失效边界习题均有解答；643 个直接和位置通过，全部获胜行动与构造行动保持区分 |
| M1—M4 | 13 | 十三道方法题均有解答；镜像、配对、策略窃取、势函数和模权重没有共用错误模型 |
| D6 | 6 | 六道有偏与有限数习题均有解答；64 个低生日形式、20 个数字形式及 16 个二乘二子棋盘通过 |
| D7 | 6 | 六道分类与接口题均有解答；16 条登记和 125 个共享额度位置通过 |
| D8 | 6 | 六道算法、周期与状态题均有解答；1024 个 DAG、4368 个有序 Nim 位置及指定序列证书通过 |

合计 46 道习题均有中英文对应解答。八个程序均从语法检查进入实际运行，最终输出 `ALL ASSERTIONS PASSED / 全部断言通过`；问题图谱程序另输出 `ALL ROUND-8 CHECKS PASSED`。Kayles 与 Grundy's game 的序列摘要分别保持为 `6e3d735cc17f271be1622d785596126173a494c244f0f232ef6415f7cf1be5f7` 和 `5d57d19dd2bb33f1950642423c60bedd63bf3df65eb03759faab0e5e953fa583`。

这些通过项只是明确有限范围内的计算证书。尤其 Q01—Q12 的程序检查只覆盖登记字段形状、日期和 local／external 标记，不会阅读原始论文，也不机器验证复杂度归约或开放状态；相应语义由正文和文献复核承担。

### 4. 文献与研究状态边界

[《专著与原始文献》](专著与原始文献·Monographs%20and%20Primary%20Sources.md)中的 P1—P12、T1—T7、D1—D3 回指均可解析，第 8 轮修订记录和版本异文仍保留。第 9 轮没有新增来源，也没有借复核之名改写历史书目。

[《问题图谱与研究边界》](专著·Treatise/问题图谱与研究边界·Problem%20Map%20and%20Research%20Boundaries.md)的以下口径继续冻结：Q04、Q09、Q11 保持 `OPEN_AS_OF`；Q07 保持 `PREPRINT_CLAIM`；Q10 保持 `FINITE_COMPUTED external`；Q12 保持 `FINITE_COMPUTED local`。Node-Kayles、Directed Generalized Geography、Amazons 与 AMAZONS-2 的已发表复杂度结论不被改写为本书独立复现，固定 Domineering 棋盘的外部求解也不被提升为参数族复杂度。

一般证明、有限计算、外部有限求解、预印本主张和开放状态仍是不同证据层。`NOT_CHECKED` 不等于学界未知，`OPEN_AS_OF` 只约束登记日期，后续维护必须更新来源和核查日。

### 5. 全树技术验收与完整性

加入本记录后，完整 B1 树含 18 份 Markdown 与 8 个 Python 程序，共 26 份文件。最终验收覆盖：中英文标题相对层级、表格形状、展示与行内公式多重集合、Pandoc 实际解析出的 Math／Link 节点、本地相对链接、文献键、行首未完成标记、程序语法和八个程序的实际运行。

完整性对照以第 9 轮开工时的 25 份文件为基线：24 份逐字节不变，唯一变更文件是《方法目录》，新增文件只有本复核记录。各旧验证日志中的文件总数和“旧文件不变”均只描述其所属历史轮次，不作为第 9 轮最新清单。

完整交付包必须保留从 B1 根目录开始的相对路径、中文文件名和全部 26 份文件。封装后另行执行 ZIP CRC、UTF-8 路径、实际解压、逐字节一致性和解压后八个程序复跑；任何一项失败都不得交付。

### 6. L1／L2 裁决与不可闭合项

| 裁决对象 | 状态 | 依据 | 明确不代表 |
|---|---|---|---|
| B1 冻结谱系与指定问题类型 | L1 通过 | 十六对象八坐标、D7-A、十二问题七字段、已知与未知项及失效路径闭合 | 所有组合游戏已穷尽，或所有参数族已解决 |
| B1 四模块教程 | L2 通过 | 定义、定理证明、方法与失效、46 道习题解答、文献和有限证书形成闭环 | 完整超现实数、统一 misère、一般 loopy／无限理论或高级温度理论已经完成 |
| 整个组合对策论学科 | 不评级 | 超出本工程冻结范围 | 不存在未知的未知 |
| Q04、Q07、Q09、Q10、Q11 各自证据状态 | 保持原登记 | 开放、预印本与外部有限计算不因教程闭合而升级 | 评级替代数学研究或同行评审 |

因此，B1 可以登记为“限定范围 L1／L2 通过，九轮施工闭合”。不可闭合项不是文档缺陷，而是已经显式登记的研究边界；真正禁止的是删去这些边界、把有限验证冒充全称证明，或把本分支评级扩张为整个学科的完成宣言。

### 7. 第 9 轮修订记录

- 完成全书定理依赖、模型切换、习题答案、验证日志、程序和文献状态的实质复核。
- 修复 M3 策略窃取的集合包含、计数不变量与满盘收尾，中英文同步；未修改其他 24 份基线文件。
- 建立本复核记录，授予限定范围内的 L1／L2，并冻结完整交付边界。

# English Version

## 0. Review Mandate and Final Verdict

This document records Round 9 of B1, *Combinatorial Game Theory*, reviewed on 2026-12-04. The order of work was “whole-book review, defect repair, boundary freeze, and complete-package acceptance.” The preconstruction baseline contained 17 Markdown documents and 8 independent-check programs, for 25 files in total. This round substantively revised only M3 in the *Method Catalog* and added this review record.

**Final verdict: within the scope frozen by the charter and this branch, B1's game taxonomy and specified problem types achieve L1, its four-module treatise achieves L2, and the nine construction rounds are closed.** The objects of L1 are the eight-coordinate registry G01—G16, Protocol D7-A, the seven-field registrations Q01—Q12, and their status vocabulary. The object of L2 is the treatise's closed chain of axioms and definitions, core theorems with proofs, methods with failure analysis, exercises with solutions, bibliographic back-references, and research boundaries.

This verdict does not mean that combinatorial game theory as a whole is closed, that every combinatorial game has been classified or solved, or that open problems have disappeared. The statements in Rounds 7 and 8 withholding a whole-branch label were historical boundaries at those stages. The present rating follows review of the complete delivery, not the table of contents or the round number.

## 1. Substantive Chapter-by-Chapter Review

| Object | Dependency and model check | Round 9 verdict |
|---|---|---|
| M1 Mirror Strategy | Proves the response invariant for identical independent components directly, without presupposing Bouton or SG | Pass; finite termination, impartiality, normal play, and disjunctive-sum hypotheses are complete |
| D2 Axioms and Definitions | Defines positions, play states, the player to move, rank, isomorphism, and disjunctive sums separately | Pass; the directions of the rank bound and reachable-position bound are correct |
| D3 Backward Induction, Bouton, and mex | Uses D2's finite rank and separates outcome recursion, the zero-XOR criterion, and single-graph Grundy recursion | Pass; no circular dependency, and the winning-move construction is legal |
| D4 SG and Decomposition of Sums | Uses both mex facts: absence from the successor set and realization of every smaller value | Pass; equivalence in sums, graph isomorphism, terminality, and the set of all winning moves remain distinct |
| M2–M4 Methods | Separates strong positional games from normal play, and potentials or local modular weights from sum decomposition | M2 and M4 pass; M3 passes after the repair in Section 2 |
| D6 Partizan Games and Finite Numbers | Extends D2's disjunctive sum to partizan forms without compressing general partizan positions into SG | Pass; the four outcomes, difference comparison, option bounds, simplicity rule, and dyadic representation have consistent directions |
| D7 Game Taxonomy | Freezes rules before checking players, information, timing, termination, outcomes, move rights, and resources | Pass; routes for sixteen representatives agree with the eight-coordinate program registry |
| D8 Problem Map | Binds complexity to input encoding and generalization, separating finite base segments from infinite induction | Pass; D8-A—D8-D, Q01—Q12, and the exercise answers are mutually consistent |

The direction of the difference position in D6-C1 was separately rederived in Round 9. A proof of \(x\leq y\) examines Left's opening moves in \(x-y\), consistently with the definition \(x-y\leq0\); no mistaken edit was made. Both directions of the splitting argument in D8-D place the compared indices in previously proved ranges. The finite base segment and strong induction perform different tasks, and program output alone is not an infinite theorem.

## 2. Round 9 Correction B1-R9-C01

### 2.1 Defect in the Former Proof

The [Method Catalog](专著·Treatise/方法目录·Method%20Catalog.md) formerly described the difference between actual and imaginary play as “always exactly the initial extra cell.” However, when the strategy requests an actually occupied cell, actual A chooses another vacant cell while the imaginary second player adds the requested cell to its set. The identity of the additional cell can therefore change. The former full-board ending also assigned the last move imprecisely. The defect lies in the proof invariant, not in the conclusion of Theorem M3.

### 2.2 Repaired Invariant

The Chinese and English texts now both state the following. At the same stage of a round, let \(A,B\) be the sets owned by actual A and B, and let \(I_A,I_B\) be the sets owned by the imaginary second and first players. Maintain

\[
I_B=B,\qquad I_A\subseteq A,\qquad
|A\cup B|=|I_A\cup I_B|+1.
\]

Ordinary and replacement responses both preserve these three relations step by step. Since the actually occupied set contains the imaginarily occupied set, every legal actual move by B can be fed to the imaginary strategy. Containment also transfers every winning set of the imaginary second player to actual A. The repair no longer requires the additional cell to remain the initial one.

If the actual board is full when a replacement is needed, the cardinality relation leaves exactly one imaginary cell vacant. Executing that legal request in the imagination fills the imaginary board. If the second player has still not won, the result can only be a draw, because a first-player win would contradict the imaginary winning strategy; the draw likewise contradicts its guarantee. Hence the imaginary second player has completed a winning set, and containment gives actual A the same win. B cannot complete a winning set earlier, because B's set always equals the imaginary first player's set.

### 2.3 Evidential Level and Revision Trail

This is a repair to a general proof and is not carried by finite enumeration. The existing method program continues to check only specified finite instances of pairing, tic-tac-toe, full-board two-colorings, potentials, and modular weights. It neither proves nor claims to prove M3 for arbitrary strong positional games.

- Pre-revision SHA256 of the *Method Catalog*: `3db575dcfa3ea392c93d8db6caab64909d2c1e3cc9f59303d835d911e356fe12`.
- Post-revision SHA256 of the *Method Catalog*: `8bf634a2f27f2158e9716b61dfc1b66a3fed8d8d8052e5e4012b6abc0e3b41cf`.
- The other 24 baseline files retain exactly their pre-Round-9 SHA256 values. The Round 5 verification log does not contain the defective invariant and therefore remains unchanged as a historical record.

## 3. Review of Exercises, Programs, and Finite Evidence

| Unit | Exercises | Review focus and result |
|---|---:|---|
| D2 | 5 | All five definition and rank exercises have corresponding solutions; options, paths, and reachability counts agree |
| D3 | 5 | All five backward-induction, subtraction, Bouton, and mex exercises have solutions; 84 finite Nim comparison positions pass |
| D4 | 5 | All five SG and failure-boundary exercises have solutions; 643 direct sum positions pass, with all winning moves distinguished from constructed moves |
| M1–M4 | 13 | All thirteen method exercises have solutions; mirroring, pairing, strategy stealing, potentials, and modular weights do not share an invalid common model |
| D6 | 6 | All six partizan and finite-number exercises have solutions; 64 low-birthday forms, 20 numeric forms, and 16 two-by-two subboards pass |
| D7 | 6 | All six classification and interface exercises have solutions; 16 registry records and 125 shared-allowance positions pass |
| D8 | 6 | All six algorithm, periodicity, and status exercises have solutions; 1024 DAGs, 4368 ordered Nim positions, and the specified sequence certificates pass |

There are 46 exercises in total, each with a corresponding solution in Chinese and English. All eight programs passed syntax checks and actual execution, ending with `ALL ASSERTIONS PASSED / 全部断言通过`; the problem-map program additionally prints `ALL ROUND-8 CHECKS PASSED`. The sequence digests for Kayles and Grundy's game remain `6e3d735cc17f271be1622d785596126173a494c244f0f232ef6415f7cf1be5f7` and `5d57d19dd2bb33f1950642423c60bedd63bf3df65eb03759faab0e5e953fa583`, respectively.

These passes are computational certificates only within explicitly finite ranges. In particular, the program check for Q01—Q12 covers only registration-field shapes, dates, and local/external markers. It does not read primary papers or mechanically verify complexity reductions or open status; those semantics rest on the chapter and literature review.

## 4. Bibliographic and Research-Status Boundaries

All references to P1—P12, T1—T7, and D1—D3 resolve in [Monographs and Primary Sources](专著与原始文献·Monographs%20and%20Primary%20Sources.md), whose Round 8 revision record and edition-date variants remain intact. Round 9 adds no source and does not rewrite the historical bibliography under the name of review.

The following registrations in the [Problem Map and Research Boundaries](专著·Treatise/问题图谱与研究边界·Problem%20Map%20and%20Research%20Boundaries.md) remain frozen: Q04, Q09, and Q11 stay `OPEN_AS_OF`; Q07 stays `PREPRINT_CLAIM`; Q10 stays `FINITE_COMPUTED external`; and Q12 stays `FINITE_COMPUTED local`. Published complexity results for Node-Kayles, Directed Generalized Geography, Amazons, and AMAZONS-2 are not rewritten as independent reproductions by this book. External solutions of fixed Domineering boards are not promoted to parameterized complexity conclusions.

General proofs, finite computations, external finite solutions, preprint claims, and open status remain distinct evidential levels. `NOT_CHECKED` does not mean unknown to the research community, and `OPEN_AS_OF` applies only to its registration date. Later maintenance must update both sources and verification dates.

## 5. Whole-Tree Technical Acceptance and Integrity

With this record added, the complete B1 tree contains 18 Markdown documents and 8 Python programs, for 26 files in total. Final acceptance covers relative bilingual heading hierarchies, table shapes, multisets of display and inline formulas, Math/Link nodes actually parsed by Pandoc, local relative links, source keys, line-initial unfinished markers, program syntax, and actual execution of all eight programs.

The integrity comparison uses the 25 files present at the start of Round 9 as its baseline: 24 are byte-for-byte unchanged, the *Method Catalog* is the only changed file, and this review record is the only added file. File totals and statements that “old files are unchanged” in earlier verification logs describe only their respective historical rounds and are not the current Round 9 inventory.

The complete delivery package must preserve relative paths from the B1 root, Chinese filenames, and all 26 files. After packaging, ZIP CRC, UTF-8 paths, actual extraction, byte-for-byte identity, and execution of all eight extracted programs must be checked separately. No failure in any of these checks is acceptable for delivery.

## 6. L1/L2 Verdicts and Nonclosed Items

| Object of verdict | Status | Basis | Explicitly does not mean |
|---|---|---|---|
| B1's frozen taxonomy and specified problem types | L1 pass | Sixteen eight-coordinate objects, D7-A, twelve seven-field problems, known and unknown items, and failure routes form a closed registry | Every combinatorial game is exhausted or every parameterized family is solved |
| B1's four-module treatise | L2 pass | Definitions, theorem proofs, methods and failures, 46 exercise solutions, sources, and finite certificates form a closed chain | Completion of the full surreal numbers, unified misère, general loopy/infinite theory, or advanced temperature theory |
| The discipline of combinatorial game theory as a whole | Not rated | Outside this project's frozen scope | There are no unknown unknowns |
| The individual evidential statuses of Q04, Q07, Q09, Q10, and Q11 | Retain their registrations | Open, preprint, and external finite-computation statuses are not upgraded by tutorial closure | A maturity rating substitutes for mathematical research or peer review |

B1 may therefore be registered as “L1/L2 passed within the frozen scope; nine construction rounds closed.” The nonclosed items are explicitly registered research boundaries rather than documentation defects. What remains prohibited is deleting those boundaries, presenting finite verification as a universal proof, or expanding this branch's rating into a declaration that the entire discipline is complete.

## 7. Round 9 Revision Record

- Completed a substantive review of theorem dependencies, model changes, exercise answers, verification logs, programs, and bibliographic status throughout the book.
- Repaired M3's set containment, cardinality invariant, and full-board ending in strategy stealing, synchronizing Chinese and English; the other 24 baseline files were not modified.
- Established this review record, granted L1/L2 within the frozen scope, and froze the complete-delivery boundary.
