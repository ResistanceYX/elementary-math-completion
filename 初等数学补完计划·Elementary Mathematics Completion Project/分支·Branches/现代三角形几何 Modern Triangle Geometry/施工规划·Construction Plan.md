# B3 现代三角形几何·Modern Triangle Geometry：施工规划·Construction Plan

> 版本：v0.1；规划日期：2026-12-05。  
> 当前状态：**施工规划已建立，正文施工尚未开始；不授予 L1／L2／L3／L4。** 本文件只规定后续工作，不构成九轮连续自动执行授权。  
> Version v0.1; planned 5 December 2026. **The construction plan is established, but treatise construction has not started; no L1/L2/L3/L4 rating is awarded.** This document authorizes no automatic sequence of nine rounds.

## 中文版

### 0. 规划裁决与授权边界

本轮依据已经验收的[《测绘》](测绘·Survey.md)和[《专著与原始文献》](专著与原始文献·Monographs%20and%20Primary%20Sources.md)制定施工路线。规划的核心不是把经典定理按题名排队，而是建立一条可审计的依赖链：

**有限语料冻结 → 坐标与定义底座 → 核心定理卡 → 方法与失效 → 对象谱系 → 问题图谱 → 全书复核。**

本规划只允许生成规划文档及规划包。第 1 轮及其后每一轮均须由用户另行明确授权；每轮完成后停止，提交正文、验证和边界记录，不自动进入下一轮。

### 1. 施工目标与非目标

#### 1.1 总目标

在 T01—T08 的工作坐标下，形成一套中文在前、英文完整同步的现代三角形几何教程与研究边界档案。未来可能申请的 L1 仅针对明示冻结的有限对象卡、定理卡、方法卡和问题卡；未来可能申请的 L2 仅针对实际完成并通过全书复核的教程链。

教程必须同时回答四个问题：

1. 对象在何种模型和定义域内有定义；
2. 定理怎样证明，并依赖哪些先前结果；
3. 方法在何处失效，特殊或退化三角形怎样分案；
4. 哪些内容属于本项目证明、外部正典、数据库断言、有限计算、数值实验或带日期未知项。

#### 1.2 非目标

- 不枚举全部三角形中心，不把某次 ETC 访问的最大编号写成永久总数；
- 不编写竞赛题解堆积，不以题目数量替代理论覆盖；
- 不对一般射影几何、任意代数曲线、完整复分析或一般实闭域理论重新施工；
- 不把动态几何图、浮点实验、符号计算输出或数据库收录升级为一般证明；
- 不在本规划中预设局部 L3，更不以 L4 为目标；
- 不同时启动 B4、B5、B6 或其他分支。

### 2. 卡片、编号与证据规范

#### 2.1 四类卡片

| 卡片 | 编号形式 | 必填字段 |
|---|---|---|
| 对象卡 | `Txx-Oyy` | 双语名称与别名、定义、所属板块、坐标表示、定义域、退化行为、去重键、来源、相关对象、证据状态 |
| 定理卡 | `B3-THM-xx` | 双语陈述、模型与假设、结论、完整证明、依赖卡、特殊与退化分案、坐标解释、版本与页码、验证、习题及不可推出项 |
| 方法卡 | `B3-M-xx` | 方法陈述、适用模型、经典例题、工具判据、失效条件、精确证书或外部来源 |
| 问题卡 | `B3-Q-xx` | 精确命题、参数范围、证据类型、当前状态与核查日期、原始来源、已试路径、失败原因及不可推出项 |

编号只承担稳定回指，不表示史学优先权或数学重要性排序。第 1 轮须冻结去重规则：同一对象的不同名称可以共享一张主卡，但别名、历史来源和坐标形式必须分别登记；同名异义对象不得合并。

#### 2.2 坐标与退化底座

默认参照三角形 \(ABC\) 非退化，边长为 \(a=|BC|\)、\(b=|CA|\)、\(c=|AB|\)。齐次重心坐标记为 \(P=x:y:z\)。当 \(x+y+z\ne0\) 时，仿射规范化为

\[
P=\frac{xA+yB+zC}{x+y+z}.
\]

坐标和为零的对象不能被强行规范化。齐次三线坐标 \(x:y:z\) 转为齐次重心坐标 \(ax:by:cz\)。三个齐次重心点的共线判定采用

\[
\det\begin{pmatrix}
x_1&y_1&z_1\\
x_2&y_2&z_2\\
x_3&y_3&z_3
\end{pmatrix}=0,
\]

但第 2 轮必须证明该公式与本项目采用的点、无穷远方向和坐标缩放约定相容，不能仅把它当作无定义域的模板。

第 1 轮还须固定有向长度、有向面积、循环置换、边线、顶点、无穷远线及平方根分支的记法。等边三角形中的中心重合、等腰三角形中的对称、直角三角形中的垂心位置、点在边上和坐标分母为零均须进入测试矩阵。不得用未经审查的“取极限”代替退化分案。

#### 2.3 证据状态

至少区分 `PROVED_HERE`、`STANDARD_EXTERNAL`、`FINITE_COMPUTED local`、`FINITE_COMPUTED external`、`SYMBOLIC_CERTIFICATE`、`NUMERIC_EXPERIMENT`、`DATABASE_ASSERTION`、`PREPRINT_CLAIM` 和 `OPEN_AS_OF YYYY-MM-DD`。一个条目可以具有多个状态，但必须说明各状态分别支持哪一部分。

外部定理必须回到具体版本、章节或页码；`META` 和目录不能支撑正文中的精确证明。项目内程序复跑不等于外部独立复核，ETC 条目不等于证明审查，符号结果只有在输入公式、定义域、化简规则和证书均可审计时才具有相应证明力。

### 3. 九轮施工路线

| 轮次 | 主交付 | 核心验收闸门 |
|---|---|---|
| R1 | 施工校准、有限语料冻结、四类卡片模板、文献核读计划 | 范围可枚举、编号无冲突、坐标约定一致、无越级评级 |
| R2 | 《公理与定义》及坐标底座验证 | 定义依赖无循环，规范化／无穷远／退化测试通过 |
| R3 | 《核心定理 I》：综合基础、Ceva–Menelaus、Euler、九点圆、Simson | 定理卡证明与依赖完整，有向量和特殊三角形分案通过 |
| R4 | 《核心定理 II》：坐标中心、中心函数、Gergonne／Nagel／Lemoine、Feuerbach | 坐标公式、定义域、文献页码和精确验算相互一致 |
| R5 | 《核心定理 III》：派生三角形、共轭、Brocard、Kiepert | 变换例外点完整，参数端点和透视关系不越界 |
| R6 | 《方法目录》：综合、坐标、向量／复数、变换、构造、曲线与机器辅助 | 每种方法均有例题和失效分析，T06／T07 不扩张为任意曲线分类 |
| R7 | 《三角形谱系与对象卡》：T01—T08 冻结清单、别名、去重、依赖与失效路径 | 覆盖规则实际执行，只形成限定范围 L1 候选 |
| R8 | 《问题图谱与研究边界》：动态条目、开放状态、接轨区和局部形式片段边界 | 状态带日期且来源可回指，不制造伪完整开放问题清单 |
| R9 | 《全书复核与边界固化》及分层完整交付 | 全章、习题、程序、文献、双语、公式、链接和实际解压复核后才裁决 L1／L2 |

#### 3.1 R1：施工校准与语料冻结

把规划转换为可执行清单。冻结本轮使用的教材版本、章节范围、对象纳入口径、核心与接轨区路由、卡片模板和坐标测试矩阵。旧《测绘》v0.1 保持为历史底稿；若发现实质错误，以校准编号追加勘误，不静默回写。

本轮不撰写核心定理正文，不因建立清单而授予 L1。

#### 3.2 R2：公理与定义

建立参照三角形、有向量、相似与圆的基础接口、齐次重心和三线坐标、行列式、中心函数及派生构造的精确定义。所有后续卡片只能引用已经定义或明示为外部正典接口的术语。

独立验算只承担明确有限或代数恒等式实例；一般正确性仍须证明。完成本轮不授予 L2。

#### 3.3 R3：核心定理 I——综合结构

优先完成 Ceva、Menelaus、圆幂、Euler 线、九点圆和 Simson 相关定理卡。每卡均附依赖图、证明、特殊三角形分案和同步习题解答。若某结果只核到题名或摘要，不得写成已复核定理。

#### 3.4 R4：核心定理 II——坐标中心与经典关系

完成经典中心的坐标表示、中心函数的齐次性与循环置换规则，以及 Gergonne、Nagel、Lemoine 和 Feuerbach 相关的冻结定理卡。Feuerbach 定理若未形成完整可审计证明，本轮不能标记完成，也不能把它静默推给 R9。

#### 3.5 R5：核心定理 III——派生构造与共轭

覆盖垂足、反垂足、切线、中点及其他冻结派生三角形，以及等角、等截、Brocard 和 Kiepert 结构。顶点、边线、无穷远对象和 Kiepert 参数端点必须分案；高次曲线只进入明示的有限接口。

#### 3.6 R6：方法目录与失效分析

按“方法陈述→经典例题→何时失效”整理综合法、齐次坐标、向量／复数记法、变换、尺规与轨迹、圆锥曲线接口、符号计算和数值实验。方法卡不得反过来偷渡尚未证明的定理；外部分析或代数几何工具必须标为接轨区。

#### 3.7 R7：谱系与对象卡

执行 R1 冻结的覆盖和去重规则，形成 T01—T08 对象卡、定理依赖、别名索引和失效路径。R7 只能提出限定范围 L1 候选；是否存在漏项、重名和未执行规则，由 R9 再裁决。

#### 3.8 R8：问题图谱与研究边界

逐条登记动态数据库条目、计算机发现、特殊曲线或中心函数的开放状态。任何“未解决”均附精确命题、来源和核查日期。局部 RCF 片段只可登记为未来 L3 候选规格；若未另获研究授权，不在教程施工中顺带宣布新可判定性定理。

#### 3.9 R9：全书复核与边界固化

逐章核对定义、定理、依赖、习题、来源和程序，检查中英文公式镜像、卡片编号、表格和链接。L1／L2 可以授予、限缩授予或拒绝；文件数量和九轮完成本身均不构成通过理由。L3、L4 不在默认裁决目标内。

### 4. 第 1 轮任务书

若用户另行授权“执行 B3 第 1 轮”，该轮只完成以下工作：

1. 新建《施工校准与勘误》，冻结工具判据、默认模型、接轨区和旧测绘勘误；
2. 新建《语料冻结与卡片规范》，列出有限来源清单、纳入／排除规则、四类卡片模板、编号和去重规则；
3. 建立坐标与退化测试矩阵，至少覆盖一般、等腰、等边、直角、边上点、坐标和为零及分母为零情形；
4. 对实际核读的 Yiu、Altshiller-Court／Johnson、Kimberling 等来源逐条记录版本、章节和页码；未新增核读时，不虚构书目版本升级；
5. 建立正文层与验证层短路径增量包并实际解压验收。

R1 只写上述校准与语料文件，不写《公理与定义》或 R3—R8 正文，不设置数学习题凑数，不启动 ETC 全库抓取，不申请 L1／L2／L3／L4。

### 5. 跨轮验收与停止条件

每轮均执行以下验收：

- 中文与英文结构完整，编号标题、表格形状、公式和关键状态标记成对一致；
- 所有本地链接实际存在，书目回指能定位到所声明的版本和核读范围；
- 定理依赖无未声明循环，证明中的定义域和外部工具没有被省略；
- 习题与双语解答同步，独立程序通过语法检查和从头实际运行；
- 源树和解压树均无缓存产物，ZIP 通过 CRC、UTF-8 路径和逐字节一致性检查。

出现以下任一情形必须停止并登记，不得强行完成轮次：

1. 证明与精确计算冲突；
2. 特殊或退化三角形给出反例，而正文尚未限缩定义域；
3. 关键定理只有书目题名、目录或不可访问来源支撑；
4. 施工过程中不断扩大语料，使覆盖规则无法闭合；
5. 发现需要未授权的新研究、形式化证明或外部工具才能维持原目标。

### 6. 打包与文件保护

每轮默认提供“正文层”和“验证层”两个短路径增量包，不默认生成单一完整仓库大包。包内使用 `B3-Rn-T/`、`B3-Rn-V/` 等短根目录，并附还原本体位置说明；正文内容不因打包而改写。R9 若需完整交付，仍按正文、验证、总账分层提供。

《测绘》v0.1 和本规划 v0.1 的历史版本不得被后续轮次静默覆盖。书目可以随真实核读增加版本和修订记录，但不得把旧的 `PENDING` 条目无证据改为 `PASSAGES`。每轮记录新增文件、修改文件和保持不变文件的校验结果。本地生成与验收不等于 GitHub 已同步。

### 7. 评级闸门

- **L1**：只考虑 R1 冻结且 R7 实际执行的有限语料；必须证明覆盖、去重、依赖和失效路径完整。
- **L2**：只考虑 R2—R8 形成的公理—定理—方法—习题—研究边界链；必须由 R9 复核后裁决。
- **局部 L3**：必须另立明确签名、公式片段、模型类、判定算法和覆盖全部合法句子的一般证明；不得从若干 RCF 实例或符号计算自动推出。
- **L4**：不是九轮施工目标，动态数据库和公开问题不会因教程完成而自动清零。

### 8. 本轮交付与停止线

本轮只新增本《施工规划》及包含《测绘》《专著与原始文献》《施工规划》的短路径规划包，不修改两份既有 B3 文档，不回写 README、章程、登记册或交接文档，也不开始 R1。

下一条授权若继续施工，应为“执行 B3 第 1 轮”。在那之前，B3 的本分支状态为“已测绘，施工规划已建立，正文施工待授权”；README 等总账仍保持原状，待用户审定规划后另行回写，不授予任何闭合级别。

## English Version

### 0. Planning Decision and Authorization Boundary

This plan follows the accepted [*Survey*](测绘·Survey.md) and [*Monographs and Primary Sources*](专著与原始文献·Monographs%20and%20Primary%20Sources.md). Its purpose is not to arrange classical theorems by title, but to establish an auditable dependency chain:

**freeze a finite corpus → build coordinate and definitional foundations → write core theorem cards → analyze methods and failures → build the object taxonomy → register the problem map → conduct a whole-book review.**

This planning round permits only the planning document and its package. Round 1 and every later round require separate explicit user authorization. Each round stops after submitting its treatise material, verification, and boundary record; no next round starts automatically.

### 1. Construction Goals and Non-Goals

#### 1.1 General Goal

Under coordinates T01—T08, produce a modern-triangle-geometry treatise and research-boundary archive with complete Chinese and English versions, Chinese first. A future L1 application may concern only expressly frozen finite object, theorem, method, and problem cards. A future L2 application may concern only the actually completed treatise chain after a whole-book review.

The treatise must answer four questions:

1. In which model and domain is each object defined?
2. How is each theorem proved, and on which earlier results does it depend?
3. Where does each method fail, and how are special or degenerate triangles separated?
4. Which material is proved in this project, supplied by an external canon, asserted by a database, finitely computed, numerically experimental, or unknown as of a stated date?

#### 1.2 Non-Goals

- Do not enumerate every triangle center or turn the largest ETC identifier seen on one visit into a permanent total;
- Do not accumulate olympiad solutions or substitute problem counts for theoretical coverage;
- Do not reconstruct general projective geometry, arbitrary algebraic curves, full complex analysis, or the general theory of real-closed fields;
- Do not promote dynamic-geometry pictures, floating-point experiments, symbolic output, or database inclusion into general proofs;
- Do not presuppose scoped L3 in this plan or aim at L4;
- Do not start B4, B5, B6, or any other branch in parallel.

### 2. Card, Numbering, and Evidence Rules

#### 2.1 Four Card Types

| Card | Identifier form | Required fields |
|---|---|---|
| Object card | `Txx-Oyy` | bilingual names and aliases, definition, sector, coordinate representation, domain, degenerate behavior, deduplication key, source, related objects, and evidence status |
| Theorem card | `B3-THM-xx` | bilingual statement, model and hypotheses, conclusion, complete proof, dependency cards, special and degenerate cases, coordinate interpretation, edition and pages, verification, exercises, and non-entailments |
| Method card | `B3-M-xx` | method statement, applicable models, classical example, tool criterion, failure conditions, and exact certificate or external source |
| Problem card | `B3-Q-xx` | exact proposition, parameter range, evidence type, dated current status, primary source, attempted route, cause of failure, and non-entailments |

Identifiers provide stable references, not historical priority or a ranking of mathematical importance. Round 1 must freeze deduplication rules. Different names for one object may share a principal card, but aliases, historical sources, and coordinate forms must be registered separately; distinct objects sharing a name must not be merged.

#### 2.2 Coordinate and Degeneracy Foundations

The default reference triangle \(ABC\) is nondegenerate, with \(a=|BC|\), \(b=|CA|\), and \(c=|AB|\). Homogeneous barycentric coordinates are written \(P=x:y:z\). If \(x+y+z\ne0\), affine normalization gives

\[
P=\frac{xA+yB+zC}{x+y+z}.
\]

Objects whose coordinate sum is zero must not be forced into this normalization. Homogeneous trilinears \(x:y:z\) convert to homogeneous barycentrics \(ax:by:cz\). Collinearity of three homogeneous barycentric points uses

\[
\det\begin{pmatrix}
x_1&y_1&z_1\\
x_2&y_2&z_2\\
x_3&y_3&z_3
\end{pmatrix}=0,
\]

but Round 2 must prove compatibility with this project's conventions for points, directions at infinity, and coordinate scaling rather than treating the formula as a domain-free template.

Round 1 must also fix notation for directed lengths, directed areas, cyclic substitutions, sidelines, vertices, the line at infinity, and square-root branches. The test matrix must include center coincidences in equilateral triangles, symmetry in isosceles triangles, the orthocenter in right triangles, points on sidelines, and zero denominators. An unexamined “take the limit” is not a substitute for a degeneracy analysis.

#### 2.3 Evidence Statuses

At minimum, distinguish `PROVED_HERE`, `STANDARD_EXTERNAL`, `FINITE_COMPUTED local`, `FINITE_COMPUTED external`, `SYMBOLIC_CERTIFICATE`, `NUMERIC_EXPERIMENT`, `DATABASE_ASSERTION`, `PREPRINT_CLAIM`, and `OPEN_AS_OF YYYY-MM-DD`. An entry may carry several statuses, but each status must be tied to the part it supports.

Every external theorem requires a specific edition, chapter, or page. `META` and tables of contents do not support an exact proof in the treatise. Rerunning a project program is not external independent review, an ETC entry is not proof review, and symbolic output has corresponding force only when its input formula, domain, simplification rules, and certificate are auditable.

### 3. Nine-Round Construction Route

| Round | Principal delivery | Core acceptance gate |
|---|---|---|
| R1 | construction calibration, finite-corpus freeze, four card templates, and source-reading plan | enumerable scope, no identifier conflicts, consistent coordinate conventions, and no rating escalation |
| R2 | *Axioms and Definitions* and coordinate-foundation checks | acyclic definitional dependencies and passing normalization/infinity/degeneracy tests |
| R3 | *Core Theorems I*: synthetic foundations, Ceva–Menelaus, Euler, nine-point circle, and Simson | complete theorem-card proofs and dependencies, directed quantities, and special-triangle cases |
| R4 | *Core Theorems II*: coordinate centers, center functions, Gergonne/Nagel/Lemoine, and Feuerbach | agreement among coordinate formulas, domains, source pages, and exact checks |
| R5 | *Core Theorems III*: derived triangles, conjugacies, Brocard, and Kiepert | complete transformation exceptions and no overreach in parameter endpoints or perspectivity |
| R6 | *Method Catalog*: synthetic, coordinate, vector/complex, transformation, construction, curve, and machine-assisted methods | examples and failure analysis for every method, with T06/T07 not expanded to arbitrary curve classification |
| R7 | *Triangle Taxonomy and Object Cards*: frozen T01—T08 list, aliases, deduplication, dependencies, and failure paths | coverage rules actually executed; scoped L1 candidate only |
| R8 | *Problem Map and Research Boundaries*: dynamic entries, open statuses, junction zones, and scoped formal-fragment boundaries | dated, source-backed statuses without a falsely exhaustive open-problem list |
| R9 | *Whole-Book Review and Boundary Freeze* and layered complete delivery | L1/L2 adjudication only after chapters, exercises, programs, sources, bilingual structure, formulas, links, and actual extraction are reviewed |

#### 3.1 R1: Construction Calibration and Corpus Freeze

Turn this plan into an executable registry. Freeze the editions and chapter ranges used in the round, object inclusion rules, core-versus-junction routing, card templates, and the coordinate test matrix. Survey v0.1 remains a dated historical document. Any substantive error receives a numbered calibration correction rather than a silent rewrite.

This round writes no core-theorem treatise and receives no L1 merely for creating a registry.

#### 3.2 R2: Axioms and Definitions

Define the reference triangle, directed quantities, basic interfaces for similarity and circles, homogeneous barycentric and trilinear coordinates, determinants, center functions, and derived constructions. Later cards may use only terms already defined or expressly registered as external canonical interfaces.

Independent checks cover only explicit finite instances or algebraic identities; general correctness still requires proof. Completing this round awards no L2.

#### 3.3 R3: Core Theorems I—Synthetic Structures

Prioritize theorem cards for Ceva, Menelaus, circle power, the Euler line, the nine-point circle, and Simson-related results. Each card carries a dependency graph, proof, special-triangle cases, and synchronized exercise solutions. A result known only from a title or abstract is not a reviewed theorem.

#### 3.4 R4: Core Theorems II—Coordinate Centers and Classical Relations

Cover coordinate representations of classical centers, homogeneity and cyclic-substitution rules for center functions, and the frozen theorem cards concerning Gergonne, Nagel, Lemoine, and Feuerbach. If the Feuerbach theorem lacks a complete auditable proof, the round cannot be marked complete and the gap cannot be silently deferred to R9.

#### 3.5 R5: Core Theorems III—Derived Constructions and Conjugacies

Cover pedal, antipedal, tangential, midpoint, and other frozen derived triangles, together with isogonal, isotomic, Brocard, and Kiepert structures. Vertices, sidelines, objects at infinity, and Kiepert parameter endpoints require separate cases. Higher-degree curves enter only through expressly delimited interfaces.

#### 3.6 R6: Method Catalog and Failure Analysis

Organize synthetic methods, homogeneous coordinates, vector/complex notation, transformations, ruler-and-compass constructions and loci, conic interfaces, symbolic computation, and numerical experiments as “statement → classical example → failure conditions.” Method cards must not smuggle in unproved theorems. External analytic or algebraic-geometric tools belong to junction zones.

#### 3.7 R7: Taxonomy and Object Cards

Execute the coverage and deduplication rules frozen in R1, producing T01—T08 object cards, theorem dependencies, alias indices, and failure paths. R7 may propose only a scoped L1 candidate; R9 must independently adjudicate omissions, naming collisions, and unexecuted rules.

#### 3.8 R8: Problem Map and Research Boundaries

Register dynamic database entries, computer discoveries, and open statuses for special curves or center functions item by item. Every “unsolved” statement requires an exact proposition, source, and checking date. A scoped RCF fragment may be registered only as a specification for a future L3 candidate; without separate research authorization, tutorial construction does not incidentally announce a new decidability theorem.

#### 3.9 R9: Whole-Book Review and Boundary Freeze

Review definitions, theorems, dependencies, exercises, sources, and programs chapter by chapter, and check bilingual formula mirrors, card identifiers, tables, and links. L1/L2 may be awarded, narrowly awarded, or refused; file counts and completion of nine rounds are not themselves reasons to pass. Neither L3 nor L4 is a default adjudication target.

### 4. Round-1 Brief

If the user separately authorizes “execute B3 Round 1,” that round will only:

1. create *Construction Calibration and Corrections*, freezing the tool criterion, default model, junction zones, and corrections to the old survey;
2. create *Corpus Freeze and Card Schemas*, specifying the finite source list, inclusion/exclusion rules, four card templates, identifiers, and deduplication rules;
3. establish a coordinate and degeneracy test matrix covering at least generic, isosceles, equilateral, right triangles, points on sidelines, zero coordinate sums, and zero denominators;
4. record the edition, chapter, and pages actually read for Yiu, Altshiller-Court/Johnson, Kimberling, and other sources, without inventing a bibliography-version upgrade when no new reading occurred;
5. create short-path incremental packages for the treatise and verification layers and test their actual extraction.

R1 writes no treatise body beyond its calibration and corpus documents. In particular, it does not write *Axioms and Definitions*, which belongs to R2, and does not draft R3—R8 early. It creates no artificial exercise quota, starts no ETC-wide crawl, and applies for no L1/L2/L3/L4 rating.

### 5. Cross-Round Acceptance and Stop Conditions

Every round must pass the following checks:

- complete Chinese and English structures, with mirrored numbered headings, table shapes, formulas, and key status marks;
- every local link resolves, and every bibliographic back-reference locates the claimed edition and reading range;
- no undeclared dependency cycle, omitted domain condition, or concealed external tool occurs in a proof;
- exercises and bilingual solutions remain synchronized, and independent programs pass syntax checks and fresh execution;
- neither source nor extracted trees contain cache artifacts, and every ZIP passes CRC, UTF-8 path, and byte-identity checks.

Stop and register the issue rather than forcing completion if any of the following occurs:

1. a proof conflicts with exact computation;
2. a special or degenerate triangle supplies a counterexample before the domain has been narrowed;
3. a key theorem rests only on a title, table of contents, or inaccessible source;
4. the corpus expands during construction so that the coverage rule cannot close;
5. maintaining the original target requires unauthorized new research, formal proof, or external tools.

### 6. Packaging and File Protection

Each round normally supplies two short-path incremental packages, a treatise layer and a verification layer, rather than one monolithic repository archive. Short roots such as `B3-Rn-T/` and `B3-Rn-V/` are used, together with instructions for restoring the canonical locations. Packaging does not rewrite mathematical content. If R9 requires a complete delivery, it remains divided into treatise, verification, and ledger layers.

Historical versions of Survey v0.1 and this Construction Plan v0.1 must not be silently overwritten by later rounds. The bibliography may gain versions and revision records reflecting genuine new reading, but an old `PENDING` entry may not become `PASSAGES` without evidence. Each round records added, modified, and unchanged files with integrity checks. Local generation and acceptance do not imply GitHub synchronization.

### 7. Rating Gates

- **L1**: consider only the finite corpus frozen in R1 and actually processed in R7; coverage, deduplication, dependencies, and failure paths must be complete.
- **L2**: consider only the axiom–theorem–method–exercise–research-boundary chain formed in R2—R8, with a verdict issued only after R9 review.
- **Scoped L3**: require a separate explicit signature, formula fragment, model class, decision algorithm, and general proof covering every legal sentence; a collection of RCF instances or symbolic computations is insufficient.
- **L4**: not a goal of the nine-round construction. Dynamic databases and public problems are not automatically eliminated by completing a treatise.

### 8. Present Delivery and Stop Line

This round adds only the present *Construction Plan* and a short-path planning package containing the *Survey*, *Monographs and Primary Sources*, and *Construction Plan*. It modifies neither existing B3 document, rewrites no README, charter, registry, or handover document, and does not begin R1.

The next authorization, if construction is to continue, should be “execute B3 Round 1.” Until then, B3's branch-level status is “surveyed; construction plan established; treatise construction awaiting authorization.” The README and other ledgers remain unchanged pending the user's review and a separate ledger update; no closure rating is awarded.
