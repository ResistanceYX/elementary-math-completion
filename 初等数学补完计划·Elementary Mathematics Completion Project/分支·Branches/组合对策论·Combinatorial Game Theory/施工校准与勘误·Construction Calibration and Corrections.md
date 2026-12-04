# B1 施工校准与勘误·Construction Calibration and Corrections

## 中文版

### 0. 文档状态

- **分支**：B1《组合对策论·Combinatorial Game Theory》。
- **轮次**：第 1 轮施工。
- **校准日期**：2026-12-04。
- **效力**：本文件冻结本轮采用的适用范围、分级口径与旧测绘勘误；只作用于 B1 新档案，不回改章程、交接文档、旧测绘或其他分支。
- **当前成熟度**：在施分支。第 1 轮完成不等于整支达到 L1 或 L2。

### 1. 适用范围冻结

#### 1.1 核心对象

B1 教程的默认模型是二人、零和、完全信息、轮流行动、无随机行动、无同时行动的组合博弈。除另有明示外，位置图有限且不存在无限行动序列；双方均知道规则与当前位置。

默认采用**正规玩法**：无法行动者负。若某个位置对双方开放相同的行动集合，则称其为**无偏**；若双方行动集合可以不同，则称其为**有偏**。正规玩法、无偏性、有限终止性是三件不同的事，不得互相替代。

两个分量的**析取和**记作 \(G+H\)：行动者恰在一个分量中行动，另一个分量保持不变；一个分量中的行动不得改变另一个分量的规则、可选项或资源。所谓“两个相同分量”不仅指图形相似，还要求当前位置同构、后续行动规则相同且彼此独立。

#### 1.2 理论覆盖

1. 无偏、有限终止、正规玩法理论，推进至 mex、Nim、Sprague–Grundy 定理与析取和分解。
2. 配对、镜像、策略窃取、权重或势函数等方法，分别标明所适用的规则模型，不强行纳入同一个无偏模具。
3. 有偏部分只进入有限博弈、数值博弈、有限 Conway 数及必要的基本比较。
4. 游戏谱系、限定问题族的分类、算法复杂度与研究边界只作有来源的分层陈述。

#### 1.3 接轨区与排除项

完整超现实数体系、一般 loopy 或无限博弈、深入温度理论、misère 统一代数、计分或拍卖博弈等，只在确有教学必要时标为接轨区。具体游戏的大规模求解攻关、AI 训练或工程实现不属于 B1 本轮施工目标。

“有限”只约束本项目所讨论的位置系统，不预先推出所有相关问题在计算、逻辑或分类意义上都容易。

### 2. L1／L2 裁决口径

- **L1 的对象**是最终冻结的游戏谱系与问题类型。达到 L1 只表示这些对象已有明确的分类坐标、已知结果与未知项登记，不表示所有具体游戏均已解决，更不表示整个组合对策论不存在“未知的未知”。
- **L2 的对象**是本分支的四模块教程。它要求公理与定义、核心定理及证明、方法与失效分析、习题与解答、文献回指和研究边界形成闭环，并足以把初学者带到限定研究边界。
- Domineering、Amazons 等游戏中仍存在大量未解问题；有限对象的数量有限，也不能证明整个参数化问题族不存在逻辑或计算困难。
- 当前只完成首个方法单元，**不授予 L1 或 L2 标签**。后续评级必须根据完整交付复核，而不是根据目录或计划授予。

### 3. 旧测绘勘误登记

下表记录的是新教程必须采用的修正口径。旧《测绘》作为历史工作底稿保留，不在本轮回改。

| 编号 | 旧表述或其问题 | 新档案采用的修正 |
|---|---|---|
| B1-E01 | “Nim 是无偏理论中唯一完全可手算的完备解。” | 该唯一性断言不成立。若干取子博弈和特殊博弈也有简明完备解。改为：“Nim 是最核心、最具一般连接意义的完备解之一。” |
| B1-E02 | 不附条件地使用 Sprague–Grundy 定理。 | 必须明确有限、终止、无偏、正规玩法及析取和等假设。有限个位置但允许循环时，不得不加说明地套用普通 SG 理论。 |
| B1-E03 | “对象有限，所以不存在哥德尔区。” | 删除该推断。单个对象有限，不自动排除整个问题族的逻辑或计算困难；不得补写貌似漂亮但没有依据的不可判定性证明。 |
| B1-E04 | 把 L1 写成“整个 CGT 不存在未知的未知”。 | L1 只针对冻结的谱系与问题类型。未解的具体位置、参数族、周期性与复杂度问题仍须逐项登记。 |
| B1-E05 | 把策略窃取和配对策略统一塞入“无偏正规玩法”。 | 分别陈述其模型。它们常服务于 Hex、强位置博弈等相邻模型；若行动集、胜负规则或终止条件不同，必须另行假设和证明。 |

### 4. 定理、文献与计算纪律

1. 每个定理先列模型与假设，再给证明；不能只写定理名或只给例子。
2. 镜像策略首节直接证明 \(G+G\) 的不变量，不提前调用 Bouton 定理、Nim 和或 Sprague–Grundy 定理。
3. 经典例题必须展示实际合法行动；失效分析尽量给出最小反例，而非只说“条件不满足”。
4. 习题与解答同步书写；有限计算只验证明确列出的有限实例，不升级为全称定理。
5. 书目区分首版、修订版、重印和电子注册日期。DOI 可核到注册记录，不等于已逐页核对全书；页码级转录必须另查原文。
6. 403、404、超时、限流或搜索零结果只是访问状态，不据此断言文献不存在。旧链接失效时，优先寻找期刊、出版社、图书馆或明确公共档案入口。
7. 不收录来源不明或疑似侵权的专著全文，不把二手书目中的错字反向污染正式条目。

### 5. 第 1 轮交付边界

本轮新增并只新增以下 B1 内容：

1. 本施工校准与勘误文件；
2. B1 共享《专著与原始文献》底座；
3. 《方法目录》M1“镜像策略”中英文完整单元，含例题、失效分析、习题与解答；
4. 可独立复跑的有限验算及验证记录。

本轮不写 Nim 一般理论、mex 或 Sprague–Grundy 的正式章节，不开展游戏谱系总分类，不修改其他分支。下一轮从公理与定义开始，并继承本文件的模型口径。

### 6. 修订记录

- **2026-12-04，第 1 轮**：建立范围冻结、分级裁决和 B1-E01—B1-E05 勘误；未修改旧测绘。

# English Version

## 0. Document Status

- **Branch**: B1, *Combinatorial Game Theory*.
- **Round**: Construction Round 1.
- **Calibration date**: 2026-12-04.
- **Effect**: This document freezes the scope, classification criteria, and corrections to the old survey used in this round. It applies only to the new B1 archive and does not retroactively edit the charter, handover document, old survey, or any other branch.
- **Current maturity**: Under construction. Completing Round 1 does not make the whole branch L1 or L2.

## 1. Frozen Scope

### 1.1 Core Objects

The default model for the B1 treatise is a two-player, zero-sum, perfect-information combinatorial game with alternating moves, no chance moves, and no simultaneous actions. Unless explicitly stated otherwise, the position graph is finite and admits no infinite play; both players know the rules and the current position.

The default is the **normal-play convention**: a player unable to move loses. A position is **impartial** if both players have the same set of options, and **partizan** if their option sets may differ. Normal play, impartiality, and finite termination are three distinct assumptions; none may be substituted for another.

The **disjunctive sum** of two components is denoted \(G+H\): the player moves in exactly one component and leaves the other unchanged. A move in one component must not change the rules, options, or resources of the other. “Two identical components” means more than visual similarity: they must be isomorphic as current positions, follow the same subsequent move rules, and be independent of one another.

### 1.2 Theoretical Coverage

1. Impartial, finite, terminating, normal-play theory through mex, Nim, the Sprague–Grundy theorem, and decomposition into disjunctive sums.
2. Pairing, mirroring, strategy stealing, weights, potential functions, and related methods, each with its own rule model stated explicitly rather than forced into a single impartial framework.
3. For partizan games, only finite games, numerical games, finite Conway numbers, and the basic comparisons needed for those topics.
4. A sourced, layered account of the game taxonomy, classification of delimited problem families, algorithmic complexity, and research boundaries.

### 1.3 Interfaces and Exclusions

The full surreal-number system, general loopy or infinite games, advanced temperature theory, a unified algebra of misère games, and scoring or auction games are interface topics, mentioned only when pedagogically necessary. Large-scale solving projects for particular games, AI training, and engineering implementations are not objectives of this round of B1.

“Finite” constrains the position systems discussed here; it does not imply in advance that every associated computational, logical, or classificatory question is easy.

## 2. Criteria for L1 and L2

- **L1 concerns** the ultimately frozen game taxonomy and problem types. It means only that these objects have explicit classification coordinates and registers of known results and unknown items. It does not mean that every particular game has been solved, still less that the whole of combinatorial game theory contains no “unknown unknowns.”
- **L2 concerns** the four-module treatise for this branch. It requires a closed chain of axioms and definitions, core theorems with proofs, methods with failure analysis, exercises with solutions, bibliographic back-references, and research boundaries, sufficient to take a beginner to the delimited research frontier.
- Domineering, Amazons, and other games still contain many open problems. Nor does a finite collection of individual objects prove that an entire parametrized problem family is free of logical or computational difficulty.
- Only the first method unit is completed in this round; **neither an L1 nor an L2 label is awarded**. Any later rating must follow a review of the complete deliverable, not its table of contents or plan.

## 3. Register of Corrections to the Old Survey

The following corrections govern the new treatise. The old survey remains unchanged as a historical working document.

| ID | Old wording or defect | Correction adopted in the new archive |
|---|---|---|
| B1-E01 | “Nim is the unique completely hand-computable complete solution in impartial theory.” | This uniqueness claim is false. Several subtraction games and special games also have concise complete solutions. Replace it with: “Nim is one of the most central complete solutions and has exceptionally general connections.” |
| B1-E02 | The Sprague–Grundy theorem is used without its hypotheses. | State finiteness, termination, impartiality, normal play, disjunctive sums, and other relevant assumptions. If a game has finitely many positions but permits cycles, ordinary SG theory must not be applied without further explanation. |
| B1-E03 | “The objects are finite, so there is no Gödel region.” | Delete this inference. Finiteness of each individual object does not automatically exclude logical or computational difficulty for an entire problem family. No unsupported substitute proof of undecidability may be added. |
| B1-E04 | L1 is described as meaning that “the whole of CGT has no unknown unknowns.” | L1 applies only to the frozen taxonomy and problem types. Open positions, parametric families, periodicity questions, and complexity problems must still be registered individually. |
| B1-E05 | Strategy stealing and pairing are forced into a single “impartial normal-play” framework. | State their models separately. They often serve adjacent models such as Hex and strong positional games. Different option sets, winning conventions, or termination conditions require separate hypotheses and proofs. |

## 4. Discipline for Theorems, Sources, and Computation

1. State the model and hypotheses before every theorem, and then give a proof; a theorem name or an example alone is insufficient.
2. The opening mirror-strategy unit proves the invariant for \(G+G\) directly, without invoking Bouton's theorem, nim-addition, or the Sprague–Grundy theorem in advance.
3. A classical example must display actual legal moves. Failure analysis should give a minimal counterexample whenever possible, rather than merely saying that a hypothesis fails.
4. Exercises and solutions are written together. Finite computation verifies only explicitly listed finite instances and is never promoted to a universal theorem.
5. Bibliographic entries distinguish first editions, revisions, reissues, and electronic registration dates. A DOI verifies registration metadata, not page-by-page inspection of the whole book; page-level transcription requires separate consultation of the original.
6. HTTP 403, HTTP 404, timeouts, rate limits, and empty search results are access conditions, not evidence that a source does not exist. When an old link fails, prefer a journal, publisher, library, or established public archive.
7. Do not include full monographs from unclear or apparently infringing sources, and do not propagate typographical errors from secondary bibliographies into formal entries.

## 5. Deliverable Boundary for Round 1

This round adds only the following B1 material:

1. This construction-calibration and corrections document;
2. The shared B1 monograph and primary-source base;
3. The complete bilingual M1 “Mirror Strategy” unit of the method catalog, including an example, failure analysis, exercises, and solutions;
4. Independently reproducible finite checks and a verification log.

This round does not write the formal chapters on general Nim theory, mex, or Sprague–Grundy theory, does not undertake a global game taxonomy, and does not modify other branches. The next round begins with axioms and definitions and inherits the model conventions fixed here.

## 6. Revision History

- **2026-12-04, Round 1**: Established the frozen scope, classification criteria, and corrections B1-E01—B1-E05; the old survey was not modified.
