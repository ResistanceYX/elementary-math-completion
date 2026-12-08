# B3 R3《验证记录》v0.1

**日期：2026-12-07｜范围：核心定理、一般证明、精确证书、特殊分案与交付验收**

## 中文版

### 1. 验收对象与结论边界

本记录对应[《核心定理 I》](../核心定理%20I·Core%20Theorems%20I.md)及[R3 定理证书与特殊分案](B3-R3定理证书与特殊分案·Theorem%20Certificates%20and%20Special%20Cases.py)。验收分为一般证明审读、精确符号证书、独立有限构造、双语结构、依赖图、递归链接、程序语法与从头运行、历史文件保护和短路径包复验。任何一层失败都不能由另一层的通过抵消。

本轮最终登记结论为：七张正式定理卡均有项目内一般证明，八项新增验算全部通过；有限实例不代替一般证明，项目内两条计算路径的吻合不等于外部独立审稿。R1／R2 的编号和证据身份保持不变，R3 完成不授予任何闭合级别。

### 2. 一般证明与定义域审读

| 定理卡 | 审读重点 | 登记状态 |
|---|---|---|
| `B3-THM-01` | 有向分比、有限非顶点迹点、射影共点和无穷远平行分案 | `PROVED_HERE`；共点条件与有限性分别处理 |
| `B3-THM-02` | 统一行列式、外分点符号和无穷远迹点拒绝 | `PROVED_HERE`；内分与外分不由图形位置猜测 |
| `B3-THM-03` | 单位方向二次方程、Vieta 根积、相切重根和圆内符号 | `PROVED_HERE`；有向乘积不退成无向长度 |
| `B3-THM-04` | 圆幂相减、连心线法向量、同心与同一圆退化 | `PROVED_HERE`；无实交点时不冒充公共弦 |
| `B3-THM-05` | 外心原点等模向量、三心关系和等边例外 | `PROVED_HERE`；等边不使用非零长度比 |
| `B3-THM-06` | 直径圆、Thales 逆定理、高足与标记点重合 | `PROVED_HERE`；九点按构造重数计，不承诺互异 |
| `B3-THM-07` | 垂足行列式、外接圆因子、顶点、圆外点和垂足重合 | `PROVED_HERE`；有限性与非退化参照均是显式前提 |

卡间依赖仅有圆幂到根轴、Euler 线到九点圆两条边；其余依赖回指 R2 接口。没有以九点圆或 Simson 的后续性质倒灌为前提，也没有循环依赖。来源核读只支持已标为 `PASSAGES` 的段落，不把题名或摘要升级为正文依据。

### 3. 新增符号证书与有限构造

| 编号 | 核查对象 | 结果与证据边界 |
|---|---|---|
| `B3-DM-29` | Ceva 有向分比、线行列式、公共点、平行与中线实例 | `SYMBOLIC_CERTIFICATE` 加有限独立求交；通过 |
| `B3-DM-30` | Menelaus 行列式、一个及三个外分点、内分反例 | `SYMBOLIC_CERTIFICATE` 加有限 Cartesian 共线；通过 |
| `B3-DM-31` | 圆幂二次方程、Vieta、切线、圆内与圆上符号 | `SYMBOLIC_CERTIFICATE` 加精确求根；通过 |
| `B3-DM-32` | 根轴一般展开、习题直线、同心、相离与相切分案 | `SYMBOLIC_CERTIFICATE` 加有限退化核查；通过 |
| `B3-DM-33` | Euler 向量关系、等边收缩、直角三心及长度比 | 精确符号加独立 Cartesian 三心构造；通过 |
| `B3-DM-34` | 九点圆直径恒等式、高足圆方程和端点重合 | 一般 `SYMBOLIC_CERTIFICATE`；通过 |
| `B3-DM-35` | 直角与等边九点圆全部标记点、重合计数和正半径 | `FINITE_COMPUTED local`；通过，不替代一般证明 |
| `B3-DM-36` | Simson 一般因式分解、圆上、圆外、顶点和独立垂足 | 精确符号加有限 Cartesian 垂足；通过 |

### 4. 独立计算路径与开发纠错

| 对象 | 正文路径 | 独立核查路径 |
|---|---|---|
| Ceva／Menelaus | 齐次迹坐标和行列式 | Cartesian 直线求交、方向平行和共线行列式 |
| 圆幂／根轴 | 单位方向参数和两圆幂相减 | Cartesian 二次方程求根与等幂代入 |
| Euler／九点圆 | 外心原点等模向量和直径圆 | 独立外心、垂心、高足及九点距离构造 |
| Simson | R2 垂足坐标的一般行列式 | Cartesian 正交投影、圆幂和共线判定 |

开发过程中，首次运行暴露了射影线矩阵的行规范化问题；随后发现 Ceva 公共点断言必须先代入共点条件，圆幂验算的非零符号假设误删了圆上零根。之后还修正了有限构造中的浮点除法和列表—元组比较。所有失败运行均未计为通过，最终从 `B3-DM-29` 起完整重跑；这些修正没有改动历史正文，也没有为迁就程序而修改定理结论。

### 5. 文档、程序和历史文件验收口径

| 项目 | 登记要求 | 最终记录 |
|---|---|---|
| 《核心定理 I》双语结构 | 编号标题、表格形状、公式多重集合、卡片代码块、证据标记和编号镜像 | 每语 12 个编号节、2 张表、240 个公式实例、7 个卡片代码块；镜像通过 |
| 本记录双语结构 | 同一 Pandoc 解析和镜像规则 | 每语 7 个编号节、4 张表、0 个公式实例、1 个代码块；镜像通过 |
| 本地链接与依赖闭包 | 百分号解码后目标存在，正文递归闭包完整 | 正文七份文件闭包通过，无逃逸链接 |
| Python 验收 | AST 解析与从头实际运行分开 | 两项分开执行；证书 8 项全部通过 |
| 历史文件保护 | R3 前的 14 份正典负载逐字节哈希不变 | 全部通过，未静默回写 R1／R2 或测绘文件 |
| 缓存排除 | 源树、包内和解压树无缓存产物 | 全部通过 |

运行环境为 Python 3.12.12、SymPy 1.14.0、Pandoc 2.17.1.1。Pandoc 输入格式为 `markdown+tex_math_dollars+tex_math_single_backslash`。公式比较移除空白后按多重集合比较，不以公式数量相同代替内容相同；卡片代码块则逐字比较。

### 6. 从头运行输出

```text
PASS B3-DM-29
PASS B3-DM-30
PASS B3-DM-31
PASS B3-DM-32
PASS B3-DM-33
PASS B3-DM-34
PASS B3-DM-35
PASS B3-DM-36
ALL B3-R3 THEOREM AND SPECIAL-CASE CHECKS PASSED (8/8)
SCOPE: SYMBOLIC_CERTIFICATE and FINITE_COMPUTED local; general proofs remain in Core Theorems I; no closure level is claimed
```

### 7. 打包与停止线

正文层含 R3《核心定理 I》及其递归本地链接所需的既有六份正文，并附双语还原说明；验证层含 R3 两个程序、验证记录和文件清单。文件清单不包含自身，因此清单列 10 个条目，而两包正典负载合计 11 份。短根目录分别为 `B3-R3-T/` 和 `B3-R3-V/`。完整 R3 验收还须还原 R1／R2 验证层，以核查全部 14 份历史负载。

两包交付前必须通过 ZIP CRC、路径穿越检查、UTF-8 路径检查、实际解压、逐字节比较、链接闭包、程序复跑和缓存排除。本地生成与验收不等于 GitHub 已同步。

R3 完成不授予 L1／L2／L3／L4，不展开 R4／R5，不创建对象卡、方法卡或问题卡，不启动 ETC 全库抓取，也不自动进入 R4。

## English Version

### 1. Acceptance Objects and Evidential Boundaries

This record covers [Core Theorems I](../核心定理%20I·Core%20Theorems%20I.md) and the [R3 Theorem Certificates and Special Cases](B3-R3定理证书与特殊分案·Theorem%20Certificates%20and%20Special%20Cases.py). Acceptance separates general-proof review, exact symbolic certificates, independent finite constructions, bilingual structure, the dependency graph, recursive links, Python syntax and fresh execution, historical-file protection, and short-path archive verification. Passing one layer cannot cancel failure in another.

The final registered result for this round is: all seven formal theorem cards have project-internal general proofs, and all eight new checks pass. Finite instances do not replace general proofs, and agreement between two project-internal computational paths is not external independent review. R1/R2 identifiers and evidence status remain unchanged, and completing R3 grants no closure level.

### 2. Review of General Proofs and Domains

| Theorem card | Review focus | Registered status |
|---|---|---|
| `B3-THM-01` | Directed ratios, finite nonvertex traces, projective concurrence and the parallel-at-infinity case | `PROVED_HERE`; concurrence and finiteness treated separately |
| `B3-THM-02` | Unified determinant, external-division signs and rejection of infinite traces | `PROVED_HERE`; internal and external division are not guessed from a diagram |
| `B3-THM-03` | Unit-direction quadratic, Vieta product, double root under tangency and interior sign | `PROVED_HERE`; directed product is not reduced to unsigned length |
| `B3-THM-04` | Power subtraction, center-line normal, concentric and identical-circle degeneration | `PROVED_HERE`; no common chord is asserted without real intersections |
| `B3-THM-05` | Equal-norm vectors at the circumcenter, three-center relation and equilateral exception | `PROVED_HERE`; no nonzero length ratio is used in the equilateral case |
| `B3-THM-06` | Diameter circle, converse of Thales, altitude feet and coincident labels | `PROVED_HERE`; nine counted with construction multiplicity, not promised distinct |
| `B3-THM-07` | Pedal determinant, circumcircle factor, vertices, exterior points and coincident pedals | `PROVED_HERE`; finiteness and a nondegenerate reference are explicit premises |

The only inter-card dependencies are circle power to radical axis and Euler line to nine-point circle; all others point back to R2 interfaces. No later property of the nine-point circle or Simson line is smuggled in as a premise, and there is no dependency cycle. Source reading supports only passages marked `PASSAGES`; titles and abstracts are not promoted to passage evidence.

### 3. New Symbolic Certificates and Finite Constructions

| Identifier | Object checked | Result and evidence boundary |
|---|---|---|
| `B3-DM-29` | Ceva directed ratios, line determinant, common point, parallel and median instances | `SYMBOLIC_CERTIFICATE` plus finite independent intersection; passed |
| `B3-DM-30` | Menelaus determinant, one and three external divisions, internal counterexample | `SYMBOLIC_CERTIFICATE` plus finite Cartesian collinearity; passed |
| `B3-DM-31` | Circle-power quadratic, Vieta, tangent, interior and on-circle signs | `SYMBOLIC_CERTIFICATE` plus exact root solving; passed |
| `B3-DM-32` | General radical-axis expansion, exercise line, concentric, disjoint and tangent cases | `SYMBOLIC_CERTIFICATE` plus finite degeneracy checks; passed |
| `B3-DM-33` | Euler vector relation, equilateral collapse, right centers and length ratio | Exact symbols plus independent Cartesian center construction; passed |
| `B3-DM-34` | Nine-point diameter identities, altitude-foot circle equation and endpoint coincidence | General `SYMBOLIC_CERTIFICATE`; passed |
| `B3-DM-35` | All labeled points, coincidence counts and positive radius in right and equilateral cases | `FINITE_COMPUTED local`; passed, not a substitute for the general proof |
| `B3-DM-36` | General Simson factorization, on-circle, exterior, vertex and independent pedals | Exact symbols plus finite Cartesian pedals; passed |

### 4. Independent Computational Paths and Development Corrections

| Object | Main-document path | Independent checking path |
|---|---|---|
| Ceva / Menelaus | Homogeneous trace coordinates and determinants | Cartesian line intersection, parallel directions and collinearity determinant |
| Circle power / radical axis | Unit-direction parameter and subtraction of circle powers | Cartesian quadratic roots and equal-power substitution |
| Euler / nine-point circle | Equal-norm vectors at the circumcenter and diameter circle | Independent circumcenter, orthocenter, altitude feet and nine-point distances |
| Simson | General determinant of the R2 pedal coordinates | Cartesian orthogonal projections, circle power and collinearity criterion |

During development, the first run exposed row normalization for projective line matrices. Subsequent runs showed that the Ceva common-point assertion must use the concurrence condition, and that a nonzero-symbol assumption in the circle-power check had deleted the zero root of an on-circle secant. Floating-point division in finite constructions and a list–tuple comparison were also corrected. No failed run was counted as a pass, and the final suite was rerun from `B3-DM-29`. These corrections changed no historical document and altered no theorem conclusion to accommodate the program.

### 5. Acceptance Criteria for Documents, Programs and Historical Files

| Item | Registered requirement | Final record |
|---|---|---|
| Bilingual structure of Core Theorems I | Mirror numbered headings, table shapes, formula multisets, card code blocks, evidence markers and identifiers | Per language: 12 numbered sections, 2 tables, 240 formula instances, 7 card code blocks; mirror passed |
| Bilingual structure of this record | Same Pandoc parsing and mirror rules | Per language: 7 numbered sections, 4 tables, 0 formula instances, 1 code block; mirror passed |
| Local links and dependency closure | Percent-decoded targets exist and the recursive text closure is complete | Seven-document text closure passed; no escaping links |
| Python acceptance | AST parsing separated from fresh execution | Executed separately; all 8 certificates passed |
| Historical-file protection | Byte-for-byte hashes of all 14 canonical payloads predating R3 remain unchanged | All passed; no silent rewrite of R1/R2 or survey files |
| Cache exclusion | No cache artifacts in the source tree, archives or extracted trees | All passed |

The runtime is Python 3.12.12, SymPy 1.14.0 and Pandoc 2.17.1.1. The Pandoc input format is `markdown+tex_math_dollars+tex_math_single_backslash`. Formula comparison removes whitespace and compares multisets; equal formula counts alone are not accepted as equal content. Card code blocks are compared verbatim.

### 6. Fresh-Run Output

```text
PASS B3-DM-29
PASS B3-DM-30
PASS B3-DM-31
PASS B3-DM-32
PASS B3-DM-33
PASS B3-DM-34
PASS B3-DM-35
PASS B3-DM-36
ALL B3-R3 THEOREM AND SPECIAL-CASE CHECKS PASSED (8/8)
SCOPE: SYMBOLIC_CERTIFICATE and FINITE_COMPUTED local; general proofs remain in Core Theorems I; no closure level is claimed
```

### 7. Packaging and Stopping Line

The text layer contains R3 Core Theorems I plus the six existing text documents required by its recursive local links, together with bilingual restoration instructions. The verification layer contains the two R3 programs, this verification record and the file manifest. The manifest excludes itself, so it lists 10 entries while the two archives carry 11 canonical payloads in total. The short root directories are `B3-R3-T/` and `B3-R3-V/`. Full R3 acceptance also requires the R1/R2 verification layers to be restored so that all 14 historical payloads can be checked.

Before delivery, both archives must pass ZIP CRC, path-traversal checks, UTF-8 path checks, actual extraction, byte-for-byte comparison, link closure, fresh program execution and cache exclusion. Local generation and acceptance do not mean that GitHub has been synchronized.

Completing R3 grants no L1/L2/L3/L4, expands no R4/R5 material, creates no object, method or problem card, starts no full ETC harvest, and does not automatically enter R4.
