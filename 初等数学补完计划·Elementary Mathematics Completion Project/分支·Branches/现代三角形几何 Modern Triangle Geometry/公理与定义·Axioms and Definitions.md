# B3《公理与定义》v0.1

**轮次：R2｜状态：本轮施工正文｜语言：中文在前，英文完整同步**

本文件只建立后续卡片可调用的公理、定义、坐标接口和派生构造定义域。它不授予 L2，不把 R1 的有限计算升级为一般定理，也不进入 R3 的核心定理施工。

## 中文版

### 1. 本轮范围与证据纪律

本轮的停止线是：参照三角形、有向量、相似与圆的基础接口，齐次重心和三线坐标，行列式，中心函数，以及派生构造的精确定义。Ceva、Menelaus、Euler、九点圆、Simson 等定理正文不在本轮；Euler 线、九点圆和 Simson 定理即使出现在来源段落或退化背景中，也不因此获得本轮证明。

本轮新增标记 `DEFINED_HERE`，只表示项目内作出的定义性约定，不表示外部来源逐字采用同一定义。一般证明记为 `PROVED_HERE`，外部标准 Euclidean 接口记为 `STANDARD_EXTERNAL`，精确代数实例记为 `SYMBOLIC_CERTIFICATE`，有限实例记为 `FINITE_COMPUTED local`。后两者只覆盖明示输入和化简规则。

| 标记 | 本轮含义 | 不能推出 |
|---|---|---|
| `DEFINED_HERE` | 项目内明确规定的对象、记号和定义域 | 外部文献采用完全相同的定义 |
| `PROVED_HERE` | 已给出不依赖有限枚举的一般证明 | 外部独立审稿或整支闭合 |
| `STANDARD_EXTERNAL` | 作为 Euclidean 正典接口使用，不在本轮重建整个公理体系 | 本项目已证明其全部背景理论 |
| `SYMBOLIC_CERTIFICATE` | 对指定恒等式或有限符号实例完成精确化简 | 对未覆盖定义域的一般正确性 |
| `FINITE_COMPUTED local` | 对指定有限输入完成项目内计算 | 一般定理或外部独立复核 |

本文件遵守[《施工校准与勘误》](施工校准与勘误·Construction%20Calibration%20and%20Corrections.md)和[《语料冻结与卡片规范》](语料冻结与卡片规范·Corpus%20Freeze%20and%20Card%20Schemas.md)。所有分母、零三元组、坐标和、参数端点与平方根分支都按约去因子之前的原式检查。

### 2. 来源核读与冻结边界

R2 没有扩大 R1 的语料冻结范围。下表段落均属于 `B3-S01`，来源为 Paul Yiu，*Introduction to the Geometry of the Triangle*，Version 13.0411，April 2013；PDF 页序沿用 R1 的同一文件，其 SHA256 为 `3fd970c3a7cabb180fd187df466f7463164e7a1746aae28e646eaaaaa20215fa`。核读等级只对下列实际读取段落记为 `PASSAGES`。

| 来源段落 | 印刷页 | PDF 页序 | R2 用途 |
|---|---:|---:|---|
| §2.1.1–§2.1.2 | 15–16 | 23–24 | 位似、中点三角形和重心接口 |
| §2.1.3 | 16 | 24 | 反补三角形的名称与位似背景 |
| §2.2.1–§2.2.2 | 17 | 25 | 中途三角形、垂足与垂三角形定义 |
| §3.1.1–§3.1.2 | 25–26 | 33–34 | 齐次／绝对重心坐标和边线 |
| §3.2 | 29 | 37 | 塞瓦线、迹及其坐标 |
| §3.4.1–§3.4.2 | 33–34 | 41–42 | Conway 记法和摆角公式 |
| §4.1.1、§4.2.1–§4.2.2、§4.3 | 41、44、46 | 49、52、54 | 两点式直线、无穷远和交点 |
| §4.4 | 50 | 58 | 垂足点与垂足三角形坐标 |
| §4.5.1 | 54–55 | 62–63 | 外接圆切线与切线三角形 |
| §4.6.1 | 58 | 66 | 旁心三角形定义 |
| §5.1 练习 5 的定义句 | 64 | 72 | 外接塞瓦三角形及第二交点公式 |

`B3-CAL-01` 继续有效：本文件统一使用“外接塞瓦三角形／circumcevian triangle”，不回写旧《测绘》的“外心”误字。ETC Part 1 的 X(1)—X(18) 仍只承担 R1 已冻结的核选用途。ETC glossary、其他分页和网页没有因本轮检索而自动纳入；因此第 8 节是项目内中心函数接口，不宣称逐字复制 ETC 定义。反垂足构造在冻结段落中未找到可直接核读的命名定义，第 9 节只给出“项目暂用反垂足构造”，不建立正式对象卡。

### 3. 参照三角形、有向量与度量公理

**B3-AX-01｜参照与有向量｜`DEFINED_HERE`。** 在实 Euclidean 平面及其射影完备化中，固定非退化参照三角形 \(ABC\)。令

\[
a=|BC|>0,\qquad b=|CA|>0,\qquad c=|AB|>0,
\]

并令严格三角不等式 \(a<b+c\)、\(b<c+a\)、\(c<a+b\) 始终成立。有向直线 \(\ell\) 选定单位方向后，点 \(X\) 的一维坐标记为 \(t_\ell(X)\)，有向长度定义为

\[
\overline{XY}_{\ell}=t_\ell(Y)-t_\ell(X).
\]

反转 \(\ell\) 的方向会使所有有向长度变号；普通长度 \(|XY|\) 不变。有向面积定义为

\[
[XYZ]=\frac12\det(Y-X,Z-X),
\]

并满足双线性、交错性和循环置换不变性。记二倍有向面积 \(S=2[ABC]\)；非退化性等价于 \(S\ne0\)，而通常取正值的面积量是 \(|S|\)。

相似变换定义为保持所有普通长度之比的非退化仿射变换，比例 \(k\ne0\)；直接相似保持有向面积符号，反向相似使其变号。位似 \(h(T,k)\) 定义为 \(X\mapsto T+k(X-T)\)，仅在 \(k\ne0\) 时作为相似变换。圆 \(O(R)\) 的定义域为 \(R>0\)，其幂为

\[
\Pi_O(P)=|P-O|^2-R^2.
\]

过圆上一点 \(Q\) 的切线是唯一过 \(Q\) 且垂直于 \(OQ\) 的直线。从圆外一点 \(P\) 作切线时，\(\Pi_O(P)>0\) 给出两条、\(\Pi_O(P)=0\) 给出在 \(P\) 处的一条、\(\Pi_O(P)<0\) 给出零条实切线；程序不得无说明地选择其中一支。

**B3-AX-02｜Conway 量｜`DEFINED_HERE`。** 定义

\[
S_A=\frac{b^2+c^2-a^2}{2},\qquad
S_B=\frac{c^2+a^2-b^2}{2},\qquad
S_C=\frac{a^2+b^2-c^2}{2}.
\]

**命题 3.1｜`PROVED_HERE`。** 下列恒等式在非退化参照三角形上成立：

\[
S_A+S_B=c^2,\qquad S_B+S_C=a^2,\qquad S_C+S_A=b^2,
\]

\[
S_AS_B+S_BS_C+S_CS_A=S^2.
\]

**证明。** 前三式由定义直接相加。由余弦定理，\(S_A=bc\cos A\)，且 \(|S|=bc\sin A\)；循环关系与代数展开给出第四式。也可直接利用

\[
S^2=\frac{2(a^2b^2+b^2c^2+c^2a^2)-(a^4+b^4+c^4)}4
\]

展开验证。这里使用的是非退化 Heron 恒等式，不依赖任何特殊三角形。\(\square\)

直角 \(A=\pi/2\) 等价于 \(S_A=0\)，循环类推。等腰或等边本身不使上述接口失效。

### 4. 齐次重心与仿射规范化

**B3-AX-03｜齐次重心三元组｜`DEFINED_HERE`。** 非零三元组 \(p=(x:y:z)\) 与 \(\lambda p=(\lambda x:\lambda y:\lambda z)\) 在 \(\lambda\ne0\) 时表示同一射影对象；\((0:0:0)\) 永远拒绝。记坐标和 \(s(p)=x+y+z\)。

若 \(s(p)\ne0\)，其仿射规范化和对应有限点定义为

\[
\widehat p=\frac1{s(p)}(x,y,z),\qquad
\Phi(p)=\frac{xA+yB+zC}{s(p)}.
\]

若 \(s(p)=0\)，不得使用上述两式；该对象按第 5 节的无穷远方向处理。

**命题 4.1｜仿射权重与有向面积｜`PROVED_HERE`。** 对任意有限点 \(P\)，存在唯一三元组 \((\alpha,\beta,\gamma)\) 使得

\[
P=\alpha A+\beta B+\gamma C,\qquad \alpha+\beta+\gamma=1.
\]

并且

\[
[PBC]=\alpha[ABC],\qquad [PCA]=\beta[ABC],\qquad [PAB]=\gamma[ABC].
\]

因此 \(P\) 的齐次重心坐标为

\[
P=[PBC]:[PCA]:[PAB].
\]

**证明。** 把 \(C\) 作为仿射原点，\(A-C\) 与 \(B-C\) 因非退化性而线性无关。于是

\[
P-C=\alpha(A-C)+\beta(B-C)
\]

唯一确定 \(\alpha,\beta\)，再令 \(\gamma=1-\alpha-\beta\)，即得唯一仿射权重。利用有向面积的双线性和交错性，

\[
[PBC]=\alpha[ABC]+\beta[BBC]+\gamma[CBC]=\alpha[ABC],
\]

其余两式由循环置换得到。三面积之和为 \([ABC]\ne0\)，故面积三元组非零且坐标和非零；乘同一非零因子不改变其射影类。\(\square\)

**推论 4.2｜`PROVED_HERE`。** 对有限点，仿射规范化与面积坐标相容；对任意非零缩放 \(\lambda\)，\(\Phi(\lambda p)=\Phi(p)\)。若 \(x=0\)，则射影点位于直线 \(BC\) 上；对有限点这也等价于 \([PBC]=0\)。

### 5. 零坐标和与无穷远方向

**B3-AX-04｜方向映射｜`DEFINED_HERE`。** 对任意非零三元组 \(p=(x:y:z)\)，定义形式向量

\[
\delta(p)=xA+yB+zC.
\]

当 \(s(p)=0\) 时，\(\delta(p)\) 是普通 Euclidean 方向向量，不是有限点的位置向量；其射影类称为无穷远方向。无穷远线为

\[
L_\infty:x+y+z=0.
\]

**命题 5.1｜零坐标和非退化性｜`PROVED_HERE`。** 若 \(s(p)=0\) 且 \(\delta(p)=0\)，则 \(x=y=z=0\)。反之，每个非零零坐标和三元组都给出非零方向，并且 \(\delta(\lambda p)=\lambda\delta(p)\)。

**证明。** 在 \(s(p)=0\) 下，

\[
\delta(p)=x(A-C)+y(B-C).
\]

由于 \(A-C\) 与 \(B-C\) 线性无关，\(\delta(p)=0\) 蕴含 \(x=y=0\)，再由坐标和为零得到 \(z=0\)。缩放假说是直接计算。\(\square\)

任一普通方向 \(d\) 都可唯一写成 \(d=u(A-C)+v(B-C)\)，其无穷远坐标为 \(u:v:-u-v\)。若 \(p\) 为有限点、\(q\) 为无穷远方向，则 \(p+tq\) 的坐标和仍为 \(s(p)\)，故对所有标量 \(t\) 都是有限点；当 \(t\to\infty\) 时，其射影极限为 \(q\)。这给出过有限点且平行于固定方向的统一参数化。

### 6. 直线、交点与共线行列式

**B3-AX-05｜对偶直线坐标｜`DEFINED_HERE`。** 非零系数三元组 \(\ell=(l:m:n)\) 在非零缩放下定义射影直线

\[
\ell^\vee=\{(x:y:z):lx+my+nz=0\}.
\]

直线系数同样按射影类理解。两个不同点 \(p,q\) 的连线和两条不同直线 \(\ell,m\) 的交点分别定义为

\[
p\vee q=p\times q,\qquad \ell\wedge m=\ell\times m.
\]

若叉积为零，说明输入在射影意义下相同，相应“唯一连线”或“唯一交点”构造必须拒绝，而不是返回零三元组。

**定理 6.1｜统一共线判据｜`PROVED_HERE`。** 对任意三个齐次重心三元组 \(p_i=(x_i:y_i:z_i)\)，无论它们是有限点还是无穷远方向，都有

\[
\operatorname{Coll}(p_1,p_2,p_3)
\quad\Longleftrightarrow\quad
\det\begin{pmatrix}
x_1&y_1&z_1\\
x_2&y_2&z_2\\
x_3&y_3&z_3
\end{pmatrix}=0.
\]

**证明。** 若三点共线，则存在非零系数向量 \(\ell\) 与三个行向量都正交，因此行矩阵有非零右核，行列式为零。反之，若行列式为零，则行矩阵秩至多为二，存在非零 \(\ell\) 与三行都正交；它定义一条通过三对象的射影直线。整个论证只使用线性代数，对坐标和没有任何要求，所以同时覆盖有限点与无穷远方向。将任一行乘以非零 \(\lambda\) 会使行列式乘 \(\lambda\)，不改变零性。\(\square\)

**推论 6.2｜平行与交点｜`PROVED_HERE`。** 两条不同普通直线的交点位于 \(L_\infty\) 上当且仅当它们平行。若交点坐标和为零，就只能解释为方向，不能代入仿射规范化。三点中有重复点时，定理 6.1 仍正确给出退化共线；若要求“非退化三角形”，还必须另行检查两两不同和行列式非零。

### 7. 三线坐标与重心坐标换算

**B3-AX-06｜有向距离和三线坐标｜`DEFINED_HERE`。** 对有限点 \(P\)，令 \(d_a,d_b,d_c\) 分别为其到有向边线 \(BC,CA,AB\) 的有向距离，符号由相应边线方向与参照三角形方向固定。则

\[
d_a=\frac{2[PBC]}a,\qquad
d_b=\frac{2[PCA]}b,\qquad
d_c=\frac{2[PAB]}c.
\]

任一与 \((d_a,d_b,d_c)\) 相差共同非零因子的三元组称为 \(P\) 的齐次三线坐标。距离的几何解释只直接适用于有限点；对无穷远方向，只保留下面的代数射影扩张。

**定理 7.1｜换算相容性｜`PROVED_HERE`。** 齐次三线坐标到齐次重心坐标的换算为

\[
(x:y:z)_{\mathrm{tri}}\longmapsto(ax:by:cz)_{\mathrm{bary}},
\]

逆换算为

\[
(X:Y:Z)_{\mathrm{bary}}\longmapsto
\left(\frac Xa:\frac Yb:\frac Zc\right)_{\mathrm{tri}}.
\]

**证明。** 对有限点，命题 4.1 给出 \([PBC]:[PCA]:[PAB]\) 是重心坐标；代入有向距离公式得到

\[
[PBC]:[PCA]:[PAB]=ad_a:bd_b:cd_c.
\]

共同因子 \(1/2\) 和任意三线缩放都不影响射影类。因为 \(a,b,c>0\)，两个映射均把非零三元组送到非零三元组，且互为逆映射。代数式不依赖距离是否有限，故可一致扩张到整个射影平面。\(\square\)

**推论 7.2｜`PROVED_HERE`。** 三线坐标表示的对象为无穷远方向，当且仅当

\[
ax+by+cz=0.
\]

顶点处允许恰有两个距离坐标为零；三个坐标全零仍然拒绝。边上点、顶点和无穷远方向不需要另造换算公式。

### 8. 中心函数与循环构造

**B3-AX-07｜项目内中心函数接口｜`DEFINED_HERE`。** 设 \(D\) 是由正边长和严格三角不等式组成的定义域，或其在循环置换、交换 \(b,c\) 和正尺度缩放下稳定的子域。函数 \(f:D\to\mathbb R\) 称为本项目的中心函数，如果：

1. 存在 \(h\in\mathbb R\)，使 \(f(\lambda a,\lambda b,\lambda c)=\lambda^h f(a,b,c)\) 对所有 \(\lambda>0\) 和相应定义域成立；
2. \(f(a,c,b)=f(a,b,c)\)；
3. 原式的所有分母和参数分支均已在 \(D\) 上明示。

其循环三元组为

\[
F_f(a,b,c)=f(a,b,c):f(b,c,a):f(c,a,b).
\]

在具体三角形上，首先要求该三元组非零；若坐标和非零，可解释为有限中心，若坐标和为零，只能解释为形式中心方向，不能仿射规范化。这里允许 \(h\in\mathbb R\) 是项目接口选择，不声称与未纳入的 ETC glossary 逐字一致，也不默认 \(f\) 连续。

**命题 8.1｜循环与镜像相容性｜`PROVED_HERE`。** 在共同可允许定义域上，循环三元组与顶点循环记号相容；交换 \(b,c\) 不改变 \(f(a,b,c)\) 的第一坐标，并与其余两个顶点的交换相容。正尺度缩放把整个三元组乘以 \(\lambda^h\)，所以不改变射影对象。

**证明。** 循环性由 \(F_f\) 的三个分量定义直接得到。条件 \(f(a,c,b)=f(a,b,c)\) 消除以 \(A\) 为锚点时 \(B,C\) 的镜像歧义；对其余顶点使用同一循环规则。缩放时三个分量具有共同次数 \(h\)，故提取共同因子 \(\lambda^h\)。\(\square\)

| 有限中心例 | 第一坐标函数 \(f(a,b,c)\) | 次数 \(h\) | 本轮用途 |
|---|---|---:|---|
| 重心 | \(1\) | \(0\) | 检查循环和仿射规范化 |
| 内心 | \(a\) | \(1\) | 检查正尺度和正坐标和 |
| 外心 | \(a^2S_A\) | \(4\) | 检查直角时零坐标而非零三元组 |
| 垂心 | \(S_BS_C\) | \(4\) | 检查直角顶点与退化分支 |

不同函数只有在共同次数、共同参数分支和共同可允许定义域上，才能直接相加或混合坐标。函数整体非零不排除某个特殊三角形给出零三元组；例如项目测试函数 \((a-b)(a-c)\) 在等边三角形上产生零三元组，必须拒绝。约去因子后的式子不能反向扩大原式定义域，可约奇点也不自动获得几何连续延拓。

### 9. 基础派生构造及定义域

**B3-AX-08｜构造总规则｜`DEFINED_HERE`。** 以下构造先给出射影或仿射对象，再单独给出“非退化三角形”条件。逐点可构造不等于三点两两不同，不等于三点不共线，也不等于全部为有限点。

**位似、中途与反补。** 对有限 \(P\)，\(P\) 的中途三角形是 \(h(P,1/2)(ABC)\)，中点三角形是 \(h(G,-1/2)(ABC)\)，也就是三边中点组成的三角形；二者分别因比例 \(1/2\) 和 \(-1/2\) 非零而非退化。对任意齐次 \(P=x:y:z\)，令 \(s=x+y+z\)，项目内反补映射定义为

\[
\operatorname{AC}(P)=(s-2x:s-2y:s-2z).
\]

对有限 \(P\)，它就是 \(P\mapsto3G-2P=h(G,-2)(P)\)；对无穷远方向，它把方向乘以 \(-2\)。输出坐标和为 \(s\)，且零三元组只在输入为零三元组时出现，故该射影映射在整个已定义输入上有效。

**塞瓦线与迹。** 设 \(P=x:y:z\)。当 \(P\ne A\) 时，\(AP\) 有定义，且其在 \(BC\) 上的迹为 \(0:y:z\)；其余两个迹循环得到

\[
A_P=0:y:z,\qquad B_P=x:0:z,\qquad C_P=x:y:0.
\]

完整塞瓦构造首先要求 \(P\notin\{A,B,C\}\)。射影塞瓦三角形非退化当且仅当

\[
\det(A_P,B_P,C_P)=2xyz\ne0.
\]

若还要求三个迹均为有限点，则另需 \(y+z\ne0\)、\(z+x\ne0\)、\(x+y\ne0\)。本节没有使用或证明 Ceva 定理。

**垂足与垂三角形。** 对有限 \(P=u:v:w\)，过 \(P\) 作三边线的垂线，其交点称为三个垂足点；坐标为

\[
A[P]=(0:S_Cu+a^2v:S_Bu+a^2w),
\]

\[
B[P]=(S_Cv+b^2u:0:S_Av+b^2w),
\]

\[
C[P]=(S_Bw+c^2u:S_Aw+c^2v:0).
\]

单个垂足点始终按有限点构造；非退化垂足三角形另要求三点两两不同且行列式非零。无穷远方向不能唯一确定“过该点的普通垂线”，故不直接套用本构造。垂心 \(H\) 的垂足三角形称为垂三角形，其顶点为

\[
(0:S_C:S_B),\qquad(S_C:0:S_A),\qquad(S_B:S_A:0).
\]

其行列式为 \(2S_AS_BS_C\)，所以非退化垂三角形恰好要求参照三角形无直角；直角时两个垂足退到直角顶点。Simson 退化分类留待 R3，不在本轮预用。

**外接塞瓦三角形。** 设 \(P=u:v:w\notin\{A,B,C\}\)，三条塞瓦线与外接圆的第二个交点可写为

\[
A^{(P)}=\left(-\frac{a^2vw}{c^2v+b^2w}:v:w\right),
\]

\[
B^{(P)}=\left(u:-\frac{b^2wu}{a^2w+c^2u}:w\right),
\]

\[
C^{(P)}=\left(u:v:-\frac{c^2uv}{b^2u+a^2v}\right).
\]

例如 \(A^{(P)}\) 的分母 \(c^2v+b^2w=0\) 表示 \(AP\) 是在 \(A\) 处的切线，此时第二交点与 \(A\) 重合；要求“异于原顶点的第二交点”时必须拒绝该分母。完整非退化外接塞瓦三角形还要求三个第二交点两两不同且行列式非零。上述坐标由直线参数代入外接圆方程

\[
a^2yz+b^2zx+c^2xy=0
\]

得到，详见 R2 符号证书；本轮不采用来源练习中关于相似或透视的后续断言。

**旁心三角形。** 三个旁心分别由一内角平分线与另外两个外角平分线确定，其重心坐标为

\[
I_a=-a:b:c,\qquad I_b=a:-b:c,\qquad I_c=a:b:-c.
\]

严格三角不等式给出 \(-a+b+c>0\)、\(a-b+c>0\)、\(a+b-c>0\)，故三者均可仿射规范化。其行列式为 \(4abc\ne0\)，所以非退化参照三角形的旁心三角形总非退化。

**切线三角形。** 外接圆在 \(A,B,C\) 处的切线分别为

\[
c^2y+b^2z=0,\qquad c^2x+a^2z=0,\qquad b^2x+a^2y=0.
\]

相应两两交点组成切线三角形

\[
A'=-a^2:b^2:c^2,\qquad B'=a^2:-b^2:c^2,\qquad C'=a^2:b^2:-c^2.
\]

其坐标和分别为 \(2S_A,2S_B,2S_C\)，行列式为 \(4a^2b^2c^2\ne0\)。因此它作为射影三角形总非退化；作为有限仿射三角形则要求 \(S_AS_BS_C\ne0\)，即参照三角形无直角。直角时恰有一个顶点成为无穷远方向。

**项目暂用反垂足构造。** 对有限 \(P\notin\{A,B,C\}\)，分别过 \(A,B,C\) 作垂直于 \(PA,PB,PC\) 的直线。两两交点若存在，则组成项目暂用的反垂足构造。有限非退化版本要求三直线两两不平行且不共点；任一平行或共点情形都列入退化记录。特别地，\(P=O\) 时这三条线就是外接圆在 \(A,B,C\) 处的切线，所以该构造与上述切线三角形一致，并继承直角例外。本命名在冻结来源内尚未完成核读，不建立正式对象谱系。

### 10. Kiepert 齐次参数与端点

**B3-AX-09｜Conway—Kiepert 参数化｜`DEFINED_HERE`。** 对 \(BC\) 上具有相同有向摆角的构造，Conway 公式给出 \(A\) 侧顶点

\[
A(t)=(-a^2:S_C+t:S_B+t),
\]

其中在非端点三角函数图中 \(t=S\cot\theta\)。循环得到

\[
B(t)=(S_C+t:-b^2:S_A+t),
\]

\[
C(t)=(S_B+t:S_A+t:-c^2).
\]

三顶点的坐标和均为 \(2t\)。因此 \(t=0\) 给出三个无穷远方向，不能当作有限等腰三角形的普通顶点。

为统一覆盖 \(t=0\) 和 \(t=\infty\)，改用不为零的齐次参数 \(u:v\)：

\[
A(u:v)=(-a^2v:S_Cv+u:S_Bv+u),
\]

\[
B(u:v)=(S_Cv+u:-b^2v:S_Av+u),
\]

\[
C(u:v)=(S_Bv+u:S_Av+u:-c^2v).
\]

当 \(v\ne0\) 时对应 \(t=u/v\)；当 \(v=0\) 时三顶点分别为 \(0:1:1\)、\(1:0:1\)、\(1:1:0\)，即中点三角形。齐次参数 \((0:0)\) 拒绝；此外任意 \(u:v\) 都不会产生零三元组顶点。

**定理 10.1｜Kiepert 构造的完整代数退化判据｜`PROVED_HERE`。** 令 \(Q=a^2+b^2+c^2\)。上述三顶点的行列式为

\[
D_K(u,v)=2u\left(u^2+Quv+3S^2v^2\right).
\]

所以非退化射影 Kiepert 三角形当且仅当 \(D_K(u,v)\ne0\)；有限非退化版本还要求 \(u\ne0\)。

**证明。** 对三顶点矩阵直接作行列式展开，并用命题 3.1 的 \(S_AS_B+S_BS_C+S_CS_A=S^2\) 化简，即得 \(D_K\)。三顶点坐标和均为 \(2u\)，故 \(u=0\) 时三者都在 \(L_\infty\) 上；若 \(u\ne0\)，三者均为有限点。行列式非零等价的非退化性由定理 6.1 得到。\(\square\)

二次因子的判别式为

\[
\Delta_K=Q^2-12S^2
=2\big((a^2-b^2)^2+(b^2-c^2)^2+(c^2-a^2)^2\big)\ge0.
\]

因此除 \(u=0\) 外，二次因子在相应实参数根处还给出一个或两个退化分支。等边时 \(\Delta_K=0\)，二重根为 \(u/v=-Q/2\)，三个顶点都化为 \(1:1:1\)。端点 \(v=0\) 的行列式为 \(2u^3\ne0\)，与“中点三角形非退化”一致。直接使用 \(S\cot\theta\) 的图不包含这些端点，不能把端点结论冒充原三角函数表达式的定义域。

### 11. 退化、分支和复合构造停止规则

**B3-AX-10｜先检查、后化简｜`DEFINED_HERE`。** 复合构造按依赖顺序逐层检查。上一层若只产生无穷远方向，下一层若要求有限点就必须停止；上一层若产生退化三角形，下一层若要求非退化参照三角形也必须停止。不得用后续坐标公式“碰巧非零”替代几何前提。

| 例外或分支 | 必须检查的条件 | 本轮处理 |
|---|---|---|
| 零三元组 | 三个坐标不全为零 | 拒绝，不解释为任何点或方向 |
| 零坐标和 | \(x+y+z\ne0\) | 非零时规范化；为零时只作方向 |
| 顶点处的塞瓦线 | \(P\notin\{A,B,C\}\) | 顶点使相应连线不唯一，完整构造拒绝 |
| 边上点 | 相应坐标为零 | 允许逐点构造；非退化塞瓦三角形要求 \(xyz\ne0\) |
| 直角 | \(S_A,S_B,S_C\) | 切线三角形有限版和非退化垂三角形拒绝直角 |
| 等腰 | 如 \(b-c\) 等分母或镜像分支 | 等腰本身不拒绝；只在原式或分支要求时分案 |
| 等边 | 零三元组、重合对象和二重根 | 条件重合不升级为一般定义相同 |
| 平行 | 交点坐标和是否为零 | 射影交点可保留；有限交点构造停止 |
| 相切 | 第二交点重数或幂的符号 | 相切与两个不同交点分开，不重复计数 |
| 参数端点 | \(u=0\)、\(v=0\) 及其他行列式零点 | 使用齐次参数分案，不用单一 cot 图包办 |
| 零分母与约因子 | 原式分母先于代数化简检查 | 化简式不继承未证明的定义域扩张 |
| 平方根 | 被开方量和分支 | 实长度取非负主根；多切线或多交点不静默选支 |

有向角在直线问题中按模 \(\pi\) 理解，在射线或旋转问题中必须另行说明模 \(2\pi\) 与方向。等腰造成的镜像重合、等边造成的多个中心重合、相切造成的交点重合，都是特殊条件下的输出关系，不是删除定义域检查的理由。

### 12. 本轮接口清单与后续边界

| 接口 | 内容 | 一般证据状态 |
|---|---|---|
| `B3-AX-01` | 非退化参照、有向长度／面积、相似、圆与切线 | `DEFINED_HERE`；Euclidean 背景为 `STANDARD_EXTERNAL` |
| `B3-AX-02` | Conway 量及度量恒等式 | `DEFINED_HERE`＋`PROVED_HERE` |
| `B3-AX-03` | 齐次重心、仿射权重和面积坐标 | `DEFINED_HERE`＋`PROVED_HERE` |
| `B3-AX-04` | 零坐标和、非零方向与无穷远线 | `DEFINED_HERE`＋`PROVED_HERE` |
| `B3-AX-05` | 直线对偶、叉积、交点和统一行列式 | `DEFINED_HERE`＋`PROVED_HERE` |
| `B3-AX-06` | 三线坐标、有向距离和双向换算 | `DEFINED_HERE`＋`PROVED_HERE` |
| `B3-AX-07` | 项目内中心函数、循环性、齐次性和定义域 | `DEFINED_HERE`＋`PROVED_HERE` |
| `B3-AX-08` | 基础派生构造及退化条件 | `DEFINED_HERE`＋`PROVED_HERE` |
| `B3-AX-09` | Kiepert 齐次参数、端点和行列式判据 | `DEFINED_HERE`＋`PROVED_HERE` |
| `B3-AX-10` | 复合构造的停止与分支规则 | `DEFINED_HERE` |

R2 的一般证明只覆盖本文明示的定义和代数接口。后续卡片只能引用这些已定义术语，或清楚标为外部正典接口的术语。R1 的 B3-DM-01—B3-DM-13 仍是有限验算；R2 的新证书只作为证明的独立代数核查，不取代上述证明。

本轮没有创建正式对象卡、定理卡、方法卡或问题卡，没有启动 ETC 全库抓取，也没有证明 Ceva、Menelaus、Euler、九点圆或 Simson 定理。完成 R2 不授予 L1／L2／L3／L4，不自动进入 R3。

## English Version

### 1. Scope and Evidence Discipline of This Round

The stopping line for this round is: foundational interfaces for the reference triangle, directed quantities, similarity and circles; homogeneous barycentric and trilinear coordinates; determinants; center functions; and precise definitions of derived constructions. The main proofs of Ceva, Menelaus, Euler, the nine-point circle, Simson and related theorems are outside this round. Even when an Euler line, nine-point circle or Simson theorem appears in a source passage or as background to a degeneracy, it does not thereby acquire a proof in this round.

The new marker `DEFINED_HERE` denotes only a stipulation made within the project, not verbatim adoption of the same definition by an external source. General proofs are marked `PROVED_HERE`; standard external Euclidean interfaces are marked `STANDARD_EXTERNAL`; exact algebraic instances are marked `SYMBOLIC_CERTIFICATE`; and finite instances are marked `FINITE_COMPUTED local`. The last two cover only the expressly stated inputs and simplification rules.

| Marker | Meaning in this round | Does not imply |
|---|---|---|
| `DEFINED_HERE` | An object, notation or domain expressly stipulated within the project | Adoption of an identical definition by an external source |
| `PROVED_HERE` | A general proof independent of finite enumeration has been supplied | External independent review or closure of the whole branch |
| `STANDARD_EXTERNAL` | Used as a canonical Euclidean interface without rebuilding the entire axiomatic background here | Proof of all its background theory within this project |
| `SYMBOLIC_CERTIFICATE` | Exact simplification of a specified identity or finite symbolic instance | General correctness over an uncovered domain |
| `FINITE_COMPUTED local` | Project-local computation on specified finite inputs | A general theorem or external independent verification |

This document follows the [Construction Calibration and Corrections](施工校准与勘误·Construction%20Calibration%20and%20Corrections.md) and the [Corpus Freeze and Card Schemas](语料冻结与卡片规范·Corpus%20Freeze%20and%20Card%20Schemas.md). Every denominator, zero triple, coordinate sum, parameter endpoint and square-root branch is checked on the original expression before any factor is cancelled.

### 2. Source Reading and Frozen Boundaries

R2 does not enlarge the corpus frozen in R1. Every passage below belongs to `B3-S01`: Paul Yiu, *Introduction to the Geometry of the Triangle*, Version 13.0411, April 2013. PDF pagination refers to the same file retained in R1, whose SHA256 is `3fd970c3a7cabb180fd187df466f7463164e7a1746aae28e646eaaaaa20215fa`. The reading level `PASSAGES` is assigned only to the passages actually read here.

| Source passage | Printed page | PDF page | Use in R2 |
|---|---:|---:|---|
| §2.1.1–§2.1.2 | 15–16 | 23–24 | Homothety, medial triangle and centroid interfaces |
| §2.1.3 | 16 | 24 | Name and homothetic background of the anticomplementary triangle |
| §2.2.1–§2.2.2 | 17 | 25 | Definitions of midway triangle, pedals and orthic triangle |
| §3.1.1–§3.1.2 | 25–26 | 33–34 | Homogeneous/absolute barycentrics and sidelines |
| §3.2 | 29 | 37 | Cevians, traces and their coordinates |
| §3.4.1–§3.4.2 | 33–34 | 41–42 | Conway notation and the swing-angle formula |
| §4.1.1, §4.2.1–§4.2.2, §4.3 | 41, 44, 46 | 49, 52, 54 | Line through two points, infinity and intersections |
| §4.4 | 50 | 58 | Coordinates of pedals and the pedal triangle |
| §4.5.1 | 54–55 | 62–63 | Circumcircle tangents and the tangential triangle |
| §4.6.1 | 58 | 66 | Definition of the excentral triangle |
| Definition sentence in §5.1, Exercise 5 | 64 | 72 | Circumcevian triangle and second-intersection formulas |

`B3-CAL-01` remains in force: this document uniformly uses “外接塞瓦三角形／circumcevian triangle” and does not rewrite the mistaken “外心” in the historical Survey. ETC Part 1, X(1)—X(18), retains only the checking role frozen in R1. The ETC glossary, later parts and other webpages are not automatically admitted by searches conducted in this round. Section 8 is therefore a project-internal center-function interface and does not claim to reproduce the ETC definition verbatim. No directly readable naming definition of the antipedal construction was found in the frozen passages; Section 9 supplies only a “provisionally named project antipedal construction” and creates no formal object card.

### 3. Reference Triangle, Directed Quantities and Metric Axioms

**B3-AX-01 | Reference and directed quantities | `DEFINED_HERE`.** Work in the real Euclidean plane and its projective completion, with a fixed nondegenerate reference triangle \(ABC\). Let

\[
a=|BC|>0,\qquad b=|CA|>0,\qquad c=|AB|>0,
\]

and require the strict triangle inequalities \(a<b+c\), \(b<c+a\), \(c<a+b\) throughout. On an oriented line \(\ell\), after a unit direction has been chosen, write \(t_\ell(X)\) for the one-dimensional coordinate of \(X\), and define directed length by

\[
\overline{XY}_{\ell}=t_\ell(Y)-t_\ell(X).
\]

Reversing the orientation of \(\ell\) changes the sign of every directed length but leaves the ordinary length \(|XY|\) unchanged. Directed area is defined by

\[
[XYZ]=\frac12\det(Y-X,Z-X),
\]

and is bilinear, alternating and invariant under cyclic permutation. Write \(S=2[ABC]\) for twice the directed area. Nondegeneracy is equivalent to \(S\ne0\), while the ordinarily positive area quantity is \(|S|\).

A similarity is defined as a nondegenerate affine transformation preserving all ratios of ordinary lengths, with ratio \(k\ne0\); a direct similarity preserves the sign of directed area, whereas an opposite similarity reverses it. The homothety \(h(T,k)\) is defined by \(X\mapsto T+k(X-T)\) and counts as a similarity only when \(k\ne0\). A circle \(O(R)\) has domain \(R>0\), and its power is

\[
\Pi_O(P)=|P-O|^2-R^2.
\]

The tangent at a point \(Q\) on a circle is the unique line through \(Q\) perpendicular to \(OQ\). For tangents from a point \(P\), \(\Pi_O(P)>0\) gives two, \(\Pi_O(P)=0\) gives the one at \(P\), and \(\Pi_O(P)<0\) gives no real tangent; a program must not silently select one branch.

**B3-AX-02 | Conway quantities | `DEFINED_HERE`.** Define

\[
S_A=\frac{b^2+c^2-a^2}{2},\qquad
S_B=\frac{c^2+a^2-b^2}{2},\qquad
S_C=\frac{a^2+b^2-c^2}{2}.
\]

**Proposition 3.1 | `PROVED_HERE`.** The following identities hold for a nondegenerate reference triangle:

\[
S_A+S_B=c^2,\qquad S_B+S_C=a^2,\qquad S_C+S_A=b^2,
\]

\[
S_AS_B+S_BS_C+S_CS_A=S^2.
\]

**Proof.** The first three identities follow by direct addition. By the cosine law, \(S_A=bc\cos A\), while \(|S|=bc\sin A\); cyclic relations and algebraic expansion give the fourth identity. Equivalently, expand directly using

\[
S^2=\frac{2(a^2b^2+b^2c^2+c^2a^2)-(a^4+b^4+c^4)}4
\]

This uses the nondegenerate Heron identity and does not depend on any special triangle.\(\square\)

A right angle \(A=\pi/2\) is equivalent to \(S_A=0\), cyclically. Being isosceles or equilateral does not itself invalidate these interfaces.

### 4. Homogeneous Barycentrics and Affine Normalization

**B3-AX-03 | Homogeneous barycentric triples | `DEFINED_HERE`.** A nonzero triple \(p=(x:y:z)\) and \(\lambda p=(\lambda x:\lambda y:\lambda z)\), with \(\lambda\ne0\), represent the same projective object; \((0:0:0)\) is always rejected. Write \(s(p)=x+y+z\).

If \(s(p)\ne0\), its affine normalization and associated finite point are defined by

\[
\widehat p=\frac1{s(p)}(x,y,z),\qquad
\Phi(p)=\frac{xA+yB+zC}{s(p)}.
\]

If \(s(p)=0\), neither formula may be used; the object is treated as a direction at infinity under Section 5.

**Proposition 4.1 | Affine weights and directed areas | `PROVED_HERE`.** For every finite point \(P\), there is a unique triple \((\alpha,\beta,\gamma)\) such that

\[
P=\alpha A+\beta B+\gamma C,\qquad \alpha+\beta+\gamma=1.
\]

Moreover,

\[
[PBC]=\alpha[ABC],\qquad [PCA]=\beta[ABC],\qquad [PAB]=\gamma[ABC].
\]

Consequently, homogeneous barycentric coordinates of \(P\) are

\[
P=[PBC]:[PCA]:[PAB].
\]

**Proof.** Take \(C\) as the affine origin. Nondegeneracy makes \(A-C\) and \(B-C\) linearly independent. Hence

\[
P-C=\alpha(A-C)+\beta(B-C)
\]

uniquely determines \(\alpha,\beta\), and setting \(\gamma=1-\alpha-\beta\) gives the unique affine weights. Bilinearity and alternation of directed area yield

\[
[PBC]=\alpha[ABC]+\beta[BBC]+\gamma[CBC]=\alpha[ABC],
\]

and the other two identities follow cyclically. The three areas sum to \([ABC]\ne0\), so the area triple is nonzero and has nonzero coordinate sum; multiplication by a common nonzero factor preserves its projective class.\(\square\)

**Corollary 4.2 | `PROVED_HERE`.** For finite points, affine normalization is compatible with area coordinates, and \(\Phi(\lambda p)=\Phi(p)\) for every nonzero scale \(\lambda\). If \(x=0\), the projective point lies on line \(BC\); for a finite point this is also equivalent to \([PBC]=0\).

### 5. Zero Coordinate Sum and Directions at Infinity

**B3-AX-04 | Direction map | `DEFINED_HERE`.** For every nonzero triple \(p=(x:y:z)\), define the formal vector

\[
\delta(p)=xA+yB+zC.
\]

When \(s(p)=0\), \(\delta(p)\) is an ordinary Euclidean direction vector, not the position vector of a finite point; its projective class is called a direction at infinity. The line at infinity is

\[
L_\infty:x+y+z=0.
\]

**Proposition 5.1 | Zero coordinate sum and nondegeneracy | `PROVED_HERE`.** If \(s(p)=0\) and \(\delta(p)=0\), then \(x=y=z=0\). Conversely, every nonzero zero-sum triple gives a nonzero direction, and \(\delta(\lambda p)=\lambda\delta(p)\).

**Proof.** Under \(s(p)=0\),

\[
\delta(p)=x(A-C)+y(B-C).
\]

Since \(A-C\) and \(B-C\) are linearly independent, \(\delta(p)=0\) implies \(x=y=0\), and zero coordinate sum then gives \(z=0\). The scaling assertion is a direct calculation.\(\square\)

Every ordinary direction \(d\) can be written uniquely as \(d=u(A-C)+v(B-C)\), with coordinates at infinity \(u:v:-u-v\). If \(p\) is a finite point and \(q\) a direction at infinity, then \(p+tq\) still has coordinate sum \(s(p)\) and is therefore finite for every scalar \(t\); as \(t\to\infty\), its projective limit is \(q\). This uniformly parametrizes the line through a finite point parallel to a fixed direction.

### 6. Lines, Intersections and Collinearity Determinants

**B3-AX-05 | Dual line coordinates | `DEFINED_HERE`.** A nonzero coefficient triple \(\ell=(l:m:n)\), up to nonzero scaling, defines the projective line

\[
\ell^\vee=\{(x:y:z):lx+my+nz=0\}.
\]

Line coefficients are likewise understood as projective classes. The join of two distinct points \(p,q\) and the intersection of two distinct lines \(\ell,m\) are respectively defined by

\[
p\vee q=p\times q,\qquad \ell\wedge m=\ell\times m.
\]

If the cross product is zero, the inputs are projectively identical; the corresponding unique-join or unique-intersection constructor must reject the input rather than return a zero triple.

**Theorem 6.1 | Unified collinearity criterion | `PROVED_HERE`.** For any three homogeneous barycentric triples \(p_i=(x_i:y_i:z_i)\), whether finite points or directions at infinity,

\[
\operatorname{Coll}(p_1,p_2,p_3)
\quad\Longleftrightarrow\quad
\det\begin{pmatrix}
x_1&y_1&z_1\\
x_2&y_2&z_2\\
x_3&y_3&z_3
\end{pmatrix}=0.
\]

**Proof.** If the three points are collinear, some nonzero coefficient vector \(\ell\) is orthogonal to all three row vectors, so the row matrix has a nonzero right kernel and zero determinant. Conversely, zero determinant makes the row rank at most two, so some nonzero \(\ell\) is orthogonal to all three rows and defines a projective line through the three objects. This linear-algebra argument imposes no condition on coordinate sums and therefore covers finite points and directions at infinity together. Multiplying any row by nonzero \(\lambda\) multiplies the determinant by \(\lambda\) and preserves vanishing.\(\square\)

**Corollary 6.2 | Parallelism and intersections | `PROVED_HERE`.** The intersection of two distinct ordinary lines lies on \(L_\infty\) exactly when the lines are parallel. If an intersection has zero coordinate sum, it can only be interpreted as a direction and cannot enter affine normalization. Theorem 6.1 also correctly reports degenerate collinearity when points coincide; a “nondegenerate triangle” additionally requires pairwise distinct vertices and nonzero determinant.

### 7. Trilinear–Barycentric Conversion

**B3-AX-06 | Directed distances and trilinears | `DEFINED_HERE`.** For a finite point \(P\), let \(d_a,d_b,d_c\) be its directed distances to the oriented sidelines \(BC,CA,AB\), with signs fixed by the sideline orientations and the orientation of the reference triangle. Then

\[
d_a=\frac{2[PBC]}a,\qquad
d_b=\frac{2[PCA]}b,\qquad
d_c=\frac{2[PAB]}c.
\]

Any triple differing from \((d_a,d_b,d_c)\) by a common nonzero factor is a homogeneous trilinear coordinate triple of \(P\). The metric distance interpretation applies directly only to finite points; for directions at infinity, only the algebraic projective extension below is retained.

**Theorem 7.1 | Compatibility of the conversion | `PROVED_HERE`.** Homogeneous trilinears convert to homogeneous barycentrics by

\[
(x:y:z)_{\mathrm{tri}}\longmapsto(ax:by:cz)_{\mathrm{bary}},
\]

and the inverse conversion is

\[
(X:Y:Z)_{\mathrm{bary}}\longmapsto
\left(\frac Xa:\frac Yb:\frac Zc\right)_{\mathrm{tri}}.
\]

**Proof.** For a finite point, Proposition 4.1 gives barycentrics \([PBC]:[PCA]:[PAB]\). Substitution of the directed-distance formulas gives

\[
[PBC]:[PCA]:[PAB]=ad_a:bd_b:cd_c.
\]

The common factor \(1/2\) and any trilinear scale preserve the projective class. Since \(a,b,c>0\), both maps send nonzero triples to nonzero triples and are inverse to one another. The algebraic expressions do not depend on finite distances and therefore extend consistently to the whole projective plane.\(\square\)

**Corollary 7.2 | `PROVED_HERE`.** An object represented by trilinears is a direction at infinity exactly when

\[
ax+by+cz=0.
\]

At a vertex, exactly two distance coordinates may be zero; the all-zero triple remains rejected. Points on sidelines, vertices and directions at infinity require no separate conversion formula.

### 8. Center Functions and Cyclic Construction

**B3-AX-07 | Project-internal center-function interface | `DEFINED_HERE`.** Let \(D\) be the domain of positive sidelengths satisfying the strict triangle inequalities, or a subdomain stable under cyclic permutation, interchange of \(b,c\), and positive scaling. A function \(f:D\to\mathbb R\) is a center function for this project if:

1. there is \(h\in\mathbb R\) such that \(f(\lambda a,\lambda b,\lambda c)=\lambda^h f(a,b,c)\) for all \(\lambda>0\) and corresponding domain elements;
2. \(f(a,c,b)=f(a,b,c)\);
3. every denominator and parameter branch of the original expression has been expressly specified on \(D\).

Its cyclic triple is

\[
F_f(a,b,c)=f(a,b,c):f(b,c,a):f(c,a,b).
\]

At a particular triangle, the triple must first be nonzero. Nonzero coordinate sum permits interpretation as a finite center; zero coordinate sum permits interpretation only as a formal center direction, not affine normalization. Allowing \(h\in\mathbb R\) is a project-interface choice, not a claim of verbatim agreement with the unadmitted ETC glossary, and continuity of \(f\) is not assumed.

**Proposition 8.1 | Cyclic and mirror compatibility | `PROVED_HERE`.** On a common admissible domain, the cyclic triple is compatible with cyclic vertex notation; interchanging \(b,c\) leaves the first coordinate \(f(a,b,c)\) unchanged and is compatible with interchange of the other two vertices. Positive scaling multiplies the entire triple by \(\lambda^h\) and therefore preserves the projective object.

**Proof.** Cyclicity follows directly from the three components of \(F_f\). The condition \(f(a,c,b)=f(a,b,c)\) removes the mirror ambiguity between \(B,C\) when \(A\) is the anchor; the same cyclic rule is used at the other vertices. Under scaling, all three components have common degree \(h\), so the common factor \(\lambda^h\) can be extracted.\(\square\)

| Finite-center example | First-coordinate function \(f(a,b,c)\) | Degree \(h\) | Use in this round |
|---|---|---:|---|
| Centroid | \(1\) | \(0\) | Checks cyclicity and affine normalization |
| Incenter | \(a\) | \(1\) | Checks positive scaling and positive coordinate sum |
| Circumcenter | \(a^2S_A\) | \(4\) | Checks zero coordinates, rather than a zero triple, at a right angle |
| Orthocenter | \(S_BS_C\) | \(4\) | Checks right-angle vertices and degeneracy branches |

Different functions may be directly added or mixed as coordinates only on a common degree, common parameter branch and common admissible domain. Global nonvanishing of a function does not exclude a zero triple on a special triangle; for example, the project test function \((a-b)(a-c)\) gives a zero triple on an equilateral triangle and must be rejected there. A cancelled expression cannot retroactively enlarge the domain of the original expression, and a removable singularity does not automatically acquire a geometric continuous extension.

### 9. Basic Derived Constructions and Their Domains

**B3-AX-08 | General construction rule | `DEFINED_HERE`.** Each construction below first defines a projective or affine object and then separately states the condition for a “nondegenerate triangle.” Pointwise constructibility implies neither pairwise distinctness nor noncollinearity nor finiteness of all three vertices.

**Homothety, midway and anticomplement.** For finite \(P\), the midway triangle of \(P\) is \(h(P,1/2)(ABC)\), and the medial triangle is \(h(G,-1/2)(ABC)\), namely the triangle of the three sidemidpoints; they are nondegenerate because the respective ratios \(1/2\) and \(-1/2\) are nonzero. For any homogeneous \(P=x:y:z\), put \(s=x+y+z\) and define the project-internal anticomplement map by

\[
\operatorname{AC}(P)=(s-2x:s-2y:s-2z).
\]

For finite \(P\), this is \(P\mapsto3G-2P=h(G,-2)(P)\); on a direction at infinity it multiplies the direction by \(-2\). The output coordinate sum is \(s\), and the output is the zero triple only when the input is, so the projective map is valid on its entire defined input.

**Cevians and traces.** Let \(P=x:y:z\). When \(P\ne A\), \(AP\) is defined and its trace on \(BC\) is \(0:y:z\); cyclically,

\[
A_P=0:y:z,\qquad B_P=x:0:z,\qquad C_P=x:y:0.
\]

The complete cevian construction first requires \(P\notin\{A,B,C\}\). The projective cevian triangle is nondegenerate exactly when

\[
\det(A_P,B_P,C_P)=2xyz\ne0.
\]

If all three traces must also be finite, additionally require \(y+z\ne0\), \(z+x\ne0\), \(x+y\ne0\). This section neither uses nor proves Ceva's theorem.

**Pedals and the orthic triangle.** For finite \(P=u:v:w\), drop perpendiculars from \(P\) to the three sidelines; their intersections are the three pedals, with coordinates

\[
A[P]=(0:S_Cu+a^2v:S_Bu+a^2w),
\]

\[
B[P]=(S_Cv+b^2u:0:S_Av+b^2w),
\]

\[
C[P]=(S_Bw+c^2u:S_Aw+c^2v:0).
\]

Each pedal is constructed as a finite point; a nondegenerate pedal triangle additionally requires pairwise distinct points and nonzero determinant. A direction at infinity does not uniquely determine an ordinary perpendicular “through that point,” so this construction does not directly apply. The pedal triangle of the orthocenter \(H\) is called the orthic triangle, with vertices

\[
(0:S_C:S_B),\qquad(S_C:0:S_A),\qquad(S_B:S_A:0).
\]

Its determinant is \(2S_AS_BS_C\), so a nondegenerate orthic triangle exists exactly when the reference triangle has no right angle; at a right angle two pedals collapse to the right-angle vertex. The Simson degeneracy classification is deferred to R3 and is not anticipated here.

**Circumcevian triangle.** Let \(P=u:v:w\notin\{A,B,C\}\). The second intersections of the three cevians with the circumcircle can be written as

\[
A^{(P)}=\left(-\frac{a^2vw}{c^2v+b^2w}:v:w\right),
\]

\[
B^{(P)}=\left(u:-\frac{b^2wu}{a^2w+c^2u}:w\right),
\]

\[
C^{(P)}=\left(u:v:-\frac{c^2uv}{b^2u+a^2v}\right).
\]

For example, vanishing of the denominator \(c^2v+b^2w=0\) in \(A^{(P)}\) means that \(AP\) is tangent at \(A\), so the second intersection coincides with \(A\); that denominator must be rejected whenever a “second intersection distinct from the original vertex” is required. A complete nondegenerate circumcevian triangle also requires three pairwise distinct second intersections with nonzero determinant. These coordinates follow by substituting a line parametrization into the circumcircle equation

\[
a^2yz+b^2zx+c^2xy=0
\]

as checked by the R2 symbolic certificate. Subsequent similarity or perspectivity assertions in the source exercise are not adopted in this round.

**Excentral triangle.** The three excenters are determined by one internal and two external angle bisectors, with barycentrics

\[
I_a=-a:b:c,\qquad I_b=a:-b:c,\qquad I_c=a:b:-c.
\]

The strict triangle inequalities give \(-a+b+c>0\), \(a-b+c>0\), \(a+b-c>0\), so all three admit affine normalization. Their determinant is \(4abc\ne0\), and hence the excentral triangle of a nondegenerate reference triangle is always nondegenerate.

**Tangential triangle.** The circumcircle tangents at \(A,B,C\) are respectively

\[
c^2y+b^2z=0,\qquad c^2x+a^2z=0,\qquad b^2x+a^2y=0.
\]

Their pairwise intersections form the tangential triangle

\[
A'=-a^2:b^2:c^2,\qquad B'=a^2:-b^2:c^2,\qquad C'=a^2:b^2:-c^2.
\]

Their coordinate sums are \(2S_A,2S_B,2S_C\), and their determinant is \(4a^2b^2c^2\ne0\). Thus it is always nondegenerate as a projective triangle; as a finite affine triangle it requires \(S_AS_BS_C\ne0\), namely a reference triangle with no right angle. At a right angle exactly one vertex becomes a direction at infinity.

**Provisionally named project antipedal construction.** For finite \(P\notin\{A,B,C\}\), draw through \(A,B,C\) the lines perpendicular to \(PA,PB,PC\), respectively. Their pairwise intersections, when they exist, form the provisionally named project antipedal construction. The finite nondegenerate version requires the three lines to be pairwise nonparallel and nonconcurrent; every parallel or concurrent case is recorded as degenerate. In particular, when \(P=O\), these three lines are the circumcircle tangents at \(A,B,C\), so the construction agrees with the tangential triangle above and inherits the right-angle exception. This name has not yet been source-verified within the frozen corpus, and no formal object genealogy is created.

### 10. Homogeneous Kiepert Parameter and Endpoints

**B3-AX-09 | Conway–Kiepert parametrization | `DEFINED_HERE`.** For a construction with equal directed swing angles on \(BC\), Conway's formula gives the vertex on the \(A\) side as

\[
A(t)=(-a^2:S_C+t:S_B+t),
\]

where \(t=S\cot\theta\) in the non-endpoint trigonometric chart. Cyclically,

\[
B(t)=(S_C+t:-b^2:S_A+t),
\]

\[
C(t)=(S_B+t:S_A+t:-c^2).
\]

All three coordinate sums are \(2t\). Hence \(t=0\) gives three directions at infinity, not ordinary vertices of a finite isosceles-triangle construction.

To cover \(t=0\) and \(t=\infty\) uniformly, use a nonzero homogeneous parameter \(u:v\):

\[
A(u:v)=(-a^2v:S_Cv+u:S_Bv+u),
\]

\[
B(u:v)=(S_Cv+u:-b^2v:S_Av+u),
\]

\[
C(u:v)=(S_Bv+u:S_Av+u:-c^2v).
\]

When \(v\ne0\), this corresponds to \(t=u/v\); when \(v=0\), the vertices are \(0:1:1\), \(1:0:1\), \(1:1:0\), namely the medial triangle. The homogeneous parameter \((0:0)\) is rejected; every other \(u:v\) gives nonzero vertex triples.

**Theorem 10.1 | Complete algebraic degeneracy criterion for the Kiepert construction | `PROVED_HERE`.** Let \(Q=a^2+b^2+c^2\). The determinant of the three vertices above is

\[
D_K(u,v)=2u\left(u^2+Quv+3S^2v^2\right).
\]

Thus the projective Kiepert triangle is nondegenerate exactly when \(D_K(u,v)\ne0\); the finite nondegenerate version additionally requires \(u\ne0\).

**Proof.** Expand the determinant of the three-vertex matrix directly and simplify using \(S_AS_B+S_BS_C+S_CS_A=S^2\) from Proposition 3.1 to obtain \(D_K\). All three coordinate sums are \(2u\), so at \(u=0\) all three lie on \(L_\infty\); if \(u\ne0\), all are finite. The equivalent nondegeneracy condition follows from Theorem 6.1.\(\square\)

The discriminant of the quadratic factor is

\[
\Delta_K=Q^2-12S^2
=2\big((a^2-b^2)^2+(b^2-c^2)^2+(c^2-a^2)^2\big)\ge0.
\]

Besides \(u=0\), the quadratic factor therefore gives one or two further degenerate branches at its real parameter roots. In the equilateral case \(\Delta_K=0\), the double root is \(u/v=-Q/2\), and all three vertices collapse to \(1:1:1\). At the endpoint \(v=0\), the determinant is \(2u^3\ne0\), agreeing with nondegeneracy of the medial triangle. The chart using \(S\cot\theta\) directly does not include these endpoints, so endpoint conclusions must not be attributed to the domain of the original trigonometric expression.

### 11. Degeneracy, Branches and Stopping Rules for Composite Constructions

**B3-AX-10 | Check before simplifying | `DEFINED_HERE`.** A composite construction checks its dependencies in order. If one layer produces only a direction at infinity, a next layer requiring a finite point must stop; if it produces a degenerate triangle, a next layer requiring a nondegenerate reference triangle must also stop. A downstream coordinate formula that “happens to be nonzero” cannot replace a geometric prerequisite.

| Exception or branch | Condition to check | Treatment in this round |
|---|---|---|
| Zero triple | Coordinates are not all zero | Reject; interpret as neither a point nor a direction |
| Zero coordinate sum | \(x+y+z\ne0\) | Normalize when nonzero; otherwise treat only as a direction |
| Cevian at a vertex | \(P\notin\{A,B,C\}\) | A vertex makes the associated join nonunique; reject the complete construction |
| Point on a sideline | The associated coordinate is zero | Permit pointwise construction; a nondegenerate cevian triangle requires \(xyz\ne0\) |
| Right angle | \(S_A,S_B,S_C\) | Reject right angles for the finite tangential triangle and the nondegenerate orthic triangle |
| Isosceles | Denominators such as \(b-c\), or mirror branches | Isosceles alone is not rejected; split only when required by the original expression or branch |
| Equilateral | Zero triples, coincident objects and double roots | Conditional coincidence does not become identity of general definitions |
| Parallelism | Whether the intersection has zero coordinate sum | A projective intersection may be retained; a finite-intersection construction stops |
| Tangency | Multiplicity of the second intersection or sign of the power | Separate tangency from two distinct intersections and do not double-count |
| Parameter endpoints | \(u=0\), \(v=0\) and other determinant zeros | Use homogeneous-parameter cases, not a single cotangent chart |
| Zero denominators and cancelled factors | Check original denominators before algebraic simplification | A simplified expression inherits no unproved domain extension |
| Square roots | Radicand and branch | Real lengths use the nonnegative principal root; multiple tangents or intersections are not silently selected |

Directed angles are understood modulo \(\pi\) for line problems; ray or rotation problems must separately specify modulo \(2\pi\) and orientation. Mirror coincidence in an isosceles triangle, coincidence of centers in an equilateral triangle, and coincidence of intersections under tangency are output relations under special conditions, never reasons to delete domain checks.

### 12. Interface Inventory and Later-Round Boundaries

| Interface | Content | General evidence status |
|---|---|---|
| `B3-AX-01` | Nondegenerate reference, directed length/area, similarity, circles and tangents | `DEFINED_HERE`; Euclidean background `STANDARD_EXTERNAL` |
| `B3-AX-02` | Conway quantities and metric identities | `DEFINED_HERE` + `PROVED_HERE` |
| `B3-AX-03` | Homogeneous barycentrics, affine weights and area coordinates | `DEFINED_HERE` + `PROVED_HERE` |
| `B3-AX-04` | Zero coordinate sum, nonzero directions and the line at infinity | `DEFINED_HERE` + `PROVED_HERE` |
| `B3-AX-05` | Dual lines, cross products, intersections and the unified determinant | `DEFINED_HERE` + `PROVED_HERE` |
| `B3-AX-06` | Trilinears, directed distances and two-way conversion | `DEFINED_HERE` + `PROVED_HERE` |
| `B3-AX-07` | Project-internal center functions, cyclicity, homogeneity and domains | `DEFINED_HERE` + `PROVED_HERE` |
| `B3-AX-08` | Basic derived constructions and degeneracy conditions | `DEFINED_HERE` + `PROVED_HERE` |
| `B3-AX-09` | Homogeneous Kiepert parameter, endpoints and determinant criterion | `DEFINED_HERE` + `PROVED_HERE` |
| `B3-AX-10` | Stopping and branching rules for composite constructions | `DEFINED_HERE` |

The general proofs in R2 cover only the definitions and algebraic interfaces stated here. Later cards may use only terms defined here or terms clearly marked as external canonical interfaces. B3-DM-01—B3-DM-13 from R1 remain finite checks; the new R2 certificates are independent algebraic checks of proofs, not substitutes for them.

This round creates no formal object card, theorem card, method card or problem card, starts no full ETC harvest, and proves none of Ceva, Menelaus, Euler, the nine-point circle or Simson. Completing R2 grants no L1/L2/L3/L4 and does not automatically enter R3.
