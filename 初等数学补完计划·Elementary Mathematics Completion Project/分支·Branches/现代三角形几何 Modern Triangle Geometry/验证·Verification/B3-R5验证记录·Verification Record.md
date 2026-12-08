# B3 R5 验证记录·Verification Record

## 中文版

### 1. 验收范围与一般证明审读

本记录对应《核心定理 III》v0.1、六张正式定理卡、R5 验算程序和交付验收程序。验收只覆盖本地 R5 正文层与验证层，以及完整还原后的 R1—R5 正典负载；不表示外部独立审稿、GitHub 同步或任何闭合评级。

六张卡的一般证明已逐段复核，状态均为 `PROVED_HERE`。派生构造分别检查行列式、有限性与透视；等角和等截分别用方向反射与射影中点反射证明；Brocard 点由切弦圆和等角关系闭合；Brocard 圆由仿射线性恒等式化为直径式；Kiepert 卡分别证明共点、端点、二次代入、实射影参数覆盖和矩形性。程序验算没有替代这些一般证明。

### 2. 双语、来源和结构验收

| 文档 | 每语编号节 | 每语表格 | 每语公式 | 每语代码块 | 镜像要求 |
|---|---:|---:|---:|---:|---|
| 核心定理 III | 12 | 2 | 430 | 6 | 公式多重集合、表格形状、YAML、编号和证据标记一致 |
| R5 验证记录 | 7 | 4 | 0 | 1 | 标题序列、表格形状、代码、编号和证据标记一致 |

来源只登记实际核读的 `PASSAGES`：Yiu §2.1.1—§2.2.2、§3.2、§3.3、§3.5.2—§3.5.3、§4.4、§4.5.1、§4.6.1、§5.1—§5.2、§6.4、§10.4.1、§11.3.1、§11.3.3 和 §11.3.4 的指定句段，印刷页与 PDF 页序已写入正文。反垂足命名继续保持项目暂用状态；ETC 后续分页、X(19) 起内容和其他网页没有纳入。

### 3. 八组验算与证据分账

| 编号 | 类型 | 实际覆盖 | 对应正文 |
|---|---|---|---|
| B3-DM-45 | `SYMBOLIC_CERTIFICATE` | 派生坐标、透视、中心代表元、垂足与反垂足行列式 | B3-THM-12 |
| B3-DM-46 | `FINITE_COMPUTED local` | 独立垂足与反垂足、外接圆退化、直角和预期拒绝 | B3-THM-12 |
| B3-DM-47 | `SYMBOLIC_CERTIFICATE` 与 `FINITE_COMPUTED local` | 等角对合、内角平分线反射、外接圆与边线例外 | B3-THM-13 |
| B3-DM-48 | `SYMBOLIC_CERTIFICATE` 与 `FINITE_COMPUTED local` | 等截对合、独立中点反射、Steiner 接口和拒绝 | B3-THM-14 |
| B3-DM-49 | `SYMBOLIC_CERTIFICATE` 与 `FINITE_COMPUTED local` | 独立切弦圆、第二交点、六个角和等角关系 | B3-THM-15 |
| B3-DM-50 | `SYMBOLIC_CERTIFICATE` 与 `FINITE_COMPUTED local` | Brocard 圆直径、仿射恒等式、轴和等边点圆 | B3-THM-16 |
| B3-DM-51 | `SYMBOLIC_CERTIFICATE` 与 `FINITE_COMPUTED local` | Kiepert 独立等腰顶点、共点、端点、零三元组和无穷远 perspector | B3-THM-17 |
| B3-DM-52 | `SYMBOLIC_CERTIFICATE` 与 `FINITE_COMPUTED local` | 二次曲线、参数矩阵、垂直渐近方向及等腰／等边分类 | B3-THM-17 |

八组全部从头通过。它们只验证明示恒等式和有限输入，不能反向替代第 1 节所列的一般证明。六卡的 `verification` 与 `evidence` 字段逐卡核对；卡间依赖方向为 15 依赖 13、16 依赖 15、17 依赖 13 与 16，依赖图无环。

### 4. 独立路径与开发纠错

| 项目 | 独立路径或发现的问题 | 处理与残余限制 |
|---|---|---|
| 垂足／反垂足 | 从 Cartesian 正交投影和垂线交点重算，并另取外接圆上的有限非顶点 | 与坐标公式一致；外接圆退化独立出现，不把边上点一概误判为退化 |
| 两种共轭 | 等角用单位方向反射，等截用实际边线迹的中点反射 | 无限输出、边线扩展和顶点零三元组分别拒绝，不作静默延拓 |
| Brocard 圆代入 | 中文初稿曾误写两个 Brocard 点的线性式等于坐标和 | 改为 Gamma 等于坐标和、lambda 乘线性式等于 1，并重做符号与有限直径复核 |
| Brocard 轴定义域 | 初稿以主等角对合证明 O 不等于 K，在直角情形越界；Kiepert 二次像也未先排除等边 | 改为直接比较 Conway 代表元；二次像语句限定非等边，等边点圆和零式另案 |
| 程序开发 | 首次全量运行出现错误的 subs 调用；Kiepert 判别式测试一度漏写齐次参数；整数直接输入曾产生浮点零 | 逐项修正后从第一组完整复跑；入口统一精确化，失败运行均未计为通过 |

### 5. 历史保护与特殊分案复核

| 验收项 | 冻结预期 | 本地结果 |
|---|---|---|
| R5 前历史负载 | 24 份逐字节 SHA256 保护 | 与硬编码基线一致 |
| R5 增量清单 | 清单列 12 条并排除自身；含清单共 13 份 | 路径、大小、哈希和分层一致 |
| 完整还原 | R1—R5 共 29 份正典负载 | 无缓存、无未声明 R6 材料 |
| 共轭与 Brocard 分案 | 顶点拒绝、无限输出、直角切线顶点、等边点圆和轴零式分别处理 | 一般、等腰、等边、直角实例及预期拒绝均通过 |
| Kiepert 分案 | 构造退化、零三元组、无穷远 perspector 和曲线分裂不得混同 | 齐次端点、特殊参数和独立渐近方向均通过 |

### 6. 从头程序输出

```text
PASS B3-DM-45
PASS B3-DM-46
PASS B3-DM-47
PASS B3-DM-48
PASS B3-DM-49
PASS B3-DM-50
PASS B3-DM-51
PASS B3-DM-52
ALL B3-R5 DERIVED CONJUGACY AND PARAMETER CHECKS PASSED (8/8)
SCOPE: exact symbolic certificates and local finite computations only; no closure rating
```

语法解析与从头运行分开执行。交付验收另行检查双语 Pandoc 结构、YAML 必填字段、验证映射、无环依赖、九文档递归链接闭包、清单、缓存排除、24 份历史哈希和 29 份完整还原范围。

### 7. 停止线

R5 只形成派生构造、两种共轭、Brocard 与 Kiepert 的六张定理卡，不创建 R7 对象卡，不展开 R6 方法目录，不启动 ETC 全库抓取，不授予 L1／L2／L3／L4。正文层和验证层两个短路径包必须实际解压、逐字节比较并复跑验收后才算交付完成；完成后停止，不自动进入 R6。

## English Version

### 1. Acceptance Scope and General-Proof Review

This record covers *Core Theorems III* v0.1, six formal theorem cards, the R5 certificate program and the delivery-acceptance program. Acceptance concerns only the local R5 treatise and verification layers and the fully restored R1—R5 canonical payloads; it does not represent external independent review, GitHub synchronization or any closure rating.

Every general proof in the six cards has been reviewed paragraph by paragraph and is marked `PROVED_HERE`. Derived constructions separately check determinants, finiteness and perspectivity. Isogonal and isotomic conjugacies are proved respectively by direction reflection and projective midpoint reflection. The Brocard points are closed by tangent-chord circles and the isogonal relation. The Brocard circle is reduced to diameter form by an affine linear identity. The Kiepert card separately proves concurrence, endpoints, quadratic substitution, real projective parameter coverage and rectangularity. Program computations do not replace these general proofs.

### 2. Bilingual, Source and Structural Acceptance

| Document | Numbered sections per language | Tables per language | Formulas per language | Code blocks per language | Mirror requirement |
|---|---:|---:|---:|---:|---|
| Core Theorems III | 12 | 2 | 430 | 6 | identical formula multisets, table shapes, YAML, identifiers and evidence markers |
| R5 Verification Record | 7 | 4 | 0 | 1 | identical heading sequence, table shapes, code, identifiers and evidence markers |

Only passages actually read are registered as `PASSAGES`: the specified sentences and passages in Yiu §2.1.1—§2.2.2, §3.2, §3.3, §3.5.2—§3.5.3, §4.4, §4.5.1, §4.6.1, §5.1—§5.2, §6.4, §10.4.1, §11.3.1, §11.3.3 and §11.3.4, with printed and PDF positions recorded in the treatise. The antipedal name remains provisional within the project; later ETC pages, X(19) onward and other web pages have not been imported.

### 3. Eight Checks and Evidence Separation

| Identifier | Type | Actual coverage | Treatise location |
|---|---|---|---|
| B3-DM-45 | `SYMBOLIC_CERTIFICATE` | derived coordinates, perspectivity, central representatives, pedal and antipedal determinants | B3-THM-12 |
| B3-DM-46 | `FINITE_COMPUTED local` | independent pedal and antipedal constructions, circumcircle degeneracy, right angles and expected rejections | B3-THM-12 |
| B3-DM-47 | `SYMBOLIC_CERTIFICATE` and `FINITE_COMPUTED local` | isogonal involution, internal-bisector reflection, circumcircle and sideline exceptions | B3-THM-13 |
| B3-DM-48 | `SYMBOLIC_CERTIFICATE` and `FINITE_COMPUTED local` | isotomic involution, independent midpoint reflection, Steiner interface and rejection | B3-THM-14 |
| B3-DM-49 | `SYMBOLIC_CERTIFICATE` and `FINITE_COMPUTED local` | independent tangent-chord circles, second intersections, six angles and the isogonal relation | B3-THM-15 |
| B3-DM-50 | `SYMBOLIC_CERTIFICATE` and `FINITE_COMPUTED local` | Brocard diameter, affine identity, axis and equilateral point circle | B3-THM-16 |
| B3-DM-51 | `SYMBOLIC_CERTIFICATE` and `FINITE_COMPUTED local` | independent Kiepert isosceles apices, concurrence, endpoints, zero triples and infinite perspectors | B3-THM-17 |
| B3-DM-52 | `SYMBOLIC_CERTIFICATE` and `FINITE_COMPUTED local` | conic, parameter matrix, perpendicular asymptotic directions and isosceles/equilateral classification | B3-THM-17 |

All eight checks passed in a fresh run. They verify only the stated identities and finite inputs and cannot retroactively replace the general proofs itemized in Section 1. Each card's `verification` and `evidence` fields are checked individually. The inter-card edges are 15 to 13, 16 to 15, and 17 to 13 and 16; the dependency graph is acyclic.

### 4. Independent Paths and Development Corrections

| Item | Independent path or issue found | Resolution and residual restriction |
|---|---|---|
| pedal / antipedal | recomputed from Cartesian orthogonal projections and perpendicular-line intersections, with an additional finite nonvertex on the circumcircle | agreement with the coordinate formulas; circumcircle degeneracy appears independently, and sideline points are not indiscriminately misclassified as degenerate |
| both conjugacies | unit-direction reflection for isogonal conjugacy and actual midpoint reflection of sideline traces for isotomic conjugacy | infinite outputs, sideline extensions and vertex zero triples are separately rejected without silent extension |
| Brocard circle substitution | the Chinese draft incorrectly equated the linear form at the two Brocard points with the coordinate sum | corrected to Gamma equal to the coordinate sum and lambda times the linear form equal to 1, followed by fresh symbolic and finite diameter checks |
| Brocard-axis domain | the draft used the principal isogonal involution to prove O unequal to K, crossing the right-triangle domain; the Kiepert quadratic image also lacked an equilateral exclusion | replaced by direct comparison of Conway representatives; the quadratic-image statement is restricted to non-equilateral triangles, with the point circle and zero form separate |
| program development | the first full run used an erroneous subs call; the Kiepert discriminant test initially omitted a homogeneous parameter; direct integer input once produced floating-point zero | each issue was corrected before a complete rerun from the first check; inputs are uniformly made exact, and no failed run was counted as a pass |

### 5. History Protection and Special-Case Review

| Acceptance item | Frozen expectation | Local result |
|---|---|---|
| pre-R5 historical payloads | 24 files protected by byte-for-byte SHA256 | agreement with the hard-coded baseline |
| R5 incremental manifest | 12 listed entries excluding itself; 13 payloads including the manifest | paths, sizes, hashes and layers agree |
| complete restoration | 29 canonical payloads across R1—R5 | no caches and no undeclared R6 material |
| conjugacy and Brocard cases | vertex rejection, infinite output, right tangential vertices, equilateral point circle and zero axis form treated separately | general, isosceles, equilateral and right instances and expected rejections pass |
| Kiepert cases | construction degeneracy, zero triples, infinite perspectors and curve splitting are not conflated | homogeneous endpoints, special parameters and independent asymptotic directions pass |

### 6. Fresh Program Output

```text
PASS B3-DM-45
PASS B3-DM-46
PASS B3-DM-47
PASS B3-DM-48
PASS B3-DM-49
PASS B3-DM-50
PASS B3-DM-51
PASS B3-DM-52
ALL B3-R5 DERIVED CONJUGACY AND PARAMETER CHECKS PASSED (8/8)
SCOPE: exact symbolic certificates and local finite computations only; no closure rating
```

Syntax parsing and fresh execution are separate. Delivery acceptance additionally checks bilingual Pandoc structure, required YAML fields, verification mappings, acyclic dependencies, the nine-document recursive link closure, manifest, cache exclusion, 24 historical hashes and the 29-payload restored scope.

### 7. Stopping Line

R5 forms only six theorem cards on derived constructions, two conjugacies, Brocard and Kiepert structures. It creates no R7 object cards, develops no R6 method catalogue, starts no whole-ETC crawl and awards no L1/L2/L3/L4. The two short-path treatise and verification archives must actually be extracted, compared byte for byte and re-accepted before delivery is complete; the round then stops and does not automatically enter R6.
