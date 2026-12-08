# B3 全书复核与边界固化·Whole-Book Review and Boundary Consolidation

> 版本：R9-v0.1；复核日期：2026-12-08；授权：“执行 B3 第 9 轮”。  
> 裁决：**原 R7 申请口径的限定范围 L1 拒绝；R2—R8 指定教程链的限定范围 L2 授予，附加 `B3-CAL-05` 有效阅读接口；L3、L4 不予裁决。**  
> 本裁决以全部复核门和五十六份正典负载的实际还原复验通过为生效条件；任何最终门失败即自动撤回。历史文件不静默改写，本地验收不等于 GitHub 已同步。  
> Version R9-v0.1; reviewed 8 December 2026; authorization: “Execute B3 Round 9.”  
> Decision: **scoped L1 under the original R7 request is refused; scoped L2 is awarded only to the designated R2—R8 tutorial chain, with `B3-CAL-05` as an effective reading interface; L3 and L4 are not adjudicated.**  
> This decision takes effect only after every review gate and the actual restoration reverification of all fifty-six canonical payloads passes; any failed final gate withdraws it automatically. Historical files are not silently rewritten, and local acceptance does not mean GitHub synchronization.

## 中文版

### 0. 审查对象、证据口径与裁决摘要

本轮执行[《施工规划》](施工规划·Construction%20Plan.md)的 R9 闸门和[《语料冻结与卡片规范》](语料冻结与卡片规范·Corpus%20Freeze%20and%20Card%20Schemas.md)的 R9 接口。复核对象不是文件数量，而是定义、定理、方法、习题、对象与问题卡、来源、程序、双语结构、链接及实际还原文本之间能否形成一致证据链。一般证明、精确符号证书、有限计算、数值实验、数据库断言和冻结来源缺口继续分账。

| 级别 | R9 裁决 | 精确理由与范围 |
|---|---|---|
| 限定范围 L1 | **拒绝原申请口径** | `B3-R7-C119` 仍是 `PENDING_EQUIVALENCE`，冻结文件未提供经典反垂足命名的一般定义及等价核证；覆盖、去重、依赖和失效路径因此不能全部宣告闭合 |
| 限定范围 L2 | **授予指定教程链** | R2—R8 的公理—定理—方法—习题—研究边界链经全量复核可审计；`B3-CAL-05` 是有效阅读接口，未决外部命名被明示为边界 |
| 局部 L3 | **不予裁决** | 两个 RCF 条目仍只是 `FUTURE_L3_CANDIDATE_SPEC`，没有通用算法和覆盖全部合法句子的证明 |
| L4 | **不予裁决** | 动态数据库、未冻结文献和公开问题不因教程完成而清零 |

L1 与 L2 不是同一对象上的高低分数。L1 被拒绝不阻止一个明示边界的教程链取得限定 L2；限定 L2 也绝不反向补全 L1 所缺的冻结来源定义与去重裁决。

### 1. 逐章审查矩阵

下表的公式数与表格数均为每种语言各自独立解析所得，不以搜索 `$$` 代替公式识别。十二份既有正文合计每语 1662 个公式节点、44 张表格；所有公式多重集、表格形状和代码块在中英文之间一致。卡片数只计正式 YAML 卡，不把公理接口或局部引理伪计为正式卡。

| 正文 | 正式卡 | 双语习题 | 每语公式节点 | 每语表格 | 从头程序与 R9 审查 |
|---|---:|---:|---:|---:|---|
| [《测绘》](测绘·Survey.md) | 0 | 0 | 9 | 2 | 历史底稿保护；双语、链接与旧状态复核 |
| [《专著与原始文献》](专著与原始文献·Monographs%20and%20Primary%20Sources.md) | 0 | 0 | 2 | 2 | 核读等级、版本、页码及 `PENDING` 保持复核 |
| [《施工规划》](施工规划·Construction%20Plan.md) | 0 | 0 | 10 | 2 | 九轮范围、评级闸门和停止线复核 |
| [《施工校准与勘误》](施工校准与勘误·Construction%20Calibration%20and%20Corrections.md) | 0 | 0 | 23 | 4 | `B3-CAL-01—04` 与坐标退化纪律复核 |
| [《语料冻结与卡片规范》](语料冻结与卡片规范·Corpus%20Freeze%20and%20Card%20Schemas.md) | 0 | 0 | 46 | 5 | 六个来源、封闭种子、去重与失效规则复核 |
| [《公理与定义》](公理与定义·Axioms%20and%20Definitions.md) | 0 | 0 | 261 | 5 | `B3-AX-01—10`；`B3-DM-14—28` |
| [《核心定理 I》](核心定理%20I·Core%20Theorems%20I.md) | 7 | 7 | 240 | 2 | `B3-DM-29—36`；`B3-EX-01—07` |
| [《核心定理 II》](核心定理%20II·Core%20Theorems%20II.md) | 4 | 4 | 338 | 4 | `B3-DM-37—44`；`B3-EX-08—11` |
| [《核心定理 III》](核心定理%20III·Core%20Theorems%20III.md) | 6 | 6 | 430 | 2 | `B3-DM-45—52`；`B3-EX-12—17` |
| [《方法目录》](方法目录·Method%20Catalog.md) | 8 | 8 | 303 | 4 | `B3-DM-53—60`；`B3-EX-18—25` |
| [《三角形谱系与对象卡》](三角形谱系与对象卡·Triangle%20Genealogy%20and%20Object%20Cards.md) | 77 | 0 | 0 | 6 | `B3-DM-61—75`；覆盖、别名、拆分与退化矩阵 |
| [《问题图谱与研究边界》](问题图谱与研究边界·Problem%20Map%20and%20Research%20Boundaries.md) | 8 | 0 | 0 | 6 | `B3-DM-76—85`；日期、开放状态和未来规格 |

本文件自身的双语结构、表格、标识符、链接和机器台账由 `B3-DM-87` 另行复核。所有本地链接均实际解析到正典树内文件；外部 URL 只作既有书目回指，本轮没有以网络刷新扩大冻结语料。

### 2. 覆盖、去重、依赖与失效路径

R7 的 119 个候选逐项保留原裁决，R8 的 19 个问题候选和 11 项边界记录也保持原状。没有把旧 `PENDING` 改成 `PASSAGES`，也没有为凑足闭合而删除来源缺口。

| 审查对象 | 独立重算 | R9 处置 |
|---|---|---|
| R7 候选 | `NEW` 77、`ALIAS_OF` 22、`SPLIT_FROM` 3、`OUT_OF_SCOPE` 16、`PENDING_EQUIVALENCE` 1 | 77 个 `NEW` 目标与 77 张对象主卡一一对应；`B3-R7-C119` 继续单列 |
| 正式卡 | 共 110：OBJECT 77、THEOREM 17、METHOD 8、PROBLEM 8 | 公共字段、双语 YAML、编号和 JSON 回指一致；无重复 `dedup_key` |
| 别名与关系 | R7 别名索引 205 项、条件关系 9 项；带日期 ETC 别名 14 项 | 目标均可解析；数据库访问日期保持 2026-12-07 |
| 全部卡依赖 | 411 条依赖记录，其中 217 条为正式卡到正式卡；对象到对象边 103 条 | 正式卡图无循环、无自环；其余目标回指公理、校准、来源、候选或所在文档的局部引理 |
| R7 退化矩阵 | `EXECUTED` 382、`NOT_APPLICABLE` 157、合计 539 | 每个执行单元重新运行；不适用单元保留结构性双语理由 |
| R8 问题矩阵 | `EXECUTED` 40、`PLANNED` 0、合计 40 | 八卡五维全部重新执行，不用链接冒充运行 |

`B3-AX-01—10` 是有效定义接口，不能因它们不是 YAML 正式卡而报为缺失。`Lemma 3.1` 等名称采用所在文档的局部命名空间；不同章节的同名引理不得合并成一个全局节点。全部局部引理均能在相应文档的中英文正文中定位。

77 张对象卡内部没有重复中英文标题。全部 110 张卡中唯一的跨类型同名是 `Euler 线／Euler line`：定理卡 `B3-THM-05` 陈述外心、重心、垂心的关系，对象卡 `T02-O27` 登记该直线对象。二者类型、编号和去重键不同，不作对象重名合并，也不需要新增勘误。

### 3. 习题与程序的实际重放

[《R9 习题独立重放》](验证·Verification/B3-R9习题独立重放·Independent%20Exercise%20Replay.py)从题目输入重新计算，而不是读取印刷答案作为预期值。[《R9 全书复核证书》](验证·Verification/B3-R9全书复核证书·Whole-Book%20Review%20Certificates.py)独立检查章节、卡片、依赖、来源、勘误和评级边界。AST 语法解析与从头实际运行分别记录。

| 轮次 | 从头执行范围 | R9 最终复核结果 |
|---|---|---|
| R1 | `B3-DM-01—13` | 13 项坐标与退化检查通过 |
| R2 | `B3-DM-14—28` | 15 项符号与构造检查通过 |
| R3 | `B3-DM-29—36` | 8 项定理与特殊分案检查通过 |
| R4 | `B3-DM-37—44` | 8 项中心与相切检查通过 |
| R5 | `B3-DM-45—52` | 8 项派生、共轭与参数检查通过 |
| R6 | `B3-DM-53—60` | 8 项方法与失效检查通过；数值候选与精确裁决分账 |
| R7 | `B3-DM-61—75` | 十四项组证书及 539 个逐卡单元通过 |
| R8 | `B3-DM-76—85` | 九项核心证书及 40 个问题单元通过 |
| R9 | `B3-DM-86—87` | 25 道习题独立重放及全书复核证书通过 |

二十五道习题的中文题、英文题、中文解答和英文解答均齐全。独立重放覆盖中线与有向分比、圆幂与根轴、Euler 与九点圆、Simson、Gergonne／Nagel／Feuerbach、派生三角形、共轭、Brocard、Kiepert、反演和精确证书协议。零三元组、零坐标和、零分母、浮点输入、顶点回代以及数值近零但精确非零均触发预期拒绝或分账，没有为保留旧答案而删除反例。

`B3-DM-86` 的精确见证支持题解，但不冒充 R2—R8 的一般证明；`B3-DM-87` 的机器一致性检查也不替代正文中的证明审读。完整输出与中间失败处置见[《R9 验证记录》](验证·Verification/B3-R9验证记录·Verification%20Record.md)。

### 4. 文献、动态状态与 `B3-R7-C119`

本轮只回查已经冻结的项目记录和同一份冻结 Yiu 文件，不新增第七个来源，也不以常识补写外部定义。[《C119 来源审计》](验证·Verification/B3-R9-C119来源审计.json)保存可复验的哈希、页数、提取口径和术语计数。

| 来源或证据 | R9 实际复核 | 保留边界 |
|---|---|---|
| `B3-S01` | 冻结 PDF 的 SHA256 为 `3fd970c3a7cabb180fd187df466f7463164e7a1746aae28e646eaaaaa20215fa`；160 页；默认全文提取 187927 字符 | `antipedal`、`anti-pedal`、`anti–pedal`、`anti—pedal` 均为 0；`pedal` 为 60。只证明该冻结文件未给出所需经典命名定义 |
| `B3-S02` | 保留 2026-12-07 的 Part 1 明示段落和 X(1)—X(18) 映射 | 不刷新网页，不固定永久中心总数，不覆盖 X(19) 起或长关系表 |
| `B3-S03—B3-S06` | 保持 `CHECK_ONLY`／`META` 的冻结角色 | 不凭题名、重印或出版页码增加对象、证明和核读等级 |
| 旧 `PENDING` | Gallatly、Mackay 与 *Forum Geometricorum* 的历史候选状态保持 | 无新证据时不升级为 `PASSAGES` |
| 项目内证明与程序 | R2—R8 正文、台账与 `B3-DM-01—85` 全部回查 | 项目内 `PROVED_HERE` 不等于外部来源完整性或数据库独立证明 |

`B3-R7-C119` 的原 R9 指令是：给出精确一般等价和可审计的冻结来源定义，否则拒绝限定范围 L1。本轮没有取得前两项证据，故执行后一分支。该结论不是“外部世界没有反垂足定义”，也不是“任意点上项目构造与经典构造已经证明不同”。

`T04-O03` 继续保留项目暂用反垂足构造；`B3-AX-08` 和 `B3-THM-12` 对其定义域、射影非退化条件及 `P=O` 时与切线三角形的等价仍然有效。这个特例不解决任意 `P` 的外部经典命名等价。限定 L2 承认的是这些明示构造与边界在教程链中的可审计性，而不是把它们改名为已经核证的经典对象。

### 5. 追加勘误 `B3-CAL-05`：Q06 汇总表回指

历史 R8 文件保持原字节。下表规定读者和机器在 R9 之后采用的有效解释，不把新勘误伪装成旧轮次已经完成的修改。

| 勘误要素 | 登记内容 |
|---|---|
| 原陈述 | 《问题图谱与研究边界》中英文 §3 汇总表的 `B3-Q-06` 依赖写为 `T06-O04, T05-O01, T03-O03, B3-THM-13` |
| 修改原因 | 同卡双语 YAML 与 JSON 的第三项均为 `T03-O01`；公式 `pyz+qzx+rxy=0` 与 `I[x:y:z]=[a²/x:b²/y:c²/z]` 使用齐次重心坐标。`T03-O01` 是该接口，`T03-O03` 是齐次三线坐标 |
| 有效修正 | 仅把汇总表第三项解释为 `T03-O01`；其余三项、公式、证明和机器卡片不变 |
| 影响卡片 | `B3-Q-06` 的人类可读汇总回指及 R8 验证记录中相关“改为”措辞的阅读口径；未发现公式证明因此失效 |
| 重跑测试 | `B3-DM-81`、`B3-DM-85`、`B3-DM-87`；新增“中文汇总表—英文汇总表—YAML—JSON”四方一致性检查 |
| 新证据状态 | `APPEND_ONLY_CORRECTION_ACTIVE`；R8 历史哈希不变，R9 有效阅读接口与机器卡片一致 |

R8 验证记录所说 Q06“改为 `T03-O01`”准确描述机器卡片的最终状态，但不表示汇总表旧行已被回写；本勘误明确补上这一阅读缺口。除这一处已登记回指外，其余七张问题卡的中英文汇总依赖与机器卡片逐项一致。机器台账见[《R9 全书复核台账》](验证·Verification/B3-R9全书复核台账.json)。

### 6. 限定 L2 的授予范围与不可推出项

限定 L2 授予的是 R2—R8 已形成、R9 已复核的教程链：公理和定义可回指，定理证明与特殊分案相衔接，方法带失效分析，二十五组双语习题有解答和独立重放，对象及问题卡有依赖与边界，研究候选不被冒称为完成定理。`B3-CAL-05` 是该链的正式阅读接口。

| 不得推出的结论 | 固化边界 |
|---|---|
| “已经取得限定 L1” | 不成立；`B3-R7-C119` 未解决，原申请口径被明确拒绝 |
| “项目暂用构造就是已核证的经典 antipedal triangle” | 不成立；只保留项目内定义及明示的 `P=O` 特例 |
| “ETC 已有永久总数，或 X(19) 起已经覆盖” | 不成立；只保留带日期的 X(1)—X(18) 快照和排除记录 |
| “任意三次曲线、全部特殊圆锥曲线或包络已经分类” | 不成立；只保留 T06 的有限接口和已证命题 |
| “Q07、Q08 已给出通用 RCF 算法或可判定性定理” | 不成立；两者仍为 `FUTURE_L3_CANDIDATE_SPEC` |
| “有限计算、数值近零或数据库收录等于一般证明” | 不成立；证据类型继续分账，精确升级需要独立证书或严格论证 |
| “L2 自动推出局部 L3 或 L4” | 不成立；本轮不裁决 L3、L4，也不启动新增研究 |

限定 L2 是范围明确的教程闭合，不是现代三角形几何全领域闭合，不是冻结文献已经逐页通读，也不是所有外部命名、动态条目和公开问题已经解决。

### 7. 分层完整交付、实际还原与停止线

R1—R8 的 48 份正典负载逐字节保持不变；R9 新增本正文、验证记录、两组证书、全书复核台账、C119 来源审计、交付验收和文件清单，共 8 份。完整还原范围为 56 份：13 份正文与 43 份验证负载。

| 分层包 | 短路径根 | 包内正典数量 | 还原位置 |
|---|---|---:|---|
| 正文层 | `B3-R9-T/` | 13 | 十三份 Markdown 放入 B3 根目录 |
| 验证层 | `B3-R9-V/` | 42 | 除 R9 文件清单外的全部验证负载放入 `验证·Verification/` |
| 总账层 | `B3-R9-L/` | 1 | `B3-R9文件清单.json` 放入 `验证·Verification/` |

三层合并且仅合并为上述 56 份正典文件，不依赖先前增量包。还原本体后，在 B3 根目录以 `python3 -B` 运行[《R9 交付验收》](验证·Verification/B3-R9交付验收·Delivery%20Acceptance.py)，并以 `--b3-root` 指向还原本体。验收分开检查 AST、历史哈希、全部 `B3-DM-01—87` 实际运行、清单、缓存、范围和评级边界；ZIP 另做 CRC、UTF-8 路径和逐字节比较。[《R9 文件清单》](验证·Verification/B3-R9文件清单.json)记录每一份负载的大小、SHA256、层级和还原角色。

完成实际解压、逐字节比较和还原树复验后，本轮停止：不自动进入 B6，不施工其他分支，不新增研究，不回写 GitHub，也不把本地生成等同于云端同步。持续安全约束为：“没有新增凭据、秘密文件、敏感数据操作或其他安全授权。”

## English Version

### 0. Objects Reviewed, Evidence Discipline and Decision Summary

This round executes the R9 gate in the [*Construction Plan*](施工规划·Construction%20Plan.md) and the R9 interface in the [*Corpus Freeze and Card Schemas*](语料冻结与卡片规范·Corpus%20Freeze%20and%20Card%20Schemas.md). The object of review is not the file count, but whether definitions, theorems, methods, exercises, object and problem cards, sources, programs, bilingual structure, links and the actually restored text form one consistent evidence chain. General proofs, exact symbolic certificates, finite computations, numerical experiments, database assertions and frozen-source gaps remain separate accounts.

| Level | R9 decision | Exact reason and scope |
|---|---|---|
| Scoped L1 | **Original request refused** | `B3-R7-C119` remains `PENDING_EQUIVALENCE`; the frozen file supplies neither a general definition of the classical antipedal name nor an audited equivalence, so coverage, deduplication, dependencies and failure paths cannot all be declared closed |
| Scoped L2 | **Awarded to the designated tutorial chain** | The R2—R8 axiom–theorem–method–exercise–research-boundary chain is auditable after full review; `B3-CAL-05` is an effective reading interface and the unresolved external naming is an express boundary |
| Local L3 | **Not adjudicated** | The two RCF entries remain `FUTURE_L3_CANDIDATE_SPEC`; neither a general algorithm nor coverage of all legal sentences is proved |
| L4 | **Not adjudicated** | Tutorial completion does not clear dynamic databases, unfrozen literature or open problems |

L1 and L2 are not higher and lower scores on the same object. Refusing L1 does not prevent a tutorial chain with express boundaries from receiving scoped L2; scoped L2 never supplies the frozen-source definition and deduplication decision missing from L1.

### 1. Chapter-by-chapter Review Matrix

Formula and table counts below are independently parsed for each language; searching for `$$` is not used as formula recognition. The twelve existing treatises contain 1662 formula nodes and 44 tables per language in total. Formula multisets, table shapes and code blocks agree between Chinese and English. Card counts include formal YAML cards only; axiom interfaces and local lemmas are not falsely counted as formal cards.

| Treatise | Formal cards | Bilingual exercises | Formula nodes per language | Tables per language | Fresh programs and R9 review |
|---|---:|---:|---:|---:|---|
| [*Survey*](测绘·Survey.md) | 0 | 0 | 9 | 2 | Historical-baseline protection; bilingual, link and legacy-status review |
| [*Monographs and Primary Sources*](专著与原始文献·Monographs%20and%20Primary%20Sources.md) | 0 | 0 | 2 | 2 | Reading levels, editions, pages and preservation of `PENDING` |
| [*Construction Plan*](施工规划·Construction%20Plan.md) | 0 | 0 | 10 | 2 | Nine-round scope, rating gate and stop line |
| [*Construction Calibration and Corrections*](施工校准与勘误·Construction%20Calibration%20and%20Corrections.md) | 0 | 0 | 23 | 4 | `B3-CAL-01—04` and coordinate/degeneracy discipline |
| [*Corpus Freeze and Card Schemas*](语料冻结与卡片规范·Corpus%20Freeze%20and%20Card%20Schemas.md) | 0 | 0 | 46 | 5 | Six sources, closed seeds, deduplication and failure rules |
| [*Axioms and Definitions*](公理与定义·Axioms%20and%20Definitions.md) | 0 | 0 | 261 | 5 | `B3-AX-01—10`; `B3-DM-14—28` |
| [*Core Theorems I*](核心定理%20I·Core%20Theorems%20I.md) | 7 | 7 | 240 | 2 | `B3-DM-29—36`; `B3-EX-01—07` |
| [*Core Theorems II*](核心定理%20II·Core%20Theorems%20II.md) | 4 | 4 | 338 | 4 | `B3-DM-37—44`; `B3-EX-08—11` |
| [*Core Theorems III*](核心定理%20III·Core%20Theorems%20III.md) | 6 | 6 | 430 | 2 | `B3-DM-45—52`; `B3-EX-12—17` |
| [*Method Catalog*](方法目录·Method%20Catalog.md) | 8 | 8 | 303 | 4 | `B3-DM-53—60`; `B3-EX-18—25` |
| [*Triangle Genealogy and Object Cards*](三角形谱系与对象卡·Triangle%20Genealogy%20and%20Object%20Cards.md) | 77 | 0 | 0 | 6 | `B3-DM-61—75`; coverage, aliases, splits and degeneracy matrix |
| [*Problem Map and Research Boundaries*](问题图谱与研究边界·Problem%20Map%20and%20Research%20Boundaries.md) | 8 | 0 | 0 | 6 | `B3-DM-76—85`; dates, open status and future specifications |

`B3-DM-87` separately reviews this document's bilingual structure, tables, identifiers, links and machine ledger. Every local link resolves to a file inside the canonical tree. External URLs remain existing bibliography back-references; no web refresh expands the frozen corpus in this round.

### 2. Coverage, Deduplication, Dependencies and Failure Paths

The original dispositions of all 119 R7 candidates are retained, as are the 19 R8 problem candidates and 11 boundary records. No old `PENDING` is converted into `PASSAGES`, and no source gap is deleted to manufacture closure.

| Reviewed object | Independent recomputation | R9 disposition |
|---|---|---|
| R7 candidates | `NEW` 77, `ALIAS_OF` 22, `SPLIT_FROM` 3, `OUT_OF_SCOPE` 16, `PENDING_EQUIVALENCE` 1 | The 77 `NEW` targets biject to the 77 principal object cards; `B3-R7-C119` remains separate |
| Formal cards | 110 total: OBJECT 77, THEOREM 17, METHOD 8, PROBLEM 8 | Common fields, bilingual YAML, identifiers and JSON back-references agree; no `dedup_key` is duplicated |
| Aliases and relations | 205 R7 alias-index entries, 9 conditional relations and 14 dated ETC aliases | Every target resolves; the database access date remains 2026-12-07 |
| All card dependencies | 411 dependency records, including 217 formal-card-to-formal-card edges and 103 object-to-object edges | The formal-card graph is acyclic and has no self-loop; other targets refer to axioms, calibrations, sources, candidates or local lemmas in the containing document |
| R7 degeneracy matrix | `EXECUTED` 382, `NOT_APPLICABLE` 157, total 539 | Every executed cell is rerun; structural bilingual reasons for inapplicable cells remain |
| R8 problem matrix | `EXECUTED` 40, `PLANNED` 0, total 40 | All five dimensions of all eight cards actually execute; links do not impersonate execution |

`B3-AX-01—10` are valid definition interfaces and cannot be reported missing merely because they are not formal YAML cards. Names such as `Lemma 3.1` use the local namespace of the containing document; identically named lemmas in different chapters are not merged into one global node. Every local lemma is located in both languages of its corresponding document.

The 77 object cards have no duplicate Chinese or English titles. The only cross-kind title reuse among all 110 cards is `Euler 线／Euler line`: theorem card `B3-THM-05` states the relation among circumcenter, centroid and orthocenter, while object card `T02-O27` registers the line itself. Their kinds, identifiers and deduplication keys differ; this is not object-level duplication and requires no new correction.

### 3. Actual Replay of Exercises and Programs

The [*R9 Independent Exercise Replay*](验证·Verification/B3-R9习题独立重放·Independent%20Exercise%20Replay.py) recomputes from exercise inputs rather than reading printed answers as expected values. The [*R9 Whole-Book Review Certificates*](验证·Verification/B3-R9全书复核证书·Whole-Book%20Review%20Certificates.py) independently check chapters, cards, dependencies, sources, the correction and rating boundaries. AST parsing and fresh execution are recorded separately.

| Round | Fresh execution scope | Final R9 review result |
|---|---|---|
| R1 | `B3-DM-01—13` | Thirteen coordinate and degeneracy checks pass |
| R2 | `B3-DM-14—28` | Fifteen symbolic and construction checks pass |
| R3 | `B3-DM-29—36` | Eight theorem and special-case checks pass |
| R4 | `B3-DM-37—44` | Eight center and tangency checks pass |
| R5 | `B3-DM-45—52` | Eight derived-construction, conjugacy and parameter checks pass |
| R6 | `B3-DM-53—60` | Eight method and failure checks pass; numerical candidates and exact adjudication remain separate |
| R7 | `B3-DM-61—75` | Fourteen family certificates and 539 card-level cells pass |
| R8 | `B3-DM-76—85` | Nine core certificates and forty problem-level cells pass |
| R9 | `B3-DM-86—87` | Twenty-five independent exercise replays and the whole-book review certificate pass |

All twenty-five exercises have a Chinese statement, English statement, Chinese solution and English solution. Independent replay covers medians and directed ratios, circle power and radical axes, Euler and nine-point circles, Simson, Gergonne/Nagel/Feuerbach, derived triangles, conjugacies, Brocard, Kiepert, inversion and exact-certificate protocols. Zero triples, zero coordinate sums, zero denominators, floating input, vertex reinsertion and numerical near-zero with exact nonzero residual all trigger their expected rejection or evidence separation. No counterexample is deleted to preserve an old answer.

Exact witnesses in `B3-DM-86` support the solutions but do not impersonate the general proofs in R2—R8; machine consistency in `B3-DM-87` does not replace proof reading in the treatises. See the [*R9 Verification Record*](验证·Verification/B3-R9验证记录·Verification%20Record.md) for complete output and treatment of intermediate failures.

### 4. Sources, Dynamic Status and `B3-R7-C119`

This round rechecks only frozen project records and the same frozen Yiu file. It adds no seventh source and does not reconstruct an external definition from common knowledge. The [*C119 Source Audit*](验证·Verification/B3-R9-C119来源审计.json) stores the reverifiable hash, page count, extraction convention and terminology counts.

| Source or evidence | Actual R9 review | Boundary retained |
|---|---|---|
| `B3-S01` | Frozen PDF SHA256 `3fd970c3a7cabb180fd187df466f7463164e7a1746aae28e646eaaaaa20215fa`; 160 pages; 187927 characters in default full-text extraction | `antipedal`, `anti-pedal`, `anti–pedal` and `anti—pedal` each occur 0 times; `pedal` occurs 60 times. This establishes only the absence of the required classical naming definition in the frozen file |
| `B3-S02` | The identified Part 1 passages and X(1)—X(18) mappings dated 2026-12-07 remain | No web refresh, permanent center total, coverage of X(19) onward or long relation lists |
| `B3-S03—B3-S06` | Frozen `CHECK_ONLY`/`META` roles remain | No object, proof or reading level is added from a title, reprint or publication page range |
| Old `PENDING` | Historical candidate statuses for Gallatly, Mackay and *Forum Geometricorum* remain | No promotion to `PASSAGES` without new evidence |
| Project proofs and programs | R2—R8 treatises, ledgers and `B3-DM-01—85` are all rechecked | Project-internal `PROVED_HERE` is neither external-source completeness nor an independent database proof |

The original R9 instruction for `B3-R7-C119` was to provide an exact general equivalence and an auditable frozen-source definition, or refuse scoped L1. This round obtains neither item of evidence and therefore executes the latter branch. The conclusion neither says that the outside world has no definition of an antipedal triangle nor proves that the project construction differs from the classical construction at every point.

`T04-O03` remains the project's provisionally named antipedal construction. Its domain, projective nondegeneracy condition and equivalence to the tangential triangle at `P=O` in `B3-AX-08` and `B3-THM-12` remain valid. That special case does not settle the external classical naming equivalence for arbitrary `P`. Scoped L2 recognizes the auditability of these express constructions and boundaries within the tutorial chain; it does not rename them as verified classical objects.

### 5. Append-only Correction `B3-CAL-05`: Q06 Summary-table Back-reference

Historical R8 files retain their original bytes. The following table defines the effective interpretation for readers and machines after R9; it does not pretend that the new correction was already applied in an older round.

| Correction element | Registered content |
|---|---|
| Original statement | In both Chinese and English §3 summary tables of the *Problem Map and Research Boundaries*, the `B3-Q-06` dependencies read `T06-O04, T05-O01, T03-O03, B3-THM-13` |
| Reason for correction | The third dependency in both bilingual YAML and JSON is `T03-O01`; the formulas `pyz+qzx+rxy=0` and `I[x:y:z]=[a²/x:b²/y:c²/z]` use homogeneous barycentric coordinates. `T03-O01` is that interface, whereas `T03-O03` is homogeneous trilinear coordinates |
| Effective correction | Interpret only the third summary-table item as `T03-O01`; the other three items, formulas, proof and machine card are unchanged |
| Affected card | The human-readable summary back-reference of `B3-Q-06` and the reading of the related “changed” wording in the R8 verification record; no formula proof has been found to fail as a result |
| Tests rerun | `B3-DM-81`, `B3-DM-85`, `B3-DM-87`; a new four-way Chinese-summary/English-summary/YAML/JSON consistency check |
| New evidence state | `APPEND_ONLY_CORRECTION_ACTIVE`; R8 historical hashes are unchanged and the R9 effective reading interface agrees with the machine card |

The R8 verification record's statement that Q06 was “changed to `T03-O01`” accurately describes the final machine card, but does not mean that the old summary-table row was rewritten. This correction expressly closes that reading gap. Apart from this registered back-reference, the Chinese and English summary dependencies of the other seven problem cards agree item by item with their machine cards. See the [*R9 Whole-Book Review Ledger*](验证·Verification/B3-R9全书复核台账.json).

### 6. Scope of the Scoped-L2 Award and Non-entailments

Scoped L2 is awarded to the R2—R8 tutorial chain reviewed in R9: axioms and definitions are traceable, theorem proofs connect to special cases, methods include failure analyses, twenty-five bilingual exercises have solutions and independent replays, object and problem cards carry dependencies and boundaries, and research candidates are not misrepresented as finished theorems. `B3-CAL-05` is a formal reading interface of that chain.

| Forbidden conclusion | Consolidated boundary |
|---|---|
| “Scoped L1 has been achieved” | False; `B3-R7-C119` is unresolved and the original request is expressly refused |
| “The project's provisional construction is a verified classical antipedal triangle” | False; only the project-internal definition and the express `P=O` special case remain |
| “ETC has a permanent total, or X(19) onward has been covered” | False; only the dated X(1)—X(18) snapshot and exclusion records remain |
| “Arbitrary cubics, every special conic or every envelope has been classified” | False; only the finite T06 interfaces and proved propositions remain |
| “Q07 and Q08 provide a general RCF algorithm or decidability theorem” | False; both remain `FUTURE_L3_CANDIDATE_SPEC` |
| “Finite computation, numerical near-zero or database inclusion equals a general proof” | False; evidence types remain separate, and exact upgrading requires an independent certificate or rigorous argument |
| “L2 automatically entails local L3 or L4” | False; this round adjudicates neither L3 nor L4 and starts no new research |

Scoped L2 is closure of an expressly bounded tutorial, not closure of modern triangle geometry, page-by-page reading of all frozen literature, or resolution of every external name, dynamic entry and open problem.

### 7. Layered Complete Delivery, Actual Restoration and Stop Line

All 48 R1—R8 canonical payloads remain byte-for-byte unchanged. R9 adds eight files: this treatise, a verification record, two certificate programs, the whole-book review ledger, the C119 source audit, delivery acceptance and the file manifest. The complete restoration scope contains 56 payloads: 13 treatises and 43 verification payloads.

| Layer package | Short archive root | Canonical files in package | Restoration destination |
|---|---|---:|---|
| Text layer | `B3-R9-T/` | 13 | Place the thirteen Markdown files in the B3 root |
| Verification layer | `B3-R9-V/` | 42 | Place every verification payload except the R9 manifest in `验证·Verification/` |
| Ledger layer | `B3-R9-L/` | 1 | Place `B3-R9文件清单.json` in `验证·Verification/` |

Together, and only together, these layers restore the 56 canonical files without relying on earlier incremental packages. In the restored B3 root, run the [*R9 Delivery Acceptance*](验证·Verification/B3-R9交付验收·Delivery%20Acceptance.py) with `python3 -B` and point `--b3-root` at that restored root. Acceptance separately checks AST, historical hashes, actual execution of all `B3-DM-01—87`, the manifest, caches, scope and rating boundaries. ZIP files additionally undergo CRC, UTF-8-path and byte-for-byte checks. The [*R9 File Manifest*](验证·Verification/B3-R9文件清单.json) records each payload's size, SHA256, layer and restoration role.

After actual extraction, byte-for-byte comparison and restored-tree reverification, this round stops: it does not automatically enter B6, construct another branch, add research or write to GitHub, and it does not equate local generation with cloud synchronization. The continuing security constraint is: “没有新增凭据、秘密文件、敏感数据操作或其他安全授权。”
