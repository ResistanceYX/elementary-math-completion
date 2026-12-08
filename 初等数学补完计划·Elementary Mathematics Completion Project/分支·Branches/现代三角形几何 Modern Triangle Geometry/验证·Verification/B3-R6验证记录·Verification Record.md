# B3 R6 验证记录·Verification Record

## 中文版

### 1. 验收范围与一般证明审读

本记录对应《方法目录》v0.1、八张正式方法卡、R6 方法与失效证书和交付验收程序。验收只覆盖本地 R6 正文层与验证层，以及完整还原后的 R1—R6 正典负载；不表示外部独立审稿、GitHub 同步或任何闭合评级。

三项前置引理和各卡新增一般命题已逐段复核。复数对只用有限有序对算术；中心外反演分别证明对合、径向距离和距离律；外接圆锥曲线代入保留公共因子并排除零线系数。向量长度恒等式、九点中心、九点圆中点轨迹、Steiner 主定义域双向对应和 Kiepert 等腰分裂均有正文证明。数值实验只发现候选，精确结论另由定理或零剩余裁决。

### 2. 双语、来源和结构验收

| 文档 | 每语编号节 | 每语表格 | 每语公式 | 每语代码块 | 镜像要求 |
|---|---:|---:|---:|---:|---|
| 方法目录 | 12 | 4 | 303 | 8 | 公式多重集合、表格形状、YAML、编号和证据标记一致 |
| R6 验证记录 | 7 | 4 | 0 | 1 | 标题序列、表格形状、代码、编号和证据标记一致 |

唯一外部生成来源仍为 `B3-S01`，冻结 PDF 的 SHA256 已重新核验为 `3fd970c3a7cabb180fd187df466f7463164e7a1746aae28e646eaaaaa20215fa`。只登记实际核读的 `PASSAGES`；复数对、反演、机器审计与数值协议均为项目内定义或证明。M01 的 Ceva、Menelaus、圆幂和根轴直接依赖已全部登记，卡间方法边只有 07 到 02、08 到 07。

### 3. 八组验算与证据分账

| 编号 | 类型 | 实际覆盖 | 对应方法卡 |
|---|---|---|---|
| B3-DM-53 | `SYMBOLIC_CERTIFICATE` 与 `FINITE_COMPUTED local` | 根轴投影、两个有限算例、同心不等半径和重合圆拒绝 | B3-M-01 |
| B3-DM-54 | `SYMBOLIC_CERTIFICATE` 与 `FINITE_COMPUTED local` | 迹恢复、共点行列式、合法边上点、零三元组和零坐标和拒绝 | B3-M-02 |
| B3-DM-55 | `SYMBOLIC_CERTIFICATE` 与 `FINITE_COMPUTED local` | OH 平方恒等式、复数对乘法模恒等式和零分母拒绝 | B3-M-03 |
| B3-DM-56 | `SYMBOLIC_CERTIFICATE` 与 `FINITE_COMPUTED local` | 位似中心、反演对合、距离律、不动圆及零值／负值／中心拒绝 | B3-M-04 |
| B3-DM-57 | `SYMBOLIC_CERTIFICATE` 与 `FINITE_COMPUTED local` | 一般、直角、等边作图输出和中点轨迹反向恢复 | B3-M-05 |
| B3-DM-58 | `SYMBOLIC_CERTIFICATE` | 等角代入、Steiner 正向代入与反向坐标和、等腰分裂和零式拒绝 | B3-M-06 |
| B3-DM-59 | `SYMBOLIC_CERTIFICATE` 与 `FINITE_COMPUTED local` | 等角对合叉积、精确输入、非零剩余和预期拒绝 | B3-M-07 |
| B3-DM-60 | `NUMERIC_EXPERIMENT`、`SYMBOLIC_CERTIFICATE` 与 `FINITE_COMPUTED local` | 浮点候选、精确 Simson 退化及近零非零反例 | B3-M-08 |

八组全部从头通过。语法解析和从头执行分开验收；程序无报错不单独构成通过。精确证书、指定有限输入重算和浮点候选分别记账，任何一层都没有替代第 1 节的一般证明。

### 4. 独立路径与终审纠错

| 项目 | 发现的问题或独立路径 | 处理与残余限制 |
|---|---|---|
| 双语镜像 | 初稿英文多一个独立行内 P，公式多重集合不镜像 | 中文轨迹标题补出同一变元；终检两语各 303 个公式且多重集合一致 |
| Steiner 反向对应 | 初稿把坐标和与椭圆二次型的主客体写反 | 改为像点坐标和等于原像点的椭圆二次型，并加入精确恒等式证书 |
| 中点轨迹 | 初稿把位似比为 2 下的像误称为原像 | 改为像；正向代入和反向恢复仍分别成立 |
| 外接圆锥曲线 | 直线系数非零最初只由“直线”语义隐含 | 正文明示为直线，零二次系数三元组继续由程序拒绝 |
| 反演定义域 | 程序初稿只拒绝零半径参数，可能接受负数 | 正值闸门改为强制，增加负值预期拒绝，并从第一组完整复跑 |
| 方法依赖 | M01 正文调用 Ceva 和 Menelaus，但初稿依赖字段漏记 | 两张镜像卡同步补全，未新增定理或扩大范围 |
| 程序开发 | 二维向量曾误用三维叉积；直角算例曾误写边中点；require 曾缺默认消息 | 逐项修正后完整复跑，失败运行均未计为通过 |
| 完整还原计数 | 断点草稿把 29 份历史负载加 5 份 R6 负载误算为 33 | 以实际文件总账更正为 34，验收程序硬编码该范围 |

### 5. 历史保护与特殊分案复核

| 验收项 | 冻结预期 | 本地结果 |
|---|---|---|
| R6 前历史负载 | 29 份逐字节 SHA256 保护 | 与硬编码基线一致 |
| R6 增量清单 | 清单列 13 条并排除自身；含清单共 14 份 | 路径、大小、哈希和分层一致 |
| 完整还原 | R1—R6 共 34 份正典负载 | 无缓存、无未声明 R7 材料 |
| 综合与坐标分案 | 同心圆、零三元组、零坐标和与部分循环置换不得混同 | 合法边上点和各预期拒绝分别通过 |
| 变换与轨迹分案 | 零比率、非正反演参数、中心和共轭顶点分别处理；轨迹必须双向 | 一般、直角、等边和不动圆实例通过 |
| 曲线与证据分案 | 等腰分裂、等边零式、参数像和数值候选不得混同 | 分裂支拒绝、精确裁决和近零非零反例通过 |

### 6. 从头程序输出

```text
PASS B3-DM-53
PASS B3-DM-54
PASS B3-DM-55
PASS B3-DM-56
PASS B3-DM-57
PASS B3-DM-58
PASS B3-DM-59
NUMERIC_EXPERIMENT B3-DM-60: circle candidate residual=4.441e-16; candidate status only, followed by exact adjudication
PASS B3-DM-60
ALL B3-R6 METHOD AND FAILURE CHECKS PASSED (8/8)
SCOPE: exact certificates, local finite computations and numerical candidates only; no closure rating
```

交付验收另行检查双语 Pandoc 结构、八张 YAML 的必填字段、验证映射、无环依赖、十文档递归链接闭包、清单、缓存排除、29 份历史哈希和 34 份完整还原范围。

### 7. 停止线

R6 只形成八张方法卡及相应习题、解答和验证层，不创建新定理卡、R7 对象卡或 R8 问题卡，不扩展 T06／T07，不启动 ETC 全库抓取，不授予 L1／L2／L3／L4。正文层和验证层两个短路径包必须实际解压、逐字节比较并复跑验收后才算交付完成；完成后停止，不自动进入 R7。

## English Version

### 1. Acceptance Scope and General-Proof Review

This record covers *Method Catalog* v0.1, eight formal method cards, the R6 method-and-failure certificates and the delivery-acceptance program. Acceptance concerns only the local R6 text and verification layers and the fully restored R1—R6 canonical payloads; it does not represent external independent review, GitHub synchronization or any closure rating.

The three preliminary lemmas and every new general statement in the cards have been reviewed paragraph by paragraph. Complex pairs use only finite ordered-pair arithmetic. Off-center inversion separately proves involutivity, the radial-distance relation and the distance law. Circumconic substitution retains the common factor and excludes zero line coefficients. The vector length identity, nine-point center, nine-point midpoint locus, two-way Steiner correspondence on the principal domain, and isosceles Kiepert splitting all receive proofs in the treatise. Numerical experiments only discover candidates; exact conclusions are adjudicated separately by theorems or zero residues.

### 2. Bilingual, Source and Structural Acceptance

| Document | Numbered sections per language | Tables per language | Formulas per language | Code blocks per language | Mirror requirement |
|---|---:|---:|---:|---:|---|
| Method Catalog | 12 | 4 | 303 | 8 | identical formula multisets, table shapes, YAML, identifiers and evidence markers |
| R6 Verification Record | 7 | 4 | 0 | 1 | identical heading sequence, table shapes, code, identifiers and evidence markers |

The sole external generative source remains `B3-S01`; the frozen PDF was revalidated with SHA256 `3fd970c3a7cabb180fd187df466f7463164e7a1746aae28e646eaaaaa20215fa`. Only passages actually read are registered as `PASSAGES`. Complex pairs, inversion, the machine-audit protocol and the numerical protocol are project definitions or proofs. All direct M01 dependencies on Ceva, Menelaus, circle power and radical axes are recorded; the only inter-method edges are 07 to 02 and 08 to 07.

### 3. Eight Checks and Evidence Separation

| Identifier | Type | Actual coverage | Method card |
|---|---|---|---|
| B3-DM-53 | `SYMBOLIC_CERTIFICATE` and `FINITE_COMPUTED local` | radical-axis projection, two finite examples, distinct-concentric and coincident-circle rejection | B3-M-01 |
| B3-DM-54 | `SYMBOLIC_CERTIFICATE` and `FINITE_COMPUTED local` | trace recovery, concurrence determinant, valid sideline points, zero-triple and zero-sum rejection | B3-M-02 |
| B3-DM-55 | `SYMBOLIC_CERTIFICATE` and `FINITE_COMPUTED local` | squared-OH identity, complex-pair product-modulus identity and zero-denominator rejection | B3-M-03 |
| B3-DM-56 | `SYMBOLIC_CERTIFICATE` and `FINITE_COMPUTED local` | homothetic center, inversion involution, distance law, fixed circle and zero/negative/center rejection | B3-M-04 |
| B3-DM-57 | `SYMBOLIC_CERTIFICATE` and `FINITE_COMPUTED local` | generic, right and equilateral construction outputs and backward midpoint-locus recovery | B3-M-05 |
| B3-DM-58 | `SYMBOLIC_CERTIFICATE` | isogonal substitution, forward Steiner substitution and backward coordinate sum, isosceles splitting and zero-form rejection | B3-M-06 |
| B3-DM-59 | `SYMBOLIC_CERTIFICATE` and `FINITE_COMPUTED local` | isogonal-involution cross products, exact inputs, nonzero residues and expected rejections | B3-M-07 |
| B3-DM-60 | `NUMERIC_EXPERIMENT`, `SYMBOLIC_CERTIFICATE` and `FINITE_COMPUTED local` | floating candidates, exact Simson degeneracy and a near-zero nonzero counterexample | B3-M-08 |

All eight checks passed in a fresh run. Syntax parsing and fresh execution are accepted separately; an error-free run alone is not a pass. Exact certificates, recomputation of specified finite inputs and floating candidates are recorded in separate accounts, and none replaces the general proofs in Section 1.

### 4. Independent Paths and Final-Review Corrections

| Item | Issue found or independent path | Resolution and residual restriction |
|---|---|---|
| bilingual mirror | the draft English text had one additional standalone inline P, so the formula multisets differed | the Chinese locus heading now names the same variable; final counts are 303 per language with identical multisets |
| Steiner backward correspondence | the draft reversed the subject and object of the coordinate sum and ellipse quadratic form | the image coordinate sum is now equated to the preimage ellipse form, with an added exact identity certificate |
| midpoint locus | the draft called an image under ratio 2 a preimage | corrected to image; forward substitution and backward recovery remain separate |
| circumconics | nonzero line coefficients were initially only implicit in the meaning of line | the treatise now expressly says line, and the program continues to reject the zero quadratic coefficient triple |
| inversion domain | the draft program rejected only a zero radius parameter and could accept a negative one | positivity is now mandatory, a negative-value expected rejection was added, and all checks were rerun from the first |
| method dependencies | M01 invoked Ceva and Menelaus in the text but omitted them from its draft dependency field | both mirrored cards were completed synchronously, without adding a theorem or expanding scope |
| program development | a two-dimensional vector was once sent to a three-dimensional cross product; a right-triangle midpoint was mistyped; require lacked a default message | each issue was corrected before a complete rerun, and no failed run was counted as a pass |
| restored-payload count | the continuation draft incorrectly added 29 historical payloads and 5 R6 payloads as 33 | the actual ledger corrects this to 34, and the acceptance program hard-codes that scope |

### 5. History Protection and Special-Case Review

| Acceptance item | Frozen expectation | Local result |
|---|---|---|
| pre-R6 historical payloads | 29 files protected by byte-for-byte SHA256 | agreement with the hard-coded baseline |
| R6 incremental manifest | 13 listed entries excluding itself; 14 payloads including the manifest | paths, sizes, hashes and layers agree |
| complete restoration | 34 canonical payloads across R1—R6 | no caches and no undeclared R7 material |
| synthetic and coordinate cases | concentric circles, zero triples, zero coordinate sums and partial cyclic substitutions are not conflated | valid sideline points and every expected rejection pass separately |
| transformation and locus cases | zero ratio, nonpositive inversion parameter, center and conjugacy vertices are separate; loci require two directions | generic, right, equilateral and fixed-circle instances pass |
| conic and evidence cases | isosceles splitting, equilateral zero forms, parametric images and numerical candidates are not conflated | split-branch rejection, exact adjudication and the near-zero nonzero counterexample pass |

### 6. Fresh Program Output

```text
PASS B3-DM-53
PASS B3-DM-54
PASS B3-DM-55
PASS B3-DM-56
PASS B3-DM-57
PASS B3-DM-58
PASS B3-DM-59
NUMERIC_EXPERIMENT B3-DM-60: circle candidate residual=4.441e-16; candidate status only, followed by exact adjudication
PASS B3-DM-60
ALL B3-R6 METHOD AND FAILURE CHECKS PASSED (8/8)
SCOPE: exact certificates, local finite computations and numerical candidates only; no closure rating
```

Delivery acceptance additionally checks bilingual Pandoc structure, required fields of all eight YAML cards, verification mappings, acyclic dependencies, the ten-document recursive link closure, manifest, cache exclusion, 29 historical hashes and the 34-payload restored scope.

### 7. Stopping Line

R6 forms only eight method cards with their exercises, solutions and verification layer. It creates no new theorem cards, R7 object cards or R8 problem cards, expands neither T06 nor T07, starts no whole-ETC crawl and awards no L1/L2/L3/L4. The two short-path text and verification archives must actually be extracted, compared byte for byte and re-accepted before delivery is complete; the round then stops and does not automatically enter R7.
