# C4 平面解析几何·Plane Analytic Geometry｜简要说明

> **档案性质**：封闭分支前辈工作补档，不是正式教程，也不表示重新开放施工。  
> **状态快照**：2026-12-03。  
> **本分支代码**：C4。  
> **本目录文件**：本说明、《测绘》、《专著与原始文献》。  
> **核心提醒**：本分支的 L2 是“教材正典已经存在，无需按本计划重复编写”的项目管理判断；它不是整个平面坐标几何的逻辑闭合、可判定性证明或开放问题清零证明。

## 一、一句话定位

平面解析几何以坐标、方程和变换研究平面中的点、直线、圆、圆锥曲线及其推广；其前辈工作从古典圆锥曲线和多地域代数—几何传统，发展到笛卡尔坐标、实与复代数曲线、射影闭包、实闭域算法、稳健计算和离散几何。本计划保留其 **L2 教程闭合**，同时把可判定的有限一阶半代数片段、较广的代数曲线理论、含切线曲率的分析问题、任意点集问题和离散组合问题分层登记。

## 二、范围表

| 层次 | 本档案登记的对象 | 不应误写成的结论 |
|---|---|---|
| 前史 | Apollonius 的圆锥曲线综合理论；Pappus 的轨迹问题；Omar Khayyam 以圆锥曲线交点处理三次方程；Oresme 的量的图形表示 | 把前坐标传统直接追认为现代直角坐标系，或把多地域材料压缩为单一“发明者”注脚 |
| 近代坐标化 | Fermat 的轨迹方程、Descartes 的几何代数化，以及后续教科书对坐标、符号和方程的规范化 | 把 Fermat 不同著作混成一篇，或把成文、手稿流传、首次刊印和现代译本混成一年 |
| 基础正典 | 点、向量、距离、定比分点、行列式面积、直线、圆、斜率、平行、垂直、等距、相似、仿射变换 | 只记公式而省略坐标系、分母、非退化、定义域和实点条件 |
| 二次曲线 | 一般二次方程、主轴化、不变量、焦点—准线、切线、极线、退化与空集 | 把 \(B^2-4AC\) 的符号当成全部实仿射分类，或把复射影分类直接当作实仿射分类 |
| 射影接口 | 齐次坐标、无穷远直线、对偶、交比、实与复射影圆锥曲线 | 把“平行线在无穷远处相交”误读为欧氏平面内新增了一个普通点 |
| 代数曲线接口 | 高次多项式曲线、结式、奇点、交点数、Bézout 定理、实代数集 | 把二次曲线教程扩充成“一切曲线均已分类”；Bézout 计数省略代数闭域、射影平面、重数和无公共分量条件 |
| 形式代数片段 | 有限多项式等式与不等式、布尔组合、一阶实变量量词、半代数集、实闭域量词消去 | 从 RCF 可判定推出“所有几何、任意曲线、任意点集或含自然数参数的问题均可判定” |
| 精确与数值算法 | 线性代数、判别式、结式、Gröbner 基、实根隔离、CAD、几何谓词、区间证书、条件数与正交距离拟合 | 把符号可解当作实际高效，或把浮点残差很小当作相交、相切、共线的证明 |
| 分析与离散接口 | 一般光滑曲线的切线、曲率、弧长；单位距离、点线关联、平面染色等 | 因对象画在坐标平面中，就认定其属于同一个可判定理论或已由二次曲线正典覆盖 |
| 高等接轨 | 线性代数、微积分、射影几何、代数几何、实代数几何、微分几何、组合几何、计算几何和模型论 | 把“存在接轨文献”写成“本项目已经证明相应高等定理” |

## 三、前辈工作的十一条主线

### 3.1. 圆锥曲线综合理论是前史，不是现代坐标的误标

Apollonius 以直径、纵标线、切线和圆锥曲线之间的关系建立了高度系统的综合理论。这些关系后来可以译为方程，但“可译成方程”不等于原作者已经使用现代坐标变量和函数图像。Pappus 的轨迹与作图问题同样属于问题史和知识保存史，不能只按后世公式反向排名。

### 3.2. 多地域代数—几何接口改变了问题类型

Omar Khayyam 用圆锥曲线交点讨论三次方程，是代数问题与几何构型相互转换的重要节点；Oresme 以经度、纬度式的图形表示性质和运动，为量的可视化提供了前史。中国传统中的方程、测量、方格和地图也应按各自算法与用途研究。具有“坐标样特征”并不足以证明存在同一套解析几何概念，更不能抹去不同知识传统的独立问题意识。

### 3.3. Fermat 与 Descartes 的坐标化必须分著作、分年代

Descartes 的 *La Géométrie* 于 1637 年作为《方法论》附录刊印，核心不只是“画两条互相垂直的轴”，而是以代数运算重新组织几何构造和曲线问题。Fermat 的 *Ad locos planos et solidos isagoge* 以方程研究平面与立体轨迹，成文和手稿年代在史学叙述中有 1629、1636、1637 等不同层级表述，1679 年首次正式出版则须单列。其切线与极值著作不能和该轨迹著作混题登记。

### 3.4. 教科书规范化把方法变成可继承正典

Wallis、Jan de Witt、van Schooten 及后世作者逐步把圆锥曲线方程、坐标变换和曲线分类整理为可教学体系。Euler 的 *Introductio in analysin infinitorum* 第二卷把曲线纳入无穷分析的统一视野。现代教材中的标准形式、焦点参数、切线公式和判别式并不是 1637 年一次性出现的成品，而是长期重写的结果。

### 3.5. 线性代数与变换群重新组织了解析几何

向量、矩阵、内积和行列式把距离、面积、共线、正交及线性方程纳入统一计算。平移、旋转、反射、位似和仿射变换又说明：同一方程在不同群作用下有不同不变量。Klein 的变换群观点使“研究哪种几何”转化为“在哪个群下研究哪些不变量”，但度量、仿射和射影结论仍不可相互无条件搬用。

### 3.6. 齐次坐标与射影闭包统一了特殊情形

以 \([x:y:1]\) 表示仿射点，以第三个坐标为零表示无穷远点，可以统一处理平行、方向、对偶和圆锥曲线在无穷远直线上的交点。Möbius 的重心坐标与 Plücker 的解析—射影工作是关键节点。射影闭包不是对原平面几何的无损替代：距离、角度、介于性和通常的椭圆—抛物线—双曲线三分在射影层会发生改变或失去原义。

### 3.7. 从二次曲线走向代数曲线，分类目标发生根本变化

高次曲线引入多个分支、奇点、虚交点、重数、参数化与双有理等价等问题。Bézout 定理提供了强有力的交点计数框架，但只在明确条件下成立。实代数几何还必须处理复数方法看不见的实点空缺、连通分支、符号条件和半代数集；因此“次数固定”并不等于“实几何结构已经简单”。

### 3.8. 实闭域给出了明确片段的判定与转移原则

当命题能写成有限一阶实闭域公式，即由多项式等式、不等式、布尔连接和实变量量词组成时，可借 Tarski 的量词消去与判定理论处理。Collins 的柱形代数分解及后续算法把原则性判定推进为计算代数路线。实闭域之间的初等等价也解释了为何某些有限代数约束的实解可转移为实代数数解，但这不自动给出最简构造、短小证明或实际可承受的运行时间。

### 3.9. 精确算法与几何机器证明各有输出和缺口

线性求解、结式、Gröbner 基、特征列、实根隔离、实代数数编码和 CAD 解决的任务不同。几何定理机器证明还需显式处理非退化条件、构型分支、存在性与结论方向。一个在一般位置成立的恒等式不自动覆盖全部退化图；一张数值图也不构成全称证明。输出是真值、量词自由公式、样本点、连通分解还是可读证明，必须分别说明。

### 3.10. 数值稳健性本身成为理论对象

近切交点、几乎平行的直线和几乎共线的点会放大输入误差。方向、内切圆等谓词即使在数学上只是多项式符号判断，也可能因浮点舍入给出相互矛盾的结果。Shewchuk 的自适应精度谓词、精确几何计算、区间证书和符号—数值混合算法分别提供保证；正交距离拟合、SVD 和条件数则连接数据拟合与数值线性代数。

### 3.11. 离散几何证明“教材闭合”不等于“问题闭合”

Erdős 单位距离问题、不同距离问题、Hadwiger–Nelson 平面色数和点线关联都可用极短的坐标语言表达，却引出极深的组合、代数和数论工作。Guth–Katz 对不同距离问题的突破、2026 年单位距离猜想被反驳，以及 2026 年“平面不可五色”的预印本主张，都必须按证据层级登记。这些问题不是否定基础坐标教材，而是否定“基础教材已经写完，所以平面上的数学问题也写完”的推理。

## 四、L2 的准确含义与形式边界

### 4.1 L2 保留什么

L2 保留的是以下管理判断：坐标、直线、圆和二次曲线的标准教程已经多代正典化，本项目没有必要另造一套“公理—定理—方法—习题”正文来取代既有教材。前辈工作补档的目的，是给出范围、概念依赖、原始文献、算法接口和误读警戒，方便后续研究定位。

因此，本目录**不启动正式教程施工**，不重新编写完整的圆锥曲线课程，也不把 L2 改写为 L3。若未来确需新增专题，应先证明它不属于单纯教材重复，并另行审查分支状态。

### 4.2 哪些命题可以进入 RCF 判定路线

设所有系数均为明确给出的有理数或已编码实代数数，命题只含有限多个实变量、有限多个多项式等式与严格或非严格不等式，并允许布尔组合和一阶实变量量词。例如，“是否存在实点同时位于两条给定圆锥曲线上”“给定参数下，某点是否落在椭圆内部且不在另一条直线下方”“是否存在公共切点”都可在适当的非退化与定义域条件下形式化。

其基本语言可示意为：

\[
\varphi\quad::=\quad p=0\ \mid\ p>0\ \mid\ p\ge 0\ \mid\
\neg\varphi\ \mid\ \varphi\land\varphi\ \mid\ \varphi\lor\varphi\
\mid\ \exists x\,\varphi\ \mid\ \forall x\,\varphi,
\]

其中 \(p\) 是允许系数环上的多项式。该语言可以表达半代数集及其一阶性质，并可通过实闭域量词消去获得原则上的判定。高次多项式曲线并不会仅因次数大于二就自动离开这一片段；真正决定边界的是**系数、量词、函数、参数和集合语言**，不是图形看起来是否复杂。

### 4.3 二次曲线判别式不是完整分类定理

一般实二次方程可写为

\[
Ax^2+Bxy+Cy^2+Dx+Ey+F=0,
\]

其二次项和完整二次曲线矩阵分别涉及

\[
Q_2=\begin{pmatrix}A&B/2\\B/2&C\end{pmatrix},
\qquad
Q=\begin{pmatrix}
A&B/2&D/2\\
B/2&C&E/2\\
D/2&E/2&F
\end{pmatrix}.
\]

\(B^2-4AC=-4\det Q_2\) 主要区分二次项的椭圆型、抛物型和双曲型。完整实分类还必须考察 \(\det Q\)、秩、符号差、平移与旋转后的常数项以及实点是否存在。\(B^2-4AC>0\) 可以对应实椭圆、空椭圆型或退化点型等情形；\(B^2-4AC=0\) 也可能对应抛物线、两条平行线、重合直线或空集。任何速记判别表都必须把这些条件写全。

### 4.4 不能从有限片段继承的结论

以下对象不能仅因“可以画在坐标平面上”就被自动纳入 RCF 判定承诺：

- 含 \(\sin x\)、\(e^x\)、一般对数或角度自身混合出现的超越曲线与方程；
- 切线、曲率、弧长、面积等需要极限、导数、积分或函数空间的一般命题；
- 次数、项数或频率由自然数变量控制，并对该自然数作量词化的问题族；
- 任意点集、任意函数、二阶量词、拓扑性质或测度论命题；
- 无限多约束、无限构造过程和完整周期或级数表达；
- 要求最短证明、最佳作图步骤、可读证明或最优数值稳定性的元问题。

这些对象中有些可在更强的特殊理论里获得正面结果，有些可转化成有限代数子问题，有些具有不可判定或高复杂性边界；不能在没有指定语言时给“解析几何整体”贴一个统一可判定标签。

### 4.5 可判定、可行、稳健和已证明是四件事

1. **可判定**：存在在有限步内给出正确答案的算法。
2. **计算可行**：对目标输入规模，资源消耗和实现复杂度可以接受。
3. **数值稳健**：舍入、输入扰动和退化近邻不会破坏所要求的输出保证。
4. **证明可检查**：结论附有可独立核验的推导、证书或形式化对象。

Canny 的实数存在理论 PSPACE 上界、一般包含关系 \(\mathrm{NP}\subseteq\exists\mathbb R\subseteq\mathrm{PSPACE}\)、实量词消去的双指数最坏构造，以及某个具体二次方程的秒解，描述的不是同一层级。\(\exists\mathbb R\) 相对于 NP 和 PSPACE 的精确位置也不能写成已经解决。

## 五、对旧登记册的待审核澄清

旧登记写：

> 教科书体系完备，无已知语料缺口。

作为“不重复编写标准教程”的项目理由，这句话可以保留；但若把“无已知语料缺口”理解为“文献、开放问题或形式边界均不存在”，则过宽。本档案已经列出：Fermat 年代需分层、完整实分类需补非退化条件、射影与实仿射分类不可混用、RCF 只覆盖指定语言、稳健计算有独立文献，离散几何还存在活跃进展。

**建议澄清为**：

> 平面解析几何的坐标、直线、圆和二次曲线教材正典已经完备，本项目不重复施工，维持 L2。该级别不涉及整个坐标几何的可判定性，也不表示高次实代数曲线、超越曲线、任意点集、计算复杂性和离散几何开放问题已经解决。有限一阶半代数片段可接入实闭域算法，其他对象须按语言、系数、量词与证明要求另行登记。

此处只登记澄清建议，**本更新包没有修改总登记册**。

## 六、文件与阅读顺序

1. **先读本说明**：确定 L2 的管理含义、对象范围和不应继承的结论。
2. **再读《测绘》**：按历史、坐标与变换、直线圆与二次曲线、射影接口、形式片段、精确算法、数值稳健性、复杂性、开放问题和高等接轨展开。
3. **最后读《专著与原始文献》**：按 P（原始文献）、H（史学）、T（教材）、F（形式与代数算法）、N（数值与计算几何）、O（开放问题与离散几何）查书查文。
4. **实际使用文献时**：核对原作年、手稿流传年、首次刊印年、卷期年、翻译版、修订版和在线版本；出版社页面、DOI、作者公开稿和预印本分别标注，不用来源不明的专著 PDF。

## 七、总判断

C4 维持 **L2 教程闭合**。这个判断足够防止重复编写基础教材，却不足以承担“整个平面解析几何已经逻辑闭合”的数学含义。最稳妥的总括是：

> **基础正典不重写；有限代数片段可精确处理；高次与实代数对象另接专门理论；分析、任意集合和离散问题逐项判定；数值近似不冒充证明；开放问题按日期和证据级别持续更新。**

---

# English Version

# C4 Plane Analytic Geometry | Brief Overview

> **Archive status**: predecessor-work documentation for a closed branch, not a formal textbook and not a reopening of construction.  
> **Status snapshot**: 2026-12-03.  
> **Branch code**: C4.  
> **Files in this directory**: this overview, *Survey*, and *Monographs and Primary Sources*.  
> **Central warning**: L2 is a project-management judgement that a canonical textbook treatment already exists and need not be duplicated. It is not a proof of logical closure or decidability for coordinate geometry as a whole, nor a claim that its open problems have disappeared.

## 1. One-sentence orientation

Plane analytic geometry uses coordinates, equations, and transformations to study points, lines, circles, conics, and their extensions in the plane. Its predecessor work runs from classical conic theory and multiple algebraic–geometric traditions through Cartesian coordinates, real and complex algebraic curves, projective completion, real-closed-field algorithms, robust computation, and discrete geometry. The project retains **L2, textbook closure**, while separating the decidable finite first-order semialgebraic fragment, broader algebraic-curve theory, analytic questions involving tangents and curvature, arbitrary point-set questions, and discrete combinatorial problems.

## 2. Scope table

| Level | Objects registered in this archive | Conclusions that must not be drawn |
|---|---|---|
| Prehistory | Apollonius’s synthetic conics; Pappus’s locus problems; Omar Khayyam’s use of conic intersections for cubic equations; Oresme’s graphical representation of quantities | Retrospectively identifying pre-coordinate traditions with the modern rectangular coordinate system, or reducing multiple regional traditions to a footnote about one inventor |
| Early modern coordinatization | Fermat’s equations for loci, Descartes’s algebraization of geometry, and the later textbook normalization of coordinates, notation, and equations | Conflating Fermat’s distinct works, or collapsing composition, manuscript circulation, first printing, and modern translation into one date |
| Basic canon | Points, vectors, distance, section ratios, determinant area, lines, circles, slope, parallelism, perpendicularity, isometries, similarities, and affine maps | Recording formulas while omitting the coordinate system, denominators, nondegeneracy, domains, and real-point conditions |
| Conics | The general quadratic equation, principal axes, invariants, focus–directrix properties, tangents, polars, degeneracy, and empty real loci | Treating the sign of \(B^2-4AC\) as the entire real affine classification, or identifying complex projective classification with real affine classification |
| Projective interface | Homogeneous coordinates, the line at infinity, duality, cross-ratio, and real and complex projective conics | Reading “parallel lines meet at infinity” as the addition of an ordinary point inside the Euclidean plane |
| Algebraic-curve interface | Higher-degree polynomial curves, resultants, singularities, intersection numbers, Bézout’s theorem, and real algebraic sets | Claiming that the conic syllabus classifies every curve, or using Bézout’s count without an algebraically closed field, projective plane, multiplicities, and the no-common-component hypothesis |
| Formal algebraic fragment | Finitely many polynomial equations and inequalities, Boolean combinations, first-order real quantifiers, semialgebraic sets, and quantifier elimination over real closed fields | Inferring from RCF decidability that every geometric statement, arbitrary curve, arbitrary point set, or problem quantified over natural-number parameters is decidable |
| Exact and numerical algorithms | Linear algebra, discriminants, resultants, Gröbner bases, real-root isolation, CAD, geometric predicates, interval certificates, conditioning, and orthogonal-distance fitting | Equating symbolic solvability with practical efficiency, or a small floating-point residual with a proof of intersection, tangency, or collinearity |
| Analytic and discrete interfaces | Tangents, curvature, and arc length of general smooth curves; unit distances, point–line incidences, and plane coloring | Assuming that an object belongs to one decidable theory, or is covered by the conic canon, merely because it can be drawn in the coordinate plane |
| Advanced connections | Linear algebra, calculus, projective geometry, algebraic geometry, real algebraic geometry, differential geometry, combinatorial geometry, computational geometry, and model theory | Turning “an advanced reference exists” into “this project has proved the corresponding advanced theorem” |

## 3. Eleven lines of predecessor work

### 3.1 Synthetic conic theory is prehistory, not a mislabeled modern coordinate system

Apollonius developed a highly systematic synthetic theory through diameters, ordinates, tangents, and relations among conics. These relations can later be translated into equations, but translatability does not mean that the original author used modern coordinate variables and function graphs. Pappus’s locus and construction problems likewise belong to the history of problems and textual transmission, not merely to a retrospective ranking by modern formulas.

### 3.2 Multiple algebraic–geometric interfaces changed the kinds of questions asked

Omar Khayyam’s use of conic intersections to discuss cubic equations is a major instance of translation between algebraic problems and geometric configurations. Oresme’s graphical representation of qualities and motions through longitude- and latitude-like magnitudes supplies another strand of prehistory. Chinese traditions of equations, surveying, grids, and maps should be studied through their own algorithms and purposes. Coordinate-like features do not establish the presence of one identical analytic-geometry concept, and they certainly do not erase independent traditions of inquiry.

### 3.3 Fermat and Descartes require separate works and separate dates

Descartes’s *La Géométrie* was printed in 1637 as an appendix to the *Discours de la méthode*. Its importance lies not simply in drawing two perpendicular axes, but in reorganizing geometric construction and curve problems through algebraic operations. Fermat’s *Ad locos planos et solidos isagoge* studies plane and solid loci through equations. Historical accounts assign dates such as 1629, 1636, and 1637 to different stages of composition and manuscript circulation; its first formal publication in 1679 must be recorded separately. His work on maxima, minima, and tangents must not be catalogued under the same title as the locus treatise.

### 3.4 Textbook normalization turned a method into an inheritable canon

Wallis, Jan de Witt, van Schooten, and later authors progressively organized conic equations, coordinate changes, and curve classification into teachable systems. The second volume of Euler’s *Introductio in analysin infinitorum* placed curves within a unified analytic outlook. The standard forms, focal parameters, tangent formulas, and discriminants of modern textbooks were not completed at once in 1637; they emerged through a long sequence of rewriting and reordering.

### 3.5 Linear algebra and transformation groups reorganized analytic geometry

Vectors, matrices, inner products, and determinants unified computations of distance, area, collinearity, orthogonality, and linear equations. Translations, rotations, reflections, dilations, and affine maps show that one equation has different invariants under different groups. Klein’s group-theoretic viewpoint recast “which geometry?” as “which invariants under which transformation group?”, without making metric, affine, and projective conclusions interchangeable.

### 3.6 Homogeneous coordinates and projective completion unified special cases

An affine point can be represented by \([x:y:1]\), while points with third coordinate zero represent directions at infinity. This setting unifies parallelism, duality, and the intersections of conics with the line at infinity. Möbius’s barycentric coordinates and Plücker’s analytic–projective work are central milestones. Projective completion is not a lossless substitute for the original plane: distance, angle, betweenness, and the usual ellipse–parabola–hyperbola trichotomy change meaning or cease to be projective invariants.

### 3.7 Higher-degree curves changed the very aim of classification

Higher-degree curves introduce multiple branches, singularities, nonreal intersections, multiplicities, parametrization, and birational equivalence. Bézout’s theorem gives a powerful intersection-counting framework only under explicit hypotheses. Real algebraic geometry must additionally address empty real loci, connected components, sign conditions, and semialgebraic sets, which complex methods alone do not exhaust. Fixed degree therefore does not imply that the real geometry is already simple.

### 3.8 Real closed fields supply decision and transfer principles for a precise fragment

When a statement can be written as a finite first-order formula over real closed fields—using polynomial equations, inequalities, Boolean operations, and quantifiers over real variables—it falls within Tarski’s quantifier-elimination and decision theory. Collins’s cylindrical algebraic decomposition and its successors turned decidability in principle into a major algorithmic programme. Elementary equivalence of real closed fields also explains why solutions to certain finite algebraic constraints can be transferred to real algebraic solutions. None of this automatically supplies the simplest construction, a short proof, or an affordable running time.

### 3.9 Exact algorithms and mechanical geometry proving have distinct outputs and gaps

Linear solving, resultants, Gröbner bases, characteristic sets, real-root isolation, real-algebraic-number encodings, and CAD perform different tasks. Mechanical geometry proving must also make nondegeneracy conditions, configuration branches, existence, and the direction from hypotheses to conclusion explicit. An identity valid in general position does not automatically cover every degenerate diagram, and a numerical picture is not a universal proof. A truth value, a quantifier-free formula, sample points, a connectivity decomposition, and a human-readable proof are different outputs.

### 3.10 Numerical robustness became a theoretical subject in its own right

Nearly tangent intersections, almost parallel lines, and nearly collinear points amplify input errors. Orientation and incircle predicates may be polynomial sign tests mathematically, yet floating-point rounding can make their computed answers mutually inconsistent. Shewchuk’s adaptive-precision predicates, exact geometric computation, interval certificates, and symbolic–numeric hybrids offer different guarantees. Orthogonal-distance fitting, the SVD, and condition numbers connect geometric fitting with numerical linear algebra.

### 3.11 Discrete geometry disproves the inference from textbook closure to problem closure

The Erdős unit-distance problem, the distinct-distances problem, the Hadwiger–Nelson chromatic number of the plane, and point–line incidence questions all have short coordinate formulations but lead into deep combinatorics, algebra, and number theory. Guth–Katz on distinct distances, the 2026 disproof of the unit-distance conjecture, and the 2026 preprint claim that the plane is not five-colorable must be registered with separate evidence levels. These developments do not refute elementary coordinate textbooks; they refute the inference that finished elementary textbooks finish all mathematics in the plane.

## 4. The precise meaning of L2 and the formal boundary

### 4.1 What L2 retains

L2 records the following management judgement: canonical treatments of coordinates, lines, circles, and conics have existed for generations, and the project has no need to replace them with another self-contained “axioms–theorems–methods–exercises” textbook. The purpose of predecessor-work documentation is to map scope, conceptual dependencies, primary sources, algorithmic interfaces, and common misreadings so that later research can locate itself.

Accordingly, this directory **does not begin formal textbook construction**, does not rewrite a complete conic course, and does not promote L2 to L3. If a new topic is ever proposed, it must first be shown not to duplicate the standard canon, and the branch status must then be reviewed separately.

### 4.2 Which statements can enter the RCF decision route

Suppose that every coefficient is an explicitly given rational number or an encoded real algebraic number, and that the statement contains only finitely many real variables and finitely many polynomial equations and strict or non-strict inequalities, together with Boolean operations and first-order quantifiers over real variables. Questions such as “does a real point lie simultaneously on two given conics?”, “for given parameters, does a point lie inside an ellipse but not below another line?”, and “do the curves have a common point of tangency?” can be formalized after the relevant nondegeneracy and domain conditions have been made explicit.

A schematic grammar is

\[
\varphi\quad::=\quad p=0\ \mid\ p>0\ \mid\ p\ge 0\ \mid\
\neg\varphi\ \mid\ \varphi\land\varphi\ \mid\ \varphi\lor\varphi\
\mid\ \exists x\,\varphi\ \mid\ \forall x\,\varphi,
\]

where \(p\) is a polynomial over the permitted coefficient ring. This language expresses semialgebraic sets and their first-order properties and admits decision in principle through quantifier elimination over real closed fields. A polynomial curve does not leave this fragment merely because its degree exceeds two. The boundary depends on **coefficients, quantifiers, functions, parameters, and set language**, not on how complicated the picture looks.

### 4.3 A conic discriminant is not the complete classification theorem

A general real quadratic equation can be written

\[
Ax^2+Bxy+Cy^2+Dx+Ey+F=0.
\]

Its quadratic part and the matrix of the full conic are respectively encoded by

\[
Q_2=\begin{pmatrix}A&B/2\\B/2&C\end{pmatrix},
\qquad
Q=\begin{pmatrix}
A&B/2&D/2\\
B/2&C&E/2\\
D/2&E/2&F
\end{pmatrix}.
\]

The quantity \(B^2-4AC=-4\det Q_2\) primarily separates elliptic, parabolic, and hyperbolic quadratic-part types. A complete real classification also requires \(\det Q\), rank, signature, the constant term after translation and rotation, and the existence of real points. The case \(B^2-4AC>0\) can include a real ellipse, an empty elliptic locus, or a degenerate point locus; \(B^2-4AC=0\) can include a parabola, two parallel lines, a repeated line, or an empty locus. Every abbreviated decision table must preserve these conditions.

### 4.4 Conclusions that cannot be inherited from the finite fragment

The following objects do not enter an RCF decision promise merely because they can be drawn in a coordinate plane:

- transcendental curves and equations involving \(\sin x\), \(e^x\), general logarithms, or an angle occurring both inside and outside such functions;
- general statements about tangents, curvature, arc length, area, or other notions requiring limits, derivatives, integrals, or function spaces;
- families in which degree, number of terms, or frequency is controlled by a natural-number variable that is itself quantified;
- arbitrary point sets, arbitrary functions, second-order quantification, topology, or measure-theoretic statements;
- infinitely many constraints, infinite constructions, or complete periodic and series expansions;
- meta-questions asking for the shortest proof, optimal construction sequence, readable proof, or best numerical stability.

Some of these objects have positive results in stronger special theories, some can be reduced to finite algebraic subproblems, and some carry undecidability or high-complexity boundaries. Without specifying a language, there is no single meaningful decidability label for “analytic geometry as a whole.”

### 4.5 Decidable, feasible, robust, and proved are four different properties

1. **Decidable**: an algorithm exists that returns the correct answer in finitely many steps.
2. **Computationally feasible**: resource use and implementation complexity are acceptable at the target input size.
3. **Numerically robust**: rounding, input perturbations, and near-degeneracy do not destroy the promised output guarantee.
4. **Checkably proved**: the conclusion is accompanied by an independently verifiable derivation, certificate, or formal object.

Canny’s PSPACE upper bound for the existential theory of the reals, the general inclusions \(\mathrm{NP}\subseteq\exists\mathbb R\subseteq\mathrm{PSPACE}\), doubly exponential worst-case constructions for real quantifier elimination, and the instantaneous solution of one small quadratic system are statements at different levels. Nor is the precise position of \(\exists\mathbb R\) relative to NP and PSPACE known and settled.

## 5. Proposed clarification of the old registry entry

The old entry states:

> The textbook system is complete, and no known corpus gap exists.

This is defensible as a project reason not to duplicate a standard course. It becomes too broad if “no known corpus gap” is read as “there are no bibliographic, formal, or open-problem gaps.” This archive identifies several necessary qualifications: Fermat’s dates require separate stages; full real classification needs nondegeneracy conditions; projective and real affine classifications cannot be interchanged; RCF covers only its specified language; robust computation has its own literature; and discrete geometry continues to develop.

**Proposed clarification**:

> The textbook canon for coordinates, lines, circles, and conics in plane analytic geometry is complete, and the project will not duplicate it; C4 therefore remains L2. This level makes no claim of decidability for coordinate geometry as a whole and does not assert that higher-degree real algebraic curves, transcendental curves, arbitrary point sets, computational complexity, or open problems in discrete geometry have been settled. The finite first-order semialgebraic fragment can be connected to real-closed-field algorithms; every other object must be classified by language, coefficients, quantifiers, and proof requirements.

Only the proposed clarification is recorded here; **this update package does not modify the general registry**.

## 6. Files and reading order

1. **Read this overview first** to fix the managerial meaning of L2, the object boundary, and the conclusions that cannot be inherited.
2. **Continue with the *Survey*** for history, coordinates and transformations, lines, circles and conics, projective interfaces, formal fragments, exact algorithms, numerical robustness, complexity, open problems, and advanced connections.
3. **Use *Monographs and Primary Sources* last**, looking up P (primary works), H (history), T (textbooks), F (formal and algebraic algorithms), N (numerical and computational geometry), and O (open problems and discrete geometry).
4. **When consulting a source**, distinguish composition, manuscript circulation, first printing, issue year, translation, revised edition, and online version. Identify publisher pages, DOIs, author manuscripts, and preprints separately; do not use unexplained copies of copyrighted books.

## 7. Overall judgement

C4 remains **L2, textbook closure**. This judgement is sufficient to prevent duplication of an elementary course, but it cannot bear the mathematical meaning of logical closure for plane analytic geometry as a whole. The safest summary is:

> **Do not rewrite the basic canon; treat the finite algebraic fragment exactly; connect higher-degree and real algebraic objects to their specialized theories; classify analytic, arbitrary-set, and discrete problems individually; never substitute numerical approximation for proof; and update open problems by date and evidence level.**
