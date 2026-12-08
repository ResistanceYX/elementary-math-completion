# B3 方法目录：方法、例题与失效分析·Method Catalog: Methods, Examples and Failure Analysis

> 版本：v0.1；施工日期：2026-12-07。  
> 状态：**R6 正文；不授予 L1／L2／L3／L4。**  
> Version v0.1; constructed 7 December 2026. **R6 treatise; no L1/L2/L3/L4 rating is awarded.**

## 中文版

### 1. 范围、证据与停止线

本轮执行[《施工规划》](施工规划·Construction%20Plan.md)的 R6，建立八张正式方法卡 `B3-M-01—08`：综合法、齐次坐标、向量／复数记法、变换、尺规与轨迹、圆锥曲线接口、精确符号计算和数值实验。每卡均按“方法陈述→适用模型→推理或算法步骤→经典例题→失效条件→习题与解答”组织，遵守[《语料冻结与卡片规范》](语料冻结与卡片规范·Corpus%20Freeze%20and%20Card%20Schemas.md)。

方法卡只复用[《公理与定义》](公理与定义·Axioms%20and%20Definitions.md)、[《核心定理 I》](核心定理%20I·Core%20Theorems%20I.md)、[《核心定理 II》](核心定理%20II·Core%20Theorems%20II.md)和[《核心定理 III》](核心定理%20III·Core%20Theorems%20III.md)已经证明的结果；本轮新增的反演距离恒等式、向量长度恒等式和轨迹双向覆盖均在第 3 节或相应卡内给出一般证明。程序输出只承担明示的精确证书、有限计算或数值候选，不替代这些证明。

T06 只使用已经冻结的圆、Steiner 外接椭圆、Kiepert 二次曲线及外接圆锥曲线代入接口；T07 只处理种子对象所需的有限作图、反演和轨迹，不建立一般可作图性理论。本轮不创建新定理卡、R7 对象卡或 R8 问题卡，不展开任意三次曲线、包络分类、一般射影变换、复分析、抽象域论或实闭域判定理论，不启动 ETC 全库抓取。完成验收后停止，R7 须另行授权。

### 2. 来源核读与方法依赖图

外部来源仍只有 `B3-S01`：Paul Yiu，*Introduction to the Geometry of the Triangle*，Version 13.0411，April 2013。本轮重新核验同一 PDF，SHA256 为 `3fd970c3a7cabb180fd187df466f7463164e7a1746aae28e646eaaaaa20215fa`。只有实际逐页核读的下列段落标为 `PASSAGES`；复数有序对运算、反演恒等式、机器审计协议和数值协议是项目内定义或证明，不伪称教材已有相应章节。

| 方法卡 | 来源段落 | 印刷页 | PDF 页序 | 本轮用途与限制 |
|---|---|---:|---:|---|
| `B3-M-01` | §1.1.4–§1.1.5 | 3–4 | 11–12 | 有向量、Ceva／Menelaus、圆幂；根轴证明回指 R3 |
| `B3-M-02` | §3.1.1–§3.2.2 | 25–30 | 33–38 | 齐次／绝对重心、迹与 Gergonne／Nagel 例题 |
| `B3-M-03` | §1.1.1、§2.1.1–§2.1.3 | 1、15–16 | 9、23–24 | 向量记法与 Euler 结构；复数对运算由本项目定义 |
| `B3-M-04` | §2.1.1–§2.1.3、§5.1–§5.2 | 15–16、61–64 | 23–24、69–72 | 位似、等角反射；反演只用第 3 节已证有限接口 |
| `B3-M-05` | §1.2.1、§2.2.1–§2.2.3 | 5、17–18 | 13、25–26 | 外心、九点圆与中点轨迹；不导入未证作图断言 |
| `B3-M-06` | §9.1、§11.3.1、§11.3.3 | 109–110、133 | 117–118、141 | 外接圆锥曲线、Steiner 与 Kiepert 的有限代入接口 |
| `B3-M-07`、`B3-M-08` | 项目内 R5 证书与定理接口 | — | — | 精确对合证书、垂足退化及开发纠错；无新增外部来源 |

卡间依赖只有 `B3-M-07` 调用 `B3-M-02` 的坐标定义域流程，以及 `B3-M-08` 调用 `B3-M-07` 的精确复核流程。其余卡只回指既有公理、定理和本文件前置引理：

\[
01,02,03,04,05,06\longleftarrow\text{R2/R3/R4/R5},\qquad
07\longleftarrow02,\qquad08\longleftarrow07.
\]

不存在用数值实验反证精确证书、用符号输出替代定理证明或方法卡循环互证。各卡的 `dependencies` 字段列出全部直接调用；方法编号不表示数学优先权。

### 3. 跨方法前置引理与证据闸门

**引理 3.1｜有限复数对运算。** 在本项目中，复数记法只作为 \(\mathbb R^2\) 的有限算术缩写。对 \(z=(x,y)\)、\(u=(s,t)\)，定义

\[
z+u=(x+s,y+t),\qquad zu=(xs-yt,xt+ys),
\]

\[
\overline z=(x,-y),\qquad |z|^2=z\overline z=x^2+y^2.
\]

直接展开得

\[
|zu|^2=|z|^2|u|^2.
\]

特别地，若 \(u\overline u=1\)，则乘以 \(u\) 保持 \(|z|^2\)。这里不使用极限、连续性、复指数、复对数或抽象域论；模的平方根只在需要实际长度时取实非负分支。\(\square\)

**引理 3.2｜中心外反演。** 给定有限点 \(O\) 和 \(k>0\)，对 \(X\ne O\) 定义

\[
\iota_{O,k}(X)=O+\frac{k^2}{OX^2}(X-O).
\]

则 \(\iota_{O,k}\) 在中心外是对合，并且

\[
OX\cdot O\iota_{O,k}(X)=k^2.
\]

若 \(X,Y\ne O\)，写 \(X'=\iota_{O,k}(X)\)、\(Y'=\iota_{O,k}(Y)\)，还有

\[
X'Y'^2=\frac{k^4XY^2}{OX^2\,OY^2}.
\]

**证明。** 平移使 \(O=0\)，令 \(r^2=|X|^2\)、\(s^2=|Y|^2\)。则 \(X'=k^2X/r^2\)，其模平方为 \(k^4/r^2\)，故

\[
\iota_{0,k}(X')=k^2\frac{k^2X/r^2}{k^4/r^2}=X.
\]

距离式由

\[
\begin{aligned}
|X'-Y'|^2
&=k^4\left(\frac1{r^2}+\frac1{s^2}-\frac{2X\cdot Y}{r^2s^2}\right)\\
&=\frac{k^4(r^2+s^2-2X\cdot Y)}{r^2s^2}
=\frac{k^4|X-Y|^2}{r^2s^2}
\end{aligned}
\]

得到。中心 \(O\) 不在定义域内，\(k=0\) 的坍缩也不称反演。本引理不据此擅自推出任意圆、直线或角的完整反演分类。\(\square\)

**引理 3.3｜外接圆锥曲线的代入接口。** 非零系数三元组 \((p,q,r)\) 给出

\[
\mathcal C_{p,q,r}:pyz+qzx+rxy=0,
\]

它自动经过 \(A=1:0:0\)、\(B=0:1:0\)、\(C=0:0:1\)。在主等角定义域 \(xyz\ne0\) 上，若 \(P=x:y:z\) 位于直线

\[
\ell:\alpha x+\beta y+\gamma z=0,
\]

则 \(P^*=a^2yz:b^2zx:c^2xy\) 满足

\[
a^2\alpha yz+b^2\beta zx+c^2\gamma xy=0.
\]

**证明。** 把 \(P^*\) 的三个坐标代入左端，得到

\[
a^2b^2c^2xyz(\alpha x+\beta y+\gamma z)=0.
\]

主定义域保证公共因子非零，故代入是等价变形。取 \((p,q,r)=(a^2\alpha,b^2\beta,c^2\gamma)\) 即得所述形式。边线扩展、顶点和零系数三元组另案，不把该式扩张为无例外的全局双射。\(\square\)

**证据闸门。** 每张方法卡都必须通过下列分账；“运行成功”本身不是数学结论。

| 证据层 | 本轮允许支持的结论 | 必须同时公开的内容 | 不得推出 |
|---|---|---|---|
| `DEFINED_HERE` | 项目内记法、有限指令或实验协议 | 输入、输出、参数和定义域 | 外部已采用同一定义 |
| `PROVED_HERE` | 对全部合法输入成立的一般命题 | 假设、推理链、特殊分案和依赖 | 由有限实例替代一般证明 |
| `STANDARD_EXTERNAL` | 明示的有限正典操作或已知接口 | 版本、章节、页码和使用范围 | 未核读章节或更一般理论 |
| `SYMBOLIC_CERTIFICATE` | 精确代数恒等式和预期拒绝 | 精确输入、零剩余、化简规则和拒绝路径 | 外部独立审稿或整支可判定性 |
| `FINITE_COMPUTED local` | 指定有限输入的独立重算 | 输入值、独立路径和逐点结果 | 对所有三角形的全称结论 |
| `NUMERIC_EXPERIMENT` | 猜想、候选反例和误差诊断 | 样本、容差、浮点残差和后续精确裁决 | 精确共线、相切、恒等式或不存在性 |

### 4. B3-M-01：综合法——有向量、圆幂与根轴

```yaml
id: B3-M-01
kind: METHOD
status: ACTIVE
title_zh: 综合法的构形压缩与根轴路由
title_en: Configuration compression and radical-axis routing by synthetic methods
aliases: [综合几何, 有向量, 圆幂法, synthetic geometry, directed quantities, circle power]
sector: T01
definition: 用相似、位似、有向分比、圆幂和根轴压缩关联与度量推理／compress incidence and metric reasoning by similarity, homothety, directed ratios, circle power and radical axes
domain: 非退化参照构形及定理所列有限定义域；有向量沿固定方向；两圆根轴要求圆心不同／nondegenerate configurations and stated finite theorem domains; directed quantities along a fixed direction; distinct centers for a two-circle radical axis
degeneracy: 同心不等半径无等幂点，重合圆无唯一根轴；切线与公共弦只是特例／distinct concentric circles have no equal-power points and coincident circles no unique axis; tangency and common chords are special cases
sources: [B3-S01 §1.1.4–§1.1.5 printed 3–4 PDF 11–12 PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-53, FINITE_COMPUTED local B3-DM-53]
dependencies: [B3-AX-01, B3-THM-01, B3-THM-02, B3-THM-03, B3-THM-04]
dedup_key: synthetic configuration selection with directed signs and explicit power-locus separation
verification: [B3-DM-53]
non_entailments: 不把图形外观当作证明；不把根轴局限于实际公共弦；同心圆不得强行指定唯一根轴／appearance is not proof; a radical axis is not restricted to an actual common chord; no forced unique axis for concentric circles
revision: R6-v0.1@2026-12-07
```

**方法陈述与适用模型。** 综合法先把题目翻译成有限构形，再选择能同时消去最多中间量的定理：共线／共点优先检查有向分比，圆上的弦与割线优先检查圆幂，两圆的等幂条件优先检查根轴，成比例平行构形优先检查相似或位似。每一步必须保留定理的有限性、方向和非退化假设。

**推理步骤。** ①固定参照和正方向；②把交点、平行、垂直和圆关系写成可回指的假设；③选择 `B3-THM-01—04` 等既有接口，不在方法卡中暗添新定理；④检查所得对象是否唯一，是否只是一条射影线或一条候选轨迹；⑤最后逐一审查顶点重合、切线、平行和同心等例外。

**经典例题：用圆幂投影求根轴。** 设两圆圆心为 \(O_1,O_2\)，半径为 \(R_1,R_2\)，且 \(d=O_1O_2>0\)。点 \(P\) 等幂当且仅当

\[
PO_1^2-R_1^2=PO_2^2-R_2^2.
\]

令 \(M\) 是 \(P\) 到 \(O_1O_2\) 的垂足，取 \(t=O_1M\) 为沿 \(O_1O_2\) 的有向长度，则

\[
PO_1^2=PM^2+t^2,\qquad PO_2^2=PM^2+(d-t)^2.
\]

代入并消去 \(PM^2\)，得到

\[
2dt=d^2+R_1^2-R_2^2,\qquad
t=\frac{d^2+R_1^2-R_2^2}{2d}.
\]

所以等幂点恰在过 \(M\) 且垂直于 \(O_1O_2\) 的直线上；这就是 `B3-THM-04` 的根轴。推导不要求两圆相交，因此没有公共点时根轴仍然存在。若 \(d=0\) 且半径不同，等幂方程无解；若两圆完全重合，方程成为恒等式，也不能指定唯一根轴。

**有限算例。** 对 \(O_1=(0,0)\)、\(R_1=2\)、\(O_2=(6,0)\)、\(R_2=4\)，有

\[
t=\frac{36+4-16}{12}=2.
\]

根轴是 \(x=2\)，也是两圆在外切点的公切线。对任意 \(P=(2,y)\)，两圆幂都等于 \(y^2\)，独立验证了整条直线，而不只是切点。

**失效分析。** 忘记有向符号会把 Menelaus 的 \(-1\) 与 Ceva 的 \(+1\) 混淆；把“根轴”定义成“公共弦”会错误排除相离或内含圆；圆心重合时投影公式除以零；从图形看似相等直接推出全等、相切或共点，则完全没有证明。综合法失效时应显式转为坐标或向量，而不是增加未经证明的辅助定理。

**习题 B3-EX-18。** 对 \(O_1=(0,0)\)、\(R_1=3\)、\(O_2=(4,0)\)、\(R_2=2\)，求根轴，并说明为什么不必先判断两圆是否相交。

**解答。** 由投影公式，

\[
t=\frac{4^2+3^2-2^2}{2\cdot4}=\frac{21}{8}.
\]

根轴是过 \((21/8,0)\) 且垂直于 \(x\) 轴的直线，即 \(x=21/8\)。等幂方程及其唯一解只使用 \(d=4\ne0\)，不以实际交点存在为前提；公共弦存在时只是根轴的特例。

### 5. B3-M-02：齐次坐标——迹、行列式与定义域

```yaml
id: B3-M-02
kind: METHOD
status: ACTIVE
title_zh: 齐次重心坐标的迹形与行列式方法
title_en: Trace and determinant methods in homogeneous barycentric coordinates
aliases: [重心坐标法, 三线坐标法, 行列式法, barycentric method, trilinear method, determinant method]
sector: T03
definition: 以非零齐次三元组、迹形和行列式处理共线共点及坐标共轭／use nonzero homogeneous triples, trace forms and determinants for incidence and coordinate conjugacies
domain: 非退化参照三角形；射影点为非零三元组；仿射规范化另要求坐标和非零；循环置换必须同步／nondegenerate reference; nonzero triples for projective points; nonzero coordinate sum for affine normalization; simultaneous cyclic substitution
degeneracy: 零三元组不是点，零坐标和是无穷远方向；边上零坐标仍可合法，某些共轭在顶点拒绝／a zero triple is not a point and zero sum is a direction at infinity; sideline zeros can be valid while some conjugacies reject vertices
sources: [B3-S01 §3.1.1–§3.2.2 printed 25–30 PDF 33–38 PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-54, FINITE_COMPUTED local B3-DM-54]
dependencies: [B3-AX-01, B3-AX-03, B3-AX-04, B3-AX-05, B3-THM-01, B3-THM-08]
dedup_key: projective-triple validation followed by trace determinants and delayed affine normalization
verification: [B3-DM-54]
non_entailments: 不把坐标和为零的点仿射化；不把零坐标等同于零三元组；不把循环置换只作用于部分符号／no affine normalization at zero coordinate sum; a zero coordinate is not a zero triple; cyclic substitution is never partial
revision: R6-v0.1@2026-12-07
```

**方法陈述与适用模型。** 齐次坐标法把关联关系写成多项式，尽量推迟除法和仿射规范化。对 \(P=x:y:z\)，先检查 \((x,y,z)\ne(0,0,0)\)，再区分 \(q_P=x+y+z\) 非零的有限点与 \(q_P=0\) 的无穷远方向。只有前者可写为

\[
P=\frac{xA+yB+zC}{q_P}.
\]

**算法步骤。** ①用同一参照三角形和同一坐标类型；②由迹形或叉积生成直线；③用点在线上的代入式或三线行列式检查共点；④对恒等式先作精确齐次化简；⑤仅在最后且定义域允许时规范化；⑥若循环置换，必须同时轮换 \((A,B,C)\)、\((a,b,c)\)、\((S_A,S_B,S_C)\) 和 \((x,y,z)\) 的相应角色。

对三个射影点 \(P_i=x_i:y_i:z_i\)，共线判据为

\[
\det\begin{pmatrix}
x_1&y_1&z_1\\
x_2&y_2&z_2\\
x_3&y_3&z_3
\end{pmatrix}=0,
\]

但零行列式只说明射影共线，不自动给出三个不同的有限点或唯一一条普通直线。

**经典例题：从切点迹恢复 Gergonne 共点。** 令半周长为 \(\sigma\)。`B3-THM-08` 已证明内切圆切点可写为

\[
X=0:\sigma-c:\sigma-b,\qquad
Y=\sigma-c:0:\sigma-a,\qquad
Z=\sigma-b:\sigma-a:0.
\]

这些迹与

\[
Ge=\frac1{\sigma-a}:\frac1{\sigma-b}:\frac1{\sigma-c}
\]

的三个迹分别成比例。例如第一个迹可由 \(Ge\) 的后两个坐标直接读出，其余两个循环同理。因此 \(AX,BY,CZ\) 就是 \(A-Ge\)、\(B-Ge\)、\(C-Ge\) 三条连线，共点于 \(Ge\)。这里只需迹形和齐次缩放，不需要把切点或 \(Ge\) 转成绝对坐标。

**失效分析。** \(P=1:-1:0\) 是合法无穷远方向，却不能除以零坐标和；\(0:1:2\) 是合法边上点，不能因有零坐标而拒绝；顶点输入某些共轭公式会产生 \(0:0:0\)，必须先拒绝而非约分补救；只轮换坐标而不轮换边长会制造虚假恒等式。若需要长度、角度或实际面积，还必须另行使用 R2 的度量接口，行列式本身不提供这些量。

**习题 B3-EX-19。** 已知

\[
X=0:4:3,\qquad Y=2:0:1,\qquad Z=3:2:0
\]

是同一个点 \(P\) 的三个迹，恢复 \(P\)。若把 \(Z\) 改为 \(1:1:0\)，是否仍可能共点于同一 \(P\)？

**解答。** 由 \(X\) 得 \(y:z=4:3\)，由 \(Y\) 得 \(x:z=2:1\)。取 \(z=3\)，则 \(y=4\)、\(x=6\)，故

\[
P=6:4:3,
\]

其第三个迹正是 \(6:4:0=3:2:0=Z\)。改为 \(1:1:0\) 后，前两个迹仍强制 \(P=6:4:3\)，要求 \(x:y=3:2\)，与 \(1:1\) 矛盾，故不存在同时具有这三个迹的同一 \(P\)。

### 6. B3-M-03：向量与复数记法——原点、内积和有限算术

```yaml
id: B3-M-03
kind: METHOD
status: ACTIVE
title_zh: 向量与复数有限算术的度量恒等式方法
title_en: Metric identities by finite vector and complex-pair arithmetic
aliases: [向量法, 复数记法, 内积法, vector method, complex notation, dot-product method]
sector: T03
definition: 用平移后的向量、内积及有序对复数乘法推导有限度量恒等式／derive finite metric identities by translated vectors, dot products and ordered-pair complex multiplication
domain: 欧氏平面有限点；先固定原点；复数只用有限对运算；模平方分母为零时禁止相除／finite Euclidean points with a fixed origin; finite pair arithmetic only; no division by a zero squared modulus
degeneracy: 等边时 OH 为零但公式仍成立；零向量无单位方向，原点选择不当会引入平移误差／equilateral OH is zero while the formula remains valid; a zero vector has no unit direction and poor origin handling causes translation errors
sources: [B3-S01 §1.1.1 and §2.1.1–§2.1.3 printed 1 and 15–16 PDF 9 and 23–24 PASSAGES, PROJECT Lemma 3.1 finite complex-pair definition]
evidence: [DEFINED_HERE, PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-55, FINITE_COMPUTED local B3-DM-55]
dependencies: [B3-AX-01, B3-AX-08, B3-THM-05, Lemma 3.1]
dedup_key: origin-fixed vector identities with real-pair complex multiplication and no analytic extension
verification: [B3-DM-55]
non_entailments: 不把模平方写成未取共轭的复平方；不调用复分析、拓扑或抽象域论；不在零向量处单位化／squared modulus is not an unconjugated complex square; no complex analysis, topology or abstract field theory; no unitization of a zero vector
revision: R6-v0.1@2026-12-07
```

**方法陈述与适用模型。** 向量法先平移到合适原点，把共线写成线性关系，把垂直写成内积为零，把长度写成模平方。复数在这里只是引理 3.1 的有序对缩写，可与向量共用加法和实数标量乘法；乘以 \(u\) 且 \(u\overline u=1\) 时可压缩旋转计算。所有步骤只用有限加、减、乘、除和明确的非零分母。

**经典例题：从 Euler 向量关系到 \(OH^2\)。** 取外心 \(O\) 为原点，令顶点位置向量为 \(\mathbf a,\mathbf b,\mathbf c\)，则

\[
|\mathbf a|=|\mathbf b|=|\mathbf c|=R,\qquad
\mathbf h=\mathbf a+\mathbf b+\mathbf c.
\]

第二式就是 `B3-THM-05` 中垂心的向量判据。于是

\[
OH^2=|\mathbf h|^2
=3R^2+2(\mathbf a\cdot\mathbf b+\mathbf b\cdot\mathbf c+\mathbf c\cdot\mathbf a).
\]

另一方面，

\[
a^2=|\mathbf b-\mathbf c|^2=2R^2-2\mathbf b\cdot\mathbf c
\]

及其循环式相加得

\[
a^2+b^2+c^2
=6R^2-2(\mathbf a\cdot\mathbf b+\mathbf b\cdot\mathbf c+\mathbf c\cdot\mathbf a).
\]

两式消去内积和，得到一般恒等式

\[
\boxed{OH^2=9R^2-(a^2+b^2+c^2)}.
\]

推导只使用外接圆等距、向量模平方和已证垂心关系，对直角、等腰和等边三角形都成立。等边时 \(a^2=b^2=c^2=3R^2\)，右端为零，与三心重合一致；不需要唯一 Euler 线。

**复数对算例。** 对 \(z=(x,y)\)、\(u=(s,t)\)，恒等式

\[
|zu|^2=(xs-yt)^2+(xt+ys)^2=(x^2+y^2)(s^2+t^2)
\]

由直接展开成立。因此单位模条件 \(s^2+t^2=1\) 足以保证旋转后的模不变，不需要把 \(u\) 写成复指数。

**失效分析。** 未先平移就把位置向量当作两点差，会混入原点项；把 \(|z|^2\) 错写为 \(z^2\) 会丢失共轭；在 \(z=0\) 处计算 \(w/z\) 或单位化没有定义；调用连续性、辐角主值、复指数或抽象代数结构会越出本轮初等有限算术范围，必须转入接轨区而非仍标为本卡方法。

**习题 B3-EX-20。** 用本卡恒等式求 3—4—5 直角三角形的 \(OH\)，并用 \(A=(0,0)\)、\(B=(4,0)\)、\(C=(0,3)\) 的坐标复核。

**解答。** 斜边为 \(5\)，故 \(R=5/2\)，而

\[
OH^2=9\cdot\frac{25}{4}-(9+16+25)=\frac{25}{4},
\qquad OH=\frac52.
\]

直角在 \(A\)，所以 \(H=A=(0,0)\)，外心是斜边中点 \(O=(2,3/2)\)，直接计算也得到 \(OH^2=2^2+(3/2)^2=25/4\)。

### 7. B3-M-04：变换法——位似、共轭与中心外反演

```yaml
id: B3-M-04
kind: METHOD
status: ACTIVE
title_zh: 变换复用及其例外集追踪
title_en: Reuse by transformations with explicit exceptional-set tracking
aliases: [变换法, 位似法, 等角变换, 反演, transformation method, homothety, isogonal transform, inversion]
sector: T05
definition: 用位似、反射共轭和中心外反演复用已证关系，并同步追踪例外集／reuse proved relations by homothety, reflected conjugacies and off-center inversion while tracking exceptions
domain: 位似作为双射要求非零比率；等角与共轭沿用各自卡定义域；反演要求 k 正且输入非中心／nonzero ratio for an invertible homothety; native domains for isogonal and other conjugacies; positive k and noncenter input for inversion
degeneracy: 等边位似中心可重合；零比率和零反演半径均为坍缩，反演中心与共轭顶点必须拒绝／homothetic centers may coincide in equilateral cases; zero ratio and zero inversion radius collapse, while inversion centers and conjugacy vertices are rejected
sources: [B3-S01 §2.1.1–§2.1.3 and §5.1–§5.2 printed 15–16 and 61–64 PDF 23–24 and 69–72 PASSAGES, PROJECT Lemma 3.2 off-center inversion identities]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-56, FINITE_COMPUTED local B3-DM-56]
dependencies: [B3-AX-01, B3-AX-08, B3-THM-05, B3-THM-06, B3-THM-12, B3-THM-13, Lemma 3.2]
dedup_key: transformation-native domains with nonzero-ratio, conjugacy-exception and off-center inversion gates
verification: [B3-DM-56]
non_entailments: 不把零比率坍缩当作可逆位似；不把反演中心补入普通公式；不展开一般射影变换或完整反演分类／zero-ratio collapse is not invertible homothety; the inversion center is not adjoined to the ordinary formula; no general projective maps or complete inversion classification
revision: R6-v0.1@2026-12-07
```

**方法陈述与适用模型。** 变换法的价值是把一个新构形识别为已知构形的像，但每一步都必须同时搬运“对象”和“定义域”。位似搬运平行与比例，等角共轭搬运角平分线反射关系，反演在中心外搬运距离关系。变换后的像若落在顶点、边线、无穷远或中心，必须返回原卡分案，不能用形式公式掩盖例外。

**算法步骤。** ①明确变换的中心、比率、半径或反射轴；②写出输入定义域和被排除集合；③只调用已经证明的像公式；④检查输出是否有限、非零、非退化；⑤若声称满射或轨迹覆盖，另证反向恢复，而不只验证正向代入。

**经典例题：位似求九点中心。** 中点三角形是 \(h(G,-1/2)(ABC)\)，所以其外心 \(N\) 是外心 \(O\) 的同一位似像：

\[
N=G-\frac12(O-G)=\frac32G-\frac12O.
\]

`B3-THM-05` 给出 \(H-O=3(G-O)\)，即 \(H=3G-2O\)，因此

\[
N=\frac{O+H}{2}.
\]

这正是 `B3-THM-06` 的九点中心公式。等边时 \(O=G=H=N\)，位似和中点公式仍合法，但不能据此任选一条 Euler 线。

**反演算例。** 取 \(O=(0,0)\)、\(k=3\)，则 \(X=(2,0)\)、\(Y=(0,1)\) 的像为

\[
X'=\frac92(1,0)=\left(\frac92,0\right),\qquad
Y'=9(0,1)=(0,9).
\]

引理 3.2 的距离公式给出

\[
X'Y'^2=\frac{3^4(2^2+1^2)}{2^2\cdot1^2}=\frac{405}{4},
\]

与直接计算 \((9/2)^2+9^2\) 相同。再次反演由对合性恢复 \(X,Y\)。

**失效分析。** 比率 \(r=0\) 把所有点压到中心，不是可逆位似；等角共轭在顶点产生零三元组，在边线和外接圆上有专门例外；反演中心没有普通像，\(k=0\) 也只是坍缩；只验证若干点在像集中，不能推出轨迹覆盖。本卡不使用未定义的一般射影变换，也不由距离公式自动宣布所有圆和直线的完整反演分类。

**习题 B3-EX-21。** 对 \(\iota_{O,k}\)，求 \(X\) 与 \(X'\) 的径向距离关系，并确定所有满足 \(X'=X\) 的点。

**解答。** 由定义，

\[
OX'=\frac{k^2}{OX},\qquad OX\cdot OX'=k^2.
\]

若 \(X'=X\)，则 \(OX^2=k^2\)。因 \(OX>0\)、\(k>0\)，得 \(OX=k\)。反之，当 \(OX=k\) 时，定义中的缩放因子 \(k^2/OX^2=1\)，故确有 \(X'=X\)。所以不动点恰为以 \(O\) 为圆心、\(k\) 为半径的圆上的点；圆心仍不属于定义域。

### 8. B3-M-05：尺规与轨迹——有限指令、存在唯一性和双向覆盖

```yaml
id: B3-M-05
kind: METHOD
status: ACTIVE
title_zh: 有限尺规作图与轨迹的双向证明
title_en: Finite ruler-and-compass constructions and two-way locus proofs
aliases: [尺规作图, 轨迹法, 存在唯一性, ruler and compass, locus method, existence and uniqueness]
sector: T07
definition: 用有限正典作图指令构造种子对象，并以正向代入和反向恢复证明轨迹／construct seed objects by finite canonical operations and prove loci by forward substitution and backward recovery
domain: 非退化参照三角形及明确定义的有限点线圆；每次交点、平分线、中点和圆指令须满足各自前提／nondegenerate reference and defined finite points, lines and circles; each intersection, bisector, midpoint and circle command requires its own premises
degeneracy: 等边 O 与 H 重合仍可取中点；平行线、重合点和无交圆不得伪造唯一交点／coincident equilateral O and H still have a midpoint; parallel lines, coincident points and disjoint circles yield no fabricated unique intersection
sources: [B3-S01 §1.2.1 and §2.2.1–§2.2.3 printed 5 and 17–18 PDF 13 and 25–26 PASSAGES]
evidence: [DEFINED_HERE, PROVED_HERE, STANDARD_EXTERNAL B3-S01 finite construction passages, SYMBOLIC_CERTIFICATE B3-DM-57, FINITE_COMPUTED local B3-DM-57]
dependencies: [B3-AX-01, B3-AX-08, B3-THM-05, B3-THM-06, B3-THM-07]
dedup_key: finite construction commands with existence-uniqueness certificates and surjective locus recovery
verification: [B3-DM-57]
non_entailments: 不把可作图性、存在性和唯一性混同；不建立一般可作图性理论；不把单方向点集包含当作完整轨迹／constructibility, existence and uniqueness are distinct; no general constructibility theory; one-way containment is not a complete locus
revision: R6-v0.1@2026-12-07
```

**方法陈述与适用模型。** 本轮把“过两个不同点作直线”“作已知线段的垂直平分线或中点”“过顶点作对边的垂线”“取两条不平行直线的交点”和“以已知圆心过已知点作圆”视为有限的 `STANDARD_EXTERNAL` 正典操作。方法卡必须列出指令顺序，并证明输出的存在性、唯一性及所求性质；它不研究任意数或任意对象是否可尺规作图。

**经典作图：外心、垂心与九点圆。** 对非退化 \(ABC\) 执行：

1. 分别作 \(AB\) 和 \(CA\) 的垂直平分线，交点为 \(O\)；两边方向不同，故这两条平分线不平行，交点唯一，且 \(OA=OB=OC\)。
2. 分别过 \(A\) 和 \(B\) 作 \(BC\) 和 \(CA\) 的垂线，交点为 \(H\)；两条垂线同样不平行，故 \(H\) 唯一。
3. 作 \(OH\) 的中点 \(N\) 和 \(BC\) 的中点 \(D\)，再以 \(N\) 为圆心过 \(D\) 作圆。

由 `B3-THM-06`，所得圆就是九点圆，且半径为 \(R/2\)。等边时 \(O=H=N\)，中点仍有定义，作图不需要先画一条唯一 Euler 线；直角时 \(H=A\)，同一算法不变。

**经典轨迹：外接圆上点 \(P\) 的 \(HP\) 中点。** 固定 \(A,B,C,H,O\)，令 \(P\) 在外接圆上变动，\(X\) 为 \(HP\) 的中点。位似 \(h(H,1/2)\) 把外接圆映到圆心

\[
N=H+\frac12(O-H)=\frac{O+H}{2}
\]

且半径为 \(R/2\) 的圆，即九点圆。因此每个这样的 \(X\) 都在九点圆上。反过来，若 \(X\) 在九点圆上，取

\[
P=2X-H
\]

则 \(P\) 是 \(X\) 在 \(h(H,2)\) 下的像，必在外接圆上，且 \(X\) 正是 \(HP\) 的中点。故轨迹是整个九点圆，不只是其中若干点。

**失效分析。** 两点重合时“连线”不唯一；两直线平行时没有有限交点；两圆可能无交、相切、有两个交点或重合，不能默认交出唯一对象；中点轨迹若只证正向包含，可能漏掉目标圆上的点。作图步骤有限也不等于证明了一般可作图性判据，更不处理非种子对象的任意构造。

**习题 B3-EX-22。** 按本卡算法求 \(A=(0,0)\)、\(B=(4,0)\)、\(C=(0,3)\) 的 \(O,H,N,D\)，并写出所作九点圆的方程。

**解答。** 直角在 \(A\)，所以 \(H=A=(0,0)\)，外心为斜边中点 \(O=(2,3/2)\)。于是

\[
N=\frac{O+H}{2}=\left(1,\frac34\right),\qquad
D=\frac{B+C}{2}=\left(2,\frac32\right)=O.
\]

并且

\[
ND^2=(2-1)^2+\left(\frac32-\frac34\right)^2=\frac{25}{16}.
\]

九点圆方程为

\[
(x-1)^2+\left(y-\frac34\right)^2=\frac{25}{16},
\]

其半径 \(5/4\) 恰为外接半径 \(5/2\) 的一半。

### 9. B3-M-06：圆锥曲线接口——代入、参数像与零式拒绝

```yaml
id: B3-M-06
kind: METHOD
status: ACTIVE
title_zh: 冻结圆锥曲线接口的代入与退化裁决
title_en: Substitution and degeneracy decisions for frozen conic interfaces
aliases: [圆锥曲线法, 外接圆锥曲线, 参数像, conic method, circumconic, parametric image]
sector: T06
definition: 对冻结圆、椭圆和双曲线接口执行精确代入、共轭变换和参数像退化分析／perform exact substitution, conjugacy transformation and parametric-image degeneracy analysis for frozen circle, ellipse and hyperbola interfaces
domain: 非零二次系数和明示齐次坐标；共轭沿用主定义域及另列扩展；曲线分类只用既有已证结论／nonzero quadratic coefficients and stated homogeneous coordinates; native conjugacy domains and separate extensions; classification only by existing proved results
degeneracy: 等腰曲线分裂，等边系数全零；代数零集、有限部分与参数像分别裁决／isosceles forms split and equilateral coefficients vanish; algebraic zero set, affine part and parametric image are decided separately
sources: [B3-S01 §9.1 and §11.3.1 and §11.3.3 printed 109–110 and 133 PDF 117–118 and 141 PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-58]
dependencies: [B3-AX-01, B3-AX-03, B3-AX-04, B3-AX-05, B3-THM-13, B3-THM-14, B3-THM-17, Lemma 3.3]
dedup_key: nonzero-coefficient circumconic substitution with algebraic-equation and parametric-image separation
verification: [B3-DM-58]
non_entailments: 不把恒等零式当作全平面轨迹；不把分裂曲线另一支并入参数像；不展开任意曲线、包络或一般代数几何分类／a zero form is not an all-plane locus; an extra split branch is not part of the parametric image; no arbitrary curves, envelopes or general algebraic-geometric classification
revision: R6-v0.1@2026-12-07
```

**方法陈述与适用模型。** 圆锥曲线方法先把方程、参数化和共轭关系分开，再做代入。外接圆锥曲线统一写成引理 3.3 的 \(\mathcal C_{p,q,r}\)，并要求 \((p,q,r)\ne(0,0,0)\)。若要宣称曲线类型、参数覆盖或透视性质，必须引用 `B3-THM-17` 等已有证明，不能只凭二次式外观或图形。

**算法步骤。** ①检查系数三元组和输入三元组非零；②说明讨论的是代数零集、有限仿射部分还是参数像；③在共轭的原定义域内代入并保留公共因子；④检查等腰分裂、等边零式、无穷远分支和参数端点；⑤高次曲线或未冻结包络立即停止，不借“类似方法”扩张。

**经典例题：无穷远线与 Steiner 外接椭圆。** 在主等截定义域 \(xyz\ne0\) 上，若 \(P=x:y:z\) 位于无穷远线

\[
x+y+z=0,
\]

则 `B3-THM-14` 给出 \(P^\bullet=yz:zx:xy\)。代入

\[
\mathcal E_S:xy+yz+zx=0
\]

得到

\[
(yz)(zx)+(zx)(xy)+(xy)(yz)=xyz(x+y+z)=0.
\]

反过来，若 \(Q\) 在 \(\mathcal E_S\) 上且属于主等截定义域，令 \(P=Q^\bullet\)，对合性保证反向恢复；此时 \(P\) 的坐标和正是 \(Q\) 的椭圆二次型，故 \(P\) 在无穷远线上。这证明主定义域内的双向对应；边线扩展仍按 R5 另案，不宣称无例外的全局双射。

**退化例：等腰 Kiepert 分裂。** 当 \(b=c\) 且三角形非等边时，Kiepert 二次式化为

\[
(b^2-c^2)yz+(c^2-a^2)zx+(a^2-b^2)xy
=(c^2-a^2)x(z-y).
\]

代数零集分裂为边线 \(x=0\) 与对称轴 \(y=z\)。`B3-THM-17` 的参数坐标在此满足第二、第三坐标相同，所以参数像只位于 \(y=z\)，不能把另一条 \(x=0\) 并入。等边时三个系数全为零，方程恒等成立，但合法参数代表元只有 \(G\)，绝不是全平面轨迹。

**失效分析。** 忘记非零系数条件会把 \(0=0\) 当成曲线；只验证参数点满足方程，会把包含参数像的更大零集误当作参数像本身；在主共轭定义域外直接代入倒数公式会隐藏零分母；把有限二次接口推广到任意三次曲线、所有特殊圆锥曲线或包络分类，均越出 T06 冻结范围。

**习题 B3-EX-23。** 设 \(b=c\) 但三角形非等边。分解 Kiepert 二次方程，并分别指出代数零集的两支与 Kiepert 参数像的位置。

**解答。** 由 \(b^2=c^2\)，原方程为

\[
(c^2-a^2)x(z-y)=0.
\]

非等边保证 \(c^2-a^2\ne0\)，所以零集为 \(x=0\) 或 \(y=z\)。其中 \(x=0\) 是参照三角形边线，\(y=z\) 是对称轴；R5 的参数坐标在此等腰情形下第二、第三坐标相同，故参数像只在 \(y=z\) 上，不包括额外边线支。

### 10. B3-M-07：精确符号计算——证书、零剩余与预期拒绝

```yaml
id: B3-M-07
kind: METHOD
status: ACTIVE
title_zh: 精确符号证书的可审计流程
title_en: An auditable workflow for exact symbolic certificates
aliases: [符号计算, 精确证书, 定义域拒绝, symbolic computation, exact certificate, domain rejection]
sector: T08
definition: 以精确输入、定义域闸门、零剩余和独立有限重算审计代数恒等式／audit algebraic identities by exact inputs, domain gates, zero residues and independent finite recomputation
domain: 明示的有限代数表达式；所有除法分母和齐次三元组先检查；浮点输入不进入精确证书／stated finite algebraic expressions; denominators and homogeneous triples checked first; no floating inputs in exact certificates
degeneracy: 零分母、零三元组、非零剩余和浮点输入分别拒绝；失败运行不计通过／zero denominators, zero triples, nonzero residues and floating inputs are separately rejected; failed runs do not count as passes
sources: [PROJECT B3-DM-47 exact isogonal-involution certificate, PROJECT B3-R5 development-log exact-input correction]
evidence: [DEFINED_HERE, PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-59, FINITE_COMPUTED local B3-DM-59]
dependencies: [B3-M-02, B3-THM-13]
dedup_key: exact-input domain gates followed by auditable zero residues and independent rejection tests
verification: [B3-DM-59]
non_entailments: 不把程序无报错当作恒等式通过；不把符号证书当作外部独立审稿或整支 L3；不把非法输入静默延拓／no error-free run is an identity pass; a symbolic certificate is neither external review nor branch-wide L3; invalid inputs are not silently extended
revision: R6-v0.1@2026-12-07
```

**方法陈述与适用模型。** 精确符号计算只处理明确写出的有限代数表达式。证书必须记录输入、参照关系、定义域、待证恒等式、精确化简结果和独立复核路径。一般定理仍由正文证明；程序负责发现代数错误、核对恒等式、重算有限实例和确认非法输入确实抛出 `DomainRejection`。

**算法步骤。** ①把整数、分数和符号精确化，拒绝伪装成精确量的浮点输入；②先检查非零三元组、坐标和及分母，再执行构造；③对恒等式 \(E=0\) 依次展开、化简、分解，要求精确零剩余；④对共点或坐标关系另算行列式或齐次叉积；⑤用独立 Cartesian 或几何构造复核有限实例；⑥把零分母、零三元组、非零剩余和浮点污染分别列为预期拒绝，失败运行不得计为通过。

**经典例题：等角对合的精确证书。** 在主定义域 \(xyz\ne0\) 上，令

\[
T(x:y:z)=a^2yz:b^2zx:c^2xy.
\]

再次应用得到

\[
T^2(x:y:z)=
a^2b^2c^2x^2yz:a^2b^2c^2xy^2z:a^2b^2c^2xyz^2.
\]

提取共同因子

\[
\lambda=a^2b^2c^2xyz\ne0,
\]

就有 \(T^2(P)=\lambda P\)，故射影点上 \(T^2(P)=P\)。证书不只比较化简后的显示式，还逐项检查三个齐次叉积为零，并验证 \(x=0\) 的主定义域输入会被拒绝。这支持 `B3-THM-13` 已证明的对合关系，不代替其角平分线反射证明。

**失效分析。** 若先用普通数值除法再精确化，浮点零可能已经进入表达式；若规范化先于坐标和检查，会在无穷远方向除以零；若只检查“没有异常”，非零剩余可能被误收；若代入后得到零三元组仍继续约分，会伪造射影点。精确证书也不等于外部独立审稿，更不给出任意半代数句子的判定算法或局部 L3。

**习题 B3-EX-24。** 某程序先把 \(P=x:y:z\) 除以 \(x+y+z\)，再检查坐标和；又把已经产生的浮点零当作精确零。指出两处错误并给出正确顺序。

**解答。** 第一处是在定义域检查前执行可能除以零的规范化，会把无穷远方向错误带入仿射公式；第二处是把舍入结果提升为精确对象，破坏证书语义。正确顺序是：先精确化并拒绝浮点输入，检查非零三元组，再检查坐标和与所有分母，仅在合法时规范化，最后要求精确零剩余并记录预期拒绝。任一顺序颠倒都应停止，而不是继续化简。

### 11. B3-M-08：数值实验——候选发现、容差和精确裁决

```yaml
id: B3-M-08
kind: METHOD
status: ACTIVE
title_zh: 数值候选与精确结论的证据隔离
title_en: Evidence separation between numerical candidates and exact conclusions
aliases: [数值实验, 动态几何, 反例搜索, numerical experiment, dynamic geometry, counterexample search]
sector: T08
definition: 用公开样本和容差搜索猜想或反例候选，再以精确证书或一般证明独立裁决／search conjecture or counterexample candidates with disclosed samples and tolerances, then adjudicate independently by exact certificates or general proofs
domain: 有限样本、明确浮点过程和预定容差；数值输出只标为候选，不作精确真假值／finite samples, explicit floating-point procedures and predeclared tolerances; numerical outputs remain candidates rather than exact truth values
degeneracy: 舍入、抵消、病态行列式和稀疏采样可造成假阳性或假阴性，必须另作精确裁决／rounding, cancellation, ill-conditioned determinants and sparse sampling cause false signs; separate exact adjudication is mandatory
sources: [PROJECT B3-THM-07 Simson theorem, PROJECT B3-THM-12 pedal degeneracy, PROJECT B3-DM-46 independent exact pedal path]
evidence: [DEFINED_HERE, NUMERIC_EXPERIMENT B3-DM-60, SYMBOLIC_CERTIFICATE B3-DM-60, FINITE_COMPUTED local B3-DM-60]
dependencies: [B3-M-07, B3-THM-07, B3-THM-12]
dedup_key: disclosed floating samples with tolerance-only candidates and mandatory exact adjudication
verification: [B3-DM-60]
non_entailments: 不以小残差证明共线相切或恒等式；不以未扫到反例证明不存在；不把数值候选自动升级为有限精确计算／small residuals prove no incidence, tangency or identity; finding no sampled counterexample does not prove nonexistence; numerical candidates are not automatically exact finite computations
revision: R6-v0.1@2026-12-07
```

**方法陈述与适用模型。** 数值实验用于发现规律、搜索反例和诊断病态输入。实验记录必须给出有限样本、浮点公式、容差和候选判定方式。若残差满足 \(|\widehat\Delta|<\eta\)，结论只能是“数值近零候选”；除非另有可证明的误差界把精确值限定为零，否则不能写成 \(\Delta=0\)。通常应继续寻找精确参数或有理点，再交给 `B3-M-07` 或一般证明。

**经典实验：外接圆上的垂足退化候选。** 对 \(A=(0,0)\)、\(B=(4,0)\)、\(C=(0,3)\)，外心为 \(O=(2,3/2)\)、外半径为 \(R=5/2\)。取固定样本

\[
t_j=\frac{j}{20}\quad(0\le j\le16),
\]

并加入 \(t_*=\operatorname{atan2}(3,4)\)。用浮点计算

\[
\widehat P(t)=\left(2+\frac52\cos t,\frac32+\frac52\sin t\right)
\]

及三个垂足 \(D,E,F\)，记录有向面积二倍残差

\[
\widehat\Delta=\det(E-D,F-D).
\]

在 \(t_*\) 处，浮点候选为 \(\widehat P(t_*)\approx(4,3)\)，本轮实验得到

\[
\widehat\Delta\approx4.441\times10^{-16}.
\]

这只是候选。随后精确检查 \(P=(4,3)\) 满足 \(OP^2=25/4=R^2\)，再由 `B3-THM-07` 的 Simson 定理得到三个垂足精确共线；独立 Cartesian 公式也得到零剩余。数值扫描和精确裁决分属两个证据层。

**容差反例：近零但不等于零。** 对同一三角形取

\[
P_\varepsilon=(4+\varepsilon,3).
\]

精确正交投影给出

\[
D=\left(\frac{64+16\varepsilon}{25},\frac{27-12\varepsilon}{25}\right),
\qquad E=(0,3),\qquad F=(4+\varepsilon,0),
\]

从而

\[
\Delta(P_\varepsilon)=-\frac{12}{25}\varepsilon(\varepsilon+4).
\]

当 \(\varepsilon=10^{-12}\) 时，该值精确非零，但浮点残差仍小于 \(10^{-9}\) 的预定容差。故“小于容差”既不能证明共线，也不能把该点归类为外接圆点；它只提示需要更精细的误差分析或精确计算。

**失效分析。** 浮点舍入、抵消、病态行列式和样本稀疏都可能造成假阳性或假阴性；把图形像素重合当作相切，把有限网格未出现反例当作不存在，均属证据越级。即使数值结果随后被精确证实，也必须保留两步记录，不能倒写成“浮点实验已经证明”。

**习题 B3-EX-25。** 某实验得到 \(|\widehat\Delta|=3\times10^{-13}<\eta=10^{-9}\)。能否据此断言精确共线？还需要什么才能升级结论？

**解答。** 不能。该结果只说明在当前浮点过程和容差下是数值近零候选。本卡的 \(P_\varepsilon\) 已表明精确非零残差也可落入同一容差。要升级为精确共线，必须另给可审计的精确输入和零剩余、独立几何定理，或足以强制精确值为零的严格误差论证；单纯缩小显示误差或增加图片精度仍不够。

### 12. 方法路由、验证接口与本轮停止线

八张方法卡不是相互替代的“技巧清单”，而是带有不同证据责任的入口。路由时先判断对象和所需结论，再选择最小够用方法；一旦触发停止信号，就必须换法、补证或限缩定义域。

| 方法卡 | 优先使用的情形 | 首要停止信号 | 对应验证 |
|---|---|---|---|
| `B3-M-01` | 有向分比、圆幂、根轴和有限综合构形 | 符号混乱、同心圆、把图形外观当证明 | `B3-DM-53` |
| `B3-M-02` | 迹、共线共点、共轭坐标和齐次恒等式 | 零三元组、零坐标和、部分循环置换 | `B3-DM-54` |
| `B3-M-03` | 原点明确的向量关系、内积和模平方 | 未处理平移、零向量、复平方代替模平方 | `B3-DM-55` |
| `B3-M-04` | 位似像、反射共轭和中心外反演 | 零比率、反演中心、共轭例外、只有正向代入 | `B3-DM-56` |
| `B3-M-05` | 有限作图、存在唯一性和轨迹覆盖 | 不平行前提失败、交点不唯一、缺少反向恢复 | `B3-DM-57` |
| `B3-M-06` | 冻结外接圆锥曲线和参数退化 | 零系数、分裂支混入参数像、任意曲线扩张 | `B3-DM-58` |
| `B3-M-07` | 精确恒等式、有限重算和定义域拒绝 | 浮点污染、非零剩余、先算后查定义域 | `B3-DM-59` |
| `B3-M-08` | 猜想发现、反例搜索和病态诊断 | 把小残差当精确零、把有限采样当穷举 | `B3-DM-60` |

验证分账如下。八组程序均从头运行；`NUMERIC_EXPERIMENT` 只出现在 `B3-DM-60` 的候选发现阶段，最终结论另由精确公式和既有定理支持。

| 验证 | 证据类型 | 独立检查核心 |
|---|---|---|
| `B3-DM-53` | `SYMBOLIC_CERTIFICATE`、`FINITE_COMPUTED local` | 根轴投影恒等式、切线算例、同心两类拒绝 |
| `B3-DM-54` | `SYMBOLIC_CERTIFICATE`、`FINITE_COMPUTED local` | 迹恢复、共点行列式、边上点合法性和零和拒绝 |
| `B3-DM-55` | `SYMBOLIC_CERTIFICATE`、`FINITE_COMPUTED local` | \(OH^2\) 恒等式、复数对乘法模恒等式 |
| `B3-DM-56` | `SYMBOLIC_CERTIFICATE`、`FINITE_COMPUTED local` | 位似中心公式、反演对合、距离律和不动圆 |
| `B3-DM-57` | `SYMBOLIC_CERTIFICATE`、`FINITE_COMPUTED local` | 一般／直角／等边作图输出和轨迹反向恢复 |
| `B3-DM-58` | `SYMBOLIC_CERTIFICATE` | 等角代入、Steiner 恒等式、等腰分裂和零式拒绝 |
| `B3-DM-59` | `SYMBOLIC_CERTIFICATE`、`FINITE_COMPUTED local` | 等角对合叉积、精确输入、非零剩余与预期拒绝 |
| `B3-DM-60` | `NUMERIC_EXPERIMENT`、`SYMBOLIC_CERTIFICATE`、`FINITE_COMPUTED local` | 浮点候选、精确 Simson 退化及近零非零反例 |

本轮只新增《方法目录》及 R6 验证层，不回写 R1—R5 历史结论。八卡之间仅有 07 依赖 02、08 依赖 07 两条方法依赖边，无循环；没有新增定理卡、对象卡或问题卡，没有扩展 T06／T07，也没有授予任何闭合级别。完成实际解压复验后，本轮停止，不自动进入 R7。

## English Version

### 1. Scope, Evidence and Stopping Line

This round executes R6 of the [Construction Plan](施工规划·Construction%20Plan.md) and establishes eight formal method cards, `B3-M-01—08`: synthetic methods, homogeneous coordinates, vector/complex notation, transformations, ruler-and-compass constructions and loci, conic interfaces, exact symbolic computation, and numerical experiments. Every card follows the sequence “method statement → applicable models → reasoning or algorithmic steps → classical example → failure conditions → exercise and solution” and complies with the [Corpus Freeze and Card Schemas](语料冻结与卡片规范·Corpus%20Freeze%20and%20Card%20Schemas.md).

The method cards reuse only results already proved in the [Axioms and Definitions](公理与定义·Axioms%20and%20Definitions.md), [Core Theorems I](核心定理%20I·Core%20Theorems%20I.md), [Core Theorems II](核心定理%20II·Core%20Theorems%20II.md), and [Core Theorems III](核心定理%20III·Core%20Theorems%20III.md). The inversion distance identity, vector length identity, and two-way locus coverage added in this round receive general proofs in Section 3 or in the relevant card. Program outputs support only stated exact certificates, finite computations, or numerical candidates; they do not replace those proofs.

T06 uses only the frozen circles, Steiner circumellipse, Kiepert conic, and circumconic substitution interface. T07 treats only finite constructions, inversion, and loci required by seed objects, without building a general theory of constructibility. This round creates no new theorem cards, R7 object cards, or R8 problem cards. It develops no arbitrary cubics, envelope classification, general projective transformations, complex analysis, abstract field theory, or decision theory for real-closed fields, and starts no whole-ETC crawl. It stops after acceptance; R7 requires separate authorization.

### 2. Source Reading and Method Dependency Graph

The sole external source remains `B3-S01`: Paul Yiu, *Introduction to the Geometry of the Triangle*, Version 13.0411, April 2013. The same PDF was revalidated, with SHA256 `3fd970c3a7cabb180fd187df466f7463164e7a1746aae28e646eaaaaa20215fa`. Only the following passages actually read page by page are marked `PASSAGES`. Complex ordered-pair arithmetic, the inversion identities, the machine-audit protocol, and the numerical protocol are project definitions or proofs; no corresponding textbook chapter is falsely claimed.

| Method card | Source passage | Printed page | PDF position | Use and restriction in this round |
|---|---|---:|---:|---|
| `B3-M-01` | §1.1.4–§1.1.5 | 3–4 | 11–12 | directed quantities, Ceva/Menelaus and circle power; the radical-axis proof refers back to R3 |
| `B3-M-02` | §3.1.1–§3.2.2 | 25–30 | 33–38 | homogeneous/absolute barycentrics, traces and the Gergonne/Nagel examples |
| `B3-M-03` | §1.1.1, §2.1.1–§2.1.3 | 1, 15–16 | 9, 23–24 | vector notation and the Euler structure; complex pair operations are defined within the project |
| `B3-M-04` | §2.1.1–§2.1.3, §5.1–§5.2 | 15–16, 61–64 | 23–24, 69–72 | homothety and isogonal reflection; inversion uses only the finite interface proved in Section 3 |
| `B3-M-05` | §1.2.1, §2.2.1–§2.2.3 | 5, 17–18 | 13, 25–26 | circumcenter, nine-point circle and midpoint locus; no unproved construction assertion is imported |
| `B3-M-06` | §9.1, §11.3.1, §11.3.3 | 109–110, 133 | 117–118, 141 | finite substitution interfaces for circumconics, Steiner and Kiepert |
| `B3-M-07`, `B3-M-08` | project-internal R5 certificates and theorem interfaces | — | — | exact involution certificate, pedal degeneracy and development corrections; no new external source |

The only inter-card dependencies are that `B3-M-07` invokes the coordinate-domain workflow of `B3-M-02`, and `B3-M-08` invokes the exact-review workflow of `B3-M-07`. Every other card refers only to existing axioms, theorems, and the preliminary lemmas of this file:

\[
01,02,03,04,05,06\longleftarrow\text{R2/R3/R4/R5},\qquad
07\longleftarrow02,\qquad08\longleftarrow07.
\]

There is no numerical refutation of an exact certificate, no substitution of symbolic output for a theorem proof, and no circular method-card proof. The `dependencies` field of each card lists every direct invocation; method numbers indicate no mathematical priority.

### 3. Cross-Method Lemmas and Evidence Gates

**Lemma 3.1 | Finite complex-pair arithmetic.** In this project, complex notation is only an abbreviation for finite arithmetic in \(\mathbb R^2\). For \(z=(x,y)\) and \(u=(s,t)\), define

\[
z+u=(x+s,y+t),\qquad zu=(xs-yt,xt+ys),
\]

\[
\overline z=(x,-y),\qquad |z|^2=z\overline z=x^2+y^2.
\]

Direct expansion gives

\[
|zu|^2=|z|^2|u|^2.
\]

In particular, if \(u\overline u=1\), multiplication by \(u\) preserves \(|z|^2\). No limit, continuity, complex exponential, complex logarithm, or abstract field theory is used. A square root of the modulus is taken only when an actual length is required, and then in the real nonnegative branch.\(\square\)

**Lemma 3.2 | Inversion away from the center.** Given a finite point \(O\) and \(k>0\), define, for \(X\ne O\),

\[
\iota_{O,k}(X)=O+\frac{k^2}{OX^2}(X-O).
\]

Then \(\iota_{O,k}\) is an involution away from the center, and

\[
OX\cdot O\iota_{O,k}(X)=k^2.
\]

If \(X,Y\ne O\), with \(X'=\iota_{O,k}(X)\) and \(Y'=\iota_{O,k}(Y)\), then also

\[
X'Y'^2=\frac{k^4XY^2}{OX^2\,OY^2}.
\]

**Proof.** Translate so that \(O=0\), and put \(r^2=|X|^2\) and \(s^2=|Y|^2\). Then \(X'=k^2X/r^2\), whose squared modulus is \(k^4/r^2\); hence

\[
\iota_{0,k}(X')=k^2\frac{k^2X/r^2}{k^4/r^2}=X.
\]

The distance law follows from

\[
\begin{aligned}
|X'-Y'|^2
&=k^4\left(\frac1{r^2}+\frac1{s^2}-\frac{2X\cdot Y}{r^2s^2}\right)\\
&=\frac{k^4(r^2+s^2-2X\cdot Y)}{r^2s^2}
=\frac{k^4|X-Y|^2}{r^2s^2}
\end{aligned}
\]

The center \(O\) is outside the domain, and the collapse \(k=0\) is not called an inversion. This lemma does not by itself assert a complete inversion classification for arbitrary circles, lines, or angles.\(\square\)

**Lemma 3.3 | The substitution interface for circumconics.** A nonzero coefficient triple \((p,q,r)\) gives

\[
\mathcal C_{p,q,r}:pyz+qzx+rxy=0,
\]

which automatically passes through \(A=1:0:0\), \(B=0:1:0\), and \(C=0:0:1\). In the principal isogonal domain \(xyz\ne0\), if \(P=x:y:z\) lies on the line

\[
\ell:\alpha x+\beta y+\gamma z=0,
\]

then \(P^*=a^2yz:b^2zx:c^2xy\) satisfies

\[
a^2\alpha yz+b^2\beta zx+c^2\gamma xy=0.
\]

**Proof.** Substituting the three coordinates of \(P^*\) into the left-hand side gives

\[
a^2b^2c^2xyz(\alpha x+\beta y+\gamma z)=0.
\]

The principal domain makes the common factor nonzero, so substitution is an equivalence. Taking \((p,q,r)=(a^2\alpha,b^2\beta,c^2\gamma)\) gives the stated form. Sideline extensions, vertices, and the zero coefficient triple are separate cases; the formula is not promoted to an exception-free global bijection.\(\square\)

**Evidence gates.** Every method card must pass the following separation of accounts; “the run succeeded” is not itself a mathematical conclusion.

| Evidence layer | Conclusions supported in this round | Material that must also be disclosed | Not entailed |
|---|---|---|---|
| `DEFINED_HERE` | project notation, finite commands, or experimental protocols | inputs, outputs, parameters and domains | adoption of the same definition externally |
| `PROVED_HERE` | a general proposition for every legal input | hypotheses, reasoning chain, special cases and dependencies | replacement of a general proof by finite instances |
| `STANDARD_EXTERNAL` | expressly identified finite canonical operations or known interfaces | edition, section, pages and scope of use | unread chapters or a more general theory |
| `SYMBOLIC_CERTIFICATE` | exact algebraic identities and expected rejections | exact inputs, zero residues, simplification rules and rejection paths | external independent review or branch-wide decidability |
| `FINITE_COMPUTED local` | independent recomputation for specified finite inputs | input values, independent paths and pointwise results | a universal conclusion for all triangles |
| `NUMERIC_EXPERIMENT` | conjectures, counterexample candidates and error diagnosis | samples, tolerances, floating residuals and subsequent exact adjudication | exact incidence, tangency, identities or nonexistence |

### 4. B3-M-01: Synthetic Methods—Directed Quantities, Circle Power and Radical Axes

```yaml
id: B3-M-01
kind: METHOD
status: ACTIVE
title_zh: 综合法的构形压缩与根轴路由
title_en: Configuration compression and radical-axis routing by synthetic methods
aliases: [综合几何, 有向量, 圆幂法, synthetic geometry, directed quantities, circle power]
sector: T01
definition: 用相似、位似、有向分比、圆幂和根轴压缩关联与度量推理／compress incidence and metric reasoning by similarity, homothety, directed ratios, circle power and radical axes
domain: 非退化参照构形及定理所列有限定义域；有向量沿固定方向；两圆根轴要求圆心不同／nondegenerate configurations and stated finite theorem domains; directed quantities along a fixed direction; distinct centers for a two-circle radical axis
degeneracy: 同心不等半径无等幂点，重合圆无唯一根轴；切线与公共弦只是特例／distinct concentric circles have no equal-power points and coincident circles no unique axis; tangency and common chords are special cases
sources: [B3-S01 §1.1.4–§1.1.5 printed 3–4 PDF 11–12 PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-53, FINITE_COMPUTED local B3-DM-53]
dependencies: [B3-AX-01, B3-THM-01, B3-THM-02, B3-THM-03, B3-THM-04]
dedup_key: synthetic configuration selection with directed signs and explicit power-locus separation
verification: [B3-DM-53]
non_entailments: 不把图形外观当作证明；不把根轴局限于实际公共弦；同心圆不得强行指定唯一根轴／appearance is not proof; a radical axis is not restricted to an actual common chord; no forced unique axis for concentric circles
revision: R6-v0.1@2026-12-07
```

**Method statement and applicable models.** The synthetic method first translates a problem into a finite configuration, then selects the theorem that eliminates the most intermediate quantities: directed ratios for collinearity and concurrence, circle power for chords and secants, radical axes for equal-power conditions on two circles, and similarity or homothety for proportional parallel configurations. Every step retains the theorem's finiteness, orientation, and nondegeneracy hypotheses.

**Reasoning steps.** ① Fix the reference and positive direction; ② write intersections, parallelism, perpendicularity, and circle relations as traceable hypotheses; ③ select existing interfaces such as `B3-THM-01—04`, without adding a tacit new theorem in a method card; ④ check whether the resulting object is unique, merely a projective line, or only a candidate locus; ⑤ finally review coincident vertices, tangency, parallelism, concentricity, and other exceptions.

**Classical example: finding a radical axis by power projection.** Let two circles have centers \(O_1,O_2\), radii \(R_1,R_2\), and \(d=O_1O_2>0\). A point \(P\) has equal power precisely when

\[
PO_1^2-R_1^2=PO_2^2-R_2^2.
\]

Let \(M\) be the foot of \(P\) on \(O_1O_2\), and let \(t=O_1M\) be directed along \(O_1O_2\). Then

\[
PO_1^2=PM^2+t^2,\qquad PO_2^2=PM^2+(d-t)^2.
\]

Substitution and cancellation of \(PM^2\) give

\[
2dt=d^2+R_1^2-R_2^2,\qquad
t=\frac{d^2+R_1^2-R_2^2}{2d}.
\]

Thus the equal-power points are exactly the line through \(M\) perpendicular to \(O_1O_2\); this is the radical axis of `B3-THM-04`. The derivation does not require the circles to intersect, so the radical axis persists when there are no common points. If \(d=0\) and the radii differ, the equal-power equation has no solution; if the circles coincide, it becomes an identity and determines no unique radical axis.

**Finite example.** For \(O_1=(0,0)\), \(R_1=2\), \(O_2=(6,0)\), and \(R_2=4\),

\[
t=\frac{36+4-16}{12}=2.
\]

The radical axis is \(x=2\), also the common tangent at the external tangency point. For every \(P=(2,y)\), both circle powers equal \(y^2\), independently verifying the whole line rather than only the tangency point.

**Failure analysis.** Dropping directed signs confuses Menelaus's \(-1\) with Ceva's \(+1\). Defining a radical axis as a “common chord” wrongly excludes disjoint or nested circles. The projection formula divides by zero when the centers coincide. Inferring congruence, tangency, or concurrence from visual appearance is no proof at all. When the synthetic route fails, change explicitly to coordinates or vectors rather than adding an unproved auxiliary theorem.

**Exercise B3-EX-18.** For \(O_1=(0,0)\), \(R_1=3\), \(O_2=(4,0)\), and \(R_2=2\), find the radical axis and explain why intersection of the circles need not be decided first.

**Solution.** The projection formula gives

\[
t=\frac{4^2+3^2-2^2}{2\cdot4}=\frac{21}{8}.
\]

The radical axis is the line through \((21/8,0)\) perpendicular to the \(x\)-axis, namely \(x=21/8\). The equal-power equation and its unique solution use only \(d=4\ne0\), not the existence of actual intersection points; a common chord, when present, is only a special case of the radical axis.

### 5. B3-M-02: Homogeneous Coordinates—Traces, Determinants and Domains

```yaml
id: B3-M-02
kind: METHOD
status: ACTIVE
title_zh: 齐次重心坐标的迹形与行列式方法
title_en: Trace and determinant methods in homogeneous barycentric coordinates
aliases: [重心坐标法, 三线坐标法, 行列式法, barycentric method, trilinear method, determinant method]
sector: T03
definition: 以非零齐次三元组、迹形和行列式处理共线共点及坐标共轭／use nonzero homogeneous triples, trace forms and determinants for incidence and coordinate conjugacies
domain: 非退化参照三角形；射影点为非零三元组；仿射规范化另要求坐标和非零；循环置换必须同步／nondegenerate reference; nonzero triples for projective points; nonzero coordinate sum for affine normalization; simultaneous cyclic substitution
degeneracy: 零三元组不是点，零坐标和是无穷远方向；边上零坐标仍可合法，某些共轭在顶点拒绝／a zero triple is not a point and zero sum is a direction at infinity; sideline zeros can be valid while some conjugacies reject vertices
sources: [B3-S01 §3.1.1–§3.2.2 printed 25–30 PDF 33–38 PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-54, FINITE_COMPUTED local B3-DM-54]
dependencies: [B3-AX-01, B3-AX-03, B3-AX-04, B3-AX-05, B3-THM-01, B3-THM-08]
dedup_key: projective-triple validation followed by trace determinants and delayed affine normalization
verification: [B3-DM-54]
non_entailments: 不把坐标和为零的点仿射化；不把零坐标等同于零三元组；不把循环置换只作用于部分符号／no affine normalization at zero coordinate sum; a zero coordinate is not a zero triple; cyclic substitution is never partial
revision: R6-v0.1@2026-12-07
```

**Method statement and applicable models.** Homogeneous coordinates turn incidence into polynomial relations and postpone division and affine normalization as long as possible. For \(P=x:y:z\), first check \((x,y,z)\ne(0,0,0)\), then distinguish a finite point with \(q_P=x+y+z\) nonzero from a direction at infinity with \(q_P=0\). Only the former may be written

\[
P=\frac{xA+yB+zC}{q_P}.
\]

**Algorithmic steps.** ① Use one reference triangle and one coordinate type; ② generate lines from trace forms or cross products; ③ check concurrence by point-on-line substitution or a determinant of three lines; ④ simplify identities exactly and homogeneously first; ⑤ normalize only at the end and only when the domain permits; ⑥ when cycling, simultaneously rotate the corresponding roles of \((A,B,C)\), \((a,b,c)\), \((S_A,S_B,S_C)\), and \((x,y,z)\).

Three projective points \(P_i=x_i:y_i:z_i\) are collinear precisely when

\[
\det\begin{pmatrix}
x_1&y_1&z_1\\
x_2&y_2&z_2\\
x_3&y_3&z_3
\end{pmatrix}=0,
\]

but a zero determinant asserts only projective collinearity, not three distinct finite points or a uniquely determined ordinary line.

**Classical example: recovering Gergonne concurrence from contact traces.** Let the semiperimeter be \(\sigma\). `B3-THM-08` has proved that the incircle contact points can be written

\[
X=0:\sigma-c:\sigma-b,\qquad
Y=\sigma-c:0:\sigma-a,\qquad
Z=\sigma-b:\sigma-a:0.
\]

These traces are respectively proportional to those of

\[
Ge=\frac1{\sigma-a}:\frac1{\sigma-b}:\frac1{\sigma-c}
\]

For example, the first trace is read directly from the last two coordinates of \(Ge\), and the other two follow cyclically. Hence \(AX,BY,CZ\) are precisely the connectors \(A-Ge\), \(B-Ge\), and \(C-Ge\), concurrent at \(Ge\). Only trace forms and homogeneous scaling are needed; neither the contact points nor \(Ge\) must be converted to absolute coordinates.

**Failure analysis.** The triple \(P=1:-1:0\) is a valid direction at infinity but cannot be divided by its zero coordinate sum. The triple \(0:1:2\) is a valid sideline point and must not be rejected merely because it has a zero coordinate. Vertices make some conjugacy formulas produce \(0:0:0\), which must be rejected before any cancellation. Cycling coordinates without cycling side lengths creates false identities. Lengths, angles, and actual areas additionally require the metric interface of R2; a determinant alone supplies none of them.

**Exercise B3-EX-19.** Suppose

\[
X=0:4:3,\qquad Y=2:0:1,\qquad Z=3:2:0
\]

are the three traces of one point \(P\). Recover \(P\). If \(Z\) is replaced by \(1:1:0\), can the traces still concur at the same \(P\)?

**Solution.** From \(X\), \(y:z=4:3\), and from \(Y\), \(x:z=2:1\). Taking \(z=3\) gives \(y=4\) and \(x=6\), hence

\[
P=6:4:3,
\]

whose third trace is precisely \(6:4:0=3:2:0=Z\). After replacement by \(1:1:0\), the first two traces still force \(P=6:4:3\), requiring \(x:y=3:2\), contrary to \(1:1\). Thus no single \(P\) has all three traces.

### 6. B3-M-03: Vector and Complex Notation—Origins, Dot Products and Finite Arithmetic

```yaml
id: B3-M-03
kind: METHOD
status: ACTIVE
title_zh: 向量与复数有限算术的度量恒等式方法
title_en: Metric identities by finite vector and complex-pair arithmetic
aliases: [向量法, 复数记法, 内积法, vector method, complex notation, dot-product method]
sector: T03
definition: 用平移后的向量、内积及有序对复数乘法推导有限度量恒等式／derive finite metric identities by translated vectors, dot products and ordered-pair complex multiplication
domain: 欧氏平面有限点；先固定原点；复数只用有限对运算；模平方分母为零时禁止相除／finite Euclidean points with a fixed origin; finite pair arithmetic only; no division by a zero squared modulus
degeneracy: 等边时 OH 为零但公式仍成立；零向量无单位方向，原点选择不当会引入平移误差／equilateral OH is zero while the formula remains valid; a zero vector has no unit direction and poor origin handling causes translation errors
sources: [B3-S01 §1.1.1 and §2.1.1–§2.1.3 printed 1 and 15–16 PDF 9 and 23–24 PASSAGES, PROJECT Lemma 3.1 finite complex-pair definition]
evidence: [DEFINED_HERE, PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-55, FINITE_COMPUTED local B3-DM-55]
dependencies: [B3-AX-01, B3-AX-08, B3-THM-05, Lemma 3.1]
dedup_key: origin-fixed vector identities with real-pair complex multiplication and no analytic extension
verification: [B3-DM-55]
non_entailments: 不把模平方写成未取共轭的复平方；不调用复分析、拓扑或抽象域论；不在零向量处单位化／squared modulus is not an unconjugated complex square; no complex analysis, topology or abstract field theory; no unitization of a zero vector
revision: R6-v0.1@2026-12-07
```

**Method statement and applicable models.** The vector method first translates to a suitable origin, writes collinearity as a linear relation, perpendicularity as a zero dot product, and length as a squared modulus. Here complex numbers are only the ordered-pair abbreviation of Lemma 3.1; they share vector addition and real scalar multiplication. Multiplication by \(u\) with \(u\overline u=1\) compresses rotation calculations. Every step uses only finite addition, subtraction, multiplication, division, and expressly nonzero denominators.

**Classical example: from the Euler vector relation to \(OH^2\).** Take the circumcenter \(O\) as origin and let the vertex position vectors be \(\mathbf a,\mathbf b,\mathbf c\). Then

\[
|\mathbf a|=|\mathbf b|=|\mathbf c|=R,\qquad
\mathbf h=\mathbf a+\mathbf b+\mathbf c.
\]

The second relation is the vector criterion for the orthocenter in `B3-THM-05`. Hence

\[
OH^2=|\mathbf h|^2
=3R^2+2(\mathbf a\cdot\mathbf b+\mathbf b\cdot\mathbf c+\mathbf c\cdot\mathbf a).
\]

On the other hand,

\[
a^2=|\mathbf b-\mathbf c|^2=2R^2-2\mathbf b\cdot\mathbf c
\]

and its cyclic relations add to

\[
a^2+b^2+c^2
=6R^2-2(\mathbf a\cdot\mathbf b+\mathbf b\cdot\mathbf c+\mathbf c\cdot\mathbf a).
\]

Eliminating the dot-product sum gives the general identity

\[
\boxed{OH^2=9R^2-(a^2+b^2+c^2)}.
\]

The derivation uses only equal distances on the circumcircle, vector squared moduli, and the proved orthocenter relation. It holds for right, isosceles, and equilateral triangles. In the equilateral case \(a^2=b^2=c^2=3R^2\), so the right-hand side is zero, consistently with coincidence of the three centers; no unique Euler line is required.

**Complex-pair example.** For \(z=(x,y)\) and \(u=(s,t)\), the identity

\[
|zu|^2=(xs-yt)^2+(xt+ys)^2=(x^2+y^2)(s^2+t^2)
\]

holds by direct expansion. Thus the unit-modulus condition \(s^2+t^2=1\) alone guarantees preservation of modulus under rotation, without writing \(u\) as a complex exponential.

**Failure analysis.** Treating position vectors as point differences without first translating introduces origin terms. Writing \(|z|^2\) as \(z^2\) loses the conjugate. Computing \(w/z\) or a unit direction at \(z=0\) is undefined. Invoking continuity, principal arguments, complex exponentials, or abstract algebraic structures leaves this round's finite elementary arithmetic and must be routed to a junction zone rather than retained under this card.

**Exercise B3-EX-20.** Use the identity of this card to find \(OH\) in a 3—4—5 right triangle, and check it with \(A=(0,0)\), \(B=(4,0)\), and \(C=(0,3)\).

**Solution.** The hypotenuse is \(5\), so \(R=5/2\), and

\[
OH^2=9\cdot\frac{25}{4}-(9+16+25)=\frac{25}{4},
\qquad OH=\frac52.
\]

The right angle is at \(A\), hence \(H=A=(0,0)\), while the circumcenter is the hypotenuse midpoint \(O=(2,3/2)\). Direct calculation likewise gives \(OH^2=2^2+(3/2)^2=25/4\).

### 7. B3-M-04: Transformation Methods—Homothety, Conjugacy and Off-Center Inversion

```yaml
id: B3-M-04
kind: METHOD
status: ACTIVE
title_zh: 变换复用及其例外集追踪
title_en: Reuse by transformations with explicit exceptional-set tracking
aliases: [变换法, 位似法, 等角变换, 反演, transformation method, homothety, isogonal transform, inversion]
sector: T05
definition: 用位似、反射共轭和中心外反演复用已证关系，并同步追踪例外集／reuse proved relations by homothety, reflected conjugacies and off-center inversion while tracking exceptions
domain: 位似作为双射要求非零比率；等角与共轭沿用各自卡定义域；反演要求 k 正且输入非中心／nonzero ratio for an invertible homothety; native domains for isogonal and other conjugacies; positive k and noncenter input for inversion
degeneracy: 等边位似中心可重合；零比率和零反演半径均为坍缩，反演中心与共轭顶点必须拒绝／homothetic centers may coincide in equilateral cases; zero ratio and zero inversion radius collapse, while inversion centers and conjugacy vertices are rejected
sources: [B3-S01 §2.1.1–§2.1.3 and §5.1–§5.2 printed 15–16 and 61–64 PDF 23–24 and 69–72 PASSAGES, PROJECT Lemma 3.2 off-center inversion identities]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-56, FINITE_COMPUTED local B3-DM-56]
dependencies: [B3-AX-01, B3-AX-08, B3-THM-05, B3-THM-06, B3-THM-12, B3-THM-13, Lemma 3.2]
dedup_key: transformation-native domains with nonzero-ratio, conjugacy-exception and off-center inversion gates
verification: [B3-DM-56]
non_entailments: 不把零比率坍缩当作可逆位似；不把反演中心补入普通公式；不展开一般射影变换或完整反演分类／zero-ratio collapse is not invertible homothety; the inversion center is not adjoined to the ordinary formula; no general projective maps or complete inversion classification
revision: R6-v0.1@2026-12-07
```

**Method statement and applicable models.** Transformation methods recognize a new configuration as the image of a known one, but every step must transport both the objects and their domains. Homothety transports parallelism and ratios, isogonal conjugacy transports angle-bisector reflection relations, and inversion transports distance relations away from its center. If an output lies at a vertex, on a sideline, at infinity, or at the inversion center, return to the native card's case analysis instead of concealing the exception with a formal formula.

**Algorithmic steps.** ① Specify the transformation's center, ratio, radius, or reflection axis; ② write the input domain and excluded set; ③ invoke only proved image formulas; ④ check whether outputs are finite, nonzero, and nondegenerate; ⑤ if surjectivity or locus coverage is claimed, prove backward recovery separately rather than checking only forward substitution.

**Classical example: the nine-point center by homothety.** The medial triangle is \(h(G,-1/2)(ABC)\), so its circumcenter \(N\) is the image of the circumcenter \(O\) under the same homothety:

\[
N=G-\frac12(O-G)=\frac32G-\frac12O.
\]

`B3-THM-05` gives \(H-O=3(G-O)\), or \(H=3G-2O\), and therefore

\[
N=\frac{O+H}{2}.
\]

This is precisely the nine-point-center formula of `B3-THM-06`. In the equilateral case \(O=G=H=N\); the homothety and midpoint formulas remain valid, but no arbitrary Euler line may be selected.

**Inversion example.** Take \(O=(0,0)\) and \(k=3\). The images of \(X=(2,0)\) and \(Y=(0,1)\) are

\[
X'=\frac92(1,0)=\left(\frac92,0\right),\qquad
Y'=9(0,1)=(0,9).
\]

The distance formula of Lemma 3.2 gives

\[
X'Y'^2=\frac{3^4(2^2+1^2)}{2^2\cdot1^2}=\frac{405}{4},
\]

agreeing with direct evaluation of \((9/2)^2+9^2\). A second inversion recovers \(X,Y\) by involutivity.

**Failure analysis.** Ratio \(r=0\) collapses every point to the center and is not an invertible homothety. Isogonal conjugacy produces a zero triple at vertices and has special sideline and circumcircle exceptions. The inversion center has no ordinary image, and \(k=0\) is likewise a collapse. Checking that several points lie in an image set does not prove locus coverage. This card uses no undefined general projective transformation and does not infer a complete inversion classification of all circles and lines from the distance formula alone.

**Exercise B3-EX-21.** For \(\iota_{O,k}\), find the radial distance relation between \(X\) and \(X'\), and determine every point satisfying \(X'=X\).

**Solution.** By definition,

\[
OX'=\frac{k^2}{OX},\qquad OX\cdot OX'=k^2.
\]

If \(X'=X\), then \(OX^2=k^2\). Since \(OX>0\) and \(k>0\), this gives \(OX=k\). Conversely, when \(OX=k\), the scaling factor \(k^2/OX^2=1\), so indeed \(X'=X\). Thus the fixed points are exactly those on the circle with center \(O\) and radius \(k\); the center remains outside the domain.

### 8. B3-M-05: Ruler and Compass and Loci—Finite Commands, Existence, Uniqueness and Two-Way Coverage

```yaml
id: B3-M-05
kind: METHOD
status: ACTIVE
title_zh: 有限尺规作图与轨迹的双向证明
title_en: Finite ruler-and-compass constructions and two-way locus proofs
aliases: [尺规作图, 轨迹法, 存在唯一性, ruler and compass, locus method, existence and uniqueness]
sector: T07
definition: 用有限正典作图指令构造种子对象，并以正向代入和反向恢复证明轨迹／construct seed objects by finite canonical operations and prove loci by forward substitution and backward recovery
domain: 非退化参照三角形及明确定义的有限点线圆；每次交点、平分线、中点和圆指令须满足各自前提／nondegenerate reference and defined finite points, lines and circles; each intersection, bisector, midpoint and circle command requires its own premises
degeneracy: 等边 O 与 H 重合仍可取中点；平行线、重合点和无交圆不得伪造唯一交点／coincident equilateral O and H still have a midpoint; parallel lines, coincident points and disjoint circles yield no fabricated unique intersection
sources: [B3-S01 §1.2.1 and §2.2.1–§2.2.3 printed 5 and 17–18 PDF 13 and 25–26 PASSAGES]
evidence: [DEFINED_HERE, PROVED_HERE, STANDARD_EXTERNAL B3-S01 finite construction passages, SYMBOLIC_CERTIFICATE B3-DM-57, FINITE_COMPUTED local B3-DM-57]
dependencies: [B3-AX-01, B3-AX-08, B3-THM-05, B3-THM-06, B3-THM-07]
dedup_key: finite construction commands with existence-uniqueness certificates and surjective locus recovery
verification: [B3-DM-57]
non_entailments: 不把可作图性、存在性和唯一性混同；不建立一般可作图性理论；不把单方向点集包含当作完整轨迹／constructibility, existence and uniqueness are distinct; no general constructibility theory; one-way containment is not a complete locus
revision: R6-v0.1@2026-12-07
```

**Method statement and applicable models.** This round treats “draw the line through two distinct points,” “construct the perpendicular bisector or midpoint of a given segment,” “draw the perpendicular from a vertex to the opposite sideline,” “take the intersection of two nonparallel lines,” and “draw the circle with a given center through a given point” as finite `STANDARD_EXTERNAL` canonical operations. A method card must list the command sequence and prove existence, uniqueness, and the required property of its output; it does not investigate whether arbitrary numbers or arbitrary objects are ruler-and-compass constructible.

**Classical construction: circumcenter, orthocenter and nine-point circle.** For nondegenerate \(ABC\), perform the following steps:

1. Construct the perpendicular bisectors of \(AB\) and \(CA\), meeting at \(O\). The two side directions differ, so these bisectors are nonparallel and have a unique intersection, with \(OA=OB=OC\).
2. Construct the perpendiculars from \(A\) and \(B\) to \(BC\) and \(CA\), respectively, meeting at \(H\). These two perpendiculars are likewise nonparallel, so \(H\) is unique.
3. Construct the midpoint \(N\) of \(OH\) and the midpoint \(D\) of \(BC\), then draw the circle with center \(N\) through \(D\).

By `B3-THM-06`, the resulting circle is the nine-point circle and has radius \(R/2\). In the equilateral case \(O=H=N\); the midpoint remains defined and the construction does not require a unique Euler line to be drawn first. In a right triangle \(H=A\), and the same algorithm is unchanged.

**Classical locus: midpoints of \(HP\) for \(P\) on the circumcircle.** Fix \(A,B,C,H,O\). Let \(P\) vary on the circumcircle and let \(X\) be the midpoint of \(HP\). The homothety \(h(H,1/2)\) maps the circumcircle to the circle with center

\[
N=H+\frac12(O-H)=\frac{O+H}{2}
\]

and radius \(R/2\), namely the nine-point circle. Hence every such \(X\) lies on the nine-point circle. Conversely, if \(X\) lies on the nine-point circle, take

\[
P=2X-H
\]

Then \(P\) is the image of \(X\) under \(h(H,2)\), so it lies on the circumcircle, and \(X\) is precisely the midpoint of \(HP\). Therefore the locus is the entire nine-point circle, not merely some of its points.

**Failure analysis.** Two coincident points determine no unique connector; two parallel lines have no finite intersection; two circles may be disjoint, tangent, secant, or coincident, so a unique intersection cannot be assumed. A midpoint locus proved only by forward containment may omit points of the target circle. A finite construction sequence also does not prove a general constructibility criterion and treats no arbitrary construction outside the seed objects.

**Exercise B3-EX-22.** Use the algorithm of this card to find \(O,H,N,D\) for \(A=(0,0)\), \(B=(4,0)\), and \(C=(0,3)\), and write the equation of the resulting nine-point circle.

**Solution.** The right angle is at \(A\), so \(H=A=(0,0)\), while the circumcenter is the hypotenuse midpoint \(O=(2,3/2)\). Thus

\[
N=\frac{O+H}{2}=\left(1,\frac34\right),\qquad
D=\frac{B+C}{2}=\left(2,\frac32\right)=O.
\]

Moreover,

\[
ND^2=(2-1)^2+\left(\frac32-\frac34\right)^2=\frac{25}{16}.
\]

The nine-point circle has equation

\[
(x-1)^2+\left(y-\frac34\right)^2=\frac{25}{16},
\]

and its radius \(5/4\) is exactly half the circumradius \(5/2\).

### 9. B3-M-06: Conic Interfaces—Substitution, Parametric Images and Zero-Form Rejection

```yaml
id: B3-M-06
kind: METHOD
status: ACTIVE
title_zh: 冻结圆锥曲线接口的代入与退化裁决
title_en: Substitution and degeneracy decisions for frozen conic interfaces
aliases: [圆锥曲线法, 外接圆锥曲线, 参数像, conic method, circumconic, parametric image]
sector: T06
definition: 对冻结圆、椭圆和双曲线接口执行精确代入、共轭变换和参数像退化分析／perform exact substitution, conjugacy transformation and parametric-image degeneracy analysis for frozen circle, ellipse and hyperbola interfaces
domain: 非零二次系数和明示齐次坐标；共轭沿用主定义域及另列扩展；曲线分类只用既有已证结论／nonzero quadratic coefficients and stated homogeneous coordinates; native conjugacy domains and separate extensions; classification only by existing proved results
degeneracy: 等腰曲线分裂，等边系数全零；代数零集、有限部分与参数像分别裁决／isosceles forms split and equilateral coefficients vanish; algebraic zero set, affine part and parametric image are decided separately
sources: [B3-S01 §9.1 and §11.3.1 and §11.3.3 printed 109–110 and 133 PDF 117–118 and 141 PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-58]
dependencies: [B3-AX-01, B3-AX-03, B3-AX-04, B3-AX-05, B3-THM-13, B3-THM-14, B3-THM-17, Lemma 3.3]
dedup_key: nonzero-coefficient circumconic substitution with algebraic-equation and parametric-image separation
verification: [B3-DM-58]
non_entailments: 不把恒等零式当作全平面轨迹；不把分裂曲线另一支并入参数像；不展开任意曲线、包络或一般代数几何分类／a zero form is not an all-plane locus; an extra split branch is not part of the parametric image; no arbitrary curves, envelopes or general algebraic-geometric classification
revision: R6-v0.1@2026-12-07
```

**Method statement and applicable models.** The conic method separates equations, parametrizations, and conjugacy relations before substitution. A circumconic is written uniformly as \(\mathcal C_{p,q,r}\) in Lemma 3.3, with \((p,q,r)\ne(0,0,0)\) required. A claim about curve type, parameter coverage, or perspectivity must cite an existing proof such as `B3-THM-17`; the appearance of a quadratic form or a picture is insufficient.

**Algorithmic steps.** ① Check that the coefficient triple and input triple are nonzero; ② state whether the object under discussion is an algebraic zero set, a finite affine part, or a parametric image; ③ substitute within the native conjugacy domain and retain common factors; ④ check isosceles splitting, equilateral zero forms, infinite branches, and parameter endpoints; ⑤ stop at higher-degree curves or unfrozen envelopes rather than expanding under the label of an “analogous method.”

**Classical example: the line at infinity and the Steiner circumellipse.** In the principal isotomic domain \(xyz\ne0\), if \(P=x:y:z\) lies on the line at infinity

\[
x+y+z=0,
\]

then `B3-THM-14` gives \(P^\bullet=yz:zx:xy\). Substitution into

\[
\mathcal E_S:xy+yz+zx=0
\]

gives

\[
(yz)(zx)+(zx)(xy)+(xy)(yz)=xyz(x+y+z)=0.
\]

Conversely, if \(Q\) lies on \(\mathcal E_S\) and belongs to the principal isotomic domain, set \(P=Q^\bullet\); involutivity gives backward recovery. The coordinate sum of \(P\) is precisely the ellipse quadratic form of \(Q\), so \(P\) lies on the line at infinity. This proves two-way correspondence in the principal domain. Sideline extensions remain separate R5 cases, and no exception-free global bijection is claimed.

**Degenerate example: isosceles Kiepert splitting.** When \(b=c\) and the triangle is not equilateral, the Kiepert quadratic becomes

\[
(b^2-c^2)yz+(c^2-a^2)zx+(a^2-b^2)xy
=(c^2-a^2)x(z-y).
\]

Its algebraic zero set splits into the sideline \(x=0\) and the symmetry axis \(y=z\). The parametric coordinates of `B3-THM-17` have equal second and third entries here, so the parametric image lies only on \(y=z\); the additional \(x=0\) branch cannot be included. In the equilateral case all three coefficients vanish and the equation is an identity, yet every legal parametric representative is only \(G\), never an all-plane locus.

**Failure analysis.** Omitting the nonzero-coefficient condition treats \(0=0\) as a curve. Merely checking that parametric points satisfy an equation can confuse a larger zero set containing the parametric image with that image itself. Direct substitution of reciprocal formulas outside the principal conjugacy domain hides zero denominators. Extending a finite quadratic interface to arbitrary cubics, every special conic, or envelope classification exceeds the frozen T06 scope.

**Exercise B3-EX-23.** Suppose \(b=c\) but the triangle is not equilateral. Factor the Kiepert quadratic equation, and identify both branches of its algebraic zero set and the location of the Kiepert parametric image.

**Solution.** Since \(b^2=c^2\), the original equation becomes

\[
(c^2-a^2)x(z-y)=0.
\]

Non-equilateral geometry guarantees \(c^2-a^2\ne0\), so the zero set is \(x=0\) or \(y=z\). Here \(x=0\) is a reference-triangle sideline and \(y=z\) is the symmetry axis. In this isosceles case the R5 parametric coordinates have equal second and third entries, so the parametric image lies only on \(y=z\) and excludes the extra sideline branch.

### 10. B3-M-07: Exact Symbolic Computation—Certificates, Zero Residues and Expected Rejections

```yaml
id: B3-M-07
kind: METHOD
status: ACTIVE
title_zh: 精确符号证书的可审计流程
title_en: An auditable workflow for exact symbolic certificates
aliases: [符号计算, 精确证书, 定义域拒绝, symbolic computation, exact certificate, domain rejection]
sector: T08
definition: 以精确输入、定义域闸门、零剩余和独立有限重算审计代数恒等式／audit algebraic identities by exact inputs, domain gates, zero residues and independent finite recomputation
domain: 明示的有限代数表达式；所有除法分母和齐次三元组先检查；浮点输入不进入精确证书／stated finite algebraic expressions; denominators and homogeneous triples checked first; no floating inputs in exact certificates
degeneracy: 零分母、零三元组、非零剩余和浮点输入分别拒绝；失败运行不计通过／zero denominators, zero triples, nonzero residues and floating inputs are separately rejected; failed runs do not count as passes
sources: [PROJECT B3-DM-47 exact isogonal-involution certificate, PROJECT B3-R5 development-log exact-input correction]
evidence: [DEFINED_HERE, PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-59, FINITE_COMPUTED local B3-DM-59]
dependencies: [B3-M-02, B3-THM-13]
dedup_key: exact-input domain gates followed by auditable zero residues and independent rejection tests
verification: [B3-DM-59]
non_entailments: 不把程序无报错当作恒等式通过；不把符号证书当作外部独立审稿或整支 L3；不把非法输入静默延拓／no error-free run is an identity pass; a symbolic certificate is neither external review nor branch-wide L3; invalid inputs are not silently extended
revision: R6-v0.1@2026-12-07
```

**Method statement and applicable models.** Exact symbolic computation treats only expressly written finite algebraic expressions. A certificate must record its inputs, reference relations, domain, target identities, exact simplification results, and independent checking paths. General theorems remain proved in the treatise; the program detects algebraic errors, checks identities, recomputes finite instances, and confirms that invalid inputs actually raise `DomainRejection`.

**Algorithmic steps.** ① Make integers, fractions, and symbols exact, rejecting floating-point inputs masquerading as exact quantities; ② check nonzero triples, coordinate sums, and denominators before executing a construction; ③ for an identity \(E=0\), expand, simplify, and factor in turn, requiring an exact zero residue; ④ for concurrence or coordinate relations, separately evaluate a determinant or homogeneous cross product; ⑤ check finite instances by an independent Cartesian or geometric construction; ⑥ list zero denominators, zero triples, nonzero residues, and floating-point contamination as distinct expected rejections, and never count a failed run as a pass.

**Classical example: an exact certificate for isogonal involutivity.** In the principal domain \(xyz\ne0\), let

\[
T(x:y:z)=a^2yz:b^2zx:c^2xy.
\]

A second application gives

\[
T^2(x:y:z)=
a^2b^2c^2x^2yz:a^2b^2c^2xy^2z:a^2b^2c^2xyz^2.
\]

Extracting the common factor

\[
\lambda=a^2b^2c^2xyz\ne0,
\]

gives \(T^2(P)=\lambda P\), so \(T^2(P)=P\) as a projective point. The certificate checks not only the displayed simplified expressions but also all three homogeneous cross products, and verifies that an input with \(x=0\) is rejected in the principal domain. This supports the involutive relation already proved in `B3-THM-13`; it does not replace the angle-bisector reflection proof.

**Failure analysis.** If ordinary numerical division precedes exactification, a floating-point zero may already have entered the expression. If normalization precedes the coordinate-sum check, a direction at infinity causes division by zero. If only the absence of exceptions is checked, a nonzero residue may be accepted. If substitution produces a zero triple and cancellation continues anyway, a projective point is fabricated. An exact certificate is also not external independent review and supplies neither a decision algorithm for arbitrary semialgebraic sentences nor scoped L3.

**Exercise B3-EX-24.** A program first divides \(P=x:y:z\) by \(x+y+z\) and only then checks the coordinate sum; it also treats an already generated floating-point zero as exact. Identify both errors and give the correct order.

**Solution.** The first error performs a potentially zero-denominator normalization before the domain check, wrongly forcing a direction at infinity into an affine formula. The second promotes a rounded result to an exact object and destroys the certificate semantics. The correct order is: exactify and reject floating inputs, check the nonzero triple, then check the coordinate sum and every denominator; normalize only when legal, and finally require an exact zero residue while recording expected rejections. Any reversal of this order must stop rather than continue simplification.

### 11. B3-M-08: Numerical Experiments—Candidate Discovery, Tolerances and Exact Adjudication

```yaml
id: B3-M-08
kind: METHOD
status: ACTIVE
title_zh: 数值候选与精确结论的证据隔离
title_en: Evidence separation between numerical candidates and exact conclusions
aliases: [数值实验, 动态几何, 反例搜索, numerical experiment, dynamic geometry, counterexample search]
sector: T08
definition: 用公开样本和容差搜索猜想或反例候选，再以精确证书或一般证明独立裁决／search conjecture or counterexample candidates with disclosed samples and tolerances, then adjudicate independently by exact certificates or general proofs
domain: 有限样本、明确浮点过程和预定容差；数值输出只标为候选，不作精确真假值／finite samples, explicit floating-point procedures and predeclared tolerances; numerical outputs remain candidates rather than exact truth values
degeneracy: 舍入、抵消、病态行列式和稀疏采样可造成假阳性或假阴性，必须另作精确裁决／rounding, cancellation, ill-conditioned determinants and sparse sampling cause false signs; separate exact adjudication is mandatory
sources: [PROJECT B3-THM-07 Simson theorem, PROJECT B3-THM-12 pedal degeneracy, PROJECT B3-DM-46 independent exact pedal path]
evidence: [DEFINED_HERE, NUMERIC_EXPERIMENT B3-DM-60, SYMBOLIC_CERTIFICATE B3-DM-60, FINITE_COMPUTED local B3-DM-60]
dependencies: [B3-M-07, B3-THM-07, B3-THM-12]
dedup_key: disclosed floating samples with tolerance-only candidates and mandatory exact adjudication
verification: [B3-DM-60]
non_entailments: 不以小残差证明共线相切或恒等式；不以未扫到反例证明不存在；不把数值候选自动升级为有限精确计算／small residuals prove no incidence, tangency or identity; finding no sampled counterexample does not prove nonexistence; numerical candidates are not automatically exact finite computations
revision: R6-v0.1@2026-12-07
```

**Method statement and applicable models.** Numerical experiments discover patterns, search for counterexamples, and diagnose ill-conditioned inputs. An experiment record must give its finite samples, floating-point formulas, tolerance, and candidate decision rule. If a residual satisfies \(|\widehat\Delta|<\eta\), the conclusion is only “numerically near-zero candidate.” Unless a separate proved error bound forces the exact value to be zero, it cannot be written as \(\Delta=0\). The usual next step is to recover exact parameters or rational points and pass them to `B3-M-07` or a general proof.

**Classical experiment: pedal-degeneracy candidates on the circumcircle.** For \(A=(0,0)\), \(B=(4,0)\), and \(C=(0,3)\), the circumcenter is \(O=(2,3/2)\) and the circumradius is \(R=5/2\). Take the fixed samples

\[
t_j=\frac{j}{20}\quad(0\le j\le16),
\]

and add \(t_*=\operatorname{atan2}(3,4)\). Using floating-point arithmetic, evaluate

\[
\widehat P(t)=\left(2+\frac52\cos t,\frac32+\frac52\sin t\right)
\]

and the three pedal feet \(D,E,F\), recording twice the signed-area residual

\[
\widehat\Delta=\det(E-D,F-D).
\]

At \(t_*\), the floating candidate is \(\widehat P(t_*)\approx(4,3)\), and this round's experiment gives

\[
\widehat\Delta\approx4.441\times10^{-16}.
\]

This is only a candidate. A subsequent exact check shows that \(P=(4,3)\) satisfies \(OP^2=25/4=R^2\), and the Simson theorem `B3-THM-07` then gives exact collinearity of the three pedal feet; the independent Cartesian formula also gives a zero residue. The numerical scan and exact adjudication belong to separate evidence layers.

**Tolerance counterexample: near zero but not zero.** For the same triangle, take

\[
P_\varepsilon=(4+\varepsilon,3).
\]

Exact orthogonal projection gives

\[
D=\left(\frac{64+16\varepsilon}{25},\frac{27-12\varepsilon}{25}\right),
\qquad E=(0,3),\qquad F=(4+\varepsilon,0),
\]

and hence

\[
\Delta(P_\varepsilon)=-\frac{12}{25}\varepsilon(\varepsilon+4).
\]

When \(\varepsilon=10^{-12}\), this value is exactly nonzero, yet the floating residual remains below the predeclared tolerance \(10^{-9}\). Thus “below tolerance” proves neither collinearity nor membership on the circumcircle; it only indicates a need for sharper error analysis or exact computation.

**Failure analysis.** Floating-point rounding, cancellation, ill-conditioned determinants, and sparse samples can all produce false positives or false negatives. Treating coincident image pixels as tangency, or the absence of a counterexample on a finite grid as nonexistence, is an evidence-category error. Even when a numerical result is subsequently confirmed exactly, the two steps must remain in the record; it cannot be retroactively described as “proved by the floating experiment.”

**Exercise B3-EX-25.** An experiment gives \(|\widehat\Delta|=3\times10^{-13}<\eta=10^{-9}\). Can exact collinearity be asserted? What is required before upgrading the conclusion?

**Solution.** No. The result only identifies a numerically near-zero candidate under the current floating-point procedure and tolerance. The \(P_\varepsilon\) example in this card shows that an exactly nonzero residual can fall within the same tolerance. Upgrading to exact collinearity requires separately auditable exact inputs with a zero residue, an independent geometric theorem, or a rigorous error argument strong enough to force the exact value to vanish; merely displaying more digits or increasing picture resolution remains insufficient.

### 12. Method Routing, Verification Interfaces and the Stopping Line of This Round

The eight method cards are not interchangeable bags of tricks; they are entry points with different evidence responsibilities. Routing begins by identifying the object and desired conclusion, then selects the smallest sufficient method. A stop signal requires a change of method, an additional proof, or a narrowed domain.

| Method card | Preferred situation | Primary stop signal | Corresponding check |
|---|---|---|---|
| `B3-M-01` | directed ratios, circle power, radical axes and finite synthetic configurations | sign confusion, concentric circles, or visual appearance used as proof | `B3-DM-53` |
| `B3-M-02` | traces, incidence, conjugate coordinates and homogeneous identities | zero triples, zero coordinate sums, or partial cyclic substitution | `B3-DM-54` |
| `B3-M-03` | vector relations, dot products and squared moduli with a specified origin | untreated translation, zero vectors, or complex square used as squared modulus | `B3-DM-55` |
| `B3-M-04` | homothetic images, reflected conjugacies and off-center inversion | zero ratio, inversion center, conjugacy exceptions, or only forward substitution | `B3-DM-56` |
| `B3-M-05` | finite constructions, existence, uniqueness and locus coverage | failed nonparallel premise, nonunique intersection, or missing backward recovery | `B3-DM-57` |
| `B3-M-06` | frozen circumconics and parameter degeneracies | zero coefficients, split branches included in a parametric image, or arbitrary-curve expansion | `B3-DM-58` |
| `B3-M-07` | exact identities, finite recomputation and domain rejection | floating contamination, nonzero residues, or computation before domain checks | `B3-DM-59` |
| `B3-M-08` | conjecture discovery, counterexample search and conditioning diagnosis | small residuals treated as exact zero, or finite sampling treated as exhaustive | `B3-DM-60` |

The verification accounts are as follows. All eight program groups run from the beginning. `NUMERIC_EXPERIMENT` occurs only in the candidate-discovery stage of `B3-DM-60`; the final conclusion is separately supported by exact formulas and existing theorems.

| Check | Evidence type | Core of the independent check |
|---|---|---|
| `B3-DM-53` | `SYMBOLIC_CERTIFICATE`, `FINITE_COMPUTED local` | radical-axis projection identity, tangency example and two concentric rejections |
| `B3-DM-54` | `SYMBOLIC_CERTIFICATE`, `FINITE_COMPUTED local` | trace recovery, concurrence determinant, valid sideline points and zero-sum rejection |
| `B3-DM-55` | `SYMBOLIC_CERTIFICATE`, `FINITE_COMPUTED local` | the \(OH^2\) identity and the complex-pair product-modulus identity |
| `B3-DM-56` | `SYMBOLIC_CERTIFICATE`, `FINITE_COMPUTED local` | homothetic center formula, inversion involution, distance law and fixed circle |
| `B3-DM-57` | `SYMBOLIC_CERTIFICATE`, `FINITE_COMPUTED local` | generic/right/equilateral construction outputs and backward locus recovery |
| `B3-DM-58` | `SYMBOLIC_CERTIFICATE` | isogonal substitution, Steiner identity, isosceles splitting and zero-form rejection |
| `B3-DM-59` | `SYMBOLIC_CERTIFICATE`, `FINITE_COMPUTED local` | isogonal-involution cross products, exact inputs, nonzero residues and expected rejections |
| `B3-DM-60` | `NUMERIC_EXPERIMENT`, `SYMBOLIC_CERTIFICATE`, `FINITE_COMPUTED local` | floating candidates, exact Simson degeneracy and a near-zero nonzero counterexample |

This round adds only the *Method Catalog* and the R6 verification layer; it rewrites no R1—R5 historical conclusion. The only inter-method dependency edges are 07 to 02 and 08 to 07, and there is no cycle. No theorem, object, or problem card is added, T06/T07 is not expanded, and no closure rating is awarded. After actual extraction and re-acceptance, this round stops and does not automatically enter R7.
