# C3 三角学·Trigonometry｜简要说明

> **档案性质**：封闭分支前辈工作补档，不是正式教程，也不表示重新开放施工。  
> **状态快照**：2026-12-03。  
> **本分支代码**：C3。  
> **本目录文件**：本说明、《测绘》、《专著与原始文献》。  
> **核心提醒**：三角学作为一个历史与数学整体，不能被压缩为“若干特殊角、恒等式和正余弦定理”；更不能因为其中一个单位圆代数片段可判定，就宣称完整实三角理论可判定。

## 一、一句话定位

三角学研究角、旋转、周期与度量之间的关系，其前辈工作从弦表、半弦、球面天文学和测量术，发展到平面与球面三角、复指数、正交函数、谱分解和调和分析；在本计划中，它的“L3 已完成”**仅保留给明确界定的有限单位圆代数片段**，完整实正弦理论则必须登记为不可判定边界。

## 二、范围表

| 层次 | 本档案登记的对象 | 不应误写成的结论 |
|---|---|---|
| 前史与测量 | 巴比伦、埃及及各地测量、勾股、弧矢和天文学传统 | 把有争议的泥板解释或勾股方法直接称为现代三角函数表 |
| 古典与球面传统 | Hipparchus、Ptolemy 的弦表传统；印度半弦；阿拉伯与伊斯兰学者的平面、球面三角；中国历算与测量中的相关方法 | 单一起源、单线传播，或把球面三角降为平面公式的附庸 |
| 近代三角学 | Regiomontanus、Viète、de Moivre、Euler；符号化、函数化、解析化 | 把成书年、手稿年、首次刊印年和现代译本混成一年 |
| 核心平面理论 | 单位圆、弧度、六个常用三角函数、加法公式、恒等式、解三角形、反函数分支 | 只背特殊角表，忽略定义域、周期与多值性 |
| 核心球面理论 | 球面三角形、边与角的余弦定理、正弦定理、对偶与极三角形、面积和球面盈量 | 把欧氏平面正余弦定理未经修改地搬到球面 |
| 精确代数片段 | 有限单位圆约束、固定整数线性角度组合、有理表达、RCF 一阶公式 | “一切含三角函数的命题都能经万能代换判定” |
| 完整实三角理论 | 有序实域上的全局正弦、周期、整数可定义性 | 从 RCF 的可判定性错误继承完整三角理论的可判定性 |
| 数值与认证 | 自变量约化、Taylor／多项式逼近、CORDIC、区间算法、正确舍入 | 把高准确度近似、恒等式证明和形式可判定性混为一谈 |
| 高等接轨 | Fourier 分析、复分析、谱理论、表示论、代数数论、解析几何、模型论 | 把“使用了正弦”当作这些领域已经完成的证明 |

## 三、前辈工作的十条主线

### 1. 从弦、半弦到函数

早期核心对象不是现代坐标系中的函数图像，而是圆中角与弦、弧与半弦的关系及其表。Hipparchus 的弦表传统、Ptolemy《天文学大成》的弦表与球面天文学、印度天文学中的半弦和正弦表，分别构成不同的问题结构与计算传统。现代“正弦函数”是后续抽象的结果，不能原封不动投射回所有古代表。

### 2. 球面天文学推动独立理论

球面三角并非平面三角的简单附属。天文定位、黄道与天球坐标要求处理大圆、球面角、极三角形和球面盈量。Nasir al-Din al-Tusi 等学者的论著必须作为理论史的主线，而不是欧洲近代三角学的注脚。

### 3. 多地域测量与历算传统

中国传统的勾股、重差、弧矢、割圆和历算方法提供了测量与圆弧计算的重要背景，但“具有相通问题”不等于“已经具有同一套三角函数概念”。明末历算编译中，《大测》《割圆八线表》《测量全义》及相关《崇祯历书》工作，应按具体书种、编译者、版刻和年代核对；1607 年《几何原本》前六卷翻译不等于系统三角学已经传入。

### 4. 近代符号化与解析化

Regiomontanus 的 *De Triangulis Omnimodis* 约成书于 1460 年代，1533 年首次刊印，两个年份不可合并。Viète 的代数化、de Moivre 的复数关系、Euler 的函数与无穷分析，使三角学逐步从“解三角形”转向指数、级数、复变量和一般周期现象。

### 5. 平面三角形的计算核心

单位圆定义、弧度、周期、奇偶性、和差与倍角公式、正弦定理、余弦定理、面积公式，以及边角的适定条件，共同组成平面部分。关键不只是公式列表，而是何时有解、何时两解、何时无解，以及反三角函数选取哪一个分支。

### 6. 球面与非欧几何接口

单位球面的球面余弦定理同时连接球面三角、内积、测地距离和常曲率几何。不同曲率下公式采用普通或双曲三角函数；极限过程揭示欧氏公式与常曲率公式的关系。这是接轨微分几何、非欧几何和相对论的入口，但不能用形式类比替代曲率约定。

### 7. 有理角、特殊值与代数数论

固定有理倍数的 \(\pi\) 对应单位根，\(2\cos(2\pi k/n)\) 是代数整数。Niven 定理给出有理角正弦取有理值的严格分类；Lehmer 的次数公式、Watkins–Zeitlin 的最小多项式工作，把“特殊角表”升级为分圆域、迹与代数次数问题。

### 8. 可判定片段与不可判定整体

单位圆上的点可用 \((u,v)\) 与 \(u^2+v^2=1\) 表示，固定整数倍角可用多项式递推表示；在有限、固定的语言片段内，可转成实闭域问题。相反，完整实正弦理论可定义 \(\pi\) 与整数，因而不可判定。这两个结论并不矛盾，因为输入语言、量词范围和允许的表达不同。

### 9. 数值实现成为独立理论

浮点实现必须处理大幅角度约化、舍入误差、条件数、逼近区间和异常分支。Payne–Hanek 方法、CORDIC、Taylor／minimax 逼近、区间算法、Ziv 策略和 Table Maker’s Dilemma 分别解决不同问题。计算器显示一致不是恒等式证明，高置信近似也不是正确舍入证书。

### 10. 从三角函数到谱与调和分析

Fourier 级数把三角函数族置于正交性、收敛、函数空间和算子谱之中；球面调和、群表示、傅里叶变换和小波进一步改变“用正弦余弦分解”的含义。此处应追踪函数空间、测度、收敛模式和算子，而不是把 Euler 公式当作全部分析基础。

## 四、L3 的准确含义

### 4.1 可以保留的判定结论

设公式只含有限多个角度变量 \(x_1,\ldots,x_m\)，每个角通过 \(u_i=\cos x_i,v_i=\sin x_i\) 与约束

\[
u_i^2+v_i^2=1
\]

进入；只允许固定的整数线性角度组合、固定的多重角展开，以及正弦、余弦和定义域明确的有理式。等式、不等式、布尔组合和有限一阶量词可在此基础上组成公式。经过乘法公式、分母非零条件和必要的有限分案，可送入实闭域算法。因此，这个**有限单位圆代数片段**具有原则上的精确判定路线。

半角正切代换是另一条路线：

\[
t=\tan(x/2),\qquad
\sin x=\frac{2t}{1+t^2},\qquad
\cos x=\frac{1-t^2}{1+t^2}.
\]

实参数 \(t\) 不覆盖单位圆点 \((-1,0)\)，对应 \(x=(2k+1)\pi\)；正切本身的定义域也必须保留。去分母时，分母非零条件不能删除。

### 4.2 不能从这个结论推出的内容

上述结论不自动处理：

- \(\sin x=x\) 这类角度自身仍作为实变量出现的混合方程；
- \(\sin(nx)\) 中自然数参数 \(n\) 也作为输入的量词化问题族；
- 反三角函数的完整数值分支与所有周期解；
- 无穷级数、Fourier 分析的一般命题；
- 任意函数、集合、二阶量词或完整实正弦理论；
- 角度模 \(2\pi\) 的商结构与完整周期解集的自动输出。

单位圆上的一个点与“所有相差 \(2k\pi\) 的角”不是同一数据类型。固定有理倍数 \(\pi\) 的特殊角可以用单位根编码，但 RCF 并没有一般超越常数 \(\pi\) 的内建有限代数表示。

### 4.3 完整实正弦理论的边界

在有序实域加入全局正弦后，可把 \(\pi\) 定义为最小正零点：

\[
x>0\land\sin x=0\land
\forall y\,(0<y<x\rightarrow\sin y\ne0),
\]

继而用

\[
x\in\mathbb Z\iff\sin(\pi x)=0
\]

定义整数。整数及其算术进入结构后，完整一阶理论不可判定。因此，C3 不能无条件继承 C2 的 L3。

### 4.4 可判定不等于高效

Davenport–Heintz 关于实量词消去的双指数空间下界说明，相关构造也需要双指数时间，最坏情况资源需求可能极高；该结论依赖其公式与量词结构，不应简化成“每个 RCF 输入都必然双指数”。工程上仍需区分公式规模、量词交替、变量数、固定维度和专用算法。

## 五、对旧登记册的待审核校正

旧登记曾写：

> 经 tan(x/2) 万能代换，一切三角恒等式与三角条件等式归约为实闭域上的多项式问题，由塔斯基判定（C2）裁决。

**问题本质**：该句把“有限单位圆代数表达可转换”扩张为“完整三角语言可转换”，遗漏了混合角度、变量频率、周期商、反函数分支、无穷级数和定义域。英文旧句中的 “every trigonometric identity” 同样过宽。

**建议替换为**：

> 对明确界定的有限单位圆代数片段，可用单位圆约束、加法公式和半角正切有理参数化，在保留定义域、分母非零与缺失点的有限分案后，归约为实闭域问题。完整实三角理论、混合角度自身的方程、变量频率、反三角完整分支和无穷级数不在此宣称之内；完整实正弦理论不可判定。

此处只登记校正建议，**本更新包没有修改总登记册**。

## 六、文件与阅读顺序

1. 先读《测绘》第 1—4 节：取得多地域历史、核心公式与理论分层。
2. 再读《测绘》第 5—7 节：核对单位圆代数化、不可判定性、限制解析函数和实指数域。
3. 然后读第 8—10 节：区分精确算法、数值算法、复杂性与开放状态。
4. 最后按《专著与原始文献》的路线选读：不要从原典逐页通读开始，也不要把现代教材当作原始史证。

建议四条路线：

- **基础与教学**：Gelfand–Saul → Van Brummelen 的通史或短论 → 球面三角专门教材。
- **历史与跨地域**：Van Brummelen → Ptolemy、Aryabhata、al-Tusi 等原典研究入口 → 中国史专门研究。
- **形式与算法**：Marker／van den Dries → RCF 算法文献 → Richardson、Wang、Laczkovich 与实指数域文献。
- **数值实现**：Higham → Muller → Payne–Hanek、CORDIC 与正确舍入文献。

## 七、本轮没有做什么

- 没有撰写“公理—定理—方法—习题”四模块正式教程。
- 没有重新开放 C3，也没有修改章程、总登记册或其他分支。
- 没有把网络失败、限流或反自动访问当作文献不存在。
- 没有收录来源不明或受版权保护的专著 PDF；只登记出版社、馆藏、作者公开稿、预印本或明确公共领域入口。
- 没有把预印本写成正式期刊论文，也没有把模型完备、量词消去、o-minimal 和可判定当成同义词。
- 没有替所有“第一部”“首次”“最早”作未经原典核验的优先权断言。

---

# C3 Trigonometry｜Brief Overview

> **Nature of this archive**: a predecessor-work supplement for a closed branch, not a formal course and not a reopening of construction.  
> **Status snapshot**: 3 December 2026.  
> **Branch code**: C3.  
> **Files in this directory**: this overview, the Survey, and Monographs and Primary Sources.  
> **Central warning**: trigonometry, as a historical and mathematical whole, cannot be reduced to special angles, identities, and the sine and cosine rules. Nor can the decidability of one algebraic unit-circle fragment be promoted into decidability of the full theory of real trigonometry.

## 1. One-sentence positioning

Trigonometry studies relations among angles, rotations, periodicity, and measurement. Its predecessor work runs from chord tables, half-chords, spherical astronomy, and surveying to plane and spherical trigonometry, complex exponentials, orthogonal functions, spectral decomposition, and harmonic analysis. In this project, “L3 completed” is retained **only for an explicitly delimited finite algebraic unit-circle fragment**; the full first-order theory of the reals with global sine is registered as an undecidability boundary.

## 2. Scope table

| Level | Objects registered here | Conclusions that must not be drawn |
|---|---|---|
| Prehistory and measurement | Babylonian, Egyptian, and other traditions of surveying, right triangles, arcs, and astronomy | Calling a disputed tablet interpretation or a right-triangle method a modern trigonometric table |
| Classical and spherical traditions | The Hipparchus–Ptolemy chord tradition; Indian half-chords; plane and spherical trigonometry in Arabic and Islamic scholarship; related Chinese calendrical and surveying methods | A single-origin or single-line transmission story, or the reduction of spherical trigonometry to a corollary of plane formulas |
| Early modern trigonometry | Regiomontanus, Viète, de Moivre, Euler; symbolisation, functionalisation, and analyticity | Conflating composition, manuscript, first printing, and modern translation dates |
| Core plane theory | Unit circle, radians, six standard functions, addition formulas, identities, triangle solution, inverse branches | Memorising special-angle tables while ignoring domains, periods, and multivaluedness |
| Core spherical theory | Spherical triangles, cosine and sine rules, duality and polar triangles, area and spherical excess | Transferring Euclidean sine and cosine rules to the sphere without modification |
| Exact algebraic fragment | Finite unit-circle constraints, fixed integral linear angle combinations, rational expressions, RCF first-order formulas | “Every statement containing trigonometric functions is decidable by the universal substitution” |
| Full real trigonometric theory | Global sine over the ordered real field, periodicity, definability of the integers | Illegitimately inheriting RCF decidability for the full trigonometric theory |
| Numerics and certification | Argument reduction, Taylor and polynomial approximation, CORDIC, interval algorithms, correct rounding | Conflating accurate approximation, identity proving, and formal decidability |
| Advanced interfaces | Fourier analysis, complex analysis, spectral theory, representation theory, algebraic number theory, analytic geometry, model theory | Treating the mere appearance of sine as a completed proof in those fields |

## 3. Ten predecessor-work strands

### 3.1 From chords and half-chords to functions

The early central objects were not graphs of functions in a modern coordinate system, but relations among angles, chords, arcs, and half-chords, together with their tables. The Hipparchan chord-table tradition, Ptolemy’s chord tables and spherical astronomy in the *Almagest*, and Indian half-chord and sine tables represent different problem structures and computational traditions. The modern sine function is a later abstraction and must not be projected unchanged onto every ancient table.

### 3.2 Spherical astronomy motivates an independent theory

Spherical trigonometry is not a mere appendix to plane trigonometry. Astronomical positioning, the ecliptic, and celestial coordinates require great circles, spherical angles, polar triangles, and spherical excess. The treatises of Nasir al-Din al-Tusi and others belong to the main line of theoretical history, not to a footnote on European early modern trigonometry.

### 3.3 Pluriregional surveying and calendrical traditions

Chinese right-triangle, double-difference, arc-and-sagitta, circle-division, and calendrical methods form an important background for measurement and arc computation. Shared problems, however, do not establish an identical concept of trigonometric function. In late Ming calendrical compilation, *Da Ce*, *Ge Yuan Ba Xian Biao*, *Ce Liang Quan Yi*, and related *Chongzhen Lishu* work must be checked by title, compiler, printing, and date. The 1607 translation of the first six books of Euclid’s *Elements* is not equivalent to a completed transmission of systematic trigonometry.

### 3.4 Early modern symbolisation and analyticity

Regiomontanus’s *De Triangulis Omnimodis* was composed around the 1460s and first printed in 1533; these dates must remain distinct. Viète’s algebraisation, de Moivre’s complex-number relations, and Euler’s treatment of functions and infinite analysis gradually shifted trigonometry from triangle solving towards exponentials, series, complex variables, and general periodic phenomena.

### 3.5 The computational core of plane triangles

Unit-circle definitions, radians, periodicity, parity, sum and multiple-angle formulas, the sine and cosine rules, area formulas, and the well-posedness of side–angle data jointly constitute the plane core. The issue is not merely a list of formulas, but when a solution exists, when two solutions exist, when none exists, and which inverse-trigonometric branch is selected.

### 3.6 Interfaces with spherical and non-Euclidean geometry

The spherical cosine rule on the unit sphere connects spherical trigonometry, inner products, geodesic distance, and constant-curvature geometry. At different curvatures, ordinary or hyperbolic trigonometric functions enter the formulas, and limiting processes expose the relation between Euclidean and constant-curvature formulas. This is an interface with differential geometry, non-Euclidean geometry, and relativity, but formal analogy cannot replace explicit curvature conventions.

### 3.7 Rational angles, special values, and algebraic number theory

Fixed rational multiples of \(\pi\) correspond to roots of unity, and \(2\cos(2\pi k/n)\) is an algebraic integer. Niven’s theorem gives a rigorous classification of rational sine values at rational multiples of \(\pi\); Lehmer’s degree formula and the minimal-polynomial work of Watkins–Zeitlin upgrade a special-angle table into questions of cyclotomic fields, traces, and algebraic degree.

### 3.8 A decidable fragment and an undecidable whole

A point on the unit circle can be represented by \((u,v)\) with \(u^2+v^2=1\), and fixed integral multiples of an angle admit polynomial recurrences. Within a finite, fixed language fragment, these data can be converted into real-closed-field problems. By contrast, the full real theory with sine defines \(\pi\) and the integers and is therefore undecidable. The two results are compatible because their input languages, quantifier ranges, and admissible expressions differ.

### 3.9 Numerical implementation becomes a theory of its own

Floating-point implementations must handle large-argument reduction, rounding error, conditioning, approximation intervals, and exceptional branches. Payne–Hanek reduction, CORDIC, Taylor and minimax approximation, interval algorithms, Ziv’s strategy, and the Table Maker’s Dilemma address different problems. Agreement between calculator displays is not an identity proof, and a confident approximation is not a correct-rounding certificate.

### 3.10 From trigonometric functions to spectra and harmonic analysis

Fourier series place the trigonometric family in a setting of orthogonality, convergence, function spaces, and operator spectra. Spherical harmonics, group representations, Fourier transforms, and wavelets further transform the meaning of “decomposing into sines and cosines.” Function spaces, measures, modes of convergence, and operators must be tracked; Euler’s formula alone is not the whole analytic foundation.

## 4. The precise meaning of L3

### 4.1 The decidability claim that may be retained

Consider formulas with finitely many angle variables \(x_1,\ldots,x_m\), entering only through \(u_i=\cos x_i\), \(v_i=\sin x_i\), and

\[
u_i^2+v_i^2=1.
\]

Allow fixed integral linear combinations of angles, fixed multiple-angle expansions, and rational expressions in sine and cosine with explicit domains. Equalities, inequalities, Boolean combinations, and finite first-order quantification may be formed on this basis. Addition formulas, nonzero-denominator conditions, and necessary finite case splits yield input for real-closed-field algorithms. Thus this **finite algebraic unit-circle fragment** has a principled exact decision route.

The half-angle tangent substitution provides another route:

\[
t=\tan(x/2),\qquad
\sin x=\frac{2t}{1+t^2},\qquad
\cos x=\frac{1-t^2}{1+t^2}.
\]

Real \(t\) does not cover the point \((-1,0)\), corresponding to \(x=(2k+1)\pi\); the domain of tangent itself must also be retained. Clearing denominators does not permit deleting nonzero-denominator conditions.

### 4.2 What does not follow

The claim does not automatically cover:

- mixed equations such as \(\sin x=x\), where the angle itself remains a real variable;
- quantified problem families in which the natural number \(n\) in \(\sin(nx)\) is also an input;
- the complete numerical branches of inverse trigonometric functions and all periodic solutions;
- infinite series or general propositions of Fourier analysis;
- arbitrary functions, sets, second-order quantification, or the full real theory with sine;
- automatic output of the quotient of angles modulo \(2\pi\) and complete periodic solution sets.

A point on the unit circle and “all angles differing by \(2k\pi\)” are not the same data type. Fixed special angles that are rational multiples of \(\pi\) can be encoded by roots of unity, but RCF has no built-in finite algebraic representation of the general transcendental constant \(\pi\).

### 4.3 The boundary of the full real theory with sine

After global sine is added to the ordered real field, \(\pi\) is definable as the least positive zero:

\[
x>0\land\sin x=0\land
\forall y\,(0<y<x\rightarrow\sin y\ne0).
\]

The integers are then definable by

\[
x\in\mathbb Z\iff\sin(\pi x)=0.
\]

Once the integers and their arithmetic enter the structure, the full first-order theory is undecidable. C3 therefore cannot inherit C2’s L3 unconditionally.

### 4.4 Decidable does not mean efficient

The Davenport–Heintz doubly exponential space lower bound for real quantifier elimination, which also entails doubly exponential time for the relevant construction, shows that worst-case resource requirements can be enormous. The result depends on its formula and quantifier structure and must not be simplified to “every RCF input necessarily requires doubly exponential resources.” Engineering assessments must distinguish formula size, quantifier alternation, number of variables, fixed dimension, and specialised algorithms.

## 5. Proposed correction to the former registry entry

The former entry stated:

> By the universal tan(x/2) substitution, every trigonometric identity and conditional trigonometric equation reduces to a polynomial problem over a real closed field and is decided by Tarski’s procedure (C2).

**The underlying problem**: this sentence expands “finite algebraic unit-circle expressions are convertible” into “the full trigonometric language is convertible,” omitting mixed angles, variable frequencies, periodic quotients, inverse branches, infinite series, and domains. The Chinese phrase “一切” and the English word “every” are both too broad.

**Proposed replacement**:

> For an explicitly delimited finite algebraic unit-circle fragment, unit-circle constraints, addition formulas, and the rational half-angle parametrisation reduce problems to real-closed-field form after domains, nonzero denominators, and omitted points have been handled by finite case splits. Full real trigonometric theory, equations mixing angles with their own real values, variable frequencies, complete inverse branches, and infinite series fall outside this claim; the full real theory with sine is undecidable.

This is only a proposed correction. **This update package does not modify the master registry.**

## 6. Files and reading order

1. Read Sections 1–4 of the Survey for pluriregional history, core formulas, and theoretical strata.
2. Read Sections 5–7 for unit-circle algebraisation, undecidability, restricted analytic functions, and the real exponential field.
3. Read Sections 8–10 to distinguish exact algorithms, numerical algorithms, complexity, and open-status cards.
4. Use the reading routes in Monographs and Primary Sources. Do not begin by reading primary sources cover to cover, and do not use modern textbooks as primary historical evidence.

Four suggested routes:

- **Foundations and teaching**: Gelfand–Saul → Van Brummelen’s general history or short introduction → a specialised spherical-trigonometry text.
- **History across regions**: Van Brummelen → research access to Ptolemy, Aryabhata, al-Tusi, and other primary traditions → specialised studies of Chinese history.
- **Formal theories and algorithms**: Marker and van den Dries → RCF algorithm literature → Richardson, Wang, Laczkovich, and real-exponential-field literature.
- **Numerical implementation**: Higham → Muller → Payne–Hanek, CORDIC, and correct-rounding literature.

## 7. What this round did not do

- It did not write a formal four-module course of “axioms–theorems–methods–exercises.”
- It did not reopen C3 or modify the charter, master registry, or any other branch.
- It did not treat network failure, rate limiting, or anti-automation responses as evidence that a source does not exist.
- It did not include unidentified or copyrighted monograph PDFs; only publisher, library, author-hosted, preprint, or clearly public-domain access points are registered.
- It did not present preprints as journal articles, or treat model completeness, quantifier elimination, o-minimality, and decidability as synonyms.
- It did not assert unverified priorities such as “first,” “earliest,” or “first systematic introduction” without primary-source review.
