# B3《核心定理 I：综合结构》v0.1

**轮次：R3｜状态：七张正式定理卡｜语言：中文在前，英文完整同步**

## 中文版

### 1. 范围、证据与停止线

本轮执行[《施工规划》](施工规划·Construction%20Plan.md)的 R3，建立 Ceva、Menelaus、圆幂、根轴、Euler 线、九点圆和 Simson 线共七张正式定理卡。所有卡片遵守[《语料冻结与卡片规范》](语料冻结与卡片规范·Corpus%20Freeze%20and%20Card%20Schemas.md)，并只调用[《公理与定义》](公理与定义·Axioms%20and%20Definitions.md)已经建立或明示为外部正典的接口。

七张卡均给出 `PROVED_HERE` 的一般证明；冻结来源用于核对待证命题、术语和坐标形式，不代替本项目证明。同步习题与解答属于卡片本体。R3 不展开 R4 的 Gergonne／Nagel／Lemoine／Feuerbach，不展开 R5 的共轭与 Brocard／Kiepert 定理，也不授予 L1／L2／L3／L4。

### 2. 来源核读与依赖图

以下来源均为 `B3-S01`：Paul Yiu，*Introduction to the Geometry of the Triangle*，Version 13.0411，April 2013。PDF 与 R1／R2 相同，SHA256 为 `3fd970c3a7cabb180fd187df466f7463164e7a1746aae28e646eaaaaa20215fa`。只有实际核读的下表段落记为 `PASSAGES`。

| 定理卡 | 来源段落 | 印刷页 | PDF 页序 | 核读用途 |
|---|---|---:|---:|---|
| `B3-THM-01` | §1.1.1、§1.1.4 | 1、3 | 9、11 | 直线分比与 Ceva 陈述 |
| `B3-THM-02` | §1.1.1、§1.1.4 | 1、3 | 9、11 | 有向分比与 Menelaus 陈述 |
| `B3-THM-03` | §1.1.5 | 4 | 12 | 圆幂、相交弦与切线平方 |
| `B3-THM-04` | §5.5 | 69 | 77 | 两圆方程相减与根轴接口 |
| `B3-THM-05` | §2.1.1–§2.1.3 | 15–16 | 23–24 | 位似、Euler 线与等边例外 |
| `B3-THM-06` | §2.2.1–§2.2.3 | 17–18 | 25–26 | 中途、垂足与九点圆陈述 |
| `B3-THM-07` | §5.3 | 65 | 73 | 垂足行列式与 Simson 判定 |

依赖关系如下，箭头表示“证明中直接调用”；没有未声明的回指或循环。

\[
B3\text{-}AX\text{-}01,B3\text{-}AX\text{-}03,B3\text{-}AX\text{-}05
\longrightarrow B3\text{-}THM\text{-}01,B3\text{-}THM\text{-}02,
\]

\[
B3\text{-}AX\text{-}01\longrightarrow B3\text{-}THM\text{-}03
\longrightarrow B3\text{-}THM\text{-}04,
\]

\[
B3\text{-}AX\text{-}01,B3\text{-}AX\text{-}08
\longrightarrow B3\text{-}THM\text{-}05
\longrightarrow B3\text{-}THM\text{-}06,
\]

\[
B3\text{-}AX\text{-}02,B3\text{-}AX\text{-}03,B3\text{-}AX\text{-}05,B3\text{-}AX\text{-}08
\longrightarrow B3\text{-}THM\text{-}07.
\]

### 3. 有向分比引理与统一迹坐标

**引理 3.1｜`PROVED_HERE`。** 设 \(X\) 是有向直线 \(BC\) 上的有限点，且 \(X\ne B,C\)。定义

\[
r=\frac{\overline{BX}}{\overline{XC}}.
\]

则 \(r\in\mathbb R\setminus\{0,-1\}\)，并且

\[
X=0:1:r
\]

是 \(X\) 的齐次重心坐标。循环地，若

\[
s=\frac{\overline{CY}}{\overline{YA}},\qquad
t=\frac{\overline{AZ}}{\overline{ZB}},
\]

则 \(Y=s:0:1\)、\(Z=1:t:0\)，且 \(s,t\) 同样不能取 \(0,-1\)。

**证明。** 写 \(X=B+\lambda(C-B)\)。因为 \(X\ne B,C\)，有 \(\lambda\ne0,1\)，并且

\[
r=\frac{\lambda}{1-\lambda},\qquad
X=(1-\lambda)B+\lambda C=\frac{B+rC}{1+r}.
\]

有限性等价于 \(1+r\ne0\)，非顶点性等价于 \(r\ne0\) 且分母非零。其余两式由循环置换得到。反过来，任意 \(r\notin\{0,-1\}\) 都给出唯一的有限非顶点迹点。\(\square\)

比值 \(-1\) 对应边线上的无穷远方向，不属于本引理的有限输入。顶点处分比为零或分母为零，不用极限或约分暗中补救。

### 4. B3-THM-01：Ceva 定理

```yaml
id: B3-THM-01
kind: THEOREM
status: ACTIVE
title_zh: Ceva 定理
title_en: Ceva's theorem
aliases: [塞瓦定理, Ceva]
sector: T01
definition: 三条顶点—迹线射影共点的有向分比判据／projective concurrence criterion for three vertex–trace lines
domain: 非退化三角形；三个有限非顶点迹点；r,s,t 非零且不等于 -1／nondegenerate triangle; finite nonvertex traces; r,s,t nonzero and not -1
degeneracy: 顶点与无穷远迹点拒绝；共点可为无穷远方向，对应三线平行／vertices and infinite traces rejected; concurrence at infinity gives parallel lines
sources: [B3-S01 §1.1.1 and §1.1.4, printed 1 and 3, PDF 9 and 11, PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-29]
dependencies: [B3-AX-01, B3-AX-03, B3-AX-05, Lemma 3.1]
dedup_key: directed-ratio concurrence product +1
verification: [B3-DM-29]
non_entailments: 不保证共点为有限点；不把逆命题用于非迹线／does not force a finite concurrence point; no converse for non-cevian lines
revision: R3-v0.1@2026-12-07
```

**精确陈述。** 在非退化三角形 \(ABC\) 中，令有限点 \(X,Y,Z\) 分别位于边线 \(BC,CA,AB\)，且都不是相应边线的顶点。采用引理 3.1 的有向分比，则三条直线 \(AX,BY,CZ\) 在射影平面共点，当且仅当

\[
\frac{\overline{BX}}{\overline{XC}}\cdot
\frac{\overline{CY}}{\overline{YA}}\cdot
\frac{\overline{AZ}}{\overline{ZB}}=1.
\]

**证明。** 由引理 3.1，取 \(X=0:1:r\)、\(Y=s:0:1\)、\(Z=1:t:0\)。三条直线的方程分别为

\[
z=ry,\qquad x=sz,\qquad y=tx.
\]

若它们有非零公共三元组，则前两个方程给出 \(x=sry\)，代入第三方程得到 \((rst-1)y=0\)。若 \(y=0\)，则 \(z=x=0\)，与齐次三元组非零矛盾，故 \(rst=1\)。反之，若 \(rst=1\)，三元组

\[
P=sr:1:r
\]

同时满足三方程，因而给出公共点。若其坐标和 \(sr+1+r=0\)，公共点是无穷远方向；否则是有限点。\(\square\)

**特殊与退化分案。** 中点给出 \(r=s=t=1\)，故三条中线共点。公共点为无穷远时，三条普通直线两两平行；它们不可能在非退化三角形中重合为同一直线。任一迹点为顶点或无穷远方向时，本卡原定义域拒绝。

**习题 B3-EX-01。** 用本卡证明三角形三条中线共点，并写出公共点的齐次重心坐标。

**解答。** 三个中点都使有向分比等于 \(1\)，故乘积为 \(1\)。证明中的公共点化为 \(P=1:1:1\)，其坐标和为 \(3\ne0\)，所以公共有限点是重心 \(G\)。

### 5. B3-THM-02：Menelaus 定理

```yaml
id: B3-THM-02
kind: THEOREM
status: ACTIVE
title_zh: Menelaus 定理
title_en: Menelaus' theorem
aliases: [梅涅劳斯定理, Menelaus]
sector: T01
definition: 三个边线迹点共线的有向分比判据／directed-ratio collinearity criterion for three sideline traces
domain: 非退化三角形；三个有限非顶点迹点；r,s,t 非零且不等于 -1／nondegenerate triangle; finite nonvertex traces; r,s,t nonzero and not -1
degeneracy: 顶点与无穷远迹点拒绝；允许一个或三个外分点／vertices and infinite traces rejected; one or three external divisions allowed
sources: [B3-S01 §1.1.1 and §1.1.4, printed 1 and 3, PDF 9 and 11, PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-30]
dependencies: [B3-AX-01, B3-AX-03, B3-AX-05, Lemma 3.1]
dedup_key: directed-ratio collinearity product -1
verification: [B3-DM-30]
non_entailments: 不把三个内分点误判为可能；不扩张到未定义的无穷远迹点／three internal divisions cannot satisfy it; no undefined infinite-trace extension
revision: R3-v0.1@2026-12-07
```

**精确陈述。** 在与 `B3-THM-01` 完全相同的有限非顶点定义域上，\(X,Y,Z\) 三点共线，当且仅当

\[
\frac{\overline{BX}}{\overline{XC}}\cdot
\frac{\overline{CY}}{\overline{YA}}\cdot
\frac{\overline{AZ}}{\overline{ZB}}=-1.
\]

**证明。** 仍写 \(X=0:1:r\)、\(Y=s:0:1\)、\(Z=1:t:0\)。由 R2 的统一共线行列式，

\[
\det\begin{pmatrix}
0&1&r\\
s&0&1\\
1&t&0
\end{pmatrix}=1+rst.
\]

行列式为零等价于 \(rst=-1\)，恰好是所求判据。证明没有使用点的内外位置，因此有向符号自动处理外分点。\(\square\)

**特殊与退化分案。** 三个内分点的有向分比都为正，乘积不可能为 \(-1\)；一个或三个外分点可以满足定理。若把某迹点移到无穷远，则相应比值 \(-1\) 不在本卡有限定义域内，需另立射影形式，不能直接代入。

**习题 B3-EX-02。** 取 \(r=1\)、\(s=2\)、\(t=-1/2\)。写出三个迹点并验证它们共线。

**解答。** 由引理 3.1，

\[
X=0:1:1,\qquad Y=2:0:1,\qquad Z=2:-1:0,
\]

其中最后一个三元组由 \(1:-1/2:0\) 非零缩放得到。三点均为有限非顶点迹点，且 \(rst=-1\)；行列式 \(1+rst=0\)，故三点共线。

### 6. B3-THM-03：圆幂与相交弦定理

```yaml
id: B3-THM-03
kind: THEOREM
status: ACTIVE
title_zh: 圆幂与相交弦定理
title_en: Circle power and intersecting chords
aliases: [圆幂定理, 割线定理, power of a point]
sector: T01
definition: 有向割线乘积等于圆幂／signed secant product equals circle power
domain: 半径为正的圆；过固定点的普通直线与圆相交，相切按重根处理／positive-radius circle; ordinary line through a fixed point meeting the circle, tangency as a double root
degeneracy: 相切、点在圆上或圆内分别处理；零半径拒绝／tangency, on-circle and interior cases separated; zero radius rejected
sources: [B3-S01 §1.1.5, printed 4, PDF 12, PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-31]
dependencies: [B3-AX-01]
dedup_key: quadratic-root product OP²-R²
verification: [B3-DM-31]
non_entailments: 不用无向长度覆盖圆内符号；不把圆外两切线静默合并／unsigned lengths do not encode the interior sign; two external tangents are not silently merged
revision: R3-v0.1@2026-12-07
```

**精确陈述。** 设圆 \(O(R)\) 的半径 \(R>0\)，点 \(P\) 的圆幂为

\[
\Pi_O(P)=|P-O|^2-R^2.
\]

若一条过 \(P\) 的有向直线与圆交于 \(U,V\)，相切时允许 \(U=V\)，则

\[
\overline{PU}\cdot\overline{PV}=\Pi_O(P).
\]

特别地，若 \(PT\) 为切线且 \(T\) 为切点，则 \(|PT|^2=\Pi_O(P)\)。

**证明。** 取直线的单位方向向量 \(\mathbf e\)，把交点写为 \(X=P+t\mathbf e\)。则 \(\overline{PX}=t\)，而圆方程化为

\[
t^2+2\mathbf e\cdot(P-O)t+\Pi_O(P)=0.
\]

两个交点对应根 \(t_1,t_2\)，由 Vieta 公式，\(t_1t_2=\Pi_O(P)\)，即得有向割线乘积。相切时判别式为零，二重根满足 \(t^2=\Pi_O(P)\)，而 \(|PT|^2=t^2\)。\(\square\)

**特殊与退化分案。** \(P\) 在圆外、圆上、圆内分别对应圆幂正、零、负；圆内有向交点位于相反方向，乘积为负。点在圆上时，过该点的割线乘积为零。零半径不属于圆接口。

**习题 B3-EX-03。** 设 \(O=(0,0)\)、\(R=2\)、\(P=(4,0)\)，以 \(x\) 轴正向为割线方向，求两交点的有向距离乘积及切线长。

**解答。** 圆幂为 \(16-4=12\)。水平割线交圆于 \((-2,0)\) 与 \((2,0)\)，相对 \(P\) 的有向距离分别为 \(-6\) 与 \(-2\)，乘积为 \(12\)。从 \(P\) 作切线的长度为 \(\sqrt{12}=2\sqrt3\)。

### 7. B3-THM-04：两圆根轴

```yaml
id: B3-THM-04
kind: THEOREM
status: ACTIVE
title_zh: 两圆根轴
title_en: Radical axis of two circles
aliases: [等幂轴, radical axis]
sector: T01
definition: 两圆等幂点轨迹及其垂直于连心线的性质／equal-power locus and its perpendicularity to the center line
domain: 两个正半径圆；形成直线定理时圆心不同／two positive-radius circles; distinct centers for the line theorem
degeneracy: 同心不等圆无等幂点；同一圆的等幂集为全平面／concentric unequal circles have none; identical circles have the whole plane
sources: [B3-S01 §5.5, printed 69, PDF 77, PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-32]
dependencies: [B3-AX-01, B3-THM-03]
dedup_key: difference of two circle-power quadratic forms
verification: [B3-DM-32]
non_entailments: 不把根轴等同于公共弦所在直线，除非交点条件成立／radical axis is identified with a common-chord line only when intersections exist
revision: R3-v0.1@2026-12-07
```

**精确陈述。** 设两个圆 \(O_1(R_1)\)、\(O_2(R_2)\) 的圆心不同。它们的等幂点集合

\[
\{X:\Pi_{O_1}(X)=\Pi_{O_2}(X)\}
\]

是一条垂直于 \(O_1O_2\) 的直线，称为两圆的根轴。若两圆相交，则公共点都在此直线上；相切时根轴是公共点处的公切线。

**证明。** 两圆幂之差为

\[
\Pi_{O_1}(X)-\Pi_{O_2}(X)
=2(O_2-O_1)\cdot X+|O_1|^2-|O_2|^2-R_1^2+R_2^2.
\]

这是关于 \(X\) 的一次方程，其法向量为 \(2(O_2-O_1)\ne0\)，故解集是一条垂直于连心线的直线。公共交点使两圆幂都为零，因而位于根轴上；相切时根轴与两圆在公共点有相同切方向。\(\square\)

**特殊与退化分案。** 若 \(O_1=O_2\) 且 \(R_1\ne R_2\)，圆幂差为非零常数，无等幂点；若圆心和半径都相同，则每个点都等幂，不存在唯一根轴直线。两圆没有实交点时，根轴仍是实直线，但不能称为公共弦。

**习题 B3-EX-04。** 求圆 \(O_1=(0,0)\)、\(R_1=2\) 与圆 \(O_2=(4,0)\)、\(R_2=1\) 的根轴。

**解答。** 两圆幂相减得到

\[
(x^2+y^2-4)-((x-4)^2+y^2-1)=8x-19.
\]

故根轴为 \(x=19/8\)，它垂直于水平的连心线 \(O_1O_2\)。

### 8. B3-THM-05：Euler 线

```yaml
id: B3-THM-05
kind: THEOREM
status: ACTIVE
title_zh: Euler 线
title_en: Euler line
aliases: [欧拉线, Euler]
sector: T02
definition: 外心、重心、垂心的共线关系及 1:2 分比／collinearity and 1:2 ratio of circumcenter, centroid and orthocenter
domain: 非退化三角形；唯一 Euler 线要求非等边／nondegenerate triangle; a unique Euler line requires non-equilateral
degeneracy: 等边时三心重合，Euler 线不唯一／in the equilateral case the three centers coincide and no unique line exists
sources: [B3-S01 §2.1.1–§2.1.3, printed 15–16, PDF 23–24, PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-33]
dependencies: [B3-AX-01, B3-AX-08]
dedup_key: vector relation H-O=3(G-O)
verification: [B3-DM-33]
non_entailments: 等边时不指定任意过共同中心的直线为 Euler 线／no arbitrary line through the common center is selected in the equilateral case
revision: R3-v0.1@2026-12-07
```

**精确陈述。** 在非退化三角形 \(ABC\) 中，外心 \(O\)、重心 \(G\)、垂心 \(H\) 满足

\[
\overrightarrow{OH}=3\overrightarrow{OG}.
\]

因此三点总在射影仿射意义下共线。若三角形非等边，则三点两两不同，其所在唯一直线称为 Euler 线，并且 \(OG:GH=1:2\)；等边时三点重合，不定义唯一 Euler 线，上述长度比也不适用。

**证明。** 取 \(O\) 为向量原点，令 \(A,B,C\) 的位置向量为 \(\mathbf a,\mathbf b,\mathbf c\)，则

\[
|\mathbf a|=|\mathbf b|=|\mathbf c|=R,\qquad
\mathbf g=\frac{\mathbf a+\mathbf b+\mathbf c}{3}.
\]

令 \(\mathbf h=\mathbf a+\mathbf b+\mathbf c\)。由

\[
(\mathbf h-\mathbf a)\cdot(\mathbf c-\mathbf b)
=(\mathbf b+\mathbf c)\cdot(\mathbf c-\mathbf b)
=R^2-R^2=0,
\]

可知过 \(A\) 与 \(\mathbf h\) 的直线垂直于 \(BC\)；循环同理，故 \(\mathbf h\) 就是垂心 \(H\) 的位置向量。于是 \(\mathbf h=3\mathbf g\)，恢复一般外心位置即得 \(\overrightarrow{OH}=3\overrightarrow{OG}\)，并有 \(\overrightarrow{GH}=2\overrightarrow{OG}\)。

若 \(O=G\)，从顶点向对边的中线同时是垂直平分线，立得三边相等，故三角形等边；反之等边时三心显然重合。由上述向量关系，任两心重合都推出 \(O=G\)，所以非等边时三心两两不同。\(\square\)

**特殊与退化分案。** 直角三角形中，垂心是直角顶点、外心是斜边中点，定理不变。等腰非等边三角形有唯一 Euler 线且位于对称轴上。等边时向量关系仍成立，但“过三点的唯一直线”失效。

**习题 B3-EX-05。** 对 \(A=(0,0)\)、\(B=(4,0)\)、\(C=(0,3)\)，求 \(O,G,H\)，并验证 Euler 分比。

**解答。** 直角在 \(A\)，故 \(H=A=(0,0)\)，外心为斜边中点 \(O=(2,3/2)\)，重心为 \(G=(4/3,1)\)。于是

\[
\overrightarrow{OG}=(-2/3,-1/2),\qquad
\overrightarrow{OH}=(-2,-3/2)=3\overrightarrow{OG},
\]

并且 \(OG=5/6\)、\(GH=5/3\)，比值为 \(1:2\)。

### 9. B3-THM-06：九点圆定理

```yaml
id: B3-THM-06
kind: THEOREM
status: ACTIVE
title_zh: 九点圆定理
title_en: Nine-point circle theorem
aliases: [九点心圆, Euler 圆, nine-point circle]
sector: T02
definition: 三组边中点、高足和顶垂中点共圆，圆心为 OH 中点，半径为 R/2／three triples on one circle centered at midpoint OH with radius R/2
domain: 非退化三角形；高足在边线上／nondegenerate triangle; altitude feet on sidelines
degeneracy: 直角和等边使标记点部分重合但圆仍存在；按构造重数计九点／right and equilateral cases duplicate marked points but preserve the circle; nine counted with multiplicity
sources: [B3-S01 §2.2.1–§2.2.3, printed 17–18, PDF 25–26, PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-34, FINITE_COMPUTED local B3-DM-35]
dependencies: [B3-AX-01, B3-AX-08, B3-THM-05]
dedup_key: homothetic circumcircle center (O+H)/2 radius R/2
verification: [B3-DM-34, B3-DM-35]
non_entailments: 不承诺任意特殊三角形恰有九个不同点；不把 Euler 线存在作为圆存在的前提／does not promise nine distinct points; circle existence does not require an Euler line
revision: R3-v0.1@2026-12-07
```

**精确陈述。** 在非退化三角形 \(ABC\) 中，下列三组点都在同一圆上：三边中点，三条高线的垂足，以及三个顶点与垂心 \(H\) 所连线段的中点。该圆圆心为

\[
N=\frac{O+H}{2},
\]

半径为 \(R/2\)，其中 \(O,R\) 分别为外心和外接圆半径。此圆称为九点圆。

**证明。** 沿用 `B3-THM-05` 的外心原点记号，令

\[
n=\frac h2,\qquad m_a=\frac{\mathbf b+\mathbf c}{2},\qquad
e_a=\frac{\mathbf a+\mathbf h}{2}.
\]

则 \(m_a\) 是 \(BC\) 中点，\(e_a\) 是 \(AH\) 中点，并且

\[
m_a-n=-\frac{\mathbf a}{2},\qquad
e_a-n=\frac{\mathbf a}{2}.
\]

故 \(m_a,e_a\) 都在圆 \(\Gamma_N\) 上，该圆圆心为 \(n\)、半径为 \(R/2\)，而且二者是一条直径的两个端点。循环得到另外两组中点。

再令 \(d_a\) 为从 \(A\) 向 \(BC\) 所作高线的垂足。点 \(e_a,d_a\) 在高线 \(AH\) 上，点 \(m_a,d_a\) 在 \(BC\) 上。若这些点不与端点重合，则 \(e_ad_a\perp m_ad_a\)，由 Thales 逆定理，\(d_a\) 在以 \(e_am_a\) 为直径的圆 \(\Gamma_N\) 上；若 \(d_a=e_a\) 或 \(d_a=m_a\)，它本来就是该圆端点。循环覆盖三个高足。最后，外心原点下 \(n=h/2\)，恢复一般位置即为 \(N=(O+H)/2\)。\(\square\)

**特殊与退化分案。** 钝角三角形的高足可以在线段外，但仍在边线上，证明不需修改。直角三角形有两个高足与直角顶点重合，等边三角形也有标记点重合；“九点”按三个构造的三重计数理解，不保证九个不同点。等边时 \(O=H=N\)，Euler 线不唯一，但九点圆仍有圆心 \(N\) 和正半径 \(R/2\)。

**习题 B3-EX-06。** 继续使用 \(A=(0,0)\)、\(B=(4,0)\)、\(C=(0,3)\)。求九点圆的圆心和半径，并验证三个边中点在圆上。

**解答。** 由 \(O=(2,3/2)\)、\(H=(0,0)\)、\(R=5/2\)，得到

\[
N=(1,3/4),\qquad R/2=5/4.
\]

三个边中点分别为 \((2,0)\)、\((0,3/2)\)、\((2,3/2)\)，它们到 \(N\) 的距离平方都为 \(25/16\)，故都在九点圆上。

### 10. B3-THM-07：Simson 定理

```yaml
id: B3-THM-07
kind: THEOREM
status: ACTIVE
title_zh: Simson 定理
title_en: Simson's theorem
aliases: [西姆松定理, Simson line]
sector: T02
definition: 有限点的三个边线垂足共线当且仅当该点在外接圆上／pedals of a finite point are collinear exactly on the circumcircle
domain: 非退化参照三角形；有限点 P；三个边线正交投影／nondegenerate reference; finite P; orthogonal projections onto sidelines
degeneracy: 顶点及垂足重合允许；三足不全同，Simson 线唯一／vertices and coincident pedals allowed; not all pedals coincide, so the line is unique
sources: [B3-S01 §5.3, printed 65, PDF 73, PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-36, FINITE_COMPUTED local B3-DM-36]
dependencies: [B3-AX-02, B3-AX-03, B3-AX-05, B3-AX-08]
dedup_key: pedal determinant S²(u+v+w)F(P)
verification: [B3-DM-36]
non_entailments: 不把无穷远方向纳入普通垂足构造；不把共线称为非退化垂足三角形／infinite directions excluded; collinearity is not a nondegenerate pedal triangle
revision: R3-v0.1@2026-12-07
```

**精确陈述。** 设 \(P\) 为有限点，\(D,E,F\) 分别为它到非退化三角形三边线 \(BC,CA,AB\) 的正交投影。则 \(D,E,F\) 共线，当且仅当 \(P\) 在三角形的外接圆上。此时通过三个垂足的直线称为 \(P\) 的 Simson 线；若垂足有重合，则取其唯一包含直线。

**证明。** 写 \(P=u:v:w\)，并采用 R2 的垂足坐标

\[
D=(0:S_Cu+a^2v:S_Bu+a^2w),
\]

\[
E=(S_Cv+b^2u:0:S_Av+b^2w),
\]

\[
F=(S_Bw+c^2u:S_Aw+c^2v:0).
\]

对三垂足矩阵直接展开，并利用 \(S_AS_B+S_BS_C+S_CS_A=S^2\)，得到一般恒等式

\[
\det(D,E,F)=S^2(u+v+w)F_\Gamma(P),
\]

其中

\[
F_\Gamma(P)=a^2vw+b^2wu+c^2uv
\]

正是外接圆的齐次方程左端。因为 \(P\) 为有限点，\(u+v+w\ne0\)；非退化性又给出 \(S^2>0\)。故行列式为零当且仅当 \(F_\Gamma(P)=0\)，即 \(P\) 在外接圆上。三条边线不共点，所以三个正交投影不可能全部相同；至少两个不同垂足决定唯一直线。\(\square\)

**特殊与退化分案。** 当 \(P=A\) 时，到 \(CA,AB\) 的垂足都为 \(A\)，第三个垂足在 \(BC\) 上，它们仍共线；\(P=B,C\) 同理。直角或等边参照三角形不改变判据。若 \(P\) 不在外接圆上，则行列式非零，三垂足构成非退化三角形；若 \(P\) 在外接圆上，则垂足共线是退化形态，不能再称为非退化垂足三角形。

**习题 B3-EX-07。** 在直角三角形 \(A=(0,0)\)、\(B=(4,0)\)、\(C=(0,3)\) 中，取外接圆上点 \(P=(4,3)\)。求三个垂足并确定其 Simson 线。

**解答。** 点 \(P\) 到 \(CA\) 与 \(AB\) 的垂足分别为 \(C=(0,3)\) 与 \(B=(4,0)\)。边线 \(BC\) 的方程为 \(3x+4y-12=0\)，正交投影公式给出

\[
D=P-\frac{12}{25}(3,4)=\left(\frac{64}{25},\frac{27}{25}\right).
\]

点 \(D\) 满足 \(BC\) 方程，故三个垂足都在直线 \(BC\) 上，Simson 线就是 \(BC\)。

### 11. 特殊三角形与退化总账

| 定理卡 | 一般／等腰 | 等边 | 直角 | 其他边界 |
|---|---|---|---|---|
| `B3-THM-01` | 判据不变 | 判据不变，可发生多心重合 | 判据不变 | 顶点与无穷远迹点拒绝；共点可在无穷远 |
| `B3-THM-02` | 有向符号自动处理 | 判据不变 | 判据不变 | 三个内分点不可能；有限外分点允许 |
| `B3-THM-03` | 与三角形形状无关 | 与三角形形状无关 | 与三角形形状无关 | 圆上、圆内、相切和零半径分案 |
| `B3-THM-04` | 与三角形形状无关 | 与三角形形状无关 | 与三角形形状无关 | 同心与同一圆不产生唯一根轴直线 |
| `B3-THM-05` | 非等边等腰有唯一 Euler 线 | 三心重合，不定义唯一 Euler 线 | 垂心与外心位置特化，关系不变 | 任两心重合都推出等边 |
| `B3-THM-06` | 圆与半径不变 | 圆仍存在，Euler 线不唯一 | 高足可重合，圆仍存在 | 九点按构造重数，不保证互异 |
| `B3-THM-07` | 判据不变 | 判据不变，垂足可重合 | 判据不变 | 只处理有限点；圆上为退化共线 |

本轮的“通过”要求定理证明与这些分案一致，不能只以一般位置的图形或数值测试代替。等边导致的对象重合不合并定义，直角导致的垂足合并不被删除，射影共点在无穷远时也不被误写成有限共点。

### 12. 验证接口与本轮停止线

七张卡分别由 `B3-DM-29—36` 提供精确代数证书或有限独立构造。程序验证只检查明示恒等式和实例；`PROVED_HERE` 来自第 3—10 节的一般证明。依赖图只含 `B3-THM-03→B3-THM-04` 与 `B3-THM-05→B3-THM-06` 两条卡间边，其余均回指 R2 接口，因此本轮没有定理依赖循环。

本轮没有使用只有题名、目录或摘要支撑的结果，没有新增语料，没有写 R4／R5 正文，没有创建对象卡、方法卡或问题卡。完成 R3 不授予任何闭合级别；是否进入 R4 须由用户另行授权。

## English Version

### 1. Scope, Evidence and Stopping Line

This round executes R3 of the [Construction Plan](施工规划·Construction%20Plan.md) and establishes seven formal theorem cards: Ceva, Menelaus, circle power, radical axis, the Euler line, the nine-point circle and the Simson line. Every card follows the [Corpus Freeze and Card Schemas](语料冻结与卡片规范·Corpus%20Freeze%20and%20Card%20Schemas.md) and invokes only interfaces already established or expressly marked as canonical in the [Axioms and Definitions](公理与定义·Axioms%20and%20Definitions.md).

All seven cards contain general `PROVED_HERE` proofs. Frozen sources verify statements, terminology and coordinate forms; they do not replace the project's proofs. Synchronized exercises and solutions are part of the cards. R3 does not expand the R4 treatment of Gergonne/Nagel/Lemoine/Feuerbach or the R5 treatment of conjugacies and Brocard/Kiepert theorems, and grants no L1/L2/L3/L4.

### 2. Source Reading and Dependency Graph

Every source below is `B3-S01`: Paul Yiu, *Introduction to the Geometry of the Triangle*, Version 13.0411, April 2013. The PDF is identical to that used in R1/R2, with SHA256 `3fd970c3a7cabb180fd187df466f7463164e7a1746aae28e646eaaaaa20215fa`. Only the passages actually read in this table are marked `PASSAGES`.

| Theorem card | Source passage | Printed page | PDF page | Reading purpose |
|---|---|---:|---:|---|
| `B3-THM-01` | §1.1.1, §1.1.4 | 1, 3 | 9, 11 | Division on a line and the statement of Ceva |
| `B3-THM-02` | §1.1.1, §1.1.4 | 1, 3 | 9, 11 | Directed division and the statement of Menelaus |
| `B3-THM-03` | §1.1.5 | 4 | 12 | Circle power, intersecting chords and tangent squares |
| `B3-THM-04` | §5.5 | 69 | 77 | Subtraction of circle equations and the radical-axis interface |
| `B3-THM-05` | §2.1.1–§2.1.3 | 15–16 | 23–24 | Homothety, Euler line and the equilateral exception |
| `B3-THM-06` | §2.2.1–§2.2.3 | 17–18 | 25–26 | Midway triangles, pedals and the nine-point circle statement |
| `B3-THM-07` | §5.3 | 65 | 73 | Pedal determinant and the Simson criterion |

Direct proof dependencies follow. Arrows denote direct invocation; there is no undeclared back-reference or cycle.

\[
B3\text{-}AX\text{-}01,B3\text{-}AX\text{-}03,B3\text{-}AX\text{-}05
\longrightarrow B3\text{-}THM\text{-}01,B3\text{-}THM\text{-}02,
\]

\[
B3\text{-}AX\text{-}01\longrightarrow B3\text{-}THM\text{-}03
\longrightarrow B3\text{-}THM\text{-}04,
\]

\[
B3\text{-}AX\text{-}01,B3\text{-}AX\text{-}08
\longrightarrow B3\text{-}THM\text{-}05
\longrightarrow B3\text{-}THM\text{-}06,
\]

\[
B3\text{-}AX\text{-}02,B3\text{-}AX\text{-}03,B3\text{-}AX\text{-}05,B3\text{-}AX\text{-}08
\longrightarrow B3\text{-}THM\text{-}07.
\]

### 3. Directed-Ratio Lemma and Unified Trace Coordinates

**Lemma 3.1 | `PROVED_HERE`.** Let \(X\) be a finite point on the oriented line \(BC\), with \(X\ne B,C\). Define

\[
r=\frac{\overline{BX}}{\overline{XC}}.
\]

Then \(r\in\mathbb R\setminus\{0,-1\}\), and homogeneous barycentrics of \(X\) are

\[
X=0:1:r
\]

Cyclically, if

\[
s=\frac{\overline{CY}}{\overline{YA}},\qquad
t=\frac{\overline{AZ}}{\overline{ZB}},
\]

then \(Y=s:0:1\) and \(Z=1:t:0\), with \(s,t\) likewise different from \(0,-1\).

**Proof.** Write \(X=B+\lambda(C-B)\). Since \(X\ne B,C\), we have \(\lambda\ne0,1\), and

\[
r=\frac{\lambda}{1-\lambda},\qquad
X=(1-\lambda)B+\lambda C=\frac{B+rC}{1+r}.
\]

Finiteness is equivalent to \(1+r\ne0\), while the nonvertex condition gives \(r\ne0\) and a nonzero denominator. The other two formulas follow cyclically. Conversely, every \(r\notin\{0,-1\}\) determines one finite nonvertex trace.\(\square\)

Ratio \(-1\) corresponds to a direction at infinity on the sideline and is outside the finite inputs of this lemma. At a vertex the ratio is zero or has zero denominator; neither limits nor cancellation are used to repair it implicitly.

### 4. B3-THM-01: Ceva's Theorem

```yaml
id: B3-THM-01
kind: THEOREM
status: ACTIVE
title_zh: Ceva 定理
title_en: Ceva's theorem
aliases: [塞瓦定理, Ceva]
sector: T01
definition: 三条顶点—迹线射影共点的有向分比判据／projective concurrence criterion for three vertex–trace lines
domain: 非退化三角形；三个有限非顶点迹点；r,s,t 非零且不等于 -1／nondegenerate triangle; finite nonvertex traces; r,s,t nonzero and not -1
degeneracy: 顶点与无穷远迹点拒绝；共点可为无穷远方向，对应三线平行／vertices and infinite traces rejected; concurrence at infinity gives parallel lines
sources: [B3-S01 §1.1.1 and §1.1.4, printed 1 and 3, PDF 9 and 11, PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-29]
dependencies: [B3-AX-01, B3-AX-03, B3-AX-05, Lemma 3.1]
dedup_key: directed-ratio concurrence product +1
verification: [B3-DM-29]
non_entailments: 不保证共点为有限点；不把逆命题用于非迹线／does not force a finite concurrence point; no converse for non-cevian lines
revision: R3-v0.1@2026-12-07
```

**Precise statement.** In a nondegenerate triangle \(ABC\), let finite points \(X,Y,Z\) lie on sidelines \(BC,CA,AB\), respectively, none equal to a vertex of the corresponding sideline. With the directed ratios of Lemma 3.1, lines \(AX,BY,CZ\) are projectively concurrent if and only if

\[
\frac{\overline{BX}}{\overline{XC}}\cdot
\frac{\overline{CY}}{\overline{YA}}\cdot
\frac{\overline{AZ}}{\overline{ZB}}=1.
\]

**Proof.** By Lemma 3.1, take \(X=0:1:r\), \(Y=s:0:1\), \(Z=1:t:0\). The three line equations are respectively

\[
z=ry,\qquad x=sz,\qquad y=tx.
\]

If they have a nonzero common triple, the first two give \(x=sry\), and substitution into the third gives \((rst-1)y=0\). If \(y=0\), then \(z=x=0\), contradicting a nonzero homogeneous triple; hence \(rst=1\). Conversely, if \(rst=1\), the triple

\[
P=sr:1:r
\]

satisfies all three equations and gives a common point. If its coordinate sum \(sr+1+r=0\), the common point is a direction at infinity; otherwise it is finite.\(\square\)

**Special and degenerate cases.** Midpoints give \(r=s=t=1\), so the three medians concur. A common point at infinity makes the three ordinary lines pairwise parallel; they cannot coincide in one line in a nondegenerate triangle. If a trace is a vertex or a direction at infinity, the original domain of this card rejects it.

**Exercise B3-EX-01.** Use this card to prove that the three medians of a triangle concur, and write homogeneous barycentrics of their common point.

**Solution.** Every median gives directed ratio \(1\), so the product is \(1\). The common point in the proof becomes \(P=1:1:1\), whose coordinate sum is \(3\ne0\); hence the finite common point is the centroid \(G\).

### 5. B3-THM-02: Menelaus' Theorem

```yaml
id: B3-THM-02
kind: THEOREM
status: ACTIVE
title_zh: Menelaus 定理
title_en: Menelaus' theorem
aliases: [梅涅劳斯定理, Menelaus]
sector: T01
definition: 三个边线迹点共线的有向分比判据／directed-ratio collinearity criterion for three sideline traces
domain: 非退化三角形；三个有限非顶点迹点；r,s,t 非零且不等于 -1／nondegenerate triangle; finite nonvertex traces; r,s,t nonzero and not -1
degeneracy: 顶点与无穷远迹点拒绝；允许一个或三个外分点／vertices and infinite traces rejected; one or three external divisions allowed
sources: [B3-S01 §1.1.1 and §1.1.4, printed 1 and 3, PDF 9 and 11, PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-30]
dependencies: [B3-AX-01, B3-AX-03, B3-AX-05, Lemma 3.1]
dedup_key: directed-ratio collinearity product -1
verification: [B3-DM-30]
non_entailments: 不把三个内分点误判为可能；不扩张到未定义的无穷远迹点／three internal divisions cannot satisfy it; no undefined infinite-trace extension
revision: R3-v0.1@2026-12-07
```

**Precise statement.** On exactly the same finite nonvertex domain as `B3-THM-01`, points \(X,Y,Z\) are collinear if and only if

\[
\frac{\overline{BX}}{\overline{XC}}\cdot
\frac{\overline{CY}}{\overline{YA}}\cdot
\frac{\overline{AZ}}{\overline{ZB}}=-1.
\]

**Proof.** Again write \(X=0:1:r\), \(Y=s:0:1\), \(Z=1:t:0\). By the unified R2 collinearity determinant,

\[
\det\begin{pmatrix}
0&1&r\\
s&0&1\\
1&t&0
\end{pmatrix}=1+rst.
\]

Vanishing is equivalent to \(rst=-1\), the required criterion. The proof does not use whether points are internal or external, so directed signs handle external division automatically.\(\square\)

**Special and degenerate cases.** Three internal divisions have positive directed ratios and cannot have product \(-1\); one or three external divisions can satisfy the theorem. Moving a trace to infinity gives ratio \(-1\), which is outside this card's finite domain and requires a separately stated projective form rather than direct substitution.

**Exercise B3-EX-02.** Take \(r=1\), \(s=2\), \(t=-1/2\). Write the three traces and verify their collinearity.

**Solution.** By Lemma 3.1,

\[
X=0:1:1,\qquad Y=2:0:1,\qquad Z=2:-1:0,
\]

where the last triple comes from \(1:-1/2:0\) by nonzero scaling. All three are finite nonvertex traces, and \(rst=-1\); the determinant \(1+rst=0\), so the points are collinear.

### 6. B3-THM-03: Circle Power and Intersecting Chords

```yaml
id: B3-THM-03
kind: THEOREM
status: ACTIVE
title_zh: 圆幂与相交弦定理
title_en: Circle power and intersecting chords
aliases: [圆幂定理, 割线定理, power of a point]
sector: T01
definition: 有向割线乘积等于圆幂／signed secant product equals circle power
domain: 半径为正的圆；过固定点的普通直线与圆相交，相切按重根处理／positive-radius circle; ordinary line through a fixed point meeting the circle, tangency as a double root
degeneracy: 相切、点在圆上或圆内分别处理；零半径拒绝／tangency, on-circle and interior cases separated; zero radius rejected
sources: [B3-S01 §1.1.5, printed 4, PDF 12, PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-31]
dependencies: [B3-AX-01]
dedup_key: quadratic-root product OP²-R²
verification: [B3-DM-31]
non_entailments: 不用无向长度覆盖圆内符号；不把圆外两切线静默合并／unsigned lengths do not encode the interior sign; two external tangents are not silently merged
revision: R3-v0.1@2026-12-07
```

**Precise statement.** Let a circle \(O(R)\) have radius \(R>0\), and define the power of \(P\) by

\[
\Pi_O(P)=|P-O|^2-R^2.
\]

If an oriented line through \(P\) meets the circle at \(U,V\), allowing \(U=V\) under tangency, then

\[
\overline{PU}\cdot\overline{PV}=\Pi_O(P).
\]

In particular, if \(PT\) is tangent at \(T\), then \(|PT|^2=\Pi_O(P)\).

**Proof.** Choose a unit direction vector \(\mathbf e\) on the line and write an intersection as \(X=P+t\mathbf e\). Then \(\overline{PX}=t\), and the circle equation becomes

\[
t^2+2\mathbf e\cdot(P-O)t+\Pi_O(P)=0.
\]

The two intersections correspond to roots \(t_1,t_2\), and Vieta gives \(t_1t_2=\Pi_O(P)\), the directed secant product. Under tangency the discriminant is zero, and the double root satisfies \(t^2=\Pi_O(P)\), while \(|PT|^2=t^2\).\(\square\)

**Special and degenerate cases.** A point outside, on or inside the circle has positive, zero or negative power, respectively; inside, directed intersections point in opposite directions and the product is negative. For a point \(P\) on the circle, every secant product through it is zero. Zero radius is outside the circle interface.

**Exercise B3-EX-03.** Let \(O=(0,0)\), \(R=2\), \(P=(4,0)\), with the positive \(x\)-direction orienting the secant. Find the directed-distance product and tangent length.

**Solution.** The power is \(16-4=12\). The horizontal secant meets the circle at \((-2,0)\) and \((2,0)\), whose directed distances from \(P\) are \(-6\) and \(-2\), with product \(12\). The tangent length from \(P\) is \(\sqrt{12}=2\sqrt3\).

### 7. B3-THM-04: Radical Axis of Two Circles

```yaml
id: B3-THM-04
kind: THEOREM
status: ACTIVE
title_zh: 两圆根轴
title_en: Radical axis of two circles
aliases: [等幂轴, radical axis]
sector: T01
definition: 两圆等幂点轨迹及其垂直于连心线的性质／equal-power locus and its perpendicularity to the center line
domain: 两个正半径圆；形成直线定理时圆心不同／two positive-radius circles; distinct centers for the line theorem
degeneracy: 同心不等圆无等幂点；同一圆的等幂集为全平面／concentric unequal circles have none; identical circles have the whole plane
sources: [B3-S01 §5.5, printed 69, PDF 77, PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-32]
dependencies: [B3-AX-01, B3-THM-03]
dedup_key: difference of two circle-power quadratic forms
verification: [B3-DM-32]
non_entailments: 不把根轴等同于公共弦所在直线，除非交点条件成立／radical axis is identified with a common-chord line only when intersections exist
revision: R3-v0.1@2026-12-07
```

**Precise statement.** Let circles \(O_1(R_1)\), \(O_2(R_2)\) have distinct centers. Their equal-power locus

\[
\{X:\Pi_{O_1}(X)=\Pi_{O_2}(X)\}
\]

is a line perpendicular to \(O_1O_2\), called the radical axis. If the circles intersect, every common point lies on this line; under tangency the radical axis is their common tangent at the common point.

**Proof.** The difference of the powers is

\[
\Pi_{O_1}(X)-\Pi_{O_2}(X)
=2(O_2-O_1)\cdot X+|O_1|^2-|O_2|^2-R_1^2+R_2^2.
\]

This is a linear equation in \(X\) with normal vector \(2(O_2-O_1)\ne0\), so its solution set is a line perpendicular to the center line. A common intersection gives zero power with respect to both circles and therefore lies on the radical axis; under tangency the radical axis and both circles share the tangent direction at the common point.\(\square\)

**Special and degenerate cases.** If \(O_1=O_2\) and \(R_1\ne R_2\), the power difference is a nonzero constant and no point has equal power; if centers and radii coincide, every point has equal power and no unique radical-axis line exists. Even without real intersections, the radical axis is a real line, but it cannot be called a common chord.

**Exercise B3-EX-04.** Find the radical axis of \(O_1=(0,0)\), \(R_1=2\) and \(O_2=(4,0)\), \(R_2=1\).

**Solution.** Subtracting the powers gives

\[
(x^2+y^2-4)-((x-4)^2+y^2-1)=8x-19.
\]

Hence the radical axis is \(x=19/8\), perpendicular to the horizontal center line \(O_1O_2\).

### 8. B3-THM-05: The Euler Line

```yaml
id: B3-THM-05
kind: THEOREM
status: ACTIVE
title_zh: Euler 线
title_en: Euler line
aliases: [欧拉线, Euler]
sector: T02
definition: 外心、重心、垂心的共线关系及 1:2 分比／collinearity and 1:2 ratio of circumcenter, centroid and orthocenter
domain: 非退化三角形；唯一 Euler 线要求非等边／nondegenerate triangle; a unique Euler line requires non-equilateral
degeneracy: 等边时三心重合，Euler 线不唯一／in the equilateral case the three centers coincide and no unique line exists
sources: [B3-S01 §2.1.1–§2.1.3, printed 15–16, PDF 23–24, PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-33]
dependencies: [B3-AX-01, B3-AX-08]
dedup_key: vector relation H-O=3(G-O)
verification: [B3-DM-33]
non_entailments: 等边时不指定任意过共同中心的直线为 Euler 线／no arbitrary line through the common center is selected in the equilateral case
revision: R3-v0.1@2026-12-07
```

**Precise statement.** In a nondegenerate triangle \(ABC\), the circumcenter \(O\), centroid \(G\) and orthocenter \(H\) satisfy

\[
\overrightarrow{OH}=3\overrightarrow{OG}.
\]

Consequently, the three points are always collinear in the projective-affine sense. If the triangle is not equilateral, the three centers are pairwise distinct, their unique common line is called the Euler line, and \(OG:GH=1:2\); in an equilateral triangle the three centers coincide, no unique Euler line is defined, and the length ratio above does not apply.

**Proof.** Take \(O\) as the vector origin and let the position vectors of \(A,B,C\) be \(\mathbf a,\mathbf b,\mathbf c\). Then

\[
|\mathbf a|=|\mathbf b|=|\mathbf c|=R,\qquad
\mathbf g=\frac{\mathbf a+\mathbf b+\mathbf c}{3}.
\]

Put \(\mathbf h=\mathbf a+\mathbf b+\mathbf c\). From

\[
(\mathbf h-\mathbf a)\cdot(\mathbf c-\mathbf b)
=(\mathbf b+\mathbf c)\cdot(\mathbf c-\mathbf b)
=R^2-R^2=0,
\]

the line through \(A\) and \(\mathbf h\) is perpendicular to \(BC\); cyclically, \(\mathbf h\) is therefore the position vector of the orthocenter \(H\). Thus \(\mathbf h=3\mathbf g\), and restoring a general circumcenter position gives \(\overrightarrow{OH}=3\overrightarrow{OG}\), together with \(\overrightarrow{GH}=2\overrightarrow{OG}\).

If \(O=G\), the median from each vertex is also the perpendicular bisector of the opposite side, so all three sides are equal and the triangle is equilateral; conversely, the three centers plainly coincide in an equilateral triangle. By the vector relations above, coincidence of any two centers implies \(O=G\), so in a non-equilateral triangle the three centers are pairwise distinct.\(\square\)

**Special and degenerate cases.** In a right triangle the orthocenter is the right-angle vertex and the circumcenter is the hypotenuse midpoint; the theorem is unchanged. A non-equilateral isosceles triangle has a unique Euler line lying on its symmetry axis. In the equilateral case the vector relation still holds, but “the unique line through the three points” fails.

**Exercise B3-EX-05.** For \(A=(0,0)\), \(B=(4,0)\), \(C=(0,3)\), find \(O,G,H\) and verify the Euler ratio.

**Solution.** The right angle is at \(A\), so \(H=A=(0,0)\), the circumcenter is the hypotenuse midpoint \(O=(2,3/2)\), and the centroid is \(G=(4/3,1)\). Hence

\[
\overrightarrow{OG}=(-2/3,-1/2),\qquad
\overrightarrow{OH}=(-2,-3/2)=3\overrightarrow{OG},
\]

and \(OG=5/6\), \(GH=5/3\), giving the ratio \(1:2\).

### 9. B3-THM-06: The Nine-Point Circle

```yaml
id: B3-THM-06
kind: THEOREM
status: ACTIVE
title_zh: 九点圆定理
title_en: Nine-point circle theorem
aliases: [九点心圆, Euler 圆, nine-point circle]
sector: T02
definition: 三组边中点、高足和顶垂中点共圆，圆心为 OH 中点，半径为 R/2／three triples on one circle centered at midpoint OH with radius R/2
domain: 非退化三角形；高足在边线上／nondegenerate triangle; altitude feet on sidelines
degeneracy: 直角和等边使标记点部分重合但圆仍存在；按构造重数计九点／right and equilateral cases duplicate marked points but preserve the circle; nine counted with multiplicity
sources: [B3-S01 §2.2.1–§2.2.3, printed 17–18, PDF 25–26, PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-34, FINITE_COMPUTED local B3-DM-35]
dependencies: [B3-AX-01, B3-AX-08, B3-THM-05]
dedup_key: homothetic circumcircle center (O+H)/2 radius R/2
verification: [B3-DM-34, B3-DM-35]
non_entailments: 不承诺任意特殊三角形恰有九个不同点；不把 Euler 线存在作为圆存在的前提／does not promise nine distinct points; circle existence does not require an Euler line
revision: R3-v0.1@2026-12-07
```

**Precise statement.** In a nondegenerate triangle \(ABC\), the following three triples all lie on one circle: the three side midpoints, the three altitude feet, and the three midpoints of the segments joining the vertices to the orthocenter \(H\). Its center is

\[
N=\frac{O+H}{2},
\]

and its radius is \(R/2\), where \(O,R\) are respectively the circumcenter and circumradius. This circle is called the nine-point circle.

**Proof.** Retain the circumcenter-origin notation of `B3-THM-05` and set

\[
n=\frac h2,\qquad m_a=\frac{\mathbf b+\mathbf c}{2},\qquad
e_a=\frac{\mathbf a+\mathbf h}{2}.
\]

Then \(m_a\) is the midpoint of \(BC\), \(e_a\) is the midpoint of \(AH\), and

\[
m_a-n=-\frac{\mathbf a}{2},\qquad
e_a-n=\frac{\mathbf a}{2}.
\]

Hence \(m_a,e_a\) both lie on the circle \(\Gamma_N\) with center \(n\) and radius \(R/2\), and they are opposite endpoints of a diameter. Cyclic repetition gives the other two pairs of midpoints.

Now let \(d_a\) be the foot of the altitude from \(A\) to \(BC\). Points \(e_a,d_a\) lie on the altitude \(AH\), while \(m_a,d_a\) lie on \(BC\). If the foot does not coincide with either endpoint, then \(e_ad_a\perp m_ad_a\), and the converse of Thales places \(d_a\) on the circle \(\Gamma_N\) with diameter \(e_am_a\); if \(d_a=e_a\) or \(d_a=m_a\), it is already an endpoint of that circle. Cyclic repetition covers the three altitude feet. Finally, in circumcenter-origin coordinates \(n=h/2\), which after restoring general position is \(N=(O+H)/2\).\(\square\)

**Special and degenerate cases.** An altitude foot of an obtuse triangle may lie outside a side segment but remains on its sideline, and the proof needs no modification. In a right triangle two altitude feet coincide with the right-angle vertex, and an equilateral triangle also has coincident labels; “nine points” is understood as the triple count of three constructions and does not promise nine distinct points. In the equilateral case \(O=H=N\), the Euler line is not unique, but the nine-point circle still has center \(N\) and positive radius \(R/2\).

**Exercise B3-EX-06.** Continue with \(A=(0,0)\), \(B=(4,0)\), \(C=(0,3)\). Find the center and radius of the nine-point circle, and verify that the three side midpoints lie on it.

**Solution.** From \(O=(2,3/2)\), \(H=(0,0)\), \(R=5/2\), we obtain

\[
N=(1,3/4),\qquad R/2=5/4.
\]

The three side midpoints are respectively \((2,0)\), \((0,3/2)\), \((2,3/2)\); their squared distances to \(N\) are all \(25/16\), so they all lie on the nine-point circle.

### 10. B3-THM-07: Simson's Theorem

```yaml
id: B3-THM-07
kind: THEOREM
status: ACTIVE
title_zh: Simson 定理
title_en: Simson's theorem
aliases: [西姆松定理, Simson line]
sector: T02
definition: 有限点的三个边线垂足共线当且仅当该点在外接圆上／pedals of a finite point are collinear exactly on the circumcircle
domain: 非退化参照三角形；有限点 P；三个边线正交投影／nondegenerate reference; finite P; orthogonal projections onto sidelines
degeneracy: 顶点及垂足重合允许；三足不全同，Simson 线唯一／vertices and coincident pedals allowed; not all pedals coincide, so the line is unique
sources: [B3-S01 §5.3, printed 65, PDF 73, PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-36, FINITE_COMPUTED local B3-DM-36]
dependencies: [B3-AX-02, B3-AX-03, B3-AX-05, B3-AX-08]
dedup_key: pedal determinant S²(u+v+w)F(P)
verification: [B3-DM-36]
non_entailments: 不把无穷远方向纳入普通垂足构造；不把共线称为非退化垂足三角形／infinite directions excluded; collinearity is not a nondegenerate pedal triangle
revision: R3-v0.1@2026-12-07
```

**Precise statement.** Let \(P\) be a finite point and let \(D,E,F\) be its orthogonal projections onto the sidelines \(BC,CA,AB\) of a nondegenerate triangle. Then \(D,E,F\) are collinear if and only if \(P\) lies on the circumcircle of the triangle. The line through the three pedals is then called the Simson line of \(P\); if pedals coincide, take the unique line containing them.

**Proof.** Write \(P=u:v:w\) and use the R2 pedal coordinates

\[
D=(0:S_Cu+a^2v:S_Bu+a^2w),
\]

\[
E=(S_Cv+b^2u:0:S_Av+b^2w),
\]

\[
F=(S_Bw+c^2u:S_Aw+c^2v:0).
\]

Direct expansion of the pedal matrix, using \(S_AS_B+S_BS_C+S_CS_A=S^2\), gives the general identity

\[
\det(D,E,F)=S^2(u+v+w)F_\Gamma(P),
\]

where

\[
F_\Gamma(P)=a^2vw+b^2wu+c^2uv
\]

is exactly the left-hand side of the homogeneous circumcircle equation. Because \(P\) is finite, \(u+v+w\ne0\); nondegeneracy also gives \(S^2>0\). Hence the determinant vanishes if and only if \(F_\Gamma(P)=0\), namely when \(P\) lies on the circumcircle. The three sidelines are not concurrent, so the three orthogonal projections cannot all coincide; at least two distinct pedals determine a unique line.\(\square\)

**Special and degenerate cases.** When \(P=A\), the pedals onto \(CA,AB\) both equal \(A\), and the third pedal lies on \(BC\); they remain collinear, and similarly for \(P=B,C\). Right or equilateral reference triangles do not change the criterion. If \(P\) is not on the circumcircle, the determinant is nonzero and the three pedals form a nondegenerate triangle; if \(P\) is on the circumcircle, pedal collinearity is the degenerate form and cannot be called a nondegenerate pedal triangle.

**Exercise B3-EX-07.** In the right triangle \(A=(0,0)\), \(B=(4,0)\), \(C=(0,3)\), take the circumcircle point \(P=(4,3)\). Find the three pedals and determine their Simson line.

**Solution.** The pedals from \(P\) onto \(CA\) and \(AB\) are respectively \(C=(0,3)\) and \(B=(4,0)\). The sideline \(BC\) has equation \(3x+4y-12=0\), and the orthogonal-projection formula gives

\[
D=P-\frac{12}{25}(3,4)=\left(\frac{64}{25},\frac{27}{25}\right).
\]

Point \(D\) satisfies the equation of \(BC\), so all three pedals lie on the line \(BC\), and the Simson line is \(BC\).

### 11. Special-Triangle and Degeneracy Ledger

| Theorem card | General / isosceles | Equilateral | Right | Other boundaries |
|---|---|---|---|---|
| `B3-THM-01` | Criterion unchanged | Criterion unchanged; multiple centers may coincide | Criterion unchanged | Vertices and infinite traces rejected; concurrence may be at infinity |
| `B3-THM-02` | Directed signs handled automatically | Criterion unchanged | Criterion unchanged | Three internal divisions impossible; finite external divisions allowed |
| `B3-THM-03` | Independent of triangle shape | Independent of triangle shape | Independent of triangle shape | On-circle, interior, tangent and zero-radius cases |
| `B3-THM-04` | Independent of triangle shape | Independent of triangle shape | Independent of triangle shape | Concentric or identical circles give no unique radical-axis line |
| `B3-THM-05` | Non-equilateral isosceles has a unique Euler line | Three centers coincide; no unique Euler line defined | Orthocenter and circumcenter specialize, relation unchanged | Coincidence of any two centers implies equilateral |
| `B3-THM-06` | Circle and radius formulas unchanged | Circle still exists; Euler line not unique | Altitude feet may coincide; circle still exists | Nine counted with construction multiplicity, not promised distinct |
| `B3-THM-07` | Criterion unchanged | Criterion unchanged; pedals may coincide | Criterion unchanged | Finite points only; on-circle gives degenerate collinearity |

“Passing” in this round requires consistency between the theorem proofs and these cases; a general-position diagram or numerical test alone is insufficient. Object coincidences caused by equilateral shape are not merged into one definition, pedal coincidences caused by a right angle are not deleted, and projective concurrence at infinity is not miswritten as finite concurrence.

### 12. Verification Interfaces and Round Stopping Line

The seven cards are supported respectively by `B3-DM-29—36` through exact algebraic certificates or finite independent constructions. Program verification checks only expressly stated identities and instances; `PROVED_HERE` comes from the general proofs in Sections 3–10. The dependency graph contains only the two inter-card edges `B3-THM-03→B3-THM-04` and `B3-THM-05→B3-THM-06`; all others point back to R2 interfaces, so this round has no theorem-dependency cycle.

This round uses no result supported only by title, contents or abstract, adds no source, writes no R4/R5 body, and creates no object, method or problem card. Completing R3 grants no closure level; entering R4 requires separate user authorization.
