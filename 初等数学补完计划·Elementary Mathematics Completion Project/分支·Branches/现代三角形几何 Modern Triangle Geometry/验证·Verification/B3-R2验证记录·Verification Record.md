# B3 R2《验证记录》v0.1

**日期：2026-12-07｜范围：公理接口、一般证明、符号证书、有限退化与交付验收**

## 中文版

### 1. 验收对象与结论边界

本记录对应[《公理与定义》](../公理与定义·Axioms%20and%20Definitions.md)及[R2 符号与构造证书](B3-R2符号与构造证书·Symbolic%20and%20Construction%20Certificates.py)。验收分为一般证明审读、精确符号证书、独立有限构造、双语结构、链接、程序语法与从头运行、历史文件保护和短路径包复验。任何一层失败都不能由另一层的通过抵消。

本轮最终登记结论为：15 项新增证书全部通过，正文的一般证明不依赖这些有限证书；R1 的 B3-DM-01—B3-DM-13 仍保持有限验算身份。程序内两条路径的吻合属于项目内交叉核查，不是外部独立审稿。

### 2. 一般证明与定义域审读

| 接口 | 审读重点 | 登记状态 |
|---|---|---|
| `B3-AX-01` | 非退化、有向面积符号、相似非零比例、圆半径和切线分支 | 定义清楚；Euclidean 背景未冒充本轮新定理 |
| `B3-AX-02` | Conway 恒等式及直角零点 | 有一般代数证明 |
| `B3-AX-03` | 仿射权重唯一性、面积坐标、非零缩放 | 有一般证明，规范化要求非零坐标和 |
| `B3-AX-04` | 零坐标和方向的非零性与射影缩放 | 有一般证明，零三元组拒绝 |
| `B3-AX-05` | 有限点与无穷远方向的统一行列式 | 右核论证覆盖全部射影对象 |
| `B3-AX-06` | 三线—重心双向换算及无穷远条件 | 有一般证明，距离解释不擅延到无穷远 |
| `B3-AX-07` | 循环、镜像、共同次数、零三元组和零坐标和 | 项目内定义与 ETC 未核定义分账 |
| `B3-AX-08` | 逐点构造、有限性和非退化性分层 | 顶点、直角、相切、平行等例外已列出 |
| `B3-AX-09` | Kiepert 齐次参数、端点、完整行列式 | 有一般展开证明，cot 图不包办端点 |
| `B3-AX-10` | 原式定义域、约因子、平方根和复合停止 | 化简不自动扩张定义域 |

特别复核了有向面积符号：正文采用二倍有向面积，长度公式只使用其绝对值，顺时针参照不会把正弦面积关系写成错误的等号。中点三角形使用负位似比例，中途三角形使用正位似比例，二者没有混写。

### 3. 新增符号证书与有限构造

| 编号 | 核查对象 | 结果与证据边界 |
|---|---|---|
| `B3-DM-14` | 仿射权重—面积恒等式、规范化和非零缩放 | `SYMBOLIC_CERTIFICATE`；通过 |
| `B3-DM-15` | 零坐标和方向、反补对方向的作用 | `SYMBOLIC_CERTIFICATE`；通过 |
| `B3-DM-16` | 叉积关联、统一行列式和无穷远交点 | `SYMBOLIC_CERTIFICATE`；通过 |
| `B3-DM-17` | 三线—重心互逆、坐标和与面积因子 | `SYMBOLIC_CERTIFICATE`；通过 |
| `B3-DM-18` | Conway 三和式、度量恒等式和直角实例 | `SYMBOLIC_CERTIFICATE`；通过 |
| `B3-DM-19` | 中心函数次数、镜像、零三元组和形式无穷远中心 | 精确符号与有限实例；通过 |
| `B3-DM-20` | 反补 Cartesian 等价和反补三角形行列式 | `SYMBOLIC_CERTIFICATE`；通过 |
| `B3-DM-21` | 塞瓦迹、顶点拒绝、有限性和退化条件 | `SYMBOLIC_CERTIFICATE`；通过 |
| `B3-DM-22` | 垂三角形行列式、独立高线与直角退化 | 符号证书加独立 Cartesian 垂足；通过 |
| `B3-DM-23` | 外接塞瓦第二交点、相切分母和独立圆线求交 | 符号证书加独立 Cartesian 求交；通过 |
| `B3-DM-24` | 旁心行列式、有限规范化与等距性 | 符号证书加有限边线距离；通过 |
| `B3-DM-25` | 切线三角形、独立切线交点和暂用反垂足 | 符号证书加独立 Cartesian 切线；通过 |
| `B3-DM-26` | Kiepert 行列式、判别式、端点和等边二重根 | `SYMBOLIC_CERTIFICATE`；通过 |
| `B3-DM-27` | 有向长度、位似比例、圆幂和非负半径 | 精确有限实例；通过 |
| `B3-DM-28` | 零分母、约因子、平方根、等腰分母和停止规则 | 定义域反例；通过 |

### 4. 独立计算路径与开发纠错

| 对象 | 正文路径 | 独立核查路径 |
|---|---|---|
| 垂三角形 | 齐次重心坐标和行列式 | Cartesian 高线交点与正交投影 |
| 外接塞瓦第二交点 | 直线参数代入外接圆方程 | Cartesian 圆与直线二次方程求另一交点 |
| 旁心三角形 | 循环重心坐标和行列式 | 到三条边线的绝对距离相等 |
| 切线三角形 | 三条切线的齐次方程 | Cartesian 半径垂线与两两求交 |
| Kiepert 构造 | Conway 坐标的齐次参数化 | 独立行列式展开、端点代入和判别式展开 |

开发过程中，B3-DM-15 第一次运行发现 Cartesian 方向断言写错；随后射影比较又暴露叉积分量未逐项化简。两处均修正验算实现，失败运行没有计为通过，最终从 B3-DM-14 起完整重跑。正文的方向定义和反补公式没有为迁就程序而修改。

### 5. 文档、程序和历史文件验收口径

| 项目 | 登记要求 | 最终记录 |
|---|---|---|
| 《公理与定义》双语结构 | 编号标题、表格形状、公式多重集合、证据标记和编号镜像 | 每语 12 个编号节、5 张表、261 个公式实例；镜像通过 |
| 本记录双语结构 | 同一 Pandoc 解析和镜像规则 | 每语 7 个编号节、4 张表、0 个公式实例、1 个代码块；镜像通过 |
| 本地链接 | 百分号解码后目标实际存在 | 正文与本记录均通过 |
| Python 验收 | AST 解析与从头实际运行分开 | 两项分开执行；证书 15 项全部通过 |
| 历史文件保护 | R2 前的 9 份正典负载逐字节哈希不变 | 全部通过，未静默回写 R1 或测绘文件 |
| 缓存排除 | 源树、包内和解压树无缓存产物 | 全部通过 |

运行环境为 Python 3.12.12、SymPy 1.14.0、Pandoc 2.17.1.1。Pandoc 输入格式为 `markdown+tex_math_dollars+tex_math_single_backslash`。公式比较移除空白后按多重集合比较，不以公式数量相同代替内容相同。

### 6. 从头运行输出

```text
PASS B3-DM-14
PASS B3-DM-15
PASS B3-DM-16
PASS B3-DM-17
PASS B3-DM-18
PASS B3-DM-19
PASS B3-DM-20
PASS B3-DM-21
PASS B3-DM-22
PASS B3-DM-23
PASS B3-DM-24
PASS B3-DM-25
PASS B3-DM-26
PASS B3-DM-27
PASS B3-DM-28
ALL B3-R2 SYMBOLIC AND CONSTRUCTION CHECKS PASSED (15/15)
SCOPE: SYMBOLIC_CERTIFICATE and FINITE_COMPUTED local; general proofs remain in the R2 document; no closure level is claimed
```

### 7. 打包与停止线

正文层含 R2《公理与定义》及其递归本地链接所需的 R1 五份正文，并附双语还原说明；验证层含 R2 两个程序、验证记录和文件清单。文件清单不包含自身，因此清单列 9 个条目，而两包正典负载合计 10 份。短根目录分别为 `B3-R2-T/` 和 `B3-R2-V/`。

两包交付前必须通过 ZIP CRC、路径穿越检查、UTF-8 路径检查、实际解压、逐字节比较、程序复跑和缓存排除。本地生成与验收不等于 GitHub 已同步。

R2 完成不授予 L1／L2／L3／L4，不创建正式四类卡片，不启动 ETC 全库抓取，不证明 R3 核心定理，也不自动进入 R3。

## English Version

### 1. Acceptance Objects and Evidential Boundaries

This record covers the [Axioms and Definitions](../公理与定义·Axioms%20and%20Definitions.md) and the [R2 Symbolic and Construction Certificates](B3-R2符号与构造证书·Symbolic%20and%20Construction%20Certificates.py). Acceptance separates general-proof review, exact symbolic certificates, independent finite constructions, bilingual structure, links, Python syntax and fresh execution, historical-file protection, and short-path archive verification. Passing one layer cannot cancel failure in another.

The final registered result for this round is: all 15 new certificates pass, while the general proofs in the main document do not depend on those finite certificates. B3-DM-01—B3-DM-13 from R1 retain their status as finite checks. Agreement between two project-internal computational paths is cross-checking within the project, not external independent review.

### 2. Review of General Proofs and Domains

| Interface | Review focus | Registered status |
|---|---|---|
| `B3-AX-01` | Nondegeneracy, directed-area sign, nonzero similarity ratio, circle radius and tangent branches | Definitions are explicit; Euclidean background is not presented as a new theorem of this round |
| `B3-AX-02` | Conway identities and right-angle zeros | General algebraic proof supplied |
| `B3-AX-03` | Uniqueness of affine weights, area coordinates and nonzero scaling | General proof supplied; normalization requires nonzero coordinate sum |
| `B3-AX-04` | Nonvanishing and projective scaling of zero-sum directions | General proof supplied; zero triple rejected |
| `B3-AX-05` | Unified determinant for finite points and directions at infinity | Right-kernel argument covers all projective objects |
| `B3-AX-06` | Two-way trilinear–barycentric conversion and the infinity condition | General proof supplied; metric distance interpretation is not extended without justification |
| `B3-AX-07` | Cycles, mirrors, common degree, zero triples and zero coordinate sums | Project-internal definition kept separate from the unverified ETC definition |
| `B3-AX-08` | Separation of pointwise construction, finiteness and nondegeneracy | Vertex, right-angle, tangency, parallel and related exceptions listed |
| `B3-AX-09` | Homogeneous Kiepert parameter, endpoints and complete determinant | General expansion proof supplied; the cotangent chart does not absorb endpoints |
| `B3-AX-10` | Original domains, cancellation, square roots and composite stopping | Simplification does not automatically enlarge a domain |

The directed-area sign was specifically reviewed. The document uses twice the directed area, while the metric sine formula uses its absolute value, so a clockwise reference does not turn the area relation into a false signed equality. The medial triangle uses a negative homothety ratio and the midway triangle a positive one; the two are not conflated.

### 3. New Symbolic Certificates and Finite Constructions

| Identifier | Object checked | Result and evidence boundary |
|---|---|---|
| `B3-DM-14` | Affine-weight/area identities, normalization and nonzero scaling | `SYMBOLIC_CERTIFICATE`; passed |
| `B3-DM-15` | Zero-sum directions and the anticomplement action on directions | `SYMBOLIC_CERTIFICATE`; passed |
| `B3-DM-16` | Cross-product incidence, unified determinant and intersection at infinity | `SYMBOLIC_CERTIFICATE`; passed |
| `B3-DM-17` | Inverse trilinear–barycentric maps, coordinate sum and area factors | `SYMBOLIC_CERTIFICATE`; passed |
| `B3-DM-18` | Three Conway sum identities, metric identity and right-angle instance | `SYMBOLIC_CERTIFICATE`; passed |
| `B3-DM-19` | Center-function degree, mirror condition, zero triple and formal infinite center | Exact symbolic and finite instances; passed |
| `B3-DM-20` | Cartesian anticomplement equivalence and anticomplementary determinant | `SYMBOLIC_CERTIFICATE`; passed |
| `B3-DM-21` | Cevian traces, vertex rejection, finiteness and degeneracy conditions | `SYMBOLIC_CERTIFICATE`; passed |
| `B3-DM-22` | Orthic determinant, independent altitudes and right-angle collapse | Symbolic certificate plus independent Cartesian pedals; passed |
| `B3-DM-23` | Circumcevian second intersections, tangent denominator and independent circle-line intersection | Symbolic certificate plus independent Cartesian intersection; passed |
| `B3-DM-24` | Excentral determinant, finite normalization and equal distances | Symbolic certificate plus finite sideline distances; passed |
| `B3-DM-25` | Tangential triangle, independent tangent intersections and provisional antipedal | Symbolic certificate plus independent Cartesian tangents; passed |
| `B3-DM-26` | Kiepert determinant, discriminant, endpoints and equilateral double root | `SYMBOLIC_CERTIFICATE`; passed |
| `B3-DM-27` | Directed length, homothety ratio, circle power and nonnegative radius | Exact finite instances; passed |
| `B3-DM-28` | Zero denominators, cancellation, square roots, isosceles denominators and stopping rules | Domain counterexamples; passed |

### 4. Independent Computational Paths and Development Corrections

| Object | Main-document path | Independent checking path |
|---|---|---|
| Orthic triangle | Homogeneous barycentrics and determinant | Cartesian altitude intersection and orthogonal projections |
| Circumcevian second intersections | Line parametrization substituted into the circumcircle equation | Cartesian quadratic intersection of circle and line |
| Excentral triangle | Cyclic barycentrics and determinant | Equal absolute distances to the three sidelines |
| Tangential triangle | Homogeneous equations of three tangents | Cartesian perpendiculars to radii and pairwise intersections |
| Kiepert construction | Homogeneous parametrization of Conway coordinates | Independent determinant expansion, endpoint substitution and discriminant expansion |

During development, the first run of B3-DM-15 exposed an incorrect Cartesian direction assertion; projective comparison then exposed cross-product components that had not been simplified entry by entry. Both corrections concerned the checking implementation. Failed runs were not counted as passes, and the final suite was rerun from B3-DM-14. The direction definition and anticomplement formula in the main document were not altered to accommodate the program.

### 5. Acceptance Criteria for Documents, Programs and Historical Files

| Item | Registered requirement | Final record |
|---|---|---|
| Bilingual structure of Axioms and Definitions | Mirror numbered headings, table shapes, formula multisets, evidence markers and identifiers | Per language: 12 numbered sections, 5 tables, 261 formula instances; mirror passed |
| Bilingual structure of this record | Same Pandoc parsing and mirror rules | Per language: 7 numbered sections, 4 tables, 0 formula instances, 1 code block; mirror passed |
| Local links | Percent-decoded targets actually exist | Passed for both the main document and this record |
| Python acceptance | AST parsing separated from fresh execution | Executed separately; all 15 certificates passed |
| Historical-file protection | Byte-for-byte hashes of all 9 canonical payloads predating R2 remain unchanged | All passed; no silent rewrite of R1 or survey files |
| Cache exclusion | No cache artifacts in the source tree, archives or extracted trees | All passed |

The runtime is Python 3.12.12, SymPy 1.14.0 and Pandoc 2.17.1.1. The Pandoc input format is `markdown+tex_math_dollars+tex_math_single_backslash`. Formula comparison removes whitespace and compares multisets; equal formula counts alone are not accepted as equal content.

### 6. Fresh-Run Output

```text
PASS B3-DM-14
PASS B3-DM-15
PASS B3-DM-16
PASS B3-DM-17
PASS B3-DM-18
PASS B3-DM-19
PASS B3-DM-20
PASS B3-DM-21
PASS B3-DM-22
PASS B3-DM-23
PASS B3-DM-24
PASS B3-DM-25
PASS B3-DM-26
PASS B3-DM-27
PASS B3-DM-28
ALL B3-R2 SYMBOLIC AND CONSTRUCTION CHECKS PASSED (15/15)
SCOPE: SYMBOLIC_CERTIFICATE and FINITE_COMPUTED local; general proofs remain in the R2 document; no closure level is claimed
```

### 7. Packaging and Stopping Line

The text layer contains the R2 Axioms and Definitions plus the five R1 text documents required by its recursive local links, together with bilingual restoration instructions. The verification layer contains the two R2 programs, this verification record and the file manifest. The manifest excludes itself, so it lists 9 entries while the two archives carry 10 canonical payloads in total. The short root directories are `B3-R2-T/` and `B3-R2-V/`.

Before delivery, both archives must pass ZIP CRC, path-traversal checks, UTF-8 path checks, actual extraction, byte-for-byte comparison, fresh program execution and cache exclusion. Local generation and acceptance do not mean that GitHub has been synchronized.

Completing R2 grants no L1/L2/L3/L4, creates no formal cards of the four types, starts no full ETC harvest, proves no core R3 theorem, and does not automatically enter R3.
