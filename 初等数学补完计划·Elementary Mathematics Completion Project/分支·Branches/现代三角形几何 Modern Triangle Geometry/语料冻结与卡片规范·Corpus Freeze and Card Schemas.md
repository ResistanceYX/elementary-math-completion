# B3 语料冻结与卡片规范·Corpus Freeze and Card Schemas

> 版本：v0.1；冻结日期：2026-12-07。  
> 状态：**R1 有限语料、卡片接口和测试矩阵已冻结；未生成正式对象卡、定理卡、方法卡或问题卡；不授予 L1／L2／L3／L4。**  
> Version v0.1; frozen 7 December 2026. **The R1 finite corpus, card interfaces, and test matrix are frozen; no formal object, theorem, method, or problem card has yet been produced; no L1/L2/L3/L4 rating is awarded.**

## 中文版

### 0. 冻结对象与效力

本文件冻结四样东西：有限来源及其用途、对象纳入／排除规则、四类卡片与去重接口、坐标与退化测试矩阵。它执行[《施工规划》](施工规划·Construction%20Plan.md)的 R1 任务，并受[《施工校准与勘误》](施工校准与勘误·Construction%20Calibration%20and%20Corrections.md)约束。

“有限语料已冻结”不等于“语料已经全部核读”，更不等于“对象已经登记完备”。R7 必须实际执行本规则并逐条给出纳入、排除、合并和拆分记录；R9 才能裁决是否形成限定范围 L1。当前不为未来卡片预设总数。

### 1. 有限来源清单

#### 1.1 来源角色与封闭边界

| 来源 | 本轮冻结的可用范围 | 角色 | 核读状态与扩展限制 |
|---|---|---|---|
| B3-S01 | Yiu，Version 13.0411：第 1—8 章（印刷页 1–108）；§9.1–§9.3、§10.4、§11.3.1–§11.3.3 | `GENERATIVE` | R1 只核读了校准台账明示段落；其余范围须逐段核读后使用，不自动升级为 `PASSAGES` |
| B3-S02 | ETC Part 1 的 `NOTATION AND COORDINATES` 与 X(1)—X(18) 的名称、定义段和坐标段 | `GENERATIVE`＋`DATABASE` | 只限 2026-12-07 实际打开页面；各条目的长关系表、后续分页和 X(19) 起均不在当前生成语料内 |
| B3-S03 | Altshiller-Court，1952 第 2 版及其 2007 重印 | `CHECK_ONLY` | 保持 `META`；未来核读可复核已纳入对象和定理，但不能凭全书题名增加新对象 |
| B3-S04 | Johnson，既有书目登记的 *Modern Geometry* 及明示重印 | `CHECK_ONLY` | 保持 `META`；题名和重印关系按 B3-CAL-04 处理 |
| B3-S05 | Kimberling 1998，1–295 | `CHECK_ONLY` | 保持 `META`；页段是出版信息，不是已读范围 |
| B3-S06 | Honsberger 1995 | `CHECK_ONLY` | 保持 `META`；网页章节线索不代替直接核读 |

`GENERATIVE` 表示可以在执行下述对象规则时提供候选；`CHECK_ONLY` 表示只能为已经纳入的对象或命题补充证明、异名和版本证据；`DATABASE` 表示其断言必须另记 `DATABASE_ASSERTION`。没有第七个隐式来源。Gallatly、Mackay、*Forum Geometricorum*、ETC 主入口当前页、X(19) 及其后条目、其他论文和网页均为 `OUT_OF_SCOPE`，除非未来另获授权并发布新的语料冻结版本。

#### 1.2 覆盖生成算法

R7 对每一候选对象依次执行：

1. 检查它是否属于 §2 的封闭种子表，或是否是某种子对象在 B3-S01／B3-S02 明示段落中不可缺少的定义依赖；
2. 为它指定唯一主板块和稳定的构造性定义，记录参考三角形、方向、参数与分支；
3. 按 §5 去重，决定新建主卡、作为别名合并、拆分为同名异义卡，或标记 `OUT_OF_SCOPE`；
4. 给出精确来源定位和证据状态，并执行 §7 的特殊与退化测试；
5. 对“不可缺少的定义依赖”递归执行同一过程，直到闭合；每个新增依赖都必须登记由哪张种子卡触发，不得借“相关”“类似”“进一步推广”扩张。

封闭种子表和有限来源共同限定最大范围。定义依赖不是自由添加入口：若新增对象只用于推广、Namedropping、扩展数据库关系或增加题目数量，一律排除。

### 2. 封闭种子表

下表冻结的是**允许生成主卡的对象族上限**，不是宣称每项已经写成卡片。若某项在冻结来源中找不到可审计定义，R7 必须登记缺口，不能用常识补写。圆、线、派生三角形和变换只建一张主卡，不因同时属于多个板块而重复计数。

| 板块 | 允许生成的种子对象族 | 明确边界 |
|---|---|---|
| T01 综合基础 | 有向分比、调和分割、相似、位似、Ceva／Menelaus 构形、圆幂、根轴 | 只收与三角形参照直接相连的有限构形，不重写整个欧氏几何 |
| T02 经典点线圆 | 内心与三旁心、重心、外心、垂心、九点中心、Spieker 中心、Gergonne 点、Nagel 点、Lemoine 点、两个 Fermat 点、两个 Napoleon 点、Feuerbach 点、两个 Brocard 点；外接圆、内切圆、三旁切圆、九点圆、Brocard 圆；Euler 线、Simson 线、Brocard 轴 | 特殊三角形中的重合不合并定义；Mittenpunkt 等只在成为定义依赖时进入 |
| T03 坐标与中心函数 | 齐次／绝对重心坐标、齐次三线坐标、Conway 记法、中心函数、循环与对称表示、边线、无穷远方向、无穷远线、tripole／tripolar | 不纳入任意双有理变换或未指定中心函数全集 |
| T04 派生三角形 | 中点、垂足、反垂足、塞瓦、外接塞瓦、切线、垂三角形、旁心、反补及 Kiepert 构造三角形 | 中文“外接塞瓦”按 B3-CAL-01；派生关系必须有源定义 |
| T05 共轭与变换 | 等角共轭、等截共轭、反射、位似及在冻结段落中必需的重心乘积／商 | 顶点、边线、外接圆和无穷远处的例外必须分案；不建立所有 ETC 变换目录 |
| T06 曲线与包络 | 已在 T02 登记的圆；Steiner 外接／内切椭圆、Kiepert 双曲线，以及 §9.1–§9.3 所需的一般外接圆锥曲线接口 | 不纳入任意三次曲线、全部特殊圆锥曲线或包络分类；Feuerbach 双曲线不是当前种子 |
| T07 构造与作图 | 尺规构造、反演、轨迹、存在性／唯一性接口 | 只处理种子对象所需构造，不建立一般可作图性理论 |
| T08 数据库与机器辅助 | B3-S02 中 X(1)—X(18) 与已建主卡的对应记录、精确符号证书、有限验算和数值实验记录 | 数据库记录附属于对象或问题卡，不另造重复几何对象；不抓取 ETC 全库 |

### 3. 排除规则

以下候选即使出现在冻结来源中，也不自动进入当前 L1 候选语料：

1. 练习、习题答案、孤例和纯粹数值算例，除非它同时是种子对象的必要定义依赖；
2. ETC 条目的“lies on lines”、共轭、交叉点、调和点等长关系表中的新对象；
3. X(19) 及其后条目、ETC 其他分页、中心线全表、未核读专著中的额外对象；
4. 只为增加覆盖面而加入的现代推广、任意参数族、任意次数曲线和一般代数几何对象；
5. 没有精确构造定义、只有人名或数据库编号支撑的候选；
6. 将计算机发现、数据库收录、数值接近和人工证明混为一谈的候选；
7. 把 C1 的一般欧氏几何、C2 的一般实闭域理论或其他分支正文重新包装为 B3 对象。

排除不等于断言对象无价值，只表示它不在当前冻结范围。未来扩展必须发布新版本、说明新增来源和覆盖影响，并另获施工授权；不得在同一轮静默追加。

### 4. 编号与卡片模板

#### 4.1 编号规则

| 类型 | 格式 | 分配与停用规则 |
|---|---|---|
| 对象卡 | `Txx-Oyy` | `xx` 为 01—08 的主板块；`yy` 从 01 起在板块内递增；不复用、不因别名或跨板块关系另编号 |
| 定理卡 | `B3-THM-xx` | 从 01 起全局递增；编号不表示证明先后或重要性 |
| 方法卡 | `B3-M-xx` | 从 01 起全局递增；方法失败记录挂在同卡，不另造同义卡 |
| 问题卡 | `B3-Q-xx` | 从 01 起全局递增；状态更新保留原编号并追加核查日期 |
| 来源 | `B3-Sxx` | 只指 §1 已冻结来源；新增来源必须升级语料版本 |
| 校准项 | `B3-CAL-xx` | 追加分配，不修改历史结论；每项有明确适用范围 |
| 退化测试 | `B3-DM-xx` | 与 §7 矩阵一致；测试通过不等于一般证明 |

编号一旦在正式卡或验证记录中使用即永久保留。撤销卡片使用 `RETIRED` 并保留原因、替代卡和日期，不把编号转给另一对象。两位编号用尽前必须停止并修订编号规范，禁止静默改为三位造成排序歧义。

#### 4.2 通用字段模板

所有正式卡使用下列字段；无内容时写 `NONE_RECORDED` 或 `PENDING` 并说明原因，不删除字段。字段键保持英文，字段值必须中文在前、英文完整同步。

```yaml
id: UNASSIGNED
kind: OBJECT | THEOREM | METHOD | PROBLEM
status: DRAFT
title_zh: PENDING
title_en: PENDING
aliases: []
sector: T01 | T02 | T03 | T04 | T05 | T06 | T07 | T08
definition: PENDING
domain: PENDING
degeneracy: PENDING
sources: []
evidence: []
dependencies: []
dedup_key: PENDING
verification: []
non_entailments: []
revision: PENDING
```

#### 4.3 类型专用字段

| 卡片 | 除通用字段外的必填内容 | 最低验收要求 |
|---|---|---|
| 对象卡 | 对象类型、构造步骤、坐标表示、参数和分支、相关对象、主／别名裁决 | 定义在无坐标时也能理解；坐标不是唯一定义；特殊重合不抹掉构造差异 |
| 定理卡 | 双语精确陈述、假设、结论、完整证明、证明依赖、特殊与退化分案、版本页码、习题及解答、不可推出项 | 每个证明步骤可回指；外部定理与项目证明分账；不允许只给“显然”跨越关键引理 |
| 方法卡 | 方法陈述、适用模型、经典例题、工具层级、算法或推理步骤、失效条件、精确证书或外部来源 | 至少一个例题和一个实质失效案例；例题不能反向偷渡未证定理 |
| 问题卡 | 精确命题、参数范围、当前状态与核查日期、原始来源、已试路径、失败原因、已知部分结果、不可推出项 | `OPEN_AS_OF YYYY-MM-DD` 必须配检索范围；无来源的“著名开放问题”不得入卡 |

定理卡的习题必须服务当前定理，R1 不生成凑数习题。问题卡的“已试路径”只记录真实做过的推导、计算或检索，不把设想写成失败实验。

### 5. 去重、别名与同名异义

#### 5.1 去重键

对象卡的去重键按以下有序元组建立：

\[
(\text{对象类型},\ \text{构造性定义},\ \text{参照角色},\ \text{参数与分支},\ \text{定义域}).
\]

名称、ETC 编号和坐标公式是索引，不是去重键的全部。坐标公式可以在不同构造下偶然相同；特殊三角形中的重合更不是一般对象相同的证据。

#### 5.2 合并与拆分

1. **可合并别名**：不同名称指向同一构造、同一参照角色、同一参数分支和同一定义域；保留全部异名及来源。
2. **待证等价**：两个构造不同但猜想或已知表示同一对象时，先保留构造差异；只有一般等价证明或精确外部定理进入证据链后，才可指定主卡，并保留另一构造为定义等价记录。
3. **必须拆分**：同名但对象类型、参照角色、方向、参数端点或分支不同；不得以“通常指”为由覆盖其他合法含义。
4. **特殊重合**：等边三角形中多个经典心重合，仍保留各自构造卡，并添加 `COINCIDES_UNDER` 条件关系。
5. **跨板块**：按主要构造指定唯一主板块，其他板块用交叉引用，不复制主卡。
6. **动态条目**：ETC 编号作为带来源日期的外部标识附在主卡；编号变化或异名不自动改变项目内部编号。

R7 必须输出 `NEW`、`ALIAS_OF`、`SPLIT_FROM`、`OUT_OF_SCOPE` 或 `PENDING_EQUIVALENCE` 五种裁决之一。`PENDING_EQUIVALENCE` 不算完成去重，也不能被 R9 忽略。

### 6. 引用、证据与修订接口

每条精确引用至少包含：来源 ID、作者与题名、版本或访问日期、章节／条目、印刷页或网页段落、支持的子陈述、核读等级和证据状态。PDF 另记 PDF 页序；网页另记访问日期。搜索摘要只能帮助定位，不能伪装成直接正文核读。

卡片修订采用追加记录：原陈述、修改原因、影响卡片、重新运行的测试和新证据状态。降级证据或限缩定义域是合法修订；为保持表面结论而删除反例不是。任何 `PROVED_HERE` 卡若被发现证明缺口，应立即降为 `DRAFT` 或相应外部状态，并登记依赖它的卡片。

### 7. 坐标与退化测试矩阵

#### 7.1 测试口径

下列测试是 `FINITE_COMPUTED local` 的精确实例，不是一般定理证明。每条测试同时检查输入合法性和预期拒绝行为；“程序没有报错”不是通过标准。一般坐标定义的证明、共线行列式与无穷远对象的完整相容性仍属 R2。

| 测试 ID | 精确输入 | 检查内容 | 预期结果／通过条件 |
|---|---|---|---|
| B3-DM-01 | \(A=(0,0),B=(4,0),C=(1,3)\)，\(P=1:2:3\) | 仿射规范化与独立 Cartesian 反解 | \(P=(A+2B+3C)/6\)，两种实现给出的 Cartesian 点完全相同 |
| B3-DM-02 | 同一一般三角形，比较 \(1:2:3\) 与 \(-2:-4:-6\) | 非零齐次缩放 | 两点规范化结果相同；零缩放被拒绝 |
| B3-DM-03 | \(A=(0,2),B=(-1,0),C=(1,0)\)，内心 \(a:b:c\) | 非等边等腰、镜像对称和边长计算 | \(b=c=\sqrt5\)，内心位于镜像轴上，Cartesian 与重心计算一致 |
| B3-DM-04 | \(A=(0,\sqrt3),B=(-1,0),C=(1,0)\) | 等边三角形中的内心、重心、外心、垂心、九点中心 | 五个独立 Cartesian 构造得到同一点，且其重心坐标均为 \(1:1:1\)；只登记条件重合 |
| B3-DM-05 | \(A=(0,0),B=(4,0),C=(0,3)\) | 直角、Conway 零点、垂心和外心；三角函数表示的定义域 | \(S_A=0\)，垂心为 \(A=1:0:0\)，外心为 \(0:1:1\)；在 \(A=\pi/2\) 时不接受 \(\tan A\) 表示 |
| B3-DM-06 | 一般三角形中的 \(P=0:1:2\) | 边上点与仿射点 | \(P=(B+2C)/3\) 且位于直线 \(BC\)，第一坐标为零 |
| B3-DM-07 | \(Q=0:-1:1\) | 坐标和为零与无穷远方向 | 仿射规范化被明确拒绝；加权向量 \(C-B\) 非零，\(Q\) 满足无穷远线方程 |
| B3-DM-08 | 对 \(P=0:1:1\) 直接计算 \(1/x:1/y:1/z\) | 分母为零 | 明确拒绝，不输出无穷大坐标，不把它自动解释为某个合法共轭点 |
| B3-DM-09 | \(R(t)=(t-1):(t^2-1):(t-1)\)，在 \(t=1\) 代入 | 零三元组与约因子 | 原式产生 \(0:0:0\) 并被拒绝；约因子后的 \(1:(t+1):1\) 是另一表达式，不自动宣称几何连续延拓 |
| B3-DM-10 | \(0:1:1\)、\(0:1:2\)、\(0:2:1\)，以及 \(A,B,C\) | 共线行列式模板的有限正例与反例 | 第一组行列式为 \(0\)，第二组为 \(1\)；Cartesian 检查与第一组共线一致 |
| B3-DM-11 | \(A=1:0:0\)、\(B=0:1:0\)、\(Q=-1:1:0\) | 含无穷远方向的行列式校准 | 行列式为 \(0\)；只记录有限相容实例，不提前授予一般证明状态 |
| B3-DM-12 | ETC X(1) 三线 \(1:1:1\)，X(2) 三线 \(1/a:1/b:1/c\) | 来源坐标换算 | 分别得到重心 \(a:b:c\) 与 \(1:1:1\)，与所读 ETC 条目一致 |
| B3-DM-13 | \(u=-3\) | 平方根实分支 | \(\sqrt{u^2}=3=|u|\)，不接受 \(-3\) 作为距离 |

#### 7.2 后续卡片必跑分案

每张含坐标公式的对象卡或定理卡，至少从矩阵中选择一般、等腰、等边、直角、边上点、坐标和为零及分母为零的适用项；若某项不适用，必须写明结构性理由，不能简单写“忽略”。含参数、根式、三角函数或共轭的公式还须增加端点、分支和零三元组测试。

程序验算与证明审查分账。测试全部通过只说明这些精确实例符合冻结约定；任一预期拒绝未触发、任一独立 Cartesian 比较不一致或任一来源换算不一致，都构成 R1 验收失败。

### 8. R7／R9 接口与本轮停止线

R7 的候选登记必须能机械回溯到本文件的来源、种子表、依赖闭包和去重裁决。R9 至少复核：所有种子是否均有去向、依赖闭包是否终止、别名与同名异义是否分账、所有卡片是否执行退化分案、动态条目是否带日期、所有 `PENDING_EQUIVALENCE` 是否已解决或明确阻止授级。

本轮不创建正式卡、不写《公理与定义》、不撰写 R3—R8 核心正文、不启动 ETC 全库抓取、不申请任何闭合级别。正文层和验证层验收完成后停止，下轮是否进入 R2 由用户另行决定。

## English Version

### 0. Objects and Effect of the Freeze

This document freezes four things: finite sources and their permitted roles, object inclusion and exclusion rules, the four card and deduplication interfaces, and the coordinate-and-degeneracy test matrix. It executes the R1 task in the [*Construction Plan*](施工规划·Construction%20Plan.md) and is governed by [*Construction Calibration and Corrections*](施工校准与勘误·Construction%20Calibration%20and%20Corrections.md).

“A finite corpus has been frozen” means neither that all of it has been read nor that object registration is complete. R7 must actually execute these rules and record every inclusion, exclusion, merge, and split; only R9 may decide whether scoped L1 has been achieved. No total is presupposed for future cards.

### 1. Finite Source List

#### 1.1 Source Roles and the Closed Boundary

| Source | Usable scope frozen in this round | Role | Reading status and restriction on expansion |
|---|---|---|---|
| B3-S01 | Yiu, Version 13.0411: Chapters 1—8 (printed pages 1–108); §9.1–§9.3, §10.4, and §11.3.1–§11.3.3 | `GENERATIVE` | R1 has read only the passages itemized in the calibration ledger; every other passage requires direct reading before use and is not automatically promoted to `PASSAGES` |
| B3-S02 | ETC Part 1, `NOTATION AND COORDINATES`, and the name, definition, and coordinate passages of X(1)—X(18) | `GENERATIVE` + `DATABASE` | restricted to the page actually opened on 7 December 2026; long relation lists, later part pages, and X(19) onward are outside the current generative corpus |
| B3-S03 | Altshiller-Court, second edition of 1952 and its 2007 reprint | `CHECK_ONLY` | remains `META`; later reading may check objects and theorems already included, but the book title alone cannot add objects |
| B3-S04 | Johnson, *Modern Geometry* and identified reprints as registered in the existing bibliography | `CHECK_ONLY` | remains `META`; titles and reprint relations follow B3-CAL-04 |
| B3-S05 | Kimberling 1998, 1–295 | `CHECK_ONLY` | remains `META`; the page range is publication data, not a reading claim |
| B3-S06 | Honsberger 1995 | `CHECK_ONLY` | remains `META`; chapter leads on web pages do not replace direct reading |

`GENERATIVE` means that a source may supply candidates under the object rules below. `CHECK_ONLY` means that it may add proofs, aliases, or edition evidence for an object or proposition already included. `DATABASE` requires the separate state `DATABASE_ASSERTION`. There is no implicit seventh source. Gallatly, Mackay, *Forum Geometricorum*, the current ETC main page, X(19) and later entries, and all other papers and websites are `OUT_OF_SCOPE` unless future authorization produces a new corpus-freeze version.

#### 1.2 Coverage-Generation Algorithm

For each candidate, R7 performs the following steps in order:

1. check whether it belongs to the closed seed table in §2 or is an indispensable definitional dependency of such a seed in an identified B3-S01/B3-S02 passage;
2. assign one principal sector and a stable constructive definition, recording the reference triangle, orientation, parameters, and branches;
3. apply §5 to create a principal card, merge it as an alias, split a homonymous card, or mark it `OUT_OF_SCOPE`;
4. supply exact source locations and evidence states, and run the applicable special and degeneracy tests in §7;
5. recursively apply the same procedure to every indispensable definitional dependency until closure. Each added dependency must identify the seed card that triggered it; “related,” “analogous,” and “further generalization” do not authorize expansion.

The closed seed table and finite sources jointly bound the maximum scope. Definitional dependency is not a free addition channel: a new object used only for generalization, name-dropping, extended database relations, or a larger problem count is excluded.

### 2. Closed Seed Table

The table freezes an **upper bound on object families eligible for principal cards**; it does not claim that every item has already been written as a card. If an item has no auditable definition in the frozen sources, R7 must register the gap rather than reconstruct it from common knowledge. A circle, line, derived triangle, or transformation has one principal card even when it intersects several sectors.

| Sector | Eligible seed object families | Express boundary |
|---|---|---|
| T01 Synthetic foundations | directed division, harmonic division, similarity, homothety, Ceva/Menelaus configurations, circle power, radical axis | finite configurations directly tied to the triangle reference only; not a reconstruction of all Euclidean geometry |
| T02 Classical points, lines, and circles | incenter and three excenters, centroid, circumcenter, orthocenter, nine-point center, Spieker center, Gergonne point, Nagel point, Lemoine point, two Fermat points, two Napoleon points, Feuerbach point, and two Brocard points; circumcircle, incircle, three excircles, nine-point circle, Brocard circle; Euler line, Simson line, Brocard axis | coincidence in special triangles does not merge definitions; Mittenpunkt and similar objects enter only as definitional dependencies |
| T03 Coordinates and center functions | homogeneous/absolute barycentrics, homogeneous trilinears, Conway notation, center functions, cyclic and symmetric representations, sidelines, directions at infinity, line at infinity, tripole/tripolar | no arbitrary birational transformations or unspecified totality of center functions |
| T04 Derived triangles | medial, pedal, antipedal, cevian, circumcevian, tangential, orthic, excentral, anticomplementary, and Kiepert-construction triangles | Chinese “外接塞瓦” follows B3-CAL-01; every derivation requires a sourced definition |
| T05 Conjugacies and transformations | isogonal conjugacy, isotomic conjugacy, reflection, homothety, and barycentric product/quotient where required by frozen passages | exceptions at vertices, sidelines, the circumcircle, and infinity require case splits; no catalog of all ETC transformations |
| T06 Curves and envelopes | circles already registered in T02; Steiner circumellipse and inellipse, Kiepert hyperbola, and the general circumconic interface required by §9.1–§9.3 | no arbitrary cubics, complete special-conic catalog, or envelope classification; the Feuerbach hyperbola is not a current seed |
| T07 Constructions and loci | ruler-and-compass construction, inversion, loci, and existence/uniqueness interfaces | constructions required by seed objects only; no general theory of constructibility |
| T08 Databases and machine assistance | correspondences between X(1)—X(18) in B3-S02 and existing principal cards; exact symbolic certificates, finite computations, and numerical-experiment records | database records attach to object or problem cards rather than duplicating geometric objects; no whole-ETC crawl |

### 3. Exclusion Rules

The following candidates do not automatically enter the current L1 candidate corpus even when they occur in a frozen source:

1. exercises, solutions, isolated examples, and purely numerical computations, unless one is also an indispensable definitional dependency of a seed object;
2. new objects appearing only in an ETC entry's long relation lists, such as “lies on lines,” conjugacies, crosspoints, and harmonic relations;
3. X(19) and later entries, other ETC part pages, complete central-line tables, and additional objects in unread monographs;
4. modern generalizations, arbitrary parameter families, curves of arbitrary degree, and general algebro-geometric objects added merely to enlarge coverage;
5. candidates without an exact constructive definition and supported only by a personal name or database number;
6. candidates that conflate computer discovery, database inclusion, numerical proximity, and human proof;
7. material repackaging C1 general Euclidean geometry, C2 general real-closed-field theory, or another branch's treatise as B3 objects.

Exclusion does not say that an object lacks value; it says only that the object lies outside the present freeze. Future expansion requires a new version, an account of added sources and coverage effects, and separate construction authorization. Silent mid-round additions are forbidden.

### 4. Numbering and Card Schemas

#### 4.1 Numbering Rules

| Type | Format | Allocation and retirement rules |
|---|---|---|
| Object card | `Txx-Oyy` | `xx` is the principal sector 01—08; `yy` increases from 01 within that sector; no reuse and no new number for an alias or cross-sector relation |
| Theorem card | `B3-THM-xx` | increases globally from 01; the number indicates neither proof order nor importance |
| Method card | `B3-M-xx` | increases globally from 01; failure records remain on the same card rather than creating a synonymous card |
| Problem card | `B3-Q-xx` | increases globally from 01; status updates retain the number and append a checking date |
| Source | `B3-Sxx` | refers only to sources frozen in §1; a new source requires a new corpus version |
| Calibration item | `B3-CAL-xx` | allocated append-only without changing historical conclusions; each item states its scope |
| Degeneracy test | `B3-DM-xx` | matches the matrix in §7; passing a test is not a general proof |

Once an identifier has appeared in a formal card or verification record, it is permanently reserved. A retired card uses `RETIRED` and retains its reason, replacement card, and date; its identifier is not transferred to another object. Before two-digit identifiers are exhausted, work must stop and the numbering specification must be revised; a silent switch to three digits would create sorting ambiguity.

#### 4.2 Common Field Template

Every formal card uses the following fields. An empty field is marked `NONE_RECORDED` or `PENDING` with a reason rather than deleted. Field keys remain in English; every field value must be Chinese first with a complete English synchronization.

```yaml
id: UNASSIGNED
kind: OBJECT | THEOREM | METHOD | PROBLEM
status: DRAFT
title_zh: PENDING
title_en: PENDING
aliases: []
sector: T01 | T02 | T03 | T04 | T05 | T06 | T07 | T08
definition: PENDING
domain: PENDING
degeneracy: PENDING
sources: []
evidence: []
dependencies: []
dedup_key: PENDING
verification: []
non_entailments: []
revision: PENDING
```

#### 4.3 Type-Specific Fields

| Card | Required content beyond common fields | Minimum acceptance requirement |
|---|---|---|
| Object card | object type, construction steps, coordinate representation, parameters and branches, related objects, principal/alias decision | definition intelligible without coordinates; coordinates are not the sole definition; special coincidence does not erase distinct constructions |
| Theorem card | exact bilingual statement, hypotheses, conclusion, complete proof, proof dependencies, special and degenerate cases, edition and pages, exercises and solutions, non-entailments | every proof step has a back-reference; external theorems and project proofs are separately recorded; “obvious” cannot replace a key lemma |
| Method card | method statement, applicable models, classical example, tool level, algorithmic or reasoning steps, failure conditions, exact certificate or external source | at least one example and one substantive failure case; an example cannot smuggle in an unproved theorem |
| Problem card | exact proposition, parameter range, current status and checking date, primary source, attempted routes, causes of failure, known partial results, non-entailments | every `OPEN_AS_OF YYYY-MM-DD` states its search scope; an unsourced “famous open problem” cannot enter a card |

Theorem-card exercises must serve the theorem at hand; R1 creates no exercises merely to fill a quota. “Attempted routes” on a problem card record only derivations, computations, or searches actually performed, not imagined experiments.

### 5. Deduplication, Aliases, and Homonyms

#### 5.1 Deduplication Key

An object card's deduplication key is the ordered tuple

\[
(\text{对象类型},\ \text{构造性定义},\ \text{参照角色},\ \text{参数与分支},\ \text{定义域}).
\]

Names, ETC identifiers, and coordinate formulas are indices, not the whole deduplication key. Different constructions can happen to have the same coordinate formula, and coincidence in a special triangle is not evidence that the general objects are identical.

#### 5.2 Merging and Splitting

1. **Mergeable aliases**: different names denote the same construction, reference role, parameter branch, and domain; retain every alias and source.
2. **Equivalence awaiting proof**: if two constructions differ but are conjectured or externally known to represent the same object, first preserve the distinction. A principal card may be designated only after a general equivalence proof or exact external theorem enters the evidence chain; the other construction remains as a definition-equivalence record.
3. **Mandatory split**: identical names with different object types, reference roles, orientations, parameter endpoints, or branches must be split. “Usually means” cannot erase another legitimate meaning.
4. **Special coincidence**: when several classical centers coincide in an equilateral triangle, their constructive cards remain separate and acquire a `COINCIDES_UNDER` conditional relation.
5. **Cross-sector objects**: the principal construction determines one principal sector; other sectors use cross-references rather than duplicate principal cards.
6. **Dynamic entries**: an ETC identifier is an externally dated label attached to the principal card. Changes of identifier or alias do not automatically change the project's internal identifier.

R7 must issue exactly one of `NEW`, `ALIAS_OF`, `SPLIT_FROM`, `OUT_OF_SCOPE`, or `PENDING_EQUIVALENCE` for every candidate. `PENDING_EQUIVALENCE` is not completed deduplication and cannot be ignored by R9.

### 6. Citation, Evidence, and Revision Interfaces

Every exact citation contains at least: source ID, author and title, edition or access date, section or entry, printed page or web passage, supported substatement, checking level, and evidence state. A PDF also records PDF position; a web page also records access date. A search snippet may assist location but cannot be represented as direct body reading.

Card revisions are append-only records containing the original statement, reason for change, affected cards, tests rerun, and new evidence state. Downgrading evidence or narrowing a domain is a legitimate revision; deleting a counterexample to preserve a superficial conclusion is not. If a proof gap is found in a `PROVED_HERE` card, it must immediately be downgraded to `DRAFT` or the appropriate external state, and every dependent card must be registered.

### 7. Coordinate-and-Degeneracy Test Matrix

#### 7.1 Testing Criterion

The following tests are exact `FINITE_COMPUTED local` instances, not general theorem proofs. Every test checks both input validity and expected rejection behavior. “The program did not crash” is not a pass criterion. General coordinate definitions and full compatibility of the collinearity determinant with objects at infinity remain R2 tasks.

| Test ID | Exact input | Check | Expected result / pass condition |
|---|---|---|---|
| B3-DM-01 | \(A=(0,0),B=(4,0),C=(1,3)\), \(P=1:2:3\) | affine normalization and independent Cartesian inversion | \(P=(A+2B+3C)/6\), and both implementations return exactly the same Cartesian point |
| B3-DM-02 | the same general triangle, comparing \(1:2:3\) with \(-2:-4:-6\) | nonzero homogeneous scaling | both normalize to the same point; zero scaling is rejected |
| B3-DM-03 | \(A=(0,2),B=(-1,0),C=(1,0)\), incenter \(a:b:c\) | non-equilateral isosceles triangle, mirror symmetry, and side-length computation | \(b=c=\sqrt5\), the incenter lies on the mirror axis, and Cartesian and barycentric computations agree |
| B3-DM-04 | \(A=(0,\sqrt3),B=(-1,0),C=(1,0)\) | incenter, centroid, circumcenter, orthocenter, and nine-point center in an equilateral triangle | five independent Cartesian constructions return the same point, whose barycentrics are \(1:1:1\); only conditional coincidence is recorded |
| B3-DM-05 | \(A=(0,0),B=(4,0),C=(0,3)\) | right angle, Conway zero, orthocenter and circumcenter; domain of a trigonometric representation | \(S_A=0\), the orthocenter is \(A=1:0:0\), and the circumcenter is \(0:1:1\); the \(\tan A\) representation is rejected at \(A=\pi/2\) |
| B3-DM-06 | \(P=0:1:2\) in the general triangle | sideline point and affine point | \(P=(B+2C)/3\) lies on line \(BC\), and its first coordinate is zero |
| B3-DM-07 | \(Q=0:-1:1\) | zero coordinate sum and direction at infinity | affine normalization is expressly rejected; the weighted vector \(C-B\) is nonzero, and \(Q\) satisfies the line-at-infinity equation |
| B3-DM-08 | direct computation of \(1/x:1/y:1/z\) at \(P=0:1:1\) | zero denominator | expressly rejected; no infinite coordinate is emitted and no automatic interpretation as a valid conjugate is made |
| B3-DM-09 | \(R(t)=(t-1):(t^2-1):(t-1)\), substituted at \(t=1\) | zero triple and factor cancellation | the original expression produces \(0:0:0\) and is rejected; the cancelled expression \(1:(t+1):1\) is a different expression and does not automatically establish geometric continuous extension |
| B3-DM-10 | \(0:1:1\), \(0:1:2\), \(0:2:1\), and \(A,B,C\) | finite positive and negative examples for the collinearity determinant template | the first determinant is \(0\) and the second is \(1\); Cartesian checking agrees with collinearity of the first triple |
| B3-DM-11 | \(A=1:0:0\), \(B=0:1:0\), \(Q=-1:1:0\) | determinant calibration including a direction at infinity | determinant \(0\); only a finite compatibility instance is recorded, with no premature general-proof status |
| B3-DM-12 | ETC X(1) trilinears \(1:1:1\) and X(2) trilinears \(1/a:1/b:1/c\) | source coordinate conversion | the results are respectively barycentrics \(a:b:c\) and \(1:1:1\), matching the ETC entries read |
| B3-DM-13 | \(u=-3\) | real square-root branch | \(\sqrt{u^2}=3=|u|\), with \(-3\) rejected as a distance |

#### 7.2 Mandatory Cases for Later Cards

Every object or theorem card containing a coordinate formula must run the applicable general, isosceles, equilateral, right-triangle, sideline-point, zero-coordinate-sum, and zero-denominator cases from this matrix. If a case is inapplicable, a structural reason is required; “ignored” is insufficient. Formulas containing parameters, radicals, trigonometric functions, or conjugacies also require endpoint, branch, and zero-triple tests.

Program computation and proof review are separately recorded. Passing every test says only that the exact instances agree with the frozen conventions. Any missing expected rejection, disagreement with an independent Cartesian comparison, or mismatch in a source conversion is an R1 acceptance failure.

### 8. R7/R9 Interfaces and the Present Stop Line

Every R7 candidate registration must be mechanically traceable to this document's sources, seed table, dependency closure, and deduplication decision. R9 checks at least: whether every seed has a disposition, whether dependency closure terminates, whether aliases and homonyms are separately recorded, whether every card has run its degeneracy cases, whether dynamic entries are dated, and whether every `PENDING_EQUIVALENCE` has been resolved or expressly blocks a rating.

This round creates no formal cards, writes no *Axioms and Definitions*, produces no R3—R8 core treatise text, starts no whole-ETC crawl, and applies for no closure rating. It stops after the treatise and verification layers pass acceptance; the user separately decides whether R2 follows.
