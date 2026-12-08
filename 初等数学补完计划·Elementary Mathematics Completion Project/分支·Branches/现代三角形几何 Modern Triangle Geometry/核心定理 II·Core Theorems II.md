# B3《核心定理 II：坐标中心与经典关系》v0.1

**轮次：R4｜状态：四张正式定理卡｜语言：中文在前，英文完整同步**

## 中文版

### 1. 范围、证据与停止线

本轮执行[《施工规划》](施工规划·Construction%20Plan.md)的 R4，建立经典中心坐标台账、中心函数审读规则，以及 Gergonne、Nagel、Lemoine 和 Feuerbach 共四张正式定理卡，续编为 `B3-THM-08—11`。所有卡片遵守[《语料冻结与卡片规范》](语料冻结与卡片规范·Corpus%20Freeze%20and%20Card%20Schemas.md)，并调用[《公理与定义》](公理与定义·Axioms%20and%20Definitions.md)和[《核心定理 I》](核心定理%20I·Core%20Theorems%20I.md)已经建立的接口。

四张卡均给出 `PROVED_HERE` 的一般证明。坐标台账是本轮前置引理，不是 R7 对象卡；来源用于核对待证命题、术语、坐标形式和页码，不代替项目内证明。Lemoine 卡直接从角平分线反射证明 symmedian 分比，不提前使用 R5 的等角共轭。Feuerbach 卡同时证明九点圆与内切圆的内切关系、与三个旁切圆的外切关系，并显式处理等边时内切圆与九点圆重合的退化。

本轮不创建对象卡、方法卡或问题卡，不展开派生三角形、共轭、Brocard／Kiepert 正文，不启动 ETC 全库抓取，也不授予 L1／L2／L3／L4。正文层与验证层通过后停止，是否进入 R5 由用户另行授权。

### 2. 来源核读与依赖图

以下来源均为 `B3-S01`：Paul Yiu，*Introduction to the Geometry of the Triangle*，Version 13.0411，April 2013。PDF 与 R1—R3 相同，SHA256 为 `3fd970c3a7cabb180fd187df466f7463164e7a1746aae28e646eaaaaa20215fa`。只有实际核读的下表段落记为 `PASSAGES`。

| 用途 | 来源段落 | 印刷页 | PDF 页序 | 本轮核读内容与限制 |
|---|---|---:|---:|---|
| O、H、N 坐标 | §3.4.1 | 33 | 41 | Conway 量、外心与垂心坐标、九点中心练习答案 |
| Spieker 中心 | §1.2.2 练习 5、§7.3.3 | 9、94 | 17、102 | 中点三角形内心定义及坐标；不采用同页其他根圆断言 |
| `B3-THM-08` | §3.2.2 | 29–30 | 37–38 | 内切圆切点、Gergonne 共点与坐标 |
| `B3-THM-09` | §3.2.2 | 30 | 38 | 对应旁切圆切点、Nagel 共点与坐标 |
| `B3-THM-10` | §5.1、§5.1.1、§4.6.2 | 59、61–62 | 67、69–70 | Lemoine 垂足重心定理及 symmedian 名称、坐标；不纳入一般等角共轭理论 |
| `B3-THM-11` | §6.2–§6.3、§6.4 练习 3 | 77–79、90 | 85–87、98 | 根轴证明路线、Feuerbach 陈述及圆心距证明提示 |

Yiu 的 §3.5.5 标题 “Nagel’s Theorem” 是另一个等角线共点命题，不是本卡所证的 Nagel 点定义；本轮没有混用这两个名称。Feuerbach 来源坐标式在等边三角形上给出零三元组，分母式公切线也出现零分母，因此本项目改用圆心距证明作主证明，并把等边重合单列为结论的一部分。

依赖关系如下，箭头表示“证明中直接调用”；引理编号均指本文件，没有未声明的回指或循环。

\[
B3\text{-}AX\text{-}01,B3\text{-}AX\text{-}03,B3\text{-}AX\text{-}05,
B3\text{-}THM\text{-}01
\longrightarrow B3\text{-}THM\text{-}08,B3\text{-}THM\text{-}09,
\]

\[
B3\text{-}AX\text{-}01,B3\text{-}AX\text{-}02,B3\text{-}AX\text{-}03,
B3\text{-}AX\text{-}08,B3\text{-}THM\text{-}01
\longrightarrow B3\text{-}THM\text{-}10,
\]

\[
B3\text{-}AX\text{-}01,B3\text{-}AX\text{-}02,B3\text{-}AX\text{-}03,
B3\text{-}THM\text{-}06
\longrightarrow B3\text{-}THM\text{-}11.
\]

### 3. 经典中心坐标与中心函数审读

**引理 3.1｜经典中心坐标台账｜`PROVED_HERE`。** 令 \(\sigma=(a+b+c)/2\)，并沿用 R2 的 \(S_A,S_B,S_C,S\)。下列坐标均按齐次重心坐标理解；Feuerbach 点一行只适用于非等边三角形。

| 中心 | 齐次重心坐标 | 坐标和／定义域 | 项目内依据 |
|---|---|---|---|
| 重心 \(G\) | \(1:1:1\) | \(3\) | 三个中点的仿射平均 |
| 内心 \(I\) | \(a:b:c\) | \(2\sigma\) | 三线坐标 \(1:1:1\) 经 R2 换算 |
| 外心 \(O\) | \(a^2S_A:b^2S_B:c^2S_C\) | \(2S^2\) | 下述外心原点代入 |
| 垂心 \(H\) | \(S_BS_C:S_CS_A:S_AS_B\) | \(S^2\) | R3 的 \(H-O=(A-O)+(B-O)+(C-O)\) |
| 九点中心 \(N\) | \(S^2+S_BS_C:S^2+S_CS_A:S^2+S_AS_B\) | \(4S^2\) | \(N=(O+H)/2\) |
| Spieker 中心 \(Sp\) | \(b+c:c+a:a+b\) | \(4\sigma\) | 中点三角形的内心 |
| Gergonne 点 \(Ge\) | \(1/(\sigma-a):1/(\sigma-b):1/(\sigma-c)\) | 正；严格三角不等式 | 第 4 节 |
| Nagel 点 \(Na\) | \(\sigma-a:\sigma-b:\sigma-c\) | \(\sigma\) | 第 5 节 |
| Lemoine 点 \(K\) | \(a^2:b^2:c^2\) | \(a^2+b^2+c^2\) | 第 6 节 |
| Feuerbach 点 \(F\) | \((\sigma-a)(b-c)^2:(\sigma-b)(c-a)^2:(\sigma-c)(a-b)^2\) | 非等边时为正；等边为零三元组 | 第 8 节 |

**证明。** \(G\) 与 \(I\) 的两行分别由仿射平均和 R2 三线换算直接得到。对 \(O,H\)，取外心为向量原点，令顶点位置向量为 \(\mathbf a,\mathbf b,\mathbf c\)，则 \(|\mathbf a|=|\mathbf b|=|\mathbf c|=R\)，且

\[
2\mathbf b\cdot\mathbf c=2R^2-a^2,\qquad
2\mathbf c\cdot\mathbf a=2R^2-b^2,\qquad
2\mathbf a\cdot\mathbf b=2R^2-c^2.
\]

把表中 \(O\) 的坐标和 \(2S^2\) 与 \(H\) 的坐标和 \(S^2\) 用于仿射规范化，逐项展开即分别得到零向量和 \(\mathbf h=\mathbf a+\mathbf b+\mathbf c\)；后者正是 R3 证明的垂心。再由同一坐标原点下的 \(N=(O+H)/2\)，以及

\[
a^2S_A+S_BS_C=S^2
\]

及其循环式，得到表中 \(N\) 的坐标。

令 \(D,E,F\) 分别为 \(BC,CA,AB\) 的中点。中点三角形 \(DEF\) 的三边长为 \(a/2,b/2,c/2\)，其内心为

\[
Sp=\frac{aD+bE+cF}{a+b+c}.
\]

代入 \(D=(B+C)/2\)、\(E=(C+A)/2\)、\(F=(A+B)/2\)，对 \(A,B,C\) 的仿射系数分别为 \((b+c)/(4\sigma)\)、\((c+a)/(4\sigma)\)、\((a+b)/(4\sigma)\)，故得表中坐标。其余四行由相应定理卡独立证明，不在本引理中循环调用。\(\square\)

**引理 3.2｜齐次性与循环置换审读｜`PROVED_HERE`。** 下表给出第一坐标函数 \(f(a,b,c)\)。第二、第三坐标一律按

\[
f(a,b,c):f(b,c,a):f(c,a,b)
\]

生成；\(h\) 是正尺度缩放次数。除 Feuerbach 行的零三元组例外外，定义域均为非退化三角形。

| 中心 | \(f(a,b,c)\) | \(h\) | 镜像条件与例外 |
|---|---|---:|---|
| \(G\) | \(1\) | \(0\) | 无例外 |
| \(I\) | \(a\) | \(1\) | 无例外 |
| \(O\) | \(a^2S_A\) | \(4\) | 直角时允许一个坐标为零 |
| \(H\) | \(S_BS_C\) | \(4\) | 直角时允许两个坐标为零 |
| \(N\) | \(S^2+S_BS_C\) | \(4\) | 坐标和 \(4S^2>0\) |
| \(Sp\) | \(b+c\) | \(1\) | 正坐标 |
| \(Ge\) | \(1/(\sigma-a)\) | \(-1\) | \(\sigma-a>0\) |
| \(Na\) | \(\sigma-a\) | \(1\) | 正坐标 |
| \(K\) | \(a^2\) | \(2\) | 正坐标 |
| \(F\) | \((\sigma-a)(b-c)^2\) | \(3\) | 仅限非等边；等边输出零三元组并拒绝 |

**证明。** 每个 \(f\) 都满足 \(f(a,c,b)=f(a,b,c)\)：边长平方、\(S_A\) 与 \(\sigma-a\) 在交换 \(b,c\) 时不变，Feuerbach 行中的平方也不变。各式的缩放次数由边长次数直接相加得到。于是 R2 的命题 8.1 给出循环和镜像相容性，且共同缩放因子不改变射影点。坐标和来自引理 3.1；等边时 \(a=b=c\) 使 \(F\) 的三个坐标同时为零，不能把约去零因子后的表达式反向延拓为本轮对象。\(\square\)

### 4. B3-THM-08：Gergonne 点

```yaml
id: B3-THM-08
kind: THEOREM
status: ACTIVE
title_zh: Gergonne 点定理
title_en: Gergonne point theorem
aliases: [热尔贡点, Gergonne]
sector: T02
definition: 内切圆三个边线切点与对顶点连线共点及坐标／concurrence and coordinates for incircle contact traces
domain: 非退化三角形；半周长 sigma；三个内切圆切点／nondegenerate triangle; semiperimeter sigma; three incircle contact points
degeneracy: 等边时与重心等中心条件重合；退化三角形拒绝／equilateral conditional coincidence; degenerate triangles rejected
sources: [B3-S01 §3.2.2 printed 29–30 PDF 37–38 PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-38, FINITE_COMPUTED local B3-DM-39]
dependencies: [B3-AX-01, B3-AX-03, B3-AX-05, B3-THM-01, Lemma 3.1]
dedup_key: incircle-contact cevian concurrence reciprocal tangent-length barycentrics
verification: [B3-DM-38, B3-DM-39]
non_entailments: 不把等边重合合并构造定义；不提前断言等截共轭／conditional coincidence does not merge definitions; no premature isotomic conjugacy
revision: R4-v0.1@2026-12-07
```

**精确陈述。** 设非退化三角形 \(ABC\) 的内切圆分别切 \(BC,CA,AB\) 于 \(X,Y,Z\)，半周长为 \(\sigma\)。则 \(AX,BY,CZ\) 共点，该点称为 Gergonne 点 \(Ge\)，且

\[
Ge=\frac1{\sigma-a}:\frac1{\sigma-b}:\frac1{\sigma-c}.
\]

**证明。** 从同一顶点向内切圆所作两条切线等长，结合三边长得到

\[
AY=AZ=\sigma-a,\qquad BZ=BX=\sigma-b,\qquad CX=CY=\sigma-c.
\]

严格三角不等式保证这六个长度均为正，故三个切点都在边的内部。三个有向分比均为普通正比值，并且

\[
\frac{BX}{XC}\cdot\frac{CY}{YA}\cdot\frac{AZ}{ZB}
=\frac{\sigma-b}{\sigma-c}\cdot
 \frac{\sigma-c}{\sigma-a}\cdot
 \frac{\sigma-a}{\sigma-b}=1.
\]

由 R3 的 Ceva 定理，三线共点。另一方面，点

\[
P=\frac1{\sigma-a}:\frac1{\sigma-b}:\frac1{\sigma-c}
\]

的三个迹恰为

\[
0:\sigma-c:\sigma-b,\qquad
\sigma-c:0:\sigma-a,\qquad
\sigma-b:\sigma-a:0,
\]

分别就是 \(X,Y,Z\) 的齐次坐标。因此公共点就是 \(P\)。其坐标和为正，故是有限点。\(\square\)

**特殊与退化分案。** 等腰非等边三角形中，\(Ge\) 在对称轴上；等边时坐标化为 \(1:1:1\)，与重心、内心等条件重合，但切点共点构造仍保持独立。直角三角形没有额外例外。若严格三角不等式失败，则某个 \(\sigma-a\) 为零或负数，内切圆及本卡正切线长定义域均不成立，不做约分延拓。

**习题 B3-EX-08。** 对 \(A=(0,0)\)、\(B=(4,0)\)、\(C=(0,3)\)，求 Gergonne 点的齐次重心坐标和 Cartesian 坐标。

**解答。** 此处 \(a=5,b=3,c=4,\sigma=6\)，所以

\[
Ge=1:\frac13:\frac12=6:2:3.
\]

坐标和为 \(11\)，故

\[
Ge=\frac{6A+2B+3C}{11}=\left(\frac8{11},\frac9{11}\right).
\]

### 5. B3-THM-09：Nagel 点

```yaml
id: B3-THM-09
kind: THEOREM
status: ACTIVE
title_zh: Nagel 点定理
title_en: Nagel point theorem
aliases: [纳格尔点, Nagel]
sector: T02
definition: 三个对应旁切圆边线切点与对顶点连线共点及坐标／concurrence and coordinates for corresponding excircle contact traces
domain: 非退化三角形；A B C 对应的三旁切圆及其边线切点／nondegenerate triangle; three corresponding excircles and their sideline contacts
degeneracy: 等边时与重心等中心条件重合；退化三角形拒绝／equilateral conditional coincidence; degenerate triangles rejected
sources: [B3-S01 §3.2.2 printed 30 PDF 38 PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-40, FINITE_COMPUTED local B3-DM-40]
dependencies: [B3-AX-01, B3-AX-03, B3-AX-05, B3-THM-01, Lemma 3.1]
dedup_key: corresponding-excircle contact cevian concurrence tangent-length barycentrics
verification: [B3-DM-40]
non_entailments: 不混同 Yiu §3.5.5 的另一 Nagel 定理；不提前断言等截共轭／distinct from Yiu §3.5.5; no premature isotomic conjugacy
revision: R4-v0.1@2026-12-07
```

**精确陈述。** 设 \(A,B,C\) 对应的旁切圆分别切对应边线 \(BC,CA,AB\) 于 \(X',Y',Z'\)。则 \(AX',BY',CZ'\) 共点，该点称为 Nagel 点 \(Na\)，且

\[
Na=\sigma-a:\sigma-b:\sigma-c.
\]

**证明。** 对 \(A\) 旁切圆，从 \(B,C\) 作切线并使用同一外点的切线长，得到

\[
BX'=\sigma-c,\qquad CX'=\sigma-b.
\]

循环地，

\[
CY'=\sigma-a,\quad AY'=\sigma-c,\qquad
AZ'=\sigma-b,\quad BZ'=\sigma-a.
\]

这些长度都为正，且

\[
\frac{BX'}{X'C}\cdot\frac{CY'}{Y'A}\cdot\frac{AZ'}{Z'B}
=\frac{\sigma-c}{\sigma-b}\cdot
 \frac{\sigma-a}{\sigma-c}\cdot
 \frac{\sigma-b}{\sigma-a}=1.
\]

Ceva 定理给出共点。点 \(P=\sigma-a:\sigma-b:\sigma-c\) 的三个迹正是

\[
X'=0:\sigma-b:\sigma-c,\quad
Y'=\sigma-a:0:\sigma-c,\quad
Z'=\sigma-a:\sigma-b:0,
\]

所以 \(P=Na\)。其坐标和为 \(3\sigma-(a+b+c)=\sigma>0\)，故为有限点。\(\square\)

**特殊与退化分案。** 等腰非等边三角形中，\(Na\) 在对称轴上；等边时坐标化为 \(1:1:1\)，与 Gergonne 点、重心等条件重合，但旁切圆切点构造不与内切圆切点构造合并。直角三角形无额外例外。退化三角形没有本卡所用的正旁切圆切线长体系，拒绝输入。

**习题 B3-EX-09。** 继续使用 \(A=(0,0)\)、\(B=(4,0)\)、\(C=(0,3)\)，求 Nagel 点的两种坐标。

**解答。** 由 \(a=5,b=3,c=4,\sigma=6\)，

\[
Na=\sigma-a:\sigma-b:\sigma-c=1:3:2.
\]

坐标和为 \(6\)，所以

\[
Na=\frac{A+3B+2C}{6}=(2,1).
\]

### 6. B3-THM-10：Lemoine 点与 Lemoine 定理

```yaml
id: B3-THM-10
kind: THEOREM
status: ACTIVE
title_zh: Lemoine 点与垂足重心刻画
title_en: Lemoine point and its pedal-centroid characterization
aliases: [莱莫因点, 类似重心, symmedian point, Lemoine]
sector: T02
definition: 三条 symmedian 共点及自身垂足三角形重心的唯一性／symmedian concurrence and uniqueness of the self-pedal centroid
domain: 非退化参照三角形；三条中线关于内角平分线的反射；有限点 P／nondegenerate reference; medians reflected in internal bisectors; finite P
degeneracy: 等边时 symmedian 与中线重合；直角和垂足退化不排除；无穷远 P 拒绝／equilateral medians coincide with symmedians; right and pedal degeneracy allowed; infinite P rejected
sources: [B3-S01 §5.1 and §5.1.1 and §4.6.2 printed 59 and 61–62 PDF 67 and 69–70 PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-41, SYMBOLIC_CERTIFICATE B3-DM-42, FINITE_COMPUTED local B3-DM-42]
dependencies: [B3-AX-01, B3-AX-02, B3-AX-03, B3-AX-05, B3-AX-08, B3-THM-01, Lemma 3.1]
dedup_key: squared-side symmedian traces plus rank-two pedal-centroid system
verification: [B3-DM-41, B3-DM-42]
non_entailments: 不提前建立一般等角共轭；不把退化垂足三点称为非退化三角形／no general isogonal conjugacy; degenerate pedals are not called a nondegenerate triangle
revision: R4-v0.1@2026-12-07
```

**精确陈述。** 本卡包含两个结论。

1. 把三条中线分别关于对应顶点的内角平分线反射，所得三条直线称为三角形的 symmedian。它们共点于 Lemoine 点
   \[
   K=a^2:b^2:c^2.
   \]
2. **Lemoine 定理。** 对有限点 \(P\)，分别作它到三边线的正交投影，并把三个投影按重数组成垂足三点。则 \(P\) 是这三个点的重心，当且仅当 \(P=K\)。这里不要求三个投影两两不同或不共线。

**证明：symmedian 共点。** 令 \(M\) 为 \(BC\) 中点，\(K_a\) 为 \(A\) 中线 \(AM\) 关于 \(A\) 内角平分线的反射与 \(BC\) 的交点。写

\[
\theta=\angle BAM,\qquad \varphi=\angle MAC.
\]

反射使 \(\angle BAK_a=\varphi\)、\(\angle K_aAC=\theta\)。由 \(BM=MC\)，三角形 \(ABM\) 与 \(AMC\) 面积相等，故

\[
c\sin\theta=b\sin\varphi.
\]

另一方面，以 \(BK_a,K_aC\) 为底的两个三角形有相同高，得到

\[
\frac{BK_a}{K_aC}
=\frac{[ABK_a]}{[AK_aC]}
=\frac{c\sin\varphi}{b\sin\theta}
=\frac{c^2}{b^2}.
\]

所以 \(K_a=0:b^2:c^2\)。循环得到另外两个迹 \(a^2:0:c^2\) 与 \(a^2:b^2:0\)。三个分比乘积为 \(1\)，由 Ceva 定理共点；这三个迹又恰是点 \(a^2:b^2:c^2\) 的迹，故公共点为 \(K\)。整个证明只使用反射、面积正弦公式和 R3 的 Ceva，不调用一般等角共轭。

**证明：垂足重心唯一性。** 写有限点 \(P=u:v:w\)，令 \(q=u+v+w\ne0\)，其三个垂足为 \(D,E,F\)。R2 的垂足坐标分别为

\[
D=(0:S_Cu+a^2v:S_Bu+a^2w),
\]

\[
E=(S_Cv+b^2u:0:S_Av+b^2w),
\]

\[
F=(S_Bw+c^2u:S_Aw+c^2v:0).
\]

它们的坐标和依次为 \(a^2q,b^2q,c^2q\)。分别仿射规范化后计算 \(D+E+F\)，再与 \(3P\) 比较 \(A,B,C\) 的系数。由于参照三角形非退化，\(D+E+F=3P\) 当且仅当

\[
-u+\frac{S_C}{b^2}v+\frac{S_B}{c^2}w=0,
\]

\[
\frac{S_C}{a^2}u-v+\frac{S_A}{c^2}w=0,
\]

\[
\frac{S_B}{a^2}u+\frac{S_A}{b^2}v-w=0.
\]

代入 \(u=a^2,v=b^2,w=c^2\)，三式依次化为

\[
-a^2+S_C+S_B=0,\qquad S_C-b^2+S_A=0,\qquad S_B+S_A-c^2=0,
\]

均由 Conway 量的基本和式成立，所以 \(K\) 确实是一个解。

再证唯一性。系数矩阵前两行、前两列的二阶子式为

\[
1-\frac{S_C^2}{a^2b^2}
=\frac{a^2b^2-S_C^2}{a^2b^2}
=\frac{S^2}{a^2b^2}>0,
\]

其中使用了 \(a^2=S_B+S_C\)、\(b^2=S_C+S_A\) 与 \(S_AS_B+S_BS_C+S_CS_A=S^2\)。故矩阵秩至少为 \(2\)；又已有非零向量 \((a^2,b^2,c^2)\) 在核中，所以秩恰为 \(2\)，核是一维的 \(K\) 的射影类。因为 \(K\) 的坐标和为正，它对应唯一有限点。\(\square\)

**特殊与退化分案。** 等边三角形中，中线与内角平分线重合，symmedian 就是中线，\(K=G=1:1:1\)，且等边对称性直接印证垂足重心结论。等腰非等边时 \(K\) 位于对称轴上。直角三角形中面积正弦推导和二阶子式均不退化，不采用任何在直角处失效的正切表示。垂足三点可以共线或重合，但仿射重心仍按三个构造点计重数定义；无穷远点不属于第二结论的定义域。

**习题 B3-EX-10。** 证明：重心 \(G\) 是其自身垂足三点的重心，当且仅当参照三角形为等边三角形。

**解答。** Lemoine 定理说明具有该性质的有限点只有 \(K\)。因此 \(G\) 具有该性质当且仅当 \(G=K\)，即

\[
1:1:1=a^2:b^2:c^2.
\]

这等价于 \(a^2=b^2=c^2\)，也就是 \(a=b=c\)。等边时确有 \(G=K\)，故充要条件成立。

### 7. Feuerbach 定理的圆心距引理

以下记正面积为 \(\Delta>0\)，故 R2 的有向量满足 \(|S|=2\Delta\)。半周长仍为 \(\sigma\)，内切圆半径为 \(r\)，\(A\) 旁切圆半径为 \(r_a\)，九点圆半径记为 \(\rho=R/2\)。

**引理 7.1｜面积、半径与 Euler 不等式｜`PROVED_HERE`。** 有

\[
R=\frac{abc}{4\Delta},\qquad r=\frac{\Delta}{\sigma},\qquad
r_a=\frac{\Delta}{\sigma-a},
\]

以及 \(R\ge2r\)，等号当且仅当三角形等边。

**证明。** 外接圆面积公式给出 \(4R\Delta=abc\)；把三角形按内心分割得到 \(\Delta=r\sigma\)，用 \(A\) 旁切圆作相应有向面积分割得到 \(\Delta=r_a(\sigma-a)\)。再令

\[
x=\sigma-a>0,\qquad y=\sigma-b>0,\qquad z=\sigma-c>0.
\]

则 \(a=y+z,b=z+x,c=x+y,\sigma=x+y+z\)，Heron 公式给出 \(\Delta^2=\sigma xyz\)。于是 \(R\ge2r\) 等价于 \(abc\ge8xyz\)，而

\[
abc-8xyz=x(y-z)^2+y(z-x)^2+z(x-y)^2\ge0.
\]

等号当且仅当 \(x=y=z\)，即 \(a=b=c\)。\(\square\)

**引理 7.2｜内心到九点中心的距离｜`PROVED_HERE`。** 在非退化三角形中，

\[
IN^2=\left(\frac R2-r\right)^2.
\]

**证明。** 取外心 \(O\) 为原点。对任意仿射规范化点 \(P=xA+yB+zC\)，其中 \(x+y+z=1\)，由 \(N=(A+B+C)/2\) 和顶点向量长度均为 \(R\)，展开内积得到一般公式

\[
NP^2=\frac{R^2+a^2+b^2+c^2}{4}
-\frac{a^2x+b^2y+c^2z}{2}
-(a^2yz+b^2zx+c^2xy).
\]

对内心代入 \(x=a/(2\sigma),y=b/(2\sigma),z=c/(2\sigma)\)，得到

\[
IN^2=\frac{R^2+a^2+b^2+c^2}{4}
-\frac{a^3+b^3+c^3}{4\sigma}
-\frac{abc}{2\sigma}.
\]

另一方面，引理 7.1 给出

\[
\left(\frac R2-r\right)^2
=\frac{R^2}{4}-\frac{abc}{4\sigma}+\frac{\Delta^2}{\sigma^2}.
\]

两式之差由 Heron 公式及直接展开恒等式

\[
4(\sigma-a)(\sigma-b)(\sigma-c)
=\sigma(a^2+b^2+c^2)-(a^3+b^3+c^3)-abc
\]

化为零，故结论成立。\(\square\)

**引理 7.3｜旁心到九点中心的距离｜`PROVED_HERE`。** 对 \(A\) 旁心 \(I_a\)，

\[
I_aN^2=\left(\frac R2+r_a\right)^2,
\]

其余两个旁心由循环置换同理。

**证明。** 令 \(t=\sigma-a>0\)。R2 的旁心坐标仿射规范化为

\[
I_a=-\frac a{2t}A+\frac b{2t}B+\frac c{2t}C.
\]

把 \(x=-a/(2t),y=b/(2t),z=c/(2t)\) 代入引理 7.2 的一般距离公式，得到

\[
I_aN^2=\frac{R^2+a^2+b^2+c^2}{4}
-\frac{-a^3+b^3+c^3}{4t}+\frac{abc}{2t}.
\]

又有

\[
\left(\frac R2+r_a\right)^2
=\frac{R^2}{4}+\frac{abc}{4t}+\frac{\Delta^2}{t^2}.
\]

Heron 公式给出 \(\Delta^2=\sigma t(\sigma-b)(\sigma-c)\)，而直接展开得到

\[
4\sigma(\sigma-b)(\sigma-c)
=t(a^2+b^2+c^2)+a^3-b^3-c^3+abc.
\]

代入即知两式相同。\(\square\)

**引理 7.4｜圆心距相切判据｜`PROVED_HERE`。** 设两个正半径圆的圆心距为 \(d\)，半径为 \(r_1,r_2\)。若 \(d=r_1+r_2\)，两圆在连心线段上唯一外切；若 \(r_1\ne r_2\) 且 \(d=|r_1-r_2|\)，两圆在连心线上唯一内切。两种情形的公切线都垂直于连心线。若 \(d=0\) 且 \(r_1=r_2\)，两圆是同一圆，不存在唯一切点。

**证明。** 外切时，在连心线段上取距两圆心分别为 \(r_1,r_2\) 的点 \(T\)。任一公共点 \(X\) 由三角不等式满足 \(d\le r_1+r_2=d\)，等号迫使 \(X=T\) 且三点共线。内切时不妨设 \(r_1>r_2\)，在大圆朝向小圆心的一侧取 \(T\)，则两圆心到 \(T\) 的距离分别为 \(r_1,r_2\)；同一三角不等式的等号条件同样排除其他公共点。因为 \(TC_1\) 与 \(TC_2\) 共线，过 \(T\) 且垂直于连心线的直线同时垂直两条半径，是公切线。最后的同心等半径情形两圆方程完全相同。\(\square\)

### 8. B3-THM-11：Feuerbach 定理

```yaml
id: B3-THM-11
kind: THEOREM
status: ACTIVE
title_zh: Feuerbach 定理
title_en: Feuerbach's theorem
aliases: [费尔巴哈定理, 九点圆相切定理, Feuerbach]
sector: T02
definition: 九点圆与内切圆内切及与三旁切圆外切；非等边接触点坐标／nine-point circle tangencies and non-equilateral contact coordinates
domain: 非退化三角形；唯一内切 Feuerbach 点仅限非等边；三个旁切圆均纳入／nondegenerate triangle; unique internal Feuerbach point only for non-equilateral; all three excircles included
degeneracy: 等边时内切圆与九点圆重合且 F 坐标式为零；旁切圆外切仍成立／equilateral incircle equals nine-point circle and F triple vanishes; excircle tangencies persist
sources: [B3-S01 §6.2–§6.3 and §6.4 exercise 3 printed 77–79 and 90 PDF 85–87 and 98 PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-43, FINITE_COMPUTED local B3-DM-44]
dependencies: [B3-AX-01, B3-AX-02, B3-AX-03, B3-THM-06, Lemma 3.1, Lemma 7.1, Lemma 7.2, Lemma 7.3, Lemma 7.4]
dedup_key: center-distance identities R/2-r and R/2+ra with equilateral split
verification: [B3-DM-43, B3-DM-44]
non_entailments: 等边不指定唯一 Feuerbach 点；不把坐标验算当作一般证明；不采用零分母公切线式／no unique equilateral Feuerbach point; computation is not the general proof; zero-denominator tangent formulas rejected
revision: R4-v0.1@2026-12-07
```

**精确陈述。** 在非退化三角形 \(ABC\) 中，九点圆与每个旁切圆都外切。若三角形非等边，九点圆与内切圆唯一内切，其切点 \(F\) 称为 Feuerbach 点，并满足

\[
F=(\sigma-a)(b-c)^2:(\sigma-b)(c-a)^2:(\sigma-c)(a-b)^2.
\]

若三角形等边，内切圆与九点圆是同一个圆，不能指定唯一内切点；上式成为 \(0:0:0\)，不用于定义 \(F\)。三个旁切圆的外切结论在等边情形仍然成立。

**证明：四个相切关系。** 由 R3 的九点圆定理，九点圆圆心为 \(N\)，半径为 \(\rho=R/2\)。引理 7.2 给出 \(IN=|\rho-r|\)，引理 7.1 又给出 \(\rho\ge r\)，等号恰在等边时成立。因此非等边时 \(IN=\rho-r>0\)，由引理 7.4，内切圆位于九点圆内部并与其唯一内切；等边时 \(I=N\) 且 \(r=\rho\)，两圆重合。

对 \(A\) 旁切圆，引理 7.3 给出

\[
I_aN=\rho+r_a.
\]

由引理 7.4，它与九点圆唯一外切，切点为连心线段上的

\[
F_a=\frac{r_aN+\rho I_a}{\rho+r_a}
\]

循环置换覆盖另外两个旁切圆；这些公式不依赖非等边条件。

**证明：非等边 Feuerbach 点坐标。** 令 \(\widetilde I=(a,b,c)\)，令 \(\widetilde N\) 为引理 3.1 中 \(N\) 的坐标三元组，并记

\[
\widetilde F=
((\sigma-a)(b-c)^2,(\sigma-b)(c-a)^2,(\sigma-c)(a-b)^2).
\]

直接展开得到

\[
\widetilde N-abc\,\widetilde I=-2\sigma\widetilde F,
\]

以及

\[
\sum\widetilde N=16\Delta^2,\qquad
\sum\widetilde I=2\sigma,\qquad
\sum\widetilde F=abc-8(\sigma-a)(\sigma-b)(\sigma-c)=8\Delta(\rho-r).
\]

非等边时末式严格为正，所以 \(\widetilde F\) 是非零且坐标和非零的三元组。由上述关系，

\[
\rho\frac{\widetilde I}{2\sigma}
-r\frac{\widetilde N}{16\Delta^2}
=\frac{\widetilde F}{8\Delta},
\qquad
\rho-r=\frac{\sum\widetilde F}{8\Delta}.
\]

两式相除表明 \(\widetilde F\) 的仿射规范化点就是

\[
\frac{\rho I-rN}{\rho-r}
=N+\frac{\rho}{\rho-r}(I-N),
\]

即内切时连心线上的唯一切点。故 \(\widetilde F\) 正是 \(F\) 的齐次重心坐标。公切线由引理 7.4 唯一确定并垂直于 \(NI\)。\(\square\)

**特殊与退化分案。** 非等边等腰三角形保留唯一内切点；例如 \(b=c\) 时坐标化为 \(F=0:1:1\)，即 \(BC\) 中点。直角三角形不改变任何圆心距恒等式。等边时 \(\rho=r\)、\(I=N\)，内切圆与九点圆重合，\(\widetilde F=0:0:0\)，而三个旁切圆仍与九点圆外切。退化三角形不满足严格三角不等式，Heron 正面积、内心和九点圆接口均不在本卡定义域内。

**习题 B3-EX-11。** 对 \(A=(0,0)\)、\(B=(4,0)\)、\(C=(0,3)\)，验证内切圆与九点圆的圆心距、半径和切点坐标。

**解答。** 此三角形有 \(R=5/2,r=1,\rho=5/4\)，且

\[
I=(1,1),\qquad N=(1,3/4),\qquad IN=1/4=\rho-r.
\]

所以两圆内切。坐标公式给出

\[
F=(6-5)(3-4)^2:(6-3)(4-5)^2:(6-4)(5-3)^2=1:3:8.
\]

仿射规范化得到 \(F=(1,2)\)。它满足 \(IF=1=r\) 与 \(NF=5/4=\rho\)，且 \(I,N,F\) 共线，故确为共同切点。

### 9. 特殊三角形与退化总账

| 对象／定理卡 | 一般／等腰 | 等边 | 直角 | 其他边界 |
|---|---|---|---|---|
| 坐标与中心函数 | 循环、镜像和正尺度规则不变 | 多心条件重合，不合并定义；\(F\) 原式拒绝 | \(O,H\) 可有零坐标但非零三元组 | 所有分母和坐标和在约分前检查 |
| `B3-THM-08` | 正切线长与 Ceva；等腰时位于对称轴 | \(Ge=G\) | 无额外例外 | 退化时切线长体系失效 |
| `B3-THM-09` | 对应旁切圆切点；等腰时位于对称轴 | \(Na=G\) | 无额外例外 | 不混同另一 Nagel 定理 |
| `B3-THM-10` | 分比与秩证明不变 | symmedian 等于中线，\(K=G\) | 不用正切公式，证明不退化 | 垂足可共线或重合；无穷远 \(P\) 拒绝 |
| `B3-THM-11` | 四个相切关系；非等边等腰有唯一 \(F\) | 内切圆等于九点圆；三个旁切圆仍外切 | 圆心距公式不变 | 等边 \(\widetilde F\) 为零三元组；退化三角形拒绝 |

本轮的“通过”要求一般证明覆盖这些分案。特别是，等边造成的对象重合不抹掉构造差异，垂足三点的退化不妨碍定义其重心，而零三元组不能通过约分或数值极限被静默升级为合法中心坐标。

### 10. 验证接口与本轮停止线

`B3-DM-37` 核对中心函数、坐标和与独立 Cartesian 中心构造；`B3-DM-38—40` 分别提供 Gergonne、Gergonne 特殊分案和 Nagel 的切点／Ceva 证书；`B3-DM-41—42` 核对 symmedian 反射分比、垂足重心方程和秩；`B3-DM-43—44` 核对两组圆心距恒等式、接触点关系以及一般、等腰、等边、直角实例和预期拒绝。所有程序结果只记为 `SYMBOLIC_CERTIFICATE` 或 `FINITE_COMPUTED local`，`PROVED_HERE` 来自第 3—8 节的一般证明。

本轮只新增《核心定理 II》及 R4 验证层，不回写 R1／R2／R3 历史结论。四张卡之间没有定理依赖边，均只回指 R2、R3 和本文件前置引理，因此不存在卡片依赖循环。没有新增语料，没有建立 R7 对象卡，没有展开 R5 正文，也没有授予任何闭合级别。完成实际解压复验后，本轮停止。

## English Version

### 1. Scope, Evidence and Stopping Line

This round executes R4 of the [Construction Plan](施工规划·Construction%20Plan.md). It establishes a coordinate ledger for classical centers, auditing rules for center functions, and four formal theorem cards on Gergonne, Nagel, Lemoine and Feuerbach, numbered consecutively as `B3-THM-08—11`. Every card follows the [Corpus Freeze and Card Schemas](语料冻结与卡片规范·Corpus%20Freeze%20and%20Card%20Schemas.md) and invokes interfaces already established in the [Axioms and Definitions](公理与定义·Axioms%20and%20Definitions.md) and [Core Theorems I](核心定理%20I·Core%20Theorems%20I.md).

All four cards contain general proofs marked `PROVED_HERE`. The coordinate ledger is a preliminary lemma of this round, not an R7 object card. Sources check the propositions, terminology, coordinate forms and pages; they do not replace proofs within the project. The Lemoine card derives the symmedian ratio directly from reflection in an angle bisector and does not anticipate the isogonal conjugacy of R5. The Feuerbach card proves both the internal tangency of the nine-point circle with the incircle and its external tangencies with all three excircles, expressly treating the equilateral degeneration in which the incircle and nine-point circle coincide.

This round creates no object, method or problem cards, develops no treatise on derived triangles, conjugacies or Brocard/Kiepert structures, starts no whole-ETC crawl, and awards no L1/L2/L3/L4 rating. It stops after acceptance of the treatise and verification layers; separate user authorization is required for R5.

### 2. Source Reading and Dependency Graph

Every source below is `B3-S01`: Paul Yiu, *Introduction to the Geometry of the Triangle*, Version 13.0411, April 2013. The PDF is identical to that used in R1—R3, with SHA256 `3fd970c3a7cabb180fd187df466f7463164e7a1746aae28e646eaaaaa20215fa`. Only the passages actually read and itemized below are marked `PASSAGES`.

| Use | Source passage | Printed page | PDF position | Content read and restriction in this round |
|---|---|---:|---:|---|
| Coordinates of O, H, N | §3.4.1 | 33 | 41 | Conway quantities, circumcenter and orthocenter coordinates, and the nine-point-center exercise answer |
| Spieker center | §1.2.2 Exercise 5, §7.3.3 | 9, 94 | 17, 102 | definition as medial-triangle incenter and coordinates; other radical-circle assertions on the page are not adopted |
| `B3-THM-08` | §3.2.2 | 29–30 | 37–38 | incircle contacts, Gergonne concurrence and coordinates |
| `B3-THM-09` | §3.2.2 | 30 | 38 | corresponding excircle contacts, Nagel concurrence and coordinates |
| `B3-THM-10` | §5.1, §5.1.1, §4.6.2 | 59, 61–62 | 67, 69–70 | Lemoine pedal-centroid theorem and the symmedian name and coordinates; general isogonal conjugacy is not imported |
| `B3-THM-11` | §6.2–§6.3, §6.4 Exercise 3 | 77–79, 90 | 85–87, 98 | radical-axis proof route, Feuerbach statement and the center-distance proof hint |

Yiu's §3.5.5, entitled “Nagel’s Theorem,” is a different concurrence proposition for equal-angle lines, not the definition of the Nagel point proved in this card; the two names are not conflated here. In an equilateral triangle, the source's Feuerbach coordinate formula gives the zero triple and its denominator form of the common tangent acquires zero denominators. This project therefore uses a center-distance proof as its principal proof and expressly includes equilateral coincidence in the conclusion.

Dependencies are shown below; an arrow means “directly invoked in the proof.” Lemma numbers refer to this file, and there is no undeclared back-reference or cycle.

\[
B3\text{-}AX\text{-}01,B3\text{-}AX\text{-}03,B3\text{-}AX\text{-}05,
B3\text{-}THM\text{-}01
\longrightarrow B3\text{-}THM\text{-}08,B3\text{-}THM\text{-}09,
\]

\[
B3\text{-}AX\text{-}01,B3\text{-}AX\text{-}02,B3\text{-}AX\text{-}03,
B3\text{-}AX\text{-}08,B3\text{-}THM\text{-}01
\longrightarrow B3\text{-}THM\text{-}10,
\]

\[
B3\text{-}AX\text{-}01,B3\text{-}AX\text{-}02,B3\text{-}AX\text{-}03,
B3\text{-}THM\text{-}06
\longrightarrow B3\text{-}THM\text{-}11.
\]

### 3. Classical-Center Coordinates and Center-Function Auditing

**Lemma 3.1｜Classical-center coordinate ledger｜`PROVED_HERE`.** Let \(\sigma=(a+b+c)/2\), and retain \(S_A,S_B,S_C,S\) from R2. All coordinates below are homogeneous barycentrics; the Feuerbach-point row applies only to a non-equilateral triangle.

| Center | Homogeneous barycentrics | Coordinate sum / domain | Basis within the project |
|---|---|---|---|
| Centroid \(G\) | \(1:1:1\) | \(3\) | affine average of the three midpoints |
| Incenter \(I\) | \(a:b:c\) | \(2\sigma\) | trilinears \(1:1:1\) converted through R2 |
| Circumcenter \(O\) | \(a^2S_A:b^2S_B:c^2S_C\) | \(2S^2\) | substitution at the circumcenter origin below |
| Orthocenter \(H\) | \(S_BS_C:S_CS_A:S_AS_B\) | \(S^2\) | \(H-O=(A-O)+(B-O)+(C-O)\) from R3 |
| Nine-point center \(N\) | \(S^2+S_BS_C:S^2+S_CS_A:S^2+S_AS_B\) | \(4S^2\) | \(N=(O+H)/2\) |
| Spieker center \(Sp\) | \(b+c:c+a:a+b\) | \(4\sigma\) | incenter of the medial triangle |
| Gergonne point \(Ge\) | \(1/(\sigma-a):1/(\sigma-b):1/(\sigma-c)\) | positive; strict triangle inequalities | Section 4 |
| Nagel point \(Na\) | \(\sigma-a:\sigma-b:\sigma-c\) | \(\sigma\) | Section 5 |
| Lemoine point \(K\) | \(a^2:b^2:c^2\) | \(a^2+b^2+c^2\) | Section 6 |
| Feuerbach point \(F\) | \((\sigma-a)(b-c)^2:(\sigma-b)(c-a)^2:(\sigma-c)(a-b)^2\) | positive for non-equilateral triangles; zero triple in the equilateral case | Section 8 |

**Proof.** The rows for \(G\) and \(I\) follow immediately from affine averaging and the R2 trilinear conversion, respectively. For \(O,H\), take the circumcenter as the vector origin and let the vertex position vectors be \(\mathbf a,\mathbf b,\mathbf c\). Then \(|\mathbf a|=|\mathbf b|=|\mathbf c|=R\), and

\[
2\mathbf b\cdot\mathbf c=2R^2-a^2,\qquad
2\mathbf c\cdot\mathbf a=2R^2-b^2,\qquad
2\mathbf a\cdot\mathbf b=2R^2-c^2.
\]

Using the tabulated coordinate sum \(2S^2\) for \(O\) and \(S^2\) for \(H\) in affine normalization, term-by-term expansion gives respectively the zero vector and \(\mathbf h=\mathbf a+\mathbf b+\mathbf c\); the latter is precisely the orthocenter proved in R3. The relation \(N=(O+H)/2\) at the same coordinate origin, together with

\[
a^2S_A+S_BS_C=S^2
\]

and its cyclic forms, then gives the tabulated coordinates of \(N\).

Let \(D,E,F\) be the midpoints of \(BC,CA,AB\), respectively. The medial triangle \(DEF\) has side lengths \(a/2,b/2,c/2\), and its incenter is

\[
Sp=\frac{aD+bE+cF}{a+b+c}.
\]

Substituting \(D=(B+C)/2\), \(E=(C+A)/2\) and \(F=(A+B)/2\), the affine coefficients of \(A,B,C\) are respectively \((b+c)/(4\sigma)\), \((c+a)/(4\sigma)\) and \((a+b)/(4\sigma)\), giving the tabulated coordinates. The remaining four rows are proved independently in their respective theorem cards and are not invoked circularly in this lemma. \(\square\)

**Lemma 3.2｜Homogeneity and cyclic-substitution audit｜`PROVED_HERE`.** The table gives the first-coordinate function \(f(a,b,c)\). The second and third coordinates are always generated by

\[
f(a,b,c):f(b,c,a):f(c,a,b)
\]

\(h\) is the degree under positive scaling. Apart from the zero-triple exception in the Feuerbach row, every domain is the class of nondegenerate triangles.

| Center | \(f(a,b,c)\) | \(h\) | Mirror condition and exception |
|---|---|---:|---|
| \(G\) | \(1\) | \(0\) | no exception |
| \(I\) | \(a\) | \(1\) | no exception |
| \(O\) | \(a^2S_A\) | \(4\) | one coordinate may vanish in a right triangle |
| \(H\) | \(S_BS_C\) | \(4\) | two coordinates may vanish in a right triangle |
| \(N\) | \(S^2+S_BS_C\) | \(4\) | coordinate sum \(4S^2>0\) |
| \(Sp\) | \(b+c\) | \(1\) | positive coordinates |
| \(Ge\) | \(1/(\sigma-a)\) | \(-1\) | \(\sigma-a>0\) |
| \(Na\) | \(\sigma-a\) | \(1\) | positive coordinates |
| \(K\) | \(a^2\) | \(2\) | positive coordinates |
| \(F\) | \((\sigma-a)(b-c)^2\) | \(3\) | non-equilateral only; equilateral input produces a rejected zero triple |

**Proof.** Every \(f\) satisfies \(f(a,c,b)=f(a,b,c)\): squared side lengths, \(S_A\) and \(\sigma-a\) are invariant under interchange of \(b,c\), as is the square in the Feuerbach row. The scaling degrees follow by adding the degrees of their side-length factors. Proposition 8.1 of R2 therefore gives cyclic and mirror compatibility, and a common scaling factor does not change the projective point. Coordinate sums come from Lemma 3.1. In the equilateral case, \(a=b=c\) makes all three coordinates of \(F\) vanish simultaneously; cancelling the zero factor cannot retroactively extend the expression into an object of this round. \(\square\)

### 4. B3-THM-08: Gergonne Point

```yaml
id: B3-THM-08
kind: THEOREM
status: ACTIVE
title_zh: Gergonne 点定理
title_en: Gergonne point theorem
aliases: [热尔贡点, Gergonne]
sector: T02
definition: 内切圆三个边线切点与对顶点连线共点及坐标／concurrence and coordinates for incircle contact traces
domain: 非退化三角形；半周长 sigma；三个内切圆切点／nondegenerate triangle; semiperimeter sigma; three incircle contact points
degeneracy: 等边时与重心等中心条件重合；退化三角形拒绝／equilateral conditional coincidence; degenerate triangles rejected
sources: [B3-S01 §3.2.2 printed 29–30 PDF 37–38 PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-38, FINITE_COMPUTED local B3-DM-39]
dependencies: [B3-AX-01, B3-AX-03, B3-AX-05, B3-THM-01, Lemma 3.1]
dedup_key: incircle-contact cevian concurrence reciprocal tangent-length barycentrics
verification: [B3-DM-38, B3-DM-39]
non_entailments: 不把等边重合合并构造定义；不提前断言等截共轭／conditional coincidence does not merge definitions; no premature isotomic conjugacy
revision: R4-v0.1@2026-12-07
```

**Exact statement.** Let the incircle of a nondegenerate triangle \(ABC\) touch \(BC,CA,AB\) at \(X,Y,Z\), respectively, and let its semiperimeter be \(\sigma\). Then \(AX,BY,CZ\) are concurrent. Their common point is called the Gergonne point \(Ge\), and

\[
Ge=\frac1{\sigma-a}:\frac1{\sigma-b}:\frac1{\sigma-c}.
\]

**Proof.** The two tangents from a vertex to the incircle have equal lengths. Combining this with the three side lengths gives

\[
AY=AZ=\sigma-a,\qquad BZ=BX=\sigma-b,\qquad CX=CY=\sigma-c.
\]

The strict triangle inequalities make all six lengths positive, so the three contacts lie inside their sides. All three directed ratios are ordinary positive ratios, and

\[
\frac{BX}{XC}\cdot\frac{CY}{YA}\cdot\frac{AZ}{ZB}
=\frac{\sigma-b}{\sigma-c}\cdot
 \frac{\sigma-c}{\sigma-a}\cdot
 \frac{\sigma-a}{\sigma-b}=1.
\]

Ceva's theorem from R3 gives concurrence. On the other hand, the three traces of

\[
P=\frac1{\sigma-a}:\frac1{\sigma-b}:\frac1{\sigma-c}
\]

are exactly

\[
0:\sigma-c:\sigma-b,\qquad
\sigma-c:0:\sigma-a,\qquad
\sigma-b:\sigma-a:0,
\]

which are respectively the homogeneous coordinates of \(X,Y,Z\). Hence the common point is \(P\). Its coordinate sum is positive, so it is a finite point. \(\square\)

**Special and degenerate cases.** In a non-equilateral isosceles triangle, \(Ge\) lies on the axis of symmetry. In the equilateral case, the coordinates reduce to \(1:1:1\) and coincide conditionally with the centroid, incenter and other centers, but the contact-cevian construction remains distinct. A right triangle introduces no further exception. If a strict triangle inequality fails, some \(\sigma-a\) is zero or negative, and neither the incircle nor the positive-tangent-length domain of this card is available; no cancelled extension is made.

**Exercise B3-EX-08.** For \(A=(0,0)\), \(B=(4,0)\) and \(C=(0,3)\), find the homogeneous barycentric and Cartesian coordinates of the Gergonne point.

**Solution.** Here \(a=5,b=3,c=4,\sigma=6\), so

\[
Ge=1:\frac13:\frac12=6:2:3.
\]

The coordinate sum is \(11\), and therefore

\[
Ge=\frac{6A+2B+3C}{11}=\left(\frac8{11},\frac9{11}\right).
\]

### 5. B3-THM-09: Nagel Point

```yaml
id: B3-THM-09
kind: THEOREM
status: ACTIVE
title_zh: Nagel 点定理
title_en: Nagel point theorem
aliases: [纳格尔点, Nagel]
sector: T02
definition: 三个对应旁切圆边线切点与对顶点连线共点及坐标／concurrence and coordinates for corresponding excircle contact traces
domain: 非退化三角形；A B C 对应的三旁切圆及其边线切点／nondegenerate triangle; three corresponding excircles and their sideline contacts
degeneracy: 等边时与重心等中心条件重合；退化三角形拒绝／equilateral conditional coincidence; degenerate triangles rejected
sources: [B3-S01 §3.2.2 printed 30 PDF 38 PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-40, FINITE_COMPUTED local B3-DM-40]
dependencies: [B3-AX-01, B3-AX-03, B3-AX-05, B3-THM-01, Lemma 3.1]
dedup_key: corresponding-excircle contact cevian concurrence tangent-length barycentrics
verification: [B3-DM-40]
non_entailments: 不混同 Yiu §3.5.5 的另一 Nagel 定理；不提前断言等截共轭／distinct from Yiu §3.5.5; no premature isotomic conjugacy
revision: R4-v0.1@2026-12-07
```

**Exact statement.** Let the excircles corresponding to \(A,B,C\) touch the corresponding sidelines \(BC,CA,AB\) at \(X',Y',Z'\), respectively. Then \(AX',BY',CZ'\) are concurrent. Their common point is called the Nagel point \(Na\), and

\[
Na=\sigma-a:\sigma-b:\sigma-c.
\]

**Proof.** For the \(A\)-excircle, using tangents from \(B,C\) and equal tangent lengths from each external point gives

\[
BX'=\sigma-c,\qquad CX'=\sigma-b.
\]

Cyclically,

\[
CY'=\sigma-a,\quad AY'=\sigma-c,\qquad
AZ'=\sigma-b,\quad BZ'=\sigma-a.
\]

All these lengths are positive, and

\[
\frac{BX'}{X'C}\cdot\frac{CY'}{Y'A}\cdot\frac{AZ'}{Z'B}
=\frac{\sigma-c}{\sigma-b}\cdot
 \frac{\sigma-a}{\sigma-c}\cdot
 \frac{\sigma-b}{\sigma-a}=1.
\]

Ceva's theorem gives concurrence. The three traces of \(P=\sigma-a:\sigma-b:\sigma-c\) are precisely

\[
X'=0:\sigma-b:\sigma-c,\quad
Y'=\sigma-a:0:\sigma-c,\quad
Z'=\sigma-a:\sigma-b:0,
\]

so \(P=Na\). Its coordinate sum is \(3\sigma-(a+b+c)=\sigma>0\), and it is therefore a finite point. \(\square\)

**Special and degenerate cases.** In a non-equilateral isosceles triangle, \(Na\) lies on the axis of symmetry. In the equilateral case, the coordinates reduce to \(1:1:1\), giving conditional coincidence with the Gergonne point, centroid and other centers, but the excircle-contact construction is not merged with the incircle-contact construction. A right triangle has no further exception. A degenerate triangle lacks the system of positive excircle tangent lengths used by this card and is rejected.

**Exercise B3-EX-09.** Continuing with \(A=(0,0)\), \(B=(4,0)\) and \(C=(0,3)\), find the two coordinate forms of the Nagel point.

**Solution.** From \(a=5,b=3,c=4,\sigma=6\),

\[
Na=\sigma-a:\sigma-b:\sigma-c=1:3:2.
\]

The coordinate sum is \(6\), so

\[
Na=\frac{A+3B+2C}{6}=(2,1).
\]

### 6. B3-THM-10: Lemoine Point and Lemoine's Theorem

```yaml
id: B3-THM-10
kind: THEOREM
status: ACTIVE
title_zh: Lemoine 点与垂足重心刻画
title_en: Lemoine point and its pedal-centroid characterization
aliases: [莱莫因点, 类似重心, symmedian point, Lemoine]
sector: T02
definition: 三条 symmedian 共点及自身垂足三角形重心的唯一性／symmedian concurrence and uniqueness of the self-pedal centroid
domain: 非退化参照三角形；三条中线关于内角平分线的反射；有限点 P／nondegenerate reference; medians reflected in internal bisectors; finite P
degeneracy: 等边时 symmedian 与中线重合；直角和垂足退化不排除；无穷远 P 拒绝／equilateral medians coincide with symmedians; right and pedal degeneracy allowed; infinite P rejected
sources: [B3-S01 §5.1 and §5.1.1 and §4.6.2 printed 59 and 61–62 PDF 67 and 69–70 PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-41, SYMBOLIC_CERTIFICATE B3-DM-42, FINITE_COMPUTED local B3-DM-42]
dependencies: [B3-AX-01, B3-AX-02, B3-AX-03, B3-AX-05, B3-AX-08, B3-THM-01, Lemma 3.1]
dedup_key: squared-side symmedian traces plus rank-two pedal-centroid system
verification: [B3-DM-41, B3-DM-42]
non_entailments: 不提前建立一般等角共轭；不把退化垂足三点称为非退化三角形／no general isogonal conjugacy; degenerate pedals are not called a nondegenerate triangle
revision: R4-v0.1@2026-12-07
```

**Exact statement.** This card contains two conclusions.

1. Reflect the three medians in the internal angle bisectors at their respective vertices. The resulting lines are called the symmedians of the triangle. They concur at the Lemoine point
   \[
   K=a^2:b^2:c^2.
   \]
2. **Lemoine's theorem.** For a finite point \(P\), take its orthogonal projections onto the three sidelines and regard the three projections, counted with multiplicity, as its pedal triple. Then \(P\) is the centroid of these three points if and only if \(P=K\). The projections are not required to be pairwise distinct or noncollinear.

**Proof: concurrence of the symmedians.** Let \(M\) be the midpoint of \(BC\), and let \(K_a\) be the intersection with \(BC\) of the reflection of the \(A\)-median \(AM\) in the internal bisector at \(A\). Write

\[
\theta=\angle BAM,\qquad \varphi=\angle MAC.
\]

Reflection gives \(\angle BAK_a=\varphi\) and \(\angle K_aAC=\theta\). Since \(BM=MC\), triangles \(ABM\) and \(AMC\) have equal areas, so

\[
c\sin\theta=b\sin\varphi.
\]

On the other hand, the two triangles with bases \(BK_a,K_aC\) have the same altitude, giving

\[
\frac{BK_a}{K_aC}
=\frac{[ABK_a]}{[AK_aC]}
=\frac{c\sin\varphi}{b\sin\theta}
=\frac{c^2}{b^2}.
\]

Thus \(K_a=0:b^2:c^2\). Cyclic substitution gives the other two traces \(a^2:0:c^2\) and \(a^2:b^2:0\). The product of the three ratios is \(1\), so Ceva's theorem gives concurrence; these traces are also precisely those of \(a^2:b^2:c^2\), which is therefore the common point \(K\). The proof uses only reflection, the area-sine formula and Ceva from R3, not general isogonal conjugacy.

**Proof: uniqueness of the pedal centroid.** Write the finite point as \(P=u:v:w\), put \(q=u+v+w\ne0\), and denote its three pedals by \(D,E,F\). Their R2 coordinates are respectively

\[
D=(0:S_Cu+a^2v:S_Bu+a^2w),
\]

\[
E=(S_Cv+b^2u:0:S_Av+b^2w),
\]

\[
F=(S_Bw+c^2u:S_Aw+c^2v:0).
\]

Their coordinate sums are respectively \(a^2q,b^2q,c^2q\). Normalize each pedal affinely, compute \(D+E+F\), and compare its coefficients of \(A,B,C\) with those of \(3P\). Since the reference triangle is nondegenerate, \(D+E+F=3P\) if and only if

\[
-u+\frac{S_C}{b^2}v+\frac{S_B}{c^2}w=0,
\]

\[
\frac{S_C}{a^2}u-v+\frac{S_A}{c^2}w=0,
\]

\[
\frac{S_B}{a^2}u+\frac{S_A}{b^2}v-w=0.
\]

Substituting \(u=a^2,v=b^2,w=c^2\) turns the three equations into

\[
-a^2+S_C+S_B=0,\qquad S_C-b^2+S_A=0,\qquad S_B+S_A-c^2=0,
\]

all of which follow from the basic sum relations for Conway quantities. Thus \(K\) is indeed a solution.

For uniqueness, the two-by-two minor formed by the first two rows and columns of the coefficient matrix is

\[
1-\frac{S_C^2}{a^2b^2}
=\frac{a^2b^2-S_C^2}{a^2b^2}
=\frac{S^2}{a^2b^2}>0,
\]

where \(a^2=S_B+S_C\), \(b^2=S_C+S_A\) and \(S_AS_B+S_BS_C+S_CS_A=S^2\) have been used. The matrix therefore has rank at least \(2\). Since the nonzero vector \((a^2,b^2,c^2)\) already lies in its kernel, its rank is exactly \(2\), and its kernel is the one-dimensional projective class of \(K\). The coordinate sum of \(K\) is positive, so this class corresponds to a unique finite point. \(\square\)

**Special and degenerate cases.** In an equilateral triangle, each median coincides with the corresponding internal angle bisector, each symmedian is a median, \(K=G=1:1:1\), and equilateral symmetry directly confirms the pedal-centroid conclusion. In a non-equilateral isosceles triangle, \(K\) lies on the axis of symmetry. In a right triangle, neither the area-sine argument nor the two-by-two minor degenerates, and no tangent representation that fails at a right angle is used. The pedal triple may be collinear or contain coincidences, but its affine centroid remains defined with the three constructed points counted by multiplicity; points at infinity are outside the domain of the second conclusion.

**Exercise B3-EX-10.** Prove that the centroid \(G\) is the centroid of its own pedal triple if and only if the reference triangle is equilateral.

**Solution.** Lemoine's theorem says that \(K\) is the only finite point with this property. Hence \(G\) has the property if and only if \(G=K\), namely

\[
1:1:1=a^2:b^2:c^2.
\]

This is equivalent to \(a^2=b^2=c^2\), that is, \(a=b=c\). In the equilateral case, \(G=K\) indeed holds, so the necessary-and-sufficient condition follows.

### 7. Center-Distance Lemmas for Feuerbach's Theorem

Throughout this section, the positive area is \(\Delta>0\), so the directed quantity of R2 satisfies \(|S|=2\Delta\). The semiperimeter remains \(\sigma\), the inradius is \(r\), the \(A\)-exradius is \(r_a\), and the nine-point radius is denoted by \(\rho=R/2\).

**Lemma 7.1｜Area, radii and Euler's inequality｜`PROVED_HERE`.** We have

\[
R=\frac{abc}{4\Delta},\qquad r=\frac{\Delta}{\sigma},\qquad
r_a=\frac{\Delta}{\sigma-a},
\]

together with \(R\ge2r\), with equality if and only if the triangle is equilateral.

**Proof.** The circumcircle area formula gives \(4R\Delta=abc\). Partitioning the triangle at its incenter gives \(\Delta=r\sigma\), and the corresponding directed-area partition for the \(A\)-excircle gives \(\Delta=r_a(\sigma-a)\). Now put

\[
x=\sigma-a>0,\qquad y=\sigma-b>0,\qquad z=\sigma-c>0.
\]

Then \(a=y+z,b=z+x,c=x+y,\sigma=x+y+z\), and Heron's formula gives \(\Delta^2=\sigma xyz\). Thus \(R\ge2r\) is equivalent to \(abc\ge8xyz\), while

\[
abc-8xyz=x(y-z)^2+y(z-x)^2+z(x-y)^2\ge0.
\]

Equality holds if and only if \(x=y=z\), namely \(a=b=c\). \(\square\)

**Lemma 7.2｜Distance from the incenter to the nine-point center｜`PROVED_HERE`.** In a nondegenerate triangle,

\[
IN^2=\left(\frac R2-r\right)^2.
\]

**Proof.** Take the circumcenter \(O\) as the origin. For any affinely normalized point \(P=xA+yB+zC\), where \(x+y+z=1\), expanding the inner products using \(N=(A+B+C)/2\) and the common length \(R\) of the vertex vectors gives the general formula

\[
NP^2=\frac{R^2+a^2+b^2+c^2}{4}
-\frac{a^2x+b^2y+c^2z}{2}
-(a^2yz+b^2zx+c^2xy).
\]

For the incenter, substitute \(x=a/(2\sigma),y=b/(2\sigma),z=c/(2\sigma)\) to obtain

\[
IN^2=\frac{R^2+a^2+b^2+c^2}{4}
-\frac{a^3+b^3+c^3}{4\sigma}
-\frac{abc}{2\sigma}.
\]

On the other hand, Lemma 7.1 gives

\[
\left(\frac R2-r\right)^2
=\frac{R^2}{4}-\frac{abc}{4\sigma}+\frac{\Delta^2}{\sigma^2}.
\]

Heron's formula and the directly expanded identity

\[
4(\sigma-a)(\sigma-b)(\sigma-c)
=\sigma(a^2+b^2+c^2)-(a^3+b^3+c^3)-abc
\]

reduce the difference between the two expressions to zero, proving the result. \(\square\)

**Lemma 7.3｜Distance from an excenter to the nine-point center｜`PROVED_HERE`.** For the \(A\)-excenter \(I_a\),

\[
I_aN^2=\left(\frac R2+r_a\right)^2,
\]

and the other two excenters follow by cyclic substitution.

**Proof.** Put \(t=\sigma-a>0\). Affine normalization of the R2 excenter coordinates gives

\[
I_a=-\frac a{2t}A+\frac b{2t}B+\frac c{2t}C.
\]

Substituting \(x=-a/(2t),y=b/(2t),z=c/(2t)\) into the general distance formula of Lemma 7.2 gives

\[
I_aN^2=\frac{R^2+a^2+b^2+c^2}{4}
-\frac{-a^3+b^3+c^3}{4t}+\frac{abc}{2t}.
\]

We also have

\[
\left(\frac R2+r_a\right)^2
=\frac{R^2}{4}+\frac{abc}{4t}+\frac{\Delta^2}{t^2}.
\]

Heron's formula gives \(\Delta^2=\sigma t(\sigma-b)(\sigma-c)\), while direct expansion gives

\[
4\sigma(\sigma-b)(\sigma-c)
=t(a^2+b^2+c^2)+a^3-b^3-c^3+abc.
\]

Substitution shows that the two expressions coincide. \(\square\)

**Lemma 7.4｜Center-distance tangency criterion｜`PROVED_HERE`.** Let two circles of positive radii \(r_1,r_2\) have center distance \(d\). If \(d=r_1+r_2\), the circles have a unique external tangency on the center segment. If \(r_1\ne r_2\) and \(d=|r_1-r_2|\), they have a unique internal tangency on the center line. In both cases, the common tangent is perpendicular to the center line. If \(d=0\) and \(r_1=r_2\), the two circles are identical and no unique contact point exists.

**Proof.** In the external case, choose \(T\) on the center segment whose distances from the two centers are \(r_1,r_2\). Any common point \(X\) satisfies \(d\le r_1+r_2=d\) by the triangle inequality; equality forces \(X=T\) and collinearity of the three points. For internal tangency, suppose \(r_1>r_2\) and choose \(T\) on the larger circle on the side toward the smaller center. The distances of \(T\) from the two centers are respectively \(r_1,r_2\), and the same equality condition in the triangle inequality excludes every other common point. Since \(TC_1\) and \(TC_2\) are collinear, the line through \(T\) perpendicular to the center line is perpendicular to both radii and is therefore a common tangent. In the final concentric, equal-radius case, the two circle equations are identical. \(\square\)

### 8. B3-THM-11: Feuerbach's Theorem

```yaml
id: B3-THM-11
kind: THEOREM
status: ACTIVE
title_zh: Feuerbach 定理
title_en: Feuerbach's theorem
aliases: [费尔巴哈定理, 九点圆相切定理, Feuerbach]
sector: T02
definition: 九点圆与内切圆内切及与三旁切圆外切；非等边接触点坐标／nine-point circle tangencies and non-equilateral contact coordinates
domain: 非退化三角形；唯一内切 Feuerbach 点仅限非等边；三个旁切圆均纳入／nondegenerate triangle; unique internal Feuerbach point only for non-equilateral; all three excircles included
degeneracy: 等边时内切圆与九点圆重合且 F 坐标式为零；旁切圆外切仍成立／equilateral incircle equals nine-point circle and F triple vanishes; excircle tangencies persist
sources: [B3-S01 §6.2–§6.3 and §6.4 exercise 3 printed 77–79 and 90 PDF 85–87 and 98 PASSAGES]
evidence: [PROVED_HERE, SYMBOLIC_CERTIFICATE B3-DM-43, FINITE_COMPUTED local B3-DM-44]
dependencies: [B3-AX-01, B3-AX-02, B3-AX-03, B3-THM-06, Lemma 3.1, Lemma 7.1, Lemma 7.2, Lemma 7.3, Lemma 7.4]
dedup_key: center-distance identities R/2-r and R/2+ra with equilateral split
verification: [B3-DM-43, B3-DM-44]
non_entailments: 等边不指定唯一 Feuerbach 点；不把坐标验算当作一般证明；不采用零分母公切线式／no unique equilateral Feuerbach point; computation is not the general proof; zero-denominator tangent formulas rejected
revision: R4-v0.1@2026-12-07
```

**Exact statement.** In a nondegenerate triangle \(ABC\), the nine-point circle is externally tangent to every excircle. If the triangle is non-equilateral, the nine-point circle and incircle have a unique internal tangency. Their contact point \(F\) is called the Feuerbach point and satisfies

\[
F=(\sigma-a)(b-c)^2:(\sigma-b)(c-a)^2:(\sigma-c)(a-b)^2.
\]

If the triangle is equilateral, the incircle and nine-point circle are identical, and no unique internal contact can be selected; the formula becomes \(0:0:0\) and is not used to define \(F\). The external tangencies with all three excircles remain valid in the equilateral case.

**Proof: the four tangencies.** By the R3 nine-point-circle theorem, the nine-point circle has center \(N\) and radius \(\rho=R/2\). Lemma 7.2 gives \(IN=|\rho-r|\), while Lemma 7.1 gives \(\rho\ge r\), with equality exactly in the equilateral case. Hence \(IN=\rho-r>0\) for a non-equilateral triangle, and Lemma 7.4 shows that the incircle lies inside the nine-point circle with a unique internal tangency. In the equilateral case, \(I=N\) and \(r=\rho\), so the circles coincide.

For the \(A\)-excircle, Lemma 7.3 gives

\[
I_aN=\rho+r_a.
\]

By Lemma 7.4, it has a unique external tangency with the nine-point circle at the point

\[
F_a=\frac{r_aN+\rho I_a}{\rho+r_a}
\]

on the center segment. Cyclic substitution covers the other two excircles, and these formulas do not depend on a non-equilateral hypothesis.

**Proof: coordinates of the non-equilateral Feuerbach point.** Put \(\widetilde I=(a,b,c)\), let \(\widetilde N\) be the coordinate triple of \(N\) from Lemma 3.1, and write

\[
\widetilde F=
((\sigma-a)(b-c)^2,(\sigma-b)(c-a)^2,(\sigma-c)(a-b)^2).
\]

Direct expansion gives

\[
\widetilde N-abc\,\widetilde I=-2\sigma\widetilde F,
\]

together with

\[
\sum\widetilde N=16\Delta^2,\qquad
\sum\widetilde I=2\sigma,\qquad
\sum\widetilde F=abc-8(\sigma-a)(\sigma-b)(\sigma-c)=8\Delta(\rho-r).
\]

The last expression is strictly positive in the non-equilateral case, so \(\widetilde F\) is a nonzero triple with nonzero coordinate sum. The relations above yield

\[
\rho\frac{\widetilde I}{2\sigma}
-r\frac{\widetilde N}{16\Delta^2}
=\frac{\widetilde F}{8\Delta},
\qquad
\rho-r=\frac{\sum\widetilde F}{8\Delta}.
\]

Dividing the two expressions shows that the affine normalization of \(\widetilde F\) is

\[
\frac{\rho I-rN}{\rho-r}
=N+\frac{\rho}{\rho-r}(I-N),
\]

which is the unique contact point on the center line in the internal-tangency case. Hence \(\widetilde F\) gives precisely the homogeneous barycentrics of \(F\). Lemma 7.4 determines the unique common tangent, perpendicular to \(NI\). \(\square\)

**Special and degenerate cases.** A non-equilateral isosceles triangle retains a unique internal contact; for example, if \(b=c\), the coordinates reduce to \(F=0:1:1\), the midpoint of \(BC\). A right triangle changes none of the center-distance identities. In the equilateral case, \(\rho=r\), \(I=N\), the incircle and nine-point circle coincide, \(\widetilde F=0:0:0\), and all three excircles remain externally tangent to the nine-point circle. A degenerate triangle violates a strict triangle inequality, so the positive Heron area, incenter and nine-point-circle interfaces are outside this card's domain.

**Exercise B3-EX-11.** For \(A=(0,0)\), \(B=(4,0)\) and \(C=(0,3)\), verify the center distance, radii and contact coordinates for the incircle and nine-point circle.

**Solution.** This triangle has \(R=5/2,r=1,\rho=5/4\), and

\[
I=(1,1),\qquad N=(1,3/4),\qquad IN=1/4=\rho-r.
\]

The circles are therefore internally tangent. The coordinate formula gives

\[
F=(6-5)(3-4)^2:(6-3)(4-5)^2:(6-4)(5-3)^2=1:3:8.
\]

Affine normalization gives \(F=(1,2)\). It satisfies \(IF=1=r\) and \(NF=5/4=\rho\), and \(I,N,F\) are collinear, so it is indeed the common contact point.

### 9. Special-Triangle and Degeneracy Ledger

| Object / theorem card | General / isosceles | Equilateral | Right | Other boundaries |
|---|---|---|---|---|
| coordinates and center functions | cyclic, mirror and positive-scaling rules unchanged | conditional coincidences do not merge definitions; the original \(F\) expression is rejected | \(O,H\) may have zero coordinates but not zero triples | all denominators and coordinate sums are checked before cancellation |
| `B3-THM-08` | positive tangent lengths and Ceva; on the symmetry axis in the isosceles case | \(Ge=G\) | no additional exception | tangent-length system fails in a degenerate triangle |
| `B3-THM-09` | corresponding excircle contacts; on the symmetry axis in the isosceles case | \(Na=G\) | no additional exception | not conflated with the other Nagel theorem |
| `B3-THM-10` | ratio and rank arguments unchanged | symmedians equal medians and \(K=G\) | no tangent formula is used and the proof does not degenerate | pedals may be collinear or coincident; infinite \(P\) rejected |
| `B3-THM-11` | four tangencies; unique \(F\) for non-equilateral isosceles triangles | incircle equals nine-point circle; all three excircles remain externally tangent | center-distance formulas unchanged | equilateral \(\widetilde F\) is the zero triple; degenerate triangles rejected |

Acceptance in this round requires the general proofs to cover all these cases. In particular, coincidences in an equilateral triangle do not erase distinct constructions, degeneracy of the pedal triple does not prevent its centroid from being defined, and a zero triple cannot be silently promoted to legitimate center coordinates by cancellation or numerical limiting.

### 10. Verification Interfaces and Stopping Line

`B3-DM-37` checks center functions, coordinate sums and independent Cartesian center constructions. `B3-DM-38—40` provide respectively the Gergonne contact/Ceva certificate, Gergonne special cases and the Nagel contact/Ceva certificate. `B3-DM-41—42` check the symmedian reflection ratio, pedal-centroid equations and rank. `B3-DM-43—44` check both families of center-distance identities, contact-point relations, general, isosceles, equilateral and right-triangle instances, and expected rejections. Every program result is recorded only as `SYMBOLIC_CERTIFICATE` or `FINITE_COMPUTED local`; `PROVED_HERE` comes from the general proofs in Sections 3—8.

This round adds only *Core Theorems II* and the R4 verification layer, without rewriting historical R1/R2/R3 conclusions. There are no theorem-dependency edges among the four new cards: they refer only to R2, R3 and the preliminary lemmas of this file, so no card-dependency cycle exists. No corpus has been added, no R7 object card has been created, no R5 treatise text has been developed, and no closure rating has been awarded. The round stops after actual extraction and re-verification.
