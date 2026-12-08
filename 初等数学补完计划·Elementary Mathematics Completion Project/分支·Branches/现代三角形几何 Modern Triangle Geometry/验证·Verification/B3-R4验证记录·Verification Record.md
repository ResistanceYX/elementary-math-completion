# B3 R4 验证记录·Verification Record

## 中文版

### 1. 验收范围与一般证明审读

本记录对应《核心定理 II》v0.1、四张正式定理卡、R4 验算程序和交付验收程序。验收只覆盖本地 R4 正文层与验证层，以及完整还原后的 R1—R4 正典负载；不表示外部独立审稿、GitHub 同步或任何闭合评级。

一般证明已逐段复核，状态均为 `PROVED_HERE`。Gergonne 与 Nagel 的关键步骤是正切线长、Ceva 乘积和迹坐标识别；Lemoine 的关键步骤是中线反射的面积正弦分比、垂足坐标和、三式系数系统及严格为正的秩子式；Feuerbach 的关键步骤是两组圆心距恒等式、Euler 不等式等号条件、内外切判据、接触点截面公式和非等边坐标代表元。Feuerbach 已形成完整证明，没有以有限相切实例代替，也没有静默推给 R9。

### 2. 双语、来源和结构验收

| 文档 | 每语编号节 | 每语表格 | 每语公式 | 每语代码块 | 镜像要求 |
|---|---:|---:|---:|---:|---|
| 核心定理 II | 10 | 4 | 338 | 4 | 公式多重集合、表格形状、YAML、编号和证据标记一致 |
| R4 验证记录 | 7 | 4 | 0 | 1 | 标题序列、表格形状、代码、编号和证据标记一致 |

来源只登记实际核读的 `PASSAGES`：Yiu §3.4.1、§1.2.2 练习 5、§7.3.3、§3.2.2、§5.1、§5.1.1、§4.6.2、§6.2—§6.3 和 §6.4 练习 3，印刷页与 PDF 页序已写入正文。没有把 §3.5.5 的另一 Nagel 定理混入 Nagel 点卡，也没有把 ETC 检索、后续分页或 X(19) 起内容纳入。

### 3. 八组验算与证据分账

| 编号 | 类型 | 实际覆盖 | 对应正文 |
|---|---|---|---|
| B3-DM-37 | `SYMBOLIC_CERTIFICATE` 与 `FINITE_COMPUTED local` | 齐次性、镜像、循环接口、坐标和及六个经典中心的独立构造 | 引理 3.1—3.2 |
| B3-DM-38 | `SYMBOLIC_CERTIFICATE` | Gergonne 正切线长、Ceva 乘积、迹和坐标和 | B3-THM-08 |
| B3-DM-39 | `FINITE_COMPUTED local` | 一般、等腰、等边、直角的内心垂足与共点交线 | B3-THM-08 |
| B3-DM-40 | `SYMBOLIC_CERTIFICATE` 与 `FINITE_COMPUTED local` | Nagel 分比及三个旁心、对应切点和共点的独立构造 | B3-THM-09 |
| B3-DM-41 | `SYMBOLIC_CERTIFICATE` 与 `FINITE_COMPUTED local` | symmedian 迹、反射方向、边线交点和平方分比 | B3-THM-10 |
| B3-DM-42 | `SYMBOLIC_CERTIFICATE` 与 `FINITE_COMPUTED local` | 垂足坐标和、系数行列式、秩子式及独立垂足重心 | B3-THM-10 |
| B3-DM-43 | `SYMBOLIC_CERTIFICATE` | 两组圆心距、Euler 恒等式、坐标代表元和截面关系 | B3-THM-11 |
| B3-DM-44 | `FINITE_COMPUTED local` | 四个圆的距离与切点、特殊三角形、零三元组和退化拒绝 | B3-THM-11 |

八组全部从头通过。它们只验证明示恒等式和有限输入，不能反向替代第 1 节所列的一般证明。四张卡的 `verification` 与 `evidence` 字段逐卡核对，卡片之间没有依赖边，依赖图无环。

### 4. 独立路径与开发纠错

| 项目 | 独立路径或发现的问题 | 处理与残余限制 |
|---|---|---|
| 经典中心 | 外心由垂直平分线方程、垂心由两条高线、内心和旁心由角平分线交点、Spieker 由中点三角形内心重算 | 与坐标台账逐点一致；仍是有限独立构造，不是外部审稿 |
| Gergonne／Nagel | 从内心或旁心作边线正交投影，再求顶点—切点线交点 | 不直接以待证共点坐标作为构造输入 |
| Lemoine | 独立反射中线方向并求边线交点；另从 Cartesian 垂足计算三点重心 | 一般秩证明与有限构造分账 |
| Feuerbach 代表元 | 初稿曾混用相差整体因子 2 的九点中心代表元 | 齐次对象未变，但坐标和和线性关系已统一为代表元后重做双语镜像与符号证书 |
| Lemoine 程序 | 第一次第五组运行误用循环外的符号 K，有限比较失败 | 改为代入当前边长后从第一组完整复跑；失败运行未计为通过 |

### 5. 历史保护与 Feuerbach 退化复核

| 验收项 | 冻结预期 | 本地结果 |
|---|---|---|
| R4 前历史负载 | 19 份逐字节 SHA256 保护 | 与硬编码基线一致 |
| R4 增量清单 | 清单列 11 条并排除自身；含清单共 12 份 | 路径、大小、哈希和分层一致 |
| 完整还原 | R1—R4 共 24 份正典负载 | 无缓存、无未声明 R5 材料 |
| 等边 Feuerbach 分案 | 内切圆与九点圆重合；坐标原式为零并拒绝；三个旁切圆仍外切 | 独立构造和预期拒绝均通过 |
| 其他特殊分案 | 非等边等腰有唯一切点；直角公式不退化；退化三角形拒绝 | 一般、等腰、等边、直角实例均通过 |

### 6. 从头程序输出

```text
PASS B3-DM-37
PASS B3-DM-38
PASS B3-DM-39
PASS B3-DM-40
PASS B3-DM-41
PASS B3-DM-42
PASS B3-DM-43
PASS B3-DM-44
ALL B3-R4 CENTER AND TANGENCY CHECKS PASSED (8/8)
SCOPE: SYMBOLIC_CERTIFICATE and FINITE_COMPUTED local; general proofs remain in Core Theorems II; no closure level is claimed
```

语法解析与从头运行分开执行。交付验收另行检查双语 Pandoc 结构、YAML 必填字段、验证映射、无环依赖、八文档递归链接闭包、清单、缓存排除、19 份历史哈希和 24 份完整还原范围。

### 7. 停止线

R4 只形成坐标中心与四张经典关系定理卡，不创建 R7 对象卡，不展开 R5 派生构造与共轭正文，不启动 ETC 全库抓取，不授予 L1／L2／L3／L4。正文层和验证层两个短路径包必须实际解压、逐字节比较并复跑验收后才算交付完成；完成后停止，不自动进入 R5。

## English Version

### 1. Acceptance Scope and General-Proof Review

This record covers *Core Theorems II* v0.1, four formal theorem cards, the R4 certificate program and the delivery-acceptance program. Acceptance concerns only the local R4 treatise and verification layers and the fully restored R1—R4 canonical payloads; it does not represent external independent review, GitHub synchronization or any closure rating.

Every general proof has been reviewed paragraph by paragraph and is marked `PROVED_HERE`. The essential Gergonne and Nagel steps are positive tangent lengths, the Ceva product and trace-coordinate identification. The essential Lemoine steps are the area-sine ratio for a reflected median, pedal coordinate sums, the three-equation coefficient system and its strictly positive rank minor. The essential Feuerbach steps are the two center-distance identities, the equality condition in Euler's inequality, the internal/external tangency criteria, the contact section formula and the non-equilateral coordinate representative. Feuerbach now has a complete proof: no finite tangency instance substitutes for it, and it has not been silently deferred to R9.

### 2. Bilingual, Source and Structural Acceptance

| Document | Numbered sections per language | Tables per language | Formulas per language | Code blocks per language | Mirror requirement |
|---|---:|---:|---:|---:|---|
| Core Theorems II | 10 | 4 | 338 | 4 | identical formula multisets, table shapes, YAML, identifiers and evidence markers |
| R4 Verification Record | 7 | 4 | 0 | 1 | identical heading sequence, table shapes, code, identifiers and evidence markers |

Only passages actually read are registered as `PASSAGES`: Yiu §3.4.1, §1.2.2 Exercise 5, §7.3.3, §3.2.2, §5.1, §5.1.1, §4.6.2, §6.2—§6.3 and §6.4 Exercise 3, with printed and PDF positions recorded in the treatise. The different Nagel theorem in §3.5.5 is not mixed into the Nagel-point card, and neither ETC searches nor later pages or X(19) onward have been imported.

### 3. Eight Checks and Evidence Separation

| Identifier | Type | Actual coverage | Treatise location |
|---|---|---|---|
| B3-DM-37 | `SYMBOLIC_CERTIFICATE` and `FINITE_COMPUTED local` | homogeneity, mirror and cyclic interfaces, coordinate sums and six independent classical-center constructions | Lemmas 3.1—3.2 |
| B3-DM-38 | `SYMBOLIC_CERTIFICATE` | Gergonne positive tangent lengths, Ceva product, traces and coordinate sum | B3-THM-08 |
| B3-DM-39 | `FINITE_COMPUTED local` | general, isosceles, equilateral and right incenter pedals and cevian intersections | B3-THM-08 |
| B3-DM-40 | `SYMBOLIC_CERTIFICATE` and `FINITE_COMPUTED local` | Nagel ratios and independent construction of three excenters, corresponding contacts and concurrence | B3-THM-09 |
| B3-DM-41 | `SYMBOLIC_CERTIFICATE` and `FINITE_COMPUTED local` | symmedian traces, reflected directions, sideline intersections and squared ratios | B3-THM-10 |
| B3-DM-42 | `SYMBOLIC_CERTIFICATE` and `FINITE_COMPUTED local` | pedal coordinate sums, coefficient determinant, rank minor and independent pedal centroids | B3-THM-10 |
| B3-DM-43 | `SYMBOLIC_CERTIFICATE` | two center-distance identities, Euler identity, coordinate representative and section relation | B3-THM-11 |
| B3-DM-44 | `FINITE_COMPUTED local` | distances and contacts for four circles, special triangles, zero-triple and degeneracy rejection | B3-THM-11 |

All eight checks passed in a fresh run. They verify only the stated identities and finite inputs and cannot retroactively replace the general proofs itemized in Section 1. Each card's `verification` and `evidence` fields are checked individually. There are no dependency edges among the cards, and the dependency graph is acyclic.

### 4. Independent Paths and Development Corrections

| Item | Independent path or issue found | Resolution and residual restriction |
|---|---|---|
| classical centers | circumcenter from perpendicular-bisector equations, orthocenter from two altitudes, incenter and excenters from angle-bisector intersections, and Spieker from the medial-triangle incenter | point-by-point agreement with the coordinate ledger; still finite independent construction, not external review |
| Gergonne / Nagel | orthogonal projections from the incenter or excenters to the sidelines, followed by vertex–contact line intersections | the target concurrence coordinates are not directly used as construction inputs |
| Lemoine | independently reflected median directions and sideline intersections, plus Cartesian pedal-triple centroids | general rank proof and finite construction remain separate |
| Feuerbach representative | the first draft mixed nine-point-center representatives differing by an overall factor of 2 | the projective object was unchanged, but coordinate sums and linear relations were unified to one representative before repeating bilingual and symbolic checks |
| Lemoine program | the first fifth-check run used the symbolic K outside the loop, causing finite comparison to fail | current side lengths are now substituted, followed by a complete rerun from the first check; the failed run was not counted as a pass |

### 5. History Protection and Feuerbach Degeneracy Review

| Acceptance item | Frozen expectation | Local result |
|---|---|---|
| pre-R4 historical payloads | 19 files protected by byte-for-byte SHA256 | agreement with the hard-coded baseline |
| R4 incremental manifest | 11 listed entries excluding itself; 12 payloads including the manifest | paths, sizes, hashes and layers agree |
| complete restoration | 24 canonical payloads across R1—R4 | no caches and no undeclared R5 material |
| equilateral Feuerbach case | incircle equals nine-point circle; original coordinate triple vanishes and is rejected; all three excircles remain externally tangent | independent constructions and expected rejection pass |
| other special cases | unique contact for non-equilateral isosceles triangles; right-triangle formulas do not degenerate; degenerate triangles rejected | general, isosceles, equilateral and right instances pass |

### 6. Fresh Program Output

```text
PASS B3-DM-37
PASS B3-DM-38
PASS B3-DM-39
PASS B3-DM-40
PASS B3-DM-41
PASS B3-DM-42
PASS B3-DM-43
PASS B3-DM-44
ALL B3-R4 CENTER AND TANGENCY CHECKS PASSED (8/8)
SCOPE: SYMBOLIC_CERTIFICATE and FINITE_COMPUTED local; general proofs remain in Core Theorems II; no closure level is claimed
```

Syntax parsing and fresh execution are separate. Delivery acceptance additionally checks bilingual Pandoc structure, required YAML fields, verification mappings, acyclic dependencies, the eight-document recursive link closure, manifest, cache exclusion, 19 historical hashes and the 24-payload restored scope.

### 7. Stopping Line

R4 forms only the coordinate-center ledger and four classical-relation theorem cards. It creates no R7 object cards, develops no R5 derived-construction or conjugacy treatise, starts no whole-ETC crawl and awards no L1/L2/L3/L4. The two short-path treatise and verification archives must actually be extracted, compared byte for byte and re-accepted before delivery is complete; the round then stops and does not automatically enter R5.
