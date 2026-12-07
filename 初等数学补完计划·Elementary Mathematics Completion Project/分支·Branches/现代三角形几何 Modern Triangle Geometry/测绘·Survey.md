# B3 现代三角形几何·Modern Triangle Geometry：测绘·Survey

> 版本：v0.1；核查日期：2026-12-05。  
> 当前状态：**已完成首轮双语测绘与核心书目登记；未授予 L1／L2／L3／L4。** 本文是施工边界，不是教程闭合证书。  
> Version v0.1; checked 5 December 2026. **The first bilingual survey and core bibliography are complete; no L1/L2/L3/L4 rating is awarded.**

## 中文版

### 0. 测绘裁决

B3 的研究对象是以一个非退化欧氏三角形为参照，研究其特殊点、线、圆、派生三角形、共轭变换和代数曲线的综合几何与坐标几何。分支的价值不在于再编一本竞赛题集，而在于把“古典定理—坐标表示—变换机制—持续增长的资料库”接成可审计的谱系。

本轮只完成：

1. 固定分支对象、分类坐标和与 C1／C2 的接口；
2. 建立核心定理与方法的首轮地图；
3. 区分稳定教材正典、动态数据库和待核研究主张；
4. 规定未来 L1、L2、L3 工作各自必须重新冻结的范围。

本轮不撰写四模块教程，不枚举全部三角形中心，不证明地图中列出的全部定理，也不启动 B6 或其他候选分支。

### 1. 对象、入口与排除项

**核心入口**包括：Ceva–Menelaus 框架；外接圆、内切圆与旁切圆；Euler 线、九点圆与 Simson 线；Gergonne、Nagel、Lemoine、Brocard 等经典点；等角与等截共轭；重心坐标与三线坐标；透视、垂足、反垂足及切线三角形；与三角形相关的圆、圆锥曲线和高次曲线。

**明确排除或分流**：

- 一般欧氏几何的一阶逻辑闭合属于 C1，不因 B3 建立而重开；
- 实闭域的一般量词消去属于 C2，不能据此宣称全部现代三角形几何可判定；
- 一般射影几何、代数几何、微分几何、复动力系统与数值算法只作接轨区；
- 单个竞赛题的解法堆积不构成 L1 或 L2；
- ETC 的新增条目、计算机发现与人工证明必须分账，数据库收录不等于定理证明已经复核。

### 2. 坐标底座与退化纪律

取非退化参照三角形 \(ABC\)，边长为 \(a=|BC|\)、\(b=|CA|\)、\(c=|AB|\)。齐次重心坐标记为 \(P=x:y:z\)，其比例而非具体缩放才决定点；当 \(x+y+z\ne0\) 时，可规范化为

\[
P=\frac{xA+yB+zC}{x+y+z}.
\]

和为零的齐次坐标对应无穷远方向，不能强行代入上述仿射规范化。若某点的齐次三线坐标为 \(x:y:z\)，相应齐次重心坐标为 \(ax:by:cz\)。换算、共线 determinant、曲线方程和共轭公式都必须同时检查：

1. 是否允许等腰、等边、直角或其他特殊三角形；
2. 分母、平方根分支和坐标和是否可能为零；
3. 点在边上、顶点重合或图形退化时，结论是否仍有效；
4. 数值实验是否被误当成对一般三角形的证明。

坐标化的作用是统一计算，不是取消几何假设。任何“公式恒成立”的表述都必须附带定义域。

### 3. 首轮分类坐标

| 编号 | 板块 | 登记对象 | 主要失效风险 |
|---|---|---|---|
| T01 | 综合基础 | 相似、圆幂、Ceva、Menelaus、调和关系 | 有向长度、内外分点和共线假设混淆 |
| T02 | 经典点线圆 | 心、线、圆及其相互关系 | 同名异义、特殊三角形中的重合 |
| T03 | 坐标与中心函数 | 重心、三线、双有理表示、齐次性 | 规范化、循环置换和定义域遗漏 |
| T04 | 派生三角形 | 垂足、切线、外心、中点等派生构造 | 透视与相似关系被无证明推广 |
| T05 | 共轭与变换 | 等角、等截、isotomic／isogonal 及相关变换 | 顶点、边线及无穷远点需分案 |
| T06 | 曲线与包络 | 圆、圆锥曲线、三次曲线及特殊曲线族 | 把低次公式推广到未指定曲线 |
| T07 | 构造与作图 | 尺规、反演、位似、轨迹与存在性 | 可作图性、存在性和唯一性混同 |
| T08 | 数据库与机器辅助 | ETC、中心线、计算机发现、符号与数值验证 | 收录、发现、证明、独立复核四层混同 |

这些编号是本轮的工作坐标，不声称穷尽现代三角形全部可能研究对象。未来若申请 L1，必须先冻结一份有限语料清单，再证明该清单内的登记完备性。

### 4. 核心定理地图

| 主题 | 应登记的内容 | 当前证据状态 |
|---|---|---|
| Ceva–Menelaus | 共点／共线判据、有向比、齐次坐标形式 | 标准教材主题；本分支尚未逐证 |
| Euler–九点圆 | 外心、重心、垂心、九点中心及其度量关系 | 标准教材主题；特殊退化另记 |
| Simson–Steiner | 外接圆上点与垂足共线、反射和包络联系 | 需区分不同冠名定理 |
| Feuerbach | 九点圆与内切圆、旁切圆的相切关系 | 不在本轮新增证明 |
| 等角共轭 | 外接圆与无穷远线的联系、经典点对 | 需固定坐标约定与例外点 |
| Brocard 几何 | Brocard 点、角、圆与相关圆锥曲线 | 与 Lemoine 几何交叉登记 |
| Kiepert 结构 | 等腰构造、透视子、Kiepert 双曲线 | 参数端点和退化情形须单列 |
| 圆锥曲线与三次曲线 | 外接／内切圆锥曲线、中心与透视子 | 高次曲线属于后续专门模块 |

本表规定“以后应形成怎样的定理卡”，不是宣称这些定理已在 B3 内完成证明。定理卡至少要有对象、假设、结论、证明、退化讨论、文献回指和双语习题。

### 5. 方法目录及失效边界

1. **综合法**：用相似、圆幂、调和与位似压缩论证；失效于图形关系过多或退化分案被隐藏时。
2. **齐次坐标法**：把共线、共点、相切与共轭转为代数恒等式；失效于分母为零、坐标和为零或错误循环置换时。
3. **复数与向量记法**：在只用有限算术的范围内可作初等计算语言；若调用拓扑、复分析或抽象域论，则进入接轨区。
4. **变换法**：通过等角共轭、反演、位似和射影变换复用定理；必须检查变换在顶点、边线和无穷远处的定义。
5. **动态几何与数值实验**：用于猜想发现和反例搜索；浮点图象不证明 incidence、相切或恒等式。
6. **符号计算与实代数判定**：可处理明确有限的半代数片段；输出证书、输入公式和定义域必须可审计，不能升级为整支 L3。

### 6. 动态资料库与开放状态纪律

Clark Kimberling 的 *Encyclopedia of Triangle Centers*（ETC）是持续增长的研究资料库。B3 不把某次访问时的最大编号写成永久“中心总数”，也不把“ETC 已收录”改写成“所有可能中心已经分类”。每个引用至少记录访问日期、条目编号、坐标形式、命名和所附证明或文献。

开放问题采用逐项登记，不设“整支开放／封闭”一票制。今后若收录 poristic 家族、特殊曲线分类、中心函数刻画或计算机发现条目，必须分别写明：

- 精确数学命题及允许的非退化范围；
- 已发表定理、预印本主张、数据库断言或数值猜想的证据类型；
- 是否有可读证明、形式化证书或外部独立复核；
- 带日期的未知项，而不是无日期的“仍未解决”。

本轮未对这类动态条目的当前最优状态作穷尽检索，因此不授予 L4，也不生成伪完整问题清单。

### 7. 与闭合级别的接口

- **未来 L1**：只可针对冻结的 T01—T08 有限语料库、对象卡与问题卡申请；必须证明覆盖规则、去重规则和失效路径均已执行。
- **未来 L2**：须另授权撰写公理与定义、核心定理、方法与失效、习题解答及研究边界；两篇测绘文档本身不构成教程。
- **未来 L3 候选**：只能是一个明确签名、有限公式片段或明确定义域内的可判定理论，例如可归约到 RCF 的有限构形命题；须另给一般证明。不得覆盖 ETC 全库、任意曲线或所有高阶陈述。
- **L4**：不是本轮目标。经典问题很多不等于所有公开问题可在一个有限施工中清零。

### 8. 后续施工闸门与本轮停止线

若将来获准进入 L1，建议顺序为：冻结语料范围 → 建立对象卡模板 → 完成 T01—T08 去重登记 → 核查核心定理依赖 → 单列退化与动态条目 → 全书复核。若获准进入 L2，再另立四模块教程，不把 L1 文档直接改名为教材。

本轮在《测绘》和《专著与原始文献》验收后停止。B3 的当前总账只能写“已测绘，待授权施工”，不能写“已闭合”。核心来源及核读深度见[《专著与原始文献》](专著与原始文献·Monographs%20and%20Primary%20Sources.md)。

## English Version

### 0. Survey Decision

B3 concerns the synthetic and coordinate geometry of a nondegenerate Euclidean triangle taken as a reference: its notable points, lines, circles, derived triangles, conjugacies, and associated algebraic curves. Its purpose is not another olympiad problem collection, but an auditable genealogy connecting classical theorems, coordinate representations, transformation mechanisms, and a growing research database.

This round only:

1. fixes the branch object, taxonomic coordinates, and interfaces with C1/C2;
2. establishes an initial map of core theorems and methods;
3. separates the stable textbook canon, dynamic databases, and research claims requiring further checks;
4. specifies the scope that any future L1, L2, or L3 project must freeze anew.

It does not write a four-module treatise, enumerate every triangle center, prove every theorem in the map, or start B6 or any other candidate branch.

### 1. Objects, Entry Points, and Exclusions

**Core entry points** include the Ceva–Menelaus framework; circumcircle, incircle, and excircles; the Euler line, nine-point circle, and Simson line; classical centers such as Gergonne, Nagel, Lemoine, and Brocard points; isogonal and isotomic conjugacy; barycentric and trilinear coordinates; pedal, antipedal, tangential, and related triangles; and circles, conics, and higher-degree curves associated with a triangle.

**Explicit exclusions or rerouting**:

- first-order logical closure of general Euclidean geometry belongs to C1 and is not reopened by B3;
- general quantifier elimination over real-closed fields belongs to C2 and does not make all modern triangle geometry decidable;
- general projective geometry, algebraic geometry, differential geometry, complex dynamics, and numerical algorithms remain junction zones;
- an accumulation of isolated olympiad solutions constitutes neither L1 nor L2;
- new ETC entries, computer discoveries, and human proofs must be separately recorded; database inclusion is not proof review.

### 2. Coordinate Foundations and Degeneracy Discipline

Let \(ABC\) be a nondegenerate reference triangle with \(a=|BC|\), \(b=|CA|\), and \(c=|AB|\). Homogeneous barycentric coordinates are written \(P=x:y:z\); only their ratio matters. If \(x+y+z\ne0\), they normalize to

\[
P=\frac{xA+yB+zC}{x+y+z}.
\]

Homogeneous coordinates with sum zero represent directions at infinity and cannot be forced into this affine normalization. Homogeneous trilinears \(x:y:z\) convert to homogeneous barycentrics \(ax:by:cz\). Every conversion, collinearity determinant, curve equation, or conjugacy formula must be checked for:

1. admissibility of isosceles, equilateral, right, or otherwise special triangles;
2. vanishing denominators, square-root branches, and zero coordinate sums;
3. persistence or failure under boundary incidences and degeneracy;
4. illicit promotion of numerical experiments to general proofs.

Coordinatization unifies computation; it does not erase geometric hypotheses. Every claim of an identity requires its domain.

### 3. Initial Taxonomic Coordinates

| ID | Sector | Registry objects | Principal failure risk |
|---|---|---|---|
| T01 | Synthetic foundations | similarity, power of a point, Ceva, Menelaus, harmonic relations | confusion over signed lengths, internal/external division, and collinearity hypotheses |
| T02 | Classical points, lines, and circles | centers, lines, circles, and their relations | naming collisions and coincidences in special triangles |
| T03 | Coordinates and center functions | barycentrics, trilinears, birational representations, homogeneity | omitted normalization, cyclic permutation, or domain conditions |
| T04 | Derived triangles | pedal, tangential, circumcevian, midpoint, and related constructions | unsupported generalization of perspectivity or similarity |
| T05 | Conjugacies and transformations | isogonal, isotomic, and related transformations | case splits at vertices, sidelines, and infinity |
| T06 | Curves and envelopes | circles, conics, cubics, and special families | extension of low-degree formulas to unspecified curves |
| T07 | Constructions and loci | ruler-and-compass construction, inversion, homothety, existence | conflation of constructibility, existence, and uniqueness |
| T08 | Databases and machine assistance | ETC, central lines, computer discovery, symbolic and numerical checks | conflation of inclusion, discovery, proof, and independent review |

These IDs are working coordinates, not a claim to exhaust every possible object of modern triangle geometry. A future L1 application must first freeze a finite corpus and then prove completeness within that corpus.

### 4. Map of Core Theorems

| Topic | Content to be registered | Present evidence status |
|---|---|---|
| Ceva–Menelaus | concurrence/collinearity criteria, signed ratios, homogeneous-coordinate forms | standard textbook topics; not yet proved inside B3 |
| Euler and the nine-point circle | circumcenter, centroid, orthocenter, nine-point center, and metric relations | standard textbook topics; degeneracies to be registered separately |
| Simson–Steiner | collinear pedals, reflections, and envelope connections | distinct eponymous results must be separated |
| Feuerbach | tangencies of the nine-point circle with incircle and excircles | no new proof is supplied in this round |
| Isogonal conjugacy | relation to circumcircle and line at infinity; classical point pairs | coordinate conventions and exceptional points must be fixed |
| Brocard geometry | Brocard points, angle, circle, and associated conics | cross-registered with Lemoine geometry |
| Kiepert structures | isosceles constructions, perspectors, and the Kiepert hyperbola | parameter endpoints and degeneracies require separate treatment |
| Conics and cubics | circumscribed/inscribed conics, centers, and perspectors | higher-degree curves belong to a later specialized module |

This table specifies future theorem cards; it does not claim that B3 has already proved these results. A theorem card requires at least its object, hypotheses, conclusion, proof, degeneracy analysis, bibliographic back-reference, and bilingual exercises.

### 5. Method Catalog and Failure Boundaries

1. **Synthetic methods**: similarity, circle power, harmonic relations, and homothety compress arguments; they fail when configuration complexity or hidden degeneracy cases dominate.
2. **Homogeneous coordinates**: convert collinearity, concurrence, tangency, and conjugacy into algebraic identities; they fail under omitted zero denominators, zero coordinate sums, or incorrect cyclic substitutions.
3. **Complex-number and vector notation**: finite arithmetic can serve as an elementary computational language; topology, complex analysis, or abstract field theory moves the argument to a junction zone.
4. **Transformation methods**: isogonal conjugacy, inversion, homothety, and projective transformations reuse results; their definitions at vertices, sidelines, and infinity must be checked.
5. **Dynamic geometry and numerical experiment**: useful for conjecture discovery and counterexample search; floating-point pictures prove no incidence, tangency, or identity.
6. **Symbolic computation and real-algebraic decision methods**: applicable to explicitly delimited finite semialgebraic fragments; formulas, domains, and certificates must remain auditable, with no promotion to branch-wide L3.

### 6. Dynamic Databases and Open-Status Discipline

Clark Kimberling's *Encyclopedia of Triangle Centers* (ETC) is a growing research database. B3 does not turn the largest identifier seen on one visit into a permanent “total number of centers,” nor does database inclusion amount to a classification of every possible center. Each citation must record its access date, entry identifier, coordinate form, name, and accompanying proof or reference.

Open problems are registered individually, with no single open/closed verdict for the whole branch. Any later entry on poristic families, classifications of special curves, characterizations of center functions, or computer discoveries must state:

- the exact proposition and its permitted nondegenerate range;
- whether the evidence is a published theorem, preprint claim, database assertion, or numerical conjecture;
- the availability of a readable proof, formal certificate, or external independent review;
- dated unknowns rather than an undated “still open.”

This round is not an exhaustive current-status review of such dynamic entries. It therefore awards no L4 and produces no falsely exhaustive problem list.

### 7. Interfaces with Closure Levels

- **Future L1**: may apply only to a frozen finite T01—T08 corpus of object and problem cards; coverage, deduplication, and failure paths must all be audited.
- **Future L2**: requires separate authorization for axioms and definitions, core theorems, methods and failure analysis, exercises with solutions, and research boundaries. The two survey documents are not a treatise.
- **Future L3 candidates**: only a theory with an explicit signature, a finite formula fragment, or a specified domain—for example, a finite configuration fragment reducible to RCF—together with a general proof. It must not cover the whole ETC, arbitrary curves, or every higher-order statement.
- **L4**: not a goal of this round. A rich classical literature does not imply that every open problem can be eliminated in one finite construction project.

### 8. Further-Construction Gates and the Present Stop Line

If L1 is later authorized, the proposed order is: freeze the corpus → define object-card templates → complete deduplicated T01—T08 registration → audit theorem dependencies → isolate degeneracies and dynamic entries → conduct a whole-book review. L2, if authorized, requires a separately scoped four-module treatise rather than relabelling L1 documents as a textbook.

This round stops after acceptance of the *Survey* and *Monographs and Primary Sources*. The current ledger may say only “surveyed; construction awaits authorization,” never “closed.” Sources and reading depth are recorded in [*Monographs and Primary Sources*](专著与原始文献·Monographs%20and%20Primary%20Sources.md).
