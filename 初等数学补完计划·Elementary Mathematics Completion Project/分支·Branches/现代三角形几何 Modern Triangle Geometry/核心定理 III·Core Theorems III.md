# B3 核心定理 III：派生构造与共轭·Core Theorems III: Derived Constructions and Conjugacies

> 版本：v0.1；施工日期：2026-12-07。  
> 状态：**R5 正文；不授予 L1／L2／L3／L4。**  
> Version v0.1; constructed 7 December 2026. **R5 treatise; no L1/L2/L3/L4 rating is awarded.**

## 中文版

### 1. 范围、证据与停止线

本轮执行[《施工规划》](施工规划·Construction%20Plan.md)的 R5，建立《核心定理 III》，续编六张正式定理卡 `B3-THM-12—17`：冻结派生三角形、等角共轭、等截共轭、Brocard 点、Brocard 圆与 Brocard 轴、Kiepert 构造及其曲线接口。所有卡片遵守[《语料冻结与卡片规范》](语料冻结与卡片规范·Corpus%20Freeze%20and%20Card%20Schemas.md)，并调用[《公理与定义》](公理与定义·Axioms%20and%20Definitions.md)、[《核心定理 I》](核心定理%20I·Core%20Theorems%20I.md)和[《核心定理 II》](核心定理%20II·Core%20Theorems%20II.md)的既有接口。

六卡均给出项目内一般证明，标记为 `PROVED_HERE`。来源用于核对构造、术语、公式和页码，不替代证明。顶点、边线、无穷远对象、零三元组、Kiepert 参数端点、透视三角形退化和曲线退化均单独分案。反垂足在冻结来源中仍没有完成命名核证，故只沿用 R2 的“项目暂用反垂足构造”，不建立对象谱系。

本轮不创建 R7 对象卡，不创建方法卡或问题卡，不展开 R6 方法目录，不启动 ETC 全库抓取，不引入任意三次曲线或一般代数几何。Kiepert 二次曲线只作为本证明所需的一个有限接口。完成验收后停止，R6 须另行授权。

### 2. 来源核读与依赖图

以下来源均为 `B3-S01`：Paul Yiu，*Introduction to the Geometry of the Triangle*，Version 13.0411，April 2013。本轮重新取得的 PDF 与 R1—R4 相同，SHA256 为 `3fd970c3a7cabb180fd187df466f7463164e7a1746aae28e646eaaaaa20215fa`。只有实际逐页核读的下列段落标记为 `PASSAGES`。

| 卡片 | 来源段落 | 印刷页 | PDF 页序 | 本轮用途 |
|---|---|---:|---:|---|
| `B3-THM-12` | §2.1.1–§2.2.2、§3.2、§4.4、§4.5.1、§4.6.1、§5.2 练习 5 | 15–17、29、50、54–55、58、64 | 23–25、37、58、62–63、66、72 | 位似、塞瓦、垂足、切线、旁心与外接塞瓦构造 |
| `B3-THM-13` | §5.1–§5.2 | 61–64 | 69–72 | 等角反射、坐标、外接圆与无穷远线 |
| `B3-THM-14` | §3.3、§11.3.1 | 31、133 | 39、141 | 等截共轭、Steiner 外接椭圆接口 |
| `B3-THM-15` | §6.4 | 83–84 | 91–92 | 两个 Brocard 点、圆构造与 Brocard 角 |
| `B3-THM-16` | §6.4 练习 2、§11.3.4 的定义句 | 84、134 | 92、142 | Brocard 圆方程与 Brocard 轴名称 |
| `B3-THM-17` | §3.5.2–§3.5.3、§10.4.1、§11.3.3 | 35–37、122–123、133 | 43–45、130–131、141 | 透视引理、Kiepert 坐标、轨迹与双曲线接口 |

依赖方向为

\[
12\longleftarrow\text{R2/R3/R4},\qquad
13\longleftarrow\text{R2/R3},\qquad
14\longleftarrow\text{R2/R4},
\]

\[
15\longleftarrow13,\qquad
16\longleftarrow15,\qquad
17\longleftarrow13+16+\text{R2/R3}.
\]

箭头只表示“左卡依赖右端既有结果”，六卡之间没有回指边。`B3-THM-12` 不调用后五卡；`B3-THM-13` 不用 Brocard 或 Kiepert 结果；`B3-THM-14` 只用 R4 的 Gergonne／Nagel 坐标作例子；`B3-THM-17` 不反向定义 Brocard 轴。

### 3. 坐标、度量与透视前置引理

**引理 3.1｜迹形透视。** 若三个射影点可写为

\[
X=*:y:z,\qquad Y=x:*:z,\qquad Z=x:y:*,
\]

并且三条连线均有定义，则 \(AX,BY,CZ\) 共点于 \(P=x:y:z\)。这里星号表示任意使相应点合法的坐标。

**证明。** \(AX\) 在 \(BC\) 上的迹为 \(0:y:z\)，其余两个迹循环为 \(x:0:z\) 和 \(x:y:0\)；它们正是 \(P\) 的三个迹。因此三线分别是 \(AP,BP,CP\)。若 \(P\) 坐标和为零，该证明仍是射影共点，不把 \(P\) 强制仿射规范化。\(\square\)

**引理 3.2｜外接圆二次型与有限度量。** 对 \(P=u:v:w\)，记

\[
q_P=u+v+w,\qquad \Gamma(P)=a^2vw+b^2wu+c^2uv.
\]

外接圆方程为 \(\Gamma=0\)。若 \(q_P\ne0\)，且 \(X\) 是 \(P\) 仿射规范化后的 Cartesian 点，则

\[
\frac{\Gamma(P)}{q_P^2}=R^2-OX^2.
\]

此外，利用 \(a^2=S_B+S_C\)、\(b^2=S_C+S_A\)、\(c^2=S_A+S_B\)，有

\[
\Gamma(P)=S_Au(v+w)+S_Bv(w+u)+S_Cw(u+v).
\]

**证明。** 第一式就是 R2 已建立的外接圆方程。第二式由

\[
X=\frac{uA+vB+wC}{q_P}
\]

和 \(|A-O|=|B-O|=|C-O|=R\) 直接展开；在 \(A,B,C\) 上两端均为零，差是关于三顶点的同一二次型。第三式只需分配边长和式。\(\square\)

**引理 3.3｜本文件复用的中心代表元。** 采用 R4 已核验的代表元

\[
O=a^2S_A:b^2S_B:c^2S_C,\qquad
K=a^2:b^2:c^2,\qquad
H=S_BS_C:S_CS_A:S_AS_B,
\]

并有 \(\sum O=2S^2\)、\(\sum K=a^2+b^2+c^2\)、\(\sum H=S^2\)。这些代表元在直角三角形中也保持合法，不使用正切或余切分母。

### 4. B3-THM-12：冻结派生三角形与项目暂用反垂足构造

```yaml
id: B3-THM-12
kind: THEOREM
status: ACTIVE
title_zh: 冻结派生三角形的透视与退化定理
title_en: Perspectivity and degeneracy theorem for frozen derived triangles
aliases: [派生三角形, 反垂足构造, derived triangles, provisional antipedal construction]
sector: T04
definition: 位似、塞瓦、外接塞瓦、垂足、旁心、切线及项目暂用反垂足构造的坐标和透视／coordinates and perspectivity for homothetic, cevian, circumcevian, pedal, excentral, tangential and provisional antipedal constructions
domain: 非退化参照三角形；各构造分别满足 R2 定义域；垂足使用有限 P，反垂足另要求 P 不为顶点／nondegenerate reference; separate R2 domains; finite P for pedal statements and finite nonvertex P for antipedal statements
degeneracy: 逐点可构造不等于有限非退化；垂足与反垂足由外接圆二次型控制；切线直角顶点为无穷远／pointwise construction is not finite nondegeneracy; pedal and antipedal are governed by the circumcircle quadratic; a right-angle tangential vertex is infinite
sources: [B3-S01 §2.1.1–§2.2.2 and §3.2 and §4.4 and §4.5.1 and §4.6.1 and §5.2 exercise 5 printed 15–17 and 29 and 50 and 54–55 and 58 and 64 PDF 23–25 and 37 and 58 and 62–63 and 66 and 72 PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-45, FINITE_COMPUTED local B3-DM-46]
dependencies: [B3-AX-01, B3-AX-02, B3-AX-03, B3-AX-04, B3-AX-05, B3-AX-08, B3-AX-10, B3-THM-07, B3-THM-10, Lemma 3.1, Lemma 3.2]
dedup_key: frozen-derived-triangle constructions with separate perspectivity and degeneracy keys
verification: [B3-DM-45, B3-DM-46]
non_entailments: 不把所有派生三角形统称为透视；反垂足名称仍为项目暂用；不建立 R7 对象卡／not every derived triangle is perspective; antipedal naming remains provisional; no R7 object card
revision: R5-v0.1@2026-12-07
```

**精确陈述。** 下列各结论中的“非退化”均指三个顶点非零、两两不同且不共线；有限仿射版本还要求每个坐标和非零。

1. 对有限 \(P=u:v:w\)，令 \(q_P=u+v+w\)。其中途三角形是 \(h(P,1/2)(ABC)\)，可写为

   \[
   (q_P+u:v:w),\qquad(u:q_P+v:w),\qquad(u:v:q_P+w),
   \]

   其行列式为 \(2q_P^3\)，故总非退化。中点三角形和反补三角形分别是 \(h(G,-1/2)\) 与 \(h(G,-2)\) 的像，并与原三角形透视于 \(G\)。
2. 塞瓦三角形与完整的非退化外接塞瓦三角形分别在 \(P\) 处与原三角形透视；顶点输入、第二交点分母和退化条件沿用 R2，不作延拓。
3. 旁心三角形在 \(I\) 处与原三角形透视；切线三角形在 \(K\) 处与原三角形透视。切线三角形的顶点为

   \[
   A'=-a^2:b^2:c^2,\qquad B'=a^2:-b^2:c^2,\qquad C'=a^2:b^2:-c^2.
   \]
4. 对有限 \(P\)，其垂足三角形非退化当且仅当 \(\Gamma(P)\ne0\)。特别地，\(P=O\) 给出中点三角形，\(P=H\) 给出垂三角形；后者非退化当且仅当参照三角形无直角。
5. 对有限非顶点 \(P\)，项目暂用反垂足构造的三线见下式。其射影非退化条件同样是 \(\Gamma(P)\ne0\)；有限版本另需三个交点均有限。\(P=O\) 时它与切线三角形一致，但一般不把反垂足三角形称为与原三角形透视。

**证明：位似与经典透视。** 位似公式为 \(X'=(1-r)P+rX\)。代入绝对重心坐标得到第 1 项的三顶点，并直接计算

\[
\det\begin{pmatrix}
q_P+u&v&w\\
u&q_P+v&w\\
u&v&q_P+w
\end{pmatrix}=2q_P^3.
\]

位似比非零保证非退化；对应顶点连线经过位似中心。塞瓦与外接塞瓦的连线按定义就是 \(AP,BP,CP\)，所以在各自的完整定义域内透视于 \(P\)。旁心情形中 \(A,I,I_a\) 共线，循环同理。切线情形中 \(AA'\) 的迹为 \(0:b^2:c^2\)，恰是 \(K\) 的 \(A\) 迹，故 \(A,A',K\) 共线，循环同理。

**证明：垂足。** R2 的三个垂足坐标给出统一行列式

\[
\det\operatorname{Ped}(P)=q_P\,S^2\,\Gamma(P),
\]

其中使用了 \(S^2=S_AS_B+S_BS_C+S_CS_A\) 及引理 3.2 的边长和式。有限 \(P\) 有 \(q_P\ne0\)，而 \(S^2>0\)，故行列式非零恰好等价于 \(P\) 不在外接圆上。外接圆上的共线情形与 R3 的 Simson 定理一致。代入 \(O,H\) 分别得到 \(0:1:1\) 型中点和 \(0:S_C:S_B\) 型垂足；垂三角形行列式为 \(2S_AS_BS_C\)，直角时恰有两垂足重合于直角顶点。

**证明：项目暂用反垂足构造。** 分别过 \(A,B,C\) 作垂直于 \(PA,PB,PC\) 的直线。用 R2 的垂直方向判据，三线的齐次系数可取为

\[
\begin{aligned}
\ell_a={}&(0,\ S_A(v+w)+S_Bv,\ S_A(v+w)+S_Cw),\\
\ell_b={}&(S_Au+S_B(u+w),\ 0,\ S_B(u+w)+S_Cw),\\
\ell_c={}&(S_Au+S_C(u+v),\ S_Bv+S_C(u+v),\ 0).
\end{aligned}
\]

例如第一式由方向 \((-(v+w),v,w)\) 作垂直变换，再与 \(A\) 作叉积得到，因此不要求相应迹为有限点。三顶点由

\[
A^{a}=\ell_b\times\ell_c,\qquad
B^{a}=\ell_c\times\ell_a,\qquad
C^{a}=\ell_a\times\ell_b
\]

给出。直接展开并利用引理 3.2，得到

\[
\det(\ell_a,\ell_b,\ell_c)=q_P\,S^2\,\Gamma(P),
\]

以及

\[
\det(A^a,B^a,C^a)=q_P^2S^4\Gamma(P)^2.
\]

所以有限非顶点 \(P\) 的三线不共点、射影反垂足三角形非退化，当且仅当 \(P\) 不在外接圆上。若 \(\Gamma(P)=0\)，三线具有公共射影点，构造停止；若某顶点坐标和为零，只能保留射影三角形，不能称为有限三角形。代入 \(P=O\) 后，\(\ell_a,\ell_b,\ell_c\) 分别化为外接圆在 \(A,B,C\) 处的切线，三顶点化为 \(A',B',C'\)。\(\square\)

**特殊与退化分案。** 等腰只增加镜像对称，不取消上述判据。等边时多个派生三角形可以条件重合，但构造定义不合并。直角时切线三角形恰有一个顶点在无穷远，射影透视于 \(K\) 仍成立；有限切线三角形拒绝。外接圆上的有限 \(P\) 使垂足共线，也使非顶点反垂足三线共点；边线上的其他点仍由同一行列式判定，不能仅因坐标为零就宣布退化。顶点和无穷远 \(P\) 不直接输入普通反垂足构造。任何下一层要求有限非退化三角形时，均按 `B3-AX-10` 先停止检查，不约分补救。

**习题 B3-EX-12。** 设 \(A=(0,0)\)、\(B=(4,0)\)、\(C=(0,3)\)，取 \(P=O\)。判定切线三角形是否射影非退化、是否有限，并写出无穷远顶点。

**解答。** 此处 \(A\) 为直角，\(S_A=0\)，而 \(O\notin\Gamma^{-1}(0)\)，故项目暂用反垂足构造与切线三角形均射影非退化。三顶点坐标和为 \(2S_A,2S_B,2S_C\)，所以只有

\[
A'=-a^2:b^2:c^2=-25:9:16
\]

的坐标和为零。于是 \(A'\) 是无穷远方向，不能作仿射规范化；\(B',C'\) 仍为有限点。

### 5. B3-THM-13：等角共轭

```yaml
id: B3-THM-13
kind: THEOREM
status: ACTIVE
title_zh: 等角共轭的反射、对合与外接圆定理
title_en: Reflection, involution and circumcircle theorem for isogonal conjugacy
aliases: [等角共轭, isogonal conjugate]
sector: T05
definition: 三条塞瓦线关于相应内角平分线的反射共点及坐标／concurrence and coordinates of cevians reflected in internal angle bisectors
domain: 主对合域 xyz 非零；恰有一个坐标为零时另列射影扩展；顶点零三元组拒绝／principal involution domain xyz nonzero; one-zero-coordinate projective extension separate; zero triple at vertices rejected
degeneracy: 外接圆与无穷远线互换；边线扩展不对合；无穷远迹不作普通长度分比／circumcircle and line at infinity interchange; sideline extension is not an involution; infinite traces are not ordinary length ratios
sources: [B3-S01 §5.1–§5.2 printed 61–64 PDF 69–72 PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-47, FINITE_COMPUTED local B3-DM-47]
dependencies: [B3-AX-01, B3-AX-02, B3-AX-03, B3-AX-04, B3-AX-05, B3-AX-08, Lemma 3.2]
dedup_key: internal-bisector reflection of three cevian lines with quadratic barycentric product
verification: [B3-DM-47]
non_entailments: 不把边线扩展当作主对合；不把外接圆上的点规范化为有限共轭点／sideline extension is not the principal involution; no finite normalization on circumcircle exceptions
revision: R5-v0.1@2026-12-07
```

**精确陈述。** 设 \(P=x:y:z\) 且 \(xyz\ne0\)。分别把 \(AP,BP,CP\) 关于 \(A,B,C\) 的内角平分线反射，则三条反射线共点于

\[
P^*=\frac{a^2}{x}:\frac{b^2}{y}:\frac{c^2}{z}
     =a^2yz:b^2zx:c^2xy.
\]

映射 \(P\mapsto P^*\) 在该定义域上是对合，并且

\[
\sum P^*=\Gamma(P).
\]

因此 \(P^*\) 为无穷远方向当且仅当 \(P\) 在外接圆上；反向应用对合可知，无穷远方向经等角共轭落在外接圆上。恰有一个坐标为零时，乘积式给出射影扩展 \(0:y:z\mapsto A\) 及其循环形式，但顶点的原式成为零三元组，必须拒绝，且扩展后的映射不再是对合。

**证明。** 先处理 \(A\) 处的反射。取 \(AB,AC\) 方向的单位向量 \(e_b,e_c\)，则 \(B=ce_b\)、\(C=be_c\)（以 \(A\) 为原点）。直线 \(AP\) 的方向可写为

\[
yB+zC=yc\,e_b+zb\,e_c.
\]

关于内角平分线的反射交换 \(e_b,e_c\)，故反射方向为 \(zb\,e_b+yc\,e_c\)。另一方面，点 \(X'=0:b^2z:c^2y\) 给出的方向为

\[
b^2zB+c^2yC=bc(zb\,e_b+yc\,e_c),
\]

与它相同。此推导只用方向向量，即使原迹或反射迹的坐标和为零也成立，不取极限。故 \(A\) 处反射线就是 \(AX'\)，其方程可写为

\[
c^2y\,Y-b^2z\,Z=0.
\]

循环得到另外两条反射线。将 \(P^*=a^2yz:b^2zx:c^2xy\) 代入，三线方程均恒等成立，所以它们共点于 \(P^*\)。由于 \(xyz\ne0\)，该三元组非零。

再计算第二次共轭：

\[
(P^*)^*
=a^2(b^2zx)(c^2xy):b^2(c^2xy)(a^2yz):c^2(a^2yz)(b^2zx)
=x:y:z,
\]

最后的等号按齐次坐标约去共同因子 \(a^2b^2c^2xyz\)。坐标和公式由定义直接给出，并与外接圆方程 \(\Gamma=0\) 对照即得无穷远判据。恰有一个坐标为零时，乘积式分别给出一个顶点；若两个坐标为零，三个乘积项全为零，故顶点输入被拒绝，不能通过约因子恢复。\(\square\)

**特殊与退化分案。** 等腰和等边不削弱方向证明；等边时 \(G,K,O,H\) 的条件重合不抹掉一般共轭关系。直角也不需要正切公式。主定义域中的 \(P\) 可以在无穷远线上，此时 \(P^*\) 按对合落在外接圆上；不能把该点强行称为有限点。边线扩展只用于明确的射影计算，不回写来源中“不在边线上”的主定义。

**习题 B3-EX-13。** 在 \(a=5,b=3,c=4\) 的直角三角形中，取 \(P=1:2:3\)。求 \(P^*\)，判定它是否有限，并说明 \(Q=0:2:3\) 的扩展像为何不构成反例。

**解答。** 乘积式给出

\[
P^*=25\cdot2\cdot3:9\cdot3\cdot1:16\cdot1\cdot2=150:27:32.
\]

其坐标和为 \(209=\Gamma(P)\)，故为有限点。对 \(Q\) 的射影扩展给出 \(A=1:0:0\)，但再次代回顶点会产生零三元组；这正是扩展域不属于主对合域的原因，而不是对合定理的反例。

### 6. B3-THM-14：等截共轭

```yaml
id: B3-THM-14
kind: THEOREM
status: ACTIVE
title_zh: 等截共轭的中点反射、对合与 Steiner 接口
title_en: Midpoint reflection, involution and Steiner interface for isotomic conjugacy
aliases: [等截共轭, isotomic conjugate]
sector: T05
definition: 三个边线迹关于相应边中点的反射共点及坐标／concurrence and coordinates of sideline traces reflected in side midpoints
domain: 主对合域 xyz 非零；边线射影扩展另列；无穷远迹按射影中点反射处理／principal involution domain xyz nonzero; sideline projective extension separate; infinite traces use projective midpoint reflection
degeneracy: 输出坐标和为 xy+yz+zx；无穷远线与 Steiner 外接椭圆互换；顶点零三元组拒绝／output sum is xy+yz+zx; line at infinity and Steiner circumellipse interchange; vertex zero triples rejected
sources: [B3-S01 §3.3 and §11.3.1 printed 31 and 133 PDF 39 and 141 PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-48, FINITE_COMPUTED local B3-DM-48]
dependencies: [B3-AX-01, B3-AX-03, B3-AX-04, B3-AX-05, B3-AX-08, B3-THM-08, B3-THM-09, Lemma 3.1]
dedup_key: midpoint-reflected cevian traces with reciprocal barycentric product
verification: [B3-DM-48]
non_entailments: 不把 Steiner 接口扩张为任意圆锥曲线分类；不把边线扩展当作主对合／no arbitrary conic classification from the Steiner interface; sideline extension is not the principal involution
revision: R5-v0.1@2026-12-07
```

**精确陈述。** 设 \(P=x:y:z\) 且 \(xyz\ne0\)。把三个塞瓦迹分别关于对应边的中点反射，则三个反射迹是

\[
P^\bullet=\frac1x:\frac1y:\frac1z=yz:zx:xy
\]

的迹，故三条对应连线共点于 \(P^\bullet\)。该映射在主定义域上是对合，且

\[
\sum P^\bullet=xy+yz+zx.
\]

所以 \(P^\bullet\) 为无穷远方向当且仅当 \(P\) 在 Steiner 外接椭圆

\[
\mathcal E_S:xy+yz+zx=0
\]

上。反向应用对合可知，无穷远线经等截共轭映入 \(\mathcal E_S\)。恰有一个坐标为零时的乘积扩展与等角情形相同，顶点仍为零三元组并被拒绝。

**证明。** 在边线 \(BC\) 上，点 \(0:y:z\) 关于中点 \(0:1:1\) 的射影反射为 \(0:z:y\)。若该点为有限点，先把坐标归一化，中点反射立即给出此式；若 \(y+z=0\)，该点是无穷远方向，直线上的中点反射射影延拓固定无穷远点，而交换后仍有 \(z+y=0\)，故同一公式成立，不使用“有限长度无限大”的说法。三个反射迹可直接由 \(P^\bullet=yz:zx:xy\) 读取为

\[
0:zx:xy=0:z:y,\qquad
yz:0:xy=z:0:x,\qquad
yz:zx:0=y:x:0.
\]

由引理 3.1，它们对应的三线共点于 \(P^\bullet\)。再次应用乘积式得到

\[
(P^\bullet)^\bullet=(zx)(xy):(xy)(yz):(yz)(zx)=x:y:z,
\]

因为共同因子 \(xyz\) 可以约去。坐标和公式及 Steiner 判据随之成立。对 \(P^\bullet\) 计算椭圆二次型，还得到

\[
(yz)(zx)+(zx)(xy)+(xy)(yz)=xyz(x+y+z),
\]

这给出无穷远线到 \(\mathcal E_S\) 的显式代入证明。边线扩展和顶点拒绝与等角卡逐项同理。\(\square\)

**特殊与退化分案。** 等腰、等边和直角不改变坐标公式。Gergonne 与 Nagel 的 R4 坐标互为倒数，所以它们互为等截共轭；这是一般坐标关系的应用，不把两个不同的切点构造合并。Steiner 外接椭圆只作为本卡二次接口出现，不讨论焦点、一般切线或包络。

**习题 B3-EX-14。** 用 R4 在 \(A=(0,0)\)、\(B=(4,0)\)、\(C=(0,3)\) 中得到的 \(Ge=6:2:3\) 与 \(Na=1:3:2\)，验证二点互为等截共轭，并判定其共轭是否有限。

**解答。** 由乘积式，

\[
Ge^\bullet=2\cdot3:3\cdot6:6\cdot2=6:18:12=1:3:2=Na.
\]

对合性给出 \(Na^\bullet=Ge\)。坐标和分别为 \(11\) 与 \(6\)，均非零，所以两个点都是有限点；同时 \(6\cdot2+2\cdot3+3\cdot6=36\ne0\)，与输出坐标和判据一致。

### 7. B3-THM-15：两个 Brocard 点与 Brocard 角

```yaml
id: B3-THM-15
kind: THEOREM
status: ACTIVE
title_zh: Brocard 点的圆构造、等角关系与角度公式
title_en: Circle construction, isogonal relation and angle formula for the Brocard points
aliases: [Brocard 点, Brocard 角, Brocard points, Brocard angle]
sector: T02
definition: 三个定向切弦圆的公共点及其反向对应点／common point of three oriented tangent-chord circles and its reverse counterpart
domain: 非退化三角形；正向圆构造与反向等角构造分别记录／nondegenerate triangle; forward circle construction and reverse isogonal construction recorded separately
degeneracy: 等边时两个 Brocard 点条件重合于 G；不退化为顶点或无穷远点／equilateral conditional coincidence at G; no vertex or infinite degeneration
sources: [B3-S01 §6.4 printed 83–84 PDF 91–92 PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-49, FINITE_COMPUTED local B3-DM-49]
dependencies: [B3-AX-01, B3-AX-02, B3-AX-03, B3-AX-05, B3-THM-13, Lemma 3.2, Lemma 3.3]
dedup_key: forward and reverse tangent-chord circle concurrence with reciprocal squared-side trilinears
verification: [B3-DM-49]
non_entailments: 不把等边重合合并正向与反向构造；不引入第三 Brocard 点或 ETC 后续编号／equilateral coincidence does not merge forward and reverse constructions; no third Brocard point or later ETC identifiers
revision: R5-v0.1@2026-12-07
```

**精确陈述。** 对变量点 \(X=x:y:z\)，沿用 \(\Gamma(X)=a^2yz+b^2zx+c^2xy\) 与 \(q_X=x+y+z\)。考虑分别过 \(A,B\) 且在 \(A\) 切于 \(AC\)、过 \(B,C\) 且在 \(B\) 切于 \(BA\)、过 \(C,A\) 且在 \(C\) 切于 \(CB\) 的三个圆。它们除定向顶点构形外共点于正向 Brocard 点

\[
\Omega_+=\frac1{c^2}:\frac1{a^2}:\frac1{b^2}.
\]

反向 Brocard 点定义为

\[
\Omega_-=\frac1{b^2}:\frac1{c^2}:\frac1{a^2},
\]

并有 \(\Omega_-=\Omega_+^*\)、\(\Omega_+=\Omega_-^*\)。六个相应角的大小满足

\[
\angle AB\Omega_+=\angle BC\Omega_+=\angle CA\Omega_+
=\angle BA\Omega_-=\angle CB\Omega_-=\angle AC\Omega_-=\omega,
\]

且 Brocard 角 \(\omega\) 满足

\[
\cot\omega=\frac{S_A+a^2}{S}
=\frac{a^2+b^2+c^2}{2S}
=\frac{S_A+S_B+S_C}{S}.
\]

**证明：圆与共点。** 第一圆的方程为

\[
\mathcal C_{AAB}:\Gamma(X)-b^2zq_X=0.
\]

事实上，过 \(A,B\) 的圆可写成 \(\Gamma-rzq_X=0\)；令 \(y=0\) 得到 \(z((b^2-r)x-rz)\)，在 \(A\) 处相切要求它为 \(-b^2z^2\)，故 \(r=b^2\)。循环得到

\[
\mathcal C_{BBC}:\Gamma(X)-c^2xq_X=0,\qquad
\mathcal C_{CCA}:\Gamma(X)-a^2yq_X=0.
\]

对 \(\Omega_+\)，直接计算有 \(\Gamma(\Omega_+)=q_{\Omega_+}\)。代入三个方程时，减去的项分别为

\[
b^2\frac1{b^2}q_{\Omega_+},\qquad
c^2\frac1{c^2}q_{\Omega_+},\qquad
a^2\frac1{a^2}q_{\Omega_+},
\]

故均为零。前两圆已经交于 \(B\) 与 \(\Omega_+\)，而第三圆不经过 \(B\)，所以三圆的公共点就是 \(\Omega_+\)，没有第三个未登记公共交点。

**证明：等角与角度。** 对第一圆使用切弦定理，切线 \(AC\) 与弦 \(A\Omega_+\) 的角等于 \(\angle AB\Omega_+\)；对另外两圆循环使用同一定理，得到正向三个角相等。反向点由等角共轭得到；内角平分线反射保持角的大小并逆转定向，故反向三个角也等于同一 \(\omega\)。坐标代入 `B3-THM-13` 立即验证

\[
\Omega_+^*=a^2\frac1{a^2}\frac1{b^2}:b^2\frac1{b^2}\frac1{c^2}:c^2\frac1{c^2}\frac1{a^2}
=\Omega_-.
\]

最后计算角度。以 \(A\) 为原点，沿用单位向量 \(e_b,e_c\)。\(A\Omega_+\) 的方向为 \(yc e_b+zb e_c\)，其中 \(y=1/a^2,z=1/b^2\)。由

\[
e_b\cdot e_c=\frac{S_A}{bc},\qquad |e_b\times e_c|=\frac{S}{bc},
\]

得到该方向与 \(AC\) 的夹角 \(\omega\) 满足

\[
\cot\omega
=\frac{yS_A/b+zb}{yS/b}
=\frac{yS_A+zb^2}{yS}
=\frac{S_A+a^2}{S}.
\]

再用 \(2S_A=b^2+c^2-a^2\) 和 \(S_A+S_B+S_C=(a^2+b^2+c^2)/2\) 完成化简。两点坐标均为正且坐标和为正，故均在三角形内部，上述普通夹角计算没有平方根选支。\(\square\)

**特殊与退化分案。** 等腰时两点关于对称轴互为镜像，公式不变。等边时 \(a=b=c\)，于是 \(\Omega_+=\Omega_-=G\)，且 \(\cot\omega=\sqrt3\)，即 \(\omega=\pi/6\)；这是正向与反向构造的条件重合，不据此删除两个定向定义。直角不需要单独改式。退化三角形的圆切弦构形和正面积 \(S>0\) 均失效。

**习题 B3-EX-15。** 对 \(a=5,b=3,c=4\) 的直角三角形，求两个 Brocard 点的齐次坐标及 \(\cot\omega\)。

**解答。** 乘以 \(a^2b^2c^2=3600\)，得到

\[
\Omega_+=225:144:400,\qquad \Omega_-=400:225:144.
\]

并且

\[
\cot\omega=\frac{25+9+16}{2\cdot12}=\frac{25}{12}.
\]

等角公式可直接复核：\(25\cdot144\cdot400:9\cdot400\cdot225:16\cdot225\cdot144\) 与 \(\Omega_-\) 只相差共同正因子。

### 8. B3-THM-16：Brocard 圆与 Brocard 轴

```yaml
id: B3-THM-16
kind: THEOREM
status: ACTIVE
title_zh: Brocard 圆的直径方程与 Brocard 轴
title_en: Diameter equation of the Brocard circle and the Brocard axis
aliases: [Brocard 圆, Brocard 轴, Brocard circle, Brocard axis]
sector: T02
definition: 以 OK 为直径的圆及其圆心连线轴／circle with diameter OK and the axis joining its defining centers
domain: 非退化三角形；非等边时 OK 为通常线段和唯一直线／nondegenerate triangle; in the non-equilateral case OK is an ordinary segment and determines a unique line
degeneracy: 等边时圆退化为点圆且轴不唯一；轴方程成为恒等零式／equilateral point circle and nonunique axis; axis equation becomes identically zero
sources: [B3-S01 §6.4 exercise 2 and §11.3.4 definition sentence printed 84 and 134 PDF 92 and 142 PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-50, FINITE_COMPUTED local B3-DM-50]
dependencies: [B3-AX-01, B3-AX-02, B3-AX-03, B3-AX-04, B3-AX-05, B3-THM-10, B3-THM-15, Lemma 3.2, Lemma 3.3]
dedup_key: OK-diameter circle and OK-line with squared-side linear forms
verification: [B3-DM-50]
non_entailments: 不在等边时任意选择 Brocard 轴；不把点圆称为通常圆／no arbitrary Brocard axis in the equilateral case; a point circle is not called an ordinary circle
revision: R5-v0.1@2026-12-07
```

**精确陈述。** 令

\[
Q=a^2+b^2+c^2,\qquad \lambda=\frac{a^2b^2c^2}{Q},
\]

并对变量点 \(X=x:y:z\) 定义

\[
L(X)=\frac{x}{a^2}+\frac{y}{b^2}+\frac{z}{c^2}.
\]

则方程

\[
\mathcal C_B:\Gamma(X)-\lambda q_XL(X)=0
\]

是以 \(OK\) 为直径的圆，且经过 \(O,K,\Omega_+,\Omega_-\)。非等边时，Brocard 轴就是直线 \(OK\)，其方程为

\[
\mathscr B:\frac{b^2-c^2}{a^2}x+
\frac{c^2-a^2}{b^2}y+
\frac{a^2-b^2}{c^2}z=0.
\]

等边时 \(\mathcal C_B\) 退化为点圆 \(O=K=G\)，轴方程三系数全为零，不能据此定义直线。

**证明：圆方程与直径。** 对有限 Cartesian 点 \(X\)，令 \(\bar L(X)=L(P)/q_P\)，其中 \(P\) 是任一对应的齐次重心代表元。由引理 3.2，\(\mathcal C_B\) 等价于

\[
R^2-OX^2-\lambda\bar L(X)=0.
\]

直接使用 \(O,K\) 的代表元及顶点距离恒等式展开，得到仿射线性恒等式

\[
\lambda(\bar L(X)-\bar L(Y))=(O-K)\cdot(X-Y),
\]

以及 \(R^2=\lambda\bar L(O)\)。因此原方程化为

\[
|X-O|^2+(O-K)\cdot(X-O)=0,
\]

即

\[
(X-O)\cdot(X-K)=0.
\]

这正是以 \(OK\) 为直径的圆方程；当 \(O\ne K\) 时半径为 \(|OK|/2\)，圆心为 \((O+K)/2\)。

**证明：四个点与轴。** 对 \(K\)，有 \(q_K=Q\)、\(L(K)=3\)、\(\Gamma(K)=3a^2b^2c^2\)，故满足圆方程。对 \(O\)，有

\[
q_O=2S^2,\qquad L(O)=S_A+S_B+S_C=\frac Q2,
\]

\[
\Gamma(O)=a^2b^2c^2(S_AS_B+S_BS_C+S_CS_A)=a^2b^2c^2S^2,
\]

代入后同样为零。对 \(\Omega_\pm\)，均有 \(\Gamma(\Omega_\pm)=q_{\Omega_\pm}\) 与 \(\lambda L(\Omega_\pm)=1\)，直接代入便得到圆方程。事实上，直径形式也给出另一种复核：分别计算 \((\Omega_\pm-O)\cdot(\Omega_\pm-K)\) 即可。

轴的一次式在 \(K\) 上显然为零；在 \(O\) 上化为

\[
(b^2-c^2)S_A+(c^2-a^2)S_B+(a^2-b^2)S_C=0,
\]

由 \(a^2=S_B+S_C\) 等恒等式展开即得。故该一次式确定的直线经过 \(O,K\)。非等边时三个系数不全为零，且 \(O\ne K\)：若 \(O=K\)，比较两组代表元可得 \(S_A=S_B=S_C\)，即 \(b^2+c^2-a^2=c^2+a^2-b^2=a^2+b^2-c^2\)，从而 \(a^2=b^2=c^2\)，矛盾。因此直线唯一且就是 \(OK\)。这一坐标比较在直角三角形中同样有效。\(\square\)

**特殊与退化分案。** 非等边等腰时，Brocard 轴是对称轴，圆仍为通常圆。直角时 \(O,K\) 代表元均有限且不同，没有额外例外。等边时 \(O=K=G\)，两个 Brocard 点也为 \(G\)，直径方程退化为 \(|X-G|^2=0\)；实点集中只有 \(G\)。此时轴的一次式为 \(0=0\)，必须拒绝把它解释为整条平面或任选一条对称轴。

**习题 B3-EX-16。** 在 \(a=5,b=3,c=4\) 的直角三角形中，写出 Brocard 轴方程，并用 \(O=0:1:1\) 与 \(K=25:9:16\) 复核。

**解答。** 轴方程为

\[
-\frac7{25}x-y+z=0.
\]

代入 \(O\) 得 \(-1+1=0\)；代入 \(K\) 得

\[
-\frac7{25}\cdot25-9+16=-7-9+16=0.
\]

三个系数不全为零且 \(O\ne K\)，所以它是唯一的 Brocard 轴。

### 9. Kiepert 齐次参数与例外分解

沿用 R2 的 `B3-AX-09`，对非零零齐次参数 \(u:v\) 定义

\[
\begin{aligned}
A(u:v)&=(-a^2v:S_Cv+u:S_Bv+u),\\
B(u:v)&=(S_Cv+u:-b^2v:S_Av+u),\\
C(u:v)&=(S_Bv+u:S_Av+u:-c^2v).
\end{aligned}
\]

记 \(Q=a^2+b^2+c^2\)。构造三角形的行列式为

\[
D_K(u,v)=2u\left(u^2+Quv+3S^2v^2\right).
\]

再令

\[
d_A=S_Av+u,\qquad d_B=S_Bv+u,\qquad d_C=S_Cv+u,
\]

以及

\[
\widetilde K(u:v)=d_Bd_C:d_Cd_A:d_Ad_B.
\]

这个乘积代表元等价于非端点时的

\[
K(t)=\frac1{S_A+t}:\frac1{S_B+t}:\frac1{S_C+t},\qquad t=\frac uv,
\]

但它同时显示倒数式所掩盖的零分母和零三元组。下面分别检查：\(\widetilde K\) 是否为零、三条顶点连线是否有定义、\(D_K\) 是否非零、perspector 坐标和是否非零。任何一个检查都不能由其余检查替代。

### 10. B3-THM-17：Kiepert 构造、透视与曲线接口

```yaml
id: B3-THM-17
kind: THEOREM
status: ACTIVE
title_zh: Kiepert 构造的透视、参数端点与曲线分类
title_en: Perspectivity, parameter endpoints and curve classification for the Kiepert construction
aliases: [Kiepert 三角形, Kiepert perspector, Kiepert hyperbola]
sector: T04
definition: 同向等腰构造三角形的连线共点、齐次 perspector 和二次轨迹／line concurrence, homogeneous perspector and quadratic locus for uniformly oriented isosceles constructions
domain: 非零零参数 u:v；分别检查 K 代表元、连线、D_K 和坐标和；非退化透视另需 D_K 非零／nonzero homogeneous parameters; representative, connectors, D_K and coordinate sum checked separately; nondegenerate perspectivity additionally requires nonzero D_K
degeneracy: u=0 给高线共点而非非退化三角形；v=0 给中点三角形；等腰曲线分裂，等边曲线恒等零／u=0 gives altitude concurrence without a nondegenerate triangle; v=0 gives the medial triangle; isosceles curve splits and equilateral curve is identically zero
sources: [B3-S01 §3.5.2–§3.5.3 and §10.4.1 and §11.3.3 printed 35–37 and 122–123 and 133 PDF 43–45 and 130–131 and 141 PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-51, SYMBOLIC_CERTIFICATE B3-DM-52, FINITE_COMPUTED local B3-DM-52]
dependencies: [B3-AX-02, B3-AX-03, B3-AX-04, B3-AX-05, B3-AX-08, B3-AX-09, B3-AX-10, B3-THM-05, B3-THM-13, B3-THM-16, Lemma 3.1, Lemma 3.3]
dedup_key: Conway-Kiepert homogeneous construction with product perspector and quadratic circumconic
verification: [B3-DM-51, B3-DM-52]
non_entailments: 不把代数共点像全部称为非退化透视点；不在等腰或等边时声称非退化双曲线；不讨论高次曲线／algebraic concurrence image is not wholly called nondegenerate perspectivity; no nondegenerate hyperbola claim in isosceles or equilateral cases; no higher-degree curves
revision: R5-v0.1@2026-12-07
```

**精确陈述。** 使用第 9 节记号，结论分为四部分。

1. 若 \(\widetilde K(u:v)\ne0:0:0\)，则三条顶点连线均有定义，并且 \(AA(u:v)\)、\(BB(u:v)\)、\(CC(u:v)\) 共点于 \(\widetilde K(u:v)\)。若再有 \(D_K(u,v)\ne0\)，构造三角形非退化，该点才是本卡所称的非退化 Kiepert perspector。其坐标和为

   \[
   \Sigma_K=3u^2+Quv+S^2v^2,
   \]

   所以它是无穷远方向当且仅当 \(\Sigma_K=0\)。
2. 端点 \(u=0\) 给出三条高线共点于 \(H\)，但 \(D_K=0\)，三个构造顶点都在无穷远线上，不能称为非退化 Kiepert 三角形。端点 \(v=0\) 给出中点三角形和有限 perspector \(G\)，且 \(D_K=2u^3\ne0\)。
3. 所有非零 \(\widetilde K\) 都满足二次方程

   \[
   \mathcal H_K:(b^2-c^2)yz+(c^2-a^2)zx+(a^2-b^2)xy=0.
   \]

   非等边时，该曲线也是 Brocard 轴在等角共轭下的二次像。
4. 三边两两不同时，\(\mathcal H_K\) 是经过 \(A,B,C,G,H\) 的非退化矩形双曲线，齐次二次参数化的像覆盖整个射影曲线；非退化几何透视仍须删去 \(D_K=0\) 所对应的参数。等腰非等边时曲线分裂为一条对称轴和一条边线，参数像位于对称轴上，不能把另一条边线也算作该参数像。等边时方程恒等为零，而所有合法参数代表元均为 \(G\)，故绝不称曲线为全平面或非退化双曲线。

**证明：共点、连线与坐标和。** 三个构造顶点在边线上的迹分别为

\[
0:d_C:d_B,\qquad d_C:0:d_A,\qquad d_B:d_A:0.
\]

由引理 3.1，若连线有定义，它们共点于 \(\widetilde K=d_Bd_C:d_Cd_A:d_Ad_B\)。乘积三元组为零当且仅当至少两个 \(d_A,d_B,d_C\) 同时为零，所以非零假设保证至多一个分母为零。

还需证明连线本身存在。例如 \(A(u:v)=A\) 要求它的后两个坐标同时为零，即 \(d_C=d_B=0\)，这已被排除；其余两个顶点循环同理。因此非零 \(\widetilde K\) 同时保证三条连线有定义。把三个乘积坐标相加，并使用 \(S_AS_B+S_BS_C+S_CS_A=S^2\) 与 \(S_B+S_C=a^2\) 等式，即得 \(\Sigma_K\)。\(D_K\ne0\) 与非退化三角形的等价关系已由 R2 一般证明，不在此重复推导。

**证明：端点。** 当 \(u=0\) 时，三个构造顶点为

\[
-a^2:S_C:S_B,\qquad S_C:-b^2:S_A,\qquad S_B:S_A:-c^2,
\]

分别是三条高线的无穷远方向；\(\widetilde K=S_BS_C:S_CS_A:S_AS_B=H\)，故只剩高线共点。当 \(v=0\) 时，顶点为 \(0:1:1\)、\(1:0:1\)、\(1:1:0\)，而 \(\widetilde K=u^2:u^2:u^2=G\)，故是正常的中点透视。

**证明：二次像。** 将 \(\widetilde K\) 代入 \(\mathcal H_K\)，利用 Conway 和式展开即得零。另一方面，对任意直线

\[
\ell:\alpha x+\beta y+\gamma z=0,
\]

若 \(P\) 在 \(\ell\) 上且 \(Q=P^*\) 属于主等角定义域，则对 \(Q\) 再用对合关系 \(P=Q^*\)，得到

\[
a^2\alpha yz+b^2\beta zx+c^2\gamma xy=0
\]

作为 \(Q=x:y:z\) 的方程。非等边时取 Brocard 轴的

\[
\alpha=\frac{b^2-c^2}{a^2},\qquad
\beta=\frac{c^2-a^2}{b^2},\qquad
\gamma=\frac{a^2-b^2}{c^2},
\]

恰得到 \(\mathcal H_K\)。边线和顶点例外仍按 `B3-THM-13` 分案，不把该代入说成对所有边线点均无例外的双射。

**证明：曲线分类。** 对有限参数 \(t=u/v\)，把 \(\widetilde K\) 写成矩阵形式

\[
\widetilde K(t)=
\begin{pmatrix}
S_BS_C+a^2t+t^2\\
S_CS_A+b^2t+t^2\\
S_AS_B+c^2t+t^2
\end{pmatrix}
=M\begin{pmatrix}1\\t\\t^2\end{pmatrix},
\]

其中

\[
M=\begin{pmatrix}
S_BS_C&a^2&1\\
S_CS_A&b^2&1\\
S_AS_B&c^2&1
\end{pmatrix},
\qquad \det M=(a^2-b^2)(a^2-c^2)(b^2-c^2).
\]

 三边两两不同时 \(M\) 可逆。实射影 Veronese 像 \((1:t:t^2)\) 连同 \(t=\infty\) 的 \((0:0:1)\) 恰为非退化二次曲线 \(\xi_1^2=\xi_0\xi_2\)，经可逆矩阵映射后仍覆盖一条非退化实射影二次曲线；代入已确定该曲线就是 \(\mathcal H_K\)。这证明的是代数参数像的覆盖，没有取消 \(D_K=0\) 的几何透视排除。

曲线矩阵的行列式为

\[
\frac{(b^2-c^2)(c^2-a^2)(a^2-b^2)}4,
\]

故 三边两两不同时非退化。它经过三个顶点是直接代入；经过 \(G\) 对应 \(v=0\)，经过 \(H\) 对应 \(u=0\)。在无穷远线上令 \(z=-x-y\)、\(m=y/x\)，得到

\[
p m^2+(p+q-r)m+q=0,
\]

其中 \(p=b^2-c^2,q=c^2-a^2,r=a^2-b^2\)。其判别式为

\[
\Delta_\infty=(p+q-r)^2-4pq
=2\big((a^2-b^2)^2+(b^2-c^2)^2+(c^2-a^2)^2\big),
\]

非等边时为正，故有两个不同实无穷远方向。若两个方向写成 \((1,m_i,-1-m_i)\)，由根与系数关系可得

\[
S_A+S_Bm_1m_2+S_C(1+m_1)(1+m_2)
=\frac{pS_A+qS_B+rS_C}{p}=0.
\]

根据 R2 的垂直方向判据，两条渐近方向垂直，所以非退化曲线是矩形双曲线。

若 \(b=c\)，则 \(p=0,q=-r\)，曲线化为

\[
\mathcal H_K:q\,x(z-y)=0.
\]

同时参数坐标第二、第三项相同，故参数像只落在对称轴 \(y=z\) 上，边线 \(x=0\) 不是该参数像的组成部分。其他等腰情形循环同理。等边时 \(p=q=r=0\)，且 \(d_A=d_B=d_C\)，所以每个非零 \(\widetilde K\) 都化为 \(G\)。\(\square\)

**特殊与退化分案。** 等腰时还要检查两个 \(d\) 同时为零的参数，此时 \(\widetilde K\) 是零三元组且至少一条顶点连线不唯一，必须拒绝。直角不影响齐次参数或行列式证明；不能用 \(\tan(\pi/2)\) 代替端点。\(D_K=0\)、\(\widetilde K=0\)、\(\Sigma_K=0\) 分别表示构造三角形退化、共点代表元失效、perspector 在无穷远，三者不得互相替代。高次曲线不在本卡范围内。

**习题 B3-EX-17。** 对边长为 \(a\) 的等边三角形，确定所有合法 \(\widetilde K(t)\)，并分别指出 \(\widetilde K=0\) 与 \(D_K=0\) 的参数。说明为什么不能把 \(\mathcal H_K\) 当作全平面轨迹。

**解答。** 此时 \(S_A=S_B=S_C=a^2/2\)，所以

\[
\widetilde K(t)=(t+a^2/2)^2:(t+a^2/2)^2:(t+a^2/2)^2.
\]

当 \(t\ne-a^2/2\) 时它是 \(G\)，端点 \(t=\infty\) 也为 \(G\)；当 \(t=-a^2/2\) 时原乘积为零三元组，拒绝。另一方面，

\[
D_K(t,1)=2t\left(t^2+3a^2t+\frac94a^4\right)
=2t\left(t+\frac32a^2\right)^2,
\]

故构造三角形在 \(t=0\) 与 \(t=-3a^2/2\) 退化。这些参数与零三元组参数并不相同。最后，\(\mathcal H_K\) 的三个系数全为零，方程没有曲线几何意义；实际合法参数代表元只有 \(G\)，不能由恒等式推出全平面都是 perspector。

### 11. 特殊三角形与退化总账

| 卡片 | 等腰 | 等边 | 直角 | 边线／无穷远／参数例外 |
|---|---|---|---|---|
| `B3-THM-12` | 镜像对称不改变行列式 | 条件重合不合并构造 | 切线一个顶点无穷远；垂三角形退化 | 外接圆控制垂足与反垂足退化；顶点与普通无穷远反垂足拒绝 |
| `B3-THM-13` | 反射公式不变 | 共轭对可条件重合 | 不用正切 | 外接圆与无穷远线互换；边线扩展不对合；顶点零三元组拒绝 |
| `B3-THM-14` | 中点反射公式不变 | \(Ge,Na,G\) 可条件重合 | 公式不变 | Steiner 椭圆控制无穷远输出；顶点拒绝 |
| `B3-THM-15` | 两点关于对称轴镜像 | \(\Omega_+=\Omega_-=G\)，\(\omega=\pi/6\) | 角度公式不变 | 非退化参照必为有限内点；退化参照拒绝 |
| `B3-THM-16` | 轴为对称轴，圆非退化 | 点圆，轴不唯一且方程恒等零 | \(O\ne K\)，轴唯一 | 不把点圆称为通常圆，不任选轴 |
| `B3-THM-17` | 曲线分裂，参数像只在一支对称轴上 | 参数像仅为 \(G\)，曲线恒等零 | 齐次参数不用正切 | \(u=0\)、\(v=0\)、\(D_K=0\)、零三元组和 \(\Sigma_K=0\) 分案 |

### 12. 验证接口与本轮停止线

验算编号续为 `B3-DM-45—52`：`45` 检查派生坐标与透视，`46` 检查垂足／反垂足独立构造和拒绝，`47` 检查等角，`48` 检查等截，`49` 检查 Brocard 点，`50` 检查 Brocard 圆与轴，`51` 检查 Kiepert 共点及参数例外，`52` 检查二次曲线、分类和独立有限实例。程序只提供 `SYMBOLIC_CERTIFICATE` 与 `FINITE_COMPUTED local`，一般证明仍以本文件为准。

本轮新增《核心定理 III》和 R5 验证层，不回写 R1—R4 历史结论，不新增语料，不建立 R7 对象卡，不展开 R6 方法目录。六卡依赖无环；反垂足命名继续保留项目暂用状态。实际解压和复验完成后停止，不授予 L1／L2／L3／L4，不自动进入 R6。

## English Version

### 1. Scope, Evidence and Stopping Line

This round executes R5 of the [Construction Plan](施工规划·Construction%20Plan.md). It establishes *Core Theorems III* and six formal theorem cards numbered consecutively as `B3-THM-12—17`: frozen derived triangles, isogonal conjugacy, isotomic conjugacy, the Brocard points, the Brocard circle and axis, and the Kiepert construction with its curve interface. Every card follows the [Corpus Freeze and Card Schemas](语料冻结与卡片规范·Corpus%20Freeze%20and%20Card%20Schemas.md) and invokes existing interfaces in the [Axioms and Definitions](公理与定义·Axioms%20and%20Definitions.md), [Core Theorems I](核心定理%20I·Core%20Theorems%20I.md) and [Core Theorems II](核心定理%20II·Core%20Theorems%20II.md).

All six cards contain general proofs within the project and are marked `PROVED_HERE`. Sources check constructions, terminology, formulas and page numbers; they do not replace proofs. Vertices, sidelines, objects at infinity, zero triples, Kiepert parameter endpoints, degeneration of the perspective triangle and degeneration of the curve are treated as separate cases. The antipedal name has still not been source-verified within the frozen corpus, so the text retains R2's “provisionally named project antipedal construction” and creates no object genealogy.

This round creates no R7 object cards, no method or problem cards, no R6 method catalogue, and no whole-ETC crawl. It develops neither arbitrary cubic curves nor general algebraic geometry. The Kiepert conic appears only as the single finite interface needed for this proof. The round stops after acceptance; R6 requires separate authorization.

### 2. Source Reading and Dependency Graph

Every source below is `B3-S01`: Paul Yiu, *Introduction to the Geometry of the Triangle*, Version 13.0411, April 2013. The PDF newly obtained for this round is identical to that used in R1—R4, with SHA256 `3fd970c3a7cabb180fd187df466f7463164e7a1746aae28e646eaaaaa20215fa`. Only the passages actually read page by page and itemized below are marked `PASSAGES`.

| Card | Source passages | Printed pages | PDF sequence | Use in this round |
|---|---|---:|---:|---|
| `B3-THM-12` | §2.1.1–§2.2.2, §3.2, §4.4, §4.5.1, §4.6.1, §5.2 exercise 5 | 15–17, 29, 50, 54–55, 58, 64 | 23–25, 37, 58, 62–63, 66, 72 | Homothety, cevian, pedal, tangential, excentral and circumcevian constructions |
| `B3-THM-13` | §5.1–§5.2 | 61–64 | 69–72 | Isogonal reflection, coordinates, circumcircle and line at infinity |
| `B3-THM-14` | §3.3, §11.3.1 | 31, 133 | 39, 141 | Isotomic conjugacy and the Steiner circumellipse interface |
| `B3-THM-15` | §6.4 | 83–84 | 91–92 | The two Brocard points, circle construction and Brocard angle |
| `B3-THM-16` | §6.4 exercise 2, definition sentence in §11.3.4 | 84, 134 | 92, 142 | Brocard circle equation and the name Brocard axis |
| `B3-THM-17` | §3.5.2–§3.5.3, §10.4.1, §11.3.3 | 35–37, 122–123, 133 | 43–45, 130–131, 141 | Perspectivity lemma, Kiepert coordinates, locus and hyperbola interface |

The dependency directions are

\[
12\longleftarrow\text{R2/R3/R4},\qquad
13\longleftarrow\text{R2/R3},\qquad
14\longleftarrow\text{R2/R4},
\]

\[
15\longleftarrow13,\qquad
16\longleftarrow15,\qquad
17\longleftarrow13+16+\text{R2/R3}.
\]

An arrow means only that the card on the left depends on the existing results at the right end; there are no backward edges among the six cards. `B3-THM-12` invokes none of the following five cards; `B3-THM-13` uses no Brocard or Kiepert result; `B3-THM-14` uses the R4 Gergonne/Nagel coordinates only as an example; and `B3-THM-17` does not define the Brocard axis retroactively.

### 3. Preliminary Lemmas on Coordinates, Metrics and Perspectivity

**Lemma 3.1 | Perspectivity from traces.** If three projective points can be written as

\[
X=*:y:z,\qquad Y=x:*:z,\qquad Z=x:y:*,
\]

and all three connecting lines are defined, then \(AX,BY,CZ\) concur at \(P=x:y:z\). Each star denotes an arbitrary coordinate that makes the corresponding point legitimate.

**Proof.** The trace of \(AX\) on \(BC\) is \(0:y:z\), and the other two traces are cyclically \(x:0:z\) and \(x:y:0\); these are precisely the three traces of \(P\). Hence the three lines are respectively \(AP,BP,CP\). If the coordinate sum of \(P\) is zero, the proof still gives projective concurrence and does not force \(P\) into an affine normalization. \(\square\)

**Lemma 3.2 | Circumcircle quadratic and finite metric.** For \(P=u:v:w\), write

\[
q_P=u+v+w,\qquad \Gamma(P)=a^2vw+b^2wu+c^2uv.
\]

The circumcircle has equation \(\Gamma=0\). If \(q_P\ne0\) and \(X\) is the Cartesian point obtained by affine normalization of \(P\), then

\[
\frac{\Gamma(P)}{q_P^2}=R^2-OX^2.
\]

Moreover, \(a^2=S_B+S_C\), \(b^2=S_C+S_A\) and \(c^2=S_A+S_B\) give

\[
\Gamma(P)=S_Au(v+w)+S_Bv(w+u)+S_Cw(u+v).
\]

**Proof.** The first equation is the circumcircle equation established in R2. The second follows by expanding

\[
X=\frac{uA+vB+wC}{q_P}
\]

with \(|A-O|=|B-O|=|C-O|=R\); both ends vanish at \(A,B,C\), and their difference is the same quadratic form in the three vertices. The third equation follows by distributing the squared-side sums. \(\square\)

**Lemma 3.3 | Central representatives reused in this file.** We use the representatives already verified in R4:

\[
O=a^2S_A:b^2S_B:c^2S_C,\qquad
K=a^2:b^2:c^2,\qquad
H=S_BS_C:S_CS_A:S_AS_B,
\]

with \(\sum O=2S^2\), \(\sum K=a^2+b^2+c^2\) and \(\sum H=S^2\). These representatives remain legitimate in a right triangle and use no tangent or cotangent denominators.

### 4. B3-THM-12: Frozen Derived Triangles and the Provisionally Named Project Antipedal Construction

```yaml
id: B3-THM-12
kind: THEOREM
status: ACTIVE
title_zh: 冻结派生三角形的透视与退化定理
title_en: Perspectivity and degeneracy theorem for frozen derived triangles
aliases: [派生三角形, 反垂足构造, derived triangles, provisional antipedal construction]
sector: T04
definition: 位似、塞瓦、外接塞瓦、垂足、旁心、切线及项目暂用反垂足构造的坐标和透视／coordinates and perspectivity for homothetic, cevian, circumcevian, pedal, excentral, tangential and provisional antipedal constructions
domain: 非退化参照三角形；各构造分别满足 R2 定义域；垂足使用有限 P，反垂足另要求 P 不为顶点／nondegenerate reference; separate R2 domains; finite P for pedal statements and finite nonvertex P for antipedal statements
degeneracy: 逐点可构造不等于有限非退化；垂足与反垂足由外接圆二次型控制；切线直角顶点为无穷远／pointwise construction is not finite nondegeneracy; pedal and antipedal are governed by the circumcircle quadratic; a right-angle tangential vertex is infinite
sources: [B3-S01 §2.1.1–§2.2.2 and §3.2 and §4.4 and §4.5.1 and §4.6.1 and §5.2 exercise 5 printed 15–17 and 29 and 50 and 54–55 and 58 and 64 PDF 23–25 and 37 and 58 and 62–63 and 66 and 72 PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-45, FINITE_COMPUTED local B3-DM-46]
dependencies: [B3-AX-01, B3-AX-02, B3-AX-03, B3-AX-04, B3-AX-05, B3-AX-08, B3-AX-10, B3-THM-07, B3-THM-10, Lemma 3.1, Lemma 3.2]
dedup_key: frozen-derived-triangle constructions with separate perspectivity and degeneracy keys
verification: [B3-DM-45, B3-DM-46]
non_entailments: 不把所有派生三角形统称为透视；反垂足名称仍为项目暂用；不建立 R7 对象卡／not every derived triangle is perspective; antipedal naming remains provisional; no R7 object card
revision: R5-v0.1@2026-12-07
```

**Exact statement.** In every conclusion below, “nondegenerate” means that the three vertices are nonzero, pairwise distinct and noncollinear; a finite affine version additionally requires every coordinate sum to be nonzero.

1. For a finite \(P=u:v:w\), let \(q_P=u+v+w\). Its halfway triangle is \(h(P,1/2)(ABC)\), and can be written as

   \[
   (q_P+u:v:w),\qquad(u:q_P+v:w),\qquad(u:v:q_P+w),
   \]

   Its determinant is \(2q_P^3\), so it is always nondegenerate. The medial and anticomplementary triangles are respectively the images under \(h(G,-1/2)\) and \(h(G,-2)\), and are perspective with the reference triangle at \(G\).
2. The cevian triangle and a complete nondegenerate circumcevian triangle are respectively perspective with the reference triangle at \(P\). Vertex inputs, second-intersection denominators and degeneracy conditions remain those of R2 and are not extended.
3. The excentral triangle is perspective with the reference triangle at \(I\), and the tangential triangle is perspective with it at \(K\). The vertices of the tangential triangle are

   \[
   A'=-a^2:b^2:c^2,\qquad B'=a^2:-b^2:c^2,\qquad C'=a^2:b^2:-c^2.
   \]
4. For finite \(P\), the pedal triangle is nondegenerate if and only if \(\Gamma(P)\ne0\). In particular, \(P=O\) gives the medial triangle and \(P=H\) gives the orthic triangle; the latter is nondegenerate if and only if the reference triangle has no right angle.
5. For finite nonvertex \(P\), the three lines of the provisionally named project antipedal construction are given below. Its projective nondegeneracy condition is likewise \(\Gamma(P)\ne0\); the finite version additionally requires all three intersections to be finite. When \(P=O\), it agrees with the tangential triangle, but in general an antipedal triangle is not called perspective with the reference triangle.

**Proof: homothety and classical perspectivity.** The homothety formula is \(X'=(1-r)P+rX\). Substitution into absolute barycentric coordinates gives the three vertices in Item 1, and direct calculation yields

\[
\det\begin{pmatrix}
q_P+u&v&w\\
u&q_P+v&w\\
u&v&q_P+w
\end{pmatrix}=2q_P^3.
\]

A nonzero homothety ratio guarantees nondegeneracy, and the lines joining corresponding vertices pass through the homothety center. In the cevian and circumcevian cases, the connecting lines are by definition \(AP,BP,CP\), so perspectivity at \(P\) holds throughout their respective complete domains. In the excentral case, \(A,I,I_a\) are collinear, and cyclically. In the tangential case, the trace of \(AA'\) is \(0:b^2:c^2\), exactly the \(A\)-trace of \(K\), so \(A,A',K\) are collinear, and cyclically.

**Proof: pedal triangle.** The three pedal coordinates from R2 give the uniform determinant

\[
\det\operatorname{Ped}(P)=q_P\,S^2\,\Gamma(P),
\]

using \(S^2=S_AS_B+S_BS_C+S_CS_A\) and the squared-side sum in Lemma 3.2. Finite \(P\) has \(q_P\ne0\), while \(S^2>0\), so a nonzero determinant is exactly equivalent to \(P\) not lying on the circumcircle. The collinear case on the circumcircle agrees with Simson's theorem in R3. Substitution of \(O,H\) gives respectively midpoint coordinates of type \(0:1:1\) and pedal coordinates of type \(0:S_C:S_B\); the determinant of the orthic triangle is \(2S_AS_BS_C\), and in a right triangle exactly two feet coincide at the right-angle vertex.

**Proof: provisionally named project antipedal construction.** Draw through \(A,B,C\) the lines perpendicular to \(PA,PB,PC\), respectively. The perpendicular-direction criterion of R2 allows their homogeneous coefficients to be chosen as

\[
\begin{aligned}
\ell_a={}&(0,\ S_A(v+w)+S_Bv,\ S_A(v+w)+S_Cw),\\
\ell_b={}&(S_Au+S_B(u+w),\ 0,\ S_B(u+w)+S_Cw),\\
\ell_c={}&(S_Au+S_C(u+v),\ S_Bv+S_C(u+v),\ 0).
\end{aligned}
\]

For example, the first expression is obtained by applying the perpendicular transformation to the direction \((-(v+w),v,w)\) and then taking the cross product with \(A\); it therefore does not require the corresponding trace to be finite. The three vertices are given by

\[
A^{a}=\ell_b\times\ell_c,\qquad
B^{a}=\ell_c\times\ell_a,\qquad
C^{a}=\ell_a\times\ell_b
\]

Direct expansion and Lemma 3.2 give

\[
\det(\ell_a,\ell_b,\ell_c)=q_P\,S^2\,\Gamma(P),
\]

and

\[
\det(A^a,B^a,C^a)=q_P^2S^4\Gamma(P)^2.
\]

Thus, for finite nonvertex \(P\), the three lines are nonconcurrent and the projective antipedal triangle is nondegenerate if and only if \(P\) does not lie on the circumcircle. If \(\Gamma(P)=0\), the three lines have a common projective point and the construction stops. If the coordinate sum of a vertex is zero, only the projective triangle remains; it cannot be called a finite triangle. Substitution of \(P=O\) turns \(\ell_a,\ell_b,\ell_c\) into the circumcircle tangents at \(A,B,C\), respectively, and the three vertices into \(A',B',C'\). \(\square\)

**Special and degenerate cases.** An isosceles triangle adds mirror symmetry but does not alter the criteria. In an equilateral triangle, several derived triangles may coincide conditionally, but their construction definitions are not merged. In a right triangle, exactly one vertex of the tangential triangle lies at infinity; projective perspectivity at \(K\) still holds, while the finite tangential triangle is rejected. A finite \(P\) on the circumcircle makes the pedal points collinear and the nonvertex antipedal lines concurrent. Other points on a sideline are still governed by the same determinant and are not declared degenerate merely because a coordinate vanishes. Vertices and infinite \(P\) are not direct inputs to the ordinary antipedal construction. Whenever a subsequent layer requires a finite nondegenerate triangle, `B3-AX-10` requires a stopping check first, with no rescue by cancellation.

**Exercise B3-EX-12.** Let \(A=(0,0)\), \(B=(4,0)\), \(C=(0,3)\), and take \(P=O\). Decide whether the tangential triangle is projectively nondegenerate and whether it is finite, and write down its vertex at infinity.

**Solution.** Here \(A\) is the right angle, \(S_A=0\), and \(O\notin\Gamma^{-1}(0)\), so both the provisionally named project antipedal construction and the tangential triangle are projectively nondegenerate. The coordinate sums of the three vertices are \(2S_A,2S_B,2S_C\), and therefore only

\[
A'=-a^2:b^2:c^2=-25:9:16
\]

has coordinate sum zero. Thus \(A'\) is a direction at infinity and admits no affine normalization; \(B',C'\) remain finite.

### 5. B3-THM-13: Isogonal Conjugacy

```yaml
id: B3-THM-13
kind: THEOREM
status: ACTIVE
title_zh: 等角共轭的反射、对合与外接圆定理
title_en: Reflection, involution and circumcircle theorem for isogonal conjugacy
aliases: [等角共轭, isogonal conjugate]
sector: T05
definition: 三条塞瓦线关于相应内角平分线的反射共点及坐标／concurrence and coordinates of cevians reflected in internal angle bisectors
domain: 主对合域 xyz 非零；恰有一个坐标为零时另列射影扩展；顶点零三元组拒绝／principal involution domain xyz nonzero; one-zero-coordinate projective extension separate; zero triple at vertices rejected
degeneracy: 外接圆与无穷远线互换；边线扩展不对合；无穷远迹不作普通长度分比／circumcircle and line at infinity interchange; sideline extension is not an involution; infinite traces are not ordinary length ratios
sources: [B3-S01 §5.1–§5.2 printed 61–64 PDF 69–72 PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-47, FINITE_COMPUTED local B3-DM-47]
dependencies: [B3-AX-01, B3-AX-02, B3-AX-03, B3-AX-04, B3-AX-05, B3-AX-08, Lemma 3.2]
dedup_key: internal-bisector reflection of three cevian lines with quadratic barycentric product
verification: [B3-DM-47]
non_entailments: 不把边线扩展当作主对合；不把外接圆上的点规范化为有限共轭点／sideline extension is not the principal involution; no finite normalization on circumcircle exceptions
revision: R5-v0.1@2026-12-07
```

**Exact statement.** Let \(P=x:y:z\) with \(xyz\ne0\). Reflect \(AP,BP,CP\) in the internal angle bisectors at \(A,B,C\), respectively. The three reflected lines concur at

\[
P^*=\frac{a^2}{x}:\frac{b^2}{y}:\frac{c^2}{z}
     =a^2yz:b^2zx:c^2xy.
\]

The map \(P\mapsto P^*\) is an involution on this domain, and

\[
\sum P^*=\Gamma(P).
\]

Consequently \(P^*\) is a direction at infinity if and only if \(P\) lies on the circumcircle; applying the involution in reverse shows that the isogonal conjugate of a direction at infinity lies on the circumcircle. When exactly one coordinate is zero, the product formula gives the projective extension \(0:y:z\mapsto A\) and its cyclic forms. At a vertex, however, the original formula becomes the zero triple and must be rejected, and the extended map is no longer an involution.

**Proof.** Begin with reflection at \(A\). Take unit vectors \(e_b,e_c\) in the directions of \(AB,AC\), so that \(B=ce_b\) and \(C=be_c\) with \(A\) as origin. A direction vector of \(AP\) can be written as

\[
yB+zC=yc\,e_b+zb\,e_c.
\]

Reflection in the internal bisector interchanges \(e_b,e_c\), so the reflected direction is \(zb\,e_b+yc\,e_c\). On the other hand, the point \(X'=0:b^2z:c^2y\) gives the direction

\[
b^2zB+c^2yC=bc(zb\,e_b+yc\,e_c),
\]

which is the same. This derivation uses only direction vectors and remains valid even when the original or reflected trace has coordinate sum zero; no limit is taken. Hence the reflected line at \(A\) is \(AX'\), with equation

\[
c^2y\,Y-b^2z\,Z=0.
\]

Cyclic repetition gives the other two reflected lines. Substitution of \(P^*=a^2yz:b^2zx:c^2xy\) makes all three line equations identically true, so the lines concur at \(P^*\). Since \(xyz\ne0\), this triple is nonzero.

Now apply the conjugate a second time:

\[
(P^*)^*
=a^2(b^2zx)(c^2xy):b^2(c^2xy)(a^2yz):c^2(a^2yz)(b^2zx)
=x:y:z,
\]

where the last equality cancels the common factor \(a^2b^2c^2xyz\) in homogeneous coordinates. The coordinate-sum formula follows directly from the definition, and comparison with the circumcircle equation \(\Gamma=0\) gives the criterion for infinity. With exactly one zero coordinate, the product formula gives a vertex; with two zero coordinates, all three product terms vanish, so a vertex input is rejected and cannot be recovered by cancellation. \(\square\)

**Special and degenerate cases.** Isosceles and equilateral references do not weaken the direction proof, and conditional coincidences among \(G,K,O,H\) in an equilateral triangle do not erase the general conjugacy relation. A right triangle needs no tangent formula. A point \(P\) in the principal domain may lie on the line at infinity; then \(P^*\) lies on the circumcircle by involution and cannot be forced into a finite point. The sideline extension is used only for explicit projective calculations and does not rewrite the source's principal domain of points not on sidelines.

**Exercise B3-EX-13.** In the right triangle with \(a=5,b=3,c=4\), take \(P=1:2:3\). Find \(P^*\), decide whether it is finite, and explain why the extended image of \(Q=0:2:3\) is not a counterexample.

**Solution.** The product formula gives

\[
P^*=25\cdot2\cdot3:9\cdot3\cdot1:16\cdot1\cdot2=150:27:32.
\]

Its coordinate sum is \(209=\Gamma(P)\), so it is finite. The projective extension sends \(Q\) to \(A=1:0:0\), but substitution of that vertex again produces the zero triple. This is precisely why the extension domain is not part of the principal involution domain, rather than a counterexample to the involution theorem.

### 6. B3-THM-14: Isotomic Conjugacy

```yaml
id: B3-THM-14
kind: THEOREM
status: ACTIVE
title_zh: 等截共轭的中点反射、对合与 Steiner 接口
title_en: Midpoint reflection, involution and Steiner interface for isotomic conjugacy
aliases: [等截共轭, isotomic conjugate]
sector: T05
definition: 三个边线迹关于相应边中点的反射共点及坐标／concurrence and coordinates of sideline traces reflected in side midpoints
domain: 主对合域 xyz 非零；边线射影扩展另列；无穷远迹按射影中点反射处理／principal involution domain xyz nonzero; sideline projective extension separate; infinite traces use projective midpoint reflection
degeneracy: 输出坐标和为 xy+yz+zx；无穷远线与 Steiner 外接椭圆互换；顶点零三元组拒绝／output sum is xy+yz+zx; line at infinity and Steiner circumellipse interchange; vertex zero triples rejected
sources: [B3-S01 §3.3 and §11.3.1 printed 31 and 133 PDF 39 and 141 PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-48, FINITE_COMPUTED local B3-DM-48]
dependencies: [B3-AX-01, B3-AX-03, B3-AX-04, B3-AX-05, B3-AX-08, B3-THM-08, B3-THM-09, Lemma 3.1]
dedup_key: midpoint-reflected cevian traces with reciprocal barycentric product
verification: [B3-DM-48]
non_entailments: 不把 Steiner 接口扩张为任意圆锥曲线分类；不把边线扩展当作主对合／no arbitrary conic classification from the Steiner interface; sideline extension is not the principal involution
revision: R5-v0.1@2026-12-07
```

**Exact statement.** Let \(P=x:y:z\) with \(xyz\ne0\). Reflect the three cevian traces in the midpoints of their corresponding sides. The three reflected traces are those of

\[
P^\bullet=\frac1x:\frac1y:\frac1z=yz:zx:xy
\]

so the three corresponding connecting lines concur at \(P^\bullet\). The map is an involution on the principal domain, and

\[
\sum P^\bullet=xy+yz+zx.
\]

Thus \(P^\bullet\) is a direction at infinity if and only if \(P\) lies on the Steiner circumellipse

\[
\mathcal E_S:xy+yz+zx=0
\]

Applying the involution in reverse shows that the line at infinity is mapped into \(\mathcal E_S\) by isotomic conjugacy. The product extension with exactly one zero coordinate is the same as in the isogonal case; vertices still give zero triples and are rejected.

**Proof.** On the sideline \(BC\), the projective reflection of \(0:y:z\) in the midpoint \(0:1:1\) is \(0:z:y\). If the point is finite, normalization followed by midpoint reflection gives this formula immediately. If \(y+z=0\), the point is a direction at infinity; the projective extension of midpoint reflection to the line fixes the point at infinity, and after interchange \(z+y=0\) still holds. Thus the same formula is valid without speaking of an “infinite finite length.” The three reflected traces can be read directly from \(P^\bullet=yz:zx:xy\) as

\[
0:zx:xy=0:z:y,\qquad
yz:0:xy=z:0:x,\qquad
yz:zx:0=y:x:0.
\]

By Lemma 3.1, the corresponding three lines concur at \(P^\bullet\). Applying the product formula again gives

\[
(P^\bullet)^\bullet=(zx)(xy):(xy)(yz):(yz)(zx)=x:y:z,
\]

because the common factor \(xyz\) can be cancelled. The coordinate-sum formula and Steiner criterion follow. Evaluating the ellipse quadratic at \(P^\bullet\) also gives

\[
(yz)(zx)+(zx)(xy)+(xy)(yz)=xyz(x+y+z),
\]

an explicit substitution proof that the line at infinity maps into \(\mathcal E_S\). The sideline extension and vertex rejection are exactly parallel to the isogonal card. \(\square\)

**Special and degenerate cases.** Isosceles, equilateral and right triangles do not change the coordinate formula. The R4 coordinates of the Gergonne and Nagel points are reciprocal, so the two points are isotomic conjugates. This is an application of the general coordinate relation and does not merge two distinct contact constructions. The Steiner circumellipse appears only as the quadratic interface of this card; foci, general tangents and envelopes are outside its scope.

**Exercise B3-EX-14.** Using \(Ge=6:2:3\) and \(Na=1:3:2\), obtained in R4 for \(A=(0,0)\), \(B=(4,0)\), \(C=(0,3)\), verify that the two points are isotomic conjugates and decide whether their conjugates are finite.

**Solution.** By the product formula,

\[
Ge^\bullet=2\cdot3:3\cdot6:6\cdot2=6:18:12=1:3:2=Na.
\]

Involution gives \(Na^\bullet=Ge\). The coordinate sums are respectively \(11\) and \(6\), both nonzero, so both points are finite; moreover \(6\cdot2+2\cdot3+3\cdot6=36\ne0\), agreeing with the output-coordinate-sum criterion.

### 7. B3-THM-15: The Two Brocard Points and the Brocard Angle

```yaml
id: B3-THM-15
kind: THEOREM
status: ACTIVE
title_zh: Brocard 点的圆构造、等角关系与角度公式
title_en: Circle construction, isogonal relation and angle formula for the Brocard points
aliases: [Brocard 点, Brocard 角, Brocard points, Brocard angle]
sector: T02
definition: 三个定向切弦圆的公共点及其反向对应点／common point of three oriented tangent-chord circles and its reverse counterpart
domain: 非退化三角形；正向圆构造与反向等角构造分别记录／nondegenerate triangle; forward circle construction and reverse isogonal construction recorded separately
degeneracy: 等边时两个 Brocard 点条件重合于 G；不退化为顶点或无穷远点／equilateral conditional coincidence at G; no vertex or infinite degeneration
sources: [B3-S01 §6.4 printed 83–84 PDF 91–92 PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-49, FINITE_COMPUTED local B3-DM-49]
dependencies: [B3-AX-01, B3-AX-02, B3-AX-03, B3-AX-05, B3-THM-13, Lemma 3.2, Lemma 3.3]
dedup_key: forward and reverse tangent-chord circle concurrence with reciprocal squared-side trilinears
verification: [B3-DM-49]
non_entailments: 不把等边重合合并正向与反向构造；不引入第三 Brocard 点或 ETC 后续编号／equilateral coincidence does not merge forward and reverse constructions; no third Brocard point or later ETC identifiers
revision: R5-v0.1@2026-12-07
```

**Exact statement.** For a variable point \(X=x:y:z\), retain \(\Gamma(X)=a^2yz+b^2zx+c^2xy\) and \(q_X=x+y+z\). Consider the three circles passing respectively through \(A,B\) and tangent at \(A\) to \(AC\); through \(B,C\) and tangent at \(B\) to \(BA\); and through \(C,A\) and tangent at \(C\) to \(CB\). Apart from the oriented vertex configurations, they concur at the positive Brocard point

\[
\Omega_+=\frac1{c^2}:\frac1{a^2}:\frac1{b^2}.
\]

The reverse Brocard point is defined by

\[
\Omega_-=\frac1{b^2}:\frac1{c^2}:\frac1{a^2},
\]

and \(\Omega_-=\Omega_+^*\), \(\Omega_+=\Omega_-^*\). The six corresponding angles have equal magnitudes:

\[
\angle AB\Omega_+=\angle BC\Omega_+=\angle CA\Omega_+
=\angle BA\Omega_-=\angle CB\Omega_-=\angle AC\Omega_-=\omega,
\]

and the Brocard angle \(\omega\) satisfies

\[
\cot\omega=\frac{S_A+a^2}{S}
=\frac{a^2+b^2+c^2}{2S}
=\frac{S_A+S_B+S_C}{S}.
\]

**Proof: circles and concurrence.** The first circle has equation

\[
\mathcal C_{AAB}:\Gamma(X)-b^2zq_X=0.
\]

Indeed, a circle through \(A,B\) can be written as \(\Gamma-rzq_X=0\). Setting \(y=0\) gives \(z((b^2-r)x-rz)\); tangency at \(A\) requires this to be \(-b^2z^2\), so \(r=b^2\). Cyclic repetition gives

\[
\mathcal C_{BBC}:\Gamma(X)-c^2xq_X=0,\qquad
\mathcal C_{CCA}:\Gamma(X)-a^2yq_X=0.
\]

For \(\Omega_+\), direct calculation gives \(\Gamma(\Omega_+)=q_{\Omega_+}\). When substituted into the three equations, the subtracted terms are respectively

\[
b^2\frac1{b^2}q_{\Omega_+},\qquad
c^2\frac1{c^2}q_{\Omega_+},\qquad
a^2\frac1{a^2}q_{\Omega_+},
\]

so all three expressions vanish. The first two circles already meet at \(B\) and \(\Omega_+\), while the third circle does not pass through \(B\). Hence their common point is \(\Omega_+\), with no third unregistered common intersection.

**Proof: isogonal relation and angle.** The tangent-chord theorem applied to the first circle says that the angle between the tangent \(AC\) and chord \(A\Omega_+\) equals \(\angle AB\Omega_+\); cyclic application to the other two circles gives equality of the three positive angles. The reverse point is obtained by isogonal conjugacy. Reflection in the internal bisectors preserves angle magnitudes and reverses orientation, so the three reverse angles have the same value \(\omega\). Substitution into `B3-THM-13` immediately verifies

\[
\Omega_+^*=a^2\frac1{a^2}\frac1{b^2}:b^2\frac1{b^2}\frac1{c^2}:c^2\frac1{c^2}\frac1{a^2}
=\Omega_-.
\]

Finally, compute the angle. With \(A\) as origin, retain the unit vectors \(e_b,e_c\). A direction of \(A\Omega_+\) is \(yc e_b+zb e_c\), where \(y=1/a^2,z=1/b^2\). From

\[
e_b\cdot e_c=\frac{S_A}{bc},\qquad |e_b\times e_c|=\frac{S}{bc},
\]

the angle \(\omega\) between this direction and \(AC\) satisfies

\[
\cot\omega
=\frac{yS_A/b+zb}{yS/b}
=\frac{yS_A+zb^2}{yS}
=\frac{S_A+a^2}{S}.
\]

The identities \(2S_A=b^2+c^2-a^2\) and \(S_A+S_B+S_C=(a^2+b^2+c^2)/2\) complete the simplification. Both points have positive coordinates and positive coordinate sums, so both are interior points and the ordinary angle calculation above requires no square-root branch choice. \(\square\)

**Special and degenerate cases.** In an isosceles triangle, the two points are mirror images across the symmetry axis and the formulas are unchanged. In an equilateral triangle, \(a=b=c\), so \(\Omega_+=\Omega_-=G\), and \(\cot\omega=\sqrt3\), namely \(\omega=\pi/6\). This is a conditional coincidence of the positive and reverse constructions, not a reason to delete either oriented definition. A right triangle requires no separate formula. In a degenerate triangle, both the tangent-chord circle configuration and the positive area \(S>0\) fail.

**Exercise B3-EX-15.** For the right triangle with \(a=5,b=3,c=4\), find homogeneous coordinates of the two Brocard points and \(\cot\omega\).

**Solution.** Multiplying by \(a^2b^2c^2=3600\) gives

\[
\Omega_+=225:144:400,\qquad \Omega_-=400:225:144.
\]

Moreover,

\[
\cot\omega=\frac{25+9+16}{2\cdot12}=\frac{25}{12}.
\]

The isogonal formula can be checked directly: \(25\cdot144\cdot400:9\cdot400\cdot225:16\cdot225\cdot144\) differs from \(\Omega_-\) only by a common positive factor.

### 8. B3-THM-16: The Brocard Circle and Brocard Axis

```yaml
id: B3-THM-16
kind: THEOREM
status: ACTIVE
title_zh: Brocard 圆的直径方程与 Brocard 轴
title_en: Diameter equation of the Brocard circle and the Brocard axis
aliases: [Brocard 圆, Brocard 轴, Brocard circle, Brocard axis]
sector: T02
definition: 以 OK 为直径的圆及其圆心连线轴／circle with diameter OK and the axis joining its defining centers
domain: 非退化三角形；非等边时 OK 为通常线段和唯一直线／nondegenerate triangle; in the non-equilateral case OK is an ordinary segment and determines a unique line
degeneracy: 等边时圆退化为点圆且轴不唯一；轴方程成为恒等零式／equilateral point circle and nonunique axis; axis equation becomes identically zero
sources: [B3-S01 §6.4 exercise 2 and §11.3.4 definition sentence printed 84 and 134 PDF 92 and 142 PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-50, FINITE_COMPUTED local B3-DM-50]
dependencies: [B3-AX-01, B3-AX-02, B3-AX-03, B3-AX-04, B3-AX-05, B3-THM-10, B3-THM-15, Lemma 3.2, Lemma 3.3]
dedup_key: OK-diameter circle and OK-line with squared-side linear forms
verification: [B3-DM-50]
non_entailments: 不在等边时任意选择 Brocard 轴；不把点圆称为通常圆／no arbitrary Brocard axis in the equilateral case; a point circle is not called an ordinary circle
revision: R5-v0.1@2026-12-07
```

**Exact statement.** Let

\[
Q=a^2+b^2+c^2,\qquad \lambda=\frac{a^2b^2c^2}{Q},
\]

and define, for a variable point \(X=x:y:z\),

\[
L(X)=\frac{x}{a^2}+\frac{y}{b^2}+\frac{z}{c^2}.
\]

Then the equation

\[
\mathcal C_B:\Gamma(X)-\lambda q_XL(X)=0
\]

is the circle with diameter \(OK\), and it passes through \(O,K,\Omega_+,\Omega_-\). In the non-equilateral case, the Brocard axis is the line \(OK\), with equation

\[
\mathscr B:\frac{b^2-c^2}{a^2}x+
\frac{c^2-a^2}{b^2}y+
\frac{a^2-b^2}{c^2}z=0.
\]

In the equilateral case, \(\mathcal C_B\) degenerates to the point circle \(O=K=G\), and all three coefficients of the axis equation vanish, so it cannot define a line.

**Proof: circle equation and diameter.** For a finite Cartesian point \(X\), let \(\bar L(X)=L(P)/q_P\), where \(P\) is any corresponding homogeneous barycentric representative. By Lemma 3.2, \(\mathcal C_B\) is equivalent to

\[
R^2-OX^2-\lambda\bar L(X)=0.
\]

Direct expansion using the representatives of \(O,K\) and the vertex-distance identities gives the affine linear identity

\[
\lambda(\bar L(X)-\bar L(Y))=(O-K)\cdot(X-Y),
\]

together with \(R^2=\lambda\bar L(O)\). The original equation therefore becomes

\[
|X-O|^2+(O-K)\cdot(X-O)=0,
\]

namely

\[
(X-O)\cdot(X-K)=0.
\]

This is precisely the equation of the circle with diameter \(OK\); when \(O\ne K\), its radius is \(|OK|/2\) and its center is \((O+K)/2\).

**Proof: four points and the axis.** For \(K\), \(q_K=Q\), \(L(K)=3\) and \(\Gamma(K)=3a^2b^2c^2\), so the circle equation holds. For \(O\),

\[
q_O=2S^2,\qquad L(O)=S_A+S_B+S_C=\frac Q2,
\]

\[
\Gamma(O)=a^2b^2c^2(S_AS_B+S_BS_C+S_CS_A)=a^2b^2c^2S^2,
\]

and substitution again gives zero. For \(\Omega_\pm\), \(\Gamma(\Omega_\pm)=q_{\Omega_\pm}\) and \(\lambda L(\Omega_\pm)=1\), so direct substitution gives the circle equation. The diameter form provides another check: evaluate \((\Omega_\pm-O)\cdot(\Omega_\pm-K)\) separately.

The linear expression of the axis clearly vanishes at \(K\); at \(O\) it becomes

\[
(b^2-c^2)S_A+(c^2-a^2)S_B+(a^2-b^2)S_C=0,
\]

which follows by expanding \(a^2=S_B+S_C\) and its cyclic identities. Thus the line determined by this linear expression passes through \(O,K\). In the non-equilateral case, the three coefficients are not all zero, and \(O\ne K\): if \(O=K\), comparison of the two representatives gives \(S_A=S_B=S_C\), namely \(b^2+c^2-a^2=c^2+a^2-b^2=a^2+b^2-c^2\), and hence \(a^2=b^2=c^2\), a contradiction. The line is therefore unique and is precisely \(OK\). This coordinate comparison remains valid in a right triangle. \(\square\)

**Special and degenerate cases.** In a non-equilateral isosceles triangle, the Brocard axis is the symmetry axis and the circle remains an ordinary circle. In a right triangle, the representatives of \(O,K\) are both finite and distinct, with no additional exception. In an equilateral triangle, \(O=K=G\), both Brocard points also equal \(G\), and the diameter equation degenerates to \(|X-G|^2=0\); its real point set contains only \(G\). The axis linear form is then \(0=0\), and must not be interpreted as the entire plane or as an arbitrarily chosen symmetry axis.

**Exercise B3-EX-16.** In the right triangle with \(a=5,b=3,c=4\), write down the Brocard axis equation and check it with \(O=0:1:1\) and \(K=25:9:16\).

**Solution.** The axis equation is

\[
-\frac7{25}x-y+z=0.
\]

Substitution of \(O\) gives \(-1+1=0\); substitution of \(K\) gives

\[
-\frac7{25}\cdot25-9+16=-7-9+16=0.
\]

The three coefficients are not all zero and \(O\ne K\), so this is the unique Brocard axis.

### 9. Homogeneous Kiepert Parameters and the Exception Decomposition

Following `B3-AX-09` in R2, define, for a nonzero homogeneous parameter \(u:v\),

\[
\begin{aligned}
A(u:v)&=(-a^2v:S_Cv+u:S_Bv+u),\\
B(u:v)&=(S_Cv+u:-b^2v:S_Av+u),\\
C(u:v)&=(S_Bv+u:S_Av+u:-c^2v).
\end{aligned}
\]

Write \(Q=a^2+b^2+c^2\). The determinant of the constructed triangle is

\[
D_K(u,v)=2u\left(u^2+Quv+3S^2v^2\right).
\]

Next let

\[
d_A=S_Av+u,\qquad d_B=S_Bv+u,\qquad d_C=S_Cv+u,
\]

and

\[
\widetilde K(u:v)=d_Bd_C:d_Cd_A:d_Ad_B.
\]

This product representative is equivalent, away from the endpoints, to

\[
K(t)=\frac1{S_A+t}:\frac1{S_B+t}:\frac1{S_C+t},\qquad t=\frac uv,
\]

but it also exposes zero denominators and zero triples hidden by the reciprocal expression. We check separately whether \(\widetilde K\) is zero, whether the three vertex connectors are defined, whether \(D_K\) is nonzero, and whether the coordinate sum of the perspector is nonzero. None of these checks can be replaced by any of the others.

### 10. B3-THM-17: Kiepert Construction, Perspectivity and Curve Interface

```yaml
id: B3-THM-17
kind: THEOREM
status: ACTIVE
title_zh: Kiepert 构造的透视、参数端点与曲线分类
title_en: Perspectivity, parameter endpoints and curve classification for the Kiepert construction
aliases: [Kiepert 三角形, Kiepert perspector, Kiepert hyperbola]
sector: T04
definition: 同向等腰构造三角形的连线共点、齐次 perspector 和二次轨迹／line concurrence, homogeneous perspector and quadratic locus for uniformly oriented isosceles constructions
domain: 非零零参数 u:v；分别检查 K 代表元、连线、D_K 和坐标和；非退化透视另需 D_K 非零／nonzero homogeneous parameters; representative, connectors, D_K and coordinate sum checked separately; nondegenerate perspectivity additionally requires nonzero D_K
degeneracy: u=0 给高线共点而非非退化三角形；v=0 给中点三角形；等腰曲线分裂，等边曲线恒等零／u=0 gives altitude concurrence without a nondegenerate triangle; v=0 gives the medial triangle; isosceles curve splits and equilateral curve is identically zero
sources: [B3-S01 §3.5.2–§3.5.3 and §10.4.1 and §11.3.3 printed 35–37 and 122–123 and 133 PDF 43–45 and 130–131 and 141 PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-51, SYMBOLIC_CERTIFICATE B3-DM-52, FINITE_COMPUTED local B3-DM-52]
dependencies: [B3-AX-02, B3-AX-03, B3-AX-04, B3-AX-05, B3-AX-08, B3-AX-09, B3-AX-10, B3-THM-05, B3-THM-13, B3-THM-16, Lemma 3.1, Lemma 3.3]
dedup_key: Conway-Kiepert homogeneous construction with product perspector and quadratic circumconic
verification: [B3-DM-51, B3-DM-52]
non_entailments: 不把代数共点像全部称为非退化透视点；不在等腰或等边时声称非退化双曲线；不讨论高次曲线／algebraic concurrence image is not wholly called nondegenerate perspectivity; no nondegenerate hyperbola claim in isosceles or equilateral cases; no higher-degree curves
revision: R5-v0.1@2026-12-07
```

**Exact statement.** Using the notation of Section 9, the conclusions have four parts.

1. If \(\widetilde K(u:v)\ne0:0:0\), then all three vertex connectors are defined, and \(AA(u:v)\), \(BB(u:v)\), \(CC(u:v)\) concur at \(\widetilde K(u:v)\). If additionally \(D_K(u,v)\ne0\), the constructed triangle is nondegenerate, and only then is this point called a nondegenerate Kiepert perspector in this card. Its coordinate sum is

   \[
   \Sigma_K=3u^2+Quv+S^2v^2,
   \]

   so it is a direction at infinity if and only if \(\Sigma_K=0\).
2. The endpoint \(u=0\) gives concurrence of the three altitudes at \(H\), but \(D_K=0\) and all three constructed vertices lie on the line at infinity; it cannot be called a nondegenerate Kiepert triangle. The endpoint \(v=0\) gives the medial triangle and the finite perspector \(G\), with \(D_K=2u^3\ne0\).
3. Every nonzero \(\widetilde K\) satisfies the quadratic equation

   \[
   \mathcal H_K:(b^2-c^2)yz+(c^2-a^2)zx+(a^2-b^2)xy=0.
   \]

   In the non-equilateral case, this curve is also the quadratic image of the Brocard axis under isogonal conjugacy.
4. When the three side lengths are pairwise distinct, \(\mathcal H_K\) is a nondegenerate rectangular hyperbola through \(A,B,C,G,H\), and the image of the homogeneous quadratic parametrization covers the entire real projective curve; nondegenerate geometric perspectivity still excludes the parameters with \(D_K=0\). In a non-equilateral isosceles triangle, the curve splits into a symmetry axis and a sideline, while the parameter image lies on the symmetry axis; the other sideline cannot be counted as part of that parameter image. In an equilateral triangle, the equation is identically zero, whereas every legitimate parameter representative is \(G\); the curve is therefore never called the whole plane or a nondegenerate hyperbola.

**Proof: concurrence, connectors and coordinate sum.** The traces of the three constructed vertices on the sidelines are respectively

\[
0:d_C:d_B,\qquad d_C:0:d_A,\qquad d_B:d_A:0.
\]

By Lemma 3.1, if the connectors are defined, they concur at \(\widetilde K=d_Bd_C:d_Cd_A:d_Ad_B\). The product triple is zero if and only if at least two of \(d_A,d_B,d_C\) vanish simultaneously, so the nonzero hypothesis guarantees that at most one denominator vanishes.

The connectors themselves must also be shown to exist. For example, \(A(u:v)=A\) would require its last two coordinates to vanish simultaneously, namely \(d_C=d_B=0\), which has been excluded; the other two vertices follow cyclically. Thus a nonzero \(\widetilde K\) also guarantees that all three connectors are defined. Adding the three product coordinates and using \(S_AS_B+S_BS_C+S_CS_A=S^2\) together with \(S_B+S_C=a^2\) and its cyclic identities gives \(\Sigma_K\). The equivalence between \(D_K\ne0\) and a nondegenerate triangle was proved generally in R2 and is not rederived here.

**Proof: endpoints.** When \(u=0\), the three constructed vertices are

\[
-a^2:S_C:S_B,\qquad S_C:-b^2:S_A,\qquad S_B:S_A:-c^2,
\]

respectively the directions at infinity of the three altitudes. Since \(\widetilde K=S_BS_C:S_CS_A:S_AS_B=H\), only altitude concurrence remains. When \(v=0\), the vertices are \(0:1:1\), \(1:0:1\), \(1:1:0\), while \(\widetilde K=u^2:u^2:u^2=G\), giving ordinary medial perspectivity.

**Proof: quadratic image.** Substitution of \(\widetilde K\) into \(\mathcal H_K\), followed by expansion using the Conway sums, gives zero. Conversely, for any line

\[
\ell:\alpha x+\beta y+\gamma z=0,
\]

if \(P\) lies on \(\ell\) and \(Q=P^*\) belongs to the principal isogonal domain, applying the involution relation \(P=Q^*\) to \(Q\) gives

\[
a^2\alpha yz+b^2\beta zx+c^2\gamma xy=0
\]

as an equation for \(Q=x:y:z\). In the non-equilateral case, take the Brocard axis coefficients

\[
\alpha=\frac{b^2-c^2}{a^2},\qquad
\beta=\frac{c^2-a^2}{b^2},\qquad
\gamma=\frac{a^2-b^2}{c^2},
\]

to obtain precisely \(\mathcal H_K\). Sideline and vertex exceptions remain governed by `B3-THM-13`; this substitution is not described as an exception-free bijection on all sideline points.

**Proof: curve classification.** For a finite parameter \(t=u/v\), write \(\widetilde K\) in matrix form as

\[
\widetilde K(t)=
\begin{pmatrix}
S_BS_C+a^2t+t^2\\
S_CS_A+b^2t+t^2\\
S_AS_B+c^2t+t^2
\end{pmatrix}
=M\begin{pmatrix}1\\t\\t^2\end{pmatrix},
\]

where

\[
M=\begin{pmatrix}
S_BS_C&a^2&1\\
S_CS_A&b^2&1\\
S_AS_B&c^2&1
\end{pmatrix},
\qquad \det M=(a^2-b^2)(a^2-c^2)(b^2-c^2).
\]

When the three side lengths are pairwise distinct, \(M\) is invertible. The real projective Veronese image \((1:t:t^2)\), together with \((0:0:1)\) at \(t=\infty\), is precisely the nondegenerate conic \(\xi_1^2=\xi_0\xi_2\); its image under the invertible matrix still covers a nondegenerate real projective conic. Substitution has already identified that conic as \(\mathcal H_K\). This proves coverage by the algebraic parameter image and does not remove the geometric perspectivity exclusion \(D_K=0\).

The determinant of the curve matrix is

\[
\frac{(b^2-c^2)(c^2-a^2)(a^2-b^2)}4,
\]

so the curve is nondegenerate when the three side lengths are pairwise distinct. It passes through the three vertices by direct substitution; it passes through \(G\) at \(v=0\) and through \(H\) at \(u=0\). On the line at infinity, set \(z=-x-y\) and \(m=y/x\) to obtain

\[
p m^2+(p+q-r)m+q=0,
\]

where \(p=b^2-c^2,q=c^2-a^2,r=a^2-b^2\). Its discriminant is

\[
\Delta_\infty=(p+q-r)^2-4pq
=2\big((a^2-b^2)^2+(b^2-c^2)^2+(c^2-a^2)^2\big),
\]

which is positive in the non-equilateral case, giving two distinct real directions at infinity. If the two directions are written as \((1,m_i,-1-m_i)\), the root-coefficient relations give

\[
S_A+S_Bm_1m_2+S_C(1+m_1)(1+m_2)
=\frac{pS_A+qS_B+rS_C}{p}=0.
\]

By the perpendicular-direction criterion of R2, the two asymptotic directions are perpendicular, so the nondegenerate curve is a rectangular hyperbola.

If \(b=c\), then \(p=0,q=-r\), and the curve becomes

\[
\mathcal H_K:q\,x(z-y)=0.
\]

At the same time, the second and third parameter coordinates are equal, so the parameter image lies only on the symmetry axis \(y=z\); the sideline \(x=0\) is not a component of that parameter image. The other isosceles cases follow cyclically. In the equilateral case, \(p=q=r=0\) and \(d_A=d_B=d_C\), so every nonzero \(\widetilde K\) reduces to \(G\). \(\square\)

**Special and degenerate cases.** In an isosceles triangle, parameters for which two \(d\)'s vanish simultaneously must also be checked. Then \(\widetilde K\) is the zero triple and at least one vertex connector is nonunique, so the input must be rejected. A right triangle does not affect the homogeneous parameter or determinant proof, and \(\tan(\pi/2)\) cannot replace an endpoint. The conditions \(D_K=0\), \(\widetilde K=0\) and \(\Sigma_K=0\) mean respectively degeneration of the constructed triangle, failure of the concurrence representative, and a perspector at infinity; none can substitute for another. Higher-degree curves are outside this card.

**Exercise B3-EX-17.** For an equilateral triangle of side length \(a\), determine every legitimate \(\widetilde K(t)\), and identify separately the parameters with \(\widetilde K=0\) and with \(D_K=0\). Explain why \(\mathcal H_K\) cannot be regarded as a whole-plane locus.

**Solution.** Here \(S_A=S_B=S_C=a^2/2\), so

\[
\widetilde K(t)=(t+a^2/2)^2:(t+a^2/2)^2:(t+a^2/2)^2.
\]

When \(t\ne-a^2/2\), this is \(G\), and the endpoint \(t=\infty\) also gives \(G\); when \(t=-a^2/2\), the original product is the zero triple and is rejected. On the other hand,

\[
D_K(t,1)=2t\left(t^2+3a^2t+\frac94a^4\right)
=2t\left(t+\frac32a^2\right)^2,
\]

so the constructed triangle degenerates at \(t=0\) and \(t=-3a^2/2\). These parameters differ from the zero-triple parameter. Finally, all three coefficients of \(\mathcal H_K\) vanish, and the equation has no geometric meaning as a curve. The only legitimate parameter representative is \(G\); the identity cannot imply that every point of the plane is a perspector.

### 11. Ledger of Special Triangles and Degeneracies

| Card | Isosceles | Equilateral | Right | Sideline / infinity / parameter exceptions |
|---|---|---|---|---|
| `B3-THM-12` | Mirror symmetry does not change the determinant | Conditional coincidences do not merge constructions | One tangential vertex is infinite; the orthic triangle degenerates | The circumcircle controls pedal and antipedal degeneracy; vertices and ordinary infinite antipedal inputs are rejected |
| `B3-THM-13` | Reflection formula unchanged | Conjugate pairs may coincide conditionally | No tangent used | Circumcircle and line at infinity interchange; the sideline extension is not an involution; vertex zero triples are rejected |
| `B3-THM-14` | Midpoint-reflection formula unchanged | \(Ge,Na,G\) may coincide conditionally | Formula unchanged | The Steiner ellipse controls infinite outputs; vertices are rejected |
| `B3-THM-15` | The two points are mirrors across the symmetry axis | \(\Omega_+=\Omega_-=G\), \(\omega=\pi/6\) | Angle formula unchanged | Every nondegenerate reference gives finite interior points; a degenerate reference is rejected |
| `B3-THM-16` | The axis is the symmetry axis and the circle is nondegenerate | Point circle; the axis is nonunique and its equation is identically zero | \(O\ne K\), and the axis is unique | A point circle is not called an ordinary circle, and no axis is chosen arbitrarily |
| `B3-THM-17` | The curve splits, and the parameter image lies only on one symmetry-axis branch | The parameter image is only \(G\), and the curve is identically zero | Homogeneous parameters use no tangent | \(u=0\), \(v=0\), \(D_K=0\), zero triples and \(\Sigma_K=0\) are separate cases |

### 12. Verification Interfaces and the Stopping Line of This Round

Verification continues with `B3-DM-45—52`: `45` checks derived coordinates and perspectivity; `46` checks independent pedal/antipedal constructions and rejections; `47` checks isogonal conjugacy; `48` checks isotomic conjugacy; `49` checks the Brocard points; `50` checks the Brocard circle and axis; `51` checks Kiepert concurrence and parameter exceptions; and `52` checks the conic, its classification and independent finite instances. Programs provide only `SYMBOLIC_CERTIFICATE` and `FINITE_COMPUTED local`; the general proofs remain those in this file.

This round adds only *Core Theorems III* and the R5 verification layer. It rewrites no historical R1—R4 conclusion, adds no corpus, creates no R7 object card and develops no R6 method catalogue. The six-card dependency graph is acyclic, and the antipedal name retains its provisional project status. After actual extraction and re-verification, the round stops: no L1/L2/L3/L4 rating is awarded, and R6 does not begin automatically.
