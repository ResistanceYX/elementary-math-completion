# B3 三角形谱系与对象卡·Triangle Genealogy and Object Cards

> 版本：R7-v0.1；日期：2026-12-07。  
> 状态：**R7 候选—对象—依赖台账已生成；只形成限定范围 L1 候选，不授予 L1／L2／L3／L4；是否存在漏项、重名和未执行规则由 R9 再裁决。**  
> Version R7-v0.1; 7 December 2026. **The R7 candidate–object–dependency ledger is generated; it forms scoped L1 candidates only and awards no L1/L2/L3/L4. R9 must still adjudicate omissions, duplicate names and unexecuted rules.**

## 中文版

### 0. 本轮停止线与实际产出

本轮执行[《语料冻结与卡片规范》](语料冻结与卡片规范·Corpus%20Freeze%20and%20Card%20Schemas.md) §1.2、§2、§3、§5、§7、§8：从封闭种子表和不可缺少的定义依赖出发，逐候选给出唯一裁决，并建立对象卡、别名索引、定理依赖、坐标与退化测试和失效路径。没有启动 ETC 全库抓取，没有把数据库条目当作完备清单，也没有进入 R8。

独立程序从实际记录重算得到 **119 条候选、77 张主卡、22 条别名归并、3 条组合种子拆分、16 条排除、1 条待证等价**。组合种子的拆分按对象类型与参照角色执行，不为迎合预设总数而减少记录。77 张主卡均有十七个公共字段；对象类型、构造步骤、坐标、参数与分支、相关对象和主／别名裁决结构化写入 `definition`。

**限定范围 L1 候选不等于 L1。`B3-R7-C119` 的 `PENDING_EQUIVALENCE` 是 R9 的明确阻止项。本地生成和验收不等于 GitHub 已同步。没有新增凭据、秘密文件、敏感数据操作或其他安全授权。**

### 1. 来源、覆盖与证据分账

- `B3-S01` 只使用 R1 范围内且已逐段核读的 Yiu 段落；印刷页与 PDF 页序同时登记。
- `B3-S02` 只使用 2026-12-07 实际打开的 `NOTATION AND COORDINATES` 与 X(1)—X(18) 名称、定义、坐标段。ETC 编号仅为带日期的外部标签。
- R2—R6 的 `B3-AX`、`B3-THM`、`B3-M` 是项目内定义、证明和方法接口；它们不凭“相关”“类似”“推广”增加对象。
- `DEFINED_HERE`、`PROVED_HERE`、`STANDARD_EXTERNAL`、`DATABASE_ASSERTION`、`SYMBOLIC_CERTIFICATE`、`FINITE_COMPUTED local`、`NUMERIC_EXPERIMENT` 分账。有限实例通过不证明全称命题；数值近零不等于精确零。
- 没有新增超出种子表的几何对象。项目暂用反垂足卡只保存 R2 已明示的内部构造及其命名缺口，不宣称完成经典名称去重。

### 2. 候选裁决总账

| 裁决 | 数量 |
|---|---|
| NEW | 77 |
| ALIAS_OF | 22 |
| SPLIT_FROM | 3 |
| OUT_OF_SCOPE | 16 |
| PENDING_EQUIVALENCE | 1 |
| TOTAL | 119 |

| 板块 | 中文 | English | 主卡数 |
|---|---|---|---|
| T01 | 综合基础 | Synthetic foundations | 7 |
| T02 | 经典点线圆 | Classical points, lines and circles | 29 |
| T03 | 坐标与中心函数 | Coordinates and center functions | 12 |
| T04 | 派生三角形 | Derived triangles | 10 |
| T05 | 共轭与变换 | Conjugacies and transformations | 7 |
| T06 | 曲线与包络 | Curves and envelopes | 4 |
| T07 | 构造与作图 | Constructions and loci | 4 |
| T08 | 数据库与机器辅助 | Databases and machine assistance | 4 |

完整机器可读记录见 `验证·Verification/B3-R7候选与去重台账.json`。下表列出全部非 `NEW` 记录；77 条 `NEW` 的候选编号直接标在对象卡标题中。

| ID | 候选／Candidate | 裁决／Decision | 目标／Target | 来源／Origin |
|---|---|---|---|---|
| B3-R7-C078 | 位似（T01 跨板块出现） | ALIAS_OF | T05-O05 | R1 §2 T01 homothety seed |
| B3-R7-C079 | 外接圆（T06 跨板块出现） | ALIAS_OF | T02-O20 | R1 §2 T06 circles already registered in T02 |
| B3-R7-C080 | 内切圆（T06 跨板块出现） | ALIAS_OF | T02-O21 | R1 §2 T06 circles already registered in T02 |
| B3-R7-C081 | A 旁切圆（T06 跨板块出现） | ALIAS_OF | T02-O22 | R1 §2 T06 circles already registered in T02 |
| B3-R7-C082 | B 旁切圆（T06 跨板块出现） | ALIAS_OF | T02-O23 | R1 §2 T06 circles already registered in T02 |
| B3-R7-C083 | C 旁切圆（T06 跨板块出现） | ALIAS_OF | T02-O24 | R1 §2 T06 circles already registered in T02 |
| B3-R7-C084 | 九点圆（T06 跨板块出现） | ALIAS_OF | T02-O25 | R1 §2 T06 circles already registered in T02 |
| B3-R7-C085 | Brocard 圆（T06 跨板块出现） | ALIAS_OF | T02-O26 | R1 §2 T06 circles already registered in T02 |
| B3-R7-C086 | ETC X(1)：内心 | ALIAS_OF | T02-O01 | B3-S02 X(1) name/definition/coordinate passages@2026-12-07 |
| B3-R7-C087 | ETC X(2)：重心 | ALIAS_OF | T02-O05 | B3-S02 X(2) name/definition/coordinate passages@2026-12-07 |
| B3-R7-C088 | ETC X(3)：外心 | ALIAS_OF | T02-O06 | B3-S02 X(3) name/definition/coordinate passages@2026-12-07 |
| B3-R7-C089 | ETC X(4)：垂心 | ALIAS_OF | T02-O07 | B3-S02 X(4) name/definition/coordinate passages@2026-12-07 |
| B3-R7-C090 | ETC X(5)：九点中心 | ALIAS_OF | T02-O08 | B3-S02 X(5) name/definition/coordinate passages@2026-12-07 |
| B3-R7-C091 | ETC X(6)：Lemoine 点 | ALIAS_OF | T02-O12 | B3-S02 X(6) name/definition/coordinate passages@2026-12-07 |
| B3-R7-C092 | ETC X(7)：Gergonne 点 | ALIAS_OF | T02-O10 | B3-S02 X(7) name/definition/coordinate passages@2026-12-07 |
| B3-R7-C093 | ETC X(8)：Nagel 点 | ALIAS_OF | T02-O11 | B3-S02 X(8) name/definition/coordinate passages@2026-12-07 |
| B3-R7-C094 | ETC X(10)：Spieker 中心 | ALIAS_OF | T02-O09 | B3-S02 X(10) name/definition/coordinate passages@2026-12-07 |
| B3-R7-C095 | ETC X(11)：Feuerbach 点 | ALIAS_OF | T02-O17 | B3-S02 X(11) name/definition/coordinate passages@2026-12-07 |
| B3-R7-C096 | ETC X(13)：第一 Fermat 点（外构造） | ALIAS_OF | T02-O13 | B3-S02 X(13) name/definition/coordinate passages@2026-12-07 |
| B3-R7-C097 | ETC X(14)：第二 Fermat 点（内构造） | ALIAS_OF | T02-O14 | B3-S02 X(14) name/definition/coordinate passages@2026-12-07 |
| B3-R7-C098 | ETC X(17)：第一 Napoleon 点（外构造） | ALIAS_OF | T02-O15 | B3-S02 X(17) name/definition/coordinate passages@2026-12-07 |
| B3-R7-C099 | ETC X(18)：第二 Napoleon 点（内构造） | ALIAS_OF | T02-O16 | B3-S02 X(18) name/definition/coordinate passages@2026-12-07 |
| B3-R7-C100 | Ceva／Menelaus 组合构形 | SPLIT_FROM | T01-O04, T01-O05 | R1 §2 T01 Ceva/Menelaus configurations |
| B3-R7-C101 | tripole／tripolar 对偶组合 | SPLIT_FROM | T03-O11, T03-O12 | R1 §2 T03 tripole/tripolar |
| B3-R7-C102 | 反射（未分类型种子） | SPLIT_FROM | T05-O03, T05-O04 | R1 §2 T05 reflection |
| B3-R7-C103 | ETC X(9) Mittenpunkt | OUT_OF_SCOPE | — | B3-S02 X(9)@2026-12-07 |
| B3-R7-C104 | ETC X(12) | OUT_OF_SCOPE | — | B3-S02 X(12)@2026-12-07 |
| B3-R7-C105 | ETC X(15) | OUT_OF_SCOPE | — | B3-S02 X(15)@2026-12-07 |
| B3-R7-C106 | ETC X(16) | OUT_OF_SCOPE | — | B3-S02 X(16)@2026-12-07 |
| B3-R7-C107 | X(19) 及其后条目 | OUT_OF_SCOPE | — | R1 §1.1 and §3.3 |
| B3-R7-C108 | ETC 其他分页与 glossary 扩项 | OUT_OF_SCOPE | — | R1 §1.1 and §3.3 |
| B3-R7-C109 | 仅见于 ETC 长关系表的新对象 | OUT_OF_SCOPE | — | R1 §3.2 |
| B3-R7-C110 | Feuerbach 双曲线 | OUT_OF_SCOPE | — | R1 §2 T06 express boundary |
| B3-R7-C111 | 任意三次曲线及更高次曲线 | OUT_OF_SCOPE | — | R1 §2 T06 and §3.4 |
| B3-R7-C112 | 全部特殊圆锥曲线与包络分类 | OUT_OF_SCOPE | — | R1 §2 T06 express boundary |
| B3-R7-C113 | 任意双有理变换与未指定中心函数全集 | OUT_OF_SCOPE | — | R1 §2 T03/T05 express boundary |
| B3-R7-C114 | 现代推广与任意参数族 | OUT_OF_SCOPE | — | R1 §3.4 |
| B3-R7-C115 | 练习、孤例与纯数值算例 | OUT_OF_SCOPE | — | R1 §3.1 |
| B3-R7-C116 | 只有人名或数据库编号的候选 | OUT_OF_SCOPE | — | R1 §3.5 |
| B3-R7-C117 | 未核读专著与 CHECK_ONLY 来源中的额外对象 | OUT_OF_SCOPE | — | R1 §1.1 and §3.3 |
| B3-R7-C118 | 将 C1／C2 或其他分支正文重包装为 B3 对象 | OUT_OF_SCOPE | — | R1 §3.7 |
| B3-R7-C119 | 经典“反垂足三角形／antipedal triangle”命名等价 | PENDING_EQUIVALENCE | T04-O03 | R1 §2 T04 antipedal seed + R2 explicit source gap |

### 3. 去重、别名与条件关系

去重键为 `(对象类型, 构造性定义, 参照角色, 参数与分支, 定义域)`。T01 位似并入 T05-O05；T06 七类圆分别并入 T02 圆卡；十四条例定的 ETC 记录只作带日期别名。不同构造即使在特殊三角形中重合，也不删除主卡。

| ID | 类型／Type | 对象／Objects | 条件／Condition | 不合并理由／Non-merge reason |
|---|---|---|---|---|
| B3-R7-REL-001 | DEFINITION_EQUIVALENCE_AT_PARAMETER | T04-O02, T04-O01 | 有限 P=O；中点三角形非退化 | 只记录参数特例的构造等价，不把一般垂足构造与中点构造合并 |
| B3-R7-REL-002 | DEFINITION_EQUIVALENCE_AT_PARAMETER | T04-O02, T04-O07 | P=H；非退化垂三角形另需参照无直角 | 固定 H 与一般参数 P 的去重键不同 |
| B3-R7-REL-003 | DEFINITION_EQUIVALENCE_AT_PARAMETER | T04-O03, T04-O06 | 有限非顶点 P=O；射影构造等价，有限版本另需无直角 | 该等价不解决经典 antipedal 外部命名的 PENDING_EQUIVALENCE |
| B3-R7-REL-004 | PARAMETER_SPECIALIZATION | T05-O05, T05-O04 | 通用位似取 k=-1 且中心为 O | 中心反射与含自由比参数的位似不共用去重键 |
| B3-R7-REL-005 | PARAMETER_SPECIALIZATION | T04-O10, T04-O01 | Kiepert 齐次参数 v=0,u≠0 | 端点等价不把 cot 图自动延拓到 v=0 |
| B3-R7-REL-006 | COINCIDES_UNDER | T02-O01, T02-O05, T02-O06, T02-O07, T02-O08, T02-O09, T02-O10, T02-O11, T02-O12, T02-O13, T02-O15, T02-O16, T02-O18, T02-O19 | 等边三角形中这些合法构造的输出重合于共同中心；T02-O14 与 T02-O17 不在合法等边定义域内 | 条件重合不合并构造，不授予唯一 Euler 线、Brocard 轴或 Feuerbach 点 |
| B3-R7-REL-007 | DEGENERATE_UNDER | T02-O20, T02-O21, T02-O25, T02-O17 | 等边时内切圆与九点圆重合，Feuerbach 坐标为 0:0:0，不指定唯一接触点 | 不把圆重合误写为唯一接触点与中心重合 |
| B3-R7-REL-008 | UNDEFINED_UNDER | T02-O27, T02-O29 | 等边时 O=G=H=K，Euler 线与 Brocard 轴均不任意选定 | 后续公式出现非零形式也不能反向补定义 |
| B3-R7-REL-009 | SPLIT_CURVE_UNDER | T06-O03 | b=c 且非等边时为 (c²-a²)x(z-y)=0；等边时二次式恒等零 | 代数零集、参数像和曲线名称分账 |

### 4. 定理与接口依赖

对象到对象的依赖边共 103 条，首轮 DAG 检查无环且没有缺失对象编号；完整逐卡依赖在各 YAML 的 `dependencies` 中。定理依赖按板块汇总如下，方法、坐标和校准接口不在此表省略，而仍保留在卡片和 JSON 中。

| 板块／Sector | 名称／Name | 定理依赖／Theorem dependencies |
|---|---|---|
| T01 | 综合基础 | B3-THM-01, B3-THM-02, B3-THM-03, B3-THM-04 |
| T02 | 经典点线圆 | B3-THM-01, B3-THM-05, B3-THM-06, B3-THM-07, B3-THM-08, B3-THM-09, B3-THM-10, B3-THM-11, B3-THM-13, B3-THM-15, B3-THM-16 |
| T03 | 坐标与中心函数 | — |
| T04 | 派生三角形 | B3-THM-12, B3-THM-17 |
| T05 | 共轭与变换 | B3-THM-13, B3-THM-14 |
| T06 | 曲线与包络 | B3-THM-13, B3-THM-14, B3-THM-17 |
| T07 | 构造与作图 | — |
| T08 | 数据库与机器辅助 | — |

### 5. 失效路径总表

每张卡的 `degeneracy` 给出对象级分案；下表是跨卡失效路径索引。`B3-DM-61—75` 的实际精确输出与预期拒绝见 R7 验证记录。

| 触发条件 | 强制处理 | 主要接口 |
|---|---|---|
| 零三元组 | 拒绝作为点或方向；先检查再化简 | T02、T03、T04、T05、T06 |
| 坐标和为零 | 不作仿射规范化；仅按无穷远方向或射影对象处理 | T03、T04、T05 |
| 原式零分母 | 原式拒绝；约分式不自动获得延拓 | T02 Fermat／Napoleon、T04 外接塞瓦、T05 共轭与商、T03 tripolar |
| 直角 | 垂三角形退化；切线三角形一个顶点无穷远；Conway 零点按原式处理 | T02、T04 |
| 等边 | Feuerbach 点不唯一；Euler 线和 Brocard 轴不任选；Kiepert 二次式恒等零 | T02、T06 |
| 外接圆上的参数点 | 垂足共线；项目暂用反垂足三线共点；逐点构造与三角形构造分开 | T04-O02、T04-O03 |
| Kiepert 参数端点与根 | u=0、v=0、D_K=0、二次因子实根、零参数分别裁决 | T04-O10、T06-O03 |
| 曲线分裂与参数像 | 等腰分裂的另一支不并入参数像；恒等零式不称全平面轨迹 | T06-O03、T07-O03 |
| 数据库与证据 | 动态条目不授权新卡；数值近零不升为精确零；有限实例不升为全称定理 | T08 |
| 来源缺口 | 经典反垂足命名等价未决，阻止 R9 静默授级 | T04-O03、B3-R7-C119 |

### 6. 正式对象卡

以下卡片均为 `ACTIVE` 的项目内正式对象卡，但“正式卡”不表示已经取得 L1。所有卡都调用 `B3-DM-73` 的覆盖／去重／依赖审计和 `B3-DM-74` 的证据隔离审计；适用分案由 `B3-DM-75` 逐卡执行，不适用项只记结构性理由。

### T01 综合基础

#### T01-O01｜有向分比｜B3-R7-C001

```yaml
id: T01-O01
kind: OBJECT
status: ACTIVE
title_zh: 有向分比
title_en: Directed division
aliases:
- 直线分比
- division ratio
sector: T01
definition: '对象类型：一维仿射构形；构造步骤：在指定方向的直线上取 B,C,X，先固定有向长度再形成分比；坐标表示：t=BX/BC，X=(1-t)B+tC；另记 XC:BX 为齐次质量比；参数与分支：有向直线与点次序 B,C,X；相关对象：T03-O01、T01-O04、T01-O05；主／别名裁决：NEW／Object
  type: one-dimensional affine configuration; construction: on a directed line take B,C,X, fix signed lengths, then form the
  division ratio; coordinate representation: t=BX/BC, X=(1-t)B+tC; XC:BX also records the homogeneous mass ratio; parameters
  and branches: oriented line and ordered points B,C,X; related objects: T03-O01, T01-O04, T01-O05; principal/alias decision:
  NEW'
domain: B≠C 且直线方向已指定；使用分式时相应分母非零／B and C distinct and line direction fixed; every displayed denominator nonzero
degeneracy: B=C 拒绝；反转直线方向会同步改变有向长度；内外分点不由无向长度区分／coincident base points rejected; reversing orientation changes signed lengths
  consistently; unsigned lengths cannot distinguish internal and external division
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §1.1.1 printed 1 PDF 9 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-01
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-61／SYMBOLIC_CERTIFICATE B3-DM-61
- 本地有限精确复算 B3-DM-61／FINITE_COMPUTED local B3-DM-61
dependencies:
- B3-AX-01
dedup_key: (one-dimensional affine configuration; signed ratio on an oriented line with distinct base points; reference ABC;
  oriented line and ordered points B,C,X; B and C distinct and line direction fixed; every displayed denominator nonzero)
verification:
- B3-DM-61
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T01-O02｜调和分割｜B3-R7-C002

```yaml
id: T01-O02
kind: OBJECT
status: ACTIVE
title_zh: 调和分割
title_en: Harmonic division
aliases:
- 调和共轭
- harmonic conjugate
sector: T01
definition: '对象类型：四点构形；构造步骤：在直线 BC 上取 X,Y，使有向分比满足 BX/XC=-BY/YC；X,Y 互为关于 B,C 的调和共轭；坐标表示：BX/XC+BY/YC=0；尺规构形见 Yiu §1.1.4；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T01-O01、T02-O17；主／别名裁决：NEW／Object type: four-point configuration; construction: take X,Y on line BC with signed
  ratios BX/XC=-BY/YC; X and Y are harmonic conjugates with respect to B,C; coordinate representation: BX/XC+BY/YC=0; for
  the ruler-and-compass configuration see Yiu §1.1.4; parameters and branches: none beyond the reference triangle ABC; related
  objects: T01-O01, T02-O17; principal/alias decision: NEW'
domain: B,C 为不同点，所用 XC 与 YC 非零；射影延拓须另行定义，不能偷偷除以零／B and C distinct, with XC and YC nonzero in the affine formula; any projective
  extension requires a separate definition
degeneracy: 中点或无穷远端的射影情形不代入普通分式；B=C 或零分母拒绝／midpoint and infinite-end projective cases are not substituted into the affine
  fractions; coincident base points and zero denominators rejected
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §1.1.3–§1.1.4 printed 2–3 PDF
  10–11 PASSAGES
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-61／SYMBOLIC_CERTIFICATE B3-DM-61
- 本地有限精确复算 B3-DM-61／FINITE_COMPUTED local B3-DM-61
dependencies:
- B3-AX-01
- T01-O01
dedup_key: (four-point configuration; ordered harmonic conjugacy relative to an ordered base pair; reference ABC; none beyond
  the reference triangle ABC; B and C distinct, with XC and YC nonzero in the affine formula; any projective extension requires
  a separate definition)
verification:
- B3-DM-61
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T01-O03｜相似｜B3-R7-C003

```yaml
id: T01-O03
kind: OBJECT
status: ACTIVE
title_zh: 相似
title_en: Similarity
aliases:
- 直接相似
- 反向相似
- direct similarity
- opposite similarity
sector: T01
definition: '对象类型：变换与图形关系；构造步骤：采用 R2 定义：保持所有普通长度之比的非退化仿射变换；按有向面积符号分直接与反向；坐标表示：X↦AX+b 的有限仿射式须另行给出；长度比为 k>0，面积符号决定方向分支；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：NONE_RECORDED；主／别名裁决：NEW／Object type: transformation and figure relation; construction: use the R2 definition:
  a nondegenerate affine transformation preserving all ordinary length ratios, split by the sign of directed area; coordinate
  representation: a finite affine form X↦AX+b must be specified separately; the length ratio is k>0 and the directed-area
  sign fixes the orientation branch; parameters and branches: none beyond the reference triangle ABC; related objects: NONE_RECORDED;
  principal/alias decision: NEW'
domain: 非退化实仿射变换且 k>0；退化缩放不称相似变换／nondegenerate real affine transformation with positive length ratio k; degenerate scaling
  is not a similarity transformation
degeneracy: k=0 拒绝；反向相似改变有向面积符号；等腰或等边不改变定义／zero ratio rejected; opposite similarity reverses directed-area sign; isosceles
  and equilateral inputs do not alter the definition
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §1.1.2 printed 2 PDF 10 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-01
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-61／SYMBOLIC_CERTIFICATE B3-DM-61
- 本地有限精确复算 B3-DM-61／FINITE_COMPUTED local B3-DM-61
dependencies:
- B3-AX-01
dedup_key: (transformation and figure relation; nondegenerate affine map preserving ordinary length ratios with orientation
  branch; reference ABC; none beyond the reference triangle ABC; nondegenerate real affine transformation with positive length
  ratio k; degenerate scaling is not a similarity transformation)
verification:
- B3-DM-61
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: Yiu 该段直接给出两圆相似中心而非本项目一般相似定义；一般定义只记 DEFINED_HERE，不伪称逐字外引／the Yiu passage directly treats centers of similitude
  of two circles, not this general project definition; the latter is DEFINED_HERE rather than a fabricated verbatim quotation
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T01-O04｜Ceva 构形｜B3-R7-C004

```yaml
id: T01-O04
kind: OBJECT
status: ACTIVE
title_zh: Ceva 构形
title_en: Ceva configuration
aliases:
- 塞瓦构形
- cevian concurrence configuration
sector: T01
definition: '对象类型：三线共点构形；构造步骤：在 BC,CA,AB 上分别取迹 X,Y,Z，并连接 AX,BY,CZ；共点性由有向分比判据另行证明；坐标表示：BX/XC·CY/YA·AZ/ZB=+1（各分母非零的仿射陈述）；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T04-O04、T01-O05；主／别名裁决：NEW／Object type: three-line concurrence configuration; construction: take traces X,Y,Z on
  BC,CA,AB and join AX,BY,CZ; concurrence is separately proved by the directed-ratio criterion; coordinate representation:
  BX/XC·CY/YA·AZ/ZB=+1 (affine statement with all denominators nonzero); parameters and branches: none beyond the reference
  triangle ABC; related objects: T04-O04, T01-O05; principal/alias decision: NEW'
domain: 参照三角形非退化，三条连线有定义；仿射分式要求相应迹非基准端点／nondegenerate reference and defined connectors; affine fractions require the relevant
  traces to differ from base endpoints
degeneracy: 顶点连线不唯一或分母为零时原式拒绝；共点不代表三迹两两不同／undefined vertex connectors and zero denominators reject the original formula; concurrence
  does not imply pairwise distinct traces
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §1.1.4 printed 3 PDF 11 PASSAGES
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-01
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-61／SYMBOLIC_CERTIFICATE B3-DM-61
- 本地有限精确复算 B3-DM-61／FINITE_COMPUTED local B3-DM-61
- 共点判据一般证明见 B3-THM-01／PROVED_HERE concurrence criterion in B3-THM-01
dependencies:
- B3-AX-01
- B3-THM-01
- T01-O01
dedup_key: (three-line concurrence configuration; three vertex-to-sideline-trace connectors with directed-ratio concurrence;
  reference ABC; none beyond the reference triangle ABC; nondegenerate reference and defined connectors; affine fractions
  require the relevant traces to differ from base endpoints)
verification:
- B3-DM-61
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T01-O05｜Menelaus 构形｜B3-R7-C005

```yaml
id: T01-O05
kind: OBJECT
status: ACTIVE
title_zh: Menelaus 构形
title_en: Menelaus configuration
aliases:
- 梅涅劳斯构形
- transversal collinearity configuration
sector: T01
definition: '对象类型：三点共线构形；构造步骤：在三条边线上分别取 X,Y,Z，研究其共线；与 Ceva 的连线共点参照角色不同；坐标表示：BX/XC·CY/YA·AZ/ZB=-1（各分母非零的仿射陈述）；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T01-O04；主／别名裁决：NEW／Object type: three-point collinearity configuration; construction: take X,Y,Z on the three sidelines
  and study their collinearity; its reference role differs from Ceva concurrence; coordinate representation: BX/XC·CY/YA·AZ/ZB=-1
  (affine statement with all denominators nonzero); parameters and branches: none beyond the reference triangle ABC; related
  objects: T01-O04; principal/alias decision: NEW'
domain: 参照三角形非退化；三个边线迹及有向分比均有定义／nondegenerate reference with three sideline traces and defined directed ratios
degeneracy: 零分母拒绝；重复点造成的退化共线不自动视为非退化横截线／zero denominators rejected; degenerate collinearity from repeated points is not automatically
  a nondegenerate transversal
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §1.1.4 printed 3 PDF 11 PASSAGES
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-02
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-61／SYMBOLIC_CERTIFICATE B3-DM-61
- 本地有限精确复算 B3-DM-61／FINITE_COMPUTED local B3-DM-61
- 共线判据一般证明见 B3-THM-02／PROVED_HERE collinearity criterion in B3-THM-02
dependencies:
- B3-AX-01
- B3-THM-02
- T01-O01
dedup_key: (three-point collinearity configuration; three sideline traces with directed-ratio collinearity; reference ABC;
  none beyond the reference triangle ABC; nondegenerate reference with three sideline traces and defined directed ratios)
verification:
- B3-DM-61
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T01-O06｜圆幂｜B3-R7-C006

```yaml
id: T01-O06
kind: OBJECT
status: ACTIVE
title_zh: 圆幂
title_en: Power of a point with respect to a circle
aliases:
- 点关于圆的幂
- circle power
sector: T01
definition: '对象类型：点—圆度量函数；构造步骤：给定圆心 O 和正半径 R，对任意有限点 P 计算 OP²-R²；坐标表示：Π_O(P)=|P-O|²-R²；有向割线乘积见 B3-THM-03；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T01-O07；主／别名裁决：NEW／Object type: point-circle metric function; construction: given center O and positive radius
  R, evaluate OP²-R² for every finite point P; coordinate representation: Π_O(P)=|P-O|²-R²; for directed secant products see
  B3-THM-03; parameters and branches: none beyond the reference triangle ABC; related objects: T01-O07; principal/alias decision:
  NEW'
domain: 有限 Euclidean 点 P 与通常圆 O(R)，R>0／finite Euclidean point P and ordinary circle O(R) with positive R
degeneracy: R≤0 非通常圆；圆内、圆上、圆外分别给负、零、正幂；切线分支不得静默选取／nonpositive radius is not an ordinary circle; power is negative, zero or
  positive inside, on or outside; tangent branches are never silently selected
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §1.1.5 printed 4 PDF 12 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-01
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-03
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-61／SYMBOLIC_CERTIFICATE B3-DM-61
- 本地有限精确复算 B3-DM-61／FINITE_COMPUTED local B3-DM-61
- 割线恒等式一般证明见 B3-THM-03／PROVED_HERE secant identity in B3-THM-03
dependencies:
- B3-AX-01
- B3-THM-03
dedup_key: (point-circle metric function; signed squared-distance minus squared-radius for a fixed ordinary circle; reference
  ABC; none beyond the reference triangle ABC; finite Euclidean point P and ordinary circle O(R) with positive R)
verification:
- B3-DM-61
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T01-O07｜根轴｜B3-R7-C007

```yaml
id: T01-O07
kind: OBJECT
status: ACTIVE
title_zh: 根轴
title_en: Radical axis
aliases:
- 两圆根轴
- radical axis of two circles
sector: T01
definition: '对象类型：直线轨迹；构造步骤：对两个通常圆取所有等幂点；在圆方程接口中相减消去二次项；坐标表示：Π_1(X)=Π_2(X)；圆心不同者得到垂直于连心线的直线；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T01-O06；主／别名裁决：NEW／Object
  type: line locus; construction: take all points of equal power for two ordinary circles; subtract their circle equations
  to eliminate quadratic terms; coordinate representation: Π_1(X)=Π_2(X); distinct centers give a line perpendicular to the
  center line; parameters and branches: none beyond the reference triangle ABC; related objects: T01-O06; principal/alias
  decision: NEW'
domain: 两个通常圆；作为唯一直线陈述时圆心不同；同心不同半径时为空轨迹，同心同圆时为全体平面点的退化等式／two ordinary circles; distinct centers for the unique-line statement;
  concentric unequal circles give an empty locus and coincident circles a degenerate universal equation
degeneracy: 不得把同心空集或全平面硬写成一条直线；相切交点重数另案／an empty concentric case or the whole plane is not forced into a line; tangency multiplicity
  is treated separately
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §5.5 printed 69 PDF 77 PASSAGES
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-04
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-61／SYMBOLIC_CERTIFICATE B3-DM-61
- 本地有限精确复算 B3-DM-61／FINITE_COMPUTED local B3-DM-61
- 根轴分类一般证明见 B3-THM-04／PROVED_HERE radical-axis classification in B3-THM-04
dependencies:
- B3-AX-01
- B3-THM-03
- B3-THM-04
- T01-O06
dedup_key: (line locus; equal-power locus of an ordered pair of ordinary circles with concentric split; reference ABC; none
  beyond the reference triangle ABC; two ordinary circles; distinct centers for the unique-line statement; concentric unequal
  circles give an empty locus and coincident circles a degenerate universal equation)
verification:
- B3-DM-61
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

### T02 经典点线圆

#### T02-O01｜内心｜B3-R7-C008

```yaml
id: T02-O01
kind: OBJECT
status: ACTIVE
title_zh: 内心
title_en: Incenter
aliases:
- I
- incenter
- ETC X(1)@2026-12-07
sector: T02
definition: '对象类型：点；构造步骤：三条内角平分线的交点；等价地，内切圆圆心；坐标表示：barycentric a:b:c; trilinear 1:1:1；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T02-O21、T02-O02、T02-O03、T02-O04；主／别名裁决：NEW／Object
  type: point; construction: intersection of the three internal angle bisectors; equivalently, the incircle center; coordinate
  representation: barycentric a:b:c; trilinear 1:1:1; parameters and branches: none beyond the reference triangle ABC; related
  objects: T02-O21, T02-O02, T02-O03, T02-O04; principal/alias decision: NEW'
domain: 非退化实 Euclidean 三角形；构造坐标逐项合法／nondegenerate real Euclidean triangle; every constructive coordinate is separately valid
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; equilateral coincidences
  are conditional and do not merge constructions; right triangles are checked for zero coordinates and zero denominators in
  the original formula
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §1.2.2 printed 5 PDF 13 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(1)
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-01
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64
dependencies:
- B3-AX-01
dedup_key: (point; internal-angle-bisector concurrence with positive cyclic side-length barycentrics; reference ABC; none
  beyond the reference triangle ABC; nondegenerate real Euclidean triangle; every constructive coordinate is separately valid)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O02｜A 旁心｜B3-R7-C009

```yaml
id: T02-O02
kind: OBJECT
status: ACTIVE
title_zh: A 旁心
title_en: A-excenter
aliases:
- I_a
- A-excenter
sector: T02
definition: '对象类型：点；构造步骤：A 内角平分线与另外两个外角平分线的交点；坐标表示：barycentric -a:b:c; corresponding signed trilinear branch；参数与分支：固定顶点 A
  的内外角平分线分支；相关对象：T02-O22、T04-O08；主／别名裁决：NEW／Object type: point; construction: intersection of the A internal bisector with
  the other two external bisectors; coordinate representation: barycentric -a:b:c; corresponding signed trilinear branch;
  parameters and branches: fixed internal/external bisector branch anchored at A; related objects: T02-O22, T04-O08; principal/alias
  decision: NEW'
domain: 非退化实 Euclidean 三角形；构造坐标逐项合法／nondegenerate real Euclidean triangle; every constructive coordinate is separately valid
degeneracy: '等腰保持镜像约束；等边时三个旁心彼此及与共同中心均不重合，只登记条件对称，不合并构造；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; in an equilateral triangle the three excenters are distinct from one another and from the common center; only conditional symmetry is recorded and constructions are not merged; right triangles are checked for zero coordinates and zero denominators in the original formula'
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §4.6.1 printed 58 PDF 66 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(1) excenter paragraph
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 §9 excentral construction
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64
dependencies:
- B3-AX-01
- T02-O01
dedup_key: (point; A-vertex internal and complementary external bisector concurrence with fixed sign branch; reference ABC;
  fixed internal/external bisector branch anchored at A; nondegenerate real Euclidean triangle; every constructive coordinate
  is separately valid)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O03｜B 旁心｜B3-R7-C010

```yaml
id: T02-O03
kind: OBJECT
status: ACTIVE
title_zh: B 旁心
title_en: B-excenter
aliases:
- I_b
- B-excenter
sector: T02
definition: '对象类型：点；构造步骤：B 内角平分线与另外两个外角平分线的交点；坐标表示：barycentric a:-b:c; corresponding signed trilinear branch；参数与分支：固定顶点 B
  的内外角平分线分支；相关对象：T02-O23、T04-O08；主／别名裁决：NEW／Object type: point; construction: intersection of the B internal bisector with
  the other two external bisectors; coordinate representation: barycentric a:-b:c; corresponding signed trilinear branch;
  parameters and branches: fixed internal/external bisector branch anchored at B; related objects: T02-O23, T04-O08; principal/alias
  decision: NEW'
domain: 非退化实 Euclidean 三角形；构造坐标逐项合法／nondegenerate real Euclidean triangle; every constructive coordinate is separately valid
degeneracy: '等腰保持镜像约束；等边时三个旁心彼此及与共同中心均不重合，只登记条件对称，不合并构造；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; in an equilateral triangle the three excenters are distinct from one another and from the common center; only conditional symmetry is recorded and constructions are not merged; right triangles are checked for zero coordinates and zero denominators in the original formula'
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §4.6.1 printed 58 PDF 66 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(1) excenter paragraph
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 §9 excentral construction
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64
dependencies:
- B3-AX-01
- T02-O01
dedup_key: (point; B-vertex internal and complementary external bisector concurrence with fixed sign branch; reference ABC;
  fixed internal/external bisector branch anchored at B; nondegenerate real Euclidean triangle; every constructive coordinate
  is separately valid)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O04｜C 旁心｜B3-R7-C011

```yaml
id: T02-O04
kind: OBJECT
status: ACTIVE
title_zh: C 旁心
title_en: C-excenter
aliases:
- I_c
- C-excenter
sector: T02
definition: '对象类型：点；构造步骤：C 内角平分线与另外两个外角平分线的交点；坐标表示：barycentric a:b:-c; corresponding signed trilinear branch；参数与分支：固定顶点 C
  的内外角平分线分支；相关对象：T02-O24、T04-O08；主／别名裁决：NEW／Object type: point; construction: intersection of the C internal bisector with
  the other two external bisectors; coordinate representation: barycentric a:b:-c; corresponding signed trilinear branch;
  parameters and branches: fixed internal/external bisector branch anchored at C; related objects: T02-O24, T04-O08; principal/alias
  decision: NEW'
domain: 非退化实 Euclidean 三角形；构造坐标逐项合法／nondegenerate real Euclidean triangle; every constructive coordinate is separately valid
degeneracy: '等腰保持镜像约束；等边时三个旁心彼此及与共同中心均不重合，只登记条件对称，不合并构造；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; in an equilateral triangle the three excenters are distinct from one another and from the common center; only conditional symmetry is recorded and constructions are not merged; right triangles are checked for zero coordinates and zero denominators in the original formula'
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §4.6.1 printed 58 PDF 66 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(1) excenter paragraph
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 §9 excentral construction
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64
dependencies:
- B3-AX-01
- T02-O01
dedup_key: (point; C-vertex internal and complementary external bisector concurrence with fixed sign branch; reference ABC;
  fixed internal/external bisector branch anchored at C; nondegenerate real Euclidean triangle; every constructive coordinate
  is separately valid)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O05｜重心｜B3-R7-C012

```yaml
id: T02-O05
kind: OBJECT
status: ACTIVE
title_zh: 重心
title_en: Centroid
aliases:
- G
- 重心点
- centroid of vertices
- ETC X(2)@2026-12-07
sector: T02
definition: '对象类型：点；构造步骤：三条中线交点，即三顶点的仿射平均；坐标表示：barycentric and absolute barycentric 1:1:1, normalized weights 1/3 each；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T04-O01、T02-O27；主／别名裁决：NEW／Object type: point; construction: intersection of the medians; the affine mean of the
  three vertices; coordinate representation: barycentric and absolute barycentric 1:1:1, normalized weights 1/3 each; parameters
  and branches: none beyond the reference triangle ABC; related objects: T04-O01, T02-O27; principal/alias decision: NEW'
domain: 非退化实 Euclidean 三角形；构造坐标逐项合法／nondegenerate real Euclidean triangle; every constructive coordinate is separately valid
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; equilateral coincidences
  are conditional and do not merge constructions; right triangles are checked for zero coordinates and zero denominators in
  the original formula
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §2.1.2 printed 15 PDF 23 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(2)
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 §9 homothetic construction
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64
dependencies:
- B3-AX-01
- B3-AX-08
dedup_key: (point; median concurrence and equal affine vertex weights; reference ABC; none beyond the reference triangle ABC;
  nondegenerate real Euclidean triangle; every constructive coordinate is separately valid)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O06｜外心｜B3-R7-C013

```yaml
id: T02-O06
kind: OBJECT
status: ACTIVE
title_zh: 外心
title_en: Circumcenter
aliases:
- O
- circumcentre
- ETC X(3)@2026-12-07
sector: T02
definition: '对象类型：点；构造步骤：三边垂直平分线交点，即外接圆圆心；坐标表示：barycentric a^2 S_A:b^2 S_B:c^2 S_C；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T02-O20、T02-O27；主／别名裁决：NEW／Object
  type: point; construction: intersection of the three perpendicular bisectors; the circumcircle center; coordinate representation:
  barycentric a^2 S_A:b^2 S_B:c^2 S_C; parameters and branches: none beyond the reference triangle ABC; related objects: T02-O20,
  T02-O27; principal/alias decision: NEW'
domain: 非退化实 Euclidean 三角形；构造坐标逐项合法／nondegenerate real Euclidean triangle; every constructive coordinate is separately valid
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母；直角时恰有一个坐标为零但仍为非零三元组／isosceles inputs preserve mirror constraints; equilateral
  coincidences are conditional and do not merge constructions; right triangles are checked for zero coordinates and zero denominators
  in the original formula; in a right triangle exactly one coordinate vanishes without producing the zero triple
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §1.2.1 and §3.4.1 printed 5 and
  33 PDF 13 and 41 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(3)
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-02
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64
dependencies:
- B3-AX-01
- B3-AX-02
dedup_key: (point; perpendicular-bisector concurrence with Conway-weighted barycentrics; reference ABC; none beyond the reference
  triangle ABC; nondegenerate real Euclidean triangle; every constructive coordinate is separately valid)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O07｜垂心｜B3-R7-C014

```yaml
id: T02-O07
kind: OBJECT
status: ACTIVE
title_zh: 垂心
title_en: Orthocenter
aliases:
- H
- orthocentre
- ETC X(4)@2026-12-07
sector: T02
definition: '对象类型：点；构造步骤：三条高线交点；坐标表示：barycentric S_B S_C:S_C S_A:S_A S_B; reciprocal form 1/S_A:1/S_B:1/S_C only when all
  S_A,S_B,S_C are nonzero；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T04-O07、T02-O27；主／别名裁决：NEW／Object type: point; construction: intersection
  of the three altitudes; coordinate representation: barycentric S_B S_C:S_C S_A:S_A S_B; reciprocal form 1/S_A:1/S_B:1/S_C
  only when all S_A,S_B,S_C are nonzero; parameters and branches: none beyond the reference triangle ABC; related objects:
  T04-O07, T02-O27; principal/alias decision: NEW'
domain: 非退化实 Euclidean 三角形；构造坐标逐项合法／nondegenerate real Euclidean triangle; every constructive coordinate is separately valid
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母；直角时垂心为直角顶点；倒数式在该直角处拒绝／isosceles inputs preserve mirror constraints; equilateral
  coincidences are conditional and do not merge constructions; right triangles are checked for zero coordinates and zero denominators
  in the original formula; at a right angle the orthocenter is the right-angle vertex and the reciprocal formula is rejected
  there
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §2.1.3 and §3.4.1 printed 16
  and 33 PDF 24 and 41 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(4)
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-02
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64
dependencies:
- B3-AX-01
- B3-AX-02
dedup_key: (point; altitude concurrence with product-form Conway barycentrics; reference ABC; none beyond the reference triangle
  ABC; nondegenerate real Euclidean triangle; every constructive coordinate is separately valid)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O08｜九点中心｜B3-R7-C015

```yaml
id: T02-O08
kind: OBJECT
status: ACTIVE
title_zh: 九点中心
title_en: Nine-point center
aliases:
- N
- nine-point centre
- ETC X(5)@2026-12-07
sector: T02
definition: '对象类型：点；构造步骤：九点圆圆心，即 OH 中点；坐标表示：barycentric S^2+S_B S_C:S^2+S_C S_A:S^2+S_A S_B；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T02-O25、T02-O17；主／别名裁决：NEW／Object
  type: point; construction: center of the nine-point circle; midpoint of OH; coordinate representation: barycentric S^2+S_B
  S_C:S^2+S_C S_A:S^2+S_A S_B; parameters and branches: none beyond the reference triangle ABC; related objects: T02-O25,
  T02-O17; principal/alias decision: NEW'
domain: 非退化实 Euclidean 三角形；构造坐标逐项合法／nondegenerate real Euclidean triangle; every constructive coordinate is separately valid
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; equilateral coincidences
  are conditional and do not merge constructions; right triangles are checked for zero coordinates and zero denominators in
  the original formula
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §2.2.3 and §3.4.1 exercise 1
  printed 18 and 33 PDF 26 and 41 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(5)
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-06
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64
- 圆心半径一般证明见 B3-THM-06／PROVED_HERE center and radius in B3-THM-06
dependencies:
- B3-AX-02
- B3-THM-06
- T02-O06
- T02-O07
dedup_key: (point; midpoint of circumcenter and orthocenter with Conway quadratic barycentrics; reference ABC; none beyond
  the reference triangle ABC; nondegenerate real Euclidean triangle; every constructive coordinate is separately valid)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O09｜Spieker 中心｜B3-R7-C016

```yaml
id: T02-O09
kind: OBJECT
status: ACTIVE
title_zh: Spieker 中心
title_en: Spieker center
aliases:
- Spieker 点
- Spieker point
- Sp
- ETC X(10)@2026-12-07
sector: T02
definition: '对象类型：点；构造步骤：中点三角形的内心；坐标表示：barycentric b+c:c+a:a+b；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T04-O01；主／别名裁决：NEW／Object type:
  point; construction: incenter of the medial triangle; coordinate representation: barycentric b+c:c+a:a+b; parameters and
  branches: none beyond the reference triangle ABC; related objects: T04-O01; principal/alias decision: NEW'
domain: 非退化实 Euclidean 三角形；构造坐标逐项合法／nondegenerate real Euclidean triangle; every constructive coordinate is separately valid
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; equilateral coincidences
  are conditional and do not merge constructions; right triangles are checked for zero coordinates and zero denominators in
  the original formula
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §1.2.2 exercise 5 and §7.3.3
  printed 9 and 94 PDF 17 and 102 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(10)
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 R4 coordinate ledger
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64
dependencies:
- B3-AX-01
- T04-O01
- T02-O01
dedup_key: (point; medial-triangle incenter with pairwise side-sum barycentrics; reference ABC; none beyond the reference
  triangle ABC; nondegenerate real Euclidean triangle; every constructive coordinate is separately valid)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: ETC 的周边重心说法是另一定理刻画；本卡主构造为中点三角形内心，不以数据库断言替代等价证明／the ETC perimeter-centroid characterization is a further theorem;
  the principal construction here is the medial-triangle incenter, and a database assertion does not replace an equivalence
  proof
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O10｜Gergonne 点｜B3-R7-C017

```yaml
id: T02-O10
kind: OBJECT
status: ACTIVE
title_zh: Gergonne 点
title_en: Gergonne point
aliases:
- Ge
- 热尔岗点
- Gergonne
- ETC X(7)@2026-12-07
sector: T02
definition: '对象类型：点；构造步骤：内切圆在 BC,CA,AB 的切点分别与 A,B,C 相连，三线共点；坐标表示：barycentric 1/(sigma-a):1/(sigma-b):1/(sigma-c), sigma=(a+b+c)/2；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T02-O21、T02-O11；主／别名裁决：NEW／Object type: point; construction: join the incircle contacts on BC,CA,AB to A,B,C respectively;
  the three connectors concur; coordinate representation: barycentric 1/(sigma-a):1/(sigma-b):1/(sigma-c), sigma=(a+b+c)/2;
  parameters and branches: none beyond the reference triangle ABC; related objects: T02-O21, T02-O11; principal/alias decision:
  NEW'
domain: 非退化实 Euclidean 三角形；构造坐标逐项合法／nondegenerate real Euclidean triangle; every constructive coordinate is separately valid
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; equilateral coincidences
  are conditional and do not merge constructions; right triangles are checked for zero coordinates and zero denominators in
  the original formula
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §3.2.2 printed 29–30 PDF 37–38
  PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(7)
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-08
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64
- 构造坐标一般证明见 B3-THM-08／PROVED_HERE construction and coordinates in B3-THM-08
dependencies:
- B3-AX-01
- B3-THM-01
- B3-THM-08
- T02-O21
dedup_key: (point; incircle-contact cevian concurrence with reciprocal tangent-length barycentrics; reference ABC; none beyond
  the reference triangle ABC; nondegenerate real Euclidean triangle; every constructive coordinate is separately valid)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O11｜Nagel 点｜B3-R7-C018

```yaml
id: T02-O11
kind: OBJECT
status: ACTIVE
title_zh: Nagel 点
title_en: Nagel point
aliases:
- Na
- 纳格尔点
- Nagel
- ETC X(8)@2026-12-07
sector: T02
definition: '对象类型：点；构造步骤：三个对应旁切圆的边线切点分别与对顶点相连，三线共点；坐标表示：barycentric sigma-a:sigma-b:sigma-c；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T02-O10、T02-O22、T02-O23、T02-O24；主／别名裁决：NEW／Object
  type: point; construction: join the corresponding excircle sideline contacts to the opposite vertices; the three connectors
  concur; coordinate representation: barycentric sigma-a:sigma-b:sigma-c; parameters and branches: none beyond the reference
  triangle ABC; related objects: T02-O10, T02-O22, T02-O23, T02-O24; principal/alias decision: NEW'
domain: 非退化实 Euclidean 三角形；构造坐标逐项合法／nondegenerate real Euclidean triangle; every constructive coordinate is separately valid
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; equilateral coincidences
  are conditional and do not merge constructions; right triangles are checked for zero coordinates and zero denominators in
  the original formula
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §3.2.2 printed 30 PDF 38 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(8)
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-09
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64
- 构造坐标一般证明见 B3-THM-09／PROVED_HERE construction and coordinates in B3-THM-09
dependencies:
- B3-AX-01
- B3-THM-01
- B3-THM-09
- T02-O22
- T02-O23
- T02-O24
dedup_key: (point; corresponding-excircle-contact cevian concurrence with tangent-length barycentrics; reference ABC; none
  beyond the reference triangle ABC; nondegenerate real Euclidean triangle; every constructive coordinate is separately valid)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不混同 Yiu §3.5.5 的另一 Nagel 定理；ETC 的反补内心刻画不自动成为本卡主构造／distinct from Yiu’s separate Nagel theorem in §3.5.5; ETC’s
  anticomplementary-incenter characterization is not silently promoted to the principal construction
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O12｜Lemoine 点｜B3-R7-C019

```yaml
id: T02-O12
kind: OBJECT
status: ACTIVE
title_zh: Lemoine 点
title_en: Lemoine point
aliases:
- K
- symmedian point
- Grebe point
- 似中线点
- ETC X(6)@2026-12-07
sector: T02
definition: '对象类型：点；构造步骤：三条 symmedian（中线关于对应内角平分线的反射）的交点；坐标表示：barycentric a^2:b^2:c^2; trilinear a:b:c；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T02-O26、T02-O29、T04-O06；主／别名裁决：NEW／Object type: point; construction: intersection of the three symmedians, namely
  medians reflected in the corresponding internal angle bisectors; coordinate representation: barycentric a^2:b^2:c^2; trilinear
  a:b:c; parameters and branches: none beyond the reference triangle ABC; related objects: T02-O26, T02-O29, T04-O06; principal/alias
  decision: NEW'
domain: 非退化实 Euclidean 三角形；构造坐标逐项合法／nondegenerate real Euclidean triangle; every constructive coordinate is separately valid
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; equilateral coincidences
  are conditional and do not merge constructions; right triangles are checked for zero coordinates and zero denominators in
  the original formula
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §5.1.1 and §4.6.2 printed 61–62
  and 59 PDF 69–70 and 67 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(6)
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-10
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64
- 垂足重心刻画一般证明见 B3-THM-10／PROVED_HERE pedal-centroid characterization in B3-THM-10
dependencies:
- B3-AX-01
- B3-THM-10
- T02-O05
- T05-O03
dedup_key: (point; symmedian concurrence with squared-side barycentrics; reference ABC; none beyond the reference triangle
  ABC; nondegenerate real Euclidean triangle; every constructive coordinate is separately valid)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O13｜第一 Fermat 点（外构造）｜B3-R7-C020

```yaml
id: T02-O13
kind: OBJECT
status: ACTIVE
title_zh: 第一 Fermat 点（外构造）
title_en: First Fermat point (outward construction)
aliases:
- F_+
- positive Fermat point
- first isogonic center
- Torricelli point
- X(13)@2026-12-07
sector: T02
definition: '对象类型：点；构造步骤：在三边外侧作等边三角形，取三个外加顶点 X,Y,Z，连接 AX,BY,CZ 取共点；坐标表示：barycentric 1/(sqrt(3)S_A+S_pos):1/(sqrt(3)S_B+S_pos):1/(sqrt(3)S_C+S_pos),
  S_pos=2*area>0; raw denominators checked before cancellation；参数与分支：外侧等边分支；面积正平方根取非负实根；相关对象：T02-O14、T04-O10；主／别名裁决：NEW／Object
  type: point; construction: erect equilateral triangles externally on the sides, take their outer apices X,Y,Z, and intersect
  the connectors AX,BY,CZ; coordinate representation: barycentric 1/(sqrt(3)S_A+S_pos):1/(sqrt(3)S_B+S_pos):1/(sqrt(3)S_C+S_pos),
  S_pos=2*area>0; raw denominators checked before cancellation; parameters and branches: outward equilateral branch; the area
  radical uses the nonnegative real root; related objects: T02-O14, T04-O10; principal/alias decision: NEW'
domain: 非退化三角形且三条顶点连线有定义；所示倒数坐标另要求三个原分母非零、坐标和非零／nondegenerate triangle with all three apex connectors defined; the displayed
  reciprocal coordinates additionally require three nonzero original denominators and nonzero coordinate sum
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母；任一角 120° 使对应原分母为零，原倒数式拒绝；不得以约分式反推延拓／isosceles inputs preserve mirror constraints;
  equilateral coincidences are conditional and do not merge constructions; right triangles are checked for zero coordinates
  and zero denominators in the original formula; a 120-degree angle makes the corresponding original denominator zero, so
  the reciprocal expression is rejected; cancellation does not prove an extension
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §3.5.1–§3.5.2 printed 35–36 PDF
  43–44 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(13)
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-17 Kiepert specialization
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-63, B3-DM-64, B3-DM-65／SYMBOLIC_CERTIFICATE B3-DM-63, B3-DM-64, B3-DM-65
- 本地有限精确复算 B3-DM-63, B3-DM-64, B3-DM-65／FINITE_COMPUTED local B3-DM-63, B3-DM-64, B3-DM-65
dependencies:
- B3-AX-02
- B3-AX-09
- T04-O10
dedup_key: (point; outward equilateral-apice perspector with positive-area radical branch; reference ABC; outward equilateral
  branch; the area radical uses the nonnegative real root; nondegenerate triangle with all three apex connectors defined;
  the displayed reciprocal coordinates additionally require three nonzero original denominators and nonzero coordinate sum)
verification:
- B3-DM-63
- B3-DM-64
- B3-DM-65
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O14｜第二 Fermat 点（内构造）｜B3-R7-C021

```yaml
id: T02-O14
kind: OBJECT
status: ACTIVE
title_zh: 第二 Fermat 点（内构造）
title_en: Second Fermat point (inward construction)
aliases:
- F_-
- negative Fermat point
- second isogonic center
- X(14)@2026-12-07
sector: T02
definition: '对象类型：点；构造步骤：在三边内侧作等边三角形，取三个内加顶点并连接对顶点，取共点；坐标表示：barycentric 1/(sqrt(3)S_A-S_pos):1/(sqrt(3)S_B-S_pos):1/(sqrt(3)S_C-S_pos);
  raw denominators checked before cancellation；参数与分支：内侧等边分支；不采用未经证明的等边极限；相关对象：T02-O13、T04-O10；主／别名裁决：NEW／Object type: point;
  construction: erect equilateral triangles internally on the sides, take their inner apices, join them to the opposite vertices,
  and take the concurrence; coordinate representation: barycentric 1/(sqrt(3)S_A-S_pos):1/(sqrt(3)S_B-S_pos):1/(sqrt(3)S_C-S_pos);
  raw denominators checked before cancellation; parameters and branches: inward equilateral branch; no unproved equilateral
  limit is adopted; related objects: T02-O13, T04-O10; principal/alias decision: NEW'
domain: 非退化且非等边三角形，三条内构造顶点连线有定义；倒数坐标另要求三个原分母非零、坐标和非零／nondegenerate non-equilateral triangle with all inner-apex connectors
  defined; reciprocal coordinates additionally require three nonzero original denominators and nonzero coordinate sum
degeneracy: '等腰保持镜像约束；等边时内加顶点分别为 A,B,C，AA,BB,CC 无定义且原倒数坐标分母为零，本卡拒绝而不登记为合法共同中心；直角按原式检查零坐标与零分母；任一角 60° 使对应原分母为零／isosceles inputs preserve mirror constraints; in an equilateral triangle the inward apices are respectively A,B,C, so AA,BB,CC are undefined and the raw reciprocal denominators vanish; this card rejects the input rather than registering a legal common center; right triangles are checked for zero coordinates and zero denominators in the original formula; any 60-degree angle makes the corresponding raw denominator zero'
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §3.5.1 exercise 1 printed 36
  PDF 44 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(14)
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-17 Kiepert specialization
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-63, B3-DM-64, B3-DM-65／SYMBOLIC_CERTIFICATE B3-DM-63, B3-DM-64, B3-DM-65
- 本地有限精确复算 B3-DM-63, B3-DM-64, B3-DM-65／FINITE_COMPUTED local B3-DM-63, B3-DM-64, B3-DM-65
dependencies:
- B3-AX-02
- B3-AX-09
- T04-O10
dedup_key: (point; inward equilateral-apice perspector with negative orientation branch; reference ABC; inward equilateral
  branch; no unproved equilateral limit is adopted; nondegenerate non-equilateral triangle with all inner-apex connectors
  defined; reciprocal coordinates additionally require three nonzero original denominators and nonzero coordinate sum)
verification:
- B3-DM-63
- B3-DM-64
- B3-DM-65
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O15｜第一 Napoleon 点（外构造）｜B3-R7-C022

```yaml
id: T02-O15
kind: OBJECT
status: ACTIVE
title_zh: 第一 Napoleon 点（外构造）
title_en: First Napoleon point (outward construction)
aliases:
- N_+
- positive Napoleon point
- X(17)@2026-12-07
sector: T02
definition: '对象类型：点；构造步骤：取外侧三个等边三角形的中心 X,Y,Z，连接 AX,BY,CZ 取共点；坐标表示：barycentric 1/(S_A+sqrt(3)S_pos):1/(S_B+sqrt(3)S_pos):1/(S_C+sqrt(3)S_pos)；参数与分支：外侧等边中心分支；相关对象：T02-O16、T04-O10；主／别名裁决：NEW／Object
  type: point; construction: take the centers X,Y,Z of the three externally erected equilateral triangles and intersect AX,BY,CZ;
  coordinate representation: barycentric 1/(S_A+sqrt(3)S_pos):1/(S_B+sqrt(3)S_pos):1/(S_C+sqrt(3)S_pos); parameters and branches:
  outward equilateral-center branch; related objects: T02-O16, T04-O10; principal/alias decision: NEW'
domain: 非退化三角形且三条中心连线有定义；倒数坐标另要求三个原分母非零、坐标和非零／nondegenerate triangle with all center connectors defined; reciprocal coordinates
  additionally require three nonzero original denominators and nonzero coordinate sum
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母；任一角 150° 使对应原分母为零；等边重合于 G 但不合并其他中心构造／isosceles inputs preserve mirror
  constraints; equilateral coincidences are conditional and do not merge constructions; right triangles are checked for zero
  coordinates and zero denominators in the original formula; any 150-degree angle makes an original denominator zero; the
  equilateral value coincides with G without merging center constructions
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §3.5.4 printed 37 PDF 45 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(17)
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-17 Kiepert specialization
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-63, B3-DM-64, B3-DM-65／SYMBOLIC_CERTIFICATE B3-DM-63, B3-DM-64, B3-DM-65
- 本地有限精确复算 B3-DM-63, B3-DM-64, B3-DM-65／FINITE_COMPUTED local B3-DM-63, B3-DM-64, B3-DM-65
dependencies:
- B3-AX-02
- B3-AX-09
- T04-O10
dedup_key: (point; outward equilateral-center perspector with positive branch; reference ABC; outward equilateral-center branch;
  nondegenerate triangle with all center connectors defined; reciprocal coordinates additionally require three nonzero original
  denominators and nonzero coordinate sum)
verification:
- B3-DM-63
- B3-DM-64
- B3-DM-65
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O16｜第二 Napoleon 点（内构造）｜B3-R7-C023

```yaml
id: T02-O16
kind: OBJECT
status: ACTIVE
title_zh: 第二 Napoleon 点（内构造）
title_en: Second Napoleon point (inward construction)
aliases:
- N_-
- negative Napoleon point
- X(18)@2026-12-07
sector: T02
definition: '对象类型：点；构造步骤：取内侧三个等边三角形的中心，连接对顶点取共点；坐标表示：barycentric 1/(S_A-sqrt(3)S_pos):1/(S_B-sqrt(3)S_pos):1/(S_C-sqrt(3)S_pos)；参数与分支：内侧等边中心分支；相关对象：T02-O15、T04-O10；主／别名裁决：NEW／Object
  type: point; construction: take the centers of the three internally erected equilateral triangles and intersect the connectors
  to opposite vertices; coordinate representation: barycentric 1/(S_A-sqrt(3)S_pos):1/(S_B-sqrt(3)S_pos):1/(S_C-sqrt(3)S_pos);
  parameters and branches: inward equilateral-center branch; related objects: T02-O15, T04-O10; principal/alias decision:
  NEW'
domain: 非退化三角形且三条中心连线有定义；倒数坐标另要求三个原分母非零、坐标和非零／nondegenerate triangle with all center connectors defined; reciprocal coordinates
  additionally require three nonzero original denominators and nonzero coordinate sum
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母；任一角 30° 使对应原分母为零；等边时三个内构造中心均为 G，连线仍为中线／isosceles inputs preserve mirror
  constraints; equilateral coincidences are conditional and do not merge constructions; right triangles are checked for zero
  coordinates and zero denominators in the original formula; any 30-degree angle makes an original denominator zero; in an
  equilateral reference all three inner construction centers equal G while the connectors remain medians
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §3.5.4 printed 37 PDF 45 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(18)
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-17 Kiepert specialization
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-63, B3-DM-64, B3-DM-65／SYMBOLIC_CERTIFICATE B3-DM-63, B3-DM-64, B3-DM-65
- 本地有限精确复算 B3-DM-63, B3-DM-64, B3-DM-65／FINITE_COMPUTED local B3-DM-63, B3-DM-64, B3-DM-65
dependencies:
- B3-AX-02
- B3-AX-09
- T04-O10
dedup_key: (point; inward equilateral-center perspector with negative branch; reference ABC; inward equilateral-center branch;
  nondegenerate triangle with all center connectors defined; reciprocal coordinates additionally require three nonzero original
  denominators and nonzero coordinate sum)
verification:
- B3-DM-63
- B3-DM-64
- B3-DM-65
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O17｜Feuerbach 点｜B3-R7-C024

```yaml
id: T02-O17
kind: OBJECT
status: ACTIVE
title_zh: Feuerbach 点
title_en: Feuerbach point
aliases:
- F
- 费尔巴哈点
- X(11)@2026-12-07
sector: T02
definition: '对象类型：点；构造步骤：非等边三角形中九点圆与内切圆的唯一内切接触点；坐标表示：barycentric (sigma-a)(b-c)^2:(sigma-b)(c-a)^2:(sigma-c)(a-b)^2；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T02-O21、T02-O25；主／别名裁决：NEW／Object type: point; construction: unique internal-tangency contact of the nine-point
  circle and incircle in a non-equilateral triangle; coordinate representation: barycentric (sigma-a)(b-c)^2:(sigma-b)(c-a)^2:(sigma-c)(a-b)^2;
  parameters and branches: none beyond the reference triangle ABC; related objects: T02-O21, T02-O25; principal/alias decision:
  NEW'
domain: 非退化且非等边三角形；等边情形不指定唯一 Feuerbach 点／nondegenerate non-equilateral triangle; no unique Feuerbach point is designated in
  the equilateral case
degeneracy: '等腰保持镜像约束；等边时内切圆与九点圆重合且本卡坐标为 0:0:0，不指定唯一接触点；直角按原式检查零坐标与零分母；非等边等腰可有唯一接触点／isosceles inputs preserve mirror constraints; in an equilateral triangle the incircle and nine-point circle coincide and this card gives 0:0:0, so no unique contact point is designated; right triangles are checked for zero coordinates and zero denominators in the original formula; a non-equilateral isosceles triangle can have a unique contact point'
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §6.2–§6.3 and §6.4 exercise 3
  printed 77–79 and 90 PDF 85–87 and 98 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(11)
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-11
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-63, B3-DM-64, B3-DM-66／SYMBOLIC_CERTIFICATE B3-DM-63, B3-DM-64, B3-DM-66
- 本地有限精确复算 B3-DM-63, B3-DM-64, B3-DM-66／FINITE_COMPUTED local B3-DM-63, B3-DM-64, B3-DM-66
- 存在唯一性与坐标一般证明见 B3-THM-11／PROVED_HERE existence, uniqueness and coordinates in B3-THM-11
dependencies:
- B3-THM-11
- T02-O21
- T02-O25
dedup_key: (point; unique internal nine-point-circle/incircle contact with squared side-difference barycentrics; reference
  ABC; none beyond the reference triangle ABC; nondegenerate non-equilateral triangle; no unique Feuerbach point is designated
  in the equilateral case)
verification:
- B3-DM-63
- B3-DM-64
- B3-DM-66
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O18｜正向 Brocard 点｜B3-R7-C025

```yaml
id: T02-O18
kind: OBJECT
status: ACTIVE
title_zh: 正向 Brocard 点
title_en: Forward Brocard point
aliases:
- Omega_+
- Ω_+
- first Brocard point
sector: T02
definition: '对象类型：点；构造步骤：三个定向切弦圆的公共点，角关系为 ∠ABΩ=∠BCΩ=∠CAΩ；坐标表示：barycentric 1/c^2:1/a^2:1/b^2；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T02-O19、T02-O26；主／别名裁决：NEW／Object
  type: point; construction: common point of the three oriented tangent-chord circles, with angle relation ∠ABΩ=∠BCΩ=∠CAΩ;
  coordinate representation: barycentric 1/c^2:1/a^2:1/b^2; parameters and branches: none beyond the reference triangle ABC;
  related objects: T02-O19, T02-O26; principal/alias decision: NEW'
domain: 非退化实 Euclidean 三角形；构造坐标逐项合法／nondegenerate real Euclidean triangle; every constructive coordinate is separately valid
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; equilateral coincidences
  are conditional and do not merge constructions; right triangles are checked for zero coordinates and zero denominators in
  the original formula
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §6.4 printed 83–84 PDF 91–92
  PASSAGES
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-15
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-65／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-65
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-65／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-65
- 构造坐标一般证明见 B3-THM-15／PROVED_HERE construction and coordinates in B3-THM-15
dependencies:
- B3-AX-02
- B3-THM-15
- T02-O20
dedup_key: (point; forward oriented tangent-chord circle concurrence; reference ABC; none beyond the reference triangle ABC;
  nondegenerate real Euclidean triangle; every constructive coordinate is separately valid)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-65
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O19｜反向 Brocard 点｜B3-R7-C026

```yaml
id: T02-O19
kind: OBJECT
status: ACTIVE
title_zh: 反向 Brocard 点
title_en: Reverse Brocard point
aliases:
- Omega_-
- Ω_-
- second Brocard point
sector: T02
definition: '对象类型：点；构造步骤：正向 Brocard 点的等角共轭；反向角关系为 ∠BAΩ=∠CBΩ=∠ACΩ；坐标表示：barycentric 1/b^2:1/c^2:1/a^2；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T02-O18、T02-O26；主／别名裁决：NEW／Object
  type: point; construction: isogonal conjugate of the forward Brocard point, with reverse angle relation ∠BAΩ=∠CBΩ=∠ACΩ;
  coordinate representation: barycentric 1/b^2:1/c^2:1/a^2; parameters and branches: none beyond the reference triangle ABC;
  related objects: T02-O18, T02-O26; principal/alias decision: NEW'
domain: 非退化实 Euclidean 三角形；构造坐标逐项合法／nondegenerate real Euclidean triangle; every constructive coordinate is separately valid
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母；等边时正反向两点条件重合于 G，定向构造仍分卡／isosceles inputs preserve mirror constraints;
  equilateral coincidences are conditional and do not merge constructions; right triangles are checked for zero coordinates
  and zero denominators in the original formula; the forward and reverse points coincide conditionally at G in an equilateral
  triangle while their oriented constructions remain separate cards
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §6.4 printed 83–84 PDF 91–92
  PASSAGES
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-15
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-65／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-65
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-65／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-65
- 构造坐标一般证明见 B3-THM-15／PROVED_HERE construction and coordinates in B3-THM-15
dependencies:
- B3-AX-02
- B3-THM-13
- B3-THM-15
- T02-O18
- T05-O01
dedup_key: (point; reverse oriented Brocard construction by isogonal conjugacy; reference ABC; none beyond the reference triangle
  ABC; nondegenerate real Euclidean triangle; every constructive coordinate is separately valid)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-65
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O20｜外接圆｜B3-R7-C027

```yaml
id: T02-O20
kind: OBJECT
status: ACTIVE
title_zh: 外接圆
title_en: Circumcircle
aliases:
- circumscribed circle
- Gamma
sector: T02
definition: '对象类型：圆；构造步骤：经过 A,B,C 的唯一圆；坐标表示：center O; R=abc/(4 Delta); barycentric equation a^2 yz+b^2 zx+c^2 xy=0；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T02-O06、T02-O28、T06-O04；主／别名裁决：NEW／Object type: circle; construction: unique circle through A,B,C; coordinate representation:
  center O; R=abc/(4 Delta); barycentric equation a^2 yz+b^2 zx+c^2 xy=0; parameters and branches: none beyond the reference
  triangle ABC; related objects: T02-O06, T02-O28, T06-O04; principal/alias decision: NEW'
domain: 非退化实 Euclidean 三角形；半径为正／nondegenerate real Euclidean triangle; positive radius
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; equilateral coincidences
  are conditional and do not merge constructions; right triangles are checked for zero coordinates and zero denominators in
  the original formula
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §1.2.1 printed 5 PDF 13 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(3) circumcircle paragraph
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-07
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66
dependencies:
- B3-AX-01
- T02-O06
dedup_key: (circle; unique circle through the three reference vertices; reference ABC; none beyond the reference triangle
  ABC; nondegenerate real Euclidean triangle; positive radius)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-66
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O21｜内切圆｜B3-R7-C028

```yaml
id: T02-O21
kind: OBJECT
status: ACTIVE
title_zh: 内切圆
title_en: Incircle
aliases:
- inscribed circle
- I-circle
sector: T02
definition: '对象类型：圆；构造步骤：与三条边段均相切的圆，圆心为 I；坐标表示：center I=a:b:c; r=2 Delta/(a+b+c)；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T02-O01、T02-O10、T02-O17；主／别名裁决：NEW／Object
  type: circle; construction: circle tangent to all three side segments, with center I; coordinate representation: center
  I=a:b:c; r=2 Delta/(a+b+c); parameters and branches: none beyond the reference triangle ABC; related objects: T02-O01, T02-O10,
  T02-O17; principal/alias decision: NEW'
domain: 非退化实 Euclidean 三角形；半径为正／nondegenerate real Euclidean triangle; positive radius
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; equilateral coincidences
  are conditional and do not merge constructions; right triangles are checked for zero coordinates and zero denominators in
  the original formula
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §1.2.2 printed 5 PDF 13 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(1)
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-08 and B3-THM-11
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66
dependencies:
- B3-AX-01
- T02-O01
dedup_key: (circle; internally tangent circle centered at the incenter with inradius branch; reference ABC; none beyond the
  reference triangle ABC; nondegenerate real Euclidean triangle; positive radius)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-66
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O22｜A 旁切圆｜B3-R7-C029

```yaml
id: T02-O22
kind: OBJECT
status: ACTIVE
title_zh: A 旁切圆
title_en: A-excircle
aliases:
- A-excircle
- I_a
sector: T02
definition: '对象类型：圆；构造步骤：A 旁心为圆心，与对应边及另两边延长线相切的旁切圆；坐标表示：center I_a; radius r_a=2 Delta/(-a+b+c)；参数与分支：固定 A 顶点与对应旁切分支；相关对象：T02-O02、T02-O11、T02-O25；主／别名裁决：NEW／Object
  type: circle; construction: excircle centered at the A-excenter and tangent to the corresponding side and the extensions
  of the other two sides; coordinate representation: center I_a; radius r_a=2 Delta/(-a+b+c); parameters and branches: fixed
  A vertex and corresponding excircle branch; related objects: T02-O02, T02-O11, T02-O25; principal/alias decision: NEW'
domain: 非退化实 Euclidean 三角形；半径为正／nondegenerate real Euclidean triangle; positive radius
degeneracy: '等腰保持镜像约束；等边时三个旁切圆心彼此及与共同中心均不重合，三个圆也不合并；只登记条件对称；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; in an equilateral triangle the three excircle centers are distinct from one another and from the common center, and the three circles are not merged; only conditional symmetry is recorded; right triangles are checked for zero coordinates and zero denominators in the original formula'
sources:
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(1) excenter and exradius
  paragraphs
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §4.6.1 printed 58 PDF 66 PASSAGES
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66
dependencies:
- B3-AX-01
- T02-O02
dedup_key: (circle; A-excenter circle with signed exradius denominator branch; reference ABC; fixed A vertex and corresponding
  excircle branch; nondegenerate real Euclidean triangle; positive radius)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-66
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O23｜B 旁切圆｜B3-R7-C030

```yaml
id: T02-O23
kind: OBJECT
status: ACTIVE
title_zh: B 旁切圆
title_en: B-excircle
aliases:
- B-excircle
- I_b
sector: T02
definition: '对象类型：圆；构造步骤：B 旁心为圆心，与对应边及另两边延长线相切的旁切圆；坐标表示：center I_b; radius r_b=2 Delta/(a-b+c)；参数与分支：固定 B 顶点与对应旁切分支；相关对象：T02-O03、T02-O11、T02-O25；主／别名裁决：NEW／Object
  type: circle; construction: excircle centered at the B-excenter and tangent to the corresponding side and the extensions
  of the other two sides; coordinate representation: center I_b; radius r_b=2 Delta/(a-b+c); parameters and branches: fixed
  B vertex and corresponding excircle branch; related objects: T02-O03, T02-O11, T02-O25; principal/alias decision: NEW'
domain: 非退化实 Euclidean 三角形；半径为正／nondegenerate real Euclidean triangle; positive radius
degeneracy: '等腰保持镜像约束；等边时三个旁切圆心彼此及与共同中心均不重合，三个圆也不合并；只登记条件对称；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; in an equilateral triangle the three excircle centers are distinct from one another and from the common center, and the three circles are not merged; only conditional symmetry is recorded; right triangles are checked for zero coordinates and zero denominators in the original formula'
sources:
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(1) excenter and exradius
  paragraphs
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §4.6.1 printed 58 PDF 66 PASSAGES
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66
dependencies:
- B3-AX-01
- T02-O03
dedup_key: (circle; B-excenter circle with signed exradius denominator branch; reference ABC; fixed B vertex and corresponding
  excircle branch; nondegenerate real Euclidean triangle; positive radius)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-66
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O24｜C 旁切圆｜B3-R7-C031

```yaml
id: T02-O24
kind: OBJECT
status: ACTIVE
title_zh: C 旁切圆
title_en: C-excircle
aliases:
- C-excircle
- I_c
sector: T02
definition: '对象类型：圆；构造步骤：C 旁心为圆心，与对应边及另两边延长线相切的旁切圆；坐标表示：center I_c; radius r_c=2 Delta/(a+b-c)；参数与分支：固定 C 顶点与对应旁切分支；相关对象：T02-O04、T02-O11、T02-O25；主／别名裁决：NEW／Object
  type: circle; construction: excircle centered at the C-excenter and tangent to the corresponding side and the extensions
  of the other two sides; coordinate representation: center I_c; radius r_c=2 Delta/(a+b-c); parameters and branches: fixed
  C vertex and corresponding excircle branch; related objects: T02-O04, T02-O11, T02-O25; principal/alias decision: NEW'
domain: 非退化实 Euclidean 三角形；半径为正／nondegenerate real Euclidean triangle; positive radius
degeneracy: '等腰保持镜像约束；等边时三个旁切圆心彼此及与共同中心均不重合，三个圆也不合并；只登记条件对称；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; in an equilateral triangle the three excircle centers are distinct from one another and from the common center, and the three circles are not merged; only conditional symmetry is recorded; right triangles are checked for zero coordinates and zero denominators in the original formula'
sources:
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(1) excenter and exradius
  paragraphs
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §4.6.1 printed 58 PDF 66 PASSAGES
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66
dependencies:
- B3-AX-01
- T02-O04
dedup_key: (circle; C-excenter circle with signed exradius denominator branch; reference ABC; fixed C vertex and corresponding
  excircle branch; nondegenerate real Euclidean triangle; positive radius)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-66
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O25｜九点圆｜B3-R7-C032

```yaml
id: T02-O25
kind: OBJECT
status: ACTIVE
title_zh: 九点圆
title_en: Nine-point circle
aliases:
- Feuerbach circle
- N-circle
sector: T02
definition: '对象类型：圆；构造步骤：经过三边中点的圆；B3-THM-06 证明其也经过三高足与三个顶垂中点；坐标表示：center N=(O+H)/2; radius R/2；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T02-O08、T02-O17、T04-O01、T04-O07；主／别名裁决：NEW／Object
  type: circle; construction: circle through the three side midpoints; B3-THM-06 proves that it also passes through the altitude
  feet and vertex–orthocenter midpoints; coordinate representation: center N=(O+H)/2; radius R/2; parameters and branches:
  none beyond the reference triangle ABC; related objects: T02-O08, T02-O17, T04-O01, T04-O07; principal/alias decision: NEW'
domain: 非退化实 Euclidean 三角形；半径为正／nondegenerate real Euclidean triangle; positive radius
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; equilateral coincidences
  are conditional and do not merge constructions; right triangles are checked for zero coordinates and zero denominators in
  the original formula
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §2.2.1–§2.2.3 printed 17–18 PDF
  25–26 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(5)
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-06
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66
- 九点共圆一般证明见 B3-THM-06／PROVED_HERE nine-point concyclicity in B3-THM-06
dependencies:
- B3-AX-02
- B3-THM-06
- T02-O08
- T04-O01
dedup_key: (circle; side-midpoint circumcircle with midpoint OH center and half circumradius; reference ABC; none beyond the
  reference triangle ABC; nondegenerate real Euclidean triangle; positive radius)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-66
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O26｜Brocard 圆｜B3-R7-C033

```yaml
id: T02-O26
kind: OBJECT
status: ACTIVE
title_zh: Brocard 圆
title_en: Brocard circle
aliases:
- OK-diameter circle
sector: T02
definition: '对象类型：圆；构造步骤：以 O,K 为直径端点的圆；Yiu 的三点圆构造由 B3-THM-16 与本定义等价；坐标表示：(X-O)·(X-K)=0; projective form Gamma(X)-a^2b^2c^2/(a^2+b^2+c^2)*(x+y+z)*(x/a^2+y/b^2+z/c^2)=0；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T02-O29、T02-O18、T02-O19；主／别名裁决：NEW／Object type: circle; construction: circle with O and K as diameter endpoints;
  Yiu’s three-point circle construction is proved equivalent in B3-THM-16; coordinate representation: (X-O)·(X-K)=0; projective
  form Gamma(X)-a^2b^2c^2/(a^2+b^2+c^2)*(x+y+z)*(x/a^2+y/b^2+z/c^2)=0; parameters and branches: none beyond the reference
  triangle ABC; related objects: T02-O29, T02-O18, T02-O19; principal/alias decision: NEW'
domain: 非退化且非等边三角形，O≠K，半径 |OK|/2>0；等边只保留退化点圆记录／nondegenerate non-equilateral triangle with O and K distinct and positive radius
  |OK|/2; only a degenerate point-circle record remains in the equilateral case
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母；等边时 O=K=G，圆退化为点圆，不能称通常圆／isosceles inputs preserve mirror constraints;
  equilateral coincidences are conditional and do not merge constructions; right triangles are checked for zero coordinates
  and zero denominators in the original formula; in an equilateral triangle O=K=G and the circle degenerates to a point circle,
  not an ordinary circle
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §6.4 exercise 2 printed 84 PDF
  92 PASSAGES
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-16
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66
- 直径方程与构造等价一般证明见 B3-THM-16／PROVED_HERE diameter equation and construction equivalence in B3-THM-16
dependencies:
- B3-AX-02
- B3-THM-16
- T02-O06
- T02-O12
- T02-O18
- T02-O19
dedup_key: (circle; OK-diameter circle with proved three-point construction equivalence; reference ABC; none beyond the reference
  triangle ABC; nondegenerate non-equilateral triangle with O and K distinct and positive radius |OK|/2; only a degenerate
  point-circle record remains in the equilateral case)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-66
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O27｜Euler 线｜B3-R7-C034

```yaml
id: T02-O27
kind: OBJECT
status: ACTIVE
title_zh: Euler 线
title_en: Euler line
aliases:
- 欧拉线
- OH-line
sector: T02
definition: '对象类型：直线；构造步骤：非等边时经过 O,G,H 的唯一直线；坐标表示：line OH; G divides OH with OG:GH=1:2；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T02-O05、T02-O06、T02-O07；主／别名裁决：NEW／Object
  type: line; construction: unique line through O,G,H in a non-equilateral triangle; coordinate representation: line OH; G
  divides OH with OG:GH=1:2; parameters and branches: none beyond the reference triangle ABC; related objects: T02-O05, T02-O06,
  T02-O07; principal/alias decision: NEW'
domain: 非退化且非等边三角形；O=G=H 时不指定唯一 Euler 线／nondegenerate non-equilateral triangle; no unique Euler line is designated when O=G=H
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母；等边时三心重合，任意选线都不是本卡允许操作／isosceles inputs preserve mirror constraints; equilateral
  coincidences are conditional and do not merge constructions; right triangles are checked for zero coordinates and zero denominators
  in the original formula; the three centers coincide in an equilateral triangle, and arbitrarily selecting a line is not
  permitted
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §2.1.1–§2.1.3 printed 15–16 PDF
  23–24 PASSAGES
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-05
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-63, B3-DM-64, B3-DM-66／SYMBOLIC_CERTIFICATE B3-DM-63, B3-DM-64, B3-DM-66
- 本地有限精确复算 B3-DM-63, B3-DM-64, B3-DM-66／FINITE_COMPUTED local B3-DM-63, B3-DM-64, B3-DM-66
- 共线与分比一般证明见 B3-THM-05／PROVED_HERE collinearity and ratio in B3-THM-05
dependencies:
- B3-AX-01
- B3-THM-05
- T02-O05
- T02-O06
- T02-O07
dedup_key: (line; unique circumcenter–orthocenter line with centroid ratio; reference ABC; none beyond the reference triangle
  ABC; nondegenerate non-equilateral triangle; no unique Euler line is designated when O=G=H)
verification:
- B3-DM-63
- B3-DM-64
- B3-DM-66
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O28｜Simson 线｜B3-R7-C035

```yaml
id: T02-O28
kind: OBJECT
status: ACTIVE
title_zh: Simson 线
title_en: Simson line
aliases:
- Simson–Wallace line
- s(P)
sector: T02
definition: '对象类型：直线；构造步骤：对外接圆上点 P 作三边线垂足，经过三个共线垂足的直线；坐标表示：s(P)=line through A[P],B[P],C[P], with pedal coordinates from T04-O02；参数与分支：参数
  P 位于外接圆；P 为顶点时仍按实际垂足判定；相关对象：T02-O20、T04-O02；主／别名裁决：NEW／Object type: line; construction: for P on the circumcircle, the line
  through its three collinear pedals on the sidelines; coordinate representation: s(P)=line through A[P],B[P],C[P], with pedal
  coordinates from T04-O02; parameters and branches: parameter P lies on the circumcircle; a vertex input is still decided
  by its actual pedals; related objects: T02-O20, T04-O02; principal/alias decision: NEW'
domain: 非退化参照三角形及外接圆上的有限点 P；三垂足确定唯一直线／nondegenerate reference and a finite point P on its circumcircle, with the pedals determining
  one line
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母；P 为顶点或直角参照不预先拒绝，须检查垂足是否仍确定唯一直线／isosceles inputs preserve mirror constraints;
  equilateral coincidences are conditional and do not merge constructions; right triangles are checked for zero coordinates
  and zero denominators in the original formula; a vertex P or right reference is not rejected in advance; the pedals must
  still determine a unique line
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §2.3.1 and §5.3 printed 20 and
  65 PDF 28 and 73 PASSAGES
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-07
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-63, B3-DM-64, B3-DM-66／SYMBOLIC_CERTIFICATE B3-DM-63, B3-DM-64, B3-DM-66
- 本地有限精确复算 B3-DM-63, B3-DM-64, B3-DM-66／FINITE_COMPUTED local B3-DM-63, B3-DM-64, B3-DM-66
- 垂足共线判据一般证明见 B3-THM-07／PROVED_HERE pedal-collinearity criterion in B3-THM-07
dependencies:
- B3-AX-02
- B3-THM-07
- T02-O20
- T04-O02
dedup_key: (line; circumcircle-point pedal-collinearity line; reference ABC; parameter P lies on the circumcircle; a vertex
  input is still decided by its actual pedals; nondegenerate reference and a finite point P on its circumcircle, with the
  pedals determining one line)
verification:
- B3-DM-63
- B3-DM-64
- B3-DM-66
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O29｜Brocard 轴｜B3-R7-C036

```yaml
id: T02-O29
kind: OBJECT
status: ACTIVE
title_zh: Brocard 轴
title_en: Brocard axis
aliases:
- OK-axis
sector: T02
definition: '对象类型：直线；构造步骤：非等边时直线 OK；坐标表示：(b^2-c^2)x/a^2+(c^2-a^2)y/b^2+(a^2-b^2)z/c^2=0；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T02-O26、T06-O03；主／别名裁决：NEW／Object
  type: line; construction: line OK in a non-equilateral triangle; coordinate representation: (b^2-c^2)x/a^2+(c^2-a^2)y/b^2+(a^2-b^2)z/c^2=0;
  parameters and branches: none beyond the reference triangle ABC; related objects: T02-O26, T06-O03; principal/alias decision:
  NEW'
domain: 非退化且非等边三角形，O≠K／nondegenerate non-equilateral triangle with O and K distinct
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母；等边时三系数全零且 O=K，轴不唯一／isosceles inputs preserve mirror constraints; equilateral
  coincidences are conditional and do not merge constructions; right triangles are checked for zero coordinates and zero denominators
  in the original formula; all three coefficients vanish and O=K in an equilateral triangle, so the axis is not unique
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §11.3.4 definition sentence printed
  134 PDF 142 PASSAGES
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-16
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-63, B3-DM-64, B3-DM-66／SYMBOLIC_CERTIFICATE B3-DM-63, B3-DM-64, B3-DM-66
- 本地有限精确复算 B3-DM-63, B3-DM-64, B3-DM-66／FINITE_COMPUTED local B3-DM-63, B3-DM-64, B3-DM-66
- 方程与等边失效一般证明见 B3-THM-16／PROVED_HERE equation and equilateral failure in B3-THM-16
dependencies:
- B3-AX-02
- B3-THM-16
- T02-O06
- T02-O12
dedup_key: (line; circumcenter–symmedian-point line with squared-side linear form; reference ABC; none beyond the reference
  triangle ABC; nondegenerate non-equilateral triangle with O and K distinct)
verification:
- B3-DM-63
- B3-DM-64
- B3-DM-66
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

### T03 坐标与中心函数

#### T03-O01｜齐次重心坐标｜B3-R7-C037

```yaml
id: T03-O01
kind: OBJECT
status: ACTIVE
title_zh: 齐次重心坐标
title_en: Homogeneous barycentric coordinates
aliases:
- homogeneous barycentrics
- 面积坐标（齐次形式）
sector: T03
definition: '对象类型：坐标表示接口；构造步骤：对非零三元组按非零公共缩放取等价类，并以有向面积比解释有限点；坐标表示：P=x:y:z，(x:y:z)∼(λx:λy:λz)，λ≠0；有限点满足 x:y:z=[PBC]:[PCA]:[PAB]；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T03-O02、T03-O03、T03-O09；主／别名裁决：NEW／Object type: coordinate-representation interface; construction: take equivalence
  classes of nonzero triples under nonzero scaling, with signed-area ratios interpreting finite points; coordinate representation:
  P=x:y:z, (x:y:z)∼(λx:λy:λz), λ≠0; for finite points x:y:z=[PBC]:[PCA]:[PAB]; parameters and branches: none beyond the reference
  triangle ABC; related objects: T03-O02, T03-O03, T03-O09; principal/alias decision: NEW'
domain: 非退化参照三角形；三元组非零；有限仿射解释另需坐标和非零／nondegenerate reference; nonzero triple; finite affine interpretation additionally requires
  nonzero coordinate sum
degeneracy: 零三元组拒绝；坐标和为零只表示无穷远方向；边上点允许一个坐标为零；特殊三角形不改变等价规则／zero triple rejected; zero sum gives only a direction at infinity;
  a sideline point may have one zero coordinate; special triangles do not alter the equivalence rule
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §3.1.1 printed 25 PDF 33 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-03
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-67／SYMBOLIC_CERTIFICATE B3-DM-67
- 本地有限精确复算 B3-DM-67／FINITE_COMPUTED local B3-DM-67
- 项目内一般证明见 B3-AX-03／PROVED_HERE general compatibility in B3-AX-03
dependencies:
- B3-AX-01
- B3-AX-03
dedup_key: (coordinate-representation interface; nonzero scaled area/mass triple for a projective point; reference ABC; none
  beyond the reference triangle ABC; nondegenerate reference; nonzero triple; finite affine interpretation additionally requires
  nonzero coordinate sum)
verification:
- B3-DM-67
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T03-O02｜绝对重心坐标｜B3-R7-C038

```yaml
id: T03-O02
kind: OBJECT
status: ACTIVE
title_zh: 绝对重心坐标
title_en: Absolute barycentric coordinates
aliases:
- normalized barycentrics
- 仿射重心坐标
sector: T03
definition: '对象类型：仿射坐标表示接口；构造步骤：把坐标和非零的齐次重心三元组归一化为权重和 1，再作顶点仿射组合；坐标表示：P=(xA+yB+zC)/(x+y+z)；绝对权重为 x/(x+y+z),y/(x+y+z),z/(x+y+z)；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T03-O01、T03-O09；主／别名裁决：NEW／Object type: affine coordinate-representation interface; construction: normalize a homogeneous
  barycentric triple with nonzero sum to weights of sum one, then take the affine combination of vertices; coordinate representation:
  P=(xA+yB+zC)/(x+y+z); absolute weights are x/(x+y+z), y/(x+y+z), z/(x+y+z); parameters and branches: none beyond the reference
  triangle ABC; related objects: T03-O01, T03-O09; principal/alias decision: NEW'
domain: 输入三元组非零且 x+y+z≠0；输出为有限点／nonzero input triple with x+y+z≠0; output is a finite point
degeneracy: 坐标和为零明确拒绝；等腰、等边、直角与边上有限点均可直接归一化；不得把方向强行补成普通点／zero coordinate sum is expressly rejected; isosceles, equilateral,
  right and finite sideline cases normalize directly; a direction is never forced into an ordinary point
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §3.1.2 printed 26 PDF 34 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-03
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-67／SYMBOLIC_CERTIFICATE B3-DM-67
- 本地有限精确复算 B3-DM-67／FINITE_COMPUTED local B3-DM-67
- 项目内一般证明见 B3-AX-03／PROVED_HERE general compatibility in B3-AX-03
dependencies:
- B3-AX-03
- T03-O01
dedup_key: (affine coordinate-representation interface; unit-sum affine weights of a finite point; reference ABC; none beyond
  the reference triangle ABC; nonzero input triple with x+y+z≠0; output is a finite point)
verification:
- B3-DM-67
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T03-O03｜齐次三线坐标｜B3-R7-C039

```yaml
id: T03-O03
kind: OBJECT
status: ACTIVE
title_zh: 齐次三线坐标
title_en: Homogeneous trilinear coordinates
aliases:
- trilinears
- 三线坐标
sector: T03
definition: '对象类型：坐标表示接口；构造步骤：有限点取到三条有向边线的有向距离之比，再按非零缩放取等价类；无穷远处仅作代数射影扩张；坐标表示：P=(d_a:d_b:d_c)；换算为重心坐标 a d_a:b d_b:c d_c，反向为
  x/a:y/b:z/c；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T03-O01、T03-O09；主／别名裁决：NEW／Object type: coordinate-representation interface; construction:
  for a finite point take ratios of directed distances to the oriented sidelines, then quotient by nonzero scaling; at infinity
  retain only the algebraic projective extension; coordinate representation: P=(d_a:d_b:d_c); conversion to barycentrics is
  a d_a:b d_b:c d_c, and conversely x/a:y/b:z/c; parameters and branches: none beyond the reference triangle ABC; related
  objects: T03-O01, T03-O09; principal/alias decision: NEW'
domain: 非退化参照三角形；三线三元组非零；有向距离解释只直接用于有限点；反向换算分母 a,b,c 非零／nondegenerate reference; nonzero trilinear triple; the directed-distance
  interpretation applies directly to finite points; a,b,c are nonzero in the reverse conversion
degeneracy: 零三元组拒绝；三线距离全零不是普通点；重心坐标和为零时对应 ad_a+bd_b+cd_c=0；边上点允许一个有向距离为零／zero triple rejected; three zero distances do not
  define an ordinary point; zero barycentric sum corresponds to ad_a+bd_b+cd_c=0; one directed distance may vanish at a sideline
  point
sources:
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only NOTATION AND COORDINATES
  PASSAGES DATABASE_ASSERTION
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-06
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-67／SYMBOLIC_CERTIFICATE B3-DM-67
- 本地有限精确复算 B3-DM-67／FINITE_COMPUTED local B3-DM-67
- 项目内一般证明见 B3-AX-06／PROVED_HERE general compatibility in B3-AX-06
dependencies:
- B3-AX-01
- B3-AX-06
- T03-O01
dedup_key: (coordinate-representation interface; scaled directed-sideline-distance triple with side-length conversion; reference
  ABC; none beyond the reference triangle ABC; nondegenerate reference; nonzero trilinear triple; the directed-distance interpretation
  applies directly to finite points; a,b,c are nonzero in the reverse conversion)
verification:
- B3-DM-67
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T03-O04｜Conway 记法｜B3-R7-C040

```yaml
id: T03-O04
kind: OBJECT
status: ACTIVE
title_zh: Conway 记法
title_en: Conway notation
aliases:
- Conway quantities
- S_A,S_B,S_C 记法
sector: T03
definition: '对象类型：度量符号系统；构造步骤：由三边长定义 S_A,S_B,S_C，并以 S=2[ABC] 记录二倍有向面积；坐标公式须保留原定义域；坐标表示：S_A=(b²+c²-a²)/2，S_B=(c²+a²-b²)/2，S_C=(a²+b²-c²)/2；S_AS_B+S_BS_C+S_CS_A=S²；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T04-O10、T02-O06、T02-O07；主／别名裁决：NEW／Object type: metric notation system; construction: define S_A,S_B,S_C from the
  sidelengths and set S=2[ABC]; every coordinate formula retains its original domain; coordinate representation: S_A=(b²+c²-a²)/2,
  S_B=(c²+a²-b²)/2, S_C=(a²+b²-c²)/2; S_AS_B+S_BS_C+S_CS_A=S²; parameters and branches: none beyond the reference triangle
  ABC; related objects: T04-O10, T02-O06, T02-O07; principal/alias decision: NEW'
domain: 正边长满足严格三角不等式；S≠0；S 的符号随参照方向／positive sidelengths satisfy strict triangle inequalities; S≠0; the sign of S follows
  the reference orientation
degeneracy: 直角使相应 S_A,S_B 或 S_C 为零而非符号系统失效；等边不合并不同构造；cot 表示在直角等端点须先查分母／a right angle makes the corresponding S_A,S_B or S_C
  zero without invalidating the notation; equilateral coincidence does not merge constructions; cotangent formulas require
  denominator checks at right-angle endpoints
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §3.4.1–§3.4.2 printed 33–34 PDF
  41–42 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-02
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-64, B3-DM-67／SYMBOLIC_CERTIFICATE B3-DM-64, B3-DM-67
- 本地有限精确复算 B3-DM-64, B3-DM-67／FINITE_COMPUTED local B3-DM-64, B3-DM-67
- 项目内一般证明见 B3-AX-02／PROVED_HERE general compatibility in B3-AX-02
dependencies:
- B3-AX-01
- B3-AX-02
dedup_key: (metric notation system; Conway metric symbols derived from ordered reference sidelengths; reference ABC; none
  beyond the reference triangle ABC; positive sidelengths satisfy strict triangle inequalities; S≠0; the sign of S follows
  the reference orientation)
verification:
- B3-DM-64
- B3-DM-67
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T03-O05｜中心函数｜B3-R7-C041

```yaml
id: T03-O05
kind: OBJECT
status: ACTIVE
title_zh: 中心函数
title_en: Center function
aliases:
- project-internal center function
- 项目内中心函数接口
sector: T03
definition: '对象类型：函数接口；构造步骤：在指定稳定定义域上给出具有共同齐次次数且满足 f(a,c,b)=f(a,b,c) 的实函数，再循环生成三元组；坐标表示：F_f=f(a,b,c):f(b,c,a):f(c,a,b)；f(λa,λb,λc)=λ^h
  f(a,b,c)；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T03-O06、T03-O07；主／别名裁决：NEW／Object type: function interface; construction: on a specified
  stable domain give a real function of common homogeneous degree satisfying f(a,c,b)=f(a,b,c), then generate a triple cyclically;
  coordinate representation: F_f=f(a,b,c):f(b,c,a):f(c,a,b); f(λa,λb,λc)=λ^h f(a,b,c); parameters and branches: none beyond
  the reference triangle ABC; related objects: T03-O06, T03-O07; principal/alias decision: NEW'
domain: 定义域对循环、b/c 交换和正缩放稳定；所有分母与分支明示；输出三元组非零／domain stable under cycles, b/c interchange and positive scaling; all denominators
  and branches stated; output triple nonzero
degeneracy: 特殊三角形可产生零三元组并须拒绝；坐标和为零仅为中心方向；不同次数函数不得直接混合；不默认连续性／special triangles may produce a zero triple and must be rejected;
  zero sum yields only a center direction; functions of different degrees are not mixed directly; continuity is not assumed
sources:
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-07
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, R1 §2, v0.1@2026-12-07 T03 center-function seed
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 精确符号证书 B3-DM-67, B3-DM-69／SYMBOLIC_CERTIFICATE B3-DM-67, B3-DM-69
- 本地有限精确复算 B3-DM-67, B3-DM-69／FINITE_COMPUTED local B3-DM-67, B3-DM-69
- 项目内一般证明见 B3-AX-07／PROVED_HERE general compatibility in B3-AX-07
dependencies:
- B3-AX-07
- T03-O01
dedup_key: (function interface; homogeneous mirror-compatible scalar function generating a cyclic center triple; reference
  ABC; none beyond the reference triangle ABC; domain stable under cycles, b/c interchange and positive scaling; all denominators
  and branches stated; output triple nonzero)
verification:
- B3-DM-67
- B3-DM-69
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T03-O06｜循环表示｜B3-R7-C042

```yaml
id: T03-O06
kind: OBJECT
status: ACTIVE
title_zh: 循环表示
title_en: Cyclic representation
aliases:
- cyclic triple
- 循环三元组
sector: T03
definition: '对象类型：坐标生成规则；构造步骤：固定 A→B→C→A 的循环次序，将同一标量表达式依次作用于 (a,b,c),(b,c,a),(c,a,b)；坐标表示：Cyc(f)=(f(a,b,c):f(b,c,a):f(c,a,b))；∑cyc
  g(a,b,c)=g(a,b,c)+g(b,c,a)+g(c,a,b)；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T03-O05、T03-O07；主／别名裁决：NEW／Object type: coordinate-generation
  rule; construction: fix the cycle A→B→C→A and apply the same scalar expression successively to (a,b,c),(b,c,a),(c,a,b);
  coordinate representation: Cyc(f)=(f(a,b,c):f(b,c,a):f(c,a,b)); ∑cyc g(a,b,c)=g(a,b,c)+g(b,c,a)+g(c,a,b); parameters and
  branches: none beyond the reference triangle ABC; related objects: T03-O05, T03-O07; principal/alias decision: NEW'
domain: 三个循环输入均在定义域内；作为点坐标时结果非零；求和时各项同次且可比较／all three cyclic inputs lie in the domain; as point coordinates the result is
  nonzero; summed terms have common degree and are comparable
degeneracy: 只写前两项加省略号不构成完整定义；循环不自动蕴含镜像对称；零三元组与坐标和为零分别处理／writing two terms with ellipses is not a complete definition; cyclicity
  does not imply mirror symmetry; zero triple and zero coordinate sum are handled separately
sources:
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-07
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §4.1.1 printed 41 PDF 49 PASSAGES
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-67／SYMBOLIC_CERTIFICATE B3-DM-67
- 本地有限精确复算 B3-DM-67／FINITE_COMPUTED local B3-DM-67
dependencies:
- B3-AX-07
- T03-O05
dedup_key: (coordinate-generation rule; three-term cyclic permutation representation with fixed reference order; reference
  ABC; none beyond the reference triangle ABC; all three cyclic inputs lie in the domain; as point coordinates the result
  is nonzero; summed terms have common degree and are comparable)
verification:
- B3-DM-67
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T03-O07｜对称表示｜B3-R7-C043

```yaml
id: T03-O07
kind: OBJECT
status: ACTIVE
title_zh: 对称表示
title_en: Symmetric representation
aliases:
- symmetrized expression
- 对称化表达式
sector: T03
definition: '对象类型：代数生成规则；构造步骤：对明示的置换群作用求和或列出全部像；镜像对称只交换 B,C，全对称则遍历六个排列；坐标表示：Sym_6(g)=∑_{σ∈S3}g(σ(a,b,c))；镜像条件 f(a,c,b)=f(a,b,c)；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T03-O05、T03-O06；主／别名裁决：NEW／Object type: algebraic-generation rule; construction: sum over or list all images under
  an expressly stated permutation group; mirror symmetry interchanges B,C, while full symmetry traverses all six permutations;
  coordinate representation: Sym_6(g)=∑_{σ∈S3}g(σ(a,b,c)); the mirror condition is f(a,c,b)=f(a,b,c); parameters and branches:
  none beyond the reference triangle ABC; related objects: T03-O05, T03-O06; principal/alias decision: NEW'
domain: 所有被调用的置换输入均在定义域内且项可比较；须标明是镜像对称还是全 S3 对称／every permuted input lies in the domain and terms are comparable; mirror symmetry
  and full S3 symmetry must be distinguished
degeneracy: 不得把三项循环和当成六项全对称和；对称化不能消去零分母、零三元组或分支拒绝；等腰镜像重合不减少定义检查／a three-term cyclic sum is not a six-term full symmetric sum;
  symmetrization cannot erase zero-denominator, zero-triple or branch rejection; isosceles mirror coincidence does not reduce
  domain checks
sources:
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-07
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, R1 §2, v0.1@2026-12-07 T03 cyclic and symmetric representation seed
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 精确符号证书 B3-DM-67／SYMBOLIC_CERTIFICATE B3-DM-67
- 本地有限精确复算 B3-DM-67／FINITE_COMPUTED local B3-DM-67
dependencies:
- B3-AX-07
- T03-O06
dedup_key: (algebraic-generation rule; expressly grouped permutation-symmetrized algebraic representation; reference ABC;
  none beyond the reference triangle ABC; every permuted input lies in the domain and terms are comparable; mirror symmetry
  and full S3 symmetry must be distinguished)
verification:
- B3-DM-67
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T03-O08｜边线｜B3-R7-C044

```yaml
id: T03-O08
kind: OBJECT
status: ACTIVE
title_zh: 边线
title_en: Sidelines
aliases:
- reference sidelines
- 参照三角形边线
sector: T03
definition: '对象类型：三条射影直线；构造步骤：分别连接 B,C，C,A，A,B，得到 BC,CA,AB；不以有限线段代替整条边线；坐标表示：BC:x=0，CA:y=0，AB:z=0；对偶坐标依次为 1:0:0、0:1:0、0:0:1；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T03-O01、T03-O09、T03-O10；主／别名裁决：NEW／Object type: three projective lines; construction: join B,C, C,A and A,B respectively
  to obtain BC,CA,AB; the full lines rather than finite segments are used; coordinate representation: BC:x=0, CA:y=0, AB:z=0;
  their dual coordinates are respectively 1:0:0, 0:1:0, 0:0:1; parameters and branches: none beyond the reference triangle
  ABC; related objects: T03-O01, T03-O09, T03-O10; principal/alias decision: NEW'
domain: 非退化参照三角形；使用齐次重心坐标／nondegenerate reference triangle; homogeneous barycentrics are used
degeneracy: 边上点包括顶点与无穷远方向，须由后续构造自行分案；等腰、等边和直角不改变方程；零三元组不是边上点／sideline points include vertices and directions at infinity,
  with later constructions making their own case splits; isosceles, equilateral and right triangles do not change the equations;
  the zero triple is not a sideline point
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §3.1.1–§3.1.2 printed 25–26 PDF
  33–34 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-05
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-67／SYMBOLIC_CERTIFICATE B3-DM-67
- 本地有限精确复算 B3-DM-67／FINITE_COMPUTED local B3-DM-67
dependencies:
- B3-AX-03
- B3-AX-05
- T03-O01
dedup_key: (three projective lines; three full reference sidelines with coordinate-zero equations; reference ABC; none beyond
  the reference triangle ABC; nondegenerate reference triangle; homogeneous barycentrics are used)
verification:
- B3-DM-67
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T03-O09｜无穷远方向｜B3-R7-C045

```yaml
id: T03-O09
kind: OBJECT
status: ACTIVE
title_zh: 无穷远方向
title_en: Direction at infinity
aliases:
- infinite point
- point at infinity
- 无穷远点（射影标签）
sector: T03
definition: '对象类型：射影方向对象；构造步骤：取坐标和为零的非零重心三元组，以形式向量表示平行方向，不作有限仿射规范化；坐标表示：Q=x:y:z，x+y+z=0；Dir(Q)=xA+yB+zC（形式向量）；Q∈L∞；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T03-O01、T03-O10；主／别名裁决：NEW／Object type: projective direction object; construction: take a nonzero barycentric triple
  of zero sum and use its formal vector to represent a parallel direction, without finite affine normalization; coordinate
  representation: Q=x:y:z with x+y+z=0; Dir(Q)=xA+yB+zC as a formal vector; Q∈L∞; parameters and branches: none beyond the
  reference triangle ABC; related objects: T03-O01, T03-O10; principal/alias decision: NEW'
domain: 三元组非零且坐标和为零；形式向量非零；非退化参照三角形／nonzero triple with zero coordinate sum; nonzero formal vector; nondegenerate reference
degeneracy: 仿射规范化明确拒绝；等腰、等边和直角不改变定义；边上无穷远方向允许一个坐标为零；不得与有限点混算距离／affine normalization is expressly rejected; isosceles, equilateral
  and right triangles do not change the definition; a sideline direction may have one zero coordinate; finite-point distance
  formulas are not applied
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §4.2.1–§4.2.2 printed 44 PDF
  52 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-04
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-67／SYMBOLIC_CERTIFICATE B3-DM-67
- 本地有限精确复算 B3-DM-67／FINITE_COMPUTED local B3-DM-67
- 项目内一般证明见 B3-AX-04／PROVED_HERE general compatibility in B3-AX-04
dependencies:
- B3-AX-03
- B3-AX-04
- T03-O01
dedup_key: (projective direction object; zero-sum nonzero homogeneous triple interpreted as a formal direction; reference
  ABC; none beyond the reference triangle ABC; nonzero triple with zero coordinate sum; nonzero formal vector; nondegenerate
  reference)
verification:
- B3-DM-67
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T03-O10｜无穷远线｜B3-R7-C046

```yaml
id: T03-O10
kind: OBJECT
status: ACTIVE
title_zh: 无穷远线
title_en: Line at infinity
aliases:
- L_infinity
- L∞
sector: T03
definition: '对象类型：射影直线；构造步骤：收集全部无穷远方向，在射影完备化中形成一条直线；坐标表示：L∞:x+y+z=0；对偶直线坐标 1:1:1；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T03-O09、T05-O01、T05-O02；主／别名裁决：NEW／Object
  type: projective line; construction: collect all directions at infinity into one line in the projective completion; coordinate
  representation: L∞:x+y+z=0; dual line coordinates 1:1:1; parameters and branches: none beyond the reference triangle ABC;
  related objects: T03-O09, T05-O01, T05-O02; principal/alias decision: NEW'
domain: 非退化参照三角形与齐次重心坐标；射影完备化已固定／nondegenerate reference with homogeneous barycentrics and fixed projective completion
degeneracy: 不与任何普通有限边线相同；等腰、等边和直角不改变方程；代入有限点前先要求坐标和非零；不能用作普通欧氏圆或距离对象／it is not an ordinary finite sideline; isosceles, equilateral
  and right triangles leave the equation unchanged; finite-point substitution first requires nonzero coordinate sum; it is
  not treated as a Euclidean circle or metric distance object
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §4.2.1 printed 44 PDF 52 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-04
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-67／SYMBOLIC_CERTIFICATE B3-DM-67
- 本地有限精确复算 B3-DM-67／FINITE_COMPUTED local B3-DM-67
- 项目内一般证明见 B3-AX-04／PROVED_HERE general compatibility in B3-AX-04
dependencies:
- B3-AX-04
- B3-AX-05
- T03-O09
dedup_key: (projective line; projective line whose points are exactly the zero-sum directions; reference ABC; none beyond
  the reference triangle ABC; nondegenerate reference with homogeneous barycentrics and fixed projective completion)
verification:
- B3-DM-67
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T03-O11｜tripole｜B3-R7-C047

```yaml
id: T03-O11
kind: OBJECT
status: ACTIVE
title_zh: tripole
title_en: Tripole
aliases:
- 三截点（项目译名，仅作索引）
- tripole of a line
sector: T03
definition: '对象类型：点—线对偶中的点；构造步骤：给定与三边线形成截距式 X=0:v:-w,Y=-u:0:w,Z=u:-v:0 的直线 L，其关联点 P=u:v:w 称为 L 的 tripole；坐标表示：L:x/u+y/v+z/w=0，tripole(L)=u:v:w；清零分母式为
  vwx+uwy+uvz=0；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T03-O12、T03-O08；主／别名裁决：NEW／Object type: point in a point-line duality; construction:
  given a line with intercept form X=0:v:-w, Y=-u:0:w, Z=u:-v:0 on the sidelines, its associated point P=u:v:w is called the
  tripole of L; coordinate representation: L:x/u+y/v+z/w=0 and tripole(L)=u:v:w; the cleared form is vwx+uwy+uvz=0; parameters
  and branches: none beyond the reference triangle ABC; related objects: T03-O12, T03-O08; principal/alias decision: NEW'
domain: 主截距式要求 uvw≠0 且 P 非零；清零分母扩展须另行记录；直线三元组非零／the principal intercept form requires uvw≠0 and a nonzero P; any cleared-denominator
  extension is separately recorded; the line coefficient triple is nonzero
degeneracy: 原式零分母拒绝；u+v+w=0 时 tripole 为无穷远方向；等腰、等边、直角不改变对偶；边上截点或无穷远截点不自动取消直线定义／zero denominators in the original form are
  rejected; u+v+w=0 makes the tripole a direction at infinity; isosceles, equilateral and right triangles do not change the
  duality; sideline or infinite intercepts do not automatically cancel the projective line
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §4.1.3 printed 42–43 PDF 50–51
  PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-05
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-67／SYMBOLIC_CERTIFICATE B3-DM-67
- 本地有限精确复算 B3-DM-67／FINITE_COMPUTED local B3-DM-67
dependencies:
- B3-AX-05
- T03-O08
- T03-O09
dedup_key: (point in a point-line duality; point parameterizing a line in three-sideline intercept form; reference ABC; none
  beyond the reference triangle ABC; the principal intercept form requires uvw≠0 and a nonzero P; any cleared-denominator
  extension is separately recorded; the line coefficient triple is nonzero)
verification:
- B3-DM-67
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T03-O12｜tripolar｜B3-R7-C048

```yaml
id: T03-O12
kind: OBJECT
status: ACTIVE
title_zh: tripolar
title_en: Tripolar
aliases:
- 三截线（项目译名，仅作索引）
- tripolar of a point
sector: T03
definition: '对象类型：点—线对偶中的直线；构造步骤：给定点 P=u:v:w，以截距式构造直线 L，使 L 的 tripole 为 P；该直线称为 P 的 tripolar；坐标表示：tripolar(P):x/u+y/v+z/w=0；清零分母式
  vwx+uwy+uvz=0；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T03-O11、T03-O08；主／别名裁决：NEW／Object type: line in a point-line duality; construction:
  given P=u:v:w, construct the line L in intercept form whose tripole is P; this line is called the tripolar of P; coordinate
  representation: tripolar(P):x/u+y/v+z/w=0; the cleared form is vwx+uwy+uvz=0; parameters and branches: none beyond the reference
  triangle ABC; related objects: T03-O11, T03-O08; principal/alias decision: NEW'
domain: 主截距式要求 uvw≠0 且 P 非零；清零分母扩展须另行记录；直线系数三元组非零／the principal intercept form requires uvw≠0 and nonzero P; any cleared-denominator
  extension is separately recorded; the line coefficient triple is nonzero
degeneracy: 原式零分母拒绝；P 为无穷远方向不使 tripolar 自动成为无穷远线；等腰、等边、直角不改变方程；不得与 tripole 点对象合并／zero denominators in the original form are
  rejected; an infinite P does not make its tripolar the line at infinity; isosceles, equilateral and right triangles leave
  the equation unchanged; the line object is not merged with the tripole point
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §4.1.3 printed 42–43 PDF 50–51
  PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-05
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-67／SYMBOLIC_CERTIFICATE B3-DM-67
- 本地有限精确复算 B3-DM-67／FINITE_COMPUTED local B3-DM-67
dependencies:
- B3-AX-05
- T03-O08
- T03-O09
dedup_key: (line in a point-line duality; line dual to a point in three-sideline intercept form; reference ABC; none beyond
  the reference triangle ABC; the principal intercept form requires uvw≠0 and nonzero P; any cleared-denominator extension
  is separately recorded; the line coefficient triple is nonzero)
verification:
- B3-DM-67
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

### T04 派生三角形

#### T04-O01｜中点三角形｜B3-R7-C049

```yaml
id: T04-O01
kind: OBJECT
status: ACTIVE
title_zh: 中点三角形
title_en: Medial triangle
aliases:
- midpoint triangle
- 三边中点三角形
sector: T04
definition: '对象类型：派生三角形；构造步骤：分别取 BC,CA,AB 的中点，按对应边次序组成三角形；等价地位似像为 h(G,-1/2)(ABC)；坐标表示：A_m=0:1:1，B_m=1:0:1，C_m=1:1:0；det=2；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T04-O02、T04-O09、T04-O10；主／别名裁决：NEW／Object type: derived triangle; construction: take the midpoints of BC,CA,AB
  in corresponding-side order; equivalently take the homothetic image h(G,-1/2)(ABC); coordinate representation: A_m=0:1:1,
  B_m=1:0:1, C_m=1:1:0; determinant 2; parameters and branches: none beyond the reference triangle ABC; related objects: T04-O02,
  T04-O09, T04-O10; principal/alias decision: NEW'
domain: 非退化参照三角形；输出为有限仿射三角形／nondegenerate reference; output is a finite affine triangle
degeneracy: 对一切一般、等腰、等边和直角参照均非退化；与 Ped(O) 的一般构造等价已证但不改变中点主构造；无零分母或参数端点／nondegenerate for generic, isosceles, equilateral and
  right references; the proved general construction equivalence with Ped(O) does not replace the midpoint definition; no zero
  denominator or parameter endpoint
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §2.1.1–§2.1.2 printed 15–16 PDF
  23–24 PASSAGES
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-12
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-68／SYMBOLIC_CERTIFICATE B3-DM-68
- 本地有限精确复算 B3-DM-68／FINITE_COMPUTED local B3-DM-68
- 项目内一般证明见 B3-THM-12／PROVED_HERE general statement in B3-THM-12
dependencies:
- B3-AX-08
- B3-THM-12
- T02-O05
- T05-O05
dedup_key: (derived triangle; ordered triple of side midpoints, equivalently the -1/2 centroidal homothetic image; reference
  ABC; none beyond the reference triangle ABC; nondegenerate reference; output is a finite affine triangle)
verification:
- B3-DM-68
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T04-O02｜垂足三角形｜B3-R7-C050

```yaml
id: T04-O02
kind: OBJECT
status: ACTIVE
title_zh: 垂足三角形
title_en: Pedal triangle
aliases:
- pedal triangle of a finite point
- 点 P 的垂足三角形
sector: T04
definition: '对象类型：参数化派生三角形；构造步骤：对有限 P，分别过 P 作三边线的垂线，取垂足 A[P],B[P],C[P] 组成三角形；坐标表示：A[P]=0:S_Cu+a²v:S_Bu+a²w；B[P]=S_Cv+b²u:0:S_Av+b²w；C[P]=S_Bw+c²u:S_Aw+c²v:0；det(Ped)=q_PS²Γ(P)；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T04-O01、T04-O07、T02-O28；主／别名裁决：NEW／Object type: parametrized derived triangle; construction: for finite P, drop
  perpendiculars from P to the three sidelines and form the triangle from the feet A[P],B[P],C[P]; coordinate representation:
  A[P]=0:S_Cu+a²v:S_Bu+a²w; B[P]=S_Cv+b²u:0:S_Av+b²w; C[P]=S_Bw+c²u:S_Aw+c²v:0; det(Ped)=q_PS²Γ(P); parameters and branches:
  none beyond the reference triangle ABC; related objects: T04-O01, T04-O07, T02-O28; principal/alias decision: NEW'
domain: P=u:v:w 为有限点，q_P=u+v+w≠0；逐点垂足总可构造；非退化输出版本另需 Γ(P)≠0／P=u:v:w is finite with q_P=u+v+w≠0; individual feet are always
  constructible; a nondegenerate output additionally requires Γ(P)≠0
degeneracy: P 在外接圆上时三垂足共线而非自动停止逐点构造；P=O 给中点三角形，P=H 给垂三角形；无穷远 P 不直接输入；边上点仍按行列式判定／for P on the circumcircle the feet are collinear
  while pointwise construction remains defined; P=O gives the medial triangle and P=H the orthic triangle; infinite P is not
  directly admitted; sideline inputs are still decided by the determinant
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §2.2.1–§2.2.2 and §4.4 printed
  17 and 50 PDF 25 and 58 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-08
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-12
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-66, B3-DM-68／SYMBOLIC_CERTIFICATE B3-DM-66, B3-DM-68
- 本地有限精确复算 B3-DM-66, B3-DM-68／FINITE_COMPUTED local B3-DM-66, B3-DM-68
- 项目内一般证明见 B3-THM-12／PROVED_HERE general statement in B3-THM-12
dependencies:
- B3-AX-08
- B3-AX-10
- B3-THM-12
- T02-O20
- T03-O04
dedup_key: (parametrized derived triangle; three perpendicular feet from a variable finite point P; reference ABC; none beyond
  the reference triangle ABC; P=u:v:w is finite with q_P=u+v+w≠0; individual feet are always constructible; a nondegenerate
  output additionally requires Γ(P)≠0)
verification:
- B3-DM-66
- B3-DM-68
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T04-O03｜项目暂用反垂足构造三角形｜B3-R7-C051

```yaml
id: T04-O03
kind: OBJECT
status: ACTIVE
title_zh: 项目暂用反垂足构造三角形
title_en: Provisional project antipedal-construction triangle
aliases:
- provisional antipedal construction
- 项目暂用反垂足构造
sector: T04
definition: '对象类型：参数化派生三角形（项目暂用命名）；构造步骤：对有限非顶点 P，分别过 A,B,C 作垂直于 PA,PB,PC 的直线，再取三线两两交点组成构造三角形；坐标表示：ℓ_a=(0,S_A(v+w)+S_Bv,S_A(v+w)+S_Cw)，ℓ_b,ℓ_c
  循环；A^a=ℓ_b×ℓ_c，B^a=ℓ_c×ℓ_a，C^a=ℓ_a×ℓ_b；det(ℓ)=q_PS²Γ(P)；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T04-O06、T02-O06；主／别名裁决：NEW／Object type:
  parametrized derived triangle with provisional project naming; construction: for finite nonvertex P, draw through A,B,C
  the lines perpendicular to PA,PB,PC respectively, then take their pairwise intersections; coordinate representation: ℓ_a=(0,S_A(v+w)+S_Bv,S_A(v+w)+S_Cw),
  with ℓ_b,ℓ_c cyclic; A^a=ℓ_b×ℓ_c, B^a=ℓ_c×ℓ_a, C^a=ℓ_a×ℓ_b; det(ℓ)=q_PS²Γ(P); parameters and branches: none beyond the reference
  triangle ABC; related objects: T04-O06, T02-O06; principal/alias decision: NEW'
domain: P=u:v:w 有限且不为 A,B,C，q_P≠0；射影非退化版本要求 Γ(P)≠0；有限非退化版本另需三交点坐标和均非零／P=u:v:w is finite and distinct from A,B,C, with q_P≠0;
  projective nondegeneracy requires Γ(P)≠0; finite nondegeneracy additionally requires nonzero sums at all three intersections
degeneracy: P 在外接圆上时三线共点，停止非退化构造；顶点或普通无穷远 P 拒绝；直角时可能有射影顶点为无穷远；P=O 与切线三角形构造等价已证；外部 antipedal 命名仍 PENDING_EQUIVALENCE／for P
  on the circumcircle the three lines concur and the nondegenerate construction stops; vertices and ordinary infinite P are
  rejected; a projective vertex may be infinite in a right triangle; P=O is proved construction-equivalent to the tangential
  triangle; the external antipedal name remains PENDING_EQUIVALENCE
sources:
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-08 provisional construction and explicit naming gap
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-12
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, R1 §2, v0.1@2026-12-07 T04 antipedal source gap
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 精确符号证书 B3-DM-68, B3-DM-74／SYMBOLIC_CERTIFICATE B3-DM-68, B3-DM-74
- 本地有限精确复算 B3-DM-68, B3-DM-74／FINITE_COMPUTED local B3-DM-68, B3-DM-74
- 项目内一般证明见 B3-THM-12／PROVED_HERE general statement in B3-THM-12
dependencies:
- B3-AX-08
- B3-AX-10
- B3-THM-12
- T02-O20
- T03-O04
dedup_key: (parametrized derived triangle with provisional project naming; pairwise intersections of lines through reference
  vertices perpendicular to joining lines from variable P; reference ABC; none beyond the reference triangle ABC; P=u:v:w
  is finite and distinct from A,B,C, with q_P≠0; projective nondegeneracy requires Γ(P)≠0; finite nondegeneracy additionally
  requires nonzero sums at all three intersections)
verification:
- B3-DM-68
- B3-DM-74
- B3-DM-73
- B3-DM-75
non_entailments: 不把项目暂用构造直接命名为已核证的经典反垂足三角形；不消除 PENDING_EQUIVALENCE／the provisional project construction is not renamed as
  a source-verified classical antipedal triangle; PENDING_EQUIVALENCE is not erased
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T04-O04｜塞瓦三角形｜B3-R7-C052

```yaml
id: T04-O04
kind: OBJECT
status: ACTIVE
title_zh: 塞瓦三角形
title_en: Cevian triangle
aliases:
- cevian triangle of P
- 点 P 的塞瓦三角形
sector: T04
definition: '对象类型：参数化派生三角形；构造步骤：对非顶点 P，连接 AP,BP,CP，并分别取与 BC,CA,AB 的迹组成三角形；坐标表示：A_P=0:y:z，B_P=x:0:z，C_P=x:y:0；det=2xyz；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T01-O04、T04-O05、T03-O12；主／别名裁决：NEW／Object type: parametrized derived triangle; construction: for nonvertex P, join
  AP,BP,CP and take their respective traces on BC,CA,AB; coordinate representation: A_P=0:y:z, B_P=x:0:z, C_P=x:y:0; determinant
  2xyz; parameters and branches: none beyond the reference triangle ABC; related objects: T01-O04, T04-O05, T03-O12; principal/alias
  decision: NEW'
domain: P=x:y:z 非零且 P∉{A,B,C}；射影非退化版本 xyz≠0；有限顶点版本另需 y+z,z+x,x+y 均非零／P=x:y:z is nonzero and not a vertex; projective nondegeneracy
  requires xyz≠0; finite vertices additionally require y+z,z+x,x+y all nonzero
degeneracy: 边上点允许逐迹构造但 xyz=0 使三角形退化；顶点处相应塞瓦线不唯一并拒绝完整构造；坐标和为零只影响迹的有限性；Ceva 共点定理不是定义前提／sideline inputs permit individual traces
  but xyz=0 degenerates the triangle; at a vertex a cevian is not unique and the full construction is rejected; zero coordinate
  sums affect finiteness of traces; Ceva concurrence is not a definitional premise
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §3.2 printed 29 PDF 37 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-08
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-12
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-68／SYMBOLIC_CERTIFICATE B3-DM-68
- 本地有限精确复算 B3-DM-68／FINITE_COMPUTED local B3-DM-68
- 项目内一般证明见 B3-THM-12／PROVED_HERE general statement in B3-THM-12
dependencies:
- B3-AX-08
- B3-AX-10
- B3-THM-12
- T01-O04
dedup_key: (parametrized derived triangle; three cevian traces of a variable nonvertex projective point; reference ABC; none
  beyond the reference triangle ABC; P=x:y:z is nonzero and not a vertex; projective nondegeneracy requires xyz≠0; finite
  vertices additionally require y+z,z+x,x+y all nonzero)
verification:
- B3-DM-68
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T04-O05｜外接塞瓦三角形｜B3-R7-C053

```yaml
id: T04-O05
kind: OBJECT
status: ACTIVE
title_zh: 外接塞瓦三角形
title_en: Circumcevian triangle
aliases:
- circumcevian triangle of P
- 点 P 的外接塞瓦三角形
sector: T04
definition: '对象类型：参数化派生三角形；构造步骤：对非顶点 P，分别取 AP,BP,CP 与外接圆的第二个交点，按 A,B,C 对应次序组成三角形；坐标表示：A^(P)=-a²vw/(c²v+b²w):v:w；B^(P),C^(P)
  循环；各第二交点分母先于化简检查；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T04-O04、T02-O20、T05-O01；主／别名裁决：NEW／Object type: parametrized derived triangle;
  construction: for nonvertex P, take the second intersections of AP,BP,CP with the circumcircle in the order corresponding
  to A,B,C; coordinate representation: A^(P)=-a²vw/(c²v+b²w):v:w, with B^(P),C^(P) cyclic; every second-intersection denominator
  is checked before simplification; parameters and branches: none beyond the reference triangle ABC; related objects: T04-O04,
  T02-O20, T05-O01; principal/alias decision: NEW'
domain: P=u:v:w 非零且非顶点；三塞瓦线有定义；要求异于原顶点的第二交点时 c²v+b²w,a²w+c²u,b²u+a²v 均非零；非退化输出另需三点两两不同且不共线／P=u:v:w is nonzero and nonvertex
  with all cevians defined; for second intersections distinct from original vertices require c²v+b²w,a²w+c²u,b²u+a²v nonzero;
  nondegenerate output additionally requires distinct noncollinear points
degeneracy: 分母为零表示相应塞瓦线为顶点切线，第二交点重合于该顶点，严格版本拒绝；边上点和坐标和为零按原式分案；不把相切重复计为两个交点；中文名称固定为外接塞瓦／a zero denominator makes the cevian
  tangent at the vertex, so the second intersection coincides with that vertex and the strict version rejects; sideline and
  zero-sum cases follow the original formula; tangency is not counted as two intersections; the Chinese name remains 外接塞瓦
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §5.2 exercise 5 definition sentence
  printed 64 PDF 72 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-08
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-12
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-68／SYMBOLIC_CERTIFICATE B3-DM-68
- 本地有限精确复算 B3-DM-68／FINITE_COMPUTED local B3-DM-68
- 项目内一般证明见 B3-THM-12／PROVED_HERE general statement in B3-THM-12
dependencies:
- B3-AX-08
- B3-AX-10
- B3-THM-12
- T04-O04
- T02-O20
dedup_key: (parametrized derived triangle; second circumcircle intersections of three cevians from a variable nonvertex point;
  reference ABC; none beyond the reference triangle ABC; P=u:v:w is nonzero and nonvertex with all cevians defined; for second
  intersections distinct from original vertices require c²v+b²w,a²w+c²u,b²u+a²v nonzero; nondegenerate output additionally
  requires distinct noncollinear points)
verification:
- B3-DM-68
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T04-O06｜切线三角形｜B3-R7-C054

```yaml
id: T04-O06
kind: OBJECT
status: ACTIVE
title_zh: 切线三角形
title_en: Tangential triangle
aliases:
- tangential triangle of ABC
- 外接圆切线三角形
sector: T04
definition: '对象类型：派生三角形；构造步骤：分别作外接圆在 A,B,C 处的切线，取三条切线的两两交点组成三角形；坐标表示：A''=-a²:b²:c²，B''=a²:-b²:c²，C''=a²:b²:-c²；det=4a²b²c²；坐标和分别为
  2S_A,2S_B,2S_C；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T04-O03、T02-O20、T02-O12；主／别名裁决：NEW／Object type: derived triangle; construction:
  draw the tangents to the circumcircle at A,B,C and take their pairwise intersections; coordinate representation: A''=-a²:b²:c²,
  B''=a²:-b²:c², C''=a²:b²:-c²; determinant 4a²b²c²; coordinate sums 2S_A,2S_B,2S_C; parameters and branches: none beyond
  the reference triangle ABC; related objects: T04-O03, T02-O20, T02-O12; principal/alias decision: NEW'
domain: 非退化参照三角形与外接圆；射影三角形总非退化；有限仿射版本另需 S_AS_BS_C≠0／nondegenerate reference and circumcircle; the projective triangle is always
  nondegenerate; the finite affine version additionally requires S_AS_BS_C≠0
degeneracy: '直角时恰一个顶点为无穷远方向，有限版本拒绝而射影版本保留；等腰、等边不合并定义；P=O 的项目暂用反垂足构造与其等价已证／in a right triangle exactly one vertex is a direction
  at infinity: the finite version rejects while the projective version remains; isosceles and equilateral inputs do not merge
  definitions; the provisional antipedal construction at P=O is proved equivalent'
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §4.5.1 printed 54–55 PDF 62–63
  PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-08
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-12
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-64, B3-DM-68／SYMBOLIC_CERTIFICATE B3-DM-64, B3-DM-68
- 本地有限精确复算 B3-DM-64, B3-DM-68／FINITE_COMPUTED local B3-DM-64, B3-DM-68
- 项目内一般证明见 B3-THM-12／PROVED_HERE general statement in B3-THM-12
dependencies:
- B3-AX-08
- B3-AX-10
- B3-THM-12
- T02-O20
- T02-O12
dedup_key: (derived triangle; pairwise intersections of circumcircle tangents at the three fixed reference vertices; reference
  ABC; none beyond the reference triangle ABC; nondegenerate reference and circumcircle; the projective triangle is always
  nondegenerate; the finite affine version additionally requires S_AS_BS_C≠0)
verification:
- B3-DM-64
- B3-DM-68
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T04-O07｜垂三角形｜B3-R7-C055

```yaml
id: T04-O07
kind: OBJECT
status: ACTIVE
title_zh: 垂三角形
title_en: Orthic triangle
aliases:
- orthic triangle of ABC
- 高线垂足三角形
sector: T04
definition: '对象类型：派生三角形；构造步骤：分别取三条高线与对应边线的垂足组成三角形；等价于固定 P=H 的垂足构造；坐标表示：A_h=0:S_C:S_B，B_h=S_C:0:S_A，C_h=S_B:S_A:0；det=2S_AS_BS_C；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T04-O02、T02-O07、T02-O25；主／别名裁决：NEW／Object type: derived triangle; construction: take the feet of the three altitudes
  on the corresponding sidelines; equivalently use the pedal construction with fixed P=H; coordinate representation: A_h=0:S_C:S_B,
  B_h=S_C:0:S_A, C_h=S_B:S_A:0; determinant 2S_AS_BS_C; parameters and branches: none beyond the reference triangle ABC; related
  objects: T04-O02, T02-O07, T02-O25; principal/alias decision: NEW'
domain: 非退化参照三角形；逐点高线垂足可构造；非退化垂三角形要求 S_AS_BS_C≠0，即无直角／nondegenerate reference; individual altitude feet are constructible;
  a nondegenerate orthic triangle requires S_AS_BS_C≠0, namely no right angle
degeneracy: 直角时两个垂足退到直角顶点，不能称非退化三角形；等腰保持镜像；等边与多个中心相关构造条件重合但不合并；不把一般 Ped(P) 与固定 H 的定义去重键混同／at a right angle two feet coincide
  at the right-angle vertex, so no nondegenerate triangle remains; isosceles mirror symmetry is retained; equilateral conditional
  coincidences do not merge constructions; variable Ped(P) and fixed-H construction keys remain distinct
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §2.2.2 and §4.4 printed 17 and
  50 PDF 25 and 58 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-08
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-12
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-64, B3-DM-68／SYMBOLIC_CERTIFICATE B3-DM-64, B3-DM-68
- 本地有限精确复算 B3-DM-64, B3-DM-68／FINITE_COMPUTED local B3-DM-64, B3-DM-68
- 项目内一般证明见 B3-THM-12／PROVED_HERE general statement in B3-THM-12
dependencies:
- B3-AX-08
- B3-THM-12
- T02-O07
- T04-O02
dedup_key: (derived triangle; three altitude feet with the orthocenter fixed as the pedal parameter; reference ABC; none beyond
  the reference triangle ABC; nondegenerate reference; individual altitude feet are constructible; a nondegenerate orthic
  triangle requires S_AS_BS_C≠0, namely no right angle)
verification:
- B3-DM-64
- B3-DM-68
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T04-O08｜旁心三角形｜B3-R7-C056

```yaml
id: T04-O08
kind: OBJECT
status: ACTIVE
title_zh: 旁心三角形
title_en: Excentral triangle
aliases:
- excentral triangle of ABC
- 三旁心三角形
sector: T04
definition: '对象类型：派生三角形；构造步骤：取 A,B,C 对应的三个旁心 I_a,I_b,I_c，按顶点次序组成三角形；坐标表示：I_a=-a:b:c，I_b=a:-b:c，I_c=a:b:-c；det=4abc≠0；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T02-O02、T02-O03、T02-O04、T02-O01；主／别名裁决：NEW／Object type: derived triangle; construction: take the excenters I_a,I_b,I_c
  corresponding to A,B,C in vertex order; coordinate representation: I_a=-a:b:c, I_b=a:-b:c, I_c=a:b:-c; determinant 4abc≠0;
  parameters and branches: none beyond the reference triangle ABC; related objects: T02-O02, T02-O03, T02-O04, T02-O01; principal/alias
  decision: NEW'
domain: 非退化参照三角形；严格三角不等式保证三个坐标和为正，输出有限且非退化／nondegenerate reference; strict triangle inequalities make all three coordinate
  sums positive and the output finite and nondegenerate
degeneracy: 等腰、等边和直角均不使行列式为零；等边的条件对称不合并三个旁心；不使用零分母或角度正切；与原三角形透视于 I 是定理而非定义／isosceles, equilateral and right references do
  not annihilate the determinant; equilateral symmetry does not merge the three excenters; no zero denominator or tangent
  of an angle is used; perspectivity with the reference at I is a theorem, not the definition
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §4.6.1 printed 58 PDF 66 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-08
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-12
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-63, B3-DM-68／SYMBOLIC_CERTIFICATE B3-DM-63, B3-DM-68
- 本地有限精确复算 B3-DM-63, B3-DM-68／FINITE_COMPUTED local B3-DM-63, B3-DM-68
- 项目内一般证明见 B3-THM-12／PROVED_HERE general statement in B3-THM-12
dependencies:
- B3-AX-08
- B3-THM-12
- T02-O02
- T02-O03
- T02-O04
dedup_key: (derived triangle; ordered triangle formed by the three fixed excenters; reference ABC; none beyond the reference
  triangle ABC; nondegenerate reference; strict triangle inequalities make all three coordinate sums positive and the output
  finite and nondegenerate)
verification:
- B3-DM-63
- B3-DM-68
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T04-O09｜反补三角形｜B3-R7-C057

```yaml
id: T04-O09
kind: OBJECT
status: ACTIVE
title_zh: 反补三角形
title_en: Anticomplementary triangle
aliases:
- anticomplementary triangle of ABC
- 反补位似三角形
sector: T04
definition: '对象类型：派生三角形；构造步骤：对参照三角形作位似 h(G,-2)，使原顶点分别成为像三角形对应边的中点；坐标表示：A^ac=-1:1:1，B^ac=1:-1:1，C^ac=1:1:-1；AC(P)=(s-2x:s-2y:s-2z)，s=x+y+z；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T04-O01、T05-O05、T02-O05；主／别名裁决：NEW／Object type: derived triangle; construction: apply the homothety h(G,-2) to
  the reference so that its original vertices become midpoints of corresponding sides of the image; coordinate representation:
  A^ac=-1:1:1, B^ac=1:-1:1, C^ac=1:1:-1; AC(P)=(s-2x:s-2y:s-2z), s=x+y+z; parameters and branches: none beyond the reference
  triangle ABC; related objects: T04-O01, T05-O05, T02-O05; principal/alias decision: NEW'
domain: 非退化参照三角形；位似比 -2≠0；输出有限且非退化／nondegenerate reference; homothety ratio -2≠0; output is finite and nondegenerate
degeneracy: 等腰、等边和直角不改变非零位似比；一般点反补公式对合法射影输入无零三元组，但不据此扩张其他构造；不与中点三角形合并／isosceles, equilateral and right references do not change
  the nonzero ratio; the general point anticomplement formula has no zero triple on legal projective inputs but does not extend
  other constructions; it is not merged with the medial triangle
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §2.1.3 printed 16 PDF 24 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-08
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-12
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-68, B3-DM-70／SYMBOLIC_CERTIFICATE B3-DM-68, B3-DM-70
- 本地有限精确复算 B3-DM-68, B3-DM-70／FINITE_COMPUTED local B3-DM-68, B3-DM-70
- 项目内一般证明见 B3-THM-12／PROVED_HERE general statement in B3-THM-12
dependencies:
- B3-AX-08
- B3-THM-12
- T02-O05
- T05-O05
dedup_key: (derived triangle; fixed centroidal homothetic image of the reference with ratio -2; reference ABC; none beyond
  the reference triangle ABC; nondegenerate reference; homothety ratio -2≠0; output is finite and nondegenerate)
verification:
- B3-DM-68
- B3-DM-70
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T04-O10｜Kiepert 构造三角形｜B3-R7-C058

```yaml
id: T04-O10
kind: OBJECT
status: ACTIVE
title_zh: Kiepert 构造三角形
title_en: Kiepert-construction triangle
aliases:
- Kiepert triangle
- Kiepert perspective triangle
sector: T04
definition: '对象类型：齐次参数化派生三角形；构造步骤：在三边上作具有相同有向摆角的相似等腰构造，取三个外侧或内侧顶点；用 u:v 统一有限参数与端点；坐标表示：A(u:v)=-a²v:S_Cv+u:S_Bv+u；B(u:v)=S_Cv+u:-b²v:S_Av+u；C(u:v)=S_Bv+u:S_Av+u:-c²v；D_K=2u(u²+Quv+3S²v²)；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T06-O03、T04-O01、T03-O04；主／别名裁决：NEW／Object type: derived triangle with a homogeneous parameter; construction: erect
  similar isosceles constructions with equal directed swing angles on the three sides and take the three outward or inward
  apices; use u:v to unify finite parameters and endpoints; coordinate representation: A(u:v)=-a²v:S_Cv+u:S_Bv+u; B(u:v)=S_Cv+u:-b²v:S_Av+u;
  C(u:v)=S_Bv+u:S_Av+u:-c²v; D_K=2u(u²+Quv+3S²v²); parameters and branches: none beyond the reference triangle ABC; related
  objects: T06-O03, T04-O01, T03-O04; principal/alias decision: NEW'
domain: 非退化参照三角形；(u:v)≠(0:0)；有限三顶点要求 u≠0；非退化射影三角形要求 D_K≠0，有限非退化版本还需 u≠0；v≠0 时 t=u/v／nondegenerate reference; (u:v)≠(0:0);
  finite vertices require u≠0; projective nondegeneracy requires D_K≠0 and finite nondegeneracy additionally requires u≠0;
  for v≠0 set t=u/v
degeneracy: u=0 给三个无穷远方向且 D_K=0；v=0 给中点三角形；二次因子的实根给退化分支；等边为二重根且顶点条件重合；任何非零 u:v 不产生零三元组；cot 图不自动包含端点／u=0 gives three directions
  at infinity and D_K=0; v=0 gives the medial triangle; real roots of the quadratic factor give degenerate branches; the equilateral
  case has a double root and conditional vertex coincidence; no nonzero u:v gives a zero triple; the cotangent chart does
  not automatically include endpoints
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §3.5.2–§3.5.3 and §10.4.1 printed
  35–37 and 122–123 PDF 43–45 and 130–131 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-09
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-17
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-69／SYMBOLIC_CERTIFICATE B3-DM-69
- 本地有限精确复算 B3-DM-69／FINITE_COMPUTED local B3-DM-69
- 项目内一般证明见 B3-THM-17／PROVED_HERE general statement in B3-THM-17
dependencies:
- B3-AX-09
- B3-AX-10
- B3-THM-17
- T03-O04
- T04-O01
dedup_key: (derived triangle with a homogeneous parameter; equal-directed-swing-angle isosceles apices with homogeneous Kiepert
  parameter; reference ABC; none beyond the reference triangle ABC; nondegenerate reference; (u:v)≠(0:0); finite vertices
  require u≠0; projective nondegeneracy requires D_K≠0 and finite nondegeneracy additionally requires u≠0; for v≠0 set t=u/v)
verification:
- B3-DM-69
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

### T05 共轭与变换

#### T05-O01｜等角共轭｜B3-R7-C059

```yaml
id: T05-O01
kind: OBJECT
status: ACTIVE
title_zh: 等角共轭
title_en: Isogonal conjugacy
aliases:
- isogonal conjugate
- 等角共轭点
sector: T05
definition: '对象类型：点与共轭变换接口；构造步骤：分别把 PA,PB,PC 关于对应内角平分线反射，取三条反射线的交点；主坐标域用倒数公式实现；坐标表示：P=x:y:z 映为 P^∘=a²/x:b²/y:c²/z=a²yz:b²zx:c²xy；输出坐标和为
  Γ(P)/(xyz)；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T05-O03、T04-O05、T06-O04；主／别名裁决：NEW／Object type: point conjugacy interface; construction:
  reflect PA,PB,PC in the corresponding internal angle bisectors and take the intersection of the reflected lines; on the
  principal coordinate domain use the reciprocal formula; coordinate representation: P=x:y:z maps to P^∘=a²/x:b²/y:c²/z=a²yz:b²zx:c²xy;
  the output coordinate sum is Γ(P)/(xyz); parameters and branches: none beyond the reference triangle ABC; related objects:
  T05-O03, T04-O05, T06-O04; principal/alias decision: NEW'
domain: 主对合域 xyz≠0 且输出非零；边线扩展、顶点和无穷远对象分案；非退化参照三角形／principal involution domain xyz≠0 with nonzero output; sideline extensions,
  vertices and infinite objects are separate cases; nondegenerate reference
degeneracy: 顶点产生零三元组并拒绝；外接圆与无穷远线互换；边线扩展不冒充主对合；等腰、等边、直角不改变公式；原式零分母先于约分拒绝／vertices produce a zero triple and are rejected; the
  circumcircle and line at infinity interchange; sideline extension is not presented as the principal involution; isosceles,
  equilateral and right inputs leave the formula unchanged; original zero denominators are rejected before cancellation
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §5.1–§5.2 printed 61–64 PDF 69–72
  PASSAGES
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-13
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-70／SYMBOLIC_CERTIFICATE B3-DM-70
- 本地有限精确复算 B3-DM-70／FINITE_COMPUTED local B3-DM-70
- 项目内一般证明见 B3-THM-13／PROVED_HERE general statement in B3-THM-13
dependencies:
- B3-THM-13
- T03-O01
- T03-O03
- T03-O10
- T02-O20
dedup_key: (point conjugacy interface; angle-bisector reflection conjugacy with squared-side reciprocal barycentrics; reference
  ABC; none beyond the reference triangle ABC; principal involution domain xyz≠0 with nonzero output; sideline extensions,
  vertices and infinite objects are separate cases; nondegenerate reference)
verification:
- B3-DM-70
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T05-O02｜等截共轭｜B3-R7-C060

```yaml
id: T05-O02
kind: OBJECT
status: ACTIVE
title_zh: 等截共轭
title_en: Isotomic conjugacy
aliases:
- isotomic conjugate
- 等截共轭点
sector: T05
definition: '对象类型：点与共轭变换接口；构造步骤：分别把 P 在三条边上的迹关于对应边中点反射，连接新迹与对应顶点并取交点；主坐标域用倒数公式；坐标表示：P=x:y:z 映为 P^•=1/x:1/y:1/z=yz:zx:xy；输出坐标和为
  (xy+yz+zx)/(xyz)；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T06-O01、T04-O01、T05-O03；主／别名裁决：NEW／Object type: point conjugacy interface;
  construction: reflect the three traces of P in the corresponding side midpoints, join the new traces to their vertices and
  take the intersection; use the reciprocal formula on the principal coordinate domain; coordinate representation: P=x:y:z
  maps to P^•=1/x:1/y:1/z=yz:zx:xy; the output coordinate sum is (xy+yz+zx)/(xyz); parameters and branches: none beyond the
  reference triangle ABC; related objects: T06-O01, T04-O01, T05-O03; principal/alias decision: NEW'
domain: 主对合域 xyz≠0 且输出非零；顶点拒绝；边线扩展与无穷远对象另行登记；非退化参照三角形／principal involution domain xyz≠0 with nonzero output; vertices rejected;
  sideline extensions and infinite objects separately registered; nondegenerate reference
degeneracy: 顶点零三元组拒绝；Steiner 外接椭圆上的输入映为无穷远方向，无穷远线映入该椭圆；等腰、等边、直角不改公式；原式零分母不约分补救／vertex zero triples are rejected; inputs on
  the Steiner circumellipse map to directions at infinity and the line at infinity maps into that ellipse; isosceles, equilateral
  and right inputs leave the formula unchanged; zero denominators are not repaired by cancellation
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §3.3 printed 31 PDF 39 PASSAGES
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-14
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-70, B3-DM-71／SYMBOLIC_CERTIFICATE B3-DM-70, B3-DM-71
- 本地有限精确复算 B3-DM-70, B3-DM-71／FINITE_COMPUTED local B3-DM-70, B3-DM-71
- 项目内一般证明见 B3-THM-14／PROVED_HERE general statement in B3-THM-14
dependencies:
- B3-THM-14
- T03-O01
- T03-O10
- T06-O01
dedup_key: (point conjugacy interface; side-midpoint reflection conjugacy with reciprocal barycentrics; reference ABC; none
  beyond the reference triangle ABC; principal involution domain xyz≠0 with nonzero output; vertices rejected; sideline extensions
  and infinite objects separately registered; nondegenerate reference)
verification:
- B3-DM-70
- B3-DM-71
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T05-O03｜轴反射｜B3-R7-C061

```yaml
id: T05-O03
kind: OBJECT
status: ACTIVE
title_zh: 轴反射
title_en: Reflection in an axis
aliases:
- axial reflection
- line reflection
- 关于直线的反射
sector: T05
definition: '对象类型：欧氏等距变换；构造步骤：指定直线 ℓ，把 X 投影到 ℓ 上的垂足 F，并取 X''=2F-X；ℓ 上点保持不变；坐标表示：R_ℓ(X)=2proj_ℓ(X)-X；向量式 R_ℓ(X)=X-2((X-F)·n)/(n·n)n，n≠0；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T05-O01、T05-O04；主／别名裁决：NEW／Object type: Euclidean isometry; construction: specify a line ℓ, project X to its perpendicular
  foot F on ℓ, and set X''=2F-X; points on ℓ remain fixed; coordinate representation: R_ℓ(X)=2proj_ℓ(X)-X; in vector form
  R_ℓ(X)=X-2((X-F)·n)/(n·n)n with n≠0; parameters and branches: none beyond the reference triangle ABC; related objects: T05-O01,
  T05-O04; principal/alias decision: NEW'
domain: 欧氏平面内给定非退化直线 ℓ、其非零法向 n 和有限点 X；重心公式须先给出具体轴／a nondegenerate Euclidean line ℓ, nonzero normal n and finite point X are
  specified; a barycentric formula requires a concrete axis
degeneracy: 零法向拒绝；轴上点为重不动点而非退化输入；等腰镜像轴保持对称；不把一个通用坐标式冒充适用于所有轴；与中心反射不合并／zero normal rejected; points on the axis are fixed rather
  than degenerate inputs; an isosceles mirror axis preserves symmetry; no universal coordinate formula is claimed for every
  axis; it is not merged with central reflection
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §5.1 printed 61 PDF 69 PASSAGES
- PROJECT 方法目录·Method Catalog, R6-v0.1@2026-12-07 B3-M-04
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-70／SYMBOLIC_CERTIFICATE B3-DM-70
- 本地有限精确复算 B3-DM-70／FINITE_COMPUTED local B3-DM-70
dependencies:
- B3-AX-01
- B3-M-04
dedup_key: (Euclidean isometry; Euclidean reflection fixing a specified axis pointwise; reference ABC; none beyond the reference
  triangle ABC; a nondegenerate Euclidean line ℓ, nonzero normal n and finite point X are specified; a barycentric formula
  requires a concrete axis)
verification:
- B3-DM-70
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T05-O04｜中心反射｜B3-R7-C062

```yaml
id: T05-O04
kind: OBJECT
status: ACTIVE
title_zh: 中心反射
title_en: Reflection in a center
aliases:
- central reflection
- point reflection
- 半转
sector: T05
definition: '对象类型：欧氏等距变换；构造步骤：指定有限中心 O，把 X 映为射线 OX 上满足 O 为 XX'' 中点的 X''；等价于 h(O,-1)；坐标表示：R_O(X)=2O-X；若 O=o:q_O，X=x:q_X 用绝对权重，则输出齐次坐标
  2q_Xo-q_Ox；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T05-O05、T05-O03；主／别名裁决：NEW／Object type: Euclidean isometry; construction: specify
  a finite center O and map X to X'' on line OX so that O is the midpoint of XX''; equivalently apply h(O,-1); coordinate
  representation: R_O(X)=2O-X; if O=o:q_O and X=x:q_X in absolute weights, the output homogeneous coordinates are 2q_Xo-q_Ox;
  parameters and branches: none beyond the reference triangle ABC; related objects: T05-O05, T05-O03; principal/alias decision:
  NEW'
domain: O 与 X 均为有限点，q_O≠0,q_X≠0；输出坐标和 q_Oq_X≠0／O and X are finite with q_O≠0,q_X≠0; output coordinate sum q_Oq_X≠0
degeneracy: X=O 时为合法不动点；零坐标和输入不得规范化；等腰、等边和直角不改公式；虽与位似 k=-1 构造等价，通用位似参数键不同／X=O is a legal fixed point; zero-sum inputs are
  not normalized; isosceles, equilateral and right inputs leave the formula unchanged; although construction-equivalent to
  homothety with k=-1, the generic homothety parameter key differs
sources:
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-01 homothety interface
- PROJECT 方法目录·Method Catalog, R6-v0.1@2026-12-07 B3-M-03 and B3-M-04
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 精确符号证书 B3-DM-70／SYMBOLIC_CERTIFICATE B3-DM-70
- 本地有限精确复算 B3-DM-70／FINITE_COMPUTED local B3-DM-70
dependencies:
- B3-AX-01
- B3-M-03
- B3-M-04
- T05-O05
dedup_key: (Euclidean isometry; Euclidean half-turn about one specified finite center; reference ABC; none beyond the reference
  triangle ABC; O and X are finite with q_O≠0,q_X≠0; output coordinate sum q_Oq_X≠0)
verification:
- B3-DM-70
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T05-O05｜位似｜B3-R7-C063

```yaml
id: T05-O05
kind: OBJECT
status: ACTIVE
title_zh: 位似
title_en: Homothety
aliases:
- homothetic transformation
- 位似变换
- homothety h(T,k)
sector: T05
definition: '对象类型：仿射变换与相似变换接口；构造步骤：指定中心 T 与比 k，把 X 映为 T+k(X-T)；k≠0 时为非奇异位似并作为相似变换；坐标表示：h(T,k)(X)=(1-k)T+kX；有限齐次坐标为 (1-k)q_Xt+kq_Tx，坐标和
  q_Tq_X；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T04-O01、T04-O09、T05-O04；主／别名裁决：NEW／Object type: affine transformation and similarity
  interface; construction: specify center T and ratio k, mapping X to T+k(X-T); for k≠0 this is nonsingular and acts as a
  similarity; coordinate representation: h(T,k)(X)=(1-k)T+kX; finite homogeneous coordinates are (1-k)q_Xt+kq_Tx with sum
  q_Tq_X; parameters and branches: none beyond the reference triangle ABC; related objects: T04-O01, T04-O09, T05-O04; principal/alias
  decision: NEW'
domain: 有限中心 T 和输入点；q_T,q_X 非零；k 为明示实参数；k≠0 是非奇异相似分支，k=0 仅保留常值仿射退化分支／finite center T and input point with q_T,q_X nonzero;
  k is an explicit real parameter; k≠0 is the nonsingular similarity branch and k=0 is retained only as a constant affine
  degenerate branch
degeneracy: k=0 把整个图形映为 T，不得称非退化相似；k=1 为恒等；k=-1 为中心反射；特殊三角形不消除参数分支；跨板块 T01 同构造只作别名／k=0 maps the whole figure to T and is not
  a nondegenerate similarity; k=1 is identity and k=-1 central reflection; special triangles do not erase parameter branches;
  the same T01 construction is only a cross-sector alias
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §2.1.1–§2.1.3 printed 15–16 PDF
  23–24 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-01 and B3-AX-08
- PROJECT 方法目录·Method Catalog, R6-v0.1@2026-12-07 B3-M-04
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-68, B3-DM-70／SYMBOLIC_CERTIFICATE B3-DM-68, B3-DM-70
- 本地有限精确复算 B3-DM-68, B3-DM-70／FINITE_COMPUTED local B3-DM-68, B3-DM-70
- 项目内一般证明见 B3-THM-12／PROVED_HERE general statement in B3-THM-12
dependencies:
- B3-AX-01
- B3-AX-08
- B3-M-04
- T03-O02
dedup_key: (affine transformation and similarity interface; finite-centered affine scaling T+k(X-T) with explicit ratio branch;
  reference ABC; none beyond the reference triangle ABC; finite center T and input point with q_T,q_X nonzero; k is an explicit
  real parameter; k≠0 is the nonsingular similarity branch and k=0 is retained only as a constant affine degenerate branch)
verification:
- B3-DM-68
- B3-DM-70
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T05-O06｜重心乘积｜B3-R7-C064

```yaml
id: T05-O06
kind: OBJECT
status: ACTIVE
title_zh: 重心乘积
title_en: Barycentric product
aliases:
- barycentric product of two points
- P·Q
sector: T05
definition: '对象类型：双点坐标运算与尺规构造接口；构造步骤：在主域内由两点的边迹和平行四边形构造迹，再连接对应交点得到乘积点；坐标上逐分量相乘；坐标表示：P=x:y:z，Q=u:v:w，P·Q=xu:yv:zw；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T05-O07、T07-O01；主／别名裁决：NEW／Object type: two-point coordinate operation and construction interface; construction:
  in the principal domain construct traces from the two points using parallelograms and joins, then obtain the product point;
  coordinatewise multiplication gives the same interface; coordinate representation: for P=x:y:z and Q=u:v:w, P·Q=xu:yv:zw;
  parameters and branches: none beyond the reference triangle ABC; related objects: T05-O07, T07-O01; principal/alias decision:
  NEW'
domain: 主尺规构造域 xyzuvw≠0；代数扩张须逐一要求两输入非零且输出非零；所有分支与定义域明示／principal ruler-and-compass domain xyzuvw≠0; any algebraic extension
  requires both inputs and the output nonzero; every branch and domain is stated
degeneracy: 顶点或互补零支撑可使输出零三元组并拒绝；输出坐标和为零时为方向而非有限点；等腰、等边、直角不取消零输出检查；不自动包含重心平方根／vertices or complementary zero supports may produce
  a zero triple and are rejected; zero output sum gives a direction rather than a finite point; special triangles do not cancel
  output checks; barycentric square roots are not automatically included
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §8.1 printed 99–100 PDF 107–108
  PASSAGES
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, R1 §2, v0.1@2026-12-07 T05 barycentric product seed
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-70／SYMBOLIC_CERTIFICATE B3-DM-70
- 本地有限精确复算 B3-DM-70／FINITE_COMPUTED local B3-DM-70
dependencies:
- B3-AX-03
- T03-O01
- T07-O01
dedup_key: (two-point coordinate operation and construction interface; componentwise product of two nonzero barycentric triples
  with valid output; reference ABC; none beyond the reference triangle ABC; principal ruler-and-compass domain xyzuvw≠0; any
  algebraic extension requires both inputs and the output nonzero; every branch and domain is stated)
verification:
- B3-DM-70
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T05-O07｜重心商｜B3-R7-C065

```yaml
id: T05-O07
kind: OBJECT
status: ACTIVE
title_zh: 重心商
title_en: Barycentric quotient
aliases:
- barycentric quotient
- P/Q（仅重心坐标接口）
sector: T05
definition: '对象类型：坐标运算接口；构造步骤：在非零除数坐标域上逐分量相除，作为重心乘积的代数逆运算；不额外宣称一个已完成外部核读的尺规构造；坐标表示：P/Q=x/u:y/v:z/w；在主域上 Q·(P/Q)=P；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T05-O06、T05-O01、T05-O02；主／别名裁决：NEW／Object type: coordinate-operation interface; construction: divide componentwise
  where every divisor coordinate is nonzero, as the algebraic inverse of barycentric product; no additional externally verified
  ruler-and-compass construction is claimed; coordinate representation: P/Q=x/u:y/v:z/w; on the principal domain Q·(P/Q)=P;
  parameters and branches: none beyond the reference triangle ABC; related objects: T05-O06, T05-O01, T05-O02; principal/alias
  decision: NEW'
domain: P 非零，uvw≠0，且输出三元组非零；主式任何 u,v,w 为零均拒绝；输出缩放按通常齐次等价／P is nonzero, uvw≠0 and the output triple is nonzero; any zero u,v,w
  in the original formula is rejected; output scaling follows homogeneous equivalence
degeneracy: 零分母明确拒绝；输出坐标和为零只表示方向；等腰、等边、直角不扩大定义域； quotient 与 isogonal/isotomic 的不同系数不得混写／zero denominators are expressly rejected;
  zero output sum denotes only a direction; special triangles do not enlarge the domain; quotient coefficients are not confused
  with isogonal or isotomic conjugacy
sources:
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-03
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §8.1 product background only
  printed 99 PDF 107 PASSAGES
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, R1 §2, v0.1@2026-12-07 T05 barycentric quotient seed
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-70／SYMBOLIC_CERTIFICATE B3-DM-70
- 本地有限精确复算 B3-DM-70／FINITE_COMPUTED local B3-DM-70
dependencies:
- B3-AX-03
- T03-O01
- T05-O06
dedup_key: (coordinate-operation interface; componentwise quotient by a barycentric triple with all coordinates nonzero; reference
  ABC; none beyond the reference triangle ABC; P is nonzero, uvw≠0 and the output triple is nonzero; any zero u,v,w in the
  original formula is rejected; output scaling follows homogeneous equivalence)
verification:
- B3-DM-70
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

### T06 曲线与包络

#### T06-O01｜Steiner 外接椭圆｜B3-R7-C066

```yaml
id: T06-O01
kind: OBJECT
status: ACTIVE
title_zh: Steiner 外接椭圆
title_en: Steiner circumellipse
aliases:
- Steiner circum-ellipse
- Steiner ellipse (circumscribed)
sector: T06
definition: '对象类型：外接圆锥曲线；构造步骤：取过 A,B,C 且以重心 G 为中心的椭圆；冻结坐标接口由 xy+yz+zx=0 给出，并与无穷远线的等截像相联系；坐标表示：E_S:xy+yz+zx=0；主等截域内 Q=P^• 的坐标和恰为该二次型（差共同非零因子）；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T05-O02、T06-O02、T03-O10；主／别名裁决：NEW／Object type: circumscribed conic; construction: take the ellipse through A,B,C
  with center G; its frozen coordinate interface is xy+yz+zx=0 and it is linked to the isotomic image of the line at infinity;
  coordinate representation: E_S:xy+yz+zx=0; on the principal isotomic domain the coordinate sum of Q=P^• is this quadratic
  form up to a common nonzero factor; parameters and branches: none beyond the reference triangle ABC; related objects: T05-O02,
  T06-O02, T03-O10; principal/alias decision: NEW'
domain: 非退化参照三角形；齐次坐标三元组非零；讨论等截对应时另守 xyz≠0 的主域与另列扩展／nondegenerate reference; nonzero homogeneous triples; isotomic correspondence
  additionally observes the principal domain xyz≠0 and separately listed extensions
degeneracy: 等腰、等边和直角不使方程恒等零；曲线与等截参数像须区分边线扩展；不把第四交点、焦点或其他中心新增为对象；零三元组拒绝／isosceles, equilateral and right inputs do not make
  the form identically zero; the curve and the isotomic parametric image are distinguished under sideline extensions; no fourth
  intersection, focus or other center is added as an object; zero triples rejected
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §9.1 example 1 and §11.3.1 printed
  109 and 133 PDF 117 and 141 PASSAGES
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-14
- PROJECT 方法目录·Method Catalog, R6-v0.1@2026-12-07 B3-M-06
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-70, B3-DM-71／SYMBOLIC_CERTIFICATE B3-DM-70, B3-DM-71
- 本地有限精确复算 B3-DM-70, B3-DM-71／FINITE_COMPUTED local B3-DM-70, B3-DM-71
- 项目内一般证明见 B3-THM-14／PROVED_HERE general statement in B3-THM-14
dependencies:
- B3-THM-14
- B3-M-06
- T03-O10
- T02-O05
dedup_key: (circumscribed conic; fixed centroid-centered circumellipse with quadratic xy+yz+zx; reference ABC; none beyond
  the reference triangle ABC; nondegenerate reference; nonzero homogeneous triples; isotomic correspondence additionally observes
  the principal domain xyz≠0 and separately listed extensions)
verification:
- B3-DM-70
- B3-DM-71
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T06-O02｜Steiner 内切椭圆｜B3-R7-C067

```yaml
id: T06-O02
kind: OBJECT
status: ACTIVE
title_zh: Steiner 内切椭圆
title_en: Steiner inellipse
aliases:
- Steiner in-ellipse
- Steiner ellipse (inscribed)
sector: T06
definition: '对象类型：内切圆锥曲线；构造步骤：取与三边线分别在三个中点相切、中心为 G 的椭圆；冻结方程作为该构造的坐标表示；坐标表示：E_I:x²+y²+z²-2xy-2yz-2zx=0，即 ∑cyc(x²-2yz)=0；中点
  0:1:1,1:0:1,1:1:0 满足方程；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T06-O01、T04-O01；主／别名裁决：NEW／Object type: inscribed conic; construction:
  take the ellipse tangent to the three sidelines at their midpoints and centered at G; the frozen equation is its coordinate
  representation; coordinate representation: E_I:x²+y²+z²-2xy-2yz-2zx=0, equivalently ∑cyc(x²-2yz)=0; the midpoints 0:1:1,1:0:1,1:1:0
  satisfy it; parameters and branches: none beyond the reference triangle ABC; related objects: T06-O01, T04-O01; principal/alias
  decision: NEW'
domain: 非退化参照三角形；齐次坐标三元组非零；切线和中心性质按明示来源与项目证明分账／nondegenerate reference; nonzero homogeneous triples; tangent and center properties
  are separated into identified source and project-proof evidence
degeneracy: 等腰、等边和直角不改变非零二次接口；边上其他点不因代入方便而自动成为切点；不与外接椭圆合并；零三元组拒绝／isosceles, equilateral and right inputs do not change the
  nonzero quadratic interface; another sideline point is not declared a tangency merely by substitution; it is not merged
  with the circumellipse; zero triples rejected
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §11.3.2 printed 133 PDF 141 PASSAGES
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, R1 §2, v0.1@2026-12-07 T06 Steiner inellipse seed
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-68, B3-DM-71／SYMBOLIC_CERTIFICATE B3-DM-68, B3-DM-71
- 本地有限精确复算 B3-DM-68, B3-DM-71／FINITE_COMPUTED local B3-DM-68, B3-DM-71
dependencies:
- B3-AX-03
- T04-O01
- T02-O05
dedup_key: (inscribed conic; fixed centroid-centered inellipse tangent at the three side midpoints; reference ABC; none beyond
  the reference triangle ABC; nondegenerate reference; nonzero homogeneous triples; tangent and center properties are separated
  into identified source and project-proof evidence)
verification:
- B3-DM-68
- B3-DM-71
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T06-O03｜Kiepert 双曲线｜B3-R7-C068

```yaml
id: T06-O03
kind: OBJECT
status: ACTIVE
title_zh: Kiepert 双曲线
title_en: Kiepert hyperbola
aliases:
- Kiepert rectangular circum-hyperbola
- Kiepert conic
sector: T06
definition: '对象类型：外接圆锥曲线与参数像接口；构造步骤：以 Kiepert 构造的透视中心轨迹为几何来源，并用冻结二次式表示其非退化曲线；代数零集与参数像分开；坐标表示：H_K:(b²-c²)yz+(c²-a²)zx+(a²-b²)xy=0；Kiepert
  参数代入按 B3-THM-17；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T04-O10、T02-O29、T06-O04；主／别名裁决：NEW／Object type: circumconic and parametric-image
  interface; construction: use the locus of perspectors of Kiepert constructions as the geometric source and the frozen quadratic
  for its nondegenerate curve; keep algebraic zero set and parametric image separate; coordinate representation: H_K:(b²-c²)yz+(c²-a²)zx+(a²-b²)xy=0;
  substitution of Kiepert parameters follows B3-THM-17; parameters and branches: none beyond the reference triangle ABC; related
  objects: T04-O10, T02-O29, T06-O04; principal/alias decision: NEW'
domain: 非退化参照三角形；作为双曲线要求非零且非分裂的已证曲线分支；形式接口先要求系数三元组非零；参数端点另按 D_K 检查／nondegenerate reference; as a hyperbola it requires the
  proved nonzero nonsplit curve branch; the formal interface first requires a nonzero coefficient triple; parameter endpoints
  are separately checked by D_K
degeneracy: b=c 且非等边时分解为 (c²-a²)x(z-y)=0，参数像只在 y=z；等边时方程恒等零而合法参数代表元仅 G，拒绝称为全平面轨迹；不并入额外边线支／for b=c and non-equilateral input
  it factors as (c²-a²)x(z-y)=0 and the parametric image lies only on y=z; in the equilateral case the form is identically
  zero while the only legal parameter representative is G, so an all-plane locus is rejected; no extra sideline branch is
  included
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §10.4.1 and §11.3.3 printed 122–123
  and 133 PDF 130–131 and 141 PASSAGES
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-17
- PROJECT 方法目录·Method Catalog, R6-v0.1@2026-12-07 B3-M-06
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-69, B3-DM-71／SYMBOLIC_CERTIFICATE B3-DM-69, B3-DM-71
- 本地有限精确复算 B3-DM-69, B3-DM-71／FINITE_COMPUTED local B3-DM-69, B3-DM-71
- 项目内一般证明见 B3-THM-17／PROVED_HERE general statement in B3-THM-17
dependencies:
- B3-THM-17
- B3-M-06
- T04-O10
- T02-O29
dedup_key: (circumconic and parametric-image interface; Kiepert-perspector circumconic with alternating squared-side quadratic
  and parameter branch; reference ABC; none beyond the reference triangle ABC; nondegenerate reference; as a hyperbola it
  requires the proved nonzero nonsplit curve branch; the formal interface first requires a nonzero coefficient triple; parameter
  endpoints are separately checked by D_K)
verification:
- B3-DM-69
- B3-DM-71
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T06-O04｜一般外接圆锥曲线接口｜B3-R7-C069

```yaml
id: T06-O04
kind: OBJECT
status: ACTIVE
title_zh: 一般外接圆锥曲线接口
title_en: General circumconic interface
aliases:
- circumconic interface
- 外接圆锥曲线代入接口
sector: T06
definition: '对象类型：有限参数圆锥曲线接口；构造步骤：用三个齐次系数指定过 A,B,C 的二次零集，并在主等角域内把它与一条直线的等角变换对应；不建立全部分类；坐标表示：C_(p,q,r):pyz+qzx+rxy=0；对应直线 L:p
  x/a²+q y/b²+r z/c²=0；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T05-O01、T06-O01、T06-O03；主／别名裁决：NEW／Object type: finite-parameter conic
  interface; construction: specify a quadratic zero set through A,B,C by three homogeneous coefficients and, on the principal
  isogonal domain, relate it to the isogonal transform of a line; no complete classification is built; coordinate representation:
  C_(p,q,r):pyz+qzx+rxy=0; corresponding line L:p x/a²+q y/b²+r z/c²=0; parameters and branches: none beyond the reference
  triangle ABC; related objects: T05-O01, T06-O01, T06-O03; principal/alias decision: NEW'
domain: (p,q,r)≠(0,0,0)，输入坐标三元组非零；等角代入守 xyz≠0 主域与另列扩展；实际非退化曲线类型须另证／(p,q,r)≠(0,0,0) and input coordinate triples nonzero; isogonal
  substitution observes the principal domain xyz≠0 and separate extensions; actual nondegenerate conic type requires separate
  proof
degeneracy: 零系数三元组拒绝；非零三元组不自动保证非分裂或非退化；等腰、等边和直角按具体 p,q,r 计算；零分母与第四交点公式不未经检查使用；Feuerbach 双曲线不在本轮／zero coefficient triple rejected;
  a nonzero triple does not automatically prove nonsplitting or nondegeneracy; isosceles, equilateral and right cases are
  computed for the specific p,q,r; zero denominators and fourth-intersection formulas are not used unchecked; the Feuerbach
  hyperbola is outside this round
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §9.1 printed 109–110 PDF 117–118
  PASSAGES
- PROJECT 方法目录·Method Catalog, R6-v0.1@2026-12-07 B3-M-06
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-70, B3-DM-71／SYMBOLIC_CERTIFICATE B3-DM-70, B3-DM-71
- 本地有限精确复算 B3-DM-70, B3-DM-71／FINITE_COMPUTED local B3-DM-70, B3-DM-71
dependencies:
- B3-M-06
- B3-THM-13
- T05-O01
- T03-O01
dedup_key: (finite-parameter conic interface; three-coefficient quadratic interface constrained to pass through the reference
  vertices; reference ABC; none beyond the reference triangle ABC; (p,q,r)≠(0,0,0) and input coordinate triples nonzero; isogonal
  substitution observes the principal domain xyz≠0 and separate extensions; actual nondegenerate conic type requires separate
  proof)
verification:
- B3-DM-70
- B3-DM-71
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

### T07 构造与作图

#### T07-O01｜尺规构造｜B3-R7-C070

```yaml
id: T07-O01
kind: OBJECT
status: ACTIVE
title_zh: 尺规构造
title_en: Ruler-and-compass construction
aliases:
- straightedge-and-compass construction
- 有限尺规命令序列
sector: T07
definition: '对象类型：有限构造协议；构造步骤：从已给有限点、直线和圆出发，以连接、作圆、求交等有限命令逐步构造目标；每步先验证前提和交点选择；坐标表示：记录为 (input,command_1,...,command_n,output)；每步附输入对象、确定性分支和合法交点，不以单一坐标式代替协议；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T05-O06、T07-O04、T07-O03；主／别名裁决：NEW／Object type: finite construction protocol; construction: starting from given
  finite points, lines and circles, construct the target by finitely many join, circle and intersection commands; verify premises
  and intersection choices before every step; coordinate representation: record (input,command_1,...,command_n,output); each
  step carries input objects, a deterministic branch and legal intersections rather than replacing the protocol by one coordinate
  formula; parameters and branches: none beyond the reference triangle ABC; related objects: T05-O06, T07-O04, T07-O03; principal/alias
  decision: NEW'
domain: 只处理冻结种子所需构造；所有命令在实欧氏模型中有定义，交点分支明示，输出满足目标谓词／only constructions required by frozen seeds; every command is defined in
  the real Euclidean model, intersection branches are explicit, and output satisfies the target predicate
degeneracy: '平行导致所求有限交点不存在、相切导致交点重合、两圆相离无实交点时停止或分案；尺规可构造不等于已证唯一；等腰和等边可能增加重合分支／parallel lines may remove a finite intersection,
  tangency may identify intersections, and disjoint circles may have no real intersection: stop or split; constructibility
  does not prove uniqueness; isosceles and equilateral inputs may add coincident branches'
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §1.2.1 and §2.2.1–§2.2.3 printed
  5 and 17–18 PDF 13 and 25–26 PASSAGES
- PROJECT 方法目录·Method Catalog, R6-v0.1@2026-12-07 B3-M-05
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 本地有限精确复算 B3-DM-72／FINITE_COMPUTED local B3-DM-72
dependencies:
- B3-M-05
- B3-AX-10
dedup_key: (finite construction protocol; finite validity-checked straightedge-and-compass command sequence for a frozen target;
  reference ABC; none beyond the reference triangle ABC; only constructions required by frozen seeds; every command is defined
  in the real Euclidean model, intersection branches are explicit, and output satisfies the target predicate)
verification:
- B3-DM-72
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T07-O02｜反演｜B3-R7-C071

```yaml
id: T07-O02
kind: OBJECT
status: ACTIVE
title_zh: 反演
title_en: Inversion
aliases:
- circle inversion
- 反演变换
sector: T07
definition: '对象类型：以圆为参数的点变换接口；构造步骤：指定反演中心 O 和正半径 k，对 X≠O 在射线 OX 上取 X''，使 OX·OX''=k²（有向射线意义）；坐标表示：I_(O,k)(X)=O+k²(X-O)/|X-O|²；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T01-O06、T07-O01、T07-O04；主／别名裁决：NEW／Object type: point-transformation interface parametrized by a circle; construction:
  specify center O and positive radius k; for X≠O take X'' on ray OX with OX·OX''=k² in the positive radial sense; coordinate
  representation: I_(O,k)(X)=O+k²(X-O)/|X-O|²; parameters and branches: none beyond the reference triangle ABC; related objects:
  T01-O06, T07-O01, T07-O04; principal/alias decision: NEW'
domain: 欧氏有限点 X≠O，k>0；反演圆 |X-O|=k 明示；中心点的射影补偿若使用必须另案／Euclidean finite X≠O with k>0; inversion circle |X-O|=k specified; any
  projective compensation at the center is a separate case
degeneracy: X=O 原式零分母并拒绝；反演圆上的点为重不动点；k=0 或负半径不作为通常反演；不未经证明宣称任意曲线仍变为某类曲线／X=O gives a zero denominator and is rejected; points
  on the inversion circle are fixed; k=0 or negative radius is not an ordinary inversion; no arbitrary curve-to-curve assertion
  is made without proof
sources:
- PROJECT 方法目录·Method Catalog, R6-v0.1@2026-12-07 B3-M-04 finite off-center inversion interface
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, R1 §2, v0.1@2026-12-07 T07 inversion seed
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 精确符号证书 B3-DM-72／SYMBOLIC_CERTIFICATE B3-DM-72
- 本地有限精确复算 B3-DM-72／FINITE_COMPUTED local B3-DM-72
dependencies:
- B3-M-04
- B3-AX-01
- T01-O06
dedup_key: (point-transformation interface parametrized by a circle; positive-radius radial reciprocal transformation about
  a fixed finite center; reference ABC; none beyond the reference triangle ABC; Euclidean finite X≠O with k>0; inversion circle
  |X-O|=k specified; any projective compensation at the center is a separate case)
verification:
- B3-DM-72
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T07-O03｜轨迹｜B3-R7-C072

```yaml
id: T07-O03
kind: OBJECT
status: ACTIVE
title_zh: 轨迹
title_en: Locus
aliases:
- locus interface
- 点集轨迹接口
sector: T07
definition: '对象类型：带双向覆盖证明的点集接口；构造步骤：把满足给定谓词的合法点组成集合；若宣称等于某几何图形，必须分别证明集合包含与反向覆盖；坐标表示：L={X∈D:Φ(X)=0}；若 D 中坐标和、分母或参数分支受限，全部写入
  D；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T06-O03、T07-O04；主／别名裁决：NEW／Object type: point-set interface with two-way coverage proof; construction:
  form the set of legal points satisfying a stated predicate; to identify it with a geometric figure, prove both inclusion
  and reverse coverage; coordinate representation: L={X∈D:Φ(X)=0}; all coordinate-sum, denominator and parameter-branch restrictions
  are written into D; parameters and branches: none beyond the reference triangle ABC; related objects: T06-O03, T07-O04;
  principal/alias decision: NEW'
domain: 谓词 Φ 与定义域 D 明确；正向代入和反向恢复分别有据；只处理冻结种子所需轨迹／predicate Φ and domain D explicit; forward substitution and backward recovery
  separately justified; only loci required by frozen seeds
degeneracy: 空集、单点、有限并集或全平面不得未经分类称为线、圆或圆锥曲线；零式 0=0 不自动给轨迹；参数像可能小于代数零集／an empty set, singleton, finite union or whole plane
  is not called a line, circle or conic without classification; 0=0 does not automatically give a locus; a parametric image
  may be smaller than the algebraic zero set
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §2.2.1–§2.2.3 printed 17–18 PDF
  25–26 PASSAGES
- PROJECT 方法目录·Method Catalog, R6-v0.1@2026-12-07 B3-M-05 and B3-M-06
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-71, B3-DM-72／SYMBOLIC_CERTIFICATE B3-DM-71, B3-DM-72
- 本地有限精确复算 B3-DM-71, B3-DM-72／FINITE_COMPUTED local B3-DM-71, B3-DM-72
dependencies:
- B3-M-05
- B3-M-06
- B3-AX-10
dedup_key: (point-set interface with two-way coverage proof; domain-restricted point set with explicit forward and backward
  coverage obligations; reference ABC; none beyond the reference triangle ABC; predicate Φ and domain D explicit; forward
  substitution and backward recovery separately justified; only loci required by frozen seeds)
verification:
- B3-DM-71
- B3-DM-72
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T07-O04｜存在性／唯一性接口｜B3-R7-C073

```yaml
id: T07-O04
kind: OBJECT
status: ACTIVE
title_zh: 存在性／唯一性接口
title_en: Existence and uniqueness interface
aliases:
- existence-uniqueness certificate
- 存在唯一性裁决
sector: T07
definition: '对象类型：构造裁决协议；构造步骤：对目标谓词分别给出存在见证、合法性和任意两个解相同的证明；若解不唯一则列出分支而不强行选定；坐标表示：解集 S={X∈D:Φ(X)}；裁决为 |S|=0、|S|=1 或 |S|>1，并附相应证书；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T07-O01、T07-O03；主／别名裁决：NEW／Object type: construction-decision protocol; construction: for a target predicate separately
  supply an existence witness, legality checks and a proof that any two solutions agree; if nonunique, list branches rather
  than forcing a choice; coordinate representation: solution set S={X∈D:Φ(X)}; decide |S|=0, |S|=1 or |S|>1 with corresponding
  certificates; parameters and branches: none beyond the reference triangle ABC; related objects: T07-O01, T07-O03; principal/alias
  decision: NEW'
domain: 目标谓词、定义域、等价关系和分支规则全部固定；存在与唯一性不得只凭坐标公式或图形外观／target predicate, domain, equivalence relation and branch rules fixed;
  existence and uniqueness cannot rest only on a coordinate formula or visual appearance
degeneracy: 无解、多解、相切重根、平行退化和特殊三角形重合分别记录；重根不重复计数也不自动证明几何唯一；存在见证不代替唯一性／no solution, multiple solutions, tangent repeated roots,
  parallel degeneracy and special-triangle coincidence are separately recorded; a repeated root is neither double-counted
  nor automatic geometric uniqueness; an existence witness does not replace uniqueness
sources:
- PROJECT 方法目录·Method Catalog, R6-v0.1@2026-12-07 B3-M-05
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, R1 §2, v0.1@2026-12-07 T07 existence and uniqueness seed
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 本地有限精确复算 B3-DM-72／FINITE_COMPUTED local B3-DM-72
dependencies:
- B3-M-05
- T07-O01
- T07-O03
dedup_key: (construction-decision protocol; solution-cardinality adjudication with explicit domain and equivalence relation;
  reference ABC; none beyond the reference triangle ABC; target predicate, domain, equivalence relation and branch rules fixed;
  existence and uniqueness cannot rest only on a coordinate formula or visual appearance)
verification:
- B3-DM-72
- B3-DM-73
- B3-DM-74
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

### T08 数据库与机器辅助

#### T08-O01｜ETC 对应记录｜B3-R7-C074

```yaml
id: T08-O01
kind: OBJECT
status: ACTIVE
title_zh: ETC 对应记录
title_en: ETC correspondence record
aliases:
- dated ETC alias record
- 带日期数据库标签
sector: T08
definition: '对象类型：数据库附属记录接口；构造步骤：逐条比较 X(1)—X(18) 的名称、定义段和坐标段与既有主卡；构造、参照角色、参数分支和定义域一致时才附日期别名，不新建几何主卡；坐标表示：ETC 三线 α:β:γ 转为重心
  aα:bβ:cγ；记录格式 (X(n)@2026-12-07,target_card,coordinate_conversion,decision)；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T03-O03、T03-O01；主／别名裁决：NEW／Object
  type: attached database-record interface; construction: compare the name, definition and coordinate passages of each X(1)—X(18)
  with existing principal cards; attach a dated alias only when construction, reference role, parameter branch and domain
  agree, without creating another geometric card; coordinate representation: ETC trilinears α:β:γ convert to barycentrics
  aα:bβ:cγ; record format (X(n)@2026-12-07,target_card,coordinate_conversion,decision); parameters and branches: none beyond
  the reference triangle ABC; related objects: T03-O03, T03-O01; principal/alias decision: NEW'
domain: 仅 B3-S02 的 NOTATION AND COORDINATES 与 X(1)—X(18) 指定段落，访问日期 2026-12-07；长关系表、X(19) 起和其他分页排除／only NOTATION AND COORDINATES
  and the identified X(1)—X(18) passages of B3-S02, accessed 2026-12-07; long relation lists, X(19) onward and other part
  pages are excluded
degeneracy: 坐标相同但构造不同不合并；数据库附加命题不升格为主构造；条目变化不改项目编号；X(9),X(12),X(15),X(16) 无既有主卡时登记排除而非新建；特殊三角形重合不改变对应规则／equal coordinates
  with different constructions do not merge; extra database assertions are not promoted to principal constructions; entry
  changes do not alter project identifiers; X(9),X(12),X(15),X(16) without existing principal cards are excluded rather than
  newly created; special-triangle coincidence does not change the rule
sources:
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only NOTATION AND COORDINATES
  and X(1)—X(18) name/definition/coordinate passages PASSAGES DATABASE_ASSERTION
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, R1 §2, v0.1@2026-12-07 T08 database correspondence seed
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-67, B3-DM-73／SYMBOLIC_CERTIFICATE B3-DM-67, B3-DM-73
- 本地有限精确复算 B3-DM-67, B3-DM-73／FINITE_COMPUTED local B3-DM-67, B3-DM-73
- 数据库断言，仅限 X(1)—X(18) 明示条目与访问日期／DATABASE_ASSERTION identified X(1)—X(18) entries and access date only
dependencies:
- B3-CAL-03
- T03-O03
- T03-O01
dedup_key: (attached database-record interface; dated database-to-principal-card correspondence using construction and coordinate
  checks; reference ABC; none beyond the reference triangle ABC; only NOTATION AND COORDINATES and the identified X(1)—X(18)
  passages of B3-S02, accessed 2026-12-07; long relation lists, X(19) onward and other part pages are excluded)
verification:
- B3-DM-67
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T08-O02｜精确符号证书｜B3-R7-C075

```yaml
id: T08-O02
kind: OBJECT
status: ACTIVE
title_zh: 精确符号证书
title_en: Exact symbolic certificate
aliases:
- symbolic certificate
- 符号恒等式证书
sector: T08
definition: '对象类型：机器辅助证据记录接口；构造步骤：用精确代数表达式记录输入、定义域、待证恒等式、化简步骤和零剩余；预期拒绝必须与输出同时核验；坐标表示：证书格式 (expression,domain,assumptions,residual,expected_rejection)；通过要求
  residual 精确为 0 且拒绝按预期触发；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T08-O03、T08-O04；主／别名裁决：NEW／Object type: machine-assisted evidence-record
  interface; construction: record inputs, domains, target identities, simplification steps and zero residuals using exact
  algebraic expressions; expected rejections are checked alongside outputs; coordinate representation: certificate format
  (expression,domain,assumptions,residual,expected_rejection); passage requires residual exactly zero and every expected rejection
  to trigger; parameters and branches: none beyond the reference triangle ABC; related objects: T08-O03, T08-O04; principal/alias
  decision: NEW'
domain: 所有符号、分支和定义域明示；只使用精确算术；一般证明状态另由证明文本授予／all symbols, branches and domains explicit; exact arithmetic only; general-proof
  status is separately conferred by proof text
degeneracy: 非零剩余、未处理零分母、零三元组或缺失预期拒绝均失败；等腰、等边、直角和参数端点分别计算；符号化简不反向扩大原式定义域／a nonzero residual, untreated zero denominator, zero
  triple or missing expected rejection fails; isosceles, equilateral, right and parameter endpoints are computed separately;
  symbolic simplification does not retroactively enlarge the original domain
sources:
- PROJECT 方法目录·Method Catalog, R6-v0.1@2026-12-07 B3-M-07
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, R1 §2, v0.1@2026-12-07 T08 exact symbolic certificate seed
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 精确符号证书 B3-DM-74／SYMBOLIC_CERTIFICATE B3-DM-74
- 本地有限精确复算 B3-DM-74／FINITE_COMPUTED local B3-DM-74
dependencies:
- B3-M-07
- B3-AX-10
dedup_key: (machine-assisted evidence-record interface; exact-arithmetic residual-and-rejection record with explicit domain;
  reference ABC; none beyond the reference triangle ABC; all symbols, branches and domains explicit; exact arithmetic only;
  general-proof status is separately conferred by proof text)
verification:
- B3-DM-74
- B3-DM-73
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T08-O03｜有限精确验算记录｜B3-R7-C076

```yaml
id: T08-O03
kind: OBJECT
status: ACTIVE
title_zh: 有限精确验算记录
title_en: Finite exact-computation record
aliases:
- finite computed local record
- 有限计算验证
sector: T08
definition: '对象类型：有限实例证据记录接口；构造步骤：对明示的有限精确输入独立计算坐标、Cartesian 构造、行列式或拒绝行为，保存输入和逐字输出；不枚举无限定义域；坐标表示：记录格式 (test_id,exact_inputs,independent_formulas,exact_outputs,pass_condition)；样本集合必须有限且完整列出；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T08-O02、T08-O04；主／别名裁决：NEW／Object type: finite-instance evidence-record interface; construction: independently
  compute coordinates, Cartesian constructions, determinants or rejection behavior for stated finite exact inputs, preserving
  inputs and verbatim outputs; no infinite domain is enumerated; coordinate representation: record format (test_id,exact_inputs,independent_formulas,exact_outputs,pass_condition);
  the sample set must be finite and fully listed; parameters and branches: none beyond the reference triangle ABC; related
  objects: T08-O02, T08-O04; principal/alias decision: NEW'
domain: 输入属于相应对象定义域，或明确作为预期拒绝输入；精确数域与独立比较公式固定；有限样本不声称覆盖所有情况／inputs lie in the object domain or are explicitly expected-rejection
  inputs; exact number fields and independent comparison formulas fixed; finite samples do not claim exhaustive coverage
degeneracy: 一般、等腰、等边、直角、边上点、零坐标和、零分母及参数端点按适用性列出；任何预期拒绝未触发即失败；程序无报错不等于通过／general, isosceles, equilateral, right, sideline,
  zero-sum, zero-denominator and parameter-endpoint cases are listed by applicability; any missing expected rejection fails;
  absence of a program error is not a pass
sources:
- PROJECT 方法目录·Method Catalog, R6-v0.1@2026-12-07 B3-M-07
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, R1 §2, v0.1@2026-12-07 §7 finite-computation criterion
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 本地有限精确复算 B3-DM-73, B3-DM-74／FINITE_COMPUTED local B3-DM-73, B3-DM-74
dependencies:
- B3-M-07
- B3-AX-10
- T08-O02
dedup_key: (finite-instance evidence-record interface; fully listed finite exact inputs with independent formulas and expected
  outputs; reference ABC; none beyond the reference triangle ABC; inputs lie in the object domain or are explicitly expected-rejection
  inputs; exact number fields and independent comparison formulas fixed; finite samples do not claim exhaustive coverage)
verification:
- B3-DM-73
- B3-DM-74
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T08-O04｜数值实验记录｜B3-R7-C077

```yaml
id: T08-O04
kind: OBJECT
status: ACTIVE
title_zh: 数值实验记录
title_en: Numerical-experiment record
aliases:
- floating-point experiment
- 数值近零候选记录
sector: T08
definition: '对象类型：非定理证据记录接口；构造步骤：用明示浮点公式、有限样本、容差和候选判则探索规律或寻找反例；近零只形成待精确裁决的候选；坐标表示：记录格式 (samples,float_formula,tolerance,candidate_rule)；|Δhat|<η
  仅输出“数值近零候选”，不输出 Δ=0；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T08-O02、T08-O03；主／别名裁决：NEW／Object type: non-theorem evidence-record interface;
  construction: explore patterns or seek counterexamples with explicit floating-point formulas, finite samples, tolerances
  and candidate rules; near-zero values only form candidates awaiting exact adjudication; coordinate representation: record
  format (samples,float_formula,tolerance,candidate_rule); |Δhat|<η yields only “numerically near-zero candidate”, never Δ=0;
  parameters and branches: none beyond the reference triangle ABC; related objects: T08-O02, T08-O03; principal/alias decision:
  NEW'
domain: 样本有限、浮点参数与容差明确；结论限候选发现、反例搜索或病态诊断；精确结论须另由符号证书或一般证明给出／finite samples with explicit floating-point parameters and tolerance;
  conclusions limited to candidate discovery, counterexample search or conditioning diagnosis; exact conclusions require a
  separate symbolic certificate or general proof
degeneracy: 小剩余不证明恒等式，数值非零不排除精确零；特殊三角形或退化输入的浮点病态须报告；不把数值实验混写为 FINITE_COMPUTED local 精确证据／a small residual does not prove an
  identity and numerical nonzero does not exclude exact zero; floating-point ill-conditioning at special or degenerate inputs
  is reported; numerical experiments are not mislabeled as FINITE_COMPUTED local exact evidence
sources:
- PROJECT 方法目录·Method Catalog, R6-v0.1@2026-12-07 B3-M-08
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, R1 §2, v0.1@2026-12-07 T08 numerical experiment seed
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 数值实验，仅产生近零候选／NUMERIC_EXPERIMENT near-zero candidates only
dependencies:
- B3-M-08
- B3-M-07
dedup_key: (non-theorem evidence-record interface; finite floating-point exploration with tolerance and non-exact candidate
  status; reference ABC; none beyond the reference triangle ABC; finite samples with explicit floating-point parameters and
  tolerance; conclusions limited to candidate discovery, counterexample search or conditioning diagnosis; exact conclusions
  require a separate symbolic certificate or general proof)
verification:
- B3-DM-74
- B3-DM-73
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

### 7. R9 接口与停止线

R9 必须重新检查：所有种子是否有去向、三条拆分是否完整、二十二条别名是否同键、十六条排除是否仍符合冻结边界、依赖闭包是否终止、所有退化测试是否真实运行、ETC 日期是否保留，以及 `B3-R7-C119` 是否已解决。未解决该项时，不得以“其他卡均已完成”为由授予限定范围 L1。

本轮在正文层与验证层交付后停止，不进入 R8。

## English Version

### 0. Stop Line and Actual Output of This Round

This round executes §1.2, §2, §3, §5, §7 and §8 of the [*Corpus Freeze and Card Schemas*](语料冻结与卡片规范·Corpus%20Freeze%20and%20Card%20Schemas.md). Starting from the closed seed table and indispensable definitional dependencies, every candidate receives exactly one disposition. Principal cards, an alias index, theorem dependencies, coordinate-and-degeneracy tests and failure paths are recorded. No whole-ETC crawl was started, no database entry was treated as a complete catalogue, and R8 was not entered.

Independent recomputation from the actual records yields **119 candidates, 77 principal cards, 22 alias merges, 3 combined-seed splits, 16 exclusions and 1 pending equivalence**. Splits follow object type and reference role rather than a presupposed total. Every principal card has the seventeen common fields; object type, construction, coordinates, parameters and branches, related objects and the principal/alias decision are structured inside `definition`.

**Scoped L1 candidates are not L1. `PENDING_EQUIVALENCE` in `B3-R7-C119` is an express blocker for R9. Local generation and acceptance do not mean GitHub synchronization. No new credentials, secret files, sensitive-data operations or other security authorization were added.**

### 1. Sources, Coverage and Evidence Separation

- `B3-S01` uses only directly read Yiu passages within the R1 freeze; printed and PDF positions are both recorded.
- `B3-S02` uses only `NOTATION AND COORDINATES` and the name, definition and coordinate passages of X(1)—X(18), actually opened on 7 December 2026. ETC identifiers are dated external labels only.
- The R2—R6 `B3-AX`, `B3-THM` and `B3-M` interfaces supply project-internal definitions, proofs and methods; “related,” “analogous” and “generalization” add no objects.
- `DEFINED_HERE`, `PROVED_HERE`, `STANDARD_EXTERNAL`, `DATABASE_ASSERTION`, `SYMBOLIC_CERTIFICATE`, `FINITE_COMPUTED local` and `NUMERIC_EXPERIMENT` remain separate. Finite instances prove no universal statement; numerical near-zero is not exact zero.
- No geometric object beyond the seed table was added. The provisional antipedal card preserves only R2's express internal construction and naming gap; it does not claim completed deduplication against the classical name.

### 2. Candidate-Disposition Ledger

| Decision | Count |
|---|---|
| NEW | 77 |
| ALIAS_OF | 22 |
| SPLIT_FROM | 3 |
| OUT_OF_SCOPE | 16 |
| PENDING_EQUIVALENCE | 1 |
| TOTAL | 119 |

| Sector | Chinese | English | Principal cards |
|---|---|---|---|
| T01 | 综合基础 | Synthetic foundations | 7 |
| T02 | 经典点线圆 | Classical points, lines and circles | 29 |
| T03 | 坐标与中心函数 | Coordinates and center functions | 12 |
| T04 | 派生三角形 | Derived triangles | 10 |
| T05 | 共轭与变换 | Conjugacies and transformations | 7 |
| T06 | 曲线与包络 | Curves and envelopes | 4 |
| T07 | 构造与作图 | Constructions and loci | 4 |
| T08 | 数据库与机器辅助 | Databases and machine assistance | 4 |

The complete machine-readable record is `验证·Verification/B3-R7候选与去重台账.json`. The table below lists every non-`NEW` record; candidate identifiers for the 77 `NEW` records appear directly in the object-card headings.

| ID | Candidate | Decision | Target | Origin |
|---|---|---|---|---|
| B3-R7-C078 | Homothety (T01 cross-sector occurrence) | ALIAS_OF | T05-O05 | R1 §2 T01 homothety seed |
| B3-R7-C079 | Circumcircle (T06 cross-sector occurrence) | ALIAS_OF | T02-O20 | R1 §2 T06 circles already registered in T02 |
| B3-R7-C080 | Incircle (T06 cross-sector occurrence) | ALIAS_OF | T02-O21 | R1 §2 T06 circles already registered in T02 |
| B3-R7-C081 | A-excircle (T06 cross-sector occurrence) | ALIAS_OF | T02-O22 | R1 §2 T06 circles already registered in T02 |
| B3-R7-C082 | B-excircle (T06 cross-sector occurrence) | ALIAS_OF | T02-O23 | R1 §2 T06 circles already registered in T02 |
| B3-R7-C083 | C-excircle (T06 cross-sector occurrence) | ALIAS_OF | T02-O24 | R1 §2 T06 circles already registered in T02 |
| B3-R7-C084 | Nine-point circle (T06 cross-sector occurrence) | ALIAS_OF | T02-O25 | R1 §2 T06 circles already registered in T02 |
| B3-R7-C085 | Brocard circle (T06 cross-sector occurrence) | ALIAS_OF | T02-O26 | R1 §2 T06 circles already registered in T02 |
| B3-R7-C086 | ETC X(1): Incenter | ALIAS_OF | T02-O01 | B3-S02 X(1) name/definition/coordinate passages@2026-12-07 |
| B3-R7-C087 | ETC X(2): Centroid | ALIAS_OF | T02-O05 | B3-S02 X(2) name/definition/coordinate passages@2026-12-07 |
| B3-R7-C088 | ETC X(3): Circumcenter | ALIAS_OF | T02-O06 | B3-S02 X(3) name/definition/coordinate passages@2026-12-07 |
| B3-R7-C089 | ETC X(4): Orthocenter | ALIAS_OF | T02-O07 | B3-S02 X(4) name/definition/coordinate passages@2026-12-07 |
| B3-R7-C090 | ETC X(5): Nine-point center | ALIAS_OF | T02-O08 | B3-S02 X(5) name/definition/coordinate passages@2026-12-07 |
| B3-R7-C091 | ETC X(6): Lemoine point | ALIAS_OF | T02-O12 | B3-S02 X(6) name/definition/coordinate passages@2026-12-07 |
| B3-R7-C092 | ETC X(7): Gergonne point | ALIAS_OF | T02-O10 | B3-S02 X(7) name/definition/coordinate passages@2026-12-07 |
| B3-R7-C093 | ETC X(8): Nagel point | ALIAS_OF | T02-O11 | B3-S02 X(8) name/definition/coordinate passages@2026-12-07 |
| B3-R7-C094 | ETC X(10): Spieker center | ALIAS_OF | T02-O09 | B3-S02 X(10) name/definition/coordinate passages@2026-12-07 |
| B3-R7-C095 | ETC X(11): Feuerbach point | ALIAS_OF | T02-O17 | B3-S02 X(11) name/definition/coordinate passages@2026-12-07 |
| B3-R7-C096 | ETC X(13): First Fermat point (outward construction) | ALIAS_OF | T02-O13 | B3-S02 X(13) name/definition/coordinate passages@2026-12-07 |
| B3-R7-C097 | ETC X(14): Second Fermat point (inward construction) | ALIAS_OF | T02-O14 | B3-S02 X(14) name/definition/coordinate passages@2026-12-07 |
| B3-R7-C098 | ETC X(17): First Napoleon point (outward construction) | ALIAS_OF | T02-O15 | B3-S02 X(17) name/definition/coordinate passages@2026-12-07 |
| B3-R7-C099 | ETC X(18): Second Napoleon point (inward construction) | ALIAS_OF | T02-O16 | B3-S02 X(18) name/definition/coordinate passages@2026-12-07 |
| B3-R7-C100 | Combined Ceva/Menelaus configuration seed | SPLIT_FROM | T01-O04, T01-O05 | R1 §2 T01 Ceva/Menelaus configurations |
| B3-R7-C101 | Combined tripole/tripolar seed | SPLIT_FROM | T03-O11, T03-O12 | R1 §2 T03 tripole/tripolar |
| B3-R7-C102 | Generic reflection seed | SPLIT_FROM | T05-O03, T05-O04 | R1 §2 T05 reflection |
| B3-R7-C103 | ETC X(9) Mittenpunkt | OUT_OF_SCOPE | — | B3-S02 X(9)@2026-12-07 |
| B3-R7-C104 | ETC X(12) | OUT_OF_SCOPE | — | B3-S02 X(12)@2026-12-07 |
| B3-R7-C105 | ETC X(15) | OUT_OF_SCOPE | — | B3-S02 X(15)@2026-12-07 |
| B3-R7-C106 | ETC X(16) | OUT_OF_SCOPE | — | B3-S02 X(16)@2026-12-07 |
| B3-R7-C107 | X(19) and later entries | OUT_OF_SCOPE | — | R1 §1.1 and §3.3 |
| B3-R7-C108 | Other ETC part pages and glossary expansion | OUT_OF_SCOPE | — | R1 §1.1 and §3.3 |
| B3-R7-C109 | Objects occurring only in ETC long relation lists | OUT_OF_SCOPE | — | R1 §3.2 |
| B3-R7-C110 | Feuerbach hyperbola | OUT_OF_SCOPE | — | R1 §2 T06 express boundary |
| B3-R7-C111 | Arbitrary cubics and higher-degree curves | OUT_OF_SCOPE | — | R1 §2 T06 and §3.4 |
| B3-R7-C112 | Complete special-conic and envelope classification | OUT_OF_SCOPE | — | R1 §2 T06 express boundary |
| B3-R7-C113 | Arbitrary birational transformations and unspecified totality of center functions | OUT_OF_SCOPE | — | R1 §2 T03/T05 express boundary |
| B3-R7-C114 | Modern generalizations and arbitrary parameter families | OUT_OF_SCOPE | — | R1 §3.4 |
| B3-R7-C115 | Exercises, isolated examples and purely numerical computations | OUT_OF_SCOPE | — | R1 §3.1 |
| B3-R7-C116 | Candidates supported only by a personal name or database number | OUT_OF_SCOPE | — | R1 §3.5 |
| B3-R7-C117 | Additional objects in unread monographs and CHECK_ONLY sources | OUT_OF_SCOPE | — | R1 §1.1 and §3.3 |
| B3-R7-C118 | Repackaging C1/C2 or another branch treatise as B3 objects | OUT_OF_SCOPE | — | R1 §3.7 |
| B3-R7-C119 | Classical antipedal-triangle naming equivalence | PENDING_EQUIVALENCE | T04-O03 | R1 §2 T04 antipedal seed + R2 explicit source gap |

### 3. Deduplication, Aliases and Conditional Relations

The deduplication key is `(object type, constructive definition, reference role, parameters and branches, domain)`. T01 homothety merges into T05-O05; the seven T06 circle occurrences merge into their T02 cards; fourteen identified ETC records are dated aliases only. Distinct constructions remain distinct even when their outputs coincide in a special triangle.

| ID | Type | Objects | Condition | Non-merge reason |
|---|---|---|---|---|
| B3-R7-REL-001 | DEFINITION_EQUIVALENCE_AT_PARAMETER | T04-O02, T04-O01 | finite P=O; the medial triangle is nondegenerate | only the parameterized construction equivalence is recorded; variable pedal and fixed midpoint definitions remain distinct |
| B3-R7-REL-002 | DEFINITION_EQUIVALENCE_AT_PARAMETER | T04-O02, T04-O07 | P=H; a nondegenerate orthic triangle additionally requires no right angle | fixed-H and variable-P deduplication keys remain different |
| B3-R7-REL-003 | DEFINITION_EQUIVALENCE_AT_PARAMETER | T04-O03, T04-O06 | finite nonvertex P=O; projective constructions agree, while the finite version additionally requires no right angle | this equivalence does not resolve PENDING_EQUIVALENCE for the classical external antipedal name |
| B3-R7-REL-004 | PARAMETER_SPECIALIZATION | T05-O05, T05-O04 | generic homothety specialized to k=-1 with center O | central reflection and free-ratio homothety do not share a deduplication key |
| B3-R7-REL-005 | PARAMETER_SPECIALIZATION | T04-O10, T04-O01 | Kiepert homogeneous parameter v=0 with u≠0 | the endpoint equivalence does not automatically extend the cotangent chart to v=0 |
| B3-R7-REL-006 | COINCIDES_UNDER | T02-O01, T02-O05, T02-O06, T02-O07, T02-O08, T02-O09, T02-O10, T02-O11, T02-O12, T02-O13, T02-O15, T02-O16, T02-O18, T02-O19 | in an equilateral triangle the outputs of these legal constructions coincide at the common center; T02-O14 and T02-O17 are outside their legal equilateral domains | conditional coincidence merges no construction and designates no unique Euler line, Brocard axis or Feuerbach point |
| B3-R7-REL-007 | DEGENERATE_UNDER | T02-O20, T02-O21, T02-O25, T02-O17 | in an equilateral triangle the incircle and nine-point circle coincide, the Feuerbach coordinate is 0:0:0, and no unique contact is designated | circle coincidence is not miswritten as a unique contact coinciding with the center |
| B3-R7-REL-008 | UNDEFINED_UNDER | T02-O27, T02-O29 | in an equilateral triangle O=G=H=K, so neither the Euler line nor the Brocard axis is arbitrarily selected | a later nonzero formal expression cannot retroactively supply a definition |
| B3-R7-REL-009 | SPLIT_CURVE_UNDER | T06-O03 | for b=c and non-equilateral input it is (c²-a²)x(z-y)=0; in the equilateral case the quadratic is identically zero | algebraic zero set, parametric image and curve name remain separate |

### 4. Theorem and Interface Dependencies

There are 103 object-to-object prerequisite edges; the first DAG check found no cycle and no missing object identifier. Full per-card dependencies occur in each YAML `dependencies` field. Theorem dependencies are summarized by sector below; method, coordinate and calibration interfaces remain in the cards and JSON rather than being silently omitted.

| Sector | Name | Theorem dependencies |
|---|---|---|
| T01 | Synthetic foundations | B3-THM-01, B3-THM-02, B3-THM-03, B3-THM-04 |
| T02 | Classical points, lines and circles | B3-THM-01, B3-THM-05, B3-THM-06, B3-THM-07, B3-THM-08, B3-THM-09, B3-THM-10, B3-THM-11, B3-THM-13, B3-THM-15, B3-THM-16 |
| T03 | Coordinates and center functions | — |
| T04 | Derived triangles | B3-THM-12, B3-THM-17 |
| T05 | Conjugacies and transformations | B3-THM-13, B3-THM-14 |
| T06 | Curves and envelopes | B3-THM-13, B3-THM-14, B3-THM-17 |
| T07 | Constructions and loci | — |
| T08 | Databases and machine assistance | — |

### 5. Failure-Path Index

Each card's `degeneracy` field gives object-level cases; this table indexes cross-card failure paths. Actual exact outputs and expected rejections for `B3-DM-61—75` occur in the R7 verification record.

| Trigger | Mandatory handling | Principal interfaces |
|---|---|---|
| Zero triple | Reject as a point or direction; check before simplification | T02, T03, T04, T05, T06 |
| Zero coordinate sum | No affine normalization; treat only as a direction at infinity or projective object | T03, T04, T05 |
| Zero denominator in the original formula | Reject the original formula; cancellation does not automatically extend it | T02 Fermat/Napoleon, T04 circumcevian, T05 conjugacies/quotient, T03 tripolar |
| Right triangle | Orthic degeneracy; one tangential vertex at infinity; Conway zeros checked in original formulas | T02, T04 |
| Equilateral triangle | No unique Feuerbach point; no arbitrary Euler line or Brocard axis; Kiepert form identically zero | T02, T06 |
| Parameter on the circumcircle | Pedal feet collinear and provisional antipedal lines concurrent; pointwise and triangle constructions separated | T04-O02, T04-O03 |
| Kiepert endpoints and roots | Decide u=0, v=0, D_K=0, real quadratic roots and zero parameter separately | T04-O10, T06-O03 |
| Split curve and parametric image | The extra isosceles branch is not included in the image; an identically zero form is not an all-plane locus | T06-O03, T07-O03 |
| Database and evidence | Dynamic entries authorize no card; numerical near-zero is not exact zero; finite instances prove no universal theorem | T08 |
| Source gap | Classical antipedal naming equivalence remains open and blocks silent R9 rating | T04-O03, B3-R7-C119 |

### 6. Formal Object Cards

These cards are `ACTIVE` project-internal formal object cards, but “formal card” does not mean that L1 has been awarded. Every card invokes the coverage/deduplication/dependency audit `B3-DM-73` and the evidence-separation audit `B3-DM-74`; applicable cases are executed card by card in `B3-DM-75`, while non-applicable entries record only structural reasons.

### T01 Synthetic foundations

#### T01-O01｜Directed division｜B3-R7-C001

```yaml
id: T01-O01
kind: OBJECT
status: ACTIVE
title_zh: 有向分比
title_en: Directed division
aliases:
- 直线分比
- division ratio
sector: T01
definition: '对象类型：一维仿射构形；构造步骤：在指定方向的直线上取 B,C,X，先固定有向长度再形成分比；坐标表示：t=BX/BC，X=(1-t)B+tC；另记 XC:BX 为齐次质量比；参数与分支：有向直线与点次序 B,C,X；相关对象：T03-O01、T01-O04、T01-O05；主／别名裁决：NEW／Object
  type: one-dimensional affine configuration; construction: on a directed line take B,C,X, fix signed lengths, then form the
  division ratio; coordinate representation: t=BX/BC, X=(1-t)B+tC; XC:BX also records the homogeneous mass ratio; parameters
  and branches: oriented line and ordered points B,C,X; related objects: T03-O01, T01-O04, T01-O05; principal/alias decision:
  NEW'
domain: B≠C 且直线方向已指定；使用分式时相应分母非零／B and C distinct and line direction fixed; every displayed denominator nonzero
degeneracy: B=C 拒绝；反转直线方向会同步改变有向长度；内外分点不由无向长度区分／coincident base points rejected; reversing orientation changes signed lengths
  consistently; unsigned lengths cannot distinguish internal and external division
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §1.1.1 printed 1 PDF 9 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-01
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-61／SYMBOLIC_CERTIFICATE B3-DM-61
- 本地有限精确复算 B3-DM-61／FINITE_COMPUTED local B3-DM-61
dependencies:
- B3-AX-01
dedup_key: (one-dimensional affine configuration; signed ratio on an oriented line with distinct base points; reference ABC;
  oriented line and ordered points B,C,X; B and C distinct and line direction fixed; every displayed denominator nonzero)
verification:
- B3-DM-61
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T01-O02｜Harmonic division｜B3-R7-C002

```yaml
id: T01-O02
kind: OBJECT
status: ACTIVE
title_zh: 调和分割
title_en: Harmonic division
aliases:
- 调和共轭
- harmonic conjugate
sector: T01
definition: '对象类型：四点构形；构造步骤：在直线 BC 上取 X,Y，使有向分比满足 BX/XC=-BY/YC；X,Y 互为关于 B,C 的调和共轭；坐标表示：BX/XC+BY/YC=0；尺规构形见 Yiu §1.1.4；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T01-O01、T02-O17；主／别名裁决：NEW／Object type: four-point configuration; construction: take X,Y on line BC with signed
  ratios BX/XC=-BY/YC; X and Y are harmonic conjugates with respect to B,C; coordinate representation: BX/XC+BY/YC=0; for
  the ruler-and-compass configuration see Yiu §1.1.4; parameters and branches: none beyond the reference triangle ABC; related
  objects: T01-O01, T02-O17; principal/alias decision: NEW'
domain: B,C 为不同点，所用 XC 与 YC 非零；射影延拓须另行定义，不能偷偷除以零／B and C distinct, with XC and YC nonzero in the affine formula; any projective
  extension requires a separate definition
degeneracy: 中点或无穷远端的射影情形不代入普通分式；B=C 或零分母拒绝／midpoint and infinite-end projective cases are not substituted into the affine
  fractions; coincident base points and zero denominators rejected
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §1.1.3–§1.1.4 printed 2–3 PDF
  10–11 PASSAGES
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-61／SYMBOLIC_CERTIFICATE B3-DM-61
- 本地有限精确复算 B3-DM-61／FINITE_COMPUTED local B3-DM-61
dependencies:
- B3-AX-01
- T01-O01
dedup_key: (four-point configuration; ordered harmonic conjugacy relative to an ordered base pair; reference ABC; none beyond
  the reference triangle ABC; B and C distinct, with XC and YC nonzero in the affine formula; any projective extension requires
  a separate definition)
verification:
- B3-DM-61
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T01-O03｜Similarity｜B3-R7-C003

```yaml
id: T01-O03
kind: OBJECT
status: ACTIVE
title_zh: 相似
title_en: Similarity
aliases:
- 直接相似
- 反向相似
- direct similarity
- opposite similarity
sector: T01
definition: '对象类型：变换与图形关系；构造步骤：采用 R2 定义：保持所有普通长度之比的非退化仿射变换；按有向面积符号分直接与反向；坐标表示：X↦AX+b 的有限仿射式须另行给出；长度比为 k>0，面积符号决定方向分支；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：NONE_RECORDED；主／别名裁决：NEW／Object type: transformation and figure relation; construction: use the R2 definition:
  a nondegenerate affine transformation preserving all ordinary length ratios, split by the sign of directed area; coordinate
  representation: a finite affine form X↦AX+b must be specified separately; the length ratio is k>0 and the directed-area
  sign fixes the orientation branch; parameters and branches: none beyond the reference triangle ABC; related objects: NONE_RECORDED;
  principal/alias decision: NEW'
domain: 非退化实仿射变换且 k>0；退化缩放不称相似变换／nondegenerate real affine transformation with positive length ratio k; degenerate scaling
  is not a similarity transformation
degeneracy: k=0 拒绝；反向相似改变有向面积符号；等腰或等边不改变定义／zero ratio rejected; opposite similarity reverses directed-area sign; isosceles
  and equilateral inputs do not alter the definition
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §1.1.2 printed 2 PDF 10 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-01
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-61／SYMBOLIC_CERTIFICATE B3-DM-61
- 本地有限精确复算 B3-DM-61／FINITE_COMPUTED local B3-DM-61
dependencies:
- B3-AX-01
dedup_key: (transformation and figure relation; nondegenerate affine map preserving ordinary length ratios with orientation
  branch; reference ABC; none beyond the reference triangle ABC; nondegenerate real affine transformation with positive length
  ratio k; degenerate scaling is not a similarity transformation)
verification:
- B3-DM-61
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: Yiu 该段直接给出两圆相似中心而非本项目一般相似定义；一般定义只记 DEFINED_HERE，不伪称逐字外引／the Yiu passage directly treats centers of similitude
  of two circles, not this general project definition; the latter is DEFINED_HERE rather than a fabricated verbatim quotation
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T01-O04｜Ceva configuration｜B3-R7-C004

```yaml
id: T01-O04
kind: OBJECT
status: ACTIVE
title_zh: Ceva 构形
title_en: Ceva configuration
aliases:
- 塞瓦构形
- cevian concurrence configuration
sector: T01
definition: '对象类型：三线共点构形；构造步骤：在 BC,CA,AB 上分别取迹 X,Y,Z，并连接 AX,BY,CZ；共点性由有向分比判据另行证明；坐标表示：BX/XC·CY/YA·AZ/ZB=+1（各分母非零的仿射陈述）；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T04-O04、T01-O05；主／别名裁决：NEW／Object type: three-line concurrence configuration; construction: take traces X,Y,Z on
  BC,CA,AB and join AX,BY,CZ; concurrence is separately proved by the directed-ratio criterion; coordinate representation:
  BX/XC·CY/YA·AZ/ZB=+1 (affine statement with all denominators nonzero); parameters and branches: none beyond the reference
  triangle ABC; related objects: T04-O04, T01-O05; principal/alias decision: NEW'
domain: 参照三角形非退化，三条连线有定义；仿射分式要求相应迹非基准端点／nondegenerate reference and defined connectors; affine fractions require the relevant
  traces to differ from base endpoints
degeneracy: 顶点连线不唯一或分母为零时原式拒绝；共点不代表三迹两两不同／undefined vertex connectors and zero denominators reject the original formula; concurrence
  does not imply pairwise distinct traces
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §1.1.4 printed 3 PDF 11 PASSAGES
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-01
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-61／SYMBOLIC_CERTIFICATE B3-DM-61
- 本地有限精确复算 B3-DM-61／FINITE_COMPUTED local B3-DM-61
- 共点判据一般证明见 B3-THM-01／PROVED_HERE concurrence criterion in B3-THM-01
dependencies:
- B3-AX-01
- B3-THM-01
- T01-O01
dedup_key: (three-line concurrence configuration; three vertex-to-sideline-trace connectors with directed-ratio concurrence;
  reference ABC; none beyond the reference triangle ABC; nondegenerate reference and defined connectors; affine fractions
  require the relevant traces to differ from base endpoints)
verification:
- B3-DM-61
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T01-O05｜Menelaus configuration｜B3-R7-C005

```yaml
id: T01-O05
kind: OBJECT
status: ACTIVE
title_zh: Menelaus 构形
title_en: Menelaus configuration
aliases:
- 梅涅劳斯构形
- transversal collinearity configuration
sector: T01
definition: '对象类型：三点共线构形；构造步骤：在三条边线上分别取 X,Y,Z，研究其共线；与 Ceva 的连线共点参照角色不同；坐标表示：BX/XC·CY/YA·AZ/ZB=-1（各分母非零的仿射陈述）；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T01-O04；主／别名裁决：NEW／Object type: three-point collinearity configuration; construction: take X,Y,Z on the three sidelines
  and study their collinearity; its reference role differs from Ceva concurrence; coordinate representation: BX/XC·CY/YA·AZ/ZB=-1
  (affine statement with all denominators nonzero); parameters and branches: none beyond the reference triangle ABC; related
  objects: T01-O04; principal/alias decision: NEW'
domain: 参照三角形非退化；三个边线迹及有向分比均有定义／nondegenerate reference with three sideline traces and defined directed ratios
degeneracy: 零分母拒绝；重复点造成的退化共线不自动视为非退化横截线／zero denominators rejected; degenerate collinearity from repeated points is not automatically
  a nondegenerate transversal
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §1.1.4 printed 3 PDF 11 PASSAGES
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-02
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-61／SYMBOLIC_CERTIFICATE B3-DM-61
- 本地有限精确复算 B3-DM-61／FINITE_COMPUTED local B3-DM-61
- 共线判据一般证明见 B3-THM-02／PROVED_HERE collinearity criterion in B3-THM-02
dependencies:
- B3-AX-01
- B3-THM-02
- T01-O01
dedup_key: (three-point collinearity configuration; three sideline traces with directed-ratio collinearity; reference ABC;
  none beyond the reference triangle ABC; nondegenerate reference with three sideline traces and defined directed ratios)
verification:
- B3-DM-61
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T01-O06｜Power of a point with respect to a circle｜B3-R7-C006

```yaml
id: T01-O06
kind: OBJECT
status: ACTIVE
title_zh: 圆幂
title_en: Power of a point with respect to a circle
aliases:
- 点关于圆的幂
- circle power
sector: T01
definition: '对象类型：点—圆度量函数；构造步骤：给定圆心 O 和正半径 R，对任意有限点 P 计算 OP²-R²；坐标表示：Π_O(P)=|P-O|²-R²；有向割线乘积见 B3-THM-03；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T01-O07；主／别名裁决：NEW／Object type: point-circle metric function; construction: given center O and positive radius
  R, evaluate OP²-R² for every finite point P; coordinate representation: Π_O(P)=|P-O|²-R²; for directed secant products see
  B3-THM-03; parameters and branches: none beyond the reference triangle ABC; related objects: T01-O07; principal/alias decision:
  NEW'
domain: 有限 Euclidean 点 P 与通常圆 O(R)，R>0／finite Euclidean point P and ordinary circle O(R) with positive R
degeneracy: R≤0 非通常圆；圆内、圆上、圆外分别给负、零、正幂；切线分支不得静默选取／nonpositive radius is not an ordinary circle; power is negative, zero or
  positive inside, on or outside; tangent branches are never silently selected
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §1.1.5 printed 4 PDF 12 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-01
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-03
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-61／SYMBOLIC_CERTIFICATE B3-DM-61
- 本地有限精确复算 B3-DM-61／FINITE_COMPUTED local B3-DM-61
- 割线恒等式一般证明见 B3-THM-03／PROVED_HERE secant identity in B3-THM-03
dependencies:
- B3-AX-01
- B3-THM-03
dedup_key: (point-circle metric function; signed squared-distance minus squared-radius for a fixed ordinary circle; reference
  ABC; none beyond the reference triangle ABC; finite Euclidean point P and ordinary circle O(R) with positive R)
verification:
- B3-DM-61
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T01-O07｜Radical axis｜B3-R7-C007

```yaml
id: T01-O07
kind: OBJECT
status: ACTIVE
title_zh: 根轴
title_en: Radical axis
aliases:
- 两圆根轴
- radical axis of two circles
sector: T01
definition: '对象类型：直线轨迹；构造步骤：对两个通常圆取所有等幂点；在圆方程接口中相减消去二次项；坐标表示：Π_1(X)=Π_2(X)；圆心不同者得到垂直于连心线的直线；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T01-O06；主／别名裁决：NEW／Object
  type: line locus; construction: take all points of equal power for two ordinary circles; subtract their circle equations
  to eliminate quadratic terms; coordinate representation: Π_1(X)=Π_2(X); distinct centers give a line perpendicular to the
  center line; parameters and branches: none beyond the reference triangle ABC; related objects: T01-O06; principal/alias
  decision: NEW'
domain: 两个通常圆；作为唯一直线陈述时圆心不同；同心不同半径时为空轨迹，同心同圆时为全体平面点的退化等式／two ordinary circles; distinct centers for the unique-line statement;
  concentric unequal circles give an empty locus and coincident circles a degenerate universal equation
degeneracy: 不得把同心空集或全平面硬写成一条直线；相切交点重数另案／an empty concentric case or the whole plane is not forced into a line; tangency multiplicity
  is treated separately
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §5.5 printed 69 PDF 77 PASSAGES
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-04
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-61／SYMBOLIC_CERTIFICATE B3-DM-61
- 本地有限精确复算 B3-DM-61／FINITE_COMPUTED local B3-DM-61
- 根轴分类一般证明见 B3-THM-04／PROVED_HERE radical-axis classification in B3-THM-04
dependencies:
- B3-AX-01
- B3-THM-03
- B3-THM-04
- T01-O06
dedup_key: (line locus; equal-power locus of an ordered pair of ordinary circles with concentric split; reference ABC; none
  beyond the reference triangle ABC; two ordinary circles; distinct centers for the unique-line statement; concentric unequal
  circles give an empty locus and coincident circles a degenerate universal equation)
verification:
- B3-DM-61
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

### T02 Classical points, lines and circles

#### T02-O01｜Incenter｜B3-R7-C008

```yaml
id: T02-O01
kind: OBJECT
status: ACTIVE
title_zh: 内心
title_en: Incenter
aliases:
- I
- incenter
- ETC X(1)@2026-12-07
sector: T02
definition: '对象类型：点；构造步骤：三条内角平分线的交点；等价地，内切圆圆心；坐标表示：barycentric a:b:c; trilinear 1:1:1；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T02-O21、T02-O02、T02-O03、T02-O04；主／别名裁决：NEW／Object
  type: point; construction: intersection of the three internal angle bisectors; equivalently, the incircle center; coordinate
  representation: barycentric a:b:c; trilinear 1:1:1; parameters and branches: none beyond the reference triangle ABC; related
  objects: T02-O21, T02-O02, T02-O03, T02-O04; principal/alias decision: NEW'
domain: 非退化实 Euclidean 三角形；构造坐标逐项合法／nondegenerate real Euclidean triangle; every constructive coordinate is separately valid
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; equilateral coincidences
  are conditional and do not merge constructions; right triangles are checked for zero coordinates and zero denominators in
  the original formula
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §1.2.2 printed 5 PDF 13 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(1)
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-01
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64
dependencies:
- B3-AX-01
dedup_key: (point; internal-angle-bisector concurrence with positive cyclic side-length barycentrics; reference ABC; none
  beyond the reference triangle ABC; nondegenerate real Euclidean triangle; every constructive coordinate is separately valid)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O02｜A-excenter｜B3-R7-C009

```yaml
id: T02-O02
kind: OBJECT
status: ACTIVE
title_zh: A 旁心
title_en: A-excenter
aliases:
- I_a
- A-excenter
sector: T02
definition: '对象类型：点；构造步骤：A 内角平分线与另外两个外角平分线的交点；坐标表示：barycentric -a:b:c; corresponding signed trilinear branch；参数与分支：固定顶点 A
  的内外角平分线分支；相关对象：T02-O22、T04-O08；主／别名裁决：NEW／Object type: point; construction: intersection of the A internal bisector with
  the other two external bisectors; coordinate representation: barycentric -a:b:c; corresponding signed trilinear branch;
  parameters and branches: fixed internal/external bisector branch anchored at A; related objects: T02-O22, T04-O08; principal/alias
  decision: NEW'
domain: 非退化实 Euclidean 三角形；构造坐标逐项合法／nondegenerate real Euclidean triangle; every constructive coordinate is separately valid
degeneracy: '等腰保持镜像约束；等边时三个旁心彼此及与共同中心均不重合，只登记条件对称，不合并构造；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; in an equilateral triangle the three excenters are distinct from one another and from the common center; only conditional symmetry is recorded and constructions are not merged; right triangles are checked for zero coordinates and zero denominators in the original formula'
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §4.6.1 printed 58 PDF 66 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(1) excenter paragraph
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 §9 excentral construction
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64
dependencies:
- B3-AX-01
- T02-O01
dedup_key: (point; A-vertex internal and complementary external bisector concurrence with fixed sign branch; reference ABC;
  fixed internal/external bisector branch anchored at A; nondegenerate real Euclidean triangle; every constructive coordinate
  is separately valid)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O03｜B-excenter｜B3-R7-C010

```yaml
id: T02-O03
kind: OBJECT
status: ACTIVE
title_zh: B 旁心
title_en: B-excenter
aliases:
- I_b
- B-excenter
sector: T02
definition: '对象类型：点；构造步骤：B 内角平分线与另外两个外角平分线的交点；坐标表示：barycentric a:-b:c; corresponding signed trilinear branch；参数与分支：固定顶点 B
  的内外角平分线分支；相关对象：T02-O23、T04-O08；主／别名裁决：NEW／Object type: point; construction: intersection of the B internal bisector with
  the other two external bisectors; coordinate representation: barycentric a:-b:c; corresponding signed trilinear branch;
  parameters and branches: fixed internal/external bisector branch anchored at B; related objects: T02-O23, T04-O08; principal/alias
  decision: NEW'
domain: 非退化实 Euclidean 三角形；构造坐标逐项合法／nondegenerate real Euclidean triangle; every constructive coordinate is separately valid
degeneracy: '等腰保持镜像约束；等边时三个旁心彼此及与共同中心均不重合，只登记条件对称，不合并构造；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; in an equilateral triangle the three excenters are distinct from one another and from the common center; only conditional symmetry is recorded and constructions are not merged; right triangles are checked for zero coordinates and zero denominators in the original formula'
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §4.6.1 printed 58 PDF 66 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(1) excenter paragraph
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 §9 excentral construction
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64
dependencies:
- B3-AX-01
- T02-O01
dedup_key: (point; B-vertex internal and complementary external bisector concurrence with fixed sign branch; reference ABC;
  fixed internal/external bisector branch anchored at B; nondegenerate real Euclidean triangle; every constructive coordinate
  is separately valid)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O04｜C-excenter｜B3-R7-C011

```yaml
id: T02-O04
kind: OBJECT
status: ACTIVE
title_zh: C 旁心
title_en: C-excenter
aliases:
- I_c
- C-excenter
sector: T02
definition: '对象类型：点；构造步骤：C 内角平分线与另外两个外角平分线的交点；坐标表示：barycentric a:b:-c; corresponding signed trilinear branch；参数与分支：固定顶点 C
  的内外角平分线分支；相关对象：T02-O24、T04-O08；主／别名裁决：NEW／Object type: point; construction: intersection of the C internal bisector with
  the other two external bisectors; coordinate representation: barycentric a:b:-c; corresponding signed trilinear branch;
  parameters and branches: fixed internal/external bisector branch anchored at C; related objects: T02-O24, T04-O08; principal/alias
  decision: NEW'
domain: 非退化实 Euclidean 三角形；构造坐标逐项合法／nondegenerate real Euclidean triangle; every constructive coordinate is separately valid
degeneracy: '等腰保持镜像约束；等边时三个旁心彼此及与共同中心均不重合，只登记条件对称，不合并构造；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; in an equilateral triangle the three excenters are distinct from one another and from the common center; only conditional symmetry is recorded and constructions are not merged; right triangles are checked for zero coordinates and zero denominators in the original formula'
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §4.6.1 printed 58 PDF 66 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(1) excenter paragraph
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 §9 excentral construction
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64
dependencies:
- B3-AX-01
- T02-O01
dedup_key: (point; C-vertex internal and complementary external bisector concurrence with fixed sign branch; reference ABC;
  fixed internal/external bisector branch anchored at C; nondegenerate real Euclidean triangle; every constructive coordinate
  is separately valid)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O05｜Centroid｜B3-R7-C012

```yaml
id: T02-O05
kind: OBJECT
status: ACTIVE
title_zh: 重心
title_en: Centroid
aliases:
- G
- 重心点
- centroid of vertices
- ETC X(2)@2026-12-07
sector: T02
definition: '对象类型：点；构造步骤：三条中线交点，即三顶点的仿射平均；坐标表示：barycentric and absolute barycentric 1:1:1, normalized weights 1/3 each；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T04-O01、T02-O27；主／别名裁决：NEW／Object type: point; construction: intersection of the medians; the affine mean of the
  three vertices; coordinate representation: barycentric and absolute barycentric 1:1:1, normalized weights 1/3 each; parameters
  and branches: none beyond the reference triangle ABC; related objects: T04-O01, T02-O27; principal/alias decision: NEW'
domain: 非退化实 Euclidean 三角形；构造坐标逐项合法／nondegenerate real Euclidean triangle; every constructive coordinate is separately valid
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; equilateral coincidences
  are conditional and do not merge constructions; right triangles are checked for zero coordinates and zero denominators in
  the original formula
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §2.1.2 printed 15 PDF 23 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(2)
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 §9 homothetic construction
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64
dependencies:
- B3-AX-01
- B3-AX-08
dedup_key: (point; median concurrence and equal affine vertex weights; reference ABC; none beyond the reference triangle ABC;
  nondegenerate real Euclidean triangle; every constructive coordinate is separately valid)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O06｜Circumcenter｜B3-R7-C013

```yaml
id: T02-O06
kind: OBJECT
status: ACTIVE
title_zh: 外心
title_en: Circumcenter
aliases:
- O
- circumcentre
- ETC X(3)@2026-12-07
sector: T02
definition: '对象类型：点；构造步骤：三边垂直平分线交点，即外接圆圆心；坐标表示：barycentric a^2 S_A:b^2 S_B:c^2 S_C；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T02-O20、T02-O27；主／别名裁决：NEW／Object
  type: point; construction: intersection of the three perpendicular bisectors; the circumcircle center; coordinate representation:
  barycentric a^2 S_A:b^2 S_B:c^2 S_C; parameters and branches: none beyond the reference triangle ABC; related objects: T02-O20,
  T02-O27; principal/alias decision: NEW'
domain: 非退化实 Euclidean 三角形；构造坐标逐项合法／nondegenerate real Euclidean triangle; every constructive coordinate is separately valid
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母；直角时恰有一个坐标为零但仍为非零三元组／isosceles inputs preserve mirror constraints; equilateral
  coincidences are conditional and do not merge constructions; right triangles are checked for zero coordinates and zero denominators
  in the original formula; in a right triangle exactly one coordinate vanishes without producing the zero triple
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §1.2.1 and §3.4.1 printed 5 and
  33 PDF 13 and 41 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(3)
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-02
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64
dependencies:
- B3-AX-01
- B3-AX-02
dedup_key: (point; perpendicular-bisector concurrence with Conway-weighted barycentrics; reference ABC; none beyond the reference
  triangle ABC; nondegenerate real Euclidean triangle; every constructive coordinate is separately valid)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O07｜Orthocenter｜B3-R7-C014

```yaml
id: T02-O07
kind: OBJECT
status: ACTIVE
title_zh: 垂心
title_en: Orthocenter
aliases:
- H
- orthocentre
- ETC X(4)@2026-12-07
sector: T02
definition: '对象类型：点；构造步骤：三条高线交点；坐标表示：barycentric S_B S_C:S_C S_A:S_A S_B; reciprocal form 1/S_A:1/S_B:1/S_C only when all
  S_A,S_B,S_C are nonzero；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T04-O07、T02-O27；主／别名裁决：NEW／Object type: point; construction: intersection
  of the three altitudes; coordinate representation: barycentric S_B S_C:S_C S_A:S_A S_B; reciprocal form 1/S_A:1/S_B:1/S_C
  only when all S_A,S_B,S_C are nonzero; parameters and branches: none beyond the reference triangle ABC; related objects:
  T04-O07, T02-O27; principal/alias decision: NEW'
domain: 非退化实 Euclidean 三角形；构造坐标逐项合法／nondegenerate real Euclidean triangle; every constructive coordinate is separately valid
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母；直角时垂心为直角顶点；倒数式在该直角处拒绝／isosceles inputs preserve mirror constraints; equilateral
  coincidences are conditional and do not merge constructions; right triangles are checked for zero coordinates and zero denominators
  in the original formula; at a right angle the orthocenter is the right-angle vertex and the reciprocal formula is rejected
  there
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §2.1.3 and §3.4.1 printed 16
  and 33 PDF 24 and 41 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(4)
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-02
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64
dependencies:
- B3-AX-01
- B3-AX-02
dedup_key: (point; altitude concurrence with product-form Conway barycentrics; reference ABC; none beyond the reference triangle
  ABC; nondegenerate real Euclidean triangle; every constructive coordinate is separately valid)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O08｜Nine-point center｜B3-R7-C015

```yaml
id: T02-O08
kind: OBJECT
status: ACTIVE
title_zh: 九点中心
title_en: Nine-point center
aliases:
- N
- nine-point centre
- ETC X(5)@2026-12-07
sector: T02
definition: '对象类型：点；构造步骤：九点圆圆心，即 OH 中点；坐标表示：barycentric S^2+S_B S_C:S^2+S_C S_A:S^2+S_A S_B；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T02-O25、T02-O17；主／别名裁决：NEW／Object
  type: point; construction: center of the nine-point circle; midpoint of OH; coordinate representation: barycentric S^2+S_B
  S_C:S^2+S_C S_A:S^2+S_A S_B; parameters and branches: none beyond the reference triangle ABC; related objects: T02-O25,
  T02-O17; principal/alias decision: NEW'
domain: 非退化实 Euclidean 三角形；构造坐标逐项合法／nondegenerate real Euclidean triangle; every constructive coordinate is separately valid
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; equilateral coincidences
  are conditional and do not merge constructions; right triangles are checked for zero coordinates and zero denominators in
  the original formula
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §2.2.3 and §3.4.1 exercise 1
  printed 18 and 33 PDF 26 and 41 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(5)
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-06
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64
- 圆心半径一般证明见 B3-THM-06／PROVED_HERE center and radius in B3-THM-06
dependencies:
- B3-AX-02
- B3-THM-06
- T02-O06
- T02-O07
dedup_key: (point; midpoint of circumcenter and orthocenter with Conway quadratic barycentrics; reference ABC; none beyond
  the reference triangle ABC; nondegenerate real Euclidean triangle; every constructive coordinate is separately valid)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O09｜Spieker center｜B3-R7-C016

```yaml
id: T02-O09
kind: OBJECT
status: ACTIVE
title_zh: Spieker 中心
title_en: Spieker center
aliases:
- Spieker 点
- Spieker point
- Sp
- ETC X(10)@2026-12-07
sector: T02
definition: '对象类型：点；构造步骤：中点三角形的内心；坐标表示：barycentric b+c:c+a:a+b；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T04-O01；主／别名裁决：NEW／Object type:
  point; construction: incenter of the medial triangle; coordinate representation: barycentric b+c:c+a:a+b; parameters and
  branches: none beyond the reference triangle ABC; related objects: T04-O01; principal/alias decision: NEW'
domain: 非退化实 Euclidean 三角形；构造坐标逐项合法／nondegenerate real Euclidean triangle; every constructive coordinate is separately valid
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; equilateral coincidences
  are conditional and do not merge constructions; right triangles are checked for zero coordinates and zero denominators in
  the original formula
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §1.2.2 exercise 5 and §7.3.3
  printed 9 and 94 PDF 17 and 102 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(10)
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 R4 coordinate ledger
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64
dependencies:
- B3-AX-01
- T04-O01
- T02-O01
dedup_key: (point; medial-triangle incenter with pairwise side-sum barycentrics; reference ABC; none beyond the reference
  triangle ABC; nondegenerate real Euclidean triangle; every constructive coordinate is separately valid)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: ETC 的周边重心说法是另一定理刻画；本卡主构造为中点三角形内心，不以数据库断言替代等价证明／the ETC perimeter-centroid characterization is a further theorem;
  the principal construction here is the medial-triangle incenter, and a database assertion does not replace an equivalence
  proof
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O10｜Gergonne point｜B3-R7-C017

```yaml
id: T02-O10
kind: OBJECT
status: ACTIVE
title_zh: Gergonne 点
title_en: Gergonne point
aliases:
- Ge
- 热尔岗点
- Gergonne
- ETC X(7)@2026-12-07
sector: T02
definition: '对象类型：点；构造步骤：内切圆在 BC,CA,AB 的切点分别与 A,B,C 相连，三线共点；坐标表示：barycentric 1/(sigma-a):1/(sigma-b):1/(sigma-c), sigma=(a+b+c)/2；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T02-O21、T02-O11；主／别名裁决：NEW／Object type: point; construction: join the incircle contacts on BC,CA,AB to A,B,C respectively;
  the three connectors concur; coordinate representation: barycentric 1/(sigma-a):1/(sigma-b):1/(sigma-c), sigma=(a+b+c)/2;
  parameters and branches: none beyond the reference triangle ABC; related objects: T02-O21, T02-O11; principal/alias decision:
  NEW'
domain: 非退化实 Euclidean 三角形；构造坐标逐项合法／nondegenerate real Euclidean triangle; every constructive coordinate is separately valid
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; equilateral coincidences
  are conditional and do not merge constructions; right triangles are checked for zero coordinates and zero denominators in
  the original formula
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §3.2.2 printed 29–30 PDF 37–38
  PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(7)
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-08
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64
- 构造坐标一般证明见 B3-THM-08／PROVED_HERE construction and coordinates in B3-THM-08
dependencies:
- B3-AX-01
- B3-THM-01
- B3-THM-08
- T02-O21
dedup_key: (point; incircle-contact cevian concurrence with reciprocal tangent-length barycentrics; reference ABC; none beyond
  the reference triangle ABC; nondegenerate real Euclidean triangle; every constructive coordinate is separately valid)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O11｜Nagel point｜B3-R7-C018

```yaml
id: T02-O11
kind: OBJECT
status: ACTIVE
title_zh: Nagel 点
title_en: Nagel point
aliases:
- Na
- 纳格尔点
- Nagel
- ETC X(8)@2026-12-07
sector: T02
definition: '对象类型：点；构造步骤：三个对应旁切圆的边线切点分别与对顶点相连，三线共点；坐标表示：barycentric sigma-a:sigma-b:sigma-c；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T02-O10、T02-O22、T02-O23、T02-O24；主／别名裁决：NEW／Object
  type: point; construction: join the corresponding excircle sideline contacts to the opposite vertices; the three connectors
  concur; coordinate representation: barycentric sigma-a:sigma-b:sigma-c; parameters and branches: none beyond the reference
  triangle ABC; related objects: T02-O10, T02-O22, T02-O23, T02-O24; principal/alias decision: NEW'
domain: 非退化实 Euclidean 三角形；构造坐标逐项合法／nondegenerate real Euclidean triangle; every constructive coordinate is separately valid
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; equilateral coincidences
  are conditional and do not merge constructions; right triangles are checked for zero coordinates and zero denominators in
  the original formula
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §3.2.2 printed 30 PDF 38 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(8)
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-09
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64
- 构造坐标一般证明见 B3-THM-09／PROVED_HERE construction and coordinates in B3-THM-09
dependencies:
- B3-AX-01
- B3-THM-01
- B3-THM-09
- T02-O22
- T02-O23
- T02-O24
dedup_key: (point; corresponding-excircle-contact cevian concurrence with tangent-length barycentrics; reference ABC; none
  beyond the reference triangle ABC; nondegenerate real Euclidean triangle; every constructive coordinate is separately valid)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不混同 Yiu §3.5.5 的另一 Nagel 定理；ETC 的反补内心刻画不自动成为本卡主构造／distinct from Yiu’s separate Nagel theorem in §3.5.5; ETC’s
  anticomplementary-incenter characterization is not silently promoted to the principal construction
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O12｜Lemoine point｜B3-R7-C019

```yaml
id: T02-O12
kind: OBJECT
status: ACTIVE
title_zh: Lemoine 点
title_en: Lemoine point
aliases:
- K
- symmedian point
- Grebe point
- 似中线点
- ETC X(6)@2026-12-07
sector: T02
definition: '对象类型：点；构造步骤：三条 symmedian（中线关于对应内角平分线的反射）的交点；坐标表示：barycentric a^2:b^2:c^2; trilinear a:b:c；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T02-O26、T02-O29、T04-O06；主／别名裁决：NEW／Object type: point; construction: intersection of the three symmedians, namely
  medians reflected in the corresponding internal angle bisectors; coordinate representation: barycentric a^2:b^2:c^2; trilinear
  a:b:c; parameters and branches: none beyond the reference triangle ABC; related objects: T02-O26, T02-O29, T04-O06; principal/alias
  decision: NEW'
domain: 非退化实 Euclidean 三角形；构造坐标逐项合法／nondegenerate real Euclidean triangle; every constructive coordinate is separately valid
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; equilateral coincidences
  are conditional and do not merge constructions; right triangles are checked for zero coordinates and zero denominators in
  the original formula
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §5.1.1 and §4.6.2 printed 61–62
  and 59 PDF 69–70 and 67 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(6)
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-10
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64
- 垂足重心刻画一般证明见 B3-THM-10／PROVED_HERE pedal-centroid characterization in B3-THM-10
dependencies:
- B3-AX-01
- B3-THM-10
- T02-O05
- T05-O03
dedup_key: (point; symmedian concurrence with squared-side barycentrics; reference ABC; none beyond the reference triangle
  ABC; nondegenerate real Euclidean triangle; every constructive coordinate is separately valid)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O13｜First Fermat point (outward construction)｜B3-R7-C020

```yaml
id: T02-O13
kind: OBJECT
status: ACTIVE
title_zh: 第一 Fermat 点（外构造）
title_en: First Fermat point (outward construction)
aliases:
- F_+
- positive Fermat point
- first isogonic center
- Torricelli point
- X(13)@2026-12-07
sector: T02
definition: '对象类型：点；构造步骤：在三边外侧作等边三角形，取三个外加顶点 X,Y,Z，连接 AX,BY,CZ 取共点；坐标表示：barycentric 1/(sqrt(3)S_A+S_pos):1/(sqrt(3)S_B+S_pos):1/(sqrt(3)S_C+S_pos),
  S_pos=2*area>0; raw denominators checked before cancellation；参数与分支：外侧等边分支；面积正平方根取非负实根；相关对象：T02-O14、T04-O10；主／别名裁决：NEW／Object
  type: point; construction: erect equilateral triangles externally on the sides, take their outer apices X,Y,Z, and intersect
  the connectors AX,BY,CZ; coordinate representation: barycentric 1/(sqrt(3)S_A+S_pos):1/(sqrt(3)S_B+S_pos):1/(sqrt(3)S_C+S_pos),
  S_pos=2*area>0; raw denominators checked before cancellation; parameters and branches: outward equilateral branch; the area
  radical uses the nonnegative real root; related objects: T02-O14, T04-O10; principal/alias decision: NEW'
domain: 非退化三角形且三条顶点连线有定义；所示倒数坐标另要求三个原分母非零、坐标和非零／nondegenerate triangle with all three apex connectors defined; the displayed
  reciprocal coordinates additionally require three nonzero original denominators and nonzero coordinate sum
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母；任一角 120° 使对应原分母为零，原倒数式拒绝；不得以约分式反推延拓／isosceles inputs preserve mirror constraints;
  equilateral coincidences are conditional and do not merge constructions; right triangles are checked for zero coordinates
  and zero denominators in the original formula; a 120-degree angle makes the corresponding original denominator zero, so
  the reciprocal expression is rejected; cancellation does not prove an extension
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §3.5.1–§3.5.2 printed 35–36 PDF
  43–44 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(13)
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-17 Kiepert specialization
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-63, B3-DM-64, B3-DM-65／SYMBOLIC_CERTIFICATE B3-DM-63, B3-DM-64, B3-DM-65
- 本地有限精确复算 B3-DM-63, B3-DM-64, B3-DM-65／FINITE_COMPUTED local B3-DM-63, B3-DM-64, B3-DM-65
dependencies:
- B3-AX-02
- B3-AX-09
- T04-O10
dedup_key: (point; outward equilateral-apice perspector with positive-area radical branch; reference ABC; outward equilateral
  branch; the area radical uses the nonnegative real root; nondegenerate triangle with all three apex connectors defined;
  the displayed reciprocal coordinates additionally require three nonzero original denominators and nonzero coordinate sum)
verification:
- B3-DM-63
- B3-DM-64
- B3-DM-65
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O14｜Second Fermat point (inward construction)｜B3-R7-C021

```yaml
id: T02-O14
kind: OBJECT
status: ACTIVE
title_zh: 第二 Fermat 点（内构造）
title_en: Second Fermat point (inward construction)
aliases:
- F_-
- negative Fermat point
- second isogonic center
- X(14)@2026-12-07
sector: T02
definition: '对象类型：点；构造步骤：在三边内侧作等边三角形，取三个内加顶点并连接对顶点，取共点；坐标表示：barycentric 1/(sqrt(3)S_A-S_pos):1/(sqrt(3)S_B-S_pos):1/(sqrt(3)S_C-S_pos);
  raw denominators checked before cancellation；参数与分支：内侧等边分支；不采用未经证明的等边极限；相关对象：T02-O13、T04-O10；主／别名裁决：NEW／Object type: point;
  construction: erect equilateral triangles internally on the sides, take their inner apices, join them to the opposite vertices,
  and take the concurrence; coordinate representation: barycentric 1/(sqrt(3)S_A-S_pos):1/(sqrt(3)S_B-S_pos):1/(sqrt(3)S_C-S_pos);
  raw denominators checked before cancellation; parameters and branches: inward equilateral branch; no unproved equilateral
  limit is adopted; related objects: T02-O13, T04-O10; principal/alias decision: NEW'
domain: 非退化且非等边三角形，三条内构造顶点连线有定义；倒数坐标另要求三个原分母非零、坐标和非零／nondegenerate non-equilateral triangle with all inner-apex connectors
  defined; reciprocal coordinates additionally require three nonzero original denominators and nonzero coordinate sum
degeneracy: '等腰保持镜像约束；等边时内加顶点分别为 A,B,C，AA,BB,CC 无定义且原倒数坐标分母为零，本卡拒绝而不登记为合法共同中心；直角按原式检查零坐标与零分母；任一角 60° 使对应原分母为零／isosceles inputs preserve mirror constraints; in an equilateral triangle the inward apices are respectively A,B,C, so AA,BB,CC are undefined and the raw reciprocal denominators vanish; this card rejects the input rather than registering a legal common center; right triangles are checked for zero coordinates and zero denominators in the original formula; any 60-degree angle makes the corresponding raw denominator zero'
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §3.5.1 exercise 1 printed 36
  PDF 44 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(14)
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-17 Kiepert specialization
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-63, B3-DM-64, B3-DM-65／SYMBOLIC_CERTIFICATE B3-DM-63, B3-DM-64, B3-DM-65
- 本地有限精确复算 B3-DM-63, B3-DM-64, B3-DM-65／FINITE_COMPUTED local B3-DM-63, B3-DM-64, B3-DM-65
dependencies:
- B3-AX-02
- B3-AX-09
- T04-O10
dedup_key: (point; inward equilateral-apice perspector with negative orientation branch; reference ABC; inward equilateral
  branch; no unproved equilateral limit is adopted; nondegenerate non-equilateral triangle with all inner-apex connectors
  defined; reciprocal coordinates additionally require three nonzero original denominators and nonzero coordinate sum)
verification:
- B3-DM-63
- B3-DM-64
- B3-DM-65
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O15｜First Napoleon point (outward construction)｜B3-R7-C022

```yaml
id: T02-O15
kind: OBJECT
status: ACTIVE
title_zh: 第一 Napoleon 点（外构造）
title_en: First Napoleon point (outward construction)
aliases:
- N_+
- positive Napoleon point
- X(17)@2026-12-07
sector: T02
definition: '对象类型：点；构造步骤：取外侧三个等边三角形的中心 X,Y,Z，连接 AX,BY,CZ 取共点；坐标表示：barycentric 1/(S_A+sqrt(3)S_pos):1/(S_B+sqrt(3)S_pos):1/(S_C+sqrt(3)S_pos)；参数与分支：外侧等边中心分支；相关对象：T02-O16、T04-O10；主／别名裁决：NEW／Object
  type: point; construction: take the centers X,Y,Z of the three externally erected equilateral triangles and intersect AX,BY,CZ;
  coordinate representation: barycentric 1/(S_A+sqrt(3)S_pos):1/(S_B+sqrt(3)S_pos):1/(S_C+sqrt(3)S_pos); parameters and branches:
  outward equilateral-center branch; related objects: T02-O16, T04-O10; principal/alias decision: NEW'
domain: 非退化三角形且三条中心连线有定义；倒数坐标另要求三个原分母非零、坐标和非零／nondegenerate triangle with all center connectors defined; reciprocal coordinates
  additionally require three nonzero original denominators and nonzero coordinate sum
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母；任一角 150° 使对应原分母为零；等边重合于 G 但不合并其他中心构造／isosceles inputs preserve mirror
  constraints; equilateral coincidences are conditional and do not merge constructions; right triangles are checked for zero
  coordinates and zero denominators in the original formula; any 150-degree angle makes an original denominator zero; the
  equilateral value coincides with G without merging center constructions
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §3.5.4 printed 37 PDF 45 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(17)
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-17 Kiepert specialization
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-63, B3-DM-64, B3-DM-65／SYMBOLIC_CERTIFICATE B3-DM-63, B3-DM-64, B3-DM-65
- 本地有限精确复算 B3-DM-63, B3-DM-64, B3-DM-65／FINITE_COMPUTED local B3-DM-63, B3-DM-64, B3-DM-65
dependencies:
- B3-AX-02
- B3-AX-09
- T04-O10
dedup_key: (point; outward equilateral-center perspector with positive branch; reference ABC; outward equilateral-center branch;
  nondegenerate triangle with all center connectors defined; reciprocal coordinates additionally require three nonzero original
  denominators and nonzero coordinate sum)
verification:
- B3-DM-63
- B3-DM-64
- B3-DM-65
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O16｜Second Napoleon point (inward construction)｜B3-R7-C023

```yaml
id: T02-O16
kind: OBJECT
status: ACTIVE
title_zh: 第二 Napoleon 点（内构造）
title_en: Second Napoleon point (inward construction)
aliases:
- N_-
- negative Napoleon point
- X(18)@2026-12-07
sector: T02
definition: '对象类型：点；构造步骤：取内侧三个等边三角形的中心，连接对顶点取共点；坐标表示：barycentric 1/(S_A-sqrt(3)S_pos):1/(S_B-sqrt(3)S_pos):1/(S_C-sqrt(3)S_pos)；参数与分支：内侧等边中心分支；相关对象：T02-O15、T04-O10；主／别名裁决：NEW／Object
  type: point; construction: take the centers of the three internally erected equilateral triangles and intersect the connectors
  to opposite vertices; coordinate representation: barycentric 1/(S_A-sqrt(3)S_pos):1/(S_B-sqrt(3)S_pos):1/(S_C-sqrt(3)S_pos);
  parameters and branches: inward equilateral-center branch; related objects: T02-O15, T04-O10; principal/alias decision:
  NEW'
domain: 非退化三角形且三条中心连线有定义；倒数坐标另要求三个原分母非零、坐标和非零／nondegenerate triangle with all center connectors defined; reciprocal coordinates
  additionally require three nonzero original denominators and nonzero coordinate sum
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母；任一角 30° 使对应原分母为零；等边时三个内构造中心均为 G，连线仍为中线／isosceles inputs preserve mirror
  constraints; equilateral coincidences are conditional and do not merge constructions; right triangles are checked for zero
  coordinates and zero denominators in the original formula; any 30-degree angle makes an original denominator zero; in an
  equilateral reference all three inner construction centers equal G while the connectors remain medians
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §3.5.4 printed 37 PDF 45 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(18)
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-17 Kiepert specialization
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-63, B3-DM-64, B3-DM-65／SYMBOLIC_CERTIFICATE B3-DM-63, B3-DM-64, B3-DM-65
- 本地有限精确复算 B3-DM-63, B3-DM-64, B3-DM-65／FINITE_COMPUTED local B3-DM-63, B3-DM-64, B3-DM-65
dependencies:
- B3-AX-02
- B3-AX-09
- T04-O10
dedup_key: (point; inward equilateral-center perspector with negative branch; reference ABC; inward equilateral-center branch;
  nondegenerate triangle with all center connectors defined; reciprocal coordinates additionally require three nonzero original
  denominators and nonzero coordinate sum)
verification:
- B3-DM-63
- B3-DM-64
- B3-DM-65
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O17｜Feuerbach point｜B3-R7-C024

```yaml
id: T02-O17
kind: OBJECT
status: ACTIVE
title_zh: Feuerbach 点
title_en: Feuerbach point
aliases:
- F
- 费尔巴哈点
- X(11)@2026-12-07
sector: T02
definition: '对象类型：点；构造步骤：非等边三角形中九点圆与内切圆的唯一内切接触点；坐标表示：barycentric (sigma-a)(b-c)^2:(sigma-b)(c-a)^2:(sigma-c)(a-b)^2；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T02-O21、T02-O25；主／别名裁决：NEW／Object type: point; construction: unique internal-tangency contact of the nine-point
  circle and incircle in a non-equilateral triangle; coordinate representation: barycentric (sigma-a)(b-c)^2:(sigma-b)(c-a)^2:(sigma-c)(a-b)^2;
  parameters and branches: none beyond the reference triangle ABC; related objects: T02-O21, T02-O25; principal/alias decision:
  NEW'
domain: 非退化且非等边三角形；等边情形不指定唯一 Feuerbach 点／nondegenerate non-equilateral triangle; no unique Feuerbach point is designated in
  the equilateral case
degeneracy: '等腰保持镜像约束；等边时内切圆与九点圆重合且本卡坐标为 0:0:0，不指定唯一接触点；直角按原式检查零坐标与零分母；非等边等腰可有唯一接触点／isosceles inputs preserve mirror constraints; in an equilateral triangle the incircle and nine-point circle coincide and this card gives 0:0:0, so no unique contact point is designated; right triangles are checked for zero coordinates and zero denominators in the original formula; a non-equilateral isosceles triangle can have a unique contact point'
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §6.2–§6.3 and §6.4 exercise 3
  printed 77–79 and 90 PDF 85–87 and 98 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(11)
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-11
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-63, B3-DM-64, B3-DM-66／SYMBOLIC_CERTIFICATE B3-DM-63, B3-DM-64, B3-DM-66
- 本地有限精确复算 B3-DM-63, B3-DM-64, B3-DM-66／FINITE_COMPUTED local B3-DM-63, B3-DM-64, B3-DM-66
- 存在唯一性与坐标一般证明见 B3-THM-11／PROVED_HERE existence, uniqueness and coordinates in B3-THM-11
dependencies:
- B3-THM-11
- T02-O21
- T02-O25
dedup_key: (point; unique internal nine-point-circle/incircle contact with squared side-difference barycentrics; reference
  ABC; none beyond the reference triangle ABC; nondegenerate non-equilateral triangle; no unique Feuerbach point is designated
  in the equilateral case)
verification:
- B3-DM-63
- B3-DM-64
- B3-DM-66
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O18｜Forward Brocard point｜B3-R7-C025

```yaml
id: T02-O18
kind: OBJECT
status: ACTIVE
title_zh: 正向 Brocard 点
title_en: Forward Brocard point
aliases:
- Omega_+
- Ω_+
- first Brocard point
sector: T02
definition: '对象类型：点；构造步骤：三个定向切弦圆的公共点，角关系为 ∠ABΩ=∠BCΩ=∠CAΩ；坐标表示：barycentric 1/c^2:1/a^2:1/b^2；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T02-O19、T02-O26；主／别名裁决：NEW／Object
  type: point; construction: common point of the three oriented tangent-chord circles, with angle relation ∠ABΩ=∠BCΩ=∠CAΩ;
  coordinate representation: barycentric 1/c^2:1/a^2:1/b^2; parameters and branches: none beyond the reference triangle ABC;
  related objects: T02-O19, T02-O26; principal/alias decision: NEW'
domain: 非退化实 Euclidean 三角形；构造坐标逐项合法／nondegenerate real Euclidean triangle; every constructive coordinate is separately valid
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; equilateral coincidences
  are conditional and do not merge constructions; right triangles are checked for zero coordinates and zero denominators in
  the original formula
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §6.4 printed 83–84 PDF 91–92
  PASSAGES
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-15
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-65／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-65
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-65／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-65
- 构造坐标一般证明见 B3-THM-15／PROVED_HERE construction and coordinates in B3-THM-15
dependencies:
- B3-AX-02
- B3-THM-15
- T02-O20
dedup_key: (point; forward oriented tangent-chord circle concurrence; reference ABC; none beyond the reference triangle ABC;
  nondegenerate real Euclidean triangle; every constructive coordinate is separately valid)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-65
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O19｜Reverse Brocard point｜B3-R7-C026

```yaml
id: T02-O19
kind: OBJECT
status: ACTIVE
title_zh: 反向 Brocard 点
title_en: Reverse Brocard point
aliases:
- Omega_-
- Ω_-
- second Brocard point
sector: T02
definition: '对象类型：点；构造步骤：正向 Brocard 点的等角共轭；反向角关系为 ∠BAΩ=∠CBΩ=∠ACΩ；坐标表示：barycentric 1/b^2:1/c^2:1/a^2；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T02-O18、T02-O26；主／别名裁决：NEW／Object
  type: point; construction: isogonal conjugate of the forward Brocard point, with reverse angle relation ∠BAΩ=∠CBΩ=∠ACΩ;
  coordinate representation: barycentric 1/b^2:1/c^2:1/a^2; parameters and branches: none beyond the reference triangle ABC;
  related objects: T02-O18, T02-O26; principal/alias decision: NEW'
domain: 非退化实 Euclidean 三角形；构造坐标逐项合法／nondegenerate real Euclidean triangle; every constructive coordinate is separately valid
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母；等边时正反向两点条件重合于 G，定向构造仍分卡／isosceles inputs preserve mirror constraints;
  equilateral coincidences are conditional and do not merge constructions; right triangles are checked for zero coordinates
  and zero denominators in the original formula; the forward and reverse points coincide conditionally at G in an equilateral
  triangle while their oriented constructions remain separate cards
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §6.4 printed 83–84 PDF 91–92
  PASSAGES
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-15
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-65／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-65
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-65／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-65
- 构造坐标一般证明见 B3-THM-15／PROVED_HERE construction and coordinates in B3-THM-15
dependencies:
- B3-AX-02
- B3-THM-13
- B3-THM-15
- T02-O18
- T05-O01
dedup_key: (point; reverse oriented Brocard construction by isogonal conjugacy; reference ABC; none beyond the reference triangle
  ABC; nondegenerate real Euclidean triangle; every constructive coordinate is separately valid)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-65
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O20｜Circumcircle｜B3-R7-C027

```yaml
id: T02-O20
kind: OBJECT
status: ACTIVE
title_zh: 外接圆
title_en: Circumcircle
aliases:
- circumscribed circle
- Gamma
sector: T02
definition: '对象类型：圆；构造步骤：经过 A,B,C 的唯一圆；坐标表示：center O; R=abc/(4 Delta); barycentric equation a^2 yz+b^2 zx+c^2 xy=0；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T02-O06、T02-O28、T06-O04；主／别名裁决：NEW／Object type: circle; construction: unique circle through A,B,C; coordinate representation:
  center O; R=abc/(4 Delta); barycentric equation a^2 yz+b^2 zx+c^2 xy=0; parameters and branches: none beyond the reference
  triangle ABC; related objects: T02-O06, T02-O28, T06-O04; principal/alias decision: NEW'
domain: 非退化实 Euclidean 三角形；半径为正／nondegenerate real Euclidean triangle; positive radius
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; equilateral coincidences
  are conditional and do not merge constructions; right triangles are checked for zero coordinates and zero denominators in
  the original formula
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §1.2.1 printed 5 PDF 13 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(3) circumcircle paragraph
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-07
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66
dependencies:
- B3-AX-01
- T02-O06
dedup_key: (circle; unique circle through the three reference vertices; reference ABC; none beyond the reference triangle
  ABC; nondegenerate real Euclidean triangle; positive radius)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-66
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O21｜Incircle｜B3-R7-C028

```yaml
id: T02-O21
kind: OBJECT
status: ACTIVE
title_zh: 内切圆
title_en: Incircle
aliases:
- inscribed circle
- I-circle
sector: T02
definition: '对象类型：圆；构造步骤：与三条边段均相切的圆，圆心为 I；坐标表示：center I=a:b:c; r=2 Delta/(a+b+c)；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T02-O01、T02-O10、T02-O17；主／别名裁决：NEW／Object
  type: circle; construction: circle tangent to all three side segments, with center I; coordinate representation: center
  I=a:b:c; r=2 Delta/(a+b+c); parameters and branches: none beyond the reference triangle ABC; related objects: T02-O01, T02-O10,
  T02-O17; principal/alias decision: NEW'
domain: 非退化实 Euclidean 三角形；半径为正／nondegenerate real Euclidean triangle; positive radius
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; equilateral coincidences
  are conditional and do not merge constructions; right triangles are checked for zero coordinates and zero denominators in
  the original formula
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §1.2.2 printed 5 PDF 13 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(1)
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-08 and B3-THM-11
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66
dependencies:
- B3-AX-01
- T02-O01
dedup_key: (circle; internally tangent circle centered at the incenter with inradius branch; reference ABC; none beyond the
  reference triangle ABC; nondegenerate real Euclidean triangle; positive radius)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-66
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O22｜A-excircle｜B3-R7-C029

```yaml
id: T02-O22
kind: OBJECT
status: ACTIVE
title_zh: A 旁切圆
title_en: A-excircle
aliases:
- A-excircle
- I_a
sector: T02
definition: '对象类型：圆；构造步骤：A 旁心为圆心，与对应边及另两边延长线相切的旁切圆；坐标表示：center I_a; radius r_a=2 Delta/(-a+b+c)；参数与分支：固定 A 顶点与对应旁切分支；相关对象：T02-O02、T02-O11、T02-O25；主／别名裁决：NEW／Object
  type: circle; construction: excircle centered at the A-excenter and tangent to the corresponding side and the extensions
  of the other two sides; coordinate representation: center I_a; radius r_a=2 Delta/(-a+b+c); parameters and branches: fixed
  A vertex and corresponding excircle branch; related objects: T02-O02, T02-O11, T02-O25; principal/alias decision: NEW'
domain: 非退化实 Euclidean 三角形；半径为正／nondegenerate real Euclidean triangle; positive radius
degeneracy: '等腰保持镜像约束；等边时三个旁切圆心彼此及与共同中心均不重合，三个圆也不合并；只登记条件对称；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; in an equilateral triangle the three excircle centers are distinct from one another and from the common center, and the three circles are not merged; only conditional symmetry is recorded; right triangles are checked for zero coordinates and zero denominators in the original formula'
sources:
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(1) excenter and exradius
  paragraphs
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §4.6.1 printed 58 PDF 66 PASSAGES
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66
dependencies:
- B3-AX-01
- T02-O02
dedup_key: (circle; A-excenter circle with signed exradius denominator branch; reference ABC; fixed A vertex and corresponding
  excircle branch; nondegenerate real Euclidean triangle; positive radius)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-66
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O23｜B-excircle｜B3-R7-C030

```yaml
id: T02-O23
kind: OBJECT
status: ACTIVE
title_zh: B 旁切圆
title_en: B-excircle
aliases:
- B-excircle
- I_b
sector: T02
definition: '对象类型：圆；构造步骤：B 旁心为圆心，与对应边及另两边延长线相切的旁切圆；坐标表示：center I_b; radius r_b=2 Delta/(a-b+c)；参数与分支：固定 B 顶点与对应旁切分支；相关对象：T02-O03、T02-O11、T02-O25；主／别名裁决：NEW／Object
  type: circle; construction: excircle centered at the B-excenter and tangent to the corresponding side and the extensions
  of the other two sides; coordinate representation: center I_b; radius r_b=2 Delta/(a-b+c); parameters and branches: fixed
  B vertex and corresponding excircle branch; related objects: T02-O03, T02-O11, T02-O25; principal/alias decision: NEW'
domain: 非退化实 Euclidean 三角形；半径为正／nondegenerate real Euclidean triangle; positive radius
degeneracy: '等腰保持镜像约束；等边时三个旁切圆心彼此及与共同中心均不重合，三个圆也不合并；只登记条件对称；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; in an equilateral triangle the three excircle centers are distinct from one another and from the common center, and the three circles are not merged; only conditional symmetry is recorded; right triangles are checked for zero coordinates and zero denominators in the original formula'
sources:
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(1) excenter and exradius
  paragraphs
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §4.6.1 printed 58 PDF 66 PASSAGES
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66
dependencies:
- B3-AX-01
- T02-O03
dedup_key: (circle; B-excenter circle with signed exradius denominator branch; reference ABC; fixed B vertex and corresponding
  excircle branch; nondegenerate real Euclidean triangle; positive radius)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-66
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O24｜C-excircle｜B3-R7-C031

```yaml
id: T02-O24
kind: OBJECT
status: ACTIVE
title_zh: C 旁切圆
title_en: C-excircle
aliases:
- C-excircle
- I_c
sector: T02
definition: '对象类型：圆；构造步骤：C 旁心为圆心，与对应边及另两边延长线相切的旁切圆；坐标表示：center I_c; radius r_c=2 Delta/(a+b-c)；参数与分支：固定 C 顶点与对应旁切分支；相关对象：T02-O04、T02-O11、T02-O25；主／别名裁决：NEW／Object
  type: circle; construction: excircle centered at the C-excenter and tangent to the corresponding side and the extensions
  of the other two sides; coordinate representation: center I_c; radius r_c=2 Delta/(a+b-c); parameters and branches: fixed
  C vertex and corresponding excircle branch; related objects: T02-O04, T02-O11, T02-O25; principal/alias decision: NEW'
domain: 非退化实 Euclidean 三角形；半径为正／nondegenerate real Euclidean triangle; positive radius
degeneracy: '等腰保持镜像约束；等边时三个旁切圆心彼此及与共同中心均不重合，三个圆也不合并；只登记条件对称；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; in an equilateral triangle the three excircle centers are distinct from one another and from the common center, and the three circles are not merged; only conditional symmetry is recorded; right triangles are checked for zero coordinates and zero denominators in the original formula'
sources:
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(1) excenter and exradius
  paragraphs
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §4.6.1 printed 58 PDF 66 PASSAGES
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66
dependencies:
- B3-AX-01
- T02-O04
dedup_key: (circle; C-excenter circle with signed exradius denominator branch; reference ABC; fixed C vertex and corresponding
  excircle branch; nondegenerate real Euclidean triangle; positive radius)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-66
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O25｜Nine-point circle｜B3-R7-C032

```yaml
id: T02-O25
kind: OBJECT
status: ACTIVE
title_zh: 九点圆
title_en: Nine-point circle
aliases:
- Feuerbach circle
- N-circle
sector: T02
definition: '对象类型：圆；构造步骤：经过三边中点的圆；B3-THM-06 证明其也经过三高足与三个顶垂中点；坐标表示：center N=(O+H)/2; radius R/2；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T02-O08、T02-O17、T04-O01、T04-O07；主／别名裁决：NEW／Object
  type: circle; construction: circle through the three side midpoints; B3-THM-06 proves that it also passes through the altitude
  feet and vertex–orthocenter midpoints; coordinate representation: center N=(O+H)/2; radius R/2; parameters and branches:
  none beyond the reference triangle ABC; related objects: T02-O08, T02-O17, T04-O01, T04-O07; principal/alias decision: NEW'
domain: 非退化实 Euclidean 三角形；半径为正／nondegenerate real Euclidean triangle; positive radius
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母／isosceles inputs preserve mirror constraints; equilateral coincidences
  are conditional and do not merge constructions; right triangles are checked for zero coordinates and zero denominators in
  the original formula
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §2.2.1–§2.2.3 printed 17–18 PDF
  25–26 PASSAGES
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only X(5)
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-06
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66
- 九点共圆一般证明见 B3-THM-06／PROVED_HERE nine-point concyclicity in B3-THM-06
dependencies:
- B3-AX-02
- B3-THM-06
- T02-O08
- T04-O01
dedup_key: (circle; side-midpoint circumcircle with midpoint OH center and half circumradius; reference ABC; none beyond the
  reference triangle ABC; nondegenerate real Euclidean triangle; positive radius)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-66
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O26｜Brocard circle｜B3-R7-C033

```yaml
id: T02-O26
kind: OBJECT
status: ACTIVE
title_zh: Brocard 圆
title_en: Brocard circle
aliases:
- OK-diameter circle
sector: T02
definition: '对象类型：圆；构造步骤：以 O,K 为直径端点的圆；Yiu 的三点圆构造由 B3-THM-16 与本定义等价；坐标表示：(X-O)·(X-K)=0; projective form Gamma(X)-a^2b^2c^2/(a^2+b^2+c^2)*(x+y+z)*(x/a^2+y/b^2+z/c^2)=0；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T02-O29、T02-O18、T02-O19；主／别名裁决：NEW／Object type: circle; construction: circle with O and K as diameter endpoints;
  Yiu’s three-point circle construction is proved equivalent in B3-THM-16; coordinate representation: (X-O)·(X-K)=0; projective
  form Gamma(X)-a^2b^2c^2/(a^2+b^2+c^2)*(x+y+z)*(x/a^2+y/b^2+z/c^2)=0; parameters and branches: none beyond the reference
  triangle ABC; related objects: T02-O29, T02-O18, T02-O19; principal/alias decision: NEW'
domain: 非退化且非等边三角形，O≠K，半径 |OK|/2>0；等边只保留退化点圆记录／nondegenerate non-equilateral triangle with O and K distinct and positive radius
  |OK|/2; only a degenerate point-circle record remains in the equilateral case
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母；等边时 O=K=G，圆退化为点圆，不能称通常圆／isosceles inputs preserve mirror constraints;
  equilateral coincidences are conditional and do not merge constructions; right triangles are checked for zero coordinates
  and zero denominators in the original formula; in an equilateral triangle O=K=G and the circle degenerates to a point circle,
  not an ordinary circle
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §6.4 exercise 2 printed 84 PDF
  92 PASSAGES
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-16
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66／SYMBOLIC_CERTIFICATE B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66
- 本地有限精确复算 B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66／FINITE_COMPUTED local B3-DM-62, B3-DM-63, B3-DM-64, B3-DM-66
- 直径方程与构造等价一般证明见 B3-THM-16／PROVED_HERE diameter equation and construction equivalence in B3-THM-16
dependencies:
- B3-AX-02
- B3-THM-16
- T02-O06
- T02-O12
- T02-O18
- T02-O19
dedup_key: (circle; OK-diameter circle with proved three-point construction equivalence; reference ABC; none beyond the reference
  triangle ABC; nondegenerate non-equilateral triangle with O and K distinct and positive radius |OK|/2; only a degenerate
  point-circle record remains in the equilateral case)
verification:
- B3-DM-62
- B3-DM-63
- B3-DM-64
- B3-DM-66
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O27｜Euler line｜B3-R7-C034

```yaml
id: T02-O27
kind: OBJECT
status: ACTIVE
title_zh: Euler 线
title_en: Euler line
aliases:
- 欧拉线
- OH-line
sector: T02
definition: '对象类型：直线；构造步骤：非等边时经过 O,G,H 的唯一直线；坐标表示：line OH; G divides OH with OG:GH=1:2；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T02-O05、T02-O06、T02-O07；主／别名裁决：NEW／Object
  type: line; construction: unique line through O,G,H in a non-equilateral triangle; coordinate representation: line OH; G
  divides OH with OG:GH=1:2; parameters and branches: none beyond the reference triangle ABC; related objects: T02-O05, T02-O06,
  T02-O07; principal/alias decision: NEW'
domain: 非退化且非等边三角形；O=G=H 时不指定唯一 Euler 线／nondegenerate non-equilateral triangle; no unique Euler line is designated when O=G=H
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母；等边时三心重合，任意选线都不是本卡允许操作／isosceles inputs preserve mirror constraints; equilateral
  coincidences are conditional and do not merge constructions; right triangles are checked for zero coordinates and zero denominators
  in the original formula; the three centers coincide in an equilateral triangle, and arbitrarily selecting a line is not
  permitted
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §2.1.1–§2.1.3 printed 15–16 PDF
  23–24 PASSAGES
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-05
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-63, B3-DM-64, B3-DM-66／SYMBOLIC_CERTIFICATE B3-DM-63, B3-DM-64, B3-DM-66
- 本地有限精确复算 B3-DM-63, B3-DM-64, B3-DM-66／FINITE_COMPUTED local B3-DM-63, B3-DM-64, B3-DM-66
- 共线与分比一般证明见 B3-THM-05／PROVED_HERE collinearity and ratio in B3-THM-05
dependencies:
- B3-AX-01
- B3-THM-05
- T02-O05
- T02-O06
- T02-O07
dedup_key: (line; unique circumcenter–orthocenter line with centroid ratio; reference ABC; none beyond the reference triangle
  ABC; nondegenerate non-equilateral triangle; no unique Euler line is designated when O=G=H)
verification:
- B3-DM-63
- B3-DM-64
- B3-DM-66
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O28｜Simson line｜B3-R7-C035

```yaml
id: T02-O28
kind: OBJECT
status: ACTIVE
title_zh: Simson 线
title_en: Simson line
aliases:
- Simson–Wallace line
- s(P)
sector: T02
definition: '对象类型：直线；构造步骤：对外接圆上点 P 作三边线垂足，经过三个共线垂足的直线；坐标表示：s(P)=line through A[P],B[P],C[P], with pedal coordinates from T04-O02；参数与分支：参数
  P 位于外接圆；P 为顶点时仍按实际垂足判定；相关对象：T02-O20、T04-O02；主／别名裁决：NEW／Object type: line; construction: for P on the circumcircle, the line
  through its three collinear pedals on the sidelines; coordinate representation: s(P)=line through A[P],B[P],C[P], with pedal
  coordinates from T04-O02; parameters and branches: parameter P lies on the circumcircle; a vertex input is still decided
  by its actual pedals; related objects: T02-O20, T04-O02; principal/alias decision: NEW'
domain: 非退化参照三角形及外接圆上的有限点 P；三垂足确定唯一直线／nondegenerate reference and a finite point P on its circumcircle, with the pedals determining
  one line
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母；P 为顶点或直角参照不预先拒绝，须检查垂足是否仍确定唯一直线／isosceles inputs preserve mirror constraints;
  equilateral coincidences are conditional and do not merge constructions; right triangles are checked for zero coordinates
  and zero denominators in the original formula; a vertex P or right reference is not rejected in advance; the pedals must
  still determine a unique line
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §2.3.1 and §5.3 printed 20 and
  65 PDF 28 and 73 PASSAGES
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-07
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-63, B3-DM-64, B3-DM-66／SYMBOLIC_CERTIFICATE B3-DM-63, B3-DM-64, B3-DM-66
- 本地有限精确复算 B3-DM-63, B3-DM-64, B3-DM-66／FINITE_COMPUTED local B3-DM-63, B3-DM-64, B3-DM-66
- 垂足共线判据一般证明见 B3-THM-07／PROVED_HERE pedal-collinearity criterion in B3-THM-07
dependencies:
- B3-AX-02
- B3-THM-07
- T02-O20
- T04-O02
dedup_key: (line; circumcircle-point pedal-collinearity line; reference ABC; parameter P lies on the circumcircle; a vertex
  input is still decided by its actual pedals; nondegenerate reference and a finite point P on its circumcircle, with the
  pedals determining one line)
verification:
- B3-DM-63
- B3-DM-64
- B3-DM-66
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T02-O29｜Brocard axis｜B3-R7-C036

```yaml
id: T02-O29
kind: OBJECT
status: ACTIVE
title_zh: Brocard 轴
title_en: Brocard axis
aliases:
- OK-axis
sector: T02
definition: '对象类型：直线；构造步骤：非等边时直线 OK；坐标表示：(b^2-c^2)x/a^2+(c^2-a^2)y/b^2+(a^2-b^2)z/c^2=0；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T02-O26、T06-O03；主／别名裁决：NEW／Object
  type: line; construction: line OK in a non-equilateral triangle; coordinate representation: (b^2-c^2)x/a^2+(c^2-a^2)y/b^2+(a^2-b^2)z/c^2=0;
  parameters and branches: none beyond the reference triangle ABC; related objects: T02-O26, T06-O03; principal/alias decision:
  NEW'
domain: 非退化且非等边三角形，O≠K／nondegenerate non-equilateral triangle with O and K distinct
degeneracy: 等腰保持镜像约束；等边只登记条件重合，不合并构造；直角按原式检查零坐标与零分母；等边时三系数全零且 O=K，轴不唯一／isosceles inputs preserve mirror constraints; equilateral
  coincidences are conditional and do not merge constructions; right triangles are checked for zero coordinates and zero denominators
  in the original formula; all three coefficients vanish and O=K in an equilateral triangle, so the axis is not unique
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §11.3.4 definition sentence printed
  134 PDF 142 PASSAGES
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-16
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-63, B3-DM-64, B3-DM-66／SYMBOLIC_CERTIFICATE B3-DM-63, B3-DM-64, B3-DM-66
- 本地有限精确复算 B3-DM-63, B3-DM-64, B3-DM-66／FINITE_COMPUTED local B3-DM-63, B3-DM-64, B3-DM-66
- 方程与等边失效一般证明见 B3-THM-16／PROVED_HERE equation and equilateral failure in B3-THM-16
dependencies:
- B3-AX-02
- B3-THM-16
- T02-O06
- T02-O12
dedup_key: (line; circumcenter–symmedian-point line with squared-side linear form; reference ABC; none beyond the reference
  triangle ABC; nondegenerate non-equilateral triangle with O and K distinct)
verification:
- B3-DM-63
- B3-DM-64
- B3-DM-66
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

### T03 Coordinates and center functions

#### T03-O01｜Homogeneous barycentric coordinates｜B3-R7-C037

```yaml
id: T03-O01
kind: OBJECT
status: ACTIVE
title_zh: 齐次重心坐标
title_en: Homogeneous barycentric coordinates
aliases:
- homogeneous barycentrics
- 面积坐标（齐次形式）
sector: T03
definition: '对象类型：坐标表示接口；构造步骤：对非零三元组按非零公共缩放取等价类，并以有向面积比解释有限点；坐标表示：P=x:y:z，(x:y:z)∼(λx:λy:λz)，λ≠0；有限点满足 x:y:z=[PBC]:[PCA]:[PAB]；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T03-O02、T03-O03、T03-O09；主／别名裁决：NEW／Object type: coordinate-representation interface; construction: take equivalence
  classes of nonzero triples under nonzero scaling, with signed-area ratios interpreting finite points; coordinate representation:
  P=x:y:z, (x:y:z)∼(λx:λy:λz), λ≠0; for finite points x:y:z=[PBC]:[PCA]:[PAB]; parameters and branches: none beyond the reference
  triangle ABC; related objects: T03-O02, T03-O03, T03-O09; principal/alias decision: NEW'
domain: 非退化参照三角形；三元组非零；有限仿射解释另需坐标和非零／nondegenerate reference; nonzero triple; finite affine interpretation additionally requires
  nonzero coordinate sum
degeneracy: 零三元组拒绝；坐标和为零只表示无穷远方向；边上点允许一个坐标为零；特殊三角形不改变等价规则／zero triple rejected; zero sum gives only a direction at infinity;
  a sideline point may have one zero coordinate; special triangles do not alter the equivalence rule
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §3.1.1 printed 25 PDF 33 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-03
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-67／SYMBOLIC_CERTIFICATE B3-DM-67
- 本地有限精确复算 B3-DM-67／FINITE_COMPUTED local B3-DM-67
- 项目内一般证明见 B3-AX-03／PROVED_HERE general compatibility in B3-AX-03
dependencies:
- B3-AX-01
- B3-AX-03
dedup_key: (coordinate-representation interface; nonzero scaled area/mass triple for a projective point; reference ABC; none
  beyond the reference triangle ABC; nondegenerate reference; nonzero triple; finite affine interpretation additionally requires
  nonzero coordinate sum)
verification:
- B3-DM-67
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T03-O02｜Absolute barycentric coordinates｜B3-R7-C038

```yaml
id: T03-O02
kind: OBJECT
status: ACTIVE
title_zh: 绝对重心坐标
title_en: Absolute barycentric coordinates
aliases:
- normalized barycentrics
- 仿射重心坐标
sector: T03
definition: '对象类型：仿射坐标表示接口；构造步骤：把坐标和非零的齐次重心三元组归一化为权重和 1，再作顶点仿射组合；坐标表示：P=(xA+yB+zC)/(x+y+z)；绝对权重为 x/(x+y+z),y/(x+y+z),z/(x+y+z)；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T03-O01、T03-O09；主／别名裁决：NEW／Object type: affine coordinate-representation interface; construction: normalize a homogeneous
  barycentric triple with nonzero sum to weights of sum one, then take the affine combination of vertices; coordinate representation:
  P=(xA+yB+zC)/(x+y+z); absolute weights are x/(x+y+z), y/(x+y+z), z/(x+y+z); parameters and branches: none beyond the reference
  triangle ABC; related objects: T03-O01, T03-O09; principal/alias decision: NEW'
domain: 输入三元组非零且 x+y+z≠0；输出为有限点／nonzero input triple with x+y+z≠0; output is a finite point
degeneracy: 坐标和为零明确拒绝；等腰、等边、直角与边上有限点均可直接归一化；不得把方向强行补成普通点／zero coordinate sum is expressly rejected; isosceles, equilateral,
  right and finite sideline cases normalize directly; a direction is never forced into an ordinary point
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §3.1.2 printed 26 PDF 34 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-03
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-67／SYMBOLIC_CERTIFICATE B3-DM-67
- 本地有限精确复算 B3-DM-67／FINITE_COMPUTED local B3-DM-67
- 项目内一般证明见 B3-AX-03／PROVED_HERE general compatibility in B3-AX-03
dependencies:
- B3-AX-03
- T03-O01
dedup_key: (affine coordinate-representation interface; unit-sum affine weights of a finite point; reference ABC; none beyond
  the reference triangle ABC; nonzero input triple with x+y+z≠0; output is a finite point)
verification:
- B3-DM-67
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T03-O03｜Homogeneous trilinear coordinates｜B3-R7-C039

```yaml
id: T03-O03
kind: OBJECT
status: ACTIVE
title_zh: 齐次三线坐标
title_en: Homogeneous trilinear coordinates
aliases:
- trilinears
- 三线坐标
sector: T03
definition: '对象类型：坐标表示接口；构造步骤：有限点取到三条有向边线的有向距离之比，再按非零缩放取等价类；无穷远处仅作代数射影扩张；坐标表示：P=(d_a:d_b:d_c)；换算为重心坐标 a d_a:b d_b:c d_c，反向为
  x/a:y/b:z/c；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T03-O01、T03-O09；主／别名裁决：NEW／Object type: coordinate-representation interface; construction:
  for a finite point take ratios of directed distances to the oriented sidelines, then quotient by nonzero scaling; at infinity
  retain only the algebraic projective extension; coordinate representation: P=(d_a:d_b:d_c); conversion to barycentrics is
  a d_a:b d_b:c d_c, and conversely x/a:y/b:z/c; parameters and branches: none beyond the reference triangle ABC; related
  objects: T03-O01, T03-O09; principal/alias decision: NEW'
domain: 非退化参照三角形；三线三元组非零；有向距离解释只直接用于有限点；反向换算分母 a,b,c 非零／nondegenerate reference; nonzero trilinear triple; the directed-distance
  interpretation applies directly to finite points; a,b,c are nonzero in the reverse conversion
degeneracy: 零三元组拒绝；三线距离全零不是普通点；重心坐标和为零时对应 ad_a+bd_b+cd_c=0；边上点允许一个有向距离为零／zero triple rejected; three zero distances do not
  define an ordinary point; zero barycentric sum corresponds to ad_a+bd_b+cd_c=0; one directed distance may vanish at a sideline
  point
sources:
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only NOTATION AND COORDINATES
  PASSAGES DATABASE_ASSERTION
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-06
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-67／SYMBOLIC_CERTIFICATE B3-DM-67
- 本地有限精确复算 B3-DM-67／FINITE_COMPUTED local B3-DM-67
- 项目内一般证明见 B3-AX-06／PROVED_HERE general compatibility in B3-AX-06
dependencies:
- B3-AX-01
- B3-AX-06
- T03-O01
dedup_key: (coordinate-representation interface; scaled directed-sideline-distance triple with side-length conversion; reference
  ABC; none beyond the reference triangle ABC; nondegenerate reference; nonzero trilinear triple; the directed-distance interpretation
  applies directly to finite points; a,b,c are nonzero in the reverse conversion)
verification:
- B3-DM-67
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T03-O04｜Conway notation｜B3-R7-C040

```yaml
id: T03-O04
kind: OBJECT
status: ACTIVE
title_zh: Conway 记法
title_en: Conway notation
aliases:
- Conway quantities
- S_A,S_B,S_C 记法
sector: T03
definition: '对象类型：度量符号系统；构造步骤：由三边长定义 S_A,S_B,S_C，并以 S=2[ABC] 记录二倍有向面积；坐标公式须保留原定义域；坐标表示：S_A=(b²+c²-a²)/2，S_B=(c²+a²-b²)/2，S_C=(a²+b²-c²)/2；S_AS_B+S_BS_C+S_CS_A=S²；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T04-O10、T02-O06、T02-O07；主／别名裁决：NEW／Object type: metric notation system; construction: define S_A,S_B,S_C from the
  sidelengths and set S=2[ABC]; every coordinate formula retains its original domain; coordinate representation: S_A=(b²+c²-a²)/2,
  S_B=(c²+a²-b²)/2, S_C=(a²+b²-c²)/2; S_AS_B+S_BS_C+S_CS_A=S²; parameters and branches: none beyond the reference triangle
  ABC; related objects: T04-O10, T02-O06, T02-O07; principal/alias decision: NEW'
domain: 正边长满足严格三角不等式；S≠0；S 的符号随参照方向／positive sidelengths satisfy strict triangle inequalities; S≠0; the sign of S follows
  the reference orientation
degeneracy: 直角使相应 S_A,S_B 或 S_C 为零而非符号系统失效；等边不合并不同构造；cot 表示在直角等端点须先查分母／a right angle makes the corresponding S_A,S_B or S_C
  zero without invalidating the notation; equilateral coincidence does not merge constructions; cotangent formulas require
  denominator checks at right-angle endpoints
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §3.4.1–§3.4.2 printed 33–34 PDF
  41–42 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-02
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-64, B3-DM-67／SYMBOLIC_CERTIFICATE B3-DM-64, B3-DM-67
- 本地有限精确复算 B3-DM-64, B3-DM-67／FINITE_COMPUTED local B3-DM-64, B3-DM-67
- 项目内一般证明见 B3-AX-02／PROVED_HERE general compatibility in B3-AX-02
dependencies:
- B3-AX-01
- B3-AX-02
dedup_key: (metric notation system; Conway metric symbols derived from ordered reference sidelengths; reference ABC; none
  beyond the reference triangle ABC; positive sidelengths satisfy strict triangle inequalities; S≠0; the sign of S follows
  the reference orientation)
verification:
- B3-DM-64
- B3-DM-67
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T03-O05｜Center function｜B3-R7-C041

```yaml
id: T03-O05
kind: OBJECT
status: ACTIVE
title_zh: 中心函数
title_en: Center function
aliases:
- project-internal center function
- 项目内中心函数接口
sector: T03
definition: '对象类型：函数接口；构造步骤：在指定稳定定义域上给出具有共同齐次次数且满足 f(a,c,b)=f(a,b,c) 的实函数，再循环生成三元组；坐标表示：F_f=f(a,b,c):f(b,c,a):f(c,a,b)；f(λa,λb,λc)=λ^h
  f(a,b,c)；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T03-O06、T03-O07；主／别名裁决：NEW／Object type: function interface; construction: on a specified
  stable domain give a real function of common homogeneous degree satisfying f(a,c,b)=f(a,b,c), then generate a triple cyclically;
  coordinate representation: F_f=f(a,b,c):f(b,c,a):f(c,a,b); f(λa,λb,λc)=λ^h f(a,b,c); parameters and branches: none beyond
  the reference triangle ABC; related objects: T03-O06, T03-O07; principal/alias decision: NEW'
domain: 定义域对循环、b/c 交换和正缩放稳定；所有分母与分支明示；输出三元组非零／domain stable under cycles, b/c interchange and positive scaling; all denominators
  and branches stated; output triple nonzero
degeneracy: 特殊三角形可产生零三元组并须拒绝；坐标和为零仅为中心方向；不同次数函数不得直接混合；不默认连续性／special triangles may produce a zero triple and must be rejected;
  zero sum yields only a center direction; functions of different degrees are not mixed directly; continuity is not assumed
sources:
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-07
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, R1 §2, v0.1@2026-12-07 T03 center-function seed
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 精确符号证书 B3-DM-67, B3-DM-69／SYMBOLIC_CERTIFICATE B3-DM-67, B3-DM-69
- 本地有限精确复算 B3-DM-67, B3-DM-69／FINITE_COMPUTED local B3-DM-67, B3-DM-69
- 项目内一般证明见 B3-AX-07／PROVED_HERE general compatibility in B3-AX-07
dependencies:
- B3-AX-07
- T03-O01
dedup_key: (function interface; homogeneous mirror-compatible scalar function generating a cyclic center triple; reference
  ABC; none beyond the reference triangle ABC; domain stable under cycles, b/c interchange and positive scaling; all denominators
  and branches stated; output triple nonzero)
verification:
- B3-DM-67
- B3-DM-69
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T03-O06｜Cyclic representation｜B3-R7-C042

```yaml
id: T03-O06
kind: OBJECT
status: ACTIVE
title_zh: 循环表示
title_en: Cyclic representation
aliases:
- cyclic triple
- 循环三元组
sector: T03
definition: '对象类型：坐标生成规则；构造步骤：固定 A→B→C→A 的循环次序，将同一标量表达式依次作用于 (a,b,c),(b,c,a),(c,a,b)；坐标表示：Cyc(f)=(f(a,b,c):f(b,c,a):f(c,a,b))；∑cyc
  g(a,b,c)=g(a,b,c)+g(b,c,a)+g(c,a,b)；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T03-O05、T03-O07；主／别名裁决：NEW／Object type: coordinate-generation
  rule; construction: fix the cycle A→B→C→A and apply the same scalar expression successively to (a,b,c),(b,c,a),(c,a,b);
  coordinate representation: Cyc(f)=(f(a,b,c):f(b,c,a):f(c,a,b)); ∑cyc g(a,b,c)=g(a,b,c)+g(b,c,a)+g(c,a,b); parameters and
  branches: none beyond the reference triangle ABC; related objects: T03-O05, T03-O07; principal/alias decision: NEW'
domain: 三个循环输入均在定义域内；作为点坐标时结果非零；求和时各项同次且可比较／all three cyclic inputs lie in the domain; as point coordinates the result is
  nonzero; summed terms have common degree and are comparable
degeneracy: 只写前两项加省略号不构成完整定义；循环不自动蕴含镜像对称；零三元组与坐标和为零分别处理／writing two terms with ellipses is not a complete definition; cyclicity
  does not imply mirror symmetry; zero triple and zero coordinate sum are handled separately
sources:
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-07
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §4.1.1 printed 41 PDF 49 PASSAGES
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-67／SYMBOLIC_CERTIFICATE B3-DM-67
- 本地有限精确复算 B3-DM-67／FINITE_COMPUTED local B3-DM-67
dependencies:
- B3-AX-07
- T03-O05
dedup_key: (coordinate-generation rule; three-term cyclic permutation representation with fixed reference order; reference
  ABC; none beyond the reference triangle ABC; all three cyclic inputs lie in the domain; as point coordinates the result
  is nonzero; summed terms have common degree and are comparable)
verification:
- B3-DM-67
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T03-O07｜Symmetric representation｜B3-R7-C043

```yaml
id: T03-O07
kind: OBJECT
status: ACTIVE
title_zh: 对称表示
title_en: Symmetric representation
aliases:
- symmetrized expression
- 对称化表达式
sector: T03
definition: '对象类型：代数生成规则；构造步骤：对明示的置换群作用求和或列出全部像；镜像对称只交换 B,C，全对称则遍历六个排列；坐标表示：Sym_6(g)=∑_{σ∈S3}g(σ(a,b,c))；镜像条件 f(a,c,b)=f(a,b,c)；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T03-O05、T03-O06；主／别名裁决：NEW／Object type: algebraic-generation rule; construction: sum over or list all images under
  an expressly stated permutation group; mirror symmetry interchanges B,C, while full symmetry traverses all six permutations;
  coordinate representation: Sym_6(g)=∑_{σ∈S3}g(σ(a,b,c)); the mirror condition is f(a,c,b)=f(a,b,c); parameters and branches:
  none beyond the reference triangle ABC; related objects: T03-O05, T03-O06; principal/alias decision: NEW'
domain: 所有被调用的置换输入均在定义域内且项可比较；须标明是镜像对称还是全 S3 对称／every permuted input lies in the domain and terms are comparable; mirror symmetry
  and full S3 symmetry must be distinguished
degeneracy: 不得把三项循环和当成六项全对称和；对称化不能消去零分母、零三元组或分支拒绝；等腰镜像重合不减少定义检查／a three-term cyclic sum is not a six-term full symmetric sum;
  symmetrization cannot erase zero-denominator, zero-triple or branch rejection; isosceles mirror coincidence does not reduce
  domain checks
sources:
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-07
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, R1 §2, v0.1@2026-12-07 T03 cyclic and symmetric representation seed
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 精确符号证书 B3-DM-67／SYMBOLIC_CERTIFICATE B3-DM-67
- 本地有限精确复算 B3-DM-67／FINITE_COMPUTED local B3-DM-67
dependencies:
- B3-AX-07
- T03-O06
dedup_key: (algebraic-generation rule; expressly grouped permutation-symmetrized algebraic representation; reference ABC;
  none beyond the reference triangle ABC; every permuted input lies in the domain and terms are comparable; mirror symmetry
  and full S3 symmetry must be distinguished)
verification:
- B3-DM-67
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T03-O08｜Sidelines｜B3-R7-C044

```yaml
id: T03-O08
kind: OBJECT
status: ACTIVE
title_zh: 边线
title_en: Sidelines
aliases:
- reference sidelines
- 参照三角形边线
sector: T03
definition: '对象类型：三条射影直线；构造步骤：分别连接 B,C，C,A，A,B，得到 BC,CA,AB；不以有限线段代替整条边线；坐标表示：BC:x=0，CA:y=0，AB:z=0；对偶坐标依次为 1:0:0、0:1:0、0:0:1；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T03-O01、T03-O09、T03-O10；主／别名裁决：NEW／Object type: three projective lines; construction: join B,C, C,A and A,B respectively
  to obtain BC,CA,AB; the full lines rather than finite segments are used; coordinate representation: BC:x=0, CA:y=0, AB:z=0;
  their dual coordinates are respectively 1:0:0, 0:1:0, 0:0:1; parameters and branches: none beyond the reference triangle
  ABC; related objects: T03-O01, T03-O09, T03-O10; principal/alias decision: NEW'
domain: 非退化参照三角形；使用齐次重心坐标／nondegenerate reference triangle; homogeneous barycentrics are used
degeneracy: 边上点包括顶点与无穷远方向，须由后续构造自行分案；等腰、等边和直角不改变方程；零三元组不是边上点／sideline points include vertices and directions at infinity,
  with later constructions making their own case splits; isosceles, equilateral and right triangles do not change the equations;
  the zero triple is not a sideline point
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §3.1.1–§3.1.2 printed 25–26 PDF
  33–34 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-05
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-67／SYMBOLIC_CERTIFICATE B3-DM-67
- 本地有限精确复算 B3-DM-67／FINITE_COMPUTED local B3-DM-67
dependencies:
- B3-AX-03
- B3-AX-05
- T03-O01
dedup_key: (three projective lines; three full reference sidelines with coordinate-zero equations; reference ABC; none beyond
  the reference triangle ABC; nondegenerate reference triangle; homogeneous barycentrics are used)
verification:
- B3-DM-67
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T03-O09｜Direction at infinity｜B3-R7-C045

```yaml
id: T03-O09
kind: OBJECT
status: ACTIVE
title_zh: 无穷远方向
title_en: Direction at infinity
aliases:
- infinite point
- point at infinity
- 无穷远点（射影标签）
sector: T03
definition: '对象类型：射影方向对象；构造步骤：取坐标和为零的非零重心三元组，以形式向量表示平行方向，不作有限仿射规范化；坐标表示：Q=x:y:z，x+y+z=0；Dir(Q)=xA+yB+zC（形式向量）；Q∈L∞；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T03-O01、T03-O10；主／别名裁决：NEW／Object type: projective direction object; construction: take a nonzero barycentric triple
  of zero sum and use its formal vector to represent a parallel direction, without finite affine normalization; coordinate
  representation: Q=x:y:z with x+y+z=0; Dir(Q)=xA+yB+zC as a formal vector; Q∈L∞; parameters and branches: none beyond the
  reference triangle ABC; related objects: T03-O01, T03-O10; principal/alias decision: NEW'
domain: 三元组非零且坐标和为零；形式向量非零；非退化参照三角形／nonzero triple with zero coordinate sum; nonzero formal vector; nondegenerate reference
degeneracy: 仿射规范化明确拒绝；等腰、等边和直角不改变定义；边上无穷远方向允许一个坐标为零；不得与有限点混算距离／affine normalization is expressly rejected; isosceles, equilateral
  and right triangles do not change the definition; a sideline direction may have one zero coordinate; finite-point distance
  formulas are not applied
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §4.2.1–§4.2.2 printed 44 PDF
  52 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-04
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-67／SYMBOLIC_CERTIFICATE B3-DM-67
- 本地有限精确复算 B3-DM-67／FINITE_COMPUTED local B3-DM-67
- 项目内一般证明见 B3-AX-04／PROVED_HERE general compatibility in B3-AX-04
dependencies:
- B3-AX-03
- B3-AX-04
- T03-O01
dedup_key: (projective direction object; zero-sum nonzero homogeneous triple interpreted as a formal direction; reference
  ABC; none beyond the reference triangle ABC; nonzero triple with zero coordinate sum; nonzero formal vector; nondegenerate
  reference)
verification:
- B3-DM-67
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T03-O10｜Line at infinity｜B3-R7-C046

```yaml
id: T03-O10
kind: OBJECT
status: ACTIVE
title_zh: 无穷远线
title_en: Line at infinity
aliases:
- L_infinity
- L∞
sector: T03
definition: '对象类型：射影直线；构造步骤：收集全部无穷远方向，在射影完备化中形成一条直线；坐标表示：L∞:x+y+z=0；对偶直线坐标 1:1:1；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T03-O09、T05-O01、T05-O02；主／别名裁决：NEW／Object
  type: projective line; construction: collect all directions at infinity into one line in the projective completion; coordinate
  representation: L∞:x+y+z=0; dual line coordinates 1:1:1; parameters and branches: none beyond the reference triangle ABC;
  related objects: T03-O09, T05-O01, T05-O02; principal/alias decision: NEW'
domain: 非退化参照三角形与齐次重心坐标；射影完备化已固定／nondegenerate reference with homogeneous barycentrics and fixed projective completion
degeneracy: 不与任何普通有限边线相同；等腰、等边和直角不改变方程；代入有限点前先要求坐标和非零；不能用作普通欧氏圆或距离对象／it is not an ordinary finite sideline; isosceles, equilateral
  and right triangles leave the equation unchanged; finite-point substitution first requires nonzero coordinate sum; it is
  not treated as a Euclidean circle or metric distance object
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §4.2.1 printed 44 PDF 52 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-04
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-67／SYMBOLIC_CERTIFICATE B3-DM-67
- 本地有限精确复算 B3-DM-67／FINITE_COMPUTED local B3-DM-67
- 项目内一般证明见 B3-AX-04／PROVED_HERE general compatibility in B3-AX-04
dependencies:
- B3-AX-04
- B3-AX-05
- T03-O09
dedup_key: (projective line; projective line whose points are exactly the zero-sum directions; reference ABC; none beyond
  the reference triangle ABC; nondegenerate reference with homogeneous barycentrics and fixed projective completion)
verification:
- B3-DM-67
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T03-O11｜Tripole｜B3-R7-C047

```yaml
id: T03-O11
kind: OBJECT
status: ACTIVE
title_zh: tripole
title_en: Tripole
aliases:
- 三截点（项目译名，仅作索引）
- tripole of a line
sector: T03
definition: '对象类型：点—线对偶中的点；构造步骤：给定与三边线形成截距式 X=0:v:-w,Y=-u:0:w,Z=u:-v:0 的直线 L，其关联点 P=u:v:w 称为 L 的 tripole；坐标表示：L:x/u+y/v+z/w=0，tripole(L)=u:v:w；清零分母式为
  vwx+uwy+uvz=0；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T03-O12、T03-O08；主／别名裁决：NEW／Object type: point in a point-line duality; construction:
  given a line with intercept form X=0:v:-w, Y=-u:0:w, Z=u:-v:0 on the sidelines, its associated point P=u:v:w is called the
  tripole of L; coordinate representation: L:x/u+y/v+z/w=0 and tripole(L)=u:v:w; the cleared form is vwx+uwy+uvz=0; parameters
  and branches: none beyond the reference triangle ABC; related objects: T03-O12, T03-O08; principal/alias decision: NEW'
domain: 主截距式要求 uvw≠0 且 P 非零；清零分母扩展须另行记录；直线三元组非零／the principal intercept form requires uvw≠0 and a nonzero P; any cleared-denominator
  extension is separately recorded; the line coefficient triple is nonzero
degeneracy: 原式零分母拒绝；u+v+w=0 时 tripole 为无穷远方向；等腰、等边、直角不改变对偶；边上截点或无穷远截点不自动取消直线定义／zero denominators in the original form are
  rejected; u+v+w=0 makes the tripole a direction at infinity; isosceles, equilateral and right triangles do not change the
  duality; sideline or infinite intercepts do not automatically cancel the projective line
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §4.1.3 printed 42–43 PDF 50–51
  PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-05
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-67／SYMBOLIC_CERTIFICATE B3-DM-67
- 本地有限精确复算 B3-DM-67／FINITE_COMPUTED local B3-DM-67
dependencies:
- B3-AX-05
- T03-O08
- T03-O09
dedup_key: (point in a point-line duality; point parameterizing a line in three-sideline intercept form; reference ABC; none
  beyond the reference triangle ABC; the principal intercept form requires uvw≠0 and a nonzero P; any cleared-denominator
  extension is separately recorded; the line coefficient triple is nonzero)
verification:
- B3-DM-67
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T03-O12｜Tripolar｜B3-R7-C048

```yaml
id: T03-O12
kind: OBJECT
status: ACTIVE
title_zh: tripolar
title_en: Tripolar
aliases:
- 三截线（项目译名，仅作索引）
- tripolar of a point
sector: T03
definition: '对象类型：点—线对偶中的直线；构造步骤：给定点 P=u:v:w，以截距式构造直线 L，使 L 的 tripole 为 P；该直线称为 P 的 tripolar；坐标表示：tripolar(P):x/u+y/v+z/w=0；清零分母式
  vwx+uwy+uvz=0；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T03-O11、T03-O08；主／别名裁决：NEW／Object type: line in a point-line duality; construction:
  given P=u:v:w, construct the line L in intercept form whose tripole is P; this line is called the tripolar of P; coordinate
  representation: tripolar(P):x/u+y/v+z/w=0; the cleared form is vwx+uwy+uvz=0; parameters and branches: none beyond the reference
  triangle ABC; related objects: T03-O11, T03-O08; principal/alias decision: NEW'
domain: 主截距式要求 uvw≠0 且 P 非零；清零分母扩展须另行记录；直线系数三元组非零／the principal intercept form requires uvw≠0 and nonzero P; any cleared-denominator
  extension is separately recorded; the line coefficient triple is nonzero
degeneracy: 原式零分母拒绝；P 为无穷远方向不使 tripolar 自动成为无穷远线；等腰、等边、直角不改变方程；不得与 tripole 点对象合并／zero denominators in the original form are
  rejected; an infinite P does not make its tripolar the line at infinity; isosceles, equilateral and right triangles leave
  the equation unchanged; the line object is not merged with the tripole point
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §4.1.3 printed 42–43 PDF 50–51
  PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-05
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-67／SYMBOLIC_CERTIFICATE B3-DM-67
- 本地有限精确复算 B3-DM-67／FINITE_COMPUTED local B3-DM-67
dependencies:
- B3-AX-05
- T03-O08
- T03-O09
dedup_key: (line in a point-line duality; line dual to a point in three-sideline intercept form; reference ABC; none beyond
  the reference triangle ABC; the principal intercept form requires uvw≠0 and nonzero P; any cleared-denominator extension
  is separately recorded; the line coefficient triple is nonzero)
verification:
- B3-DM-67
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

### T04 Derived triangles

#### T04-O01｜Medial triangle｜B3-R7-C049

```yaml
id: T04-O01
kind: OBJECT
status: ACTIVE
title_zh: 中点三角形
title_en: Medial triangle
aliases:
- midpoint triangle
- 三边中点三角形
sector: T04
definition: '对象类型：派生三角形；构造步骤：分别取 BC,CA,AB 的中点，按对应边次序组成三角形；等价地位似像为 h(G,-1/2)(ABC)；坐标表示：A_m=0:1:1，B_m=1:0:1，C_m=1:1:0；det=2；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T04-O02、T04-O09、T04-O10；主／别名裁决：NEW／Object type: derived triangle; construction: take the midpoints of BC,CA,AB
  in corresponding-side order; equivalently take the homothetic image h(G,-1/2)(ABC); coordinate representation: A_m=0:1:1,
  B_m=1:0:1, C_m=1:1:0; determinant 2; parameters and branches: none beyond the reference triangle ABC; related objects: T04-O02,
  T04-O09, T04-O10; principal/alias decision: NEW'
domain: 非退化参照三角形；输出为有限仿射三角形／nondegenerate reference; output is a finite affine triangle
degeneracy: 对一切一般、等腰、等边和直角参照均非退化；与 Ped(O) 的一般构造等价已证但不改变中点主构造；无零分母或参数端点／nondegenerate for generic, isosceles, equilateral and
  right references; the proved general construction equivalence with Ped(O) does not replace the midpoint definition; no zero
  denominator or parameter endpoint
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §2.1.1–§2.1.2 printed 15–16 PDF
  23–24 PASSAGES
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-12
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-68／SYMBOLIC_CERTIFICATE B3-DM-68
- 本地有限精确复算 B3-DM-68／FINITE_COMPUTED local B3-DM-68
- 项目内一般证明见 B3-THM-12／PROVED_HERE general statement in B3-THM-12
dependencies:
- B3-AX-08
- B3-THM-12
- T02-O05
- T05-O05
dedup_key: (derived triangle; ordered triple of side midpoints, equivalently the -1/2 centroidal homothetic image; reference
  ABC; none beyond the reference triangle ABC; nondegenerate reference; output is a finite affine triangle)
verification:
- B3-DM-68
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T04-O02｜Pedal triangle｜B3-R7-C050

```yaml
id: T04-O02
kind: OBJECT
status: ACTIVE
title_zh: 垂足三角形
title_en: Pedal triangle
aliases:
- pedal triangle of a finite point
- 点 P 的垂足三角形
sector: T04
definition: '对象类型：参数化派生三角形；构造步骤：对有限 P，分别过 P 作三边线的垂线，取垂足 A[P],B[P],C[P] 组成三角形；坐标表示：A[P]=0:S_Cu+a²v:S_Bu+a²w；B[P]=S_Cv+b²u:0:S_Av+b²w；C[P]=S_Bw+c²u:S_Aw+c²v:0；det(Ped)=q_PS²Γ(P)；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T04-O01、T04-O07、T02-O28；主／别名裁决：NEW／Object type: parametrized derived triangle; construction: for finite P, drop
  perpendiculars from P to the three sidelines and form the triangle from the feet A[P],B[P],C[P]; coordinate representation:
  A[P]=0:S_Cu+a²v:S_Bu+a²w; B[P]=S_Cv+b²u:0:S_Av+b²w; C[P]=S_Bw+c²u:S_Aw+c²v:0; det(Ped)=q_PS²Γ(P); parameters and branches:
  none beyond the reference triangle ABC; related objects: T04-O01, T04-O07, T02-O28; principal/alias decision: NEW'
domain: P=u:v:w 为有限点，q_P=u+v+w≠0；逐点垂足总可构造；非退化输出版本另需 Γ(P)≠0／P=u:v:w is finite with q_P=u+v+w≠0; individual feet are always
  constructible; a nondegenerate output additionally requires Γ(P)≠0
degeneracy: P 在外接圆上时三垂足共线而非自动停止逐点构造；P=O 给中点三角形，P=H 给垂三角形；无穷远 P 不直接输入；边上点仍按行列式判定／for P on the circumcircle the feet are collinear
  while pointwise construction remains defined; P=O gives the medial triangle and P=H the orthic triangle; infinite P is not
  directly admitted; sideline inputs are still decided by the determinant
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §2.2.1–§2.2.2 and §4.4 printed
  17 and 50 PDF 25 and 58 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-08
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-12
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-66, B3-DM-68／SYMBOLIC_CERTIFICATE B3-DM-66, B3-DM-68
- 本地有限精确复算 B3-DM-66, B3-DM-68／FINITE_COMPUTED local B3-DM-66, B3-DM-68
- 项目内一般证明见 B3-THM-12／PROVED_HERE general statement in B3-THM-12
dependencies:
- B3-AX-08
- B3-AX-10
- B3-THM-12
- T02-O20
- T03-O04
dedup_key: (parametrized derived triangle; three perpendicular feet from a variable finite point P; reference ABC; none beyond
  the reference triangle ABC; P=u:v:w is finite with q_P=u+v+w≠0; individual feet are always constructible; a nondegenerate
  output additionally requires Γ(P)≠0)
verification:
- B3-DM-66
- B3-DM-68
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T04-O03｜Provisional project antipedal-construction triangle｜B3-R7-C051

```yaml
id: T04-O03
kind: OBJECT
status: ACTIVE
title_zh: 项目暂用反垂足构造三角形
title_en: Provisional project antipedal-construction triangle
aliases:
- provisional antipedal construction
- 项目暂用反垂足构造
sector: T04
definition: '对象类型：参数化派生三角形（项目暂用命名）；构造步骤：对有限非顶点 P，分别过 A,B,C 作垂直于 PA,PB,PC 的直线，再取三线两两交点组成构造三角形；坐标表示：ℓ_a=(0,S_A(v+w)+S_Bv,S_A(v+w)+S_Cw)，ℓ_b,ℓ_c
  循环；A^a=ℓ_b×ℓ_c，B^a=ℓ_c×ℓ_a，C^a=ℓ_a×ℓ_b；det(ℓ)=q_PS²Γ(P)；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T04-O06、T02-O06；主／别名裁决：NEW／Object type:
  parametrized derived triangle with provisional project naming; construction: for finite nonvertex P, draw through A,B,C
  the lines perpendicular to PA,PB,PC respectively, then take their pairwise intersections; coordinate representation: ℓ_a=(0,S_A(v+w)+S_Bv,S_A(v+w)+S_Cw),
  with ℓ_b,ℓ_c cyclic; A^a=ℓ_b×ℓ_c, B^a=ℓ_c×ℓ_a, C^a=ℓ_a×ℓ_b; det(ℓ)=q_PS²Γ(P); parameters and branches: none beyond the reference
  triangle ABC; related objects: T04-O06, T02-O06; principal/alias decision: NEW'
domain: P=u:v:w 有限且不为 A,B,C，q_P≠0；射影非退化版本要求 Γ(P)≠0；有限非退化版本另需三交点坐标和均非零／P=u:v:w is finite and distinct from A,B,C, with q_P≠0;
  projective nondegeneracy requires Γ(P)≠0; finite nondegeneracy additionally requires nonzero sums at all three intersections
degeneracy: P 在外接圆上时三线共点，停止非退化构造；顶点或普通无穷远 P 拒绝；直角时可能有射影顶点为无穷远；P=O 与切线三角形构造等价已证；外部 antipedal 命名仍 PENDING_EQUIVALENCE／for P
  on the circumcircle the three lines concur and the nondegenerate construction stops; vertices and ordinary infinite P are
  rejected; a projective vertex may be infinite in a right triangle; P=O is proved construction-equivalent to the tangential
  triangle; the external antipedal name remains PENDING_EQUIVALENCE
sources:
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-08 provisional construction and explicit naming gap
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-12
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, R1 §2, v0.1@2026-12-07 T04 antipedal source gap
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 精确符号证书 B3-DM-68, B3-DM-74／SYMBOLIC_CERTIFICATE B3-DM-68, B3-DM-74
- 本地有限精确复算 B3-DM-68, B3-DM-74／FINITE_COMPUTED local B3-DM-68, B3-DM-74
- 项目内一般证明见 B3-THM-12／PROVED_HERE general statement in B3-THM-12
dependencies:
- B3-AX-08
- B3-AX-10
- B3-THM-12
- T02-O20
- T03-O04
dedup_key: (parametrized derived triangle with provisional project naming; pairwise intersections of lines through reference
  vertices perpendicular to joining lines from variable P; reference ABC; none beyond the reference triangle ABC; P=u:v:w
  is finite and distinct from A,B,C, with q_P≠0; projective nondegeneracy requires Γ(P)≠0; finite nondegeneracy additionally
  requires nonzero sums at all three intersections)
verification:
- B3-DM-68
- B3-DM-74
- B3-DM-73
- B3-DM-75
non_entailments: 不把项目暂用构造直接命名为已核证的经典反垂足三角形；不消除 PENDING_EQUIVALENCE／the provisional project construction is not renamed as
  a source-verified classical antipedal triangle; PENDING_EQUIVALENCE is not erased
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T04-O04｜Cevian triangle｜B3-R7-C052

```yaml
id: T04-O04
kind: OBJECT
status: ACTIVE
title_zh: 塞瓦三角形
title_en: Cevian triangle
aliases:
- cevian triangle of P
- 点 P 的塞瓦三角形
sector: T04
definition: '对象类型：参数化派生三角形；构造步骤：对非顶点 P，连接 AP,BP,CP，并分别取与 BC,CA,AB 的迹组成三角形；坐标表示：A_P=0:y:z，B_P=x:0:z，C_P=x:y:0；det=2xyz；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T01-O04、T04-O05、T03-O12；主／别名裁决：NEW／Object type: parametrized derived triangle; construction: for nonvertex P, join
  AP,BP,CP and take their respective traces on BC,CA,AB; coordinate representation: A_P=0:y:z, B_P=x:0:z, C_P=x:y:0; determinant
  2xyz; parameters and branches: none beyond the reference triangle ABC; related objects: T01-O04, T04-O05, T03-O12; principal/alias
  decision: NEW'
domain: P=x:y:z 非零且 P∉{A,B,C}；射影非退化版本 xyz≠0；有限顶点版本另需 y+z,z+x,x+y 均非零／P=x:y:z is nonzero and not a vertex; projective nondegeneracy
  requires xyz≠0; finite vertices additionally require y+z,z+x,x+y all nonzero
degeneracy: 边上点允许逐迹构造但 xyz=0 使三角形退化；顶点处相应塞瓦线不唯一并拒绝完整构造；坐标和为零只影响迹的有限性；Ceva 共点定理不是定义前提／sideline inputs permit individual traces
  but xyz=0 degenerates the triangle; at a vertex a cevian is not unique and the full construction is rejected; zero coordinate
  sums affect finiteness of traces; Ceva concurrence is not a definitional premise
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §3.2 printed 29 PDF 37 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-08
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-12
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-68／SYMBOLIC_CERTIFICATE B3-DM-68
- 本地有限精确复算 B3-DM-68／FINITE_COMPUTED local B3-DM-68
- 项目内一般证明见 B3-THM-12／PROVED_HERE general statement in B3-THM-12
dependencies:
- B3-AX-08
- B3-AX-10
- B3-THM-12
- T01-O04
dedup_key: (parametrized derived triangle; three cevian traces of a variable nonvertex projective point; reference ABC; none
  beyond the reference triangle ABC; P=x:y:z is nonzero and not a vertex; projective nondegeneracy requires xyz≠0; finite
  vertices additionally require y+z,z+x,x+y all nonzero)
verification:
- B3-DM-68
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T04-O05｜Circumcevian triangle｜B3-R7-C053

```yaml
id: T04-O05
kind: OBJECT
status: ACTIVE
title_zh: 外接塞瓦三角形
title_en: Circumcevian triangle
aliases:
- circumcevian triangle of P
- 点 P 的外接塞瓦三角形
sector: T04
definition: '对象类型：参数化派生三角形；构造步骤：对非顶点 P，分别取 AP,BP,CP 与外接圆的第二个交点，按 A,B,C 对应次序组成三角形；坐标表示：A^(P)=-a²vw/(c²v+b²w):v:w；B^(P),C^(P)
  循环；各第二交点分母先于化简检查；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T04-O04、T02-O20、T05-O01；主／别名裁决：NEW／Object type: parametrized derived triangle;
  construction: for nonvertex P, take the second intersections of AP,BP,CP with the circumcircle in the order corresponding
  to A,B,C; coordinate representation: A^(P)=-a²vw/(c²v+b²w):v:w, with B^(P),C^(P) cyclic; every second-intersection denominator
  is checked before simplification; parameters and branches: none beyond the reference triangle ABC; related objects: T04-O04,
  T02-O20, T05-O01; principal/alias decision: NEW'
domain: P=u:v:w 非零且非顶点；三塞瓦线有定义；要求异于原顶点的第二交点时 c²v+b²w,a²w+c²u,b²u+a²v 均非零；非退化输出另需三点两两不同且不共线／P=u:v:w is nonzero and nonvertex
  with all cevians defined; for second intersections distinct from original vertices require c²v+b²w,a²w+c²u,b²u+a²v nonzero;
  nondegenerate output additionally requires distinct noncollinear points
degeneracy: 分母为零表示相应塞瓦线为顶点切线，第二交点重合于该顶点，严格版本拒绝；边上点和坐标和为零按原式分案；不把相切重复计为两个交点；中文名称固定为外接塞瓦／a zero denominator makes the cevian
  tangent at the vertex, so the second intersection coincides with that vertex and the strict version rejects; sideline and
  zero-sum cases follow the original formula; tangency is not counted as two intersections; the Chinese name remains 外接塞瓦
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §5.2 exercise 5 definition sentence
  printed 64 PDF 72 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-08
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-12
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-68／SYMBOLIC_CERTIFICATE B3-DM-68
- 本地有限精确复算 B3-DM-68／FINITE_COMPUTED local B3-DM-68
- 项目内一般证明见 B3-THM-12／PROVED_HERE general statement in B3-THM-12
dependencies:
- B3-AX-08
- B3-AX-10
- B3-THM-12
- T04-O04
- T02-O20
dedup_key: (parametrized derived triangle; second circumcircle intersections of three cevians from a variable nonvertex point;
  reference ABC; none beyond the reference triangle ABC; P=u:v:w is nonzero and nonvertex with all cevians defined; for second
  intersections distinct from original vertices require c²v+b²w,a²w+c²u,b²u+a²v nonzero; nondegenerate output additionally
  requires distinct noncollinear points)
verification:
- B3-DM-68
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T04-O06｜Tangential triangle｜B3-R7-C054

```yaml
id: T04-O06
kind: OBJECT
status: ACTIVE
title_zh: 切线三角形
title_en: Tangential triangle
aliases:
- tangential triangle of ABC
- 外接圆切线三角形
sector: T04
definition: '对象类型：派生三角形；构造步骤：分别作外接圆在 A,B,C 处的切线，取三条切线的两两交点组成三角形；坐标表示：A''=-a²:b²:c²，B''=a²:-b²:c²，C''=a²:b²:-c²；det=4a²b²c²；坐标和分别为
  2S_A,2S_B,2S_C；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T04-O03、T02-O20、T02-O12；主／别名裁决：NEW／Object type: derived triangle; construction:
  draw the tangents to the circumcircle at A,B,C and take their pairwise intersections; coordinate representation: A''=-a²:b²:c²,
  B''=a²:-b²:c², C''=a²:b²:-c²; determinant 4a²b²c²; coordinate sums 2S_A,2S_B,2S_C; parameters and branches: none beyond
  the reference triangle ABC; related objects: T04-O03, T02-O20, T02-O12; principal/alias decision: NEW'
domain: 非退化参照三角形与外接圆；射影三角形总非退化；有限仿射版本另需 S_AS_BS_C≠0／nondegenerate reference and circumcircle; the projective triangle is always
  nondegenerate; the finite affine version additionally requires S_AS_BS_C≠0
degeneracy: '直角时恰一个顶点为无穷远方向，有限版本拒绝而射影版本保留；等腰、等边不合并定义；P=O 的项目暂用反垂足构造与其等价已证／in a right triangle exactly one vertex is a direction
  at infinity: the finite version rejects while the projective version remains; isosceles and equilateral inputs do not merge
  definitions; the provisional antipedal construction at P=O is proved equivalent'
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §4.5.1 printed 54–55 PDF 62–63
  PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-08
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-12
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-64, B3-DM-68／SYMBOLIC_CERTIFICATE B3-DM-64, B3-DM-68
- 本地有限精确复算 B3-DM-64, B3-DM-68／FINITE_COMPUTED local B3-DM-64, B3-DM-68
- 项目内一般证明见 B3-THM-12／PROVED_HERE general statement in B3-THM-12
dependencies:
- B3-AX-08
- B3-AX-10
- B3-THM-12
- T02-O20
- T02-O12
dedup_key: (derived triangle; pairwise intersections of circumcircle tangents at the three fixed reference vertices; reference
  ABC; none beyond the reference triangle ABC; nondegenerate reference and circumcircle; the projective triangle is always
  nondegenerate; the finite affine version additionally requires S_AS_BS_C≠0)
verification:
- B3-DM-64
- B3-DM-68
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T04-O07｜Orthic triangle｜B3-R7-C055

```yaml
id: T04-O07
kind: OBJECT
status: ACTIVE
title_zh: 垂三角形
title_en: Orthic triangle
aliases:
- orthic triangle of ABC
- 高线垂足三角形
sector: T04
definition: '对象类型：派生三角形；构造步骤：分别取三条高线与对应边线的垂足组成三角形；等价于固定 P=H 的垂足构造；坐标表示：A_h=0:S_C:S_B，B_h=S_C:0:S_A，C_h=S_B:S_A:0；det=2S_AS_BS_C；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T04-O02、T02-O07、T02-O25；主／别名裁决：NEW／Object type: derived triangle; construction: take the feet of the three altitudes
  on the corresponding sidelines; equivalently use the pedal construction with fixed P=H; coordinate representation: A_h=0:S_C:S_B,
  B_h=S_C:0:S_A, C_h=S_B:S_A:0; determinant 2S_AS_BS_C; parameters and branches: none beyond the reference triangle ABC; related
  objects: T04-O02, T02-O07, T02-O25; principal/alias decision: NEW'
domain: 非退化参照三角形；逐点高线垂足可构造；非退化垂三角形要求 S_AS_BS_C≠0，即无直角／nondegenerate reference; individual altitude feet are constructible;
  a nondegenerate orthic triangle requires S_AS_BS_C≠0, namely no right angle
degeneracy: 直角时两个垂足退到直角顶点，不能称非退化三角形；等腰保持镜像；等边与多个中心相关构造条件重合但不合并；不把一般 Ped(P) 与固定 H 的定义去重键混同／at a right angle two feet coincide
  at the right-angle vertex, so no nondegenerate triangle remains; isosceles mirror symmetry is retained; equilateral conditional
  coincidences do not merge constructions; variable Ped(P) and fixed-H construction keys remain distinct
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §2.2.2 and §4.4 printed 17 and
  50 PDF 25 and 58 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-08
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-12
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-64, B3-DM-68／SYMBOLIC_CERTIFICATE B3-DM-64, B3-DM-68
- 本地有限精确复算 B3-DM-64, B3-DM-68／FINITE_COMPUTED local B3-DM-64, B3-DM-68
- 项目内一般证明见 B3-THM-12／PROVED_HERE general statement in B3-THM-12
dependencies:
- B3-AX-08
- B3-THM-12
- T02-O07
- T04-O02
dedup_key: (derived triangle; three altitude feet with the orthocenter fixed as the pedal parameter; reference ABC; none beyond
  the reference triangle ABC; nondegenerate reference; individual altitude feet are constructible; a nondegenerate orthic
  triangle requires S_AS_BS_C≠0, namely no right angle)
verification:
- B3-DM-64
- B3-DM-68
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T04-O08｜Excentral triangle｜B3-R7-C056

```yaml
id: T04-O08
kind: OBJECT
status: ACTIVE
title_zh: 旁心三角形
title_en: Excentral triangle
aliases:
- excentral triangle of ABC
- 三旁心三角形
sector: T04
definition: '对象类型：派生三角形；构造步骤：取 A,B,C 对应的三个旁心 I_a,I_b,I_c，按顶点次序组成三角形；坐标表示：I_a=-a:b:c，I_b=a:-b:c，I_c=a:b:-c；det=4abc≠0；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T02-O02、T02-O03、T02-O04、T02-O01；主／别名裁决：NEW／Object type: derived triangle; construction: take the excenters I_a,I_b,I_c
  corresponding to A,B,C in vertex order; coordinate representation: I_a=-a:b:c, I_b=a:-b:c, I_c=a:b:-c; determinant 4abc≠0;
  parameters and branches: none beyond the reference triangle ABC; related objects: T02-O02, T02-O03, T02-O04, T02-O01; principal/alias
  decision: NEW'
domain: 非退化参照三角形；严格三角不等式保证三个坐标和为正，输出有限且非退化／nondegenerate reference; strict triangle inequalities make all three coordinate
  sums positive and the output finite and nondegenerate
degeneracy: 等腰、等边和直角均不使行列式为零；等边的条件对称不合并三个旁心；不使用零分母或角度正切；与原三角形透视于 I 是定理而非定义／isosceles, equilateral and right references do
  not annihilate the determinant; equilateral symmetry does not merge the three excenters; no zero denominator or tangent
  of an angle is used; perspectivity with the reference at I is a theorem, not the definition
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §4.6.1 printed 58 PDF 66 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-08
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-12
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-63, B3-DM-68／SYMBOLIC_CERTIFICATE B3-DM-63, B3-DM-68
- 本地有限精确复算 B3-DM-63, B3-DM-68／FINITE_COMPUTED local B3-DM-63, B3-DM-68
- 项目内一般证明见 B3-THM-12／PROVED_HERE general statement in B3-THM-12
dependencies:
- B3-AX-08
- B3-THM-12
- T02-O02
- T02-O03
- T02-O04
dedup_key: (derived triangle; ordered triangle formed by the three fixed excenters; reference ABC; none beyond the reference
  triangle ABC; nondegenerate reference; strict triangle inequalities make all three coordinate sums positive and the output
  finite and nondegenerate)
verification:
- B3-DM-63
- B3-DM-68
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T04-O09｜Anticomplementary triangle｜B3-R7-C057

```yaml
id: T04-O09
kind: OBJECT
status: ACTIVE
title_zh: 反补三角形
title_en: Anticomplementary triangle
aliases:
- anticomplementary triangle of ABC
- 反补位似三角形
sector: T04
definition: '对象类型：派生三角形；构造步骤：对参照三角形作位似 h(G,-2)，使原顶点分别成为像三角形对应边的中点；坐标表示：A^ac=-1:1:1，B^ac=1:-1:1，C^ac=1:1:-1；AC(P)=(s-2x:s-2y:s-2z)，s=x+y+z；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T04-O01、T05-O05、T02-O05；主／别名裁决：NEW／Object type: derived triangle; construction: apply the homothety h(G,-2) to
  the reference so that its original vertices become midpoints of corresponding sides of the image; coordinate representation:
  A^ac=-1:1:1, B^ac=1:-1:1, C^ac=1:1:-1; AC(P)=(s-2x:s-2y:s-2z), s=x+y+z; parameters and branches: none beyond the reference
  triangle ABC; related objects: T04-O01, T05-O05, T02-O05; principal/alias decision: NEW'
domain: 非退化参照三角形；位似比 -2≠0；输出有限且非退化／nondegenerate reference; homothety ratio -2≠0; output is finite and nondegenerate
degeneracy: 等腰、等边和直角不改变非零位似比；一般点反补公式对合法射影输入无零三元组，但不据此扩张其他构造；不与中点三角形合并／isosceles, equilateral and right references do not change
  the nonzero ratio; the general point anticomplement formula has no zero triple on legal projective inputs but does not extend
  other constructions; it is not merged with the medial triangle
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §2.1.3 printed 16 PDF 24 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-08
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-12
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-68, B3-DM-70／SYMBOLIC_CERTIFICATE B3-DM-68, B3-DM-70
- 本地有限精确复算 B3-DM-68, B3-DM-70／FINITE_COMPUTED local B3-DM-68, B3-DM-70
- 项目内一般证明见 B3-THM-12／PROVED_HERE general statement in B3-THM-12
dependencies:
- B3-AX-08
- B3-THM-12
- T02-O05
- T05-O05
dedup_key: (derived triangle; fixed centroidal homothetic image of the reference with ratio -2; reference ABC; none beyond
  the reference triangle ABC; nondegenerate reference; homothety ratio -2≠0; output is finite and nondegenerate)
verification:
- B3-DM-68
- B3-DM-70
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T04-O10｜Kiepert-construction triangle｜B3-R7-C058

```yaml
id: T04-O10
kind: OBJECT
status: ACTIVE
title_zh: Kiepert 构造三角形
title_en: Kiepert-construction triangle
aliases:
- Kiepert triangle
- Kiepert perspective triangle
sector: T04
definition: '对象类型：齐次参数化派生三角形；构造步骤：在三边上作具有相同有向摆角的相似等腰构造，取三个外侧或内侧顶点；用 u:v 统一有限参数与端点；坐标表示：A(u:v)=-a²v:S_Cv+u:S_Bv+u；B(u:v)=S_Cv+u:-b²v:S_Av+u；C(u:v)=S_Bv+u:S_Av+u:-c²v；D_K=2u(u²+Quv+3S²v²)；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T06-O03、T04-O01、T03-O04；主／别名裁决：NEW／Object type: derived triangle with a homogeneous parameter; construction: erect
  similar isosceles constructions with equal directed swing angles on the three sides and take the three outward or inward
  apices; use u:v to unify finite parameters and endpoints; coordinate representation: A(u:v)=-a²v:S_Cv+u:S_Bv+u; B(u:v)=S_Cv+u:-b²v:S_Av+u;
  C(u:v)=S_Bv+u:S_Av+u:-c²v; D_K=2u(u²+Quv+3S²v²); parameters and branches: none beyond the reference triangle ABC; related
  objects: T06-O03, T04-O01, T03-O04; principal/alias decision: NEW'
domain: 非退化参照三角形；(u:v)≠(0:0)；有限三顶点要求 u≠0；非退化射影三角形要求 D_K≠0，有限非退化版本还需 u≠0；v≠0 时 t=u/v／nondegenerate reference; (u:v)≠(0:0);
  finite vertices require u≠0; projective nondegeneracy requires D_K≠0 and finite nondegeneracy additionally requires u≠0;
  for v≠0 set t=u/v
degeneracy: u=0 给三个无穷远方向且 D_K=0；v=0 给中点三角形；二次因子的实根给退化分支；等边为二重根且顶点条件重合；任何非零 u:v 不产生零三元组；cot 图不自动包含端点／u=0 gives three directions
  at infinity and D_K=0; v=0 gives the medial triangle; real roots of the quadratic factor give degenerate branches; the equilateral
  case has a double root and conditional vertex coincidence; no nonzero u:v gives a zero triple; the cotangent chart does
  not automatically include endpoints
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §3.5.2–§3.5.3 and §10.4.1 printed
  35–37 and 122–123 PDF 43–45 and 130–131 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-09
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-17
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-69／SYMBOLIC_CERTIFICATE B3-DM-69
- 本地有限精确复算 B3-DM-69／FINITE_COMPUTED local B3-DM-69
- 项目内一般证明见 B3-THM-17／PROVED_HERE general statement in B3-THM-17
dependencies:
- B3-AX-09
- B3-AX-10
- B3-THM-17
- T03-O04
- T04-O01
dedup_key: (derived triangle with a homogeneous parameter; equal-directed-swing-angle isosceles apices with homogeneous Kiepert
  parameter; reference ABC; none beyond the reference triangle ABC; nondegenerate reference; (u:v)≠(0:0); finite vertices
  require u≠0; projective nondegeneracy requires D_K≠0 and finite nondegeneracy additionally requires u≠0; for v≠0 set t=u/v)
verification:
- B3-DM-69
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

### T05 Conjugacies and transformations

#### T05-O01｜Isogonal conjugacy｜B3-R7-C059

```yaml
id: T05-O01
kind: OBJECT
status: ACTIVE
title_zh: 等角共轭
title_en: Isogonal conjugacy
aliases:
- isogonal conjugate
- 等角共轭点
sector: T05
definition: '对象类型：点与共轭变换接口；构造步骤：分别把 PA,PB,PC 关于对应内角平分线反射，取三条反射线的交点；主坐标域用倒数公式实现；坐标表示：P=x:y:z 映为 P^∘=a²/x:b²/y:c²/z=a²yz:b²zx:c²xy；输出坐标和为
  Γ(P)/(xyz)；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T05-O03、T04-O05、T06-O04；主／别名裁决：NEW／Object type: point conjugacy interface; construction:
  reflect PA,PB,PC in the corresponding internal angle bisectors and take the intersection of the reflected lines; on the
  principal coordinate domain use the reciprocal formula; coordinate representation: P=x:y:z maps to P^∘=a²/x:b²/y:c²/z=a²yz:b²zx:c²xy;
  the output coordinate sum is Γ(P)/(xyz); parameters and branches: none beyond the reference triangle ABC; related objects:
  T05-O03, T04-O05, T06-O04; principal/alias decision: NEW'
domain: 主对合域 xyz≠0 且输出非零；边线扩展、顶点和无穷远对象分案；非退化参照三角形／principal involution domain xyz≠0 with nonzero output; sideline extensions,
  vertices and infinite objects are separate cases; nondegenerate reference
degeneracy: 顶点产生零三元组并拒绝；外接圆与无穷远线互换；边线扩展不冒充主对合；等腰、等边、直角不改变公式；原式零分母先于约分拒绝／vertices produce a zero triple and are rejected; the
  circumcircle and line at infinity interchange; sideline extension is not presented as the principal involution; isosceles,
  equilateral and right inputs leave the formula unchanged; original zero denominators are rejected before cancellation
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §5.1–§5.2 printed 61–64 PDF 69–72
  PASSAGES
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-13
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-70／SYMBOLIC_CERTIFICATE B3-DM-70
- 本地有限精确复算 B3-DM-70／FINITE_COMPUTED local B3-DM-70
- 项目内一般证明见 B3-THM-13／PROVED_HERE general statement in B3-THM-13
dependencies:
- B3-THM-13
- T03-O01
- T03-O03
- T03-O10
- T02-O20
dedup_key: (point conjugacy interface; angle-bisector reflection conjugacy with squared-side reciprocal barycentrics; reference
  ABC; none beyond the reference triangle ABC; principal involution domain xyz≠0 with nonzero output; sideline extensions,
  vertices and infinite objects are separate cases; nondegenerate reference)
verification:
- B3-DM-70
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T05-O02｜Isotomic conjugacy｜B3-R7-C060

```yaml
id: T05-O02
kind: OBJECT
status: ACTIVE
title_zh: 等截共轭
title_en: Isotomic conjugacy
aliases:
- isotomic conjugate
- 等截共轭点
sector: T05
definition: '对象类型：点与共轭变换接口；构造步骤：分别把 P 在三条边上的迹关于对应边中点反射，连接新迹与对应顶点并取交点；主坐标域用倒数公式；坐标表示：P=x:y:z 映为 P^•=1/x:1/y:1/z=yz:zx:xy；输出坐标和为
  (xy+yz+zx)/(xyz)；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T06-O01、T04-O01、T05-O03；主／别名裁决：NEW／Object type: point conjugacy interface;
  construction: reflect the three traces of P in the corresponding side midpoints, join the new traces to their vertices and
  take the intersection; use the reciprocal formula on the principal coordinate domain; coordinate representation: P=x:y:z
  maps to P^•=1/x:1/y:1/z=yz:zx:xy; the output coordinate sum is (xy+yz+zx)/(xyz); parameters and branches: none beyond the
  reference triangle ABC; related objects: T06-O01, T04-O01, T05-O03; principal/alias decision: NEW'
domain: 主对合域 xyz≠0 且输出非零；顶点拒绝；边线扩展与无穷远对象另行登记；非退化参照三角形／principal involution domain xyz≠0 with nonzero output; vertices rejected;
  sideline extensions and infinite objects separately registered; nondegenerate reference
degeneracy: 顶点零三元组拒绝；Steiner 外接椭圆上的输入映为无穷远方向，无穷远线映入该椭圆；等腰、等边、直角不改公式；原式零分母不约分补救／vertex zero triples are rejected; inputs on
  the Steiner circumellipse map to directions at infinity and the line at infinity maps into that ellipse; isosceles, equilateral
  and right inputs leave the formula unchanged; zero denominators are not repaired by cancellation
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §3.3 printed 31 PDF 39 PASSAGES
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-14
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-70, B3-DM-71／SYMBOLIC_CERTIFICATE B3-DM-70, B3-DM-71
- 本地有限精确复算 B3-DM-70, B3-DM-71／FINITE_COMPUTED local B3-DM-70, B3-DM-71
- 项目内一般证明见 B3-THM-14／PROVED_HERE general statement in B3-THM-14
dependencies:
- B3-THM-14
- T03-O01
- T03-O10
- T06-O01
dedup_key: (point conjugacy interface; side-midpoint reflection conjugacy with reciprocal barycentrics; reference ABC; none
  beyond the reference triangle ABC; principal involution domain xyz≠0 with nonzero output; vertices rejected; sideline extensions
  and infinite objects separately registered; nondegenerate reference)
verification:
- B3-DM-70
- B3-DM-71
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T05-O03｜Reflection in an axis｜B3-R7-C061

```yaml
id: T05-O03
kind: OBJECT
status: ACTIVE
title_zh: 轴反射
title_en: Reflection in an axis
aliases:
- axial reflection
- line reflection
- 关于直线的反射
sector: T05
definition: '对象类型：欧氏等距变换；构造步骤：指定直线 ℓ，把 X 投影到 ℓ 上的垂足 F，并取 X''=2F-X；ℓ 上点保持不变；坐标表示：R_ℓ(X)=2proj_ℓ(X)-X；向量式 R_ℓ(X)=X-2((X-F)·n)/(n·n)n，n≠0；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T05-O01、T05-O04；主／别名裁决：NEW／Object type: Euclidean isometry; construction: specify a line ℓ, project X to its perpendicular
  foot F on ℓ, and set X''=2F-X; points on ℓ remain fixed; coordinate representation: R_ℓ(X)=2proj_ℓ(X)-X; in vector form
  R_ℓ(X)=X-2((X-F)·n)/(n·n)n with n≠0; parameters and branches: none beyond the reference triangle ABC; related objects: T05-O01,
  T05-O04; principal/alias decision: NEW'
domain: 欧氏平面内给定非退化直线 ℓ、其非零法向 n 和有限点 X；重心公式须先给出具体轴／a nondegenerate Euclidean line ℓ, nonzero normal n and finite point X are
  specified; a barycentric formula requires a concrete axis
degeneracy: 零法向拒绝；轴上点为重不动点而非退化输入；等腰镜像轴保持对称；不把一个通用坐标式冒充适用于所有轴；与中心反射不合并／zero normal rejected; points on the axis are fixed rather
  than degenerate inputs; an isosceles mirror axis preserves symmetry; no universal coordinate formula is claimed for every
  axis; it is not merged with central reflection
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §5.1 printed 61 PDF 69 PASSAGES
- PROJECT 方法目录·Method Catalog, R6-v0.1@2026-12-07 B3-M-04
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-70／SYMBOLIC_CERTIFICATE B3-DM-70
- 本地有限精确复算 B3-DM-70／FINITE_COMPUTED local B3-DM-70
dependencies:
- B3-AX-01
- B3-M-04
dedup_key: (Euclidean isometry; Euclidean reflection fixing a specified axis pointwise; reference ABC; none beyond the reference
  triangle ABC; a nondegenerate Euclidean line ℓ, nonzero normal n and finite point X are specified; a barycentric formula
  requires a concrete axis)
verification:
- B3-DM-70
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T05-O04｜Reflection in a center｜B3-R7-C062

```yaml
id: T05-O04
kind: OBJECT
status: ACTIVE
title_zh: 中心反射
title_en: Reflection in a center
aliases:
- central reflection
- point reflection
- 半转
sector: T05
definition: '对象类型：欧氏等距变换；构造步骤：指定有限中心 O，把 X 映为射线 OX 上满足 O 为 XX'' 中点的 X''；等价于 h(O,-1)；坐标表示：R_O(X)=2O-X；若 O=o:q_O，X=x:q_X 用绝对权重，则输出齐次坐标
  2q_Xo-q_Ox；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T05-O05、T05-O03；主／别名裁决：NEW／Object type: Euclidean isometry; construction: specify
  a finite center O and map X to X'' on line OX so that O is the midpoint of XX''; equivalently apply h(O,-1); coordinate
  representation: R_O(X)=2O-X; if O=o:q_O and X=x:q_X in absolute weights, the output homogeneous coordinates are 2q_Xo-q_Ox;
  parameters and branches: none beyond the reference triangle ABC; related objects: T05-O05, T05-O03; principal/alias decision:
  NEW'
domain: O 与 X 均为有限点，q_O≠0,q_X≠0；输出坐标和 q_Oq_X≠0／O and X are finite with q_O≠0,q_X≠0; output coordinate sum q_Oq_X≠0
degeneracy: X=O 时为合法不动点；零坐标和输入不得规范化；等腰、等边和直角不改公式；虽与位似 k=-1 构造等价，通用位似参数键不同／X=O is a legal fixed point; zero-sum inputs are
  not normalized; isosceles, equilateral and right inputs leave the formula unchanged; although construction-equivalent to
  homothety with k=-1, the generic homothety parameter key differs
sources:
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-01 homothety interface
- PROJECT 方法目录·Method Catalog, R6-v0.1@2026-12-07 B3-M-03 and B3-M-04
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 精确符号证书 B3-DM-70／SYMBOLIC_CERTIFICATE B3-DM-70
- 本地有限精确复算 B3-DM-70／FINITE_COMPUTED local B3-DM-70
dependencies:
- B3-AX-01
- B3-M-03
- B3-M-04
- T05-O05
dedup_key: (Euclidean isometry; Euclidean half-turn about one specified finite center; reference ABC; none beyond the reference
  triangle ABC; O and X are finite with q_O≠0,q_X≠0; output coordinate sum q_Oq_X≠0)
verification:
- B3-DM-70
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T05-O05｜Homothety｜B3-R7-C063

```yaml
id: T05-O05
kind: OBJECT
status: ACTIVE
title_zh: 位似
title_en: Homothety
aliases:
- homothetic transformation
- 位似变换
- homothety h(T,k)
sector: T05
definition: '对象类型：仿射变换与相似变换接口；构造步骤：指定中心 T 与比 k，把 X 映为 T+k(X-T)；k≠0 时为非奇异位似并作为相似变换；坐标表示：h(T,k)(X)=(1-k)T+kX；有限齐次坐标为 (1-k)q_Xt+kq_Tx，坐标和
  q_Tq_X；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T04-O01、T04-O09、T05-O04；主／别名裁决：NEW／Object type: affine transformation and similarity
  interface; construction: specify center T and ratio k, mapping X to T+k(X-T); for k≠0 this is nonsingular and acts as a
  similarity; coordinate representation: h(T,k)(X)=(1-k)T+kX; finite homogeneous coordinates are (1-k)q_Xt+kq_Tx with sum
  q_Tq_X; parameters and branches: none beyond the reference triangle ABC; related objects: T04-O01, T04-O09, T05-O04; principal/alias
  decision: NEW'
domain: 有限中心 T 和输入点；q_T,q_X 非零；k 为明示实参数；k≠0 是非奇异相似分支，k=0 仅保留常值仿射退化分支／finite center T and input point with q_T,q_X nonzero;
  k is an explicit real parameter; k≠0 is the nonsingular similarity branch and k=0 is retained only as a constant affine
  degenerate branch
degeneracy: k=0 把整个图形映为 T，不得称非退化相似；k=1 为恒等；k=-1 为中心反射；特殊三角形不消除参数分支；跨板块 T01 同构造只作别名／k=0 maps the whole figure to T and is not
  a nondegenerate similarity; k=1 is identity and k=-1 central reflection; special triangles do not erase parameter branches;
  the same T01 construction is only a cross-sector alias
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §2.1.1–§2.1.3 printed 15–16 PDF
  23–24 PASSAGES
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-01 and B3-AX-08
- PROJECT 方法目录·Method Catalog, R6-v0.1@2026-12-07 B3-M-04
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-68, B3-DM-70／SYMBOLIC_CERTIFICATE B3-DM-68, B3-DM-70
- 本地有限精确复算 B3-DM-68, B3-DM-70／FINITE_COMPUTED local B3-DM-68, B3-DM-70
- 项目内一般证明见 B3-THM-12／PROVED_HERE general statement in B3-THM-12
dependencies:
- B3-AX-01
- B3-AX-08
- B3-M-04
- T03-O02
dedup_key: (affine transformation and similarity interface; finite-centered affine scaling T+k(X-T) with explicit ratio branch;
  reference ABC; none beyond the reference triangle ABC; finite center T and input point with q_T,q_X nonzero; k is an explicit
  real parameter; k≠0 is the nonsingular similarity branch and k=0 is retained only as a constant affine degenerate branch)
verification:
- B3-DM-68
- B3-DM-70
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T05-O06｜Barycentric product｜B3-R7-C064

```yaml
id: T05-O06
kind: OBJECT
status: ACTIVE
title_zh: 重心乘积
title_en: Barycentric product
aliases:
- barycentric product of two points
- P·Q
sector: T05
definition: '对象类型：双点坐标运算与尺规构造接口；构造步骤：在主域内由两点的边迹和平行四边形构造迹，再连接对应交点得到乘积点；坐标上逐分量相乘；坐标表示：P=x:y:z，Q=u:v:w，P·Q=xu:yv:zw；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T05-O07、T07-O01；主／别名裁决：NEW／Object type: two-point coordinate operation and construction interface; construction:
  in the principal domain construct traces from the two points using parallelograms and joins, then obtain the product point;
  coordinatewise multiplication gives the same interface; coordinate representation: for P=x:y:z and Q=u:v:w, P·Q=xu:yv:zw;
  parameters and branches: none beyond the reference triangle ABC; related objects: T05-O07, T07-O01; principal/alias decision:
  NEW'
domain: 主尺规构造域 xyzuvw≠0；代数扩张须逐一要求两输入非零且输出非零；所有分支与定义域明示／principal ruler-and-compass domain xyzuvw≠0; any algebraic extension
  requires both inputs and the output nonzero; every branch and domain is stated
degeneracy: 顶点或互补零支撑可使输出零三元组并拒绝；输出坐标和为零时为方向而非有限点；等腰、等边、直角不取消零输出检查；不自动包含重心平方根／vertices or complementary zero supports may produce
  a zero triple and are rejected; zero output sum gives a direction rather than a finite point; special triangles do not cancel
  output checks; barycentric square roots are not automatically included
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §8.1 printed 99–100 PDF 107–108
  PASSAGES
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, R1 §2, v0.1@2026-12-07 T05 barycentric product seed
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-70／SYMBOLIC_CERTIFICATE B3-DM-70
- 本地有限精确复算 B3-DM-70／FINITE_COMPUTED local B3-DM-70
dependencies:
- B3-AX-03
- T03-O01
- T07-O01
dedup_key: (two-point coordinate operation and construction interface; componentwise product of two nonzero barycentric triples
  with valid output; reference ABC; none beyond the reference triangle ABC; principal ruler-and-compass domain xyzuvw≠0; any
  algebraic extension requires both inputs and the output nonzero; every branch and domain is stated)
verification:
- B3-DM-70
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T05-O07｜Barycentric quotient｜B3-R7-C065

```yaml
id: T05-O07
kind: OBJECT
status: ACTIVE
title_zh: 重心商
title_en: Barycentric quotient
aliases:
- barycentric quotient
- P/Q（仅重心坐标接口）
sector: T05
definition: '对象类型：坐标运算接口；构造步骤：在非零除数坐标域上逐分量相除，作为重心乘积的代数逆运算；不额外宣称一个已完成外部核读的尺规构造；坐标表示：P/Q=x/u:y/v:z/w；在主域上 Q·(P/Q)=P；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T05-O06、T05-O01、T05-O02；主／别名裁决：NEW／Object type: coordinate-operation interface; construction: divide componentwise
  where every divisor coordinate is nonzero, as the algebraic inverse of barycentric product; no additional externally verified
  ruler-and-compass construction is claimed; coordinate representation: P/Q=x/u:y/v:z/w; on the principal domain Q·(P/Q)=P;
  parameters and branches: none beyond the reference triangle ABC; related objects: T05-O06, T05-O01, T05-O02; principal/alias
  decision: NEW'
domain: P 非零，uvw≠0，且输出三元组非零；主式任何 u,v,w 为零均拒绝；输出缩放按通常齐次等价／P is nonzero, uvw≠0 and the output triple is nonzero; any zero u,v,w
  in the original formula is rejected; output scaling follows homogeneous equivalence
degeneracy: 零分母明确拒绝；输出坐标和为零只表示方向；等腰、等边、直角不扩大定义域； quotient 与 isogonal/isotomic 的不同系数不得混写／zero denominators are expressly rejected;
  zero output sum denotes only a direction; special triangles do not enlarge the domain; quotient coefficients are not confused
  with isogonal or isotomic conjugacy
sources:
- PROJECT 公理与定义·Axioms and Definitions, R2-v0.1@2026-12-07 B3-AX-03
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §8.1 product background only
  printed 99 PDF 107 PASSAGES
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, R1 §2, v0.1@2026-12-07 T05 barycentric quotient seed
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-70／SYMBOLIC_CERTIFICATE B3-DM-70
- 本地有限精确复算 B3-DM-70／FINITE_COMPUTED local B3-DM-70
dependencies:
- B3-AX-03
- T03-O01
- T05-O06
dedup_key: (coordinate-operation interface; componentwise quotient by a barycentric triple with all coordinates nonzero; reference
  ABC; none beyond the reference triangle ABC; P is nonzero, uvw≠0 and the output triple is nonzero; any zero u,v,w in the
  original formula is rejected; output scaling follows homogeneous equivalence)
verification:
- B3-DM-70
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

### T06 Curves and envelopes

#### T06-O01｜Steiner circumellipse｜B3-R7-C066

```yaml
id: T06-O01
kind: OBJECT
status: ACTIVE
title_zh: Steiner 外接椭圆
title_en: Steiner circumellipse
aliases:
- Steiner circum-ellipse
- Steiner ellipse (circumscribed)
sector: T06
definition: '对象类型：外接圆锥曲线；构造步骤：取过 A,B,C 且以重心 G 为中心的椭圆；冻结坐标接口由 xy+yz+zx=0 给出，并与无穷远线的等截像相联系；坐标表示：E_S:xy+yz+zx=0；主等截域内 Q=P^• 的坐标和恰为该二次型（差共同非零因子）；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T05-O02、T06-O02、T03-O10；主／别名裁决：NEW／Object type: circumscribed conic; construction: take the ellipse through A,B,C
  with center G; its frozen coordinate interface is xy+yz+zx=0 and it is linked to the isotomic image of the line at infinity;
  coordinate representation: E_S:xy+yz+zx=0; on the principal isotomic domain the coordinate sum of Q=P^• is this quadratic
  form up to a common nonzero factor; parameters and branches: none beyond the reference triangle ABC; related objects: T05-O02,
  T06-O02, T03-O10; principal/alias decision: NEW'
domain: 非退化参照三角形；齐次坐标三元组非零；讨论等截对应时另守 xyz≠0 的主域与另列扩展／nondegenerate reference; nonzero homogeneous triples; isotomic correspondence
  additionally observes the principal domain xyz≠0 and separately listed extensions
degeneracy: 等腰、等边和直角不使方程恒等零；曲线与等截参数像须区分边线扩展；不把第四交点、焦点或其他中心新增为对象；零三元组拒绝／isosceles, equilateral and right inputs do not make
  the form identically zero; the curve and the isotomic parametric image are distinguished under sideline extensions; no fourth
  intersection, focus or other center is added as an object; zero triples rejected
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §9.1 example 1 and §11.3.1 printed
  109 and 133 PDF 117 and 141 PASSAGES
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-14
- PROJECT 方法目录·Method Catalog, R6-v0.1@2026-12-07 B3-M-06
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-70, B3-DM-71／SYMBOLIC_CERTIFICATE B3-DM-70, B3-DM-71
- 本地有限精确复算 B3-DM-70, B3-DM-71／FINITE_COMPUTED local B3-DM-70, B3-DM-71
- 项目内一般证明见 B3-THM-14／PROVED_HERE general statement in B3-THM-14
dependencies:
- B3-THM-14
- B3-M-06
- T03-O10
- T02-O05
dedup_key: (circumscribed conic; fixed centroid-centered circumellipse with quadratic xy+yz+zx; reference ABC; none beyond
  the reference triangle ABC; nondegenerate reference; nonzero homogeneous triples; isotomic correspondence additionally observes
  the principal domain xyz≠0 and separately listed extensions)
verification:
- B3-DM-70
- B3-DM-71
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T06-O02｜Steiner inellipse｜B3-R7-C067

```yaml
id: T06-O02
kind: OBJECT
status: ACTIVE
title_zh: Steiner 内切椭圆
title_en: Steiner inellipse
aliases:
- Steiner in-ellipse
- Steiner ellipse (inscribed)
sector: T06
definition: '对象类型：内切圆锥曲线；构造步骤：取与三边线分别在三个中点相切、中心为 G 的椭圆；冻结方程作为该构造的坐标表示；坐标表示：E_I:x²+y²+z²-2xy-2yz-2zx=0，即 ∑cyc(x²-2yz)=0；中点
  0:1:1,1:0:1,1:1:0 满足方程；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T06-O01、T04-O01；主／别名裁决：NEW／Object type: inscribed conic; construction:
  take the ellipse tangent to the three sidelines at their midpoints and centered at G; the frozen equation is its coordinate
  representation; coordinate representation: E_I:x²+y²+z²-2xy-2yz-2zx=0, equivalently ∑cyc(x²-2yz)=0; the midpoints 0:1:1,1:0:1,1:1:0
  satisfy it; parameters and branches: none beyond the reference triangle ABC; related objects: T06-O01, T04-O01; principal/alias
  decision: NEW'
domain: 非退化参照三角形；齐次坐标三元组非零；切线和中心性质按明示来源与项目证明分账／nondegenerate reference; nonzero homogeneous triples; tangent and center properties
  are separated into identified source and project-proof evidence
degeneracy: 等腰、等边和直角不改变非零二次接口；边上其他点不因代入方便而自动成为切点；不与外接椭圆合并；零三元组拒绝／isosceles, equilateral and right inputs do not change the
  nonzero quadratic interface; another sideline point is not declared a tangency merely by substitution; it is not merged
  with the circumellipse; zero triples rejected
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §11.3.2 printed 133 PDF 141 PASSAGES
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, R1 §2, v0.1@2026-12-07 T06 Steiner inellipse seed
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-68, B3-DM-71／SYMBOLIC_CERTIFICATE B3-DM-68, B3-DM-71
- 本地有限精确复算 B3-DM-68, B3-DM-71／FINITE_COMPUTED local B3-DM-68, B3-DM-71
dependencies:
- B3-AX-03
- T04-O01
- T02-O05
dedup_key: (inscribed conic; fixed centroid-centered inellipse tangent at the three side midpoints; reference ABC; none beyond
  the reference triangle ABC; nondegenerate reference; nonzero homogeneous triples; tangent and center properties are separated
  into identified source and project-proof evidence)
verification:
- B3-DM-68
- B3-DM-71
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T06-O03｜Kiepert hyperbola｜B3-R7-C068

```yaml
id: T06-O03
kind: OBJECT
status: ACTIVE
title_zh: Kiepert 双曲线
title_en: Kiepert hyperbola
aliases:
- Kiepert rectangular circum-hyperbola
- Kiepert conic
sector: T06
definition: '对象类型：外接圆锥曲线与参数像接口；构造步骤：以 Kiepert 构造的透视中心轨迹为几何来源，并用冻结二次式表示其非退化曲线；代数零集与参数像分开；坐标表示：H_K:(b²-c²)yz+(c²-a²)zx+(a²-b²)xy=0；Kiepert
  参数代入按 B3-THM-17；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T04-O10、T02-O29、T06-O04；主／别名裁决：NEW／Object type: circumconic and parametric-image
  interface; construction: use the locus of perspectors of Kiepert constructions as the geometric source and the frozen quadratic
  for its nondegenerate curve; keep algebraic zero set and parametric image separate; coordinate representation: H_K:(b²-c²)yz+(c²-a²)zx+(a²-b²)xy=0;
  substitution of Kiepert parameters follows B3-THM-17; parameters and branches: none beyond the reference triangle ABC; related
  objects: T04-O10, T02-O29, T06-O04; principal/alias decision: NEW'
domain: 非退化参照三角形；作为双曲线要求非零且非分裂的已证曲线分支；形式接口先要求系数三元组非零；参数端点另按 D_K 检查／nondegenerate reference; as a hyperbola it requires the
  proved nonzero nonsplit curve branch; the formal interface first requires a nonzero coefficient triple; parameter endpoints
  are separately checked by D_K
degeneracy: b=c 且非等边时分解为 (c²-a²)x(z-y)=0，参数像只在 y=z；等边时方程恒等零而合法参数代表元仅 G，拒绝称为全平面轨迹；不并入额外边线支／for b=c and non-equilateral input
  it factors as (c²-a²)x(z-y)=0 and the parametric image lies only on y=z; in the equilateral case the form is identically
  zero while the only legal parameter representative is G, so an all-plane locus is rejected; no extra sideline branch is
  included
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §10.4.1 and §11.3.3 printed 122–123
  and 133 PDF 130–131 and 141 PASSAGES
- PROJECT 核心定理 I—III·Core Theorems I—III, R3—R5-v0.1@2026-12-07 B3-THM-17
- PROJECT 方法目录·Method Catalog, R6-v0.1@2026-12-07 B3-M-06
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-69, B3-DM-71／SYMBOLIC_CERTIFICATE B3-DM-69, B3-DM-71
- 本地有限精确复算 B3-DM-69, B3-DM-71／FINITE_COMPUTED local B3-DM-69, B3-DM-71
- 项目内一般证明见 B3-THM-17／PROVED_HERE general statement in B3-THM-17
dependencies:
- B3-THM-17
- B3-M-06
- T04-O10
- T02-O29
dedup_key: (circumconic and parametric-image interface; Kiepert-perspector circumconic with alternating squared-side quadratic
  and parameter branch; reference ABC; none beyond the reference triangle ABC; nondegenerate reference; as a hyperbola it
  requires the proved nonzero nonsplit curve branch; the formal interface first requires a nonzero coefficient triple; parameter
  endpoints are separately checked by D_K)
verification:
- B3-DM-69
- B3-DM-71
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T06-O04｜General circumconic interface｜B3-R7-C069

```yaml
id: T06-O04
kind: OBJECT
status: ACTIVE
title_zh: 一般外接圆锥曲线接口
title_en: General circumconic interface
aliases:
- circumconic interface
- 外接圆锥曲线代入接口
sector: T06
definition: '对象类型：有限参数圆锥曲线接口；构造步骤：用三个齐次系数指定过 A,B,C 的二次零集，并在主等角域内把它与一条直线的等角变换对应；不建立全部分类；坐标表示：C_(p,q,r):pyz+qzx+rxy=0；对应直线 L:p
  x/a²+q y/b²+r z/c²=0；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T05-O01、T06-O01、T06-O03；主／别名裁决：NEW／Object type: finite-parameter conic
  interface; construction: specify a quadratic zero set through A,B,C by three homogeneous coefficients and, on the principal
  isogonal domain, relate it to the isogonal transform of a line; no complete classification is built; coordinate representation:
  C_(p,q,r):pyz+qzx+rxy=0; corresponding line L:p x/a²+q y/b²+r z/c²=0; parameters and branches: none beyond the reference
  triangle ABC; related objects: T05-O01, T06-O01, T06-O03; principal/alias decision: NEW'
domain: (p,q,r)≠(0,0,0)，输入坐标三元组非零；等角代入守 xyz≠0 主域与另列扩展；实际非退化曲线类型须另证／(p,q,r)≠(0,0,0) and input coordinate triples nonzero; isogonal
  substitution observes the principal domain xyz≠0 and separate extensions; actual nondegenerate conic type requires separate
  proof
degeneracy: 零系数三元组拒绝；非零三元组不自动保证非分裂或非退化；等腰、等边和直角按具体 p,q,r 计算；零分母与第四交点公式不未经检查使用；Feuerbach 双曲线不在本轮／zero coefficient triple rejected;
  a nonzero triple does not automatically prove nonsplitting or nondegeneracy; isosceles, equilateral and right cases are
  computed for the specific p,q,r; zero denominators and fourth-intersection formulas are not used unchecked; the Feuerbach
  hyperbola is outside this round
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §9.1 printed 109–110 PDF 117–118
  PASSAGES
- PROJECT 方法目录·Method Catalog, R6-v0.1@2026-12-07 B3-M-06
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-70, B3-DM-71／SYMBOLIC_CERTIFICATE B3-DM-70, B3-DM-71
- 本地有限精确复算 B3-DM-70, B3-DM-71／FINITE_COMPUTED local B3-DM-70, B3-DM-71
dependencies:
- B3-M-06
- B3-THM-13
- T05-O01
- T03-O01
dedup_key: (finite-parameter conic interface; three-coefficient quadratic interface constrained to pass through the reference
  vertices; reference ABC; none beyond the reference triangle ABC; (p,q,r)≠(0,0,0) and input coordinate triples nonzero; isogonal
  substitution observes the principal domain xyz≠0 and separate extensions; actual nondegenerate conic type requires separate
  proof)
verification:
- B3-DM-70
- B3-DM-71
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

### T07 Constructions and loci

#### T07-O01｜Ruler-and-compass construction｜B3-R7-C070

```yaml
id: T07-O01
kind: OBJECT
status: ACTIVE
title_zh: 尺规构造
title_en: Ruler-and-compass construction
aliases:
- straightedge-and-compass construction
- 有限尺规命令序列
sector: T07
definition: '对象类型：有限构造协议；构造步骤：从已给有限点、直线和圆出发，以连接、作圆、求交等有限命令逐步构造目标；每步先验证前提和交点选择；坐标表示：记录为 (input,command_1,...,command_n,output)；每步附输入对象、确定性分支和合法交点，不以单一坐标式代替协议；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T05-O06、T07-O04、T07-O03；主／别名裁决：NEW／Object type: finite construction protocol; construction: starting from given
  finite points, lines and circles, construct the target by finitely many join, circle and intersection commands; verify premises
  and intersection choices before every step; coordinate representation: record (input,command_1,...,command_n,output); each
  step carries input objects, a deterministic branch and legal intersections rather than replacing the protocol by one coordinate
  formula; parameters and branches: none beyond the reference triangle ABC; related objects: T05-O06, T07-O04, T07-O03; principal/alias
  decision: NEW'
domain: 只处理冻结种子所需构造；所有命令在实欧氏模型中有定义，交点分支明示，输出满足目标谓词／only constructions required by frozen seeds; every command is defined in
  the real Euclidean model, intersection branches are explicit, and output satisfies the target predicate
degeneracy: '平行导致所求有限交点不存在、相切导致交点重合、两圆相离无实交点时停止或分案；尺规可构造不等于已证唯一；等腰和等边可能增加重合分支／parallel lines may remove a finite intersection,
  tangency may identify intersections, and disjoint circles may have no real intersection: stop or split; constructibility
  does not prove uniqueness; isosceles and equilateral inputs may add coincident branches'
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §1.2.1 and §2.2.1–§2.2.3 printed
  5 and 17–18 PDF 13 and 25–26 PASSAGES
- PROJECT 方法目录·Method Catalog, R6-v0.1@2026-12-07 B3-M-05
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 本地有限精确复算 B3-DM-72／FINITE_COMPUTED local B3-DM-72
dependencies:
- B3-M-05
- B3-AX-10
dedup_key: (finite construction protocol; finite validity-checked straightedge-and-compass command sequence for a frozen target;
  reference ABC; none beyond the reference triangle ABC; only constructions required by frozen seeds; every command is defined
  in the real Euclidean model, intersection branches are explicit, and output satisfies the target predicate)
verification:
- B3-DM-72
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T07-O02｜Inversion｜B3-R7-C071

```yaml
id: T07-O02
kind: OBJECT
status: ACTIVE
title_zh: 反演
title_en: Inversion
aliases:
- circle inversion
- 反演变换
sector: T07
definition: '对象类型：以圆为参数的点变换接口；构造步骤：指定反演中心 O 和正半径 k，对 X≠O 在射线 OX 上取 X''，使 OX·OX''=k²（有向射线意义）；坐标表示：I_(O,k)(X)=O+k²(X-O)/|X-O|²；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T01-O06、T07-O01、T07-O04；主／别名裁决：NEW／Object type: point-transformation interface parametrized by a circle; construction:
  specify center O and positive radius k; for X≠O take X'' on ray OX with OX·OX''=k² in the positive radial sense; coordinate
  representation: I_(O,k)(X)=O+k²(X-O)/|X-O|²; parameters and branches: none beyond the reference triangle ABC; related objects:
  T01-O06, T07-O01, T07-O04; principal/alias decision: NEW'
domain: 欧氏有限点 X≠O，k>0；反演圆 |X-O|=k 明示；中心点的射影补偿若使用必须另案／Euclidean finite X≠O with k>0; inversion circle |X-O|=k specified; any
  projective compensation at the center is a separate case
degeneracy: X=O 原式零分母并拒绝；反演圆上的点为重不动点；k=0 或负半径不作为通常反演；不未经证明宣称任意曲线仍变为某类曲线／X=O gives a zero denominator and is rejected; points
  on the inversion circle are fixed; k=0 or negative radius is not an ordinary inversion; no arbitrary curve-to-curve assertion
  is made without proof
sources:
- PROJECT 方法目录·Method Catalog, R6-v0.1@2026-12-07 B3-M-04 finite off-center inversion interface
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, R1 §2, v0.1@2026-12-07 T07 inversion seed
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 精确符号证书 B3-DM-72／SYMBOLIC_CERTIFICATE B3-DM-72
- 本地有限精确复算 B3-DM-72／FINITE_COMPUTED local B3-DM-72
dependencies:
- B3-M-04
- B3-AX-01
- T01-O06
dedup_key: (point-transformation interface parametrized by a circle; positive-radius radial reciprocal transformation about
  a fixed finite center; reference ABC; none beyond the reference triangle ABC; Euclidean finite X≠O with k>0; inversion circle
  |X-O|=k specified; any projective compensation at the center is a separate case)
verification:
- B3-DM-72
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T07-O03｜Locus｜B3-R7-C072

```yaml
id: T07-O03
kind: OBJECT
status: ACTIVE
title_zh: 轨迹
title_en: Locus
aliases:
- locus interface
- 点集轨迹接口
sector: T07
definition: '对象类型：带双向覆盖证明的点集接口；构造步骤：把满足给定谓词的合法点组成集合；若宣称等于某几何图形，必须分别证明集合包含与反向覆盖；坐标表示：L={X∈D:Φ(X)=0}；若 D 中坐标和、分母或参数分支受限，全部写入
  D；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T06-O03、T07-O04；主／别名裁决：NEW／Object type: point-set interface with two-way coverage proof; construction:
  form the set of legal points satisfying a stated predicate; to identify it with a geometric figure, prove both inclusion
  and reverse coverage; coordinate representation: L={X∈D:Φ(X)=0}; all coordinate-sum, denominator and parameter-branch restrictions
  are written into D; parameters and branches: none beyond the reference triangle ABC; related objects: T06-O03, T07-O04;
  principal/alias decision: NEW'
domain: 谓词 Φ 与定义域 D 明确；正向代入和反向恢复分别有据；只处理冻结种子所需轨迹／predicate Φ and domain D explicit; forward substitution and backward recovery
  separately justified; only loci required by frozen seeds
degeneracy: 空集、单点、有限并集或全平面不得未经分类称为线、圆或圆锥曲线；零式 0=0 不自动给轨迹；参数像可能小于代数零集／an empty set, singleton, finite union or whole plane
  is not called a line, circle or conic without classification; 0=0 does not automatically give a locus; a parametric image
  may be smaller than the algebraic zero set
sources:
- B3-S01 Paul Yiu, Introduction to the Geometry of the Triangle, Version 13.0411, April 2013 §2.2.1–§2.2.3 printed 17–18 PDF
  25–26 PASSAGES
- PROJECT 方法目录·Method Catalog, R6-v0.1@2026-12-07 B3-M-05 and B3-M-06
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-71, B3-DM-72／SYMBOLIC_CERTIFICATE B3-DM-71, B3-DM-72
- 本地有限精确复算 B3-DM-71, B3-DM-72／FINITE_COMPUTED local B3-DM-71, B3-DM-72
dependencies:
- B3-M-05
- B3-M-06
- B3-AX-10
dedup_key: (point-set interface with two-way coverage proof; domain-restricted point set with explicit forward and backward
  coverage obligations; reference ABC; none beyond the reference triangle ABC; predicate Φ and domain D explicit; forward
  substitution and backward recovery separately justified; only loci required by frozen seeds)
verification:
- B3-DM-71
- B3-DM-72
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T07-O04｜Existence and uniqueness interface｜B3-R7-C073

```yaml
id: T07-O04
kind: OBJECT
status: ACTIVE
title_zh: 存在性／唯一性接口
title_en: Existence and uniqueness interface
aliases:
- existence-uniqueness certificate
- 存在唯一性裁决
sector: T07
definition: '对象类型：构造裁决协议；构造步骤：对目标谓词分别给出存在见证、合法性和任意两个解相同的证明；若解不唯一则列出分支而不强行选定；坐标表示：解集 S={X∈D:Φ(X)}；裁决为 |S|=0、|S|=1 或 |S|>1，并附相应证书；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T07-O01、T07-O03；主／别名裁决：NEW／Object type: construction-decision protocol; construction: for a target predicate separately
  supply an existence witness, legality checks and a proof that any two solutions agree; if nonunique, list branches rather
  than forcing a choice; coordinate representation: solution set S={X∈D:Φ(X)}; decide |S|=0, |S|=1 or |S|>1 with corresponding
  certificates; parameters and branches: none beyond the reference triangle ABC; related objects: T07-O01, T07-O03; principal/alias
  decision: NEW'
domain: 目标谓词、定义域、等价关系和分支规则全部固定；存在与唯一性不得只凭坐标公式或图形外观／target predicate, domain, equivalence relation and branch rules fixed;
  existence and uniqueness cannot rest only on a coordinate formula or visual appearance
degeneracy: 无解、多解、相切重根、平行退化和特殊三角形重合分别记录；重根不重复计数也不自动证明几何唯一；存在见证不代替唯一性／no solution, multiple solutions, tangent repeated roots,
  parallel degeneracy and special-triangle coincidence are separately recorded; a repeated root is neither double-counted
  nor automatic geometric uniqueness; an existence witness does not replace uniqueness
sources:
- PROJECT 方法目录·Method Catalog, R6-v0.1@2026-12-07 B3-M-05
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, R1 §2, v0.1@2026-12-07 T07 existence and uniqueness seed
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 本地有限精确复算 B3-DM-72／FINITE_COMPUTED local B3-DM-72
dependencies:
- B3-M-05
- T07-O01
- T07-O03
dedup_key: (construction-decision protocol; solution-cardinality adjudication with explicit domain and equivalence relation;
  reference ABC; none beyond the reference triangle ABC; target predicate, domain, equivalence relation and branch rules fixed;
  existence and uniqueness cannot rest only on a coordinate formula or visual appearance)
verification:
- B3-DM-72
- B3-DM-73
- B3-DM-74
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

### T08 Databases and machine assistance

#### T08-O01｜ETC correspondence record｜B3-R7-C074

```yaml
id: T08-O01
kind: OBJECT
status: ACTIVE
title_zh: ETC 对应记录
title_en: ETC correspondence record
aliases:
- dated ETC alias record
- 带日期数据库标签
sector: T08
definition: '对象类型：数据库附属记录接口；构造步骤：逐条比较 X(1)—X(18) 的名称、定义段和坐标段与既有主卡；构造、参照角色、参数分支和定义域一致时才附日期别名，不新建几何主卡；坐标表示：ETC 三线 α:β:γ 转为重心
  aα:bβ:cγ；记录格式 (X(n)@2026-12-07,target_card,coordinate_conversion,decision)；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T03-O03、T03-O01；主／别名裁决：NEW／Object
  type: attached database-record interface; construction: compare the name, definition and coordinate passages of each X(1)—X(18)
  with existing principal cards; attach a dated alias only when construction, reference role, parameter branch and domain
  agree, without creating another geometric card; coordinate representation: ETC trilinears α:β:γ convert to barycentrics
  aα:bβ:cγ; record format (X(n)@2026-12-07,target_card,coordinate_conversion,decision); parameters and branches: none beyond
  the reference triangle ABC; related objects: T03-O03, T03-O01; principal/alias decision: NEW'
domain: 仅 B3-S02 的 NOTATION AND COORDINATES 与 X(1)—X(18) 指定段落，访问日期 2026-12-07；长关系表、X(19) 起和其他分页排除／only NOTATION AND COORDINATES
  and the identified X(1)—X(18) passages of B3-S02, accessed 2026-12-07; long relation lists, X(19) onward and other part
  pages are excluded
degeneracy: 坐标相同但构造不同不合并；数据库附加命题不升格为主构造；条目变化不改项目编号；X(9),X(12),X(15),X(16) 无既有主卡时登记排除而非新建；特殊三角形重合不改变对应规则／equal coordinates
  with different constructions do not merge; extra database assertions are not promoted to principal constructions; entry
  changes do not alter project identifiers; X(9),X(12),X(15),X(16) without existing principal cards are excluded rather than
  newly created; special-triangle coincidence does not change the rule
sources:
- B3-S02 Clark Kimberling, ETC Part 1, accessed 2026-12-07, name/definition/coordinate passages only NOTATION AND COORDINATES
  and X(1)—X(18) name/definition/coordinate passages PASSAGES DATABASE_ASSERTION
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, R1 §2, v0.1@2026-12-07 T08 database correspondence seed
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 仅限明示外部段落／STANDARD_EXTERNAL identified passages only
- 精确符号证书 B3-DM-67, B3-DM-73／SYMBOLIC_CERTIFICATE B3-DM-67, B3-DM-73
- 本地有限精确复算 B3-DM-67, B3-DM-73／FINITE_COMPUTED local B3-DM-67, B3-DM-73
- 数据库断言，仅限 X(1)—X(18) 明示条目与访问日期／DATABASE_ASSERTION identified X(1)—X(18) entries and access date only
dependencies:
- B3-CAL-03
- T03-O03
- T03-O01
dedup_key: (attached database-record interface; dated database-to-principal-card correspondence using construction and coordinate
  checks; reference ABC; none beyond the reference triangle ABC; only NOTATION AND COORDINATES and the identified X(1)—X(18)
  passages of B3-S02, accessed 2026-12-07; long relation lists, X(19) onward and other part pages are excluded)
verification:
- B3-DM-67
- B3-DM-73
- B3-DM-74
- B3-DM-75
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T08-O02｜Exact symbolic certificate｜B3-R7-C075

```yaml
id: T08-O02
kind: OBJECT
status: ACTIVE
title_zh: 精确符号证书
title_en: Exact symbolic certificate
aliases:
- symbolic certificate
- 符号恒等式证书
sector: T08
definition: '对象类型：机器辅助证据记录接口；构造步骤：用精确代数表达式记录输入、定义域、待证恒等式、化简步骤和零剩余；预期拒绝必须与输出同时核验；坐标表示：证书格式 (expression,domain,assumptions,residual,expected_rejection)；通过要求
  residual 精确为 0 且拒绝按预期触发；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T08-O03、T08-O04；主／别名裁决：NEW／Object type: machine-assisted evidence-record
  interface; construction: record inputs, domains, target identities, simplification steps and zero residuals using exact
  algebraic expressions; expected rejections are checked alongside outputs; coordinate representation: certificate format
  (expression,domain,assumptions,residual,expected_rejection); passage requires residual exactly zero and every expected rejection
  to trigger; parameters and branches: none beyond the reference triangle ABC; related objects: T08-O03, T08-O04; principal/alias
  decision: NEW'
domain: 所有符号、分支和定义域明示；只使用精确算术；一般证明状态另由证明文本授予／all symbols, branches and domains explicit; exact arithmetic only; general-proof
  status is separately conferred by proof text
degeneracy: 非零剩余、未处理零分母、零三元组或缺失预期拒绝均失败；等腰、等边、直角和参数端点分别计算；符号化简不反向扩大原式定义域／a nonzero residual, untreated zero denominator, zero
  triple or missing expected rejection fails; isosceles, equilateral, right and parameter endpoints are computed separately;
  symbolic simplification does not retroactively enlarge the original domain
sources:
- PROJECT 方法目录·Method Catalog, R6-v0.1@2026-12-07 B3-M-07
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, R1 §2, v0.1@2026-12-07 T08 exact symbolic certificate seed
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 精确符号证书 B3-DM-74／SYMBOLIC_CERTIFICATE B3-DM-74
- 本地有限精确复算 B3-DM-74／FINITE_COMPUTED local B3-DM-74
dependencies:
- B3-M-07
- B3-AX-10
dedup_key: (machine-assisted evidence-record interface; exact-arithmetic residual-and-rejection record with explicit domain;
  reference ABC; none beyond the reference triangle ABC; all symbols, branches and domains explicit; exact arithmetic only;
  general-proof status is separately conferred by proof text)
verification:
- B3-DM-74
- B3-DM-73
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T08-O03｜Finite exact-computation record｜B3-R7-C076

```yaml
id: T08-O03
kind: OBJECT
status: ACTIVE
title_zh: 有限精确验算记录
title_en: Finite exact-computation record
aliases:
- finite computed local record
- 有限计算验证
sector: T08
definition: '对象类型：有限实例证据记录接口；构造步骤：对明示的有限精确输入独立计算坐标、Cartesian 构造、行列式或拒绝行为，保存输入和逐字输出；不枚举无限定义域；坐标表示：记录格式 (test_id,exact_inputs,independent_formulas,exact_outputs,pass_condition)；样本集合必须有限且完整列出；参数与分支：无额外参数；参照三角形为
  ABC；相关对象：T08-O02、T08-O04；主／别名裁决：NEW／Object type: finite-instance evidence-record interface; construction: independently
  compute coordinates, Cartesian constructions, determinants or rejection behavior for stated finite exact inputs, preserving
  inputs and verbatim outputs; no infinite domain is enumerated; coordinate representation: record format (test_id,exact_inputs,independent_formulas,exact_outputs,pass_condition);
  the sample set must be finite and fully listed; parameters and branches: none beyond the reference triangle ABC; related
  objects: T08-O02, T08-O04; principal/alias decision: NEW'
domain: 输入属于相应对象定义域，或明确作为预期拒绝输入；精确数域与独立比较公式固定；有限样本不声称覆盖所有情况／inputs lie in the object domain or are explicitly expected-rejection
  inputs; exact number fields and independent comparison formulas fixed; finite samples do not claim exhaustive coverage
degeneracy: 一般、等腰、等边、直角、边上点、零坐标和、零分母及参数端点按适用性列出；任何预期拒绝未触发即失败；程序无报错不等于通过／general, isosceles, equilateral, right, sideline,
  zero-sum, zero-denominator and parameter-endpoint cases are listed by applicability; any missing expected rejection fails;
  absence of a program error is not a pass
sources:
- PROJECT 方法目录·Method Catalog, R6-v0.1@2026-12-07 B3-M-07
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, R1 §2, v0.1@2026-12-07 §7 finite-computation criterion
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 本地有限精确复算 B3-DM-73, B3-DM-74／FINITE_COMPUTED local B3-DM-73, B3-DM-74
dependencies:
- B3-M-07
- B3-AX-10
- T08-O02
dedup_key: (finite-instance evidence-record interface; fully listed finite exact inputs with independent formulas and expected
  outputs; reference ABC; none beyond the reference triangle ABC; inputs lie in the object domain or are explicitly expected-rejection
  inputs; exact number fields and independent comparison formulas fixed; finite samples do not claim exhaustive coverage)
verification:
- B3-DM-73
- B3-DM-74
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

#### T08-O04｜Numerical-experiment record｜B3-R7-C077

```yaml
id: T08-O04
kind: OBJECT
status: ACTIVE
title_zh: 数值实验记录
title_en: Numerical-experiment record
aliases:
- floating-point experiment
- 数值近零候选记录
sector: T08
definition: '对象类型：非定理证据记录接口；构造步骤：用明示浮点公式、有限样本、容差和候选判则探索规律或寻找反例；近零只形成待精确裁决的候选；坐标表示：记录格式 (samples,float_formula,tolerance,candidate_rule)；|Δhat|<η
  仅输出“数值近零候选”，不输出 Δ=0；参数与分支：无额外参数；参照三角形为 ABC；相关对象：T08-O02、T08-O03；主／别名裁决：NEW／Object type: non-theorem evidence-record interface;
  construction: explore patterns or seek counterexamples with explicit floating-point formulas, finite samples, tolerances
  and candidate rules; near-zero values only form candidates awaiting exact adjudication; coordinate representation: record
  format (samples,float_formula,tolerance,candidate_rule); |Δhat|<η yields only “numerically near-zero candidate”, never Δ=0;
  parameters and branches: none beyond the reference triangle ABC; related objects: T08-O02, T08-O03; principal/alias decision:
  NEW'
domain: 样本有限、浮点参数与容差明确；结论限候选发现、反例搜索或病态诊断；精确结论须另由符号证书或一般证明给出／finite samples with explicit floating-point parameters and tolerance;
  conclusions limited to candidate discovery, counterexample search or conditioning diagnosis; exact conclusions require a
  separate symbolic certificate or general proof
degeneracy: 小剩余不证明恒等式，数值非零不排除精确零；特殊三角形或退化输入的浮点病态须报告；不把数值实验混写为 FINITE_COMPUTED local 精确证据／a small residual does not prove an
  identity and numerical nonzero does not exclude exact zero; floating-point ill-conditioning at special or degenerate inputs
  is reported; numerical experiments are not mislabeled as FINITE_COMPUTED local exact evidence
sources:
- PROJECT 方法目录·Method Catalog, R6-v0.1@2026-12-07 B3-M-08
- PROJECT 语料冻结与卡片规范·Corpus Freeze and Card Schemas, R1 §2, v0.1@2026-12-07 T08 numerical experiment seed
evidence:
- 项目内构造与定义域／DEFINED_HERE construction and domain
- 数值实验，仅产生近零候选／NUMERIC_EXPERIMENT near-zero candidates only
dependencies:
- B3-M-08
- B3-M-07
dedup_key: (non-theorem evidence-record interface; finite floating-point exploration with tolerance and non-exact candidate
  status; reference ABC; none beyond the reference triangle ABC; finite samples with explicit floating-point parameters and
  tolerance; conclusions limited to candidate discovery, counterexample search or conditioning diagnosis; exact conclusions
  require a separate symbolic certificate or general proof)
verification:
- B3-DM-74
- B3-DM-73
non_entailments: 不由有限实例推出一般定理；不扩大冻结语料／no general theorem follows from finite instances; the frozen corpus is not enlarged
revision: R7-v0.1@2026-12-07；NEW，保留追加修订接口／NEW; append-only revision interface retained
```

### 7. R9 Interface and Stop Line

R9 must recheck every seed disposition, all three splits, all twenty-two same-key aliases, all sixteen exclusions against the frozen boundary, dependency-closure termination, actual execution of degeneracy tests, preservation of ETC dates, and resolution of `B3-R7-C119`. While that item remains unresolved, completion of the other cards is not a ground for awarding scoped L1.

This round stops after delivery of the treatise and verification layers and does not enter R8.
