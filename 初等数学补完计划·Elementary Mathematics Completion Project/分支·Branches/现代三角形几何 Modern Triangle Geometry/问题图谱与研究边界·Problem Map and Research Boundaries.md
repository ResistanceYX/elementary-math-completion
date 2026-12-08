# B3 问题图谱与研究边界·Problem Map and Research Boundaries

> 版本：R8-v0.1；日期：2026-12-08。  
> 状态：**限定范围问题图谱已建立；只有一张带来源范围与日期的开放状态卡，两个未来 L3 候选规格不构成算法；不授予 L1／L2／L3／L4，R9 仍须复核。**  
> Version R8-v0.1; 8 December 2026. **A scoped problem map is established; only one card carries an open status with source scope and date, and two future L3 candidate specifications are not algorithms. No L1/L2/L3/L4 is awarded; R9 review remains mandatory.**

## 中文版

### 0. 本轮停止线与实际产出

本轮执行[《施工规划》](施工规划·Construction%20Plan.md) R8 与[《语料冻结与卡片规范》](语料冻结与卡片规范·Corpus%20Freeze%20and%20Card%20Schemas.md) §4.3：登记动态数据库条目、计算机发现、特殊曲线或中心函数的开放状态，并划出接轨区和局部形式片段边界。没有新增外部生成语料，没有使用网络检索制造“当前全局开放”结论，也没有把未核读论文、预印本或计算机主张登记为已解或未解。

实际形成 **19 条候选裁决、8 张正式问题卡、11 条非正式问题卡边界记录**。八张卡中，一张是限定来源与日期内的 `OPEN_AS_OF`，两张是项目内已解决的对账或协议，三张回指已经证明的限定曲线命题，两张只是未来 L3 候选规格。所有卡保留十七个公共字段，并增加 `problem` 对象记录核查范围、真实已试路径、失败原因与已知部分结果。

**`OPEN_AS_OF` 的语义被限制为“在明示来源和核查日期内未登记已解决证据”。本轮不制造伪完整开放问题清单，不固定 ETC 永久中心总数，不授予 L1／L2／L3／L4，不以 R8 完成代替 R9 全书复核。本地生成与验收不等于 GitHub 已同步。没有新增凭据、秘密文件、敏感数据操作或其他安全授权。**

### 1. 状态语义、来源与证据分账

R8 沿用 R1 的六个来源编号，没有第七个隐式来源。`B3-S01`、`B3-S02` 只回指已核读范围；`B3-S03—B3-S06` 仍为 `CHECK_ONLY／META`。R2—R7 是项目内定义、证明、方法和台账来源，而不是新的外部文献；R7 主对象台账见[《三角形谱系与对象卡》](三角形谱系与对象卡·Triangle%20Genealogy%20and%20Object%20Cards.md)。完整来源角色见[机器台账](验证·Verification/B3-R8问题与边界台账.json)。

| 状态 | 本轮允许的含义 | 明确不允许的推论 |
|---|---|---|
| OPEN_AS_OF YYYY-MM-DD | 仅在明示来源与核查日期内未登记解决证据 | 不是全局或永久未解 |
| RESOLVED_HERE | 项目内对账或协议已闭合 | 不推广到其他数据库或所有计算机发现 |
| PROVED_HERE | 限定命题已有项目证明并由 R8 重放 | 不扩大原命题的论域 |
| FUTURE_L3_CANDIDATE_SPEC | 只冻结未来输入、输出和覆盖要求 | 没有算法或可判定性定理 |
| DATABASE_ASSERTION | 外部数据库的带日期断言 | 不等于项目内人工证明 |

`OPEN_AS_OF` 必须同时携带 `checked_at` 与 `search_scope`。`PROVED_HERE` 只表示命题卡所写的限定句已有项目内证明，不能因卡片属于“问题图谱”就把它解释为未解问题。`RESOLVED_HERE` 与 `FUTURE_L3_CANDIDATE_SPEC` 是项目管理状态，不冒充新的数学证据等级。数值实验、精确有限计算、符号证书、数据库断言和项目内证明继续分账。

### 2. 候选裁决与非问题边界

候选先从 R1 明示边界、R7 未决项和测绘提示中登记，再判定能否形成具有精确命题、参数范围、真实已试路径和来源的正式卡。裁决总数由机器台账独立重算，不为凑数删除或增加条目。

| 裁决 | 数量 |
|---|---|
| 新建正式问题卡 | 8 |
| 范围排除 | 8 |
| 不能形成良态问题 | 1 |
| 仅接轨 | 1 |
| 不登记状态 | 1 |
| 总计 | 19 |

十一项非 `NEW_PROBLEM` 记录如下。`NOT_A_PROBLEM` 并不是断言某领域没有研究价值，而是说当前没有稳定论域和完成判据；`NOT_REGISTERED` 则表示未核读材料根本不获得开放或解决状态。

| ID | 边界条目 | 裁决 | 依据 |
|---|---|---|---|
| B3-R8-C009 | X(19) 起及其他 ETC 分页 | OUT_OF_SCOPE | R1 §1.1, §3.3; no frozen generating corpus |
| B3-R8-C010 | ETC 长关系表 | OUT_OF_SCOPE | R1 §3.2; relation text is not an object-generation license |
| B3-R8-C011 | 永久中心总数或所有中心的完备分类 | NOT_A_PROBLEM | No stable universe, admissible definition or completion criterion is frozen |
| B3-R8-C012 | poristic 家族 | OUT_OF_SCOPE | Survey research lead only; no R8 generating source or exact frozen statement |
| B3-R8-C013 | Feuerbach 双曲线 | OUT_OF_SCOPE | R1 §2 T06 express boundary |
| B3-R8-C014 | 任意三次及更高次曲线 | OUT_OF_SCOPE | R1 §2 T06 and §3.4 |
| B3-R8-C015 | 全部特殊圆锥曲线与包络分类 | OUT_OF_SCOPE | R1 §2 T06 express boundary |
| B3-R8-C016 | 任意中心函数与双有理变换全集 | OUT_OF_SCOPE | R1 §2 T03/T05 express boundary |
| B3-R8-C017 | 一般可作图性理论 | OUT_OF_SCOPE | R1 §2 T07; only constructions required by frozen seeds |
| B3-R8-C018 | 通用实闭域量词消去 | JUNCTION_ONLY | C2 junction only; R8 specifies local fragments but supplies no general algorithm |
| B3-R8-C019 | 未核读现代论文、预印本和计算机主张 | NOT_REGISTERED | No direct reading and no new corpus authorization; no open/resolved status is assigned |

### 3. 问题图谱与可回指依赖

问题图谱不是按“著名程度”排列的名单，而是命题、来源、证据、对象接口和阻止项之间的有限图。二十八条直接依赖均回指 R1—R7 已有对象、定理、方法、校准、来源或候选；没有 `B3-Q` 到 `B3-Q` 的循环依赖，也没有借问题卡生成新对象。

| 问题卡 | 主题 | 状态 | 核查日期 | 直接回指 |
|---|---|---|---|---|
| B3-Q-01 | 反垂足经典命名等价来源缺口 | OPEN_AS_OF 2026-12-08 | 2026-12-08 | B3-R7-C119, T04-O03, T04-O06, B3-AX-08 |
| B3-Q-02 | ETC X(1)—X(18) 带日期快照与既有主卡调和 | RESOLVED_HERE + DATABASE_ASSERTION | 2026-12-08 | T08-O01, B3-S02 |
| B3-Q-03 | 计算机数值近零候选的精确裁决协议 | RESOLVED_HERE | 2026-12-08 | T08-O02, B3-M-08, T08-O04 |
| B3-Q-04 | Steiner 外接椭圆主定义域双向对应与边线拒绝 | PROVED_HERE | 2026-12-08 | T06-O01, T05-O02, T03-O10, B3-THM-14 |
| B3-Q-05 | Kiepert 代数零集与参数像的区分 | PROVED_HERE | 2026-12-08 | T06-O03, T04-O10, T07-O03, B3-THM-17 |
| B3-Q-06 | 一般外接圆锥曲线的有限接口与非分类边界 | PROVED_HERE | 2026-12-08 | T06-O04, T05-O01, T03-O03, B3-THM-13 |
| B3-Q-07 | 固定中心函数签名的未来 RCF／L3 候选规格 | FUTURE_L3_CANDIDATE_SPEC | 2026-12-08 | T03-O05, T03-O06, T03-O07 |
| B3-Q-08 | 固定有限半代数构造片段的未来 RCF／L3 候选规格 | FUTURE_L3_CANDIDATE_SPEC | 2026-12-08 | T07-O01, T07-O03, B3-M-07, T02-O06 |

Q01 直接承接 R7 的 `B3-R7-C119`，该来源缺口继续阻止限定范围 L1。Q02 只调和带日期的十八条 ETC 快照；Q03 只冻结数值到精确的裁决协议。Q04—Q06 的证明依赖仍落在 R2—R7 的对象和定理接口上，R8 的 `B3-DM-79—81` 是独立重放，不是用旧链接替代新执行。Q07—Q08 没有算法依赖，因为它们没有宣称算法存在。

### 4. 动态条目、计算机发现与特殊曲线

ETC 对账的封闭结论是十四条带日期别名加四条范围排除，恰好覆盖 X(1)—X(18)；“恰好”只适用于这次冻结快照。任何后续条目、长关系表或网页变化都需要新授权和新快照。数据库编号不能替代项目去重键，数据库收录也不能替代证明。

数值代表例使用 `(1+e)²-(1+2e)=e²`。双精度近零结果只产生 `NUMERIC_EXPERIMENT` 候选；代表例卡面另存原始表达式、`mant_dig=53` 的 Python float 环境、绝对容差 `1e-12`、观测残差 `-2.220446049250313e-16` 和精确残差 `1/10000000000000000`。精确有理算术与符号展开另行给出 `e²`，在 `e≠0` 时非零。这个例子同时说明两种相反风险：把近零误判为恒等，以及把浮点显示的符号或零值当作精确符号。

特殊曲线的三个条目各有严格论域。Steiner 卡证明主域 `xyz≠0` 上等截共轭与无穷远线的双向对应，同时处理顶点零输出；Kiepert 卡先在独立一般点上分解等腰零集，再检查参数像，避免平凡化为 `0=0`；一般外接圆锥曲线卡只给出非零系数三元组的等角直线接口。三者均不生成“全部特殊圆锥曲线与包络”的分类。

### 5. 接轨区与局部形式片段边界

RCF 在本轮只是接轨标签。一个可交付的 L3 判定成果至少需要：明确语法和模型类、精确输入签名、合法定义域与拒绝条件、算法步骤、终止与可靠性证明，以及覆盖全部合法输入的证明；若声称完备判定，还须证明完备性。仅有“实闭域可判定”的背景知识，或仅有几个符号实例，不满足这些条件。

| 规格 | 模型类与输入 | 未来算法责任 | 覆盖闸门 |
|---|---|---|---|
| Q07 中心函数 | 显式 (D,f,h)，定义域对循环、b/c 交换和正缩放稳定；分母与分支明示 | 精确解析、定义域拒绝、判定或反例生成，证明终止与可靠性 | 覆盖该签名全部合法 (D,f,h)，有限例不算覆盖 |
| Q08 半代数构造 | 固定有限构造程序 P 与有理系数量词自由公式 Φ | 声明验证器或判定器；判定器另需完备性 | 覆盖固定语法内全部合法输入和退化分支 |

Q07 的有限正例 `f=a²` 与反例 `f=a+b` 只校准签名。Q08 的有理坐标外心例只校准半代数公式与构造验证。两者都不是通用量词消去，不默认连续性，不调用外部求解器，也不把 C2 的一般理论重包装为 B3 新定理。

### 6. 正式问题卡

以下 YAML 与机器台账逐字对应。每卡的 `definition` 是精确限定命题，`domain` 是参数范围，`status` 与 `problem.checked_at` 给出当前状态和日期，`sources` 给出原始回指；`attempted_paths` 只记录真实做过的推导、计算或台账检索。`failure_reasons` 既记录来源缺口，也记录已实际暴露的错误推理为何不能成立，不把未来设想写成失败实验。

#### B3-Q-01｜反垂足经典命名等价来源缺口

```yaml
id: B3-Q-01
kind: PROBLEM
status: OPEN_AS_OF 2026-12-08
title_zh: 反垂足经典命名等价来源缺口
title_en: Classical antipedal naming-equivalence source gap
aliases:
- 经典反垂足三角形命名问题
- classical antipedal-triangle naming issue
sector: T04
definition: '精确命题：在 R1 冻结语料与 R2—R7 项目记录中，是否存在可审计的经典“antipedal triangle”一般定义，并证明它与 T04-O03 的项目暂用构造在不退化的共同定义域上等价；若存在，须给出逐条件对应，若不存在，只能保留来源缺口。／Exact
  proposition: determine whether the R1 frozen corpus and R2—R7 project records contain an auditable general
  classical definition of “antipedal triangle” and a proof that it agrees with the provisional T04-O03
  construction on their common nondegenerate domain; any affirmative answer must give a condition-by-condition
  correspondence, while absence of such evidence leaves a source gap.'
domain: 参照非退化三角形 ABC；有限非顶点 P；T04-O03 分别过 A,B,C 作垂直于 PA,PB,PC 的直线并取两两交点。经典名称的外部一般定义只能来自明示来源，不由常识补写。／Nondegenerate
  reference triangle ABC and finite nonvertex P; T04-O03 draws through A,B,C the lines perpendicular to
  PA,PB,PC and intersects them pairwise. An external general definition of the classical name must come
  from an identified source, not from common-knowledge completion.
degeneracy: P 为顶点、无穷远或使构造退化的情形须另案；P=O 的项目内特例不裁决一般命名等价。／Vertices, infinite P and degenerate construction
  branches require separate cases; the project-internal P=O special case does not decide general naming
  equivalence.
sources:
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, v0.1@2026-12-07 §1—§8
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-08 naming gap
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-12
- PROJECT 三角形谱系与对象卡·Triangle Genealogy and Object Cards, R7-v0.1@2026-12-07 and B3-R7 candidate ledger
  B3-R7-C119
evidence:
- 冻结语料内来源缺口／SOURCE_GAP within the frozen corpus
- 带日期限定开放状态／OPEN_AS_OF with explicit search scope
- P=O 有限精确重放／FINITE_COMPUTED local for P=O
dependencies:
- B3-R7-C119
- T04-O03
- T04-O06
- B3-AX-08
dedup_key: (problem; Classical antipedal naming-equivalence source gap; fixed R8 scope; checked 2026-12-08)
verification:
- B3-DM-76
- B3-DM-84
- B3-DM-85
non_entailments: 不把项目记录当作外部数学完备性；有限计算不推出全称命题；本轮不授予 L1／L2／L3／L4／project records are not external mathematical
  completeness; finite computation does not imply a universal proposition; no L1/L2/L3/L4 is awarded；不得把“未在冻结来源核证”改写为“全世界尚未解决”／absence
  of verification in frozen sources must not be rewritten as global mathematical openness
revision: R8-v0.1@2026-12-08；NEW_PROBLEM，状态更新须追加日期／NEW_PROBLEM; status updates append a checking date
problem:
  checked_at: '2026-12-08'
  search_scope: '检索范围：R1 已登记的 B3-S01 已核读段落及其核读记录、B3-S02 限定段落快照、R2—R7 项目定义／候选／证书记录；核查日期 2026-12-08。本轮通过冻结记录回查，未重新打开外部
    PDF 或网页，未检索未冻结论文、网页或 ETC 后续分页。／Search scope: R1-registered read B3-S01 passages and their reading
    records, the restricted B3-S02 snapshot, and R2—R7 project definition/candidate/certificate records,
    checked 2026-12-08. This round rechecked frozen records without reopening an external PDF or web page;
    unfrozen papers, web pages and later ETC pages were not searched.'
  attempted_paths:
  - 回查 R2 B3-AX-08 的命名缺口与 T04-O03 构造步骤／rechecked the R2 B3-AX-08 naming gap and T04-O03 construction steps
  - 回查 R7 B3-R7-C119 的来源、裁决与阻止授级标记／rechecked the sources, decision and scoped-L1 blocker in R7 B3-R7-C119
  - 重放 P=O 时项目暂用反垂足构造与切线构造的精确有限比较／replayed an exact finite comparison of the provisional antipedal and
    tangential constructions at P=O
  failure_reasons:
  - 冻结段落没有提供足以完成经典外部命名去重的一般定义与等价证明／the frozen passages do not supply both a general external classical
    definition and an equivalence proof sufficient for naming deduplication
  - P=O 特例只覆盖一个参数值，不能证明任意合法 P 的外部命名等价／the P=O special case covers one parameter value and cannot prove
    external naming equivalence for arbitrary admissible P
  known_partial_results:
  - T04-O03 的项目内构造、定义域和退化分案已登记／the project-internal construction, domain and degeneracy cases of T04-O03
    are registered
  - R7 REL-003 登记 P=O 的项目内参数等价；这不消除外部命名缺口／R7 REL-003 registers the project-internal parameter equivalence
    at P=O; this does not remove the external naming gap
  rating_interface: B3-R7-C119 继续阻止限定范围 L1；R9 必须解决或拒绝授级／B3-R7-C119 continues to block scoped L1; R9 must
    resolve it or refuse the rating
```

#### B3-Q-02｜ETC X(1)—X(18) 带日期快照与既有主卡调和

```yaml
id: B3-Q-02
kind: PROBLEM
status: RESOLVED_HERE + DATABASE_ASSERTION
title_zh: ETC X(1)—X(18) 带日期快照与既有主卡调和
title_en: Dated ETC X(1)—X(18) snapshot reconciled with existing principal cards
aliases:
- ETC 前十八条对账
- ETC first-eighteen reconciliation
sector: T08
definition: '精确命题：对 2026-12-07 冻结的 ETC Part 1 中 X(1)—X(18)，只依据名称、定义和坐标段，判定每条是既有主卡的带日期外部别名还是 R1 范围排除；结论须完整覆盖十八条且不创建重复对象。／Exact
  proposition: for X(1)—X(18) in the ETC Part 1 snapshot frozen on 2026-12-07, using only name, definition
  and coordinate passages, classify every entry either as a dated external alias of an existing principal
  card or as excluded by the R1 scope; all eighteen entries must be covered without creating duplicate
  objects.'
domain: 仅 X(1)—X(18) 的指定段与 R7 已建主卡；ETC 编号是外部标签。X(19) 起、长关系表、其他分页和 glossary 不在命题内。／Only the identified
  passages for X(1)—X(18) and the existing R7 principal cards; ETC numbers are external labels. Entries
  from X(19), long relation tables, other pages and the glossary are outside the proposition.
degeneracy: 条目内容变化或访问日期变化必须产生新快照；X(9)、X(12)、X(15)、X(16) 的排除不是“不存在”或“不重要”。／Changed entry content or access
  date requires a new snapshot; exclusion of X(9), X(12), X(15) and X(16) means neither nonexistence nor
  unimportance.
sources:
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07; NOTATION AND COORDINATES and X(1)—X(18) name/definition/coordinate
  passages only
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, v0.1@2026-12-07 §1—§8 §2 T08, §3, §5.6
- PROJECT 三角形谱系与对象卡·Triangle Genealogy and Object Cards, R7-v0.1@2026-12-07 and B3-R7 candidate ledger
  candidates C086—C099 and C103—C106
evidence:
- 数据库断言／DATABASE_ASSERTION
- 项目内对账已解决／RESOLVED_HERE reconciliation
- R8 独立重算／FINITE_COMPUTED local R8 recomputation
dependencies:
- T08-O01
- B3-S02
dedup_key: (problem; Dated ETC X(1)—X(18) snapshot reconciled with existing principal cards; fixed R8
  scope; checked 2026-12-08)
verification:
- B3-DM-77
- B3-DM-84
- B3-DM-85
non_entailments: 不固定 ETC 永久中心总数；不推出 X(19) 起的性质；数据库收录不等于人工一般证明／no permanent ETC center total is fixed;
  nothing follows about X(19) onward; database inclusion is not a human general proof
revision: R8-v0.1@2026-12-08；NEW_PROBLEM，状态更新须追加日期／NEW_PROBLEM; status updates append a checking date
problem:
  checked_at: '2026-12-08'
  search_scope: '核查范围：2026-12-07 的 B3-S02 冻结快照与 R7 候选、别名、主卡台账；2026-12-08 仅做项目内重算，未刷新网页。／Scope checked:
    the B3-S02 frozen snapshot dated 2026-12-07 and the R7 candidate, alias and principal-card ledgers;
    only project-internal recomputation was performed on 2026-12-08, without refreshing the web page.'
  attempted_paths:
  - 从 R7 台账筛选 kind=DATED_ETC_ALIAS 的记录并重算十四条映射／filtered R7 records with kind=DATED_ETC_ALIAS and recomputed
    fourteen mappings
  - 按候选编号重算 X(9)、X(12)、X(15)、X(16) 四条范围排除／recomputed the four scope exclusions for X(9), X(12), X(15)
    and X(16) from candidate identifiers
  - 检查 X(1)—X(18) 的编号并集无遗漏且无重复／checked that the union of X(1)—X(18) labels has neither omission nor duplication
  failure_reasons:
  - 把十八条全部强制并卡会与四条明示范围排除冲突／forcing all eighteen entries into principal cards conflicts with the four explicit
    scope exclusions
  - 把 ETC 编号当项目内部主键会绕过 R7 去重键／using ETC numbers as project-internal primary keys would bypass the R7 deduplication
    key
  known_partial_results:
  - 十四条带日期别名映射与四条排除覆盖冻结的十八条，项目内对账闭合／fourteen dated alias mappings and four exclusions cover the frozen
    eighteen entries, closing the project-internal reconciliation
  - X(19) 起继续保持 OUT_OF_SCOPE／entries from X(19) onward remain OUT_OF_SCOPE
```

#### B3-Q-03｜计算机数值近零候选的精确裁决协议

```yaml
id: B3-Q-03
kind: PROBLEM
status: RESOLVED_HERE
title_zh: 计算机数值近零候选的精确裁决协议
title_en: Exact adjudication protocol for numerically near-zero computer candidates
aliases:
- 数值近零不等于精确零
- numerical near-zero is not exact zero
sector: T08
definition: '精确命题：给定一个浮点残差小于预设数值容差的候选等式，不得直接登记精确恒等；只有另给精确符号化简、精确算术证书或可审计的一般证明，才可升级为精确命题。代表例须区分浮点残差与 (1+e)²-(1+2e)=e²
  的精确残差。／Exact proposition: when a floating-point residual is below a prescribed numerical tolerance,
  the candidate identity must not be registered as exact; an upgrade requires separate exact symbolic
  simplification, exact-arithmetic certification or an auditable general proof. The representative example
  must distinguish the floating residual from the exact residual (1+e)²-(1+2e)=e².'
domain: 候选须保存原表达式、输入精度、容差和运算环境；代表例取 e≠0。数值实验可产生候选或反例线索，不自动产生恒等式。／The original expression, input precision,
  tolerance and arithmetic environment must be retained; the representative example uses e≠0. Numerical
  experiments may generate candidates or counterexample leads, not automatic identities.
degeneracy: 舍入、相消和浮点上溢／下溢可使残差零、近零或符号反常；e=0 的精确零不能推广到 e≠0。／Rounding, cancellation and floating overflow/underflow
  can make residuals zero, near-zero or sign-anomalous; exact zero at e=0 does not generalize to e≠0.
sources:
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, v0.1@2026-12-07 §1—§8 §3 exclusion 6 and §6
- PROJECT 方法目录·Method Catalog, R6-v0.1@2026-12-07 B3-M-07/B3-M-08 evidence separation
- PROJECT 验证·Verification/B3-R7谱系与退化证书·Genealogy and Degeneracy Certificates.py, B3-DM-61—74 B3-DM-74
evidence:
- 项目内协议已解决／RESOLVED_HERE protocol
- 数值实验／NUMERIC_EXPERIMENT
- 精确符号证书／SYMBOLIC_CERTIFICATE
dependencies:
- T08-O02
- B3-M-08
- T08-O04
dedup_key: (problem; Exact adjudication protocol for numerically near-zero computer candidates; fixed
  R8 scope; checked 2026-12-08)
verification:
- B3-DM-78
- B3-DM-84
- B3-DM-85
non_entailments: 不把数值近零、符号程序输出或有限示例单独升级为人工一般证明；本协议不裁决所有计算机发现／numerical near-zero, symbolic-program output
  or finite examples alone are not promoted to a human general proof; this protocol does not adjudicate
  every computer discovery
revision: R8-v0.1@2026-12-08；NEW_PROBLEM，状态更新须追加日期／NEW_PROBLEM; status updates append a checking date
problem:
  checked_at: '2026-12-08'
  search_scope: '核查范围：R1 证据分账规则、R6 方法失效记录与 R7 B3-DM-74；代表例于 2026-12-08 在 R8 独立重放。／Scope checked: R1 evidence
    separation, R6 method-failure records and R7 B3-DM-74; the representative example was independently
    replayed in R8 on 2026-12-08.'
  attempted_paths:
  - 以双精度计算代表例的浮点残差并按明示容差判定为近零候选／computed the representative floating residual in double precision and
    classified it as near-zero under the declared tolerance
  - 用精确有理数与符号展开分别计算同一表达式／evaluated the same expression with exact rational arithmetic and symbolic expansion
  - 比较两种残差并拒绝把浮点判据写成精确零／compared the two residuals and refused to record the floating test as exact zero
  failure_reasons:
  - 浮点近零判据无法区分舍入误差与未化简的非零精确残差／a floating near-zero test cannot distinguish rounding error from an unsimplified
    nonzero exact residual
  - 只打印符号程序“零”而不保存表达式与定义域也不足以完成证据链／printing symbolic-program “zero” without retaining the expression and
    domain is also insufficient for the evidence chain
  known_partial_results:
  - 代表例精确残差为 e²，在 e≠0 时非零／the representative exact residual is e², nonzero for e≠0
  - NUMERIC_EXPERIMENT、SYMBOLIC_CERTIFICATE 与 PROVED_HERE 继续分账／NUMERIC_EXPERIMENT, SYMBOLIC_CERTIFICATE
    and PROVED_HERE remain separate
  numeric_record:
    expression: (1+e)^2-(1+2e)，原始表达式保存后再分别计算／the original expression is retained before separate evaluations
    input_e: 精确 e=1/100000000；浮点输入写字面量 1e-8／exact e=1/100000000; floating input written as the literal
      1e-8
    precision: Python float，sys.float_info.mant_dig=53；精确分账使用 Rational 与符号表达式／Python float with sys.float_info.mant_dig=53;
      exact separation uses Rational and symbolic expressions
    tolerance: 绝对浮点容差 1e-12，仅用于 NUMERICALLY_NEAR_ZERO_CANDIDATE／absolute floating tolerance 1e-12, used
      only for NUMERICALLY_NEAR_ZERO_CANDIDATE
    environment: 本地 CPython 3.12／Linux；无数值外部求解器、无网络调用／local CPython 3.12/Linux; no external numerical
      solver and no network call
    observed_float_residual: '-2.220446049250313e-16'
    exact_residual: 1/10000000000000000
    classification: 浮点近零候选；精确非零／NUMERICALLY_NEAR_ZERO_CANDIDATE; EXACT_NONZERO
```

#### B3-Q-04｜Steiner 外接椭圆主定义域双向对应与边线拒绝

```yaml
id: B3-Q-04
kind: PROBLEM
status: PROVED_HERE
title_zh: Steiner 外接椭圆主定义域双向对应与边线拒绝
title_en: Steiner circumellipse principal-domain two-way correspondence and sideline rejection
aliases:
- Steiner 外接椭圆与无穷远线
- Steiner circumellipse and the line at infinity
sector: T06
definition: '精确命题：令 E_S 为 xy+yz+zx=0，主定义域 D 为 xyz≠0 的非零齐次代表元，T[x:y:z]=[yz:zx:xy]。在 D 上，X∈E_S 当且仅当 T(X)
  的坐标和为零，且 T 为对合；D 外顶点满足二次式但不属于该变换对应，边线上的普通点不得未经检验代入。／Exact proposition: let E_S be xy+yz+zx=0, let the
  principal domain D consist of nonzero homogeneous representatives with xyz≠0, and define T[x:y:z]=[yz:zx:xy].
  On D, X lies on E_S if and only if the coordinate sum of T(X) is zero, and T is an involution; vertices
  outside D satisfy the quadratic but do not belong to this transformation correspondence, and arbitrary
  sideline points must not be substituted without a domain test.'
domain: 射影重心代表元；主对应要求 xyz≠0。代数曲线本身另含顶点，须与主定义域分账。／Projective barycentric representatives; the principal
  correspondence requires xyz≠0. The algebraic curve additionally contains the vertices, which must be
  accounted separately from the principal domain.
degeneracy: xyz=0 时先检查零输出；顶点使 T 的输出为 0:0:0。把二次式恒等代入与主域双向对应混写会产生伪证明。／When xyz=0, zero output must be checked
  first; vertices make T output 0:0:0. Conflating algebraic substitution with the principal-domain two-way
  correspondence creates a spurious proof.
sources:
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, v0.1@2026-12-07 §1—§8 §2 T06
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-14
- PROJECT 三角形谱系与对象卡·Triangle Genealogy and Object Cards, R7-v0.1@2026-12-07 and B3-R7 candidate ledger
  T06-O01, T05-O02
- PROJECT 验证·Verification/B3-R7谱系与退化证书·Genealogy and Degeneracy Certificates.py, B3-DM-61—74 B3-DM-71
evidence:
- 项目内限定命题已证明／PROVED_HERE restricted statement
- 精确符号证书／SYMBOLIC_CERTIFICATE
- R8 独立重放／FINITE_COMPUTED local R8 replay
dependencies:
- T06-O01
- T05-O02
- T03-O10
- B3-THM-14
dedup_key: (problem; Steiner circumellipse principal-domain two-way correspondence and sideline rejection;
  fixed R8 scope; checked 2026-12-08)
verification:
- B3-DM-79
- B3-DM-84
- B3-DM-85
non_entailments: 不推出所有外接椭圆或所有特殊曲线的分类；不把曲线在顶点处的代数延伸当作原变换有定义／no classification of all circumellipses or
  special curves follows; algebraic extension at vertices is not treated as definedness of the original
  transformation
revision: R8-v0.1@2026-12-08；NEW_PROBLEM，状态更新须追加日期／NEW_PROBLEM; status updates append a checking date
problem:
  checked_at: '2026-12-08'
  search_scope: '核查范围：R1 T06 接口、R3—R5 等截共轭与曲线定理、R7 T06-O01 和 B3-DM-71；R8 于 2026-12-08 重放主域与边界分案。／Scope
    checked: the R1 T06 interface, R3—R5 isotomic-conjugacy and curve theorems, R7 T06-O01 and B3-DM-71;
    R8 replayed principal-domain and boundary cases on 2026-12-08.'
  attempted_paths:
  - 独立展开 E_S(T(X)) 并因式分解为 xyz(x+y+z)／independently expanded E_S(T(X)) and factored it as xyz(x+y+z)
  - 在 xyz≠0 上重放 T(T(X)) 与 X 的射影等价／replayed projective equivalence of T(T(X)) and X on xyz≠0
  - 代入三个顶点与普通边线点，分别检查二次式、变换输出和主域资格／substituted the three vertices and an arbitrary sideline point, checking
    the quadratic, transform output and principal-domain eligibility separately
  failure_reasons:
  - 省略 xyz≠0 会把顶点的零输出伪装成合法共轭点／omitting xyz≠0 would disguise zero output at a vertex as a legitimate conjugate
    point
  - 只验证正向代入不能单独证明双向对应；R8 另查对合与非零因子／forward substitution alone does not prove a two-way correspondence;
    R8 separately checks involution and nonzero factors
  known_partial_results:
  - 主定义域上的双向对应与对合恒等式成立／the two-way correspondence and involution identity hold on the principal domain
  - 顶点边界与普通边线反例均单独登记，不扩张为曲线分类／vertex boundary and ordinary-sideline counterexample are registered separately
    without expanding to curve classification
```

#### B3-Q-05｜Kiepert 代数零集与参数像的区分

```yaml
id: B3-Q-05
kind: PROBLEM
status: PROVED_HERE
title_zh: Kiepert 代数零集与参数像的区分
title_en: Distinction between the Kiepert algebraic zero set and parameter image
aliases:
- Kiepert 等腰分裂与等边零式
- Kiepert isosceles split and equilateral zero form
sector: T06
definition: '精确命题：对 H_K=(b²-c²)yz+(c²-a²)zx+(a²-b²)xy 与已登记的 Kiepert 参数代表 K(u,v)，分别判定一般参数代入、等腰 b=c 非等边时的零集分裂、参数像所在分支，以及等边时零式与合法参数像的关系。／Exact
  proposition: for H_K=(b²-c²)yz+(c²-a²)zx+(a²-b²)xy and the registered Kiepert parameter representative
  K(u,v), determine separately substitution for general parameters, the zero-set split for non-equilateral
  isosceles b=c, the branch containing the parameter image, and the relation between the identically zero
  form and admissible parameter image in the equilateral case.'
domain: 采用 R7 Conway 参数与合法非零 K(u,v)；等腰分案要求 b=c 且非等边，等边分案另行处理。零参数代表元不属于参数像。／Use the R7 Conway parameters
  and admissible nonzero K(u,v); the isosceles case requires b=c and non-equilateral, while the equilateral
  case is separate. Zero parameter representatives are excluded from the image.
degeneracy: 等腰零集含 x=0 与 y=z，参数像只在 y=z；等边时 H_K 恒等零但合法参数代表元仅为 G。把零式当成全平面轨迹是定义域错误。／The isosceles zero set
  contains x=0 and y=z, while the parameter image lies only on y=z; in the equilateral case H_K is identically
  zero but the admissible parameter representative is only G. Treating the zero form as the whole-plane
  locus is a domain error.
sources:
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, v0.1@2026-12-07 §1—§8 §2 T06 and §7
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-17
- PROJECT 三角形谱系与对象卡·Triangle Genealogy and Object Cards, R7-v0.1@2026-12-07 and B3-R7 candidate ledger
  T06-O03 and REL-009
- PROJECT 验证·Verification/B3-R7谱系与退化证书·Genealogy and Degeneracy Certificates.py, B3-DM-61—74 B3-DM-69,
  B3-DM-71
evidence:
- 项目内限定命题已证明／PROVED_HERE restricted statement
- 精确符号证书／SYMBOLIC_CERTIFICATE
- 独立一般点分解／independent generic-point factorization
dependencies:
- T06-O03
- T04-O10
- T07-O03
- B3-THM-17
dedup_key: (problem; Distinction between the Kiepert algebraic zero set and parameter image; fixed R8
  scope; checked 2026-12-08)
verification:
- B3-DM-80
- B3-DM-84
- B3-DM-85
non_entailments: 不把代数零集等同于参数像；不把等边零式称为全平面 Kiepert 轨迹；不推出任意三次曲线结论／the algebraic zero set is not identified
  with the parameter image; the equilateral zero form is not called a whole-plane Kiepert locus; no assertion
  about arbitrary cubics follows
revision: R8-v0.1@2026-12-08；NEW_PROBLEM，状态更新须追加日期／NEW_PROBLEM; status updates append a checking date
problem:
  checked_at: '2026-12-08'
  search_scope: '核查范围：R7 Kiepert 参数卡、曲线卡、REL-009、B3-DM-69 与 B3-DM-71；R8 于 2026-12-08 在一般独立点上重做分解，避免 0=0
    平凡化。／Scope checked: R7 Kiepert parameter and curve cards, REL-009, B3-DM-69 and B3-DM-71; R8 repeated
    the factorization on an independent generic point on 2026-12-08 to avoid a trivial 0=0 test.'
  attempted_paths:
  - 先把 K(u,v) 代入一般 H_K 并精确化简／first substituted K(u,v) into general H_K and simplified exactly
  - 在未代入 K 的一般点 X0:X1:X2 上令 SC=SB，分解 H_K／set SC=SB on a generic point X0:X1:X2 before substituting K,
    and factored H_K
  - 再代入参数像检查 y=z 与 x 非恒零，最后检查等边零式和 G 代表元／then substituted the parameter image to check y=z and non-identically-zero
    x, and finally checked the equilateral zero form and G representative
  failure_reasons:
  - 先把参数像代入再分解会把等腰测试平凡化为 0=0，不能证明零集分裂／substituting the parameter image before factorization trivializes
    the isosceles test to 0=0 and cannot prove the zero-set split
  - 在等边情形仅凭 H_K=0 宣称全平面轨迹忽略合法参数非零条件／claiming a whole-plane locus from H_K=0 in the equilateral case ignores
    the admissible nonzero-parameter condition
  known_partial_results:
  - 等腰零集分解为 (SA-SB)x(z-y)，参数像满足 y=z／the isosceles zero set factors as (SA-SB)x(z-y), and the parameter
    image satisfies y=z
  - 等边时合法非零参数代表与 G 射影等价／for admissible nonzero parameters in the equilateral case, the representative
    is projectively equivalent to G
```

#### B3-Q-06｜一般外接圆锥曲线的有限接口与非分类边界

```yaml
id: B3-Q-06
kind: PROBLEM
status: PROVED_HERE
title_zh: 一般外接圆锥曲线的有限接口与非分类边界
title_en: Finite general-circumconic interface and non-classification boundary
aliases:
- 外接圆锥曲线—等角直线接口
- circumconic–isogonal-line interface
sector: T06
definition: '精确命题：对非零系数三元组 (p,q,r)，令 C_(p,q,r):pyz+qzx+rxy=0。在 xyz≠0 且 a²,b²,c²>0 的主定义域上，等角共轭 I[x:y:z]=[a²/x:b²/y:c²/z]
  把该二次式转换为直线 L:p x/a²+q y/b²+r z/c²=0 的分子条件；三个顶点满足二次式，零系数三元组被拒绝。／Exact proposition: for a nonzero coefficient
  triple (p,q,r), let C_(p,q,r):pyz+qzx+rxy=0. On the principal domain xyz≠0 with a²,b²,c²>0, isogonal
  conjugacy I[x:y:z]=[a²/x:b²/y:c²/z] converts this quadratic to the numerator condition for the line
  L:p x/a²+q y/b²+r z/c²=0; the three vertices satisfy the quadratic, and the zero coefficient triple
  is rejected.'
domain: p,q,r 不同时为零；主对应要求 xyz≠0，边长平方为正。顶点作为代数边界另记，不用来规避主域分母条件。／The coefficients p,q,r are not all zero;
  the principal correspondence requires xyz≠0 and positive squared side lengths. Vertices are recorded
  separately as algebraic boundary points and do not bypass principal-domain denominators.
degeneracy: p=q=r=0 给出零式而非圆锥曲线；xyz=0 时原等角分式可能无定义。代入恒等式不构成所有圆锥曲线、包络或特殊命名曲线的分类。／p=q=r=0 gives a zero form
  rather than a conic; original isogonal fractions may be undefined when xyz=0. The substitution identity
  is not a classification of all conics, envelopes or specially named curves.
sources:
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, v0.1@2026-12-07 §1—§8 §2 T06
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-13
- PROJECT 三角形谱系与对象卡·Triangle Genealogy and Object Cards, R7-v0.1@2026-12-07 and B3-R7 candidate ledger
  T06-O04 and T05-O01
- PROJECT 验证·Verification/B3-R7谱系与退化证书·Genealogy and Degeneracy Certificates.py, B3-DM-61—74 B3-DM-71
evidence:
- 项目内限定命题已证明／PROVED_HERE restricted statement
- 精确符号证书／SYMBOLIC_CERTIFICATE
- 定义域拒绝重放／domain-rejection replay
dependencies:
- T06-O04
- T05-O01
- T03-O01
- B3-THM-13
dedup_key: (problem; Finite general-circumconic interface and non-classification boundary; fixed R8 scope;
  checked 2026-12-08)
verification:
- B3-DM-81
- B3-DM-84
- B3-DM-85
non_entailments: 不生成“所有特殊圆锥曲线与包络”清单；不把顶点边界纳入原分式定义域；不凭系数名称推断新曲线／no catalogue of all special conics and
  envelopes is generated; vertex boundary points are not admitted to the original fractional domain; no
  new curve is inferred from a coefficient name
revision: R8-v0.1@2026-12-08；NEW_PROBLEM，状态更新须追加日期／NEW_PROBLEM; status updates append a checking date
problem:
  checked_at: '2026-12-08'
  search_scope: '核查范围：R1 一般外接圆锥曲线接口、R3—R5 等角共轭、R7 T06-O04 与 B3-DM-71；R8 于 2026-12-08 重放代入、顶点与零系数分案。／Scope
    checked: the R1 general-circumconic interface, R3—R5 isogonal conjugacy, R7 T06-O04 and B3-DM-71;
    R8 replayed substitution, vertices and zero-coefficient cases on 2026-12-08.'
  attempted_paths:
  - 对一般 x,y,z,p,q,r 与正 a²,b²,c² 展开 I(X) 的二次式／expanded the quadratic at I(X) for general x,y,z,p,q,r and
    positive a²,b²,c²
  - 与 a²b²c²L/(xyz) 作精确差并化简／took and simplified the exact difference from a²b²c²L/(xyz)
  - 分别代入 A,B,C，并调用零三元组拒绝检查 p=q=r=0／substituted A,B,C separately and invoked the nonzero-triple rejection
    for p=q=r=0
  failure_reasons:
  - 忘记非零系数条件会把恒等零式误登记为圆锥曲线／omitting the nonzero-coefficient condition would register an identically zero
    form as a conic
  - 把主域恒等式解释为全集分类超出了公式提供的信息／interpreting the principal-domain identity as a universal classification exceeds
    the information supplied by the formula
  known_partial_results:
  - 一般外接圆锥曲线与对应直线的有限符号接口成立／the finite symbolic interface between a general circumconic and its corresponding
    line holds
  - 顶点代入和零系数拒绝均已执行；分类问题继续排除／vertex substitution and zero-coefficient rejection are executed; classification
    remains excluded
```

#### B3-Q-07｜固定中心函数签名的未来 RCF／L3 候选规格

```yaml
id: B3-Q-07
kind: PROBLEM
status: FUTURE_L3_CANDIDATE_SPEC
title_zh: 固定中心函数签名的未来 RCF／L3 候选规格
title_en: Future RCF/L3 candidate specification for a fixed center-function signature
aliases:
- 中心函数局部判定片段
- local center-function decision fragment
sector: T03
definition: '精确规格命题：未来若获 L3 研究授权，可针对显式给定的定义域 D、f 与齐次次数 h，研究一个判定或证伪程序，检查 D 对循环、b/c 交换与正缩放稳定，f(a,c,b)=f(a,b,c)，f(λa,λb,λc)=λ^h
  f(a,b,c)，以及 F_f=f(a,b,c):f(b,c,a):f(c,a,b) 的输出非零；本轮只冻结输入、输出与覆盖证明要求。／Exact specification proposition:
  if L3 research is separately authorized in the future, a decision or refutation procedure may be studied
  for explicitly given D, f and homogeneity degree h, checking stability of D under cycles, b/c interchange
  and positive scaling, f(a,c,b)=f(a,b,c), f(λa,λb,λc)=λ^h f(a,b,c), and nonzero output F_f=f(a,b,c):f(b,c,a):f(c,a,b);
  this round freezes only inputs, outputs and coverage-proof requirements.'
domain: D⊂R_(>0)³ 必须显式给出且在三种操作下稳定；f 的每个分母、根式或分支必须明示，不默认连续性。输出三元组不得为 0:0:0。／D⊂R_(>0)³ must be explicitly
  given and stable under the three operations; every denominator, radical or branch of f must be identified,
  and continuity is not assumed. The output triple must not be 0:0:0.
degeneracy: 非法定义域、未声明分支、零分母与零输出均先于判定拒绝。f=a² 是合法有限例；f=a+b 在一般三角形参数上不满足 b/c 交换条件。／Invalid domains, undeclared
  branches, zero denominators and zero output are rejected before adjudication. f=a² is an admissible
  finite example; f=a+b generally fails the b/c-interchange condition.
sources:
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, v0.1@2026-12-07 §1—§8 §2 T03 and §4.3
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-07 center-function domain convention
- PROJECT 三角形谱系与对象卡·Triangle Genealogy and Object Cards, R7-v0.1@2026-12-07 and B3-R7 candidate ledger
  T03-O05—T03-O07
- PROJECT 测绘·Survey, dynamic status and RCF junction
evidence:
- 未来 L3 候选规格／FUTURE_L3_CANDIDATE_SPEC
- 有限精确输入例／FINITE_COMPUTED local examples only
- 尚无可判定性定理／NO_DECIDABILITY_THEOREM
dependencies:
- T03-O05
- T03-O06
- T03-O07
dedup_key: (problem; Future RCF/L3 candidate specification for a fixed center-function signature; fixed
  R8 scope; checked 2026-12-08)
verification:
- B3-DM-82
- B3-DM-84
- B3-DM-85
non_entailments: 不宣布中心函数全集或任何一般签名类的可判定性；不把有限正例与反例当成覆盖证明；不默认连续性或可微性／no decidability theorem is announced
  for all center functions or any general signature class; finite positive and negative examples are not
  coverage proofs; continuity and differentiability are not assumed
revision: R8-v0.1@2026-12-08；NEW_PROBLEM，状态更新须追加日期／NEW_PROBLEM; status updates append a checking date
problem:
  checked_at: '2026-12-08'
  search_scope: '核查范围：R1 中心函数边界、R2 定义域约定、R7 T03-O05—O07 与测绘中的 RCF 接轨说明；2026-12-08 仅重放两个有限输入例。／Scope checked:
    the R1 center-function boundary, R2 domain convention, R7 T03-O05—O07 and the Survey RCF junction;
    only two finite input examples were replayed on 2026-12-08.'
  attempted_paths:
  - 用 f=a² 检查 b/c 交换、二次齐次和非零输出／checked b/c interchange, degree-two homogeneity and nonzero output for
    f=a²
  - 用合法三角形参数 (a,b,c)=(2,3,4) 比较 f=a+b 与交换后的 f=a+c／compared f=a+b with the interchanged f=a+c at the admissible
    triangle parameters (a,b,c)=(2,3,4)
  - 逐项审计未来规格是否含定义域稳定、分支、分母、非零输出和覆盖证明字段／audited the future specification field by field for domain stability,
    branches, denominators, nonzero output and coverage-proof requirements
  failure_reasons:
  - 只给公式 f 而不给 D、h 和分支，输入签名不完整，无法确定合法句子类／giving only a formula f without D, h and branches leaves the
    input signature incomplete and the admissible sentence class indeterminate
  - 有限例通过不能证明所有合法 f 与 D 上的签名条件／finite examples cannot prove signature conditions for all admissible f
    and D
  known_partial_results:
  - f=a² 的有限例满足所列签名条件；f=a+b 有精确交换反例／the finite f=a² example satisfies the listed signature conditions,
    and f=a+b has an exact interchange counterexample
  - 未来算法的输入、拒绝条件和覆盖证明责任已明示，但算法本体未提供／future algorithm inputs, rejection conditions and coverage-proof obligations
    are explicit, but no algorithm is supplied
  future_l3_spec:
    signature: '输入 (D,f,h)：D 显式且对 C(a,b,c)=(b,c,a)、S(a,b,c)=(a,c,b)、λ>0 缩放稳定；f 与所有分支、分母显式；输出 F_f 及合法性或反例／input
      (D,f,h): D explicit and stable under C(a,b,c)=(b,c,a), S(a,b,c)=(a,c,b) and positive scaling; f
      and all branches/denominators explicit; output F_f with validity or a counterexample'
    model_class: 固定精确中心函数签名，不是任意中心函数全集／FIXED_EXACT_CENTER_FUNCTION_SIGNATURE; not the universe of arbitrary
      center functions
    formula_fragment: 循环稳定；b/c 交换稳定；正缩放稳定；f(a,c,b)=f(a,b,c)；f(λa,λb,λc)=λ^h f(a,b,c)；F_f≠0:0:0／cyclic
      stability; b/c-interchange stability; positive-scaling stability; f(a,c,b)=f(a,b,c); f(λa,λb,λc)=λ^h
      f(a,b,c); F_f≠0:0:0
    required_algorithm: 未来须给出精确解析、定义域拒绝、判定或反例生成算法及其终止／soundness 证明；本轮未给出／a future exact parser, domain
      rejection, decision or counterexample algorithm with termination and soundness proofs is required;
      none is supplied here
    coverage_requirement: 须证明覆盖该签名允许的全部 (D,f,h)，包括所有分母与分支；有限测试不构成覆盖／coverage must be proved for every
      (D,f,h) admitted by the signature, including all denominators and branches; finite tests are not
      coverage
```

#### B3-Q-08｜固定有限半代数构造片段的未来 RCF／L3 候选规格

```yaml
id: B3-Q-08
kind: PROBLEM
status: FUTURE_L3_CANDIDATE_SPEC
title_zh: 固定有限半代数构造片段的未来 RCF／L3 候选规格
title_en: Future RCF/L3 candidate specification for a fixed finite semi-algebraic construction fragment
aliases:
- 局部半代数构造判定片段
- local semi-algebraic construction decision fragment
sector: T07
definition: '精确规格命题：未来若获 L3 研究授权，可针对显式固定的有限构造程序与量词自由多项式符号条件，研究精确验证或判定算法；输入必须限制在有理系数、明示构造步骤和有限原子公式内。本轮只给规格，并用
  A=(0,0)、B=(4,0)、C=(1,3)、O=(2,1) 重放一个外心验证例，不调用通用量词消去。／Exact specification proposition: if L3 research
  is separately authorized, an exact verification or decision algorithm may be studied for an explicitly
  fixed finite construction program and quantifier-free polynomial sign conditions; inputs must be restricted
  to rational coefficients, identified construction steps and finitely many atomic formulas. This round
  supplies only the specification and replays one circumcenter-verification example with A=(0,0), B=(4,0),
  C=(1,3), O=(2,1), without invoking general quantifier elimination.'
domain: 固定有限片段使用精确有理坐标、多项式 =,≠,>,≥ 条件及其有限布尔组合；构造程序、维数、量词自由性和所有分母必须显式。一般 RCF 句子不在本轮模型类内。／The fixed finite
  fragment uses exact rational coordinates, polynomial =,≠,>,≥ conditions and finite Boolean combinations;
  the construction program, dimension, quantifier-freeness and every denominator must be explicit. General
  RCF sentences are outside this round’s model class.
degeneracy: 退化三角形、零分母、未声明构造分支和超出固定语法的输入均拒绝。有限验证通过只覆盖该实例，不证明片段完备判定。／Degenerate triangles, zero denominators,
  undeclared construction branches and inputs outside the fixed syntax are rejected. A successful finite
  verification covers that instance only and does not prove complete fragment decision.
sources:
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, v0.1@2026-12-07 §1—§8 §2 T07, §3.7 and §4.3
- PROJECT 方法目录·Method Catalog, R6-v0.1@2026-12-07 B3-M-05/B3-M-07 exact construction and failure records
- PROJECT 测绘·Survey, RCF junction and local-fragment boundary
evidence:
- 未来 L3 候选规格／FUTURE_L3_CANDIDATE_SPEC
- 有限精确半代数验证／FINITE_COMPUTED local exact semi-algebraic verification
- 尚无通用量词消去实现／NO_GENERAL_QUANTIFIER_ELIMINATION
dependencies:
- T07-O01
- T07-O03
- B3-M-07
- T02-O06
dedup_key: (problem; Future RCF/L3 candidate specification for a fixed finite semi-algebraic construction
  fragment; fixed R8 scope; checked 2026-12-08)
verification:
- B3-DM-83
- B3-DM-84
- B3-DM-85
non_entailments: 不宣布通用 RCF 可判定性实现；不把有限实例验证升级为所有合法句子的 soundness／completeness；不把 C2 正文重包装为 B3 成果／no implementation
  of general RCF decidability is announced; finite exact verification is not promoted to soundness/completeness
  for all legal sentences; C2 material is not repackaged as a B3 result
revision: R8-v0.1@2026-12-08；NEW_PROBLEM，状态更新须追加日期／NEW_PROBLEM; status updates append a checking date
problem:
  checked_at: '2026-12-08'
  search_scope: '核查范围：R1 T07 边界、R6 精确构造／失效记录与测绘的 RCF 接轨说明；2026-12-08 只执行固定有理坐标例，未调用外部求解器。／Scope checked:
    the R1 T07 boundary, R6 exact-construction/failure records and the Survey RCF junction; only the fixed
    rational-coordinate example was executed on 2026-12-08, without an external solver.'
  attempted_paths:
  - 以精确有理算术验证三角形非退化及 O 在 AB、AC 两条垂直平分线上／verified triangle nondegeneracy and that O lies on both perpendicular
    bisectors of AB and AC using exact rational arithmetic
  - 独立计算 O 到 A,B,C 的平方距离均为 5／independently computed squared distances from O to A,B,C as 5
  - 检查零分母与退化输入会被拒绝，并审计规格没有调用通用量词消去／checked rejection of zero denominators and degenerate inputs, and audited
    that the specification invokes no general quantifier elimination
  failure_reasons:
  - 有限验证程序若未证明终止、可靠性与覆盖范围，不能称为该片段的完备判定器／a finite verifier without termination, soundness and coverage
    proofs cannot be called a complete decision procedure for the fragment
  - “实闭域可判定”这一外部一般背景不能替代本轮固定语法、算法和复杂度／覆盖证明／the general external background that real closed fields are
    decidable cannot replace a fixed syntax, algorithm and complexity/coverage proof in this round
  known_partial_results:
  - 固定实例的非退化、垂直平分线和等距条件均精确成立／nondegeneracy, perpendicular-bisector and equal-distance conditions hold
    exactly in the fixed example
  - 未来片段的输入语法、拒绝条件与覆盖证明责任已登记，算法本体未提供／input syntax, rejection conditions and coverage-proof obligations
    for the future fragment are registered, but no algorithm is supplied
  future_l3_spec:
    signature: '输入 (P,Φ)：P 为固定有限精确构造程序，Φ 为有理系数量词自由多项式符号条件；输出精确真／假／拒绝及证书／input (P,Φ): P is a fixed finite
      exact construction program and Φ a quantifier-free polynomial sign condition over rational coefficients;
      output exact true/false/reject with a certificate'
    model_class: 固定有限半代数构造片段，不是通用 RCF／FIXED_FINITE_SEMIALGEBRAIC_CONSTRUCTION_FRAGMENT; not general RCF
    formula_fragment: 有限多项式原子 =,≠,>,≥ 及其布尔组合；示例为 cross(B-A,C-A)≠0、两个垂直平分线点积=0、三个平方距离相等／finitely many polynomial
      atoms =,≠,>,≥ and Boolean combinations; the example uses cross(B-A,C-A)≠0, two perpendicular-bisector
      dot products=0 and three equal squared distances
    required_algorithm: 未来须明确是验证器还是判定器，给出精确解析、构造定义域检查、终止与 soundness；若称完备判定还须 completeness／a future specification
      must identify a verifier or decider and provide exact parsing, construction-domain checks, termination
      and soundness; completeness is additionally required for a claimed complete decider
    coverage_requirement: 须覆盖固定语法内全部合法 (P,Φ) 与退化分支；单一有理实例只验证示例／coverage must include every admissible
      (P,Φ) and degenerate branch in the fixed syntax; one rational instance verifies only the example
```

### 7. 失效路径与 R9 接口

| 触发条件 | 强制处理 | 接口 |
|---|---|---|
| “未解决”缺少来源范围或日期 | 不得进入正式问题卡 | R1 §4.3；Q01 |
| 动态条目无访问日期 | 不得作为当前数据库事实 | Q02；B3-DM-77 |
| 浮点残差近零 | 只登记数值候选，另做精确裁决 | Q03；B3-DM-78 |
| 曲线零集、参数像和主定义域混写 | 分别证明代入、双向对应和退化分支 | Q04—Q06；B3-DM-79—81 |
| 中心函数缺少 D、h、分母或分支 | 作为不完整签名拒绝，不启动判定 | Q07；B3-DM-82 |
| 把有限半代数验证称为通用量词消去 | 拒绝升级；另需终止、可靠性、覆盖与完备性证明 | Q08；B3-DM-83 |
| 把 R7 组证书链接当作 R8 逐卡执行 | 八卡五维均须实际运行，共四十单元 | B3-DM-84—85 |
| 经典反垂足命名缺口被静默删除 | 恢复 B3-R7-C119 并阻止 R9 静默授级 | Q01；R9 |

R8 的验证编号为 `B3-DM-76—85`。`B3-DM-76—83` 分别重放八张卡的核心路径，`B3-DM-84` 审计八卡、十九候选、状态、来源日期、依赖和边界，`B3-DM-85` 对每卡实际执行精确陈述、来源日期、已试路径重放、部分结果重放和不可推出守卫五个维度，共四十个单元。任何 `PLANNED` 单元不得在最终台账中静默计为 `EXECUTED`；实际结果见[《R8 验证记录》](验证·Verification/B3-R8验证记录·Verification%20Record.md)。

R9 至少还须裁决：R8 是否满足教程链与 R7 的限定范围 L1 候选条件、是否存在漏项或重名、所有开放状态是否仍有来源和日期、两个未来 L3 规格是否被误读为已实现算法，以及 `B3-R7-C119` 应解决还是继续阻止授级。R8 完成正文层、验证层、分层打包和实际还原复验后停止，不进入 R9。

## English Version

### 0. Scope, Stop Line and Actual Output

This round executes R8 of the [*Construction Plan*](施工规划·Construction%20Plan.md) and §4.3 of [*Corpus Freeze and Card Schemas*](语料冻结与卡片规范·Corpus%20Freeze%20and%20Card%20Schemas.md): it registers the open status of dynamic database entries, computer discoveries, special curves and center functions, and delimits junction areas and local formal fragments. It adds no external generating corpus, uses no web search to manufacture a “currently open globally” conclusion, and assigns neither solved nor open status to unread papers, preprints or computer claims.

The actual output is **19 candidate decisions, 8 formal problem cards and 11 boundary records that are not formal problem cards**. Of the eight cards, one is `OPEN_AS_OF` within identified sources and a checking date, two resolve project-internal reconciliations or protocols, three refer back to proved restricted curve propositions, and two are only future L3 candidate specifications. Every card retains the seventeen common fields and adds a `problem` object for search scope, actual attempted paths, failure reasons and known partial results.

**`OPEN_AS_OF` means only “no resolution evidence is registered within the identified sources and checking date.” This round creates no pseudo-complete list of open problems, fixes no permanent ETC center total, awards no L1/L2/L3/L4, and does not substitute R8 completion for the R9 whole-treatise review. Local generation and acceptance do not mean GitHub synchronization. No new credentials, secret files, sensitive-data operations or other security authorization are present.**

### 1. Status Semantics, Sources and Evidence Separation

R8 retains the six R1 source identifiers and has no implicit seventh source. `B3-S01` and `B3-S02` refer only to passages actually read; `B3-S03—B3-S06` remain `CHECK_ONLY/META`. R2—R7 are project-internal definitions, proofs, methods and ledgers, not new external literature; the R7 principal-object ledger is linked in [*Triangle Genealogy and Object Cards*](三角形谱系与对象卡·Triangle%20Genealogy%20and%20Object%20Cards.md). Source roles are recorded in the [machine ledger](验证·Verification/B3-R8问题与边界台账.json).

| Status | Permitted meaning in this round | Expressly forbidden inference |
|---|---|---|
| OPEN_AS_OF YYYY-MM-DD | No resolution evidence registered within identified sources and checking date | Not global or permanent openness |
| RESOLVED_HERE | A project-internal reconciliation or protocol is closed | No extension to other databases or all computer discoveries |
| PROVED_HERE | A restricted proposition has a project proof and is replayed in R8 | No enlargement of its universe |
| FUTURE_L3_CANDIDATE_SPEC | Only future inputs, outputs and coverage requirements are frozen | No algorithm or decidability theorem |
| DATABASE_ASSERTION | A dated assertion in an external database | Not a project-internal human proof |

Every `OPEN_AS_OF` carries both `checked_at` and `search_scope`. `PROVED_HERE` means only that the restricted sentence in the card already has a project-internal proof; placement in a problem map does not turn it into an open problem. `RESOLVED_HERE` and `FUTURE_L3_CANDIDATE_SPEC` are project-management states, not new mathematical evidence grades. Numerical experiments, exact finite computations, symbolic certificates, database assertions and project proofs remain separate.

### 2. Candidate Decisions and Non-problem Boundaries

Candidates are first registered from explicit R1 boundaries, R7 unresolved items and Survey leads, then tested for an exact proposition, parameter range, actual attempted paths and sources. Totals are independently recomputed from the machine ledger; entries are neither removed nor added to fit a predetermined count.

| Decision | Count |
|---|---|
| New formal problem card | 8 |
| Excluded by scope | 8 |
| Not a well-posed problem | 1 |
| Junction only | 1 |
| No status registered | 1 |
| TOTAL | 19 |

The eleven records other than `NEW_PROBLEM` follow. `NOT_A_PROBLEM` does not say that an area lacks research value; it says that no stable universe and completion criterion are currently fixed. `NOT_REGISTERED` means that unread material receives no open or resolved status at all.

| ID | Boundary item | Decision | Basis |
|---|---|---|---|
| B3-R8-C009 | ETC entries from X(19) onward and other ETC pages | OUT_OF_SCOPE | R1 §1.1, §3.3; no frozen generating corpus |
| B3-R8-C010 | ETC long relation tables | OUT_OF_SCOPE | R1 §3.2; relation text is not an object-generation license |
| B3-R8-C011 | A permanent total number of centers or a complete classification of all centers | NOT_A_PROBLEM | No stable universe, admissible definition or completion criterion is frozen |
| B3-R8-C012 | Poristic families | OUT_OF_SCOPE | Survey research lead only; no R8 generating source or exact frozen statement |
| B3-R8-C013 | Feuerbach hyperbola | OUT_OF_SCOPE | R1 §2 T06 express boundary |
| B3-R8-C014 | Arbitrary cubics and higher-degree curves | OUT_OF_SCOPE | R1 §2 T06 and §3.4 |
| B3-R8-C015 | Classification of all special conics and envelopes | OUT_OF_SCOPE | R1 §2 T06 express boundary |
| B3-R8-C016 | The universe of arbitrary center functions and birational transformations | OUT_OF_SCOPE | R1 §2 T03/T05 express boundary |
| B3-R8-C017 | General constructibility theory | OUT_OF_SCOPE | R1 §2 T07; only constructions required by frozen seeds |
| B3-R8-C018 | General real-closed-field quantifier elimination | JUNCTION_ONLY | C2 junction only; R8 specifies local fragments but supplies no general algorithm |
| B3-R8-C019 | Unread modern papers, preprints and computer claims | NOT_REGISTERED | No direct reading and no new corpus authorization; no open/resolved status is assigned |

### 3. Problem Graph and Traceable Dependencies

The problem graph is not a list ordered by fame. It is a finite graph of propositions, sources, evidence, object interfaces and blockers. Its twenty-eight direct dependencies refer only to existing R1—R7 objects, theorems, methods, calibrations, sources or candidates. There is no `B3-Q`-to-`B3-Q` dependency cycle, and no new object is generated through a problem card.

| Problem card | Topic | Status | Checked | Direct references |
|---|---|---|---|---|
| B3-Q-01 | Classical antipedal naming-equivalence source gap | OPEN_AS_OF 2026-12-08 | 2026-12-08 | B3-R7-C119, T04-O03, T04-O06, B3-AX-08 |
| B3-Q-02 | Dated ETC X(1)—X(18) snapshot reconciled with existing principal cards | RESOLVED_HERE + DATABASE_ASSERTION | 2026-12-08 | T08-O01, B3-S02 |
| B3-Q-03 | Exact adjudication protocol for numerically near-zero computer candidates | RESOLVED_HERE | 2026-12-08 | T08-O02, B3-M-08, T08-O04 |
| B3-Q-04 | Steiner circumellipse principal-domain two-way correspondence and sideline rejection | PROVED_HERE | 2026-12-08 | T06-O01, T05-O02, T03-O10, B3-THM-14 |
| B3-Q-05 | Distinction between the Kiepert algebraic zero set and parameter image | PROVED_HERE | 2026-12-08 | T06-O03, T04-O10, T07-O03, B3-THM-17 |
| B3-Q-06 | Finite general-circumconic interface and non-classification boundary | PROVED_HERE | 2026-12-08 | T06-O04, T05-O01, T03-O03, B3-THM-13 |
| B3-Q-07 | Future RCF/L3 candidate specification for a fixed center-function signature | FUTURE_L3_CANDIDATE_SPEC | 2026-12-08 | T03-O05, T03-O06, T03-O07 |
| B3-Q-08 | Future RCF/L3 candidate specification for a fixed finite semi-algebraic construction fragment | FUTURE_L3_CANDIDATE_SPEC | 2026-12-08 | T07-O01, T07-O03, B3-M-07, T02-O06 |

Q01 directly carries R7 `B3-R7-C119`, whose source gap continues to block scoped L1. Q02 reconciles only the dated eighteen-entry ETC snapshot; Q03 freezes only the numerical-to-exact adjudication protocol. Proof dependencies for Q04—Q06 remain in R2—R7 object and theorem interfaces, while R8 `B3-DM-79—81` independently replay them rather than presenting old links as new execution. Q07—Q08 have no algorithm dependency because they assert no algorithm existence.

### 4. Dynamic Entries, Computer Discoveries and Special Curves

The closed ETC reconciliation consists of fourteen dated aliases and four scope exclusions, covering X(1)—X(18) exactly. “Exactly” applies only to this frozen snapshot. Later entries, long relation tables or page changes require new authorization and a new snapshot. A database number cannot replace the project deduplication key, and database inclusion cannot replace proof.

The numerical representative uses `(1+e)²-(1+2e)=e²`. A near-zero double-precision result produces only a `NUMERIC_EXPERIMENT` candidate; the representative card also stores the original expression, the Python-float environment with `mant_dig=53`, absolute tolerance `1e-12`, observed residual `-2.220446049250313e-16`, and exact residual `1/10000000000000000`. Exact rational arithmetic and symbolic expansion separately yield `e²`, nonzero for `e≠0`. The example exposes two opposite errors: mistaking near-zero for an identity, and treating a floating displayed sign or zero as an exact sign.

Each special-curve entry has a strict universe. The Steiner card proves the two-way correspondence between isotomic conjugacy and the line at infinity on `xyz≠0`, while handling zero output at vertices. The Kiepert card factors the isosceles zero set at an independent generic point before checking the parameter image, avoiding a trivial `0=0`. The general-circumconic card gives only the isogonal-line interface for a nonzero coefficient triple. None produces a classification of all special conics and envelopes.

### 5. Junction Areas and Local Formal-fragment Boundaries

RCF is only a junction label in this round. A deliverable L3 decision result requires at least an explicit syntax and model class, an exact input signature, legal domains and rejection conditions, algorithmic steps, termination and soundness proofs, and coverage of every legal input; a claimed complete decider also needs completeness. General background that real closed fields are decidable, or a few symbolic instances, does not meet these conditions.

| Specification | Model class and input | Future algorithm obligation | Coverage gate |
|---|---|---|---|
| Q07 center function | Explicit (D,f,h), with D stable under cycles, b/c interchange and positive scaling; denominators and branches identified | Exact parsing, domain rejection, decision or counterexample generation, with termination and soundness proofs | Cover every admissible (D,f,h) in the signature; finite examples are not coverage |
| Q08 semi-algebraic construction | A fixed finite construction program P and a quantifier-free rational-coefficient formula Φ | Declare verifier or decider; a decider additionally needs completeness | Cover every admissible input and degenerate branch in the fixed syntax |

The finite positive example `f=a²` and counterexample `f=a+b` in Q07 calibrate only the signature. The rational-coordinate circumcenter example in Q08 calibrates only semi-algebraic formulas and construction verification. Neither is general quantifier elimination; neither assumes continuity, calls an external solver, nor repackages general C2 theory as a new B3 theorem.

### 6. Formal Problem Cards

The YAML below corresponds literally to the machine ledger. In each card, `definition` is the exact restricted proposition, `domain` gives the parameter range, `status` and `problem.checked_at` give the current state and date, and `sources` provide original backreferences. `attempted_paths` records only derivations, computations or ledger searches actually performed. `failure_reasons` records source gaps and the demonstrated reasons why erroneous inferences fail; future ideas are not rewritten as failed experiments.

#### B3-Q-01｜Classical antipedal naming-equivalence source gap

```yaml
id: B3-Q-01
kind: PROBLEM
status: OPEN_AS_OF 2026-12-08
title_zh: 反垂足经典命名等价来源缺口
title_en: Classical antipedal naming-equivalence source gap
aliases:
- 经典反垂足三角形命名问题
- classical antipedal-triangle naming issue
sector: T04
definition: '精确命题：在 R1 冻结语料与 R2—R7 项目记录中，是否存在可审计的经典“antipedal triangle”一般定义，并证明它与 T04-O03 的项目暂用构造在不退化的共同定义域上等价；若存在，须给出逐条件对应，若不存在，只能保留来源缺口。／Exact
  proposition: determine whether the R1 frozen corpus and R2—R7 project records contain an auditable general
  classical definition of “antipedal triangle” and a proof that it agrees with the provisional T04-O03
  construction on their common nondegenerate domain; any affirmative answer must give a condition-by-condition
  correspondence, while absence of such evidence leaves a source gap.'
domain: 参照非退化三角形 ABC；有限非顶点 P；T04-O03 分别过 A,B,C 作垂直于 PA,PB,PC 的直线并取两两交点。经典名称的外部一般定义只能来自明示来源，不由常识补写。／Nondegenerate
  reference triangle ABC and finite nonvertex P; T04-O03 draws through A,B,C the lines perpendicular to
  PA,PB,PC and intersects them pairwise. An external general definition of the classical name must come
  from an identified source, not from common-knowledge completion.
degeneracy: P 为顶点、无穷远或使构造退化的情形须另案；P=O 的项目内特例不裁决一般命名等价。／Vertices, infinite P and degenerate construction
  branches require separate cases; the project-internal P=O special case does not decide general naming
  equivalence.
sources:
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, v0.1@2026-12-07 §1—§8
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-08 naming gap
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-12
- PROJECT 三角形谱系与对象卡·Triangle Genealogy and Object Cards, R7-v0.1@2026-12-07 and B3-R7 candidate ledger
  B3-R7-C119
evidence:
- 冻结语料内来源缺口／SOURCE_GAP within the frozen corpus
- 带日期限定开放状态／OPEN_AS_OF with explicit search scope
- P=O 有限精确重放／FINITE_COMPUTED local for P=O
dependencies:
- B3-R7-C119
- T04-O03
- T04-O06
- B3-AX-08
dedup_key: (problem; Classical antipedal naming-equivalence source gap; fixed R8 scope; checked 2026-12-08)
verification:
- B3-DM-76
- B3-DM-84
- B3-DM-85
non_entailments: 不把项目记录当作外部数学完备性；有限计算不推出全称命题；本轮不授予 L1／L2／L3／L4／project records are not external mathematical
  completeness; finite computation does not imply a universal proposition; no L1/L2/L3/L4 is awarded；不得把“未在冻结来源核证”改写为“全世界尚未解决”／absence
  of verification in frozen sources must not be rewritten as global mathematical openness
revision: R8-v0.1@2026-12-08；NEW_PROBLEM，状态更新须追加日期／NEW_PROBLEM; status updates append a checking date
problem:
  checked_at: '2026-12-08'
  search_scope: '检索范围：R1 已登记的 B3-S01 已核读段落及其核读记录、B3-S02 限定段落快照、R2—R7 项目定义／候选／证书记录；核查日期 2026-12-08。本轮通过冻结记录回查，未重新打开外部
    PDF 或网页，未检索未冻结论文、网页或 ETC 后续分页。／Search scope: R1-registered read B3-S01 passages and their reading
    records, the restricted B3-S02 snapshot, and R2—R7 project definition/candidate/certificate records,
    checked 2026-12-08. This round rechecked frozen records without reopening an external PDF or web page;
    unfrozen papers, web pages and later ETC pages were not searched.'
  attempted_paths:
  - 回查 R2 B3-AX-08 的命名缺口与 T04-O03 构造步骤／rechecked the R2 B3-AX-08 naming gap and T04-O03 construction steps
  - 回查 R7 B3-R7-C119 的来源、裁决与阻止授级标记／rechecked the sources, decision and scoped-L1 blocker in R7 B3-R7-C119
  - 重放 P=O 时项目暂用反垂足构造与切线构造的精确有限比较／replayed an exact finite comparison of the provisional antipedal and
    tangential constructions at P=O
  failure_reasons:
  - 冻结段落没有提供足以完成经典外部命名去重的一般定义与等价证明／the frozen passages do not supply both a general external classical
    definition and an equivalence proof sufficient for naming deduplication
  - P=O 特例只覆盖一个参数值，不能证明任意合法 P 的外部命名等价／the P=O special case covers one parameter value and cannot prove
    external naming equivalence for arbitrary admissible P
  known_partial_results:
  - T04-O03 的项目内构造、定义域和退化分案已登记／the project-internal construction, domain and degeneracy cases of T04-O03
    are registered
  - R7 REL-003 登记 P=O 的项目内参数等价；这不消除外部命名缺口／R7 REL-003 registers the project-internal parameter equivalence
    at P=O; this does not remove the external naming gap
  rating_interface: B3-R7-C119 继续阻止限定范围 L1；R9 必须解决或拒绝授级／B3-R7-C119 continues to block scoped L1; R9 must
    resolve it or refuse the rating
```

#### B3-Q-02｜Dated ETC X(1)—X(18) snapshot reconciled with existing principal cards

```yaml
id: B3-Q-02
kind: PROBLEM
status: RESOLVED_HERE + DATABASE_ASSERTION
title_zh: ETC X(1)—X(18) 带日期快照与既有主卡调和
title_en: Dated ETC X(1)—X(18) snapshot reconciled with existing principal cards
aliases:
- ETC 前十八条对账
- ETC first-eighteen reconciliation
sector: T08
definition: '精确命题：对 2026-12-07 冻结的 ETC Part 1 中 X(1)—X(18)，只依据名称、定义和坐标段，判定每条是既有主卡的带日期外部别名还是 R1 范围排除；结论须完整覆盖十八条且不创建重复对象。／Exact
  proposition: for X(1)—X(18) in the ETC Part 1 snapshot frozen on 2026-12-07, using only name, definition
  and coordinate passages, classify every entry either as a dated external alias of an existing principal
  card or as excluded by the R1 scope; all eighteen entries must be covered without creating duplicate
  objects.'
domain: 仅 X(1)—X(18) 的指定段与 R7 已建主卡；ETC 编号是外部标签。X(19) 起、长关系表、其他分页和 glossary 不在命题内。／Only the identified
  passages for X(1)—X(18) and the existing R7 principal cards; ETC numbers are external labels. Entries
  from X(19), long relation tables, other pages and the glossary are outside the proposition.
degeneracy: 条目内容变化或访问日期变化必须产生新快照；X(9)、X(12)、X(15)、X(16) 的排除不是“不存在”或“不重要”。／Changed entry content or access
  date requires a new snapshot; exclusion of X(9), X(12), X(15) and X(16) means neither nonexistence nor
  unimportance.
sources:
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07; NOTATION AND COORDINATES and X(1)—X(18) name/definition/coordinate
  passages only
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, v0.1@2026-12-07 §1—§8 §2 T08, §3, §5.6
- PROJECT 三角形谱系与对象卡·Triangle Genealogy and Object Cards, R7-v0.1@2026-12-07 and B3-R7 candidate ledger
  candidates C086—C099 and C103—C106
evidence:
- 数据库断言／DATABASE_ASSERTION
- 项目内对账已解决／RESOLVED_HERE reconciliation
- R8 独立重算／FINITE_COMPUTED local R8 recomputation
dependencies:
- T08-O01
- B3-S02
dedup_key: (problem; Dated ETC X(1)—X(18) snapshot reconciled with existing principal cards; fixed R8
  scope; checked 2026-12-08)
verification:
- B3-DM-77
- B3-DM-84
- B3-DM-85
non_entailments: 不固定 ETC 永久中心总数；不推出 X(19) 起的性质；数据库收录不等于人工一般证明／no permanent ETC center total is fixed;
  nothing follows about X(19) onward; database inclusion is not a human general proof
revision: R8-v0.1@2026-12-08；NEW_PROBLEM，状态更新须追加日期／NEW_PROBLEM; status updates append a checking date
problem:
  checked_at: '2026-12-08'
  search_scope: '核查范围：2026-12-07 的 B3-S02 冻结快照与 R7 候选、别名、主卡台账；2026-12-08 仅做项目内重算，未刷新网页。／Scope checked:
    the B3-S02 frozen snapshot dated 2026-12-07 and the R7 candidate, alias and principal-card ledgers;
    only project-internal recomputation was performed on 2026-12-08, without refreshing the web page.'
  attempted_paths:
  - 从 R7 台账筛选 kind=DATED_ETC_ALIAS 的记录并重算十四条映射／filtered R7 records with kind=DATED_ETC_ALIAS and recomputed
    fourteen mappings
  - 按候选编号重算 X(9)、X(12)、X(15)、X(16) 四条范围排除／recomputed the four scope exclusions for X(9), X(12), X(15)
    and X(16) from candidate identifiers
  - 检查 X(1)—X(18) 的编号并集无遗漏且无重复／checked that the union of X(1)—X(18) labels has neither omission nor duplication
  failure_reasons:
  - 把十八条全部强制并卡会与四条明示范围排除冲突／forcing all eighteen entries into principal cards conflicts with the four explicit
    scope exclusions
  - 把 ETC 编号当项目内部主键会绕过 R7 去重键／using ETC numbers as project-internal primary keys would bypass the R7 deduplication
    key
  known_partial_results:
  - 十四条带日期别名映射与四条排除覆盖冻结的十八条，项目内对账闭合／fourteen dated alias mappings and four exclusions cover the frozen
    eighteen entries, closing the project-internal reconciliation
  - X(19) 起继续保持 OUT_OF_SCOPE／entries from X(19) onward remain OUT_OF_SCOPE
```

#### B3-Q-03｜Exact adjudication protocol for numerically near-zero computer candidates

```yaml
id: B3-Q-03
kind: PROBLEM
status: RESOLVED_HERE
title_zh: 计算机数值近零候选的精确裁决协议
title_en: Exact adjudication protocol for numerically near-zero computer candidates
aliases:
- 数值近零不等于精确零
- numerical near-zero is not exact zero
sector: T08
definition: '精确命题：给定一个浮点残差小于预设数值容差的候选等式，不得直接登记精确恒等；只有另给精确符号化简、精确算术证书或可审计的一般证明，才可升级为精确命题。代表例须区分浮点残差与 (1+e)²-(1+2e)=e²
  的精确残差。／Exact proposition: when a floating-point residual is below a prescribed numerical tolerance,
  the candidate identity must not be registered as exact; an upgrade requires separate exact symbolic
  simplification, exact-arithmetic certification or an auditable general proof. The representative example
  must distinguish the floating residual from the exact residual (1+e)²-(1+2e)=e².'
domain: 候选须保存原表达式、输入精度、容差和运算环境；代表例取 e≠0。数值实验可产生候选或反例线索，不自动产生恒等式。／The original expression, input precision,
  tolerance and arithmetic environment must be retained; the representative example uses e≠0. Numerical
  experiments may generate candidates or counterexample leads, not automatic identities.
degeneracy: 舍入、相消和浮点上溢／下溢可使残差零、近零或符号反常；e=0 的精确零不能推广到 e≠0。／Rounding, cancellation and floating overflow/underflow
  can make residuals zero, near-zero or sign-anomalous; exact zero at e=0 does not generalize to e≠0.
sources:
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, v0.1@2026-12-07 §1—§8 §3 exclusion 6 and §6
- PROJECT 方法目录·Method Catalog, R6-v0.1@2026-12-07 B3-M-07/B3-M-08 evidence separation
- PROJECT 验证·Verification/B3-R7谱系与退化证书·Genealogy and Degeneracy Certificates.py, B3-DM-61—74 B3-DM-74
evidence:
- 项目内协议已解决／RESOLVED_HERE protocol
- 数值实验／NUMERIC_EXPERIMENT
- 精确符号证书／SYMBOLIC_CERTIFICATE
dependencies:
- T08-O02
- B3-M-08
- T08-O04
dedup_key: (problem; Exact adjudication protocol for numerically near-zero computer candidates; fixed
  R8 scope; checked 2026-12-08)
verification:
- B3-DM-78
- B3-DM-84
- B3-DM-85
non_entailments: 不把数值近零、符号程序输出或有限示例单独升级为人工一般证明；本协议不裁决所有计算机发现／numerical near-zero, symbolic-program output
  or finite examples alone are not promoted to a human general proof; this protocol does not adjudicate
  every computer discovery
revision: R8-v0.1@2026-12-08；NEW_PROBLEM，状态更新须追加日期／NEW_PROBLEM; status updates append a checking date
problem:
  checked_at: '2026-12-08'
  search_scope: '核查范围：R1 证据分账规则、R6 方法失效记录与 R7 B3-DM-74；代表例于 2026-12-08 在 R8 独立重放。／Scope checked: R1 evidence
    separation, R6 method-failure records and R7 B3-DM-74; the representative example was independently
    replayed in R8 on 2026-12-08.'
  attempted_paths:
  - 以双精度计算代表例的浮点残差并按明示容差判定为近零候选／computed the representative floating residual in double precision and
    classified it as near-zero under the declared tolerance
  - 用精确有理数与符号展开分别计算同一表达式／evaluated the same expression with exact rational arithmetic and symbolic expansion
  - 比较两种残差并拒绝把浮点判据写成精确零／compared the two residuals and refused to record the floating test as exact zero
  failure_reasons:
  - 浮点近零判据无法区分舍入误差与未化简的非零精确残差／a floating near-zero test cannot distinguish rounding error from an unsimplified
    nonzero exact residual
  - 只打印符号程序“零”而不保存表达式与定义域也不足以完成证据链／printing symbolic-program “zero” without retaining the expression and
    domain is also insufficient for the evidence chain
  known_partial_results:
  - 代表例精确残差为 e²，在 e≠0 时非零／the representative exact residual is e², nonzero for e≠0
  - NUMERIC_EXPERIMENT、SYMBOLIC_CERTIFICATE 与 PROVED_HERE 继续分账／NUMERIC_EXPERIMENT, SYMBOLIC_CERTIFICATE
    and PROVED_HERE remain separate
  numeric_record:
    expression: (1+e)^2-(1+2e)，原始表达式保存后再分别计算／the original expression is retained before separate evaluations
    input_e: 精确 e=1/100000000；浮点输入写字面量 1e-8／exact e=1/100000000; floating input written as the literal
      1e-8
    precision: Python float，sys.float_info.mant_dig=53；精确分账使用 Rational 与符号表达式／Python float with sys.float_info.mant_dig=53;
      exact separation uses Rational and symbolic expressions
    tolerance: 绝对浮点容差 1e-12，仅用于 NUMERICALLY_NEAR_ZERO_CANDIDATE／absolute floating tolerance 1e-12, used
      only for NUMERICALLY_NEAR_ZERO_CANDIDATE
    environment: 本地 CPython 3.12／Linux；无数值外部求解器、无网络调用／local CPython 3.12/Linux; no external numerical
      solver and no network call
    observed_float_residual: '-2.220446049250313e-16'
    exact_residual: 1/10000000000000000
    classification: 浮点近零候选；精确非零／NUMERICALLY_NEAR_ZERO_CANDIDATE; EXACT_NONZERO
```

#### B3-Q-04｜Steiner circumellipse principal-domain two-way correspondence and sideline rejection

```yaml
id: B3-Q-04
kind: PROBLEM
status: PROVED_HERE
title_zh: Steiner 外接椭圆主定义域双向对应与边线拒绝
title_en: Steiner circumellipse principal-domain two-way correspondence and sideline rejection
aliases:
- Steiner 外接椭圆与无穷远线
- Steiner circumellipse and the line at infinity
sector: T06
definition: '精确命题：令 E_S 为 xy+yz+zx=0，主定义域 D 为 xyz≠0 的非零齐次代表元，T[x:y:z]=[yz:zx:xy]。在 D 上，X∈E_S 当且仅当 T(X)
  的坐标和为零，且 T 为对合；D 外顶点满足二次式但不属于该变换对应，边线上的普通点不得未经检验代入。／Exact proposition: let E_S be xy+yz+zx=0, let the
  principal domain D consist of nonzero homogeneous representatives with xyz≠0, and define T[x:y:z]=[yz:zx:xy].
  On D, X lies on E_S if and only if the coordinate sum of T(X) is zero, and T is an involution; vertices
  outside D satisfy the quadratic but do not belong to this transformation correspondence, and arbitrary
  sideline points must not be substituted without a domain test.'
domain: 射影重心代表元；主对应要求 xyz≠0。代数曲线本身另含顶点，须与主定义域分账。／Projective barycentric representatives; the principal
  correspondence requires xyz≠0. The algebraic curve additionally contains the vertices, which must be
  accounted separately from the principal domain.
degeneracy: xyz=0 时先检查零输出；顶点使 T 的输出为 0:0:0。把二次式恒等代入与主域双向对应混写会产生伪证明。／When xyz=0, zero output must be checked
  first; vertices make T output 0:0:0. Conflating algebraic substitution with the principal-domain two-way
  correspondence creates a spurious proof.
sources:
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, v0.1@2026-12-07 §1—§8 §2 T06
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-14
- PROJECT 三角形谱系与对象卡·Triangle Genealogy and Object Cards, R7-v0.1@2026-12-07 and B3-R7 candidate ledger
  T06-O01, T05-O02
- PROJECT 验证·Verification/B3-R7谱系与退化证书·Genealogy and Degeneracy Certificates.py, B3-DM-61—74 B3-DM-71
evidence:
- 项目内限定命题已证明／PROVED_HERE restricted statement
- 精确符号证书／SYMBOLIC_CERTIFICATE
- R8 独立重放／FINITE_COMPUTED local R8 replay
dependencies:
- T06-O01
- T05-O02
- T03-O10
- B3-THM-14
dedup_key: (problem; Steiner circumellipse principal-domain two-way correspondence and sideline rejection;
  fixed R8 scope; checked 2026-12-08)
verification:
- B3-DM-79
- B3-DM-84
- B3-DM-85
non_entailments: 不推出所有外接椭圆或所有特殊曲线的分类；不把曲线在顶点处的代数延伸当作原变换有定义／no classification of all circumellipses or
  special curves follows; algebraic extension at vertices is not treated as definedness of the original
  transformation
revision: R8-v0.1@2026-12-08；NEW_PROBLEM，状态更新须追加日期／NEW_PROBLEM; status updates append a checking date
problem:
  checked_at: '2026-12-08'
  search_scope: '核查范围：R1 T06 接口、R3—R5 等截共轭与曲线定理、R7 T06-O01 和 B3-DM-71；R8 于 2026-12-08 重放主域与边界分案。／Scope
    checked: the R1 T06 interface, R3—R5 isotomic-conjugacy and curve theorems, R7 T06-O01 and B3-DM-71;
    R8 replayed principal-domain and boundary cases on 2026-12-08.'
  attempted_paths:
  - 独立展开 E_S(T(X)) 并因式分解为 xyz(x+y+z)／independently expanded E_S(T(X)) and factored it as xyz(x+y+z)
  - 在 xyz≠0 上重放 T(T(X)) 与 X 的射影等价／replayed projective equivalence of T(T(X)) and X on xyz≠0
  - 代入三个顶点与普通边线点，分别检查二次式、变换输出和主域资格／substituted the three vertices and an arbitrary sideline point, checking
    the quadratic, transform output and principal-domain eligibility separately
  failure_reasons:
  - 省略 xyz≠0 会把顶点的零输出伪装成合法共轭点／omitting xyz≠0 would disguise zero output at a vertex as a legitimate conjugate
    point
  - 只验证正向代入不能单独证明双向对应；R8 另查对合与非零因子／forward substitution alone does not prove a two-way correspondence;
    R8 separately checks involution and nonzero factors
  known_partial_results:
  - 主定义域上的双向对应与对合恒等式成立／the two-way correspondence and involution identity hold on the principal domain
  - 顶点边界与普通边线反例均单独登记，不扩张为曲线分类／vertex boundary and ordinary-sideline counterexample are registered separately
    without expanding to curve classification
```

#### B3-Q-05｜Distinction between the Kiepert algebraic zero set and parameter image

```yaml
id: B3-Q-05
kind: PROBLEM
status: PROVED_HERE
title_zh: Kiepert 代数零集与参数像的区分
title_en: Distinction between the Kiepert algebraic zero set and parameter image
aliases:
- Kiepert 等腰分裂与等边零式
- Kiepert isosceles split and equilateral zero form
sector: T06
definition: '精确命题：对 H_K=(b²-c²)yz+(c²-a²)zx+(a²-b²)xy 与已登记的 Kiepert 参数代表 K(u,v)，分别判定一般参数代入、等腰 b=c 非等边时的零集分裂、参数像所在分支，以及等边时零式与合法参数像的关系。／Exact
  proposition: for H_K=(b²-c²)yz+(c²-a²)zx+(a²-b²)xy and the registered Kiepert parameter representative
  K(u,v), determine separately substitution for general parameters, the zero-set split for non-equilateral
  isosceles b=c, the branch containing the parameter image, and the relation between the identically zero
  form and admissible parameter image in the equilateral case.'
domain: 采用 R7 Conway 参数与合法非零 K(u,v)；等腰分案要求 b=c 且非等边，等边分案另行处理。零参数代表元不属于参数像。／Use the R7 Conway parameters
  and admissible nonzero K(u,v); the isosceles case requires b=c and non-equilateral, while the equilateral
  case is separate. Zero parameter representatives are excluded from the image.
degeneracy: 等腰零集含 x=0 与 y=z，参数像只在 y=z；等边时 H_K 恒等零但合法参数代表元仅为 G。把零式当成全平面轨迹是定义域错误。／The isosceles zero set
  contains x=0 and y=z, while the parameter image lies only on y=z; in the equilateral case H_K is identically
  zero but the admissible parameter representative is only G. Treating the zero form as the whole-plane
  locus is a domain error.
sources:
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, v0.1@2026-12-07 §1—§8 §2 T06 and §7
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-17
- PROJECT 三角形谱系与对象卡·Triangle Genealogy and Object Cards, R7-v0.1@2026-12-07 and B3-R7 candidate ledger
  T06-O03 and REL-009
- PROJECT 验证·Verification/B3-R7谱系与退化证书·Genealogy and Degeneracy Certificates.py, B3-DM-61—74 B3-DM-69,
  B3-DM-71
evidence:
- 项目内限定命题已证明／PROVED_HERE restricted statement
- 精确符号证书／SYMBOLIC_CERTIFICATE
- 独立一般点分解／independent generic-point factorization
dependencies:
- T06-O03
- T04-O10
- T07-O03
- B3-THM-17
dedup_key: (problem; Distinction between the Kiepert algebraic zero set and parameter image; fixed R8
  scope; checked 2026-12-08)
verification:
- B3-DM-80
- B3-DM-84
- B3-DM-85
non_entailments: 不把代数零集等同于参数像；不把等边零式称为全平面 Kiepert 轨迹；不推出任意三次曲线结论／the algebraic zero set is not identified
  with the parameter image; the equilateral zero form is not called a whole-plane Kiepert locus; no assertion
  about arbitrary cubics follows
revision: R8-v0.1@2026-12-08；NEW_PROBLEM，状态更新须追加日期／NEW_PROBLEM; status updates append a checking date
problem:
  checked_at: '2026-12-08'
  search_scope: '核查范围：R7 Kiepert 参数卡、曲线卡、REL-009、B3-DM-69 与 B3-DM-71；R8 于 2026-12-08 在一般独立点上重做分解，避免 0=0
    平凡化。／Scope checked: R7 Kiepert parameter and curve cards, REL-009, B3-DM-69 and B3-DM-71; R8 repeated
    the factorization on an independent generic point on 2026-12-08 to avoid a trivial 0=0 test.'
  attempted_paths:
  - 先把 K(u,v) 代入一般 H_K 并精确化简／first substituted K(u,v) into general H_K and simplified exactly
  - 在未代入 K 的一般点 X0:X1:X2 上令 SC=SB，分解 H_K／set SC=SB on a generic point X0:X1:X2 before substituting K,
    and factored H_K
  - 再代入参数像检查 y=z 与 x 非恒零，最后检查等边零式和 G 代表元／then substituted the parameter image to check y=z and non-identically-zero
    x, and finally checked the equilateral zero form and G representative
  failure_reasons:
  - 先把参数像代入再分解会把等腰测试平凡化为 0=0，不能证明零集分裂／substituting the parameter image before factorization trivializes
    the isosceles test to 0=0 and cannot prove the zero-set split
  - 在等边情形仅凭 H_K=0 宣称全平面轨迹忽略合法参数非零条件／claiming a whole-plane locus from H_K=0 in the equilateral case ignores
    the admissible nonzero-parameter condition
  known_partial_results:
  - 等腰零集分解为 (SA-SB)x(z-y)，参数像满足 y=z／the isosceles zero set factors as (SA-SB)x(z-y), and the parameter
    image satisfies y=z
  - 等边时合法非零参数代表与 G 射影等价／for admissible nonzero parameters in the equilateral case, the representative
    is projectively equivalent to G
```

#### B3-Q-06｜Finite general-circumconic interface and non-classification boundary

```yaml
id: B3-Q-06
kind: PROBLEM
status: PROVED_HERE
title_zh: 一般外接圆锥曲线的有限接口与非分类边界
title_en: Finite general-circumconic interface and non-classification boundary
aliases:
- 外接圆锥曲线—等角直线接口
- circumconic–isogonal-line interface
sector: T06
definition: '精确命题：对非零系数三元组 (p,q,r)，令 C_(p,q,r):pyz+qzx+rxy=0。在 xyz≠0 且 a²,b²,c²>0 的主定义域上，等角共轭 I[x:y:z]=[a²/x:b²/y:c²/z]
  把该二次式转换为直线 L:p x/a²+q y/b²+r z/c²=0 的分子条件；三个顶点满足二次式，零系数三元组被拒绝。／Exact proposition: for a nonzero coefficient
  triple (p,q,r), let C_(p,q,r):pyz+qzx+rxy=0. On the principal domain xyz≠0 with a²,b²,c²>0, isogonal
  conjugacy I[x:y:z]=[a²/x:b²/y:c²/z] converts this quadratic to the numerator condition for the line
  L:p x/a²+q y/b²+r z/c²=0; the three vertices satisfy the quadratic, and the zero coefficient triple
  is rejected.'
domain: p,q,r 不同时为零；主对应要求 xyz≠0，边长平方为正。顶点作为代数边界另记，不用来规避主域分母条件。／The coefficients p,q,r are not all zero;
  the principal correspondence requires xyz≠0 and positive squared side lengths. Vertices are recorded
  separately as algebraic boundary points and do not bypass principal-domain denominators.
degeneracy: p=q=r=0 给出零式而非圆锥曲线；xyz=0 时原等角分式可能无定义。代入恒等式不构成所有圆锥曲线、包络或特殊命名曲线的分类。／p=q=r=0 gives a zero form
  rather than a conic; original isogonal fractions may be undefined when xyz=0. The substitution identity
  is not a classification of all conics, envelopes or specially named curves.
sources:
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, v0.1@2026-12-07 §1—§8 §2 T06
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-13
- PROJECT 三角形谱系与对象卡·Triangle Genealogy and Object Cards, R7-v0.1@2026-12-07 and B3-R7 candidate ledger
  T06-O04 and T05-O01
- PROJECT 验证·Verification/B3-R7谱系与退化证书·Genealogy and Degeneracy Certificates.py, B3-DM-61—74 B3-DM-71
evidence:
- 项目内限定命题已证明／PROVED_HERE restricted statement
- 精确符号证书／SYMBOLIC_CERTIFICATE
- 定义域拒绝重放／domain-rejection replay
dependencies:
- T06-O04
- T05-O01
- T03-O01
- B3-THM-13
dedup_key: (problem; Finite general-circumconic interface and non-classification boundary; fixed R8 scope;
  checked 2026-12-08)
verification:
- B3-DM-81
- B3-DM-84
- B3-DM-85
non_entailments: 不生成“所有特殊圆锥曲线与包络”清单；不把顶点边界纳入原分式定义域；不凭系数名称推断新曲线／no catalogue of all special conics and
  envelopes is generated; vertex boundary points are not admitted to the original fractional domain; no
  new curve is inferred from a coefficient name
revision: R8-v0.1@2026-12-08；NEW_PROBLEM，状态更新须追加日期／NEW_PROBLEM; status updates append a checking date
problem:
  checked_at: '2026-12-08'
  search_scope: '核查范围：R1 一般外接圆锥曲线接口、R3—R5 等角共轭、R7 T06-O04 与 B3-DM-71；R8 于 2026-12-08 重放代入、顶点与零系数分案。／Scope
    checked: the R1 general-circumconic interface, R3—R5 isogonal conjugacy, R7 T06-O04 and B3-DM-71;
    R8 replayed substitution, vertices and zero-coefficient cases on 2026-12-08.'
  attempted_paths:
  - 对一般 x,y,z,p,q,r 与正 a²,b²,c² 展开 I(X) 的二次式／expanded the quadratic at I(X) for general x,y,z,p,q,r and
    positive a²,b²,c²
  - 与 a²b²c²L/(xyz) 作精确差并化简／took and simplified the exact difference from a²b²c²L/(xyz)
  - 分别代入 A,B,C，并调用零三元组拒绝检查 p=q=r=0／substituted A,B,C separately and invoked the nonzero-triple rejection
    for p=q=r=0
  failure_reasons:
  - 忘记非零系数条件会把恒等零式误登记为圆锥曲线／omitting the nonzero-coefficient condition would register an identically zero
    form as a conic
  - 把主域恒等式解释为全集分类超出了公式提供的信息／interpreting the principal-domain identity as a universal classification exceeds
    the information supplied by the formula
  known_partial_results:
  - 一般外接圆锥曲线与对应直线的有限符号接口成立／the finite symbolic interface between a general circumconic and its corresponding
    line holds
  - 顶点代入和零系数拒绝均已执行；分类问题继续排除／vertex substitution and zero-coefficient rejection are executed; classification
    remains excluded
```

#### B3-Q-07｜Future RCF/L3 candidate specification for a fixed center-function signature

```yaml
id: B3-Q-07
kind: PROBLEM
status: FUTURE_L3_CANDIDATE_SPEC
title_zh: 固定中心函数签名的未来 RCF／L3 候选规格
title_en: Future RCF/L3 candidate specification for a fixed center-function signature
aliases:
- 中心函数局部判定片段
- local center-function decision fragment
sector: T03
definition: '精确规格命题：未来若获 L3 研究授权，可针对显式给定的定义域 D、f 与齐次次数 h，研究一个判定或证伪程序，检查 D 对循环、b/c 交换与正缩放稳定，f(a,c,b)=f(a,b,c)，f(λa,λb,λc)=λ^h
  f(a,b,c)，以及 F_f=f(a,b,c):f(b,c,a):f(c,a,b) 的输出非零；本轮只冻结输入、输出与覆盖证明要求。／Exact specification proposition:
  if L3 research is separately authorized in the future, a decision or refutation procedure may be studied
  for explicitly given D, f and homogeneity degree h, checking stability of D under cycles, b/c interchange
  and positive scaling, f(a,c,b)=f(a,b,c), f(λa,λb,λc)=λ^h f(a,b,c), and nonzero output F_f=f(a,b,c):f(b,c,a):f(c,a,b);
  this round freezes only inputs, outputs and coverage-proof requirements.'
domain: D⊂R_(>0)³ 必须显式给出且在三种操作下稳定；f 的每个分母、根式或分支必须明示，不默认连续性。输出三元组不得为 0:0:0。／D⊂R_(>0)³ must be explicitly
  given and stable under the three operations; every denominator, radical or branch of f must be identified,
  and continuity is not assumed. The output triple must not be 0:0:0.
degeneracy: 非法定义域、未声明分支、零分母与零输出均先于判定拒绝。f=a² 是合法有限例；f=a+b 在一般三角形参数上不满足 b/c 交换条件。／Invalid domains, undeclared
  branches, zero denominators and zero output are rejected before adjudication. f=a² is an admissible
  finite example; f=a+b generally fails the b/c-interchange condition.
sources:
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, v0.1@2026-12-07 §1—§8 §2 T03 and §4.3
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-07 center-function domain convention
- PROJECT 三角形谱系与对象卡·Triangle Genealogy and Object Cards, R7-v0.1@2026-12-07 and B3-R7 candidate ledger
  T03-O05—T03-O07
- PROJECT 测绘·Survey, dynamic status and RCF junction
evidence:
- 未来 L3 候选规格／FUTURE_L3_CANDIDATE_SPEC
- 有限精确输入例／FINITE_COMPUTED local examples only
- 尚无可判定性定理／NO_DECIDABILITY_THEOREM
dependencies:
- T03-O05
- T03-O06
- T03-O07
dedup_key: (problem; Future RCF/L3 candidate specification for a fixed center-function signature; fixed
  R8 scope; checked 2026-12-08)
verification:
- B3-DM-82
- B3-DM-84
- B3-DM-85
non_entailments: 不宣布中心函数全集或任何一般签名类的可判定性；不把有限正例与反例当成覆盖证明；不默认连续性或可微性／no decidability theorem is announced
  for all center functions or any general signature class; finite positive and negative examples are not
  coverage proofs; continuity and differentiability are not assumed
revision: R8-v0.1@2026-12-08；NEW_PROBLEM，状态更新须追加日期／NEW_PROBLEM; status updates append a checking date
problem:
  checked_at: '2026-12-08'
  search_scope: '核查范围：R1 中心函数边界、R2 定义域约定、R7 T03-O05—O07 与测绘中的 RCF 接轨说明；2026-12-08 仅重放两个有限输入例。／Scope checked:
    the R1 center-function boundary, R2 domain convention, R7 T03-O05—O07 and the Survey RCF junction;
    only two finite input examples were replayed on 2026-12-08.'
  attempted_paths:
  - 用 f=a² 检查 b/c 交换、二次齐次和非零输出／checked b/c interchange, degree-two homogeneity and nonzero output for
    f=a²
  - 用合法三角形参数 (a,b,c)=(2,3,4) 比较 f=a+b 与交换后的 f=a+c／compared f=a+b with the interchanged f=a+c at the admissible
    triangle parameters (a,b,c)=(2,3,4)
  - 逐项审计未来规格是否含定义域稳定、分支、分母、非零输出和覆盖证明字段／audited the future specification field by field for domain stability,
    branches, denominators, nonzero output and coverage-proof requirements
  failure_reasons:
  - 只给公式 f 而不给 D、h 和分支，输入签名不完整，无法确定合法句子类／giving only a formula f without D, h and branches leaves the
    input signature incomplete and the admissible sentence class indeterminate
  - 有限例通过不能证明所有合法 f 与 D 上的签名条件／finite examples cannot prove signature conditions for all admissible f
    and D
  known_partial_results:
  - f=a² 的有限例满足所列签名条件；f=a+b 有精确交换反例／the finite f=a² example satisfies the listed signature conditions,
    and f=a+b has an exact interchange counterexample
  - 未来算法的输入、拒绝条件和覆盖证明责任已明示，但算法本体未提供／future algorithm inputs, rejection conditions and coverage-proof obligations
    are explicit, but no algorithm is supplied
  future_l3_spec:
    signature: '输入 (D,f,h)：D 显式且对 C(a,b,c)=(b,c,a)、S(a,b,c)=(a,c,b)、λ>0 缩放稳定；f 与所有分支、分母显式；输出 F_f 及合法性或反例／input
      (D,f,h): D explicit and stable under C(a,b,c)=(b,c,a), S(a,b,c)=(a,c,b) and positive scaling; f
      and all branches/denominators explicit; output F_f with validity or a counterexample'
    model_class: 固定精确中心函数签名，不是任意中心函数全集／FIXED_EXACT_CENTER_FUNCTION_SIGNATURE; not the universe of arbitrary
      center functions
    formula_fragment: 循环稳定；b/c 交换稳定；正缩放稳定；f(a,c,b)=f(a,b,c)；f(λa,λb,λc)=λ^h f(a,b,c)；F_f≠0:0:0／cyclic
      stability; b/c-interchange stability; positive-scaling stability; f(a,c,b)=f(a,b,c); f(λa,λb,λc)=λ^h
      f(a,b,c); F_f≠0:0:0
    required_algorithm: 未来须给出精确解析、定义域拒绝、判定或反例生成算法及其终止／soundness 证明；本轮未给出／a future exact parser, domain
      rejection, decision or counterexample algorithm with termination and soundness proofs is required;
      none is supplied here
    coverage_requirement: 须证明覆盖该签名允许的全部 (D,f,h)，包括所有分母与分支；有限测试不构成覆盖／coverage must be proved for every
      (D,f,h) admitted by the signature, including all denominators and branches; finite tests are not
      coverage
```

#### B3-Q-08｜Future RCF/L3 candidate specification for a fixed finite semi-algebraic construction fragment

```yaml
id: B3-Q-08
kind: PROBLEM
status: FUTURE_L3_CANDIDATE_SPEC
title_zh: 固定有限半代数构造片段的未来 RCF／L3 候选规格
title_en: Future RCF/L3 candidate specification for a fixed finite semi-algebraic construction fragment
aliases:
- 局部半代数构造判定片段
- local semi-algebraic construction decision fragment
sector: T07
definition: '精确规格命题：未来若获 L3 研究授权，可针对显式固定的有限构造程序与量词自由多项式符号条件，研究精确验证或判定算法；输入必须限制在有理系数、明示构造步骤和有限原子公式内。本轮只给规格，并用
  A=(0,0)、B=(4,0)、C=(1,3)、O=(2,1) 重放一个外心验证例，不调用通用量词消去。／Exact specification proposition: if L3 research
  is separately authorized, an exact verification or decision algorithm may be studied for an explicitly
  fixed finite construction program and quantifier-free polynomial sign conditions; inputs must be restricted
  to rational coefficients, identified construction steps and finitely many atomic formulas. This round
  supplies only the specification and replays one circumcenter-verification example with A=(0,0), B=(4,0),
  C=(1,3), O=(2,1), without invoking general quantifier elimination.'
domain: 固定有限片段使用精确有理坐标、多项式 =,≠,>,≥ 条件及其有限布尔组合；构造程序、维数、量词自由性和所有分母必须显式。一般 RCF 句子不在本轮模型类内。／The fixed finite
  fragment uses exact rational coordinates, polynomial =,≠,>,≥ conditions and finite Boolean combinations;
  the construction program, dimension, quantifier-freeness and every denominator must be explicit. General
  RCF sentences are outside this round’s model class.
degeneracy: 退化三角形、零分母、未声明构造分支和超出固定语法的输入均拒绝。有限验证通过只覆盖该实例，不证明片段完备判定。／Degenerate triangles, zero denominators,
  undeclared construction branches and inputs outside the fixed syntax are rejected. A successful finite
  verification covers that instance only and does not prove complete fragment decision.
sources:
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, v0.1@2026-12-07 §1—§8 §2 T07, §3.7 and §4.3
- PROJECT 方法目录·Method Catalog, R6-v0.1@2026-12-07 B3-M-05/B3-M-07 exact construction and failure records
- PROJECT 测绘·Survey, RCF junction and local-fragment boundary
evidence:
- 未来 L3 候选规格／FUTURE_L3_CANDIDATE_SPEC
- 有限精确半代数验证／FINITE_COMPUTED local exact semi-algebraic verification
- 尚无通用量词消去实现／NO_GENERAL_QUANTIFIER_ELIMINATION
dependencies:
- T07-O01
- T07-O03
- B3-M-07
- T02-O06
dedup_key: (problem; Future RCF/L3 candidate specification for a fixed finite semi-algebraic construction
  fragment; fixed R8 scope; checked 2026-12-08)
verification:
- B3-DM-83
- B3-DM-84
- B3-DM-85
non_entailments: 不宣布通用 RCF 可判定性实现；不把有限实例验证升级为所有合法句子的 soundness／completeness；不把 C2 正文重包装为 B3 成果／no implementation
  of general RCF decidability is announced; finite exact verification is not promoted to soundness/completeness
  for all legal sentences; C2 material is not repackaged as a B3 result
revision: R8-v0.1@2026-12-08；NEW_PROBLEM，状态更新须追加日期／NEW_PROBLEM; status updates append a checking date
problem:
  checked_at: '2026-12-08'
  search_scope: '核查范围：R1 T07 边界、R6 精确构造／失效记录与测绘的 RCF 接轨说明；2026-12-08 只执行固定有理坐标例，未调用外部求解器。／Scope checked:
    the R1 T07 boundary, R6 exact-construction/failure records and the Survey RCF junction; only the fixed
    rational-coordinate example was executed on 2026-12-08, without an external solver.'
  attempted_paths:
  - 以精确有理算术验证三角形非退化及 O 在 AB、AC 两条垂直平分线上／verified triangle nondegeneracy and that O lies on both perpendicular
    bisectors of AB and AC using exact rational arithmetic
  - 独立计算 O 到 A,B,C 的平方距离均为 5／independently computed squared distances from O to A,B,C as 5
  - 检查零分母与退化输入会被拒绝，并审计规格没有调用通用量词消去／checked rejection of zero denominators and degenerate inputs, and audited
    that the specification invokes no general quantifier elimination
  failure_reasons:
  - 有限验证程序若未证明终止、可靠性与覆盖范围，不能称为该片段的完备判定器／a finite verifier without termination, soundness and coverage
    proofs cannot be called a complete decision procedure for the fragment
  - “实闭域可判定”这一外部一般背景不能替代本轮固定语法、算法和复杂度／覆盖证明／the general external background that real closed fields are
    decidable cannot replace a fixed syntax, algorithm and complexity/coverage proof in this round
  known_partial_results:
  - 固定实例的非退化、垂直平分线和等距条件均精确成立／nondegeneracy, perpendicular-bisector and equal-distance conditions hold
    exactly in the fixed example
  - 未来片段的输入语法、拒绝条件与覆盖证明责任已登记，算法本体未提供／input syntax, rejection conditions and coverage-proof obligations
    for the future fragment are registered, but no algorithm is supplied
  future_l3_spec:
    signature: '输入 (P,Φ)：P 为固定有限精确构造程序，Φ 为有理系数量词自由多项式符号条件；输出精确真／假／拒绝及证书／input (P,Φ): P is a fixed finite
      exact construction program and Φ a quantifier-free polynomial sign condition over rational coefficients;
      output exact true/false/reject with a certificate'
    model_class: 固定有限半代数构造片段，不是通用 RCF／FIXED_FINITE_SEMIALGEBRAIC_CONSTRUCTION_FRAGMENT; not general RCF
    formula_fragment: 有限多项式原子 =,≠,>,≥ 及其布尔组合；示例为 cross(B-A,C-A)≠0、两个垂直平分线点积=0、三个平方距离相等／finitely many polynomial
      atoms =,≠,>,≥ and Boolean combinations; the example uses cross(B-A,C-A)≠0, two perpendicular-bisector
      dot products=0 and three equal squared distances
    required_algorithm: 未来须明确是验证器还是判定器，给出精确解析、构造定义域检查、终止与 soundness；若称完备判定还须 completeness／a future specification
      must identify a verifier or decider and provide exact parsing, construction-domain checks, termination
      and soundness; completeness is additionally required for a claimed complete decider
    coverage_requirement: 须覆盖固定语法内全部合法 (P,Φ) 与退化分支；单一有理实例只验证示例／coverage must include every admissible
      (P,Φ) and degenerate branch in the fixed syntax; one rational instance verifies only the example
```

### 7. Failure Paths and the R9 Interface

| Trigger | Mandatory treatment | Interface |
|---|---|---|
| “Open” lacks source scope or date | Reject as a formal problem card | R1 §4.3; Q01 |
| Dynamic entry lacks an access date | Do not use it as a current database fact | Q02; B3-DM-77 |
| Floating residual is near zero | Register only a numerical candidate and adjudicate exactly | Q03; B3-DM-78 |
| Zero set, parameter image and principal domain are conflated | Prove substitution, two-way correspondence and degenerate branches separately | Q04—Q06; B3-DM-79—81 |
| Center function lacks D, h, denominators or branches | Reject the incomplete signature before adjudication | Q07; B3-DM-82 |
| Finite semi-algebraic verification is called general quantifier elimination | Refuse the upgrade; require termination, soundness, coverage and completeness proofs | Q08; B3-DM-83 |
| R7 group-certificate links are presented as R8 card-level execution | Actually execute five dimensions for each of eight cards: forty cells | B3-DM-84—85 |
| The classical antipedal naming gap is silently removed | Restore B3-R7-C119 and block silent R9 rating | Q01; R9 |

R8 verification identifiers are `B3-DM-76—85`. `B3-DM-76—83` replay the core path of each of the eight cards, `B3-DM-84` audits the eight cards, nineteen candidates, statuses, source dates, dependencies and boundaries, and `B3-DM-85` actually executes five dimensions for every card: exact statement, source date, attempted-path replay, partial-result replay and non-entailment guard, for forty cells in total. No `PLANNED` cell may silently count as `EXECUTED` in the final ledger; actual results appear in the [*R8 Verification Record*](验证·Verification/B3-R8验证记录·Verification%20Record.md).

R9 must still decide whether R8 satisfies the tutorial chain and R7 scoped-L1 candidate conditions, whether omissions or duplicate names remain, whether every open status retains sources and a date, whether the two future L3 specifications have been misread as implemented algorithms, and whether `B3-R7-C119` can be resolved or must continue to block a rating. R8 stops after text-layer and verification-layer acceptance, layered packaging and actual restoration reverification; it does not enter R9.
