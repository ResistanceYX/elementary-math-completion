# C4 平面解析几何 · 测绘

> 版本：v0.1｜状态快照：2026-12-03  
> 目的：整理平面解析几何的前辈工作、核心理论、算法接口与开放边界；不撰写正式教程。  
> 总判定：C4 保持 L2 教程闭合。有限一阶半代数片段可判定，不代表整个坐标几何、任意曲线或离散几何达到 L3 或 L4。

---

# 中文版本

## 0. 版图总览

平面解析几何不是一张“坐标公式＋圆锥曲线”目录，而是五种不同组织方式的交汇：

1. **课程正典**：坐标、距离、直线、圆、二次方程、标准曲线和坐标变换。
2. **结构理论**：向量空间、内积、行列式、变换群、射影闭包、对偶与不变量。
3. **曲线理论**：实与复代数曲线、奇点、交点、重数、实代数集和半代数集。
4. **计算与元数学**：实闭域判定、结式、Gröbner 基、CAD、机器证明、复杂性、精确谓词和数值稳健性。
5. **问题前沿**：组合与离散几何、关联结构、距离计数、染色及跨数论的方法。

这五层互相提供语言和工具，却不共享同一个“完成”标准。一本教材可以覆盖第一层的教学闭环，同时完全无法承担第三层的曲线分类或第五层的开放问题。C4 的 L2 只回答“是否重复施工基础教程”，不替其他层级签发完成证书。

## 1. 对象、名称与判据

### 1.1 “平面解析几何”的名称边界

本档案中的“解析”指 **analytic geometry 的历史名称，即坐标几何**。它不是现代复解析几何、刚性解析几何、解析簇理论或实亚解析几何的总称。研究对象以仿射或欧氏平面 \(\mathbb R^2\) 及其代数扩张为主；空间解析几何只在说明共同方法时涉及，不另建三维教程。

“初等”也有四种不同含义：

- 教材顺序上的初等：不先修抽象代数或高等分析；
- 方法上的初等：使用坐标、代数运算和有限构造；
- 逻辑上的 elementary：在指定一阶形式语言中表达；
- 项目章程上的初等：不把极限、拓扑、抽象结构或无穷构造作为默认依据。

一个命题满足其中一项，不自动满足其余三项。

### 1.2 本测绘采用的证据与状态标签

| 标签 | 含义 | 使用规则 |
|---|---|---|
| 正典 | 多代教材稳定讲授的定义、定理和方法 | 仍需注明坐标、实域、非退化与定义域条件 |
| 已发表专门结果 | 有明确卷期、出版社或正式论文出处的成果 | 不因结果深刻就改写成基础教程已覆盖 |
| 算法原则 | 已证明存在的方法或上界 | 不自动等于实际软件可在可接受时间内完成 |
| 工程与证书 | 精确谓词、区间、残差、误差界、形式化或计算证书 | 说明证书验证什么，不把验证范围扩大 |
| 预印本主张 | 已公开但尚需区分一般同行评议状态的结果 | 写作者、版本与日期，不写成永久共识 |
| 开放 | 在指定问题陈述下尚无完整答案 | 不把搜索失败或自动访问失败当作开放证据 |

### 1.3 对象分类表

| 对象 | 典型语言 | 主要接轨 | 关键边界 |
|---|---|---|---|
| 点、向量、直线 | 线性方程、内积、行列式 | 线性代数 | 平行、重合、垂直与坐标系选择 |
| 圆与二次曲线 | 二次方程、矩阵、符号差 | 二次型、射影几何 | 实点、退化、空集、重线与无穷远点 |
| 高次代数曲线 | 多项式理想、结式、奇点、重数 | 代数几何 | 实／复、仿射／射影、公共分量 |
| 半代数集 | 多项式等式与不等式、一阶量词 | 实代数几何、模型论 | 系数编码、量词结构、输出形式 |
| 光滑或超越曲线 | 函数、导数、积分、极限 | 微积分、微分几何 | 不能由多项式 RCF 片段自动继承 |
| 任意点集与距离图 | 集合、图、组合计数 | 离散几何、组合学 | 有限图问题与整个平面问题不同 |
| 数值构型 | 浮点数据、误差、条件数、谓词 | 数值分析、计算几何 | 小残差不是精确布尔答案 |

## 2. 前辈工作年表

| 时期 | 人物或文本 | 对 C4 的贡献与定位 |
|---|---|---|
| 约公元前 200 年 | Apollonius《圆锥曲线论》 | 系统推进椭圆、抛物线、双曲线及其直径、切线、共轭关系的综合理论；属于前史，不直接称现代坐标系 |
| 3—4 世纪 | Pappus《数学汇编》 | 保存轨迹、作图和综合几何问题，为近代代数化提供问题库 |
| 汉代成书、后世注疏 | 《九章算术》及测量、勾股传统 | 以方程、测量和算法处理几何量；按自身问题结构研究，不倒称为笛卡尔坐标 |
| 11 世纪 | Omar Khayyam 的代数学著作 | 用圆锥曲线交点讨论三次方程，是代数—几何接口的重要节点，不是现代函数图像教程 |
| 14 世纪 | Nicole Oresme 的性质与运动图形表示 | 用几何图形表示量的强弱和变化，构成坐标化前史；不能据此抹平其与近代代數曲线的差别 |
| 1607 以后 | 中文《几何原本》译介及后续历算、测量交流 | 改变中文几何语言和证明资源；不能把 Euclidean 公理译介直接等同解析几何传入 |
| 1629／1636—1637；1679 | Fermat 的 *Ad locos planos et solidos isagoge* | 以两个未知量的方程研究轨迹；不同日期对应成文、流传等史学层级，1679 年首次正式出版单列 |
| 1637 | Descartes《几何学》 | 将几何构造、未知量和代数运算系统结合；首次刊印年明确，不把其原书误读成现代教材的现成符号体系 |
| 1649；1659—1661 | van Schooten 拉丁文版及扩展；Jan de Witt | 推动笛卡尔方法的传播、注释与曲线方程规范化 |
| 1655 | Wallis《圆锥曲线论》 | 以解析方法处理圆锥曲线，是方程化教材史的一环 |
| 1707 | L’Hôpital《圆锥曲线解析论》 | 展示解析圆锥曲线教学的进一步规范化 |
| 1748 | Euler《无穷分析引论》第二卷 | 将平面与空间曲线、坐标变换及高次曲线纳入系统分析叙述 |
| 1827 | Möbius《重心计算》 | 发展重心坐标、射影映射与变换思想，为齐次坐标提供关键基础 |
| 1828—1831；1835 | Plücker 的解析几何研究 | 推进简写记号、齐次性、对偶及高次平面曲线研究 |
| 19 世纪 | Salmon 等圆锥曲线与高等平面曲线专著 | 将解析、射影与代数曲线方法组织成大型参考书；历史记号与现代教材须分层阅读 |
| 1872 | Klein《埃尔朗根纲领》 | 以变换群与不变量比较几何，提供度量、仿射和射影层的统一视角 |
| 1899 以后 | Hilbert 几何基础及后续公理化研究 | 澄清坐标几何所依赖的顺序、连续和模型问题；不与 Tarski 的一阶片段混同 |
| 1948；1951 | Tarski | 初等代数与几何的判定报告及修订版，将明确的一阶坐标几何连接到实闭域量词消去 |
| 1960—1980 年代 | Buchberger、Collins、吴文俊及后继者 | Gröbner 基、CAD、特征列和几何机器证明形成不同算法传统 |
| 1986；1988 | Ben-Or–Kozen–Reif；Canny | 推进初等代数几何复杂性与实数存在理论的 PSPACE 路线 |
| 1984；1997 | Spencer–Szemerédi–Trotter；Székely | 单位距离上界及交叉数证明展示坐标问题与关联、图论的连接 |
| 1997 | Shewchuk | 自适应精度浮点运算与稳健几何谓词，明确区分数学等式和浮点实现 |
| 2006 以后 | Basu–Pollack–Roy 等实代数算法专著与改进 | 实代数数、量词消去、半代数集拓扑和复杂性形成系统工具库 |
| 2009／2010；2024／2026 | Schaefer 会议及正式版；\(\exists\mathbb R\) 综述预印本及正式章节 | 将多类几何与拓扑实现问题纳入实数存在理论复杂性类，推动统一比较；预印本年不覆盖正式出版年 |
| 2015 | Guth–Katz | 对平面不同距离问题给出 \(\Omega(n/\log n)\) 下界，展示多项式方法与关联几何的深度 |
| 2018 | de Grey 与 Polymath16 | 五色必需的单位距离图及后续缩小工作，将平面色数下界推进到 5 |
| 2026 | OpenAI 构造、Alon 等的核验性阐释、Sawin 的显式改进 | Erdős 单位距离近线性猜想被反驳；Sawin 给出任意大 \(n\) 上超过 \(n^{1.014}\) 的显式下界，但最优增长率仍开放 |
| 2026 | 《欧氏平面不可五色》预印本及后续引用 | 报告无任意颜色类正则性假设的不可五色证明，并附形式化材料；本档案按预印本主张登记，若接受其结论则范围为 \(6\le\chi(\mathbb R^2)\le7\)，不写成已确定等于 6 或 7 |

## 3. 坐标、向量、度量与变换

### 3.1 坐标不是点本身

坐标依赖于原点、基、方向和单位。仿射坐标允许一般基，直角坐标还要求内积标准正交；斜坐标中的距离和角度公式不能照搬标准正交公式。齐次坐标又增加非零整体倍数等价，因此同一个几何点有多个坐标代表。

一个完整的坐标化记录至少应包含：

- 基础域：实数、复数、实闭域或其他域；
- 空间类型：仿射、欧氏、射影；
- 坐标约定：基、方向、尺度和齐次等价；
- 允许变换：等距、相似、仿射或射影；
- 几何量是否在该群下不变。

### 3.2 向量、内积和行列式

向量把“点与点之间的位移”从点的绝对位置中分离。内积给出长度和正交：

\[
\langle u,v\rangle=u_1v_1+u_2v_2,\qquad
\|u\|^2=\langle u,u\rangle,
\]

而二维行列式给出有向面积：

\[
[u,v]=u_1v_2-u_2v_1.
\]

三点 \(P_1,P_2,P_3\) 共线等价于 \([P_2-P_1,P_3-P_1]=0\)，三角形有向面积为该行列式的一半。这里的“等价”要求精确算术；浮点计算时，行列式很接近零不等于数学共线。

### 3.3 距离、角度与定比分点

欧氏距离和角度来自内积，不是任意坐标变换都保持的量。定比分点、质心和平行关系属于仿射层；长度比、角度、圆和垂直需要度量；交比和无穷远结构属于射影层。把同一公式跨层使用，必须证明相应不变量仍被保留。

### 3.4 等距、相似、仿射与射影变换

| 变换群 | 平面代表形式 | 保持的典型结构 | 不保持的典型结构 |
|---|---|---|---|
| 等距 | 正交线性部分加平移 | 距离、角度、面积绝对值、圆 | 点坐标本身 |
| 相似 | 非零尺度乘等距 | 角度、长度比、圆到圆 | 绝对长度 |
| 仿射 | 可逆线性映射加平移 | 共线、平行、定比分点、面积比 | 一般角度、距离、圆 |
| 射影 | 齐次坐标的可逆 \(3\times3\) 矩阵（模非零尺度） | 关联、交比、直线与圆锥曲线的射影类型 | 平行、介于、通常距离和角度 |

“任何二次曲线都可化成某个标准形”必须说明在哪个群下。仿射标准形、欧氏标准形、实射影标准形和复射影标准形不是同一张分类表。

### 3.5 复数与矩阵作为附加坐标语言

将 \((x,y)\) 视为 \(z=x+iy\)，旋转与伸缩可写为 \(z\mapsto az\)，平移为 \(z\mapsto z+b\)。矩阵则统一二次型、坐标变换和射影作用。这些表示简化了计算，却不自动处理多值函数、复射影点和实点筛选；复数化后得到的交点还需检查是否满足原实几何条件。

## 4. 直线、圆与二次曲线正典

### 4.1 直线方程与法向观点

直线可写为

\[
ax+by+c=0,\qquad (a,b)\ne(0,0).
\]

系数 \((a,b)\) 是法向而非方向；点 \(P_0=(x_0,y_0)\) 到直线的距离为

\[
\frac{|ax_0+by_0+c|}{\sqrt{a^2+b^2}}.
\]

斜率形式 \(y=kx+b\) 便于函数观点，却遗漏竖直线；两点式与截距式也有各自分母和零点限制。直线束、交点和夹角公式须同时处理平行、重合与垂直分案。

### 4.2 圆、根轴与相切

圆的一般方程满足 \(x^2\) 与 \(y^2\) 系数相同且非零、无 \(xy\) 项，并要求配方后的半径平方为正；半径平方为零得到点圆，负值则无实点。两圆方程相减在适当条件下得到根轴，但若两圆重合，不能把它当作普通相交情形。

直线与圆相切可用“联立后二次方程判别式为零”表达，也可用“圆心到直线距离等于半径”表达。两种证明在非退化实圆上等价，但对空圆、点圆和退化直线需要额外条件。相切是重数现象，也是实几何中的位置关系，两种视角不可互相替代。

### 4.3 一般二次曲线矩阵

一般二次曲线写为

\[
Ax^2+Bxy+Cy^2+Dx+Ey+F=0,
\]

或在齐次坐标 \(X=[x:y:1]^T\) 下写为 \(X^TQX=0\)。二次项矩阵 \(Q_2\) 控制旋转下的主轴方向，完整矩阵 \(Q\) 控制包含平移后的射影退化信息。

- \(\det Q_2>0\)：椭圆型二次项；
- \(\det Q_2=0\)：抛物型二次项；
- \(\det Q_2<0\)：双曲型二次项。

而 \(B^2-4AC=-4\det Q_2\) 只是同一信息的另一写法。

### 4.4 实仿射与欧氏分类的必要分层

| 大类 | 非退化实轨迹的代表 | 必须排除或另列的情形 |
|---|---|---|
| 椭圆型 | 实椭圆 | 空椭圆型、单点 |
| 抛物型 | 抛物线 | 两条不同平行线、重合直线、空集 |
| 双曲型 | 双曲线 | 两条相交直线 |
| 二次项秩更低 | 需结合完整矩阵和秩分析 | 直线、重线、空集及非通常曲线 |

“非退化”在射影矩阵语言中通常指 \(\det Q\ne0\)，但实仿射分类还需说明无穷远交点和实点条件。实椭圆、虚椭圆和点型不能只由一个二次判别式区分。欧氏分类还保留轴长、离心率和焦距等量；仿射分类不再保持这些数值。

### 4.5 焦点、准线、切线和极线

焦点—准线定义、圆锥截线定义和二次方程定义在非退化实圆锥曲线上相互衔接，但证明链不能省略条件。切线可由代入后重根、梯度、极线或微分得到；前几种代数方法与微积分方法在适用对象和证明前提上不同。

对非退化 \(Q\)，点 \(P\) 关于圆锥曲线的极线可写为 \(P^TQX=0\)。极点—极线关系属于射影与配极理论；把它机械套到退化圆锥曲线或把极线都称为切线，会丢失关键条件。

### 4.6 参数化的作用与代价

直线和圆可有有理或三角参数化，非退化圆锥曲线在具有合适实点时可进一步讨论有理参数化。参数化能把轨迹转为参数区间问题，却会引入：

- 缺失点或无穷远点；
- 参数定义域与分母；
- 多对一或一对多对应；
- 实参数与复参数的差别；
- 弧长或角度并不随参数线性变化。

参数化是表示变换，不是“无成本消除几何复杂性”。

## 5. 齐次坐标、射影接口与代数曲线

### 5.1 从仿射平面到射影平面

仿射点 \((x,y)\) 对应 \([x:y:1]\)，任何 \(\lambda\ne0\) 都给出同一点 \([\lambda x:\lambda y:\lambda]\)。坐标 \([x:y:0]\) 表示无穷远点，直线也有齐次系数；点线关联可写成双线性形式为零。这个结构使对偶、交比和透视变换成为统一理论。

但射影平面没有原欧氏平面的全局距离、角度和介于关系。平行线在射影闭包中相交于无穷远点，并不表示它们在原仿射平面上有共同有限点。

### 5.2 圆锥曲线的射影分类

复射影平面上的非退化圆锥曲线具有高度统一性；实射影分类还需区分符号和实点。仿射椭圆、抛物线、双曲线可由它们与无穷远直线的交点关系理解，但这种统一不抹掉有限部分的不同度量形态。

必须分别回答三个问题：

1. 在复射影平面中，\(Q\) 的秩和等价类是什么？
2. 在实射影平面中，是否存在实点、符号差是什么？
3. 选定无穷远直线后，原仿射平面中的有限轨迹是什么？

省略其中任何一步，都会把“射影统一”误写成“实仿射无需分类”。

### 5.3 Bézout 定理的完整使用条件

两条平面代数曲线在适当的代数闭域射影平面中，若没有公共分量，则按交点重数计算的总交点数等于次数之积。这个命题需要：

- 代数闭域，通常先取复数域；
- 射影平面，以计入无穷远交点；
- 交点重数，以计入相切等情况；
- 无公共分量，以避免无穷多个交点。

因此，两条实二次曲线在实仿射平面中看不到四个交点，并不反驳 Bézout；缺失交点可能为复点、无穷远点或重数计数。存在公共分量时，应另用分量、理想和剩余交点理论处理。

### 5.4 结式、Gröbner 基与公共零点

结式可以消去变量并检测多项式公共因子，Gröbner 基则把多项式理想转成适合消元、维数和理想成员判断的形式。二者都可处理曲线交点，但输出含义不同：

- 结式为零不自动给出每个实交点的坐标和重数；
- Gröbner 基的字典序消元不自动完成实根筛选；
- 复零点的个数不自动等于实零点个数；
- 理想相等、根理想相等和实代数集相等不是同一命题。

### 5.5 奇点、分支与实几何

导数和雅可比可用于识别奇点，但“梯度为零”本身还要结合定义方程、域和奇点类型。实曲线可能在复曲线光滑的某些部分出现孤立实点，也可能出现不同连通分支。高次实曲线的拓扑、实分支和实奇点不能靠一张复射影分类表解决。

## 6. 一阶半代数片段与机器证明

### 6.1 输入语言必须先于“可判定”结论

本档案所用的基本实闭域语言由有限多项式等式、不等式、布尔组合和实变量量词组成。系数须以可计算方式给出；量词必须是一阶实变量量词；公式长度有限。满足这些条件后，才可援引 Tarski、Collins 和后续实代数算法。

如果“任意曲线”指任意实系数多项式曲线，则还需说明系数如何编码；如果指任意连续曲线、任意解析函数或任意点集，则通常已经超出上述语言。同一个中文短语对应的数学对象并不相同。

### 6.2 半代数集与量词消去

半代数集由有限多项式符号条件定义。射影、存在量词和“是否存在满足条件的点”可以在这一框架中处理；量词消去可把带量词公式转成无量词公式。其典型输出包括真值、参数区域、符号条件、样本点或柱形分解。

量词消去不是简单的“解方程”：不等式、开闭边界、空集、连通性和量词交替都可能成为核心。算法输出的巨大公式也不一定适合人类阅读。

### 6.3 实闭域转移与实代数点

实闭域的一阶理论具有转移原则：某个只含允许系数的一阶语句在一个实闭域中成立，就在所有实闭域中成立。由此，某些有限多项式系统若在 \(\mathbb R\) 中有解，也可在实代数数域中找到解。这对有限单位距离图、代数构型和精确证书很重要。

该结论不承诺原解已经是代数数，不给出最小坐标次数，也不把连续族中的每个点都变为代数点。它只保证所需一阶存在语句的解可在指定模型中实现。

### 6.4 几何定理证明中的非退化条件

将几何定理代数化时，应列出：

1. 哪些点是自由点，哪些点由构造产生；
2. 构造是否要求两点不同、三线不共点、分母非零；
3. 结论是恒等式、存在性，还是在一般位置成立；
4. 退化图是否仍满足原命题，还是应被明确排除；
5. 需要真值、代数证书还是可读推导。

“在非退化条件下成立”与“对所有图形成立”不是同一结论。隐藏的非退化假设往往来自交点、角平分线、垂足、切点和参数化步骤。

### 6.5 不同机器证明路线不可混称

| 路线 | 主要对象 | 典型优势 | 典型警戒 |
|---|---|---|---|
| Gröbner 基 | 多项式理想与消元 | 理想成员、消元、代数恒等关系 | 实根、顺序和不等式需另处理 |
| 特征列／吴氏方法 | 多项式系统三角化与几何定理 | 构造性几何与机器证明传统 | 初式、非退化条件和可约分支 |
| 结式 | 消去单变量、公共根 | 低维交点和判别条件 | 重数、额外因子与实点筛选 |
| CAD | 实符号条件与量词消去 | 完整半代数分解和样本点 | 最坏资源需求及输出规模 |
| 数值验证 | 浮点计算与图形检查 | 快速探索和反例候选 | 不能单独承担精确全称证明 |

### 6.6 本片段不覆盖的对象

- 任意自然数参数量词化的曲线族或图族；
- 含一般超越函数的完整理论；
- 二阶点集、函数或谓词量词；
- 任意无限分支、级数、极限过程；
- 证明长度、最佳作图和人类可读性的优化；
- 对整个离散几何问题族的自动求解。

因此，C4 的形式正面结论应写成“明确的一阶半代数片段可判定”，而不是“解析几何全部可判定”。

## 7. 精确算法地图

### 7.1 线性与二次系统

线性系统由高斯消元、矩阵秩和最小二乘等工具处理；两个二次曲线方程可通过消元转为低次多项式系统，但中间次数、重根和符号条件需要精确控制。标准公式给出的是一种算法路径，不保证路径在退化时最短。

实际求解应区分：

- 需要全部复解、全部实解，还是只需存在性；
- 需要坐标、重数、参数区域，还是连通分支；
- 系数是有理数、实代数数还是近似浮点数；
- 输出必须是精确证书还是数值近似。

### 7.2 实根隔离与实代数数

实代数数可用定义多项式和隔离区间、符号编码等方式精确表示。实根隔离把每个根放入互不重叠的有理区间，再通过细分、符号判断和区间运算完成比较与求精。

这类表示允许“精确地近似”：输出可以是任意严格误差内的数值，但数的身份由代数证书固定。仅有 double 数值不能区分两个极其接近的不同根，也不能单独证明重根。

### 7.3 判别式、结式和 Gröbner 基

判别式揭示重根或特定退化，结式检测公共根并消元，Gröbner 基处理理想运算。它们在解析几何中的价值不只在于“算出答案”，还在于把几何条件翻译成可复核的代数对象。

风险主要包括中间表达膨胀、基序选择、额外分量、重数解释以及从复代数结论回到实几何时的信息损失。算法名称不能替代定理条件。

### 7.4 柱形代数分解

CAD 将实空间分解为在指定多项式上符号不变的柱形单元，并给出样本点。它可以处理量词消去、参数分区、存在性和连通信息，但一般最坏资源需求很高。变量顺序、等式约束、部分 CAD、投影改进和专门存在算法都会影响实际表现。

“CAD 可解决”不应写成“任何规模都可立即计算”，更不能由可判定推出证明简短。

### 7.5 输出的证明等级

| 输出 | 能支持的结论 | 尚需补充的检查 |
|---|---|---|
| 数值交点列表 | 近似解候选 | 是否漏解、重根、实性与误差证书 |
| 结式／判别式 | 公共根或退化的代数条件 | 额外因子、实根、重数和定义域 |
| Gröbner 基 | 理想与消元结论 | 根理想、实代数集和非退化分支 |
| 隔离区间与定义多项式 | 实代数数身份及实根列表 | 区间不相交、精度和输入系数 |
| CAD 样本与分解 | 半代数符号区域和量词结果 | 变量顺序、实现完整性及输出解释 |
| 形式化推导 | 指定形式系统中的定理 | 公理、定义、非退化假设与形式化范围 |

## 8. 数值、拟合与稳健几何谓词

### 8.1 条件数先于“算得准不准”

两条几乎平行的直线，其交点对系数扰动高度敏感；几乎相切的曲线交点也可能在扰动后分裂或消失。此时增加显示位数并不必然恢复几何可靠性。必须先分析输入误差、输出敏感度和是否靠近退化，再选择算法与精度。

数值稳定算法控制的是特定误差度量，不保证每个病态问题的坐标都准确。良态与病态、向前误差与向后误差、绝对误差与相对误差应分开。

### 8.2 齐次坐标与矩阵方法的数值意义

齐次坐标可避免某些无穷远和尺度特殊分案，矩阵可把交点、二次型和拟合转为线性代数问题。但坐标整体缩放会改变条件，行列式大小不是可靠退化判据。实际算法需进行适当归一化，并说明秩、奇异值和阈值的数学依据。

### 8.3 正交距离拟合

以垂直残差拟合直线、圆或圆锥曲线，与只最小化代数式 \(F(x,y)\) 的平方和不同。代数拟合计算方便，却可能依赖坐标缩放并产生几何偏差；正交距离拟合更接近度量目标，但通常引入非线性优化、局部极小和参数化问题。

拟合得到的曲线不是数据点精确所属的原曲线。若需要“经过所有点”的精确关系，应另用精确代数或带误差模型的证明。

### 8.4 方向与内切圆谓词

方向谓词本质是行列式符号，内切圆谓词也可写成多项式符号。浮点计算可能出现：

- 将非零行列式算成零；
- 将负值算成正值；
- 同一组点在不同操作顺序下给出不一致方向；
- 后续三角剖分、凸包或布尔运算因不一致而失败。

Shewchuk 的方法通过误差界和自适应提高精度，在需要时达到精确符号。其核心不是“永远使用很高精度”，而是先以低成本过滤，只有在误差不能决定符号时才升级。

### 8.5 区间证书与符号—数值混合

区间算术可为实值范围提供包含保证，配合细分可排除无解区域或确认符号。符号—数值混合方法则以数值计算定位候选，再用精确算术、区间或代数证书验证。

证书必须对应原问题：验证了某个近似点的残差，不等于证明该点附近必有实根；验证了有限图的边长，不等于证明图不可着色；验证了形式化语句，不等于形式化语句已经覆盖所有原几何意图。

## 9. 复杂性与元数学边界

### 9.1 实数存在理论

\(\exists\mathbb R\) 是判断实数存在理论中句子真假的复杂性类，可与许多几何实现问题对应。标准包含关系为

\[
\mathrm{NP}\subseteq\exists\mathbb R\subseteq\mathrm{PSPACE}.
\]

Canny 1988 年工作给出实数存在理论可由 PSPACE 判定的重要上界。Schaefer 等后续工作说明若干几何、图和拓扑实现问题具有 \(\exists\mathbb R\)-完全性。这里的“完全”只属于明确问题，不可推广成“所有解析几何问题均 \(\exists\mathbb R\)-完全”。

截至本快照，不能把 \(\exists\mathbb R\) 与 NP 或 PSPACE 的精确相等关系写成已知结论。

### 9.2 存在理论与完整一阶理论不同

只含存在量词的句子与允许任意量词交替的完整 RCF 一阶理论不是同一输入类。一个针对 \(\exists\mathbb R\) 的上界、一个针对全量词公式的量词消去下界、一个固定变量数的专用算法，可以并存而不矛盾。

比较复杂性时必须同时写出：

- 公式是否无量词、只存在量词或允许交替；
- 变量数、多项式次数和系数位长是否固定；
- 使用位复杂度、代数运算数还是其他模型；
- 求存在性、所有解、量词自由等价式还是 CAD。

### 9.3 双指数结论不能滥用

Davenport–Heintz 的构造针对实量词消去给出双指数空间下界，并产生相应时间需求；它依赖具体公式和量词结构。该结果说明通用量词消去的最坏困难，不表示每个二次曲线题都需要双指数资源，也不否定存在量词片段的 PSPACE 上界。

### 9.4 可判定性之外的不可判定风险

一旦语言允许对自然数作一般量词化、引入任意函数或集合，或加入能编码整数算术的超越结构，就不能继续援引 RCF。此时应逐项证明可判定性，而不是默认“几何对象仍然直观，所以算法仍然存在”。反过来，某个扩大语言不可判定，也不会推翻原半代数片段的可判定性。

## 10. 开放问题与活跃接口状态卡

### 10.1 不同距离问题：指数已基本解决，对数间隙仍在

设 \(d(n)\) 为平面 \(n\) 点所能决定的最少不同距离数。Guth–Katz 于 2015 年证明 \(d(n)=\Omega(n/\log n)\)，解决了长期追求的指数问题。经典网格仍提供 \(O(n/\sqrt{\log n})\) 量级上界，因此下界与上界之间尚有对数因子差距。

它应与单位距离问题分开：前者问“有多少种距离”，后者问“同一个距离能重复多少次”。将两篇结果混写会同时误报两个问题。

### 10.2 单位距离问题：2026 年猜想被反驳，最优增长率未定

设 \(u(n)\) 为平面 \(n\) 点中单位距离点对的最大数目。Erdős 曾猜想其增长为 \(n^{1+o(1)}\)。2026 年 OpenAI 模型给出固定正指数改进的构造，Alon 等九位作者发表 human-verified 的消化与核验文本；Sawin 进一步证明对任意大的 \(n\)，存在 \(n\) 点集具有超过 \(n^{1.014}\) 个单位距离点对。

因此，本档案不再把 Erdős 的近线性猜想列为开放，而列为**已被反驳**。但“已被反驳的猜想”不等于“整个问题已解决”：\(u(n)\) 的真实增长阶仍未确定。其他 2026 年预印本中的更强常数或上界改进，应逐篇按版本核验；本档案不以检索摘要选定所谓永久最佳界。

### 10.3 Hadwiger–Nelson 平面色数：正式基线与 2026 预印本分开

问题要求给平面每一点着色，使距离恰为 1 的两点不同色。2018 年 de Grey 的五色必需单位距离图把下界推进到 5，经典构造给出上界 7；这是长期正式文献基线。

2026 年 9 月 23 日落款、10 月 6 日公开的 OpenAI Math Release 预印本 *The Euclidean Plane Is Not Five-Colorable* 报告了不附加可测性等颜色类正则条件的不可五色证明，并提供形式化材料。后续 2026 年论文已按该预印本引用 \(6\le\chi(\mathbb R^2)\le7\)。本档案将其标为**预印本主张及形式化证据**，不将其等同于期刊同行评议已经完成；无论是否采用该下界更新，精确值都仍未确定。

### 10.4 点线关联：定理、极值和后续问题是三层

Szemerédi–Trotter 定理给出平面点线关联数的标准上界，Guth–Katz 等工作又展示多项式分割和关联方法的力量。一个上界已是定理，不代表任意受限点集、特殊域、单位距离图或高维推广都获得同样精确答案。

“开放问题”必须写出对象、约束和所问数量，不能只写“关联几何仍未完成”。

### 10.5 状态卡使用规范

| 必写字段 | 原因 |
|---|---|
| 精确问题陈述 | 防止把单位距离、不同距离和一般距离图混为一谈 |
| 下界与上界的方向 | 构造给下界，排除给上界，不能反向引用 |
| 结果日期与版本 | 2026 年进展使旧综述迅速过时 |
| 发表／预印本／形式化状态 | 不同证据等级不能合并成“学界公认” |
| 尚未解决的部分 | 猜想被反驳或指数被确定不表示全部渐近完成 |

## 11. 教材正典的概念依赖与常见误区

### 11.1 推荐的概念顺序，而非新教程

本档案只给出阅读依赖，不展开正式授课：

1. 仿射坐标与向量；
2. 内积、距离、行列式面积；
3. 直线与圆，包括特殊和退化情形；
4. 等距与相似，再进入二次曲线欧氏标准形；
5. 仿射变换与一般二次方程；
6. 齐次坐标和射影闭包；
7. 高次代数曲线、结式与交点；
8. 实代数数、半代数集和量词消去；
9. 数值条件、几何谓词与精确证书；
10. 按兴趣进入组合几何、计算几何或模型论。

顺序的理由是：先把“点如何表示”与“哪些量不变”弄清，再讨论曲线；先分清复与实、仿射与射影，再使用交点和分类定理；最后再讨论算法输出是否足以回答原问题。

### 11.2 十五个高频误区

| 误区 | 问题本质 |
|---|---|
| 解析几何就是 \(y=f(x)\) 图像 | 竖直线、圆、多值曲线和隐式曲线均被排除 |
| 笛卡尔在 1637 年直接写出现代全套公式 | 把后世教材规范化倒投回原典 |
| Fermat 的轨迹著作与切线极值著作是同一篇 | 著作题名、内容和成文史未分开 |
| 有古代表格或网格就有现代坐标几何 | 把表示相似误当概念同一 |
| 斜率能表示所有直线 | 竖直线无有限斜率 |
| \(B^2-4AC\) 决定全部实二次曲线 | 忽略完整矩阵、退化、空集与实点 |
| 判别式为零必有普通相切图 | 退化、重根和系数条件可能改变解释 |
| 射影几何中椭圆、抛物线、双曲线仍按原义区分 | 这些分类依赖无穷远直线和度量／仿射背景 |
| 两条二次曲线在实平面只有两个交点，Bézout 失效 | 复点、无穷远点和重数被遗漏 |
| Gröbner 基直接给出全部实几何结构 | 理想、根理想和实代数集被混同 |
| 数值图上相切就是证明相切 | 浮点误差和显示分辨率不能提供精确证书 |
| 可判定即可快速求解 | 元数学存在性与资源复杂度被混同 |
| \(\exists\mathbb R\) 上界适用于任意量词公式 | 存在片段与完整一阶理论未区分 |
| 一个开放问题被推进就是整个分支完成 | 问题陈述、上下界和剩余间隙未区分 |
| L2 表示没有文献或研究缺口 | 项目管理级别被误升格为知识完备声明 |

## 12. 高等数学接轨

### 12.1 线性代数

向量空间、线性映射、正交对角化、奇异值、二次型和行列式是解析几何的直接结构语言。二次曲线主轴化展示对称矩阵对角化；射影变换使用 \(3\times3\) 矩阵模尺度；拟合与稳健计算则进入条件数和数值线性代数。

### 12.2 微积分与微分几何

隐函数定理解释何时可把曲线局部写成函数图像；导数给出切线，曲率需要二阶信息，弧长和面积进入积分。奇点、拐点、渐近线和包络不能只用初等二次曲线公式处理。这里的“解析”逐渐获得分析学含义，应明确工具已经升级。

### 12.3 射影几何

齐次坐标、对偶、交比、配极和射影变换解释有限平面中的特殊分案如何统一。进一步可接 Cayley–Klein 几何和非欧模型，但度规绝对形和变换群必须另行定义。

### 12.4 代数几何与交换代数

多项式理想、代数集、维数、奇点、重数、消元和双有理等价把曲线问题推广到一般代数几何。Bézout 是入口而不是终点。实系数与实点还需实代数几何，不可只用代数闭域结论。

### 12.5 实代数几何与模型论

实闭域、半代数集、量词消去、Tarski–Seidenberg 转移、实代数数和 o-minimal 结构提供形式与拓扑工具。模型完备、量词消去、可判定性和 o-minimality 是不同性质，不能互相替代。

### 12.6 计算几何与数值分析

几何谓词、凸包、三角剖分、排列、Voronoi 图、稳健布尔运算和精确几何计算把坐标方法转为算法。数值分析提供误差、条件和稳定性；计算几何提供组合输出和谓词一致性；两者必须结合。

### 12.7 离散与组合几何

单位距离、不同距离、点线关联、染色、铺砌和点集实现把极值问题引入平面。多项式方法、拓扑方法、代数数论和图论可能同时出现。它们不是基础教程的附录，而是持续发展的研究区域。

### 12.8 优化、数据科学与计算视觉

正交距离回归、圆锥拟合、相机几何和射影重建都使用坐标与矩阵，但噪声模型、观测误差和优化目标改变了问题。数学上的精确曲线与统计上的拟合曲线应分开陈述。

## 13. 测绘结论与施工边界

### 13.1 对 C4 级别的最终解释

- 保持 L2，不重写基础教程；
- 不因 RCF 片段可判定而升记 L3；
- 不因高次曲线或离散问题艰深而否认基础教材的闭合；
- 不把复射影统一当成实仿射分类完成；
- 不把算法存在、软件运行、数值一致和证明完成混成同一状态。

### 13.2 本包明确不做的内容

1. 不撰写完整“公理—定理—方法—习题”正文；
2. 不新增另一套圆锥曲线符号标准；
3. 不证明或反驳 2026 年预印本，只登记其公开状态和可核入口；
4. 不声称穷尽所有解析几何文献；
5. 不修改章程、《封闭分支登记册》或其他分支；
6. 不收录来源不明或受版权保护的专著 PDF。

### 13.3 文献驱动的阅读路线

- **基础正典**：T1—T4，配合《测绘》第 3—4 节。
- **原典与历史**：P1—P9、H1—H6，配合第 2 节。
- **射影与代数曲线**：P8—P12、T5—T7，配合第 5 节。
- **形式与算法**：F1—F10，配合第 6—7、9 节。
- **数值稳健**：N1—N5，配合第 8 节。
- **开放问题**：O1—O9，配合第 10 节；每次引用前重新核对版本。

---

# English Version

# C4 Plane Analytic Geometry | Survey

> Version: v0.1 | Status snapshot: 2026-12-03  
> Purpose: to document predecessor work, core theory, algorithmic interfaces, and open boundaries in plane analytic geometry; not to write a formal textbook.  
> Overall judgement: C4 remains L2, textbook closure. Decidability of the finite first-order semialgebraic fragment does not imply that coordinate geometry as a whole, arbitrary curves, or discrete geometry has reached L3 or L4.

## 0. Overview of the landscape

Plane analytic geometry is not a single list of “coordinate formulas plus conics.” It is an intersection of five different modes of organization:

1. **The curricular canon**: coordinates, distance, lines, circles, quadratic equations, standard curves, and coordinate changes.
2. **Structural theory**: vector spaces, inner products, determinants, transformation groups, projective completion, duality, and invariants.
3. **Curve theory**: real and complex algebraic curves, singularities, intersections, multiplicities, real algebraic sets, and semialgebraic sets.
4. **Computation and metamathematics**: RCF decision methods, resultants, Gröbner bases, CAD, mechanical proving, complexity, exact predicates, and numerical robustness.
5. **Research frontiers**: combinatorial and discrete geometry, incidence structures, distance counts, coloring, and methods crossing into number theory.

These layers supply languages and tools to one another, but they do not share one criterion of “completion.” A textbook can close the first layer pedagogically while making no attempt at the curve classification of the third or the open problems of the fifth. C4’s L2 answers only whether the elementary course should be reconstructed; it does not issue a completion certificate for the other layers.

## 1. Objects, terminology, and criteria

### 1.1 The terminological boundary of “plane analytic geometry”

Here “analytic” refers to the historical name *analytic geometry*, meaning coordinate geometry. It is not an umbrella for modern complex analytic geometry, rigid analytic geometry, analytic-variety theory, or real subanalytic geometry. The principal setting is the affine or Euclidean plane \(\mathbb R^2\) and its algebraic extensions. Solid analytic geometry appears only when a common method requires it; this archive does not create a separate three-dimensional course.

“Elementary” likewise has four different meanings:

- curricular elementary: requiring no prior abstract algebra or advanced analysis;
- methodological elementary: using coordinates, algebraic operations, and finite constructions;
- logical *elementary*: expressible in a specified first-order formal language;
- elementary under the project charter: not assuming limits, topology, abstract structures, or infinite constructions by default.

Satisfying one condition does not automatically satisfy the other three.

### 1.2 Evidence and status labels used in this survey

| Label | Meaning | Rule of use |
|---|---|---|
| Canonical | Definitions, theorems, and methods stably taught across generations of textbooks | Coordinate, field, nondegeneracy, and domain hypotheses still must be stated |
| Published specialized result | A result with an explicit journal, issue, publisher, or formal publication record | Depth does not retroactively make it part of the elementary canon |
| Algorithmic principle | A proved method or upper bound | It does not automatically imply that available software will finish in acceptable time |
| Engineering and certificates | Exact predicates, intervals, residuals, error bounds, formalization, or computational certificates | State what the certificate verifies and do not enlarge its scope |
| Preprint claim | A public result whose general peer-review status must be distinguished | Give authors, version, and date; do not present it as permanent consensus |
| Open | No complete answer to the stated problem is presently available | Search failure or automated-access failure is not evidence of openness |

### 1.3 Object-classification table

| Object | Typical language | Principal connection | Critical boundary |
|---|---|---|---|
| Points, vectors, lines | Linear equations, inner products, determinants | Linear algebra | Parallelism, coincidence, perpendicularity, and coordinate choice |
| Circles and conics | Quadratic equations, matrices, signatures | Quadratic forms and projective geometry | Real points, degeneracy, empty loci, repeated lines, and points at infinity |
| Higher-degree algebraic curves | Polynomial ideals, resultants, singularities, multiplicities | Algebraic geometry | Real/complex, affine/projective, and common components |
| Semialgebraic sets | Polynomial equations and inequalities with first-order quantifiers | Real algebraic geometry and model theory | Coefficient encoding, quantifier structure, and output format |
| Smooth or transcendental curves | Functions, derivatives, integrals, limits | Calculus and differential geometry | No automatic inheritance from the polynomial RCF fragment |
| Arbitrary point sets and distance graphs | Sets, graphs, combinatorial counts | Discrete geometry and combinatorics | A finite-graph question differs from a question about the whole plane |
| Numerical configurations | Floating-point data, errors, condition numbers, predicates | Numerical analysis and computational geometry | A small residual is not an exact Boolean answer |

## 2. Chronology of predecessor work

| Period | Person or text | Contribution and position for C4 |
|---|---|---|
| c. 200 BCE | Apollonius, *Conics* | A systematic synthetic theory of ellipses, parabolas, hyperbolas, their diameters, tangents, and conjugate relations; prehistory, not a modern coordinate system |
| 3rd–4th century | Pappus, *Collection* | Preserved locus, construction, and synthetic problems that later supplied a problem corpus for algebraization |
| Han compilation and later commentaries | *Nine Chapters* and traditions of surveying and right triangles | Treated geometric magnitudes through equations, surveying, and algorithms; to be studied on their own terms rather than called Cartesian coordinates retrospectively |
| 11th century | Omar Khayyam’s algebraic work | Used intersections of conics to discuss cubic equations, a major algebraic–geometric interface rather than a modern function-graph course |
| 14th century | Nicole Oresme’s graphical representation of qualities and motions | Represented intensity and change geometrically, forming part of the prehistory of coordinatization without erasing its difference from early modern algebraic curves |
| After 1607 | Chinese transmission of Euclid and later exchanges in calendrical science and surveying | Changed Chinese geometric language and demonstrative resources; translating Euclidean axioms is not identical to transmitting analytic geometry |
| 1629 / 1636–1637; 1679 | Fermat, *Ad locos planos et solidos isagoge* | Studied loci through equations in two unknowns; the dates belong to different stages of composition and circulation, while first formal publication in 1679 is recorded separately |
| 1637 | Descartes, *La Géométrie* | Systematically joined geometric construction, unknowns, and algebraic operations; the original should not be read as if it already contained the full notation of a modern textbook |
| 1649; 1659–1661 | Van Schooten’s Latin edition and expansion; Jan de Witt | Disseminated and annotated Cartesian methods and normalized curve equations |
| 1655 | Wallis, *Tractatus de sectionibus conicis* | Treated conics analytically as part of the history of equation-based textbooks |
| 1707 | L’Hôpital, *Traité analytique des sections coniques* | Exemplified further pedagogical normalization of analytic conic theory |
| 1748 | Euler, *Introductio in analysin infinitorum*, vol. 2 | Brought plane and space curves, coordinate changes, and higher-degree curves into a systematic analytic account |
| 1827 | Möbius, *Der barycentrische Calcul* | Developed barycentric coordinates, projective mappings, and transformation ideas fundamental to homogeneous coordinates |
| 1828–1831; 1835 | Plücker’s analytic-geometry studies | Advanced abbreviated notation, homogeneity, duality, and the study of higher-degree plane curves |
| 19th century | Major treatises by Salmon and others on conics and higher plane curves | Organized analytic, projective, and algebraic-curve methods into large reference works; historical notation and modern textbooks must be read in distinct layers |
| 1872 | Klein’s Erlangen programme | Compared geometries through transformation groups and invariants, unifying metric, affine, and projective perspectives |
| After 1899 | Hilbert’s foundations and later axiomatizations | Clarified order, continuity, and models underlying coordinate geometry; not to be conflated with Tarski’s first-order fragment |
| 1948; 1951 | Tarski | The report and revision on decision methods for elementary algebra and geometry connected explicit first-order coordinate geometry to RCF quantifier elimination |
| 1960s–1980s | Buchberger, Collins, Wu Wen-tsün, and successors | Gröbner bases, CAD, characteristic sets, and mechanical geometry proving developed as distinct algorithmic traditions |
| 1986; 1988 | Ben-Or–Kozen–Reif; Canny | Advanced the complexity of elementary algebra and geometry and the PSPACE approach to the existential theory of the reals |
| 1984; 1997 | Spencer–Szemerédi–Trotter; Székely | The unit-distance upper bound and its crossing-number proof linked coordinate questions to incidence theory and graph theory |
| 1997 | Shewchuk | Adaptive-precision floating-point arithmetic and robust geometric predicates sharply separated mathematical equalities from floating-point implementations |
| After 2006 | Basu–Pollack–Roy and subsequent improvements | Real algebraic numbers, quantifier elimination, semialgebraic topology, and complexity formed a systematic algorithmic toolkit |
| 2009/2010; 2024/2026 | Schaefer's conference and formal versions; the \(\exists\mathbb R\) compendium as preprint and formal chapter | Placed many geometric and topological realization problems within the existential theory of the reals and enabled systematic comparison; the preprint year does not supersede the formal publication year |
| 2015 | Guth–Katz | Proved an \(\Omega(n/\log n)\) lower bound for planar distinct distances, demonstrating the depth of polynomial and incidence methods |
| 2018 | De Grey and Polymath16 | A unit-distance graph requiring five colors and later reductions raised the lower bound for the chromatic number of the plane to 5 |
| 2026 | The OpenAI construction, the verification-oriented exposition by Alon et al., and Sawin’s explicit refinement | Erdős’s near-linear unit-distance conjecture was disproved; Sawin proved an explicit lower bound exceeding \(n^{1.014}\) for arbitrarily large \(n\), while the optimal growth rate remains open |
| 2026 | The preprint *The Euclidean Plane Is Not Five-Colorable* and subsequent citations | Reported a proof without regularity assumptions on color classes and supplied formalization material; this archive records it as a preprint claim, under which \(6\le\chi(\mathbb R^2)\le7\), not as a determination of the exact value |

## 3. Coordinates, vectors, metric structure, and transformations

### 3.1 Coordinates are not the points themselves

Coordinates depend on an origin, basis, orientation, and unit. Affine coordinates permit a general basis, whereas rectangular Cartesian coordinates also require an orthonormal basis for the inner product. Distance and angle formulas for orthonormal coordinates cannot simply be copied into oblique coordinates. Homogeneous coordinates additionally identify nonzero scalar multiples, so one geometric point has many representatives.

A complete coordinate record should specify:

- the base field: real, complex, real closed, or another field;
- the type of space: affine, Euclidean, or projective;
- the coordinate convention: basis, orientation, scale, and homogeneous equivalence;
- the permitted transformations: isometric, similarity, affine, or projective;
- whether each geometric quantity is invariant under the chosen group.

### 3.2 Vectors, inner products, and determinants

Vectors separate displacement between points from absolute position. The inner product gives length and orthogonality:

\[
\langle u,v\rangle=u_1v_1+u_2v_2,\qquad
\|u\|^2=\langle u,u\rangle.
\]

The two-dimensional determinant gives signed area:

\[
[u,v]=u_1v_2-u_2v_1.
\]

Three points \(P_1,P_2,P_3\) are collinear exactly when \([P_2-P_1,P_3-P_1]=0\), and their signed triangle area is half this determinant. This equivalence presupposes exact arithmetic; a floating-point determinant near zero is not a proof of collinearity.

### 3.3 Distance, angle, and section ratios

Euclidean distance and angle come from the inner product and are not preserved by every coordinate transformation. Section ratios, barycenters, and parallelism belong to the affine level; length ratios, angles, circles, and perpendicularity require metric structure; cross-ratio and the structure at infinity belong to the projective level. Moving a formula between levels requires a proof that the relevant invariant survives.

### 3.4 Isometry, similarity, affine, and projective groups

| Transformation group | Representative planar form | Typical preserved structure | Typical structure not preserved |
|---|---|---|---|
| Isometry | Orthogonal linear part plus translation | Distance, angle, absolute area, circles | The coordinates of a point themselves |
| Similarity | Nonzero scale times an isometry | Angles, length ratios, circles to circles | Absolute length |
| Affine | Invertible linear map plus translation | Collinearity, parallelism, section ratios, area ratios | General angles, distances, and circles |
| Projective | Invertible \(3\times3\) matrix on homogeneous coordinates, modulo nonzero scale | Incidence, cross-ratio, and projective types of lines and conics | Parallelism, betweenness, ordinary distance, and angle |

The assertion that “every conic can be reduced to a standard form” must specify the group. Affine, Euclidean, real projective, and complex projective normal forms are not the same classification table.

### 3.5 Complex numbers and matrices as additional coordinate languages

Writing \(z=x+iy\) for \((x,y)\) expresses rotation and scaling as \(z\mapsto az\) and translation as \(z\mapsto z+b\). Matrices unify quadratic forms, coordinate changes, and projective actions. These representations simplify computation but do not automatically handle multivalued functions, complex projective points, or real-point selection. Intersections obtained after complexification must still be checked against the original real geometric conditions.

## 4. The canonical theory of lines, circles, and conics

### 4.1 Line equations and the normal-vector viewpoint

A line can be written

\[
ax+by+c=0,\qquad (a,b)\ne(0,0).
\]

The coefficients \((a,b)\) form a normal vector, not a direction vector. The distance from \(P_0=(x_0,y_0)\) to the line is

\[
\frac{|ax_0+by_0+c|}{\sqrt{a^2+b^2}}.
\]

The slope form \(y=kx+b\) suits a function viewpoint but omits vertical lines; two-point and intercept forms likewise have denominator and zero restrictions. Pencils, intersections, and angle formulas require separate treatment of parallel, coincident, and perpendicular cases.

### 4.2 Circles, radical axes, and tangency

The general equation of a circle has equal nonzero coefficients for \(x^2\) and \(y^2\), no \(xy\) term, and a positive squared radius after completing the square. Zero squared radius gives a point circle, while a negative value gives no real points. Subtracting two circle equations gives the radical axis under appropriate conditions, but coincident circles cannot be treated as an ordinary intersection case.

A line is tangent to a circle when the quadratic obtained by substitution has zero discriminant, or equivalently, in a nondegenerate real circle, when the distance from the center to the line equals the radius. Empty circles, point circles, and degenerate lines require extra hypotheses. Tangency is both a multiplicity phenomenon and a real positional relation; neither viewpoint replaces the other.

### 4.3 The matrix of a general conic

A general conic is written

\[
Ax^2+Bxy+Cy^2+Dx+Ey+F=0,
\]

or, with \(X=[x:y:1]^T\), as \(X^TQX=0\). The matrix \(Q_2\) of the quadratic part controls principal-axis directions under rotation, while the full matrix \(Q\) controls projective degeneracy including translation.

- \(\det Q_2>0\): elliptic quadratic part;
- \(\det Q_2=0\): parabolic quadratic part;
- \(\det Q_2<0\): hyperbolic quadratic part.

The expression \(B^2-4AC=-4\det Q_2\) records the same information in another form.

### 4.4 Necessary levels in real affine and Euclidean classification

| Broad type | Representative nondegenerate real locus | Cases to exclude or list separately |
|---|---|---|
| Elliptic | Real ellipse | Empty elliptic locus and single point |
| Parabolic | Parabola | Two distinct parallel lines, a repeated line, and an empty locus |
| Hyperbolic | Hyperbola | Two intersecting lines |
| Lower-rank quadratic part | Requires the full matrix and rank analysis | Lines, repeated lines, empty loci, and nonstandard curves |

“Nondegenerate” in projective matrix language usually means \(\det Q\ne0\), but real affine classification also requires intersections with the line at infinity and real-point conditions. Real ellipses, imaginary ellipses, and point loci cannot be separated by one quadratic discriminant alone. Euclidean classification additionally retains axis lengths, eccentricity, and focal distances; affine classification does not preserve these numerical quantities.

### 4.5 Foci, directrices, tangents, and polars

The focus–directrix definition, the conic-section definition, and the quadratic-equation definition agree for nondegenerate real conics, but the implications require hypotheses. Tangents can be obtained from repeated roots after substitution, gradients, polars, or differentiation. These algebraic and analytic methods have different scopes and premises.

For nondegenerate \(Q\), the polar of a point \(P\) with respect to the conic is \(P^TQX=0\). Pole–polar relations belong to projective and polarity theory. Applying them mechanically to degenerate conics, or calling every polar a tangent, discards essential conditions.

### 4.6 The value and cost of parametrization

Lines and circles admit rational or trigonometric parametrizations, and nondegenerate conics with suitable real points admit further rational-parametrization methods. Parametrization turns a locus into a problem about a parameter domain, but it may introduce:

- missing points or points at infinity;
- parameter domains and denominators;
- many-to-one or one-to-many correspondences;
- differences between real and complex parameters;
- arc length and angle not varying linearly with the parameter.

Parametrization changes the representation; it does not eliminate geometric complexity without cost.

## 5. Homogeneous coordinates, projective interfaces, and algebraic curves

### 5.1 From the affine plane to the projective plane

An affine point \((x,y)\) corresponds to \([x:y:1]\), and every \(\lambda\ne0\) gives the same point \([\lambda x:\lambda y:\lambda]\). Coordinates \([x:y:0]\) represent points at infinity, and lines also have homogeneous coefficients. Point–line incidence becomes the vanishing of a bilinear form. Duality, cross-ratio, and perspective transformations then form a unified theory.

The projective plane, however, does not carry the original global Euclidean distance, angle, and betweenness relations. The meeting of parallel lines at a point at infinity does not mean that they share a finite point in the original affine plane.

### 5.2 Projective classification of conics

Nondegenerate conics are highly unified in the complex projective plane; real projective classification must additionally distinguish signature and real points. Affine ellipses, parabolas, and hyperbolas can be understood through their intersections with the line at infinity, but this unification does not erase their different finite metric forms.

Three questions must be answered separately:

1. In the complex projective plane, what are the rank and equivalence class of \(Q\)?
2. In the real projective plane, do real points exist, and what is the signature?
3. After choosing a line at infinity, what is the finite locus in the original affine plane?

Omitting any of these steps turns “projective unification” into the false claim that real affine classification is unnecessary.

### 5.3 The full hypotheses of Bézout’s theorem

Over an appropriate algebraically closed field, two projective plane algebraic curves without a common component have a total intersection count, with multiplicities, equal to the product of their degrees. The statement requires:

- an algebraically closed field, usually the complex numbers at the first stage;
- the projective plane, so intersections at infinity are counted;
- intersection multiplicities, including tangency;
- no common component, excluding infinitely many common points.

Thus, seeing fewer than four intersections of two real conics in the real affine plane does not refute Bézout: missing intersections may be nonreal, at infinity, or counted with multiplicity. When a common component exists, component, ideal, and residual-intersection methods are required instead.

### 5.4 Resultants, Gröbner bases, and common zeros

Resultants eliminate variables and detect common polynomial factors. Gröbner bases transform polynomial ideals into forms suited to elimination, dimension, and ideal-membership questions. Both treat curve intersections, but their outputs mean different things:

- a zero resultant does not automatically give every real intersection and its multiplicity;
- lexicographic Gröbner elimination does not automatically perform real-root selection;
- the number of complex zeros need not equal the number of real zeros;
- equality of ideals, equality of radical ideals, and equality of real algebraic sets are different assertions.

### 5.5 Singularities, branches, and real geometry

Derivatives and Jacobians help identify singularities, but “the gradient vanishes” must still be combined with the defining equation, the field, and the singularity type. A real curve can have isolated real points or multiple connected components even where a purely complex picture looks uniform. The topology, real branches, and real singularities of higher-degree curves cannot be read from a complex projective classification table alone.

## 6. The first-order semialgebraic fragment and mechanical proving

### 6.1 The input language must precede a decidability claim

The basic RCF language used here consists of finitely many polynomial equations and inequalities, Boolean combinations, and quantifiers over real variables. Coefficients must be given computably, quantifiers must range over real elements rather than sets or functions, and the formula must have finite length. Only after these conditions are stated should Tarski, Collins, and later real algebraic algorithms be invoked.

If “arbitrary curve” means an arbitrary real-coefficient polynomial curve, its coefficient representation must still be specified. If it means an arbitrary continuous curve, arbitrary analytic function, or arbitrary point set, the object has generally left the language above. One informal phrase can therefore conceal several different mathematical claims.

### 6.2 Semialgebraic sets and quantifier elimination

Semialgebraic sets are defined by finite polynomial sign conditions. Projections, existential quantifiers, and the existence of a point satisfying constraints fall within this framework. Quantifier elimination converts a quantified formula into an equivalent quantifier-free one. Typical outputs include a truth value, parameter regions, sign conditions, sample points, or a cylindrical decomposition.

Quantifier elimination is more than “solving equations”: inequalities, open and closed boundaries, emptiness, connectivity, and quantifier alternation can all be central. A huge quantifier-free output need not be human-readable.

### 6.3 Transfer between real closed fields and real algebraic points

The first-order theory of real closed fields has a transfer principle: a first-order sentence with permitted coefficients holds in one real closed field exactly when it holds in every real closed field. Consequently, certain finite polynomial systems with solutions in \(\mathbb R\) also have solutions in the field of real algebraic numbers. This is important for finite unit-distance graphs, algebraic configurations, and exact certificates.

It does not assert that every original solution was algebraic, give a minimal coordinate degree, or turn every point of a continuous family into an algebraic point. It guarantees only that the required first-order existential statement has a realization in the specified model.

### 6.4 Nondegeneracy conditions in geometric theorem proving

When algebraizing a geometric theorem, one should list:

1. which points are free and which are generated by constructions;
2. whether a construction requires distinct points, nonconcurrent lines, or nonzero denominators;
3. whether the conclusion is an identity, an existence claim, or a statement valid in general position;
4. whether degenerate diagrams still satisfy the original statement or are explicitly excluded;
5. whether the desired output is a truth value, an algebraic certificate, or a readable derivation.

“True under nondegeneracy hypotheses” and “true for every diagram” are different conclusions. Hidden nondegeneracy assumptions often arise from intersections, angle bisectors, feet of perpendiculars, points of tangency, and parametrizations.

### 6.5 Distinct mechanical-proving traditions must not be conflated

| Route | Principal object | Typical strength | Typical warning |
|---|---|---|---|
| Gröbner bases | Polynomial ideals and elimination | Ideal membership, elimination, algebraic identities | Real roots, order, and inequalities require further work |
| Characteristic sets / Wu’s method | Triangularization of polynomial systems and geometric theorems | Constructive geometry and a major mechanical-proving tradition | Initials, nondegeneracy conditions, and reducible branches |
| Resultants | Eliminating one variable and detecting common roots | Low-dimensional intersections and discriminant conditions | Multiplicities, extraneous factors, and real-point selection |
| CAD | Real sign conditions and quantifier elimination | Full semialgebraic decomposition and sample points | Worst-case resource demands and output size |
| Numerical verification | Floating-point computation and diagram inspection | Rapid exploration and candidate counterexamples | Cannot by itself prove an exact universal statement |

### 6.6 Objects outside this fragment

- curve or graph families with general quantification over a natural-number parameter;
- full theories containing general transcendental functions;
- second-order quantification over point sets, functions, or predicates;
- arbitrary infinite branching, series, or limiting processes;
- optimization of proof length, construction quality, or human readability;
- automatic solution of entire families of discrete-geometry problems.

The positive formal claim for C4 is therefore “the explicitly specified first-order semialgebraic fragment is decidable,” not “all analytic geometry is decidable.”

## 7. Map of exact algorithms

### 7.1 Linear and quadratic systems

Linear systems are handled by Gaussian elimination, matrix rank, least squares, and related tools. Two conic equations can be reduced by elimination to a low-degree polynomial system, but intermediate degrees, repeated roots, and sign conditions require exact control. A standard formula supplies one algorithmic path, not necessarily the shortest path in a degenerate case.

A solver should distinguish:

- all complex solutions, all real solutions, or mere existence;
- coordinates, multiplicities, parameter regions, or connected components;
- rational, real algebraic, or approximately floating-point coefficients;
- exact certificates or numerical approximations as output.

### 7.2 Real-root isolation and real algebraic numbers

A real algebraic number can be represented exactly by a defining polynomial together with an isolating interval, a sign encoding, or another exact certificate. Real-root isolation places each root in a disjoint rational interval and then supports comparison and refinement through subdivision, sign evaluation, and interval operations.

Such representations permit exact approximation: numerical values can be produced within any prescribed positive error, while the identity of the number is fixed by its algebraic certificate. A double-precision value alone cannot distinguish two extremely close distinct roots or prove that a root is repeated.

### 7.3 Discriminants, resultants, and Gröbner bases

Discriminants reveal repeated roots or particular degeneracies, resultants detect common roots and eliminate variables, and Gröbner bases support ideal operations. Their value in analytic geometry lies not only in producing answers but also in translating geometric conditions into checkable algebraic objects.

Risks include intermediate expression swell, term-order choices, extraneous components, multiplicity interpretation, and loss of information when returning from complex algebra to real geometry. Naming an algorithm does not replace the hypotheses of the theorem behind it.

### 7.4 Cylindrical algebraic decomposition

CAD decomposes real space into cylindrical cells on which specified polynomials have invariant signs and supplies sample points. It supports quantifier elimination, parameter partitions, existence, and connectivity information, but its general worst-case resource demand is high. Variable ordering, equational constraints, partial CAD, improved projection, and specialized existential algorithms all affect practical performance.

“CAD can solve it” must not be rewritten as “every input size is immediately tractable,” and decidability does not imply a short proof.

### 7.5 Proof levels of different outputs

| Output | Conclusion it can support | Checks still required |
|---|---|---|
| Numerical intersection list | Candidate approximate solutions | Missing solutions, repeated roots, reality, and error certificates |
| Resultant / discriminant | Algebraic conditions for common roots or degeneracy | Extraneous factors, real roots, multiplicities, and domains |
| Gröbner basis | Ideal and elimination conclusions | Radical ideals, real algebraic sets, and nondegenerate branches |
| Isolating intervals and defining polynomials | Identities of real algebraic numbers and real-root lists | Disjoint intervals, precision, and input coefficients |
| CAD samples and decomposition | Semialgebraic sign regions and quantifier results | Variable order, implementation completeness, and output interpretation |
| Formal derivation | A theorem in a specified formal system | Axioms, definitions, nondegeneracy assumptions, and formalization scope |

## 8. Numerics, fitting, and robust geometric predicates

### 8.1 Conditioning comes before asking whether a computation is accurate

The intersection of two nearly parallel lines is highly sensitive to coefficient perturbations. Nearly tangent curve intersections may split or disappear under perturbation. More displayed digits do not necessarily restore geometric reliability. Input error, output sensitivity, and proximity to degeneracy must be analyzed before selecting an algorithm and precision.

A numerically stable algorithm controls a specified error measure; it does not guarantee accurate coordinates for every ill-conditioned problem. Well-posedness and conditioning, forward and backward error, and absolute and relative error should be distinguished.

### 8.2 Numerical significance of homogeneous coordinates and matrix methods

Homogeneous coordinates avoid certain special cases involving infinity and scale, while matrices turn intersections, quadratic forms, and fitting into linear algebra. Overall coordinate scaling, however, changes conditioning, and determinant magnitude is not a reliable degeneracy test by itself. Practical algorithms need appropriate normalization and a mathematical basis for rank, singular values, and thresholds.

### 8.3 Orthogonal-distance fitting

Fitting a line, circle, or conic by perpendicular residuals differs from minimizing the sum of squares of an algebraic expression \(F(x,y)\). Algebraic fitting is convenient but can depend on coordinate scaling and introduce geometric bias. Orthogonal-distance fitting better matches a metric objective but usually introduces nonlinear optimization, local minima, and parametrization issues.

A fitted curve is not an exact curve on which every data point lies. If an exact incidence relation is required, use exact algebra or a proof with an explicit error model.

### 8.4 Orientation and incircle predicates

The orientation predicate is the sign of a determinant, and the incircle predicate can also be written as a polynomial sign test. Floating-point computation may:

- evaluate a nonzero determinant as zero;
- evaluate a negative value as positive;
- give inconsistent orientations for the same points under different operation orders;
- cause later triangulation, convex-hull, or Boolean algorithms to fail through inconsistency.

Shewchuk’s approach uses error bounds and adaptive increases in precision, reaching an exact sign when necessary. Its central idea is not “always use extremely high precision,” but to filter cheaply first and upgrade only when the error bound cannot determine the sign.

### 8.5 Interval certificates and symbolic–numeric hybrids

Interval arithmetic supplies guaranteed enclosures of real ranges and can be combined with subdivision to exclude regions or certify signs. Symbolic–numeric methods use numerical computation to locate candidates and then validate them through exact arithmetic, intervals, or algebraic certificates.

A certificate must address the original question: a small residual at an approximate point does not prove a nearby real root; verifying the edge lengths of a finite graph does not prove noncolorability; and verifying a formal statement does not prove that the statement captured every aspect of the intended geometry.

## 9. Complexity and metamathematical boundaries

### 9.1 The existential theory of the reals

\(\exists\mathbb R\) is the complexity class associated with deciding truth in the existential theory of the reals and corresponds to many geometric realization problems. The standard inclusions are

\[
\mathrm{NP}\subseteq\exists\mathbb R\subseteq\mathrm{PSPACE}.
\]

Canny’s 1988 work gave the major PSPACE upper bound for the existential theory of the reals. Schaefer and later authors showed that several geometric, graph, and topological realization problems are \(\exists\mathbb R\)-complete. “Complete” here applies only to specified problems and cannot be generalized to “every problem in analytic geometry is \(\exists\mathbb R\)-complete.”

As of this snapshot, equality of \(\exists\mathbb R\) with NP or PSPACE must not be presented as a known result.

### 9.2 The existential theory differs from the full first-order theory

Sentences containing only existential quantifiers and the full RCF first-order theory with arbitrary quantifier alternation are not the same input class. An upper bound for \(\exists\mathbb R\), a lower-bound construction for quantifier elimination of arbitrary formulas, and a specialized fixed-variable algorithm can coexist without contradiction.

Every complexity comparison must specify:

- whether formulas are quantifier-free, existential only, or permit alternation;
- whether the number of variables, polynomial degrees, and coefficient bit lengths are fixed;
- whether the model measures bit complexity, algebraic operations, or another resource;
- whether the task is existence, all solutions, a quantifier-free equivalent, or CAD.

### 9.3 Doubly exponential conclusions must not be overused

The Davenport–Heintz construction gives a doubly exponential space lower bound for real quantifier elimination and an associated time requirement; it depends on particular formulas and quantifier structure. It demonstrates worst-case difficulty for general quantifier elimination, not that every conic exercise needs doubly exponential resources, and it does not contradict the PSPACE upper bound for the existential fragment.

### 9.4 Undecidability risks beyond the decidable fragment

Once a language permits general quantification over natural numbers, arbitrary functions or sets, or transcendental structure capable of encoding integer arithmetic, RCF results no longer apply. Decidability must then be proved case by case rather than inferred from the visual intuitiveness of geometry. Conversely, undecidability of an expanded language does not overturn decidability of the original semialgebraic fragment.

## 10. Status cards for open problems and active interfaces

### 10.1 Distinct distances: the exponent is essentially settled, a logarithmic gap remains

Let \(d(n)\) be the minimum number of distinct distances determined by \(n\) points in the plane. Guth–Katz proved in 2015 that \(d(n)=\Omega(n/\log n)\), resolving the long-sought exponent question. The classical grid still gives an \(O(n/\sqrt{\log n})\) upper bound, leaving a logarithmic-factor gap between lower and upper bounds.

This problem must be separated from unit distances: the former asks how many different distances occur, while the latter asks how often one distance can be repeated. Conflating the two results misreports both problems.

### 10.2 Unit distances: the conjecture was disproved in 2026, while optimal growth remains open

Let \(u(n)\) be the maximum number of unit-distance pairs among \(n\) points in the plane. Erdős conjectured growth \(n^{1+o(1)}\). In 2026 an OpenAI model produced a construction with a fixed positive exponent improvement; nine authors including Alon published a human-verified digested exposition, and Sawin subsequently proved that for arbitrarily large \(n\), some \(n\)-point sets have more than \(n^{1.014}\) unit-distance pairs.

This archive therefore no longer lists Erdős’s near-linear conjecture as open but as **disproved**. A disproved conjecture does not make the entire problem solved: the true growth order of \(u(n)\) remains unknown. Stronger constants or upper-bound improvements in other 2026 preprints require version-by-version verification; this archive does not select a supposedly permanent best bound from search snippets.

### 10.3 The Hadwiger–Nelson problem: separate the published baseline from the 2026 preprint

The problem asks for a coloring of every point of the plane so that points at distance exactly one receive different colors. De Grey’s 2018 five-chromatic unit-distance graph raised the lower bound to 5, while a classical construction gives upper bound 7; this is the long-standing formal-publication baseline.

The OpenAI Math Release preprint *The Euclidean Plane Is Not Five-Colorable*, dated September 23, 2026 and publicly released on October 6, reports a proof without measurability or other regularity assumptions on color classes and supplies formalization material. Later 2026 papers already cite it as yielding \(6\le\chi(\mathbb R^2)\le7\). This archive labels it a **preprint claim with formalization evidence**, not a completed journal peer-review baseline. Whether or not the updated lower bound is adopted, the exact value remains undetermined.

### 10.4 Point–line incidences: theorems, extremal values, and further problems are three levels

The Szemerédi–Trotter theorem gives the standard upper bound for planar point–line incidences, and works such as Guth–Katz demonstrate the power of polynomial partitioning and incidence methods. An established upper bound does not imply equally sharp answers for every restricted point set, special field, unit-distance graph, or higher-dimensional analogue.

An “open problem” must specify its objects, restrictions, and target quantity; “incidence geometry is unfinished” is not a usable statement.

### 10.5 Rules for using status cards

| Required field | Reason |
|---|---|
| Exact problem statement | Prevents conflation of unit distances, distinct distances, and general distance graphs |
| Direction of lower and upper bounds | Constructions give lower bounds and exclusions give upper bounds; citations cannot be reversed |
| Result date and version | Developments in 2026 quickly outdated older surveys |
| Publication / preprint / formalization status | Different evidence levels cannot be merged into “accepted by the community” |
| The unresolved remainder | Disproving a conjecture or determining an exponent does not settle every asymptotic question |

## 11. Conceptual dependencies and common errors in the textbook canon

### 11.1 A recommended dependency order, not a new course

This archive supplies only a reading dependency, not formal instruction:

1. affine coordinates and vectors;
2. inner products, distance, and determinant area;
3. lines and circles, including special and degenerate cases;
4. isometries and similarities, followed by Euclidean normal forms of conics;
5. affine transformations and the general quadratic equation;
6. homogeneous coordinates and projective completion;
7. higher-degree algebraic curves, resultants, and intersections;
8. real algebraic numbers, semialgebraic sets, and quantifier elimination;
9. numerical conditioning, geometric predicates, and exact certificates;
10. combinatorial geometry, computational geometry, or model theory according to purpose.

The rationale is to understand how points are represented and which quantities are invariant before studying curves; to distinguish real from complex and affine from projective before using intersection and classification theorems; and only then to decide whether an algorithmic output answers the original question.

### 11.2 Fifteen frequent errors

| Error | Underlying problem |
|---|---|
| Analytic geometry is only the graph of \(y=f(x)\) | Vertical lines, circles, multivalued curves, and implicit curves are excluded |
| Descartes wrote the full modern formula system in 1637 | Later textbook normalization is projected back into the original |
| Fermat’s locus treatise and his maxima/minima/tangents work are one text | Titles, contents, and composition histories have not been separated |
| An ancient table or grid already constitutes modern coordinate geometry | Similarity of representation is mistaken for identity of concept |
| Slope represents every line | Vertical lines have no finite slope |
| \(B^2-4AC\) determines every real conic | The full matrix, degeneracy, empty loci, and real points are ignored |
| Zero discriminant always means ordinary geometric tangency | Degeneracy, repeated roots, and coefficient hypotheses can change the interpretation |
| Ellipse, parabola, and hyperbola retain their original meaning in projective geometry | These classes depend on the line at infinity and metric or affine background |
| Two conics with only two visible real intersections refute Bézout | Nonreal points, points at infinity, and multiplicities are omitted |
| A Gröbner basis directly gives the full real geometric structure | Ideals, radical ideals, and real algebraic sets are conflated |
| Tangency in a numerical picture proves tangency | Floating-point error and display resolution supply no exact certificate |
| Decidable means rapidly solvable | Metamathematical existence and resource complexity are conflated |
| An \(\exists\mathbb R\) bound covers arbitrarily quantified formulas | The existential fragment and full first-order theory are not distinguished |
| Progress on one open problem completes an entire branch | Problem statement, bounds, and residual gaps are not distinguished |
| L2 means there are no bibliographic or research gaps | A project-management level is promoted to a claim of complete knowledge |

## 12. Connections to advanced mathematics

### 12.1 Linear algebra

Vector spaces, linear maps, orthogonal diagonalization, singular values, quadratic forms, and determinants provide the immediate structural language of analytic geometry. Principal-axis reduction of conics exemplifies symmetric-matrix diagonalization; projective transformations use \(3\times3\) matrices modulo scale; fitting and robust computation lead to conditioning and numerical linear algebra.

### 12.2 Calculus and differential geometry

The implicit-function theorem explains when a curve can locally be written as a function graph; derivatives give tangents, curvature requires second-order information, and arc length and area require integration. Singularities, inflections, asymptotes, and envelopes cannot be handled by elementary conic formulas alone. “Analytic” here gradually acquires an analysis meaning, so the change of tools must be explicit.

### 12.3 Projective geometry

Homogeneous coordinates, duality, cross-ratio, polarity, and projective transformations explain how special affine cases can be unified. Further connections include Cayley–Klein geometries and non-Euclidean models, but the metric absolute and transformation group must then be defined separately.

### 12.4 Algebraic geometry and commutative algebra

Polynomial ideals, algebraic sets, dimension, singularities, multiplicity, elimination, and birational equivalence extend curve questions into general algebraic geometry. Bézout is an entrance, not an endpoint. Real coefficients and real points additionally require real algebraic geometry; algebraically closed field conclusions alone are insufficient.

### 12.5 Real algebraic geometry and model theory

Real closed fields, semialgebraic sets, quantifier elimination, Tarski–Seidenberg transfer, real algebraic numbers, and o-minimal structures provide formal and topological tools. Model completeness, quantifier elimination, decidability, and o-minimality are different properties and cannot replace one another.

### 12.6 Computational geometry and numerical analysis

Geometric predicates, convex hulls, triangulations, arrangements, Voronoi diagrams, robust Boolean operations, and exact geometric computation turn coordinate methods into algorithms. Numerical analysis supplies errors, conditioning, and stability; computational geometry supplies combinatorial outputs and predicate consistency. Both are required.

### 12.7 Discrete and combinatorial geometry

Unit distances, distinct distances, point–line incidences, coloring, tiling, and point-set realization bring extremal questions into the plane. Polynomial methods, topology, algebraic number theory, and graph theory may all enter. These are active research areas, not appendices to the elementary course.

### 12.8 Optimization, data science, and computer vision

Orthogonal-distance regression, conic fitting, camera geometry, and projective reconstruction all use coordinates and matrices, but noise models, observation error, and optimization objectives change the problem. An exact mathematical curve and a statistically fitted curve must be described separately.

## 13. Survey conclusions and construction boundary

### 13.1 Final interpretation of the C4 level

- Retain L2 and do not rewrite the elementary course.
- Do not promote the branch to L3 because the RCF fragment is decidable.
- Do not deny closure of the elementary textbook canon merely because higher-degree curves or discrete problems are difficult.
- Do not identify complex projective unification with completed real affine classification.
- Do not merge algorithm existence, software execution, numerical agreement, and completed proof into one status.

### 13.2 What this package explicitly does not do

1. It does not write a complete “axioms–theorems–methods–exercises” textbook.
2. It does not introduce another notational standard for conics.
3. It does not prove or refute 2026 preprints; it records their public status and verifiable entry points.
4. It does not claim to exhaust the literature of analytic geometry.
5. It does not modify the charter, the *Registry of Closed Branches*, or any other branch.
6. It does not include unexplained or unauthorized PDF copies of copyrighted monographs.

### 13.3 Literature-driven reading routes

- **Basic canon**: T1–T4 with Sections 3–4 of this survey.
- **Primary works and history**: P1–P9 and H1–H6 with Section 2.
- **Projective and algebraic curves**: P8–P12 and T5–T7 with Section 5.
- **Formal methods and algorithms**: F1–F10 with Sections 6–7 and 9.
- **Numerical robustness**: N1–N5 with Section 8.
- **Open problems**: O1–O9 with Section 10; recheck versions before every citation.
