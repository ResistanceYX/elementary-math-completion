# C3 三角学·Trigonometry｜测绘

> **用途**：封闭分支前辈工作补档；为后续可能使用的知识地图提供边界，不是教程正文。  
> **状态快照**：2026-12-03。  
> **文献定位**：详细版本、学术定位和合法入口见同目录《专著与原始文献》。  
> **证据约定**：数学定理、有限计算流程、历史解释、数值经验和开放猜想分别登记；不可互相升格。

## 0. 总结论与阅读图

C3 至少包含四种不能混写的“三角学”：

1. **几何—测量传统**：弦、半弦、弧、直角三角形、球面和历算；
2. **初等函数理论**：单位圆、周期函数、恒等式、解三角形、反函数；
3. **形式表达类**：有限单位圆代数片段、完整实正弦理论、限制解析函数、初等函数表达式；
4. **计算与分析理论**：精确代数算法、浮点实现、认证数值、Fourier 与谱方法。

本分支最重要的否定结论是：

> “有限三角表达可以代数化”不等于“完整三角理论可判定”，“数值可高精度计算”不等于“逻辑命题可判定”，“模型完备或 o-minimal”也不等于“已有无条件判定算法”。

| 区域 | 已有成熟成果 | 仍需保留的条件 |
|---|---|---|
| 平面三角 | 完备的基础公式体系、解三角形与反函数分支理论 | 定义域、 SSA 两解、周期解集 |
| 球面三角 | 正余弦定理、对偶、盈量、导航与天文算法 | 边与角采用长度还是角度、退化情形、曲率单位 |
| 单位圆代数片段 | RCF 转换与精确判定路线 | 有限固定频率、分母和缺点分案、复杂性 |
| 完整实正弦理论 | \(\pi\) 与整数可定义，完整一阶理论不可判定 | 不应误标为 C2 的直接推论 |
| 初等函数零点与正性 | 不同表达类分别有正面算法或不可判定结果 | 必须逐项写明允许的函数和常数 |
| 限制解析函数与实指数域 | o-minimality、模型完备、量词消去等深结果 | 不自动推出无条件可判定；部分结果以 Schanuel 猜想为前提 |
| 数值算法 | 约化、逼近、CORDIC、区间、正确舍入 | 输入精度、条件数、困难情形、证书与舍入模式 |

## 1. 概念底座：角不是单一数据类型

### 1.1 有向角、几何角、弧度与单位圆点

至少要区分：

- 两条射线形成的无向几何角；
- 带旋转方向的有向角；
- 作为实数的弧度量；
- 模 \(2\pi\) 的角类；
- 单位圆上的点 \((u,v)\)；
- 复数 \(z=u+iv\) 且 \(|z|=1\)。

若把角写成实数 \(x\)，则完整解集常含 \(2k\pi\)；若只保留 \((\cos x,\sin x)\)，则已丢失整数 \(k\)。这一丢失对恒等式有时无关紧要，对方程求解、频率量词和整数可定义性却具有决定性。

### 1.2 六个常用函数与定义域

在单位圆上，\(\cos x=u,\sin x=v\)，并有

\[
\tan x=\frac{\sin x}{\cos x},\quad
\cot x=\frac{\cos x}{\sin x},\quad
\sec x=\frac1{\cos x},\quad
\csc x=\frac1{\sin x}.
\]

后四者不是处处定义。把它们都写成 \((u,v)\) 的有理式时，分母条件必须随公式保存。三角函数的有理性、周期性、奇偶性、连续性与可微性分别属于代数、算术、对称、拓扑和分析层次。

### 1.3 反函数不是“把公式倒过来”

常见主值分支为

\[
\arcsin:[-1,1]\to[-\pi/2,\pi/2],\qquad
\arccos:[-1,1]\to[0,\pi],
\]

\[
\arctan:\mathbb R\to(-\pi/2,\pi/2).
\]

\(\sin x=a\) 的完整实解不是单个 \(\arcsin a\)，而是由主值、对称与周期共同生成。反三角恒等式也要带定义域和分支，例如未经条件限制的 \(\arctan x+\arctan y\) 公式可能相差 \(\pi\)。

### 1.4 三种“证明”不能互相替代

- **形式证明**：在给定语言与公理中推导；
- **精确代数证书**：单位根、最小多项式、实代数数、量词消去证书；
- **数值证书**：区间包含、误差界、正确舍入或软件实现证据。

数值实验可发现恒等式和反例，但有限的浮点样点不能证明全体实数上的恒等式。

## 2. 多地域学术史：从表到理论

### 2.1 年表不是直线进步史

下表登记问题与传统的变化，不主张每一环都存在直接因果传播。

| 时期与地域 | 代表对象 | 数学意义 | 史学注意 |
|---|---|---|---|
| 公元前二千纪至希腊化以前的巴比伦、埃及 | 测量、天文表、直角关系与分割问题 | 提供计算和天文学前史 | Plimpton 322 等解释存在争议，不直接命名为现代三角函数表 |
| 希腊化时期 | Hipparchus 的弦表传统；后续 Ptolemy《天文学大成》 | 角—弦关系、弦表、偏心圆与球面天文学 | Hipparchus 原作多佚，须区分后世记载与重构 |
| 印度古典与中世天文学 | Aryabhata 的半弦／正弦表；后续差分与逼近 | 从全弦转向半弦，形成独立计算传统 | 梵文术语、章节纪年、注释传统与现代英译须分开 |
| 印度 Kerala 传统 | Madhava 及后继者的正弦、余弦、反正切级数 | 与无穷级数、误差分析和微积分前史接轨 | 不将手稿年代与现代发表年代混写，不以“欧洲已知名称”替代原传统 |
| 阿拉伯与伊斯兰世界 | al-Battani、Abu al-Wafa、Nasir al-Din al-Tusi 等 | 函数表、球面公式、独立三角论著与天文计算 | al-Tusi 的平面与球面系统工作是主线，不是过渡注脚 |
| 中国古代至中世 | 勾股、重差、弧矢、割圆、历算与测量 | 提供直角测量、圆弧逼近与算法传统 | 有相同问题不等于已有现代六函数体系 |
| 明末中西历算交流 | 《大测》《割圆八线表》《测量全义》及《崇祯历书》相关编译 | 平面、球面三角与函数表进入中国历算语境 | 具体书名、署名、日期和“首次”须核版刻与专门史研究 |
| 欧洲文艺复兴 | Regiomontanus 约 1460 年代成书，1533 年刊印 | 较系统的三角形论著，平面与球面并重 | 成书与首次出版相差约七十年 |
| 16—18 世纪欧洲 | Viète、de Moivre、Euler | 代数恒等式、复数与根、函数化、级数和复指数 | 不把 Euler 公式倒填为早期弦表的内容 |
| 19 世纪以来 | Fourier、球面调和、谱理论、调和分析 | 三角函数成为正交基、特征函数和表示工具 | 收敛定理须写函数空间与收敛模式 |

### 2.2 Ptolemy 传统的真正核心

Ptolemy 的弦表以圆中弧与弦的关系为基础，配合 Ptolemy 定理、半弦与补弧关系，可递归构造表并用于天文模型。这里的重点不是现代公式 \(\operatorname{crd}\alpha=2R\sin(\alpha/2)\) 的机械翻译，而是：

- 表是算法与插值体系的一部分；
- 弦长依赖半径与单位约定；
- 球面天文学不是平面弦表的附属；
- Toomer 的现代英译、希腊文本研究和现代重构是不同证据层。

### 2.3 印度半弦与 Kerala 级数

半弦使对象更接近现代正弦，但历史意义不止“换了系数”。表值、差分、插值、天文使用和注释传统共同塑造其算法。Madhava 传统中的级数则把问题转为无穷逼近与余项控制，应放在分析史而非“特殊角公式”小节。

### 2.4 al-Tusi 与球面三角的独立地位

Nasir al-Din al-Tusi 的论著系统处理平面与球面三角形，特别体现球面三角的独立组织方式。现代研究应同时核对阿拉伯文本、1891 年 Alexandre Carathéodory 法译与文本、后续研究和 2026 年预印本状态。预印本拟收入论文集不等于已经正式出版。

### 2.5 中国史的两条防错线

第一，勾股、重差和弧矢不能被追认为现代三角函数体系的同义词；第二，中西交流不能只写“徐光启译《几何原本》”。《几何原本》前六卷与系统三角学不是同一书种，明末历算中的专门三角著作、函数表与球面天文学需要逐项登记。

### 2.6 近代化不是概念史终点

Regiomontanus、Viète、de Moivre 和 Euler 的工作改变了表达方式，但表计算并未立即消失。导航、天文、测地、工程和对数表长期依赖三角表；直到电子计算时代，问题才更多转为多项式逼近、硬件迭代和正确舍入。理论史与计算工具史应并行，而不是相互替代。

## 3. 平面三角核心成果地图

### 3.1 加法公式是代数化的枢纽

\[
\sin(x+y)=\sin x\cos y+\cos x\sin y,
\]
\[
\cos(x+y)=\cos x\cos y-\sin x\sin y.
\]

复指数形式为 \(e^{i(x+y)}=e^{ix}e^{iy}\)。若 \(u=\cos x,v=\sin x\)，固定整数 \(n\) 的 \(\cos nx,\sin nx\) 可表示为 \(u,v\) 的多项式；Chebyshev 多项式满足

\[
T_n(\cos x)=\cos nx.
\]

但“固定 \(n\)”与“对任意自然数 \(n\) 作一阶量词化”不同：前者逐个生成有限多项式，后者引入参数化问题族。

### 3.2 恒等式体系的分层

| 层次 | 代表 | 证明接口 |
|---|---|---|
| 对称与周期 | 奇偶、\(2\pi\) 周期、平移与反射 | 单位圆、函数定义 |
| 加法结构 | 和差、倍角、半角、和积互化 | 旋转、复指数、矩阵 |
| 代数化 | \(\sin^2x+\cos^2x=1\)、Chebyshev 关系 | 多项式、单位圆簇 |
| 三角形 | 正弦、余弦、面积、外接圆与内切圆关系 | 欧氏几何、坐标、向量 |
| 分析 | 导数、级数、正交性、微分方程 | 极限、幂级数、内积空间 |

把全部层次都归为“恒等式背诵”会丢失它们各自的证明条件。

### 3.3 解三角形与适定性

对平面三角形边 \(a,b,c\) 与对角 \(A,B,C\)：

\[
\frac a{\sin A}=\frac b{\sin B}=\frac c{\sin C}=2R,
\]
\[
a^2=b^2+c^2-2bc\cos A.
\]

需分别处理：

- **SSS**：三角形不等式与退化；
- **SAS**：唯一确定，余弦定理直接计算；
- **ASA／AAS**：内角和与正弦定理；
- **SSA**：可能无解、一解或两解，不能机械取 \(\arcsin\) 主值；
- **AAA**：只确定相似类，不确定尺度。

数值上，接近退化的三角形对输入扰动敏感；几何唯一性与浮点稳定性是两个问题。

### 3.4 面积与坐标接口

\[
K=\frac12ab\sin C
\]

连接行列式、叉积、定向面积和测量。坐标形式把三角函数与内积

\[
\langle X,Y\rangle=\|X\|\|Y\|\cos\theta
\]

连接起来。这里的角可由内积定义，从而部分公式能在不预设超越函数表的情况下建立；但不能据此宣称整个角度实数理论已经进入 RCF。

### 3.5 周期方程与解集输出

求解 \(\sin x=a\)、\(\cos x=a\)、\(\tan x=a\) 时，应分别输出主分支、对称分支和周期参数。若只求单位圆交点，输出有限点集；若求实角，输出含 \(k\in\mathbb Z\) 的解族。把两者混同正是旧 L3 表述的一个隐蔽漏洞。

## 4. 球面三角核心成果地图

### 4.1 对象与单位

单位球面上的球面三角形由大圆弧构成。边 \(a,b,c\) 可用球心角弧度表示，角 \(A,B,C\) 为相应大圆的夹角。若球半径为 \(R\)，弧长与球心角相差因子 \(R\)，公式前必须固定约定。

### 4.2 正弦与余弦定理

边的余弦定理：

\[
\cos a=\cos b\cos c+\sin b\sin c\cos A.
\]

角的余弦定理：

\[
\cos A=-\cos B\cos C+\sin B\sin C\cos a.
\]

正弦定理：

\[
\frac{\sin A}{\sin a}=\frac{\sin B}{\sin b}=\frac{\sin C}{\sin c}.
\]

第一式由三维内积和行列式可得；第二式体现球面三角的对偶结构，不能简单从平面余弦定理改写得到。

### 4.3 极三角形与对偶

以大圆边的极为顶点构造极三角形，边与角按补角关系互换。对偶解释了两类余弦定理之间的关系，也是球面几何、凸多面体和三维旋转群的共同接口。构造时要明确取哪一个极以及定向。

### 4.4 球面盈量与面积

单位球面三角形面积等于球面盈量

\[
E=A+B+C-\pi.
\]

半径 \(R\) 球面的面积为 \(R^2E\)。因此球面三角形内角和不是固定 \(\pi\)，而与其面积相关。这一事实直接反驳“非欧几何只是把某些三角函数换名”的简化理解。

### 4.5 小三角形极限与常曲率接口

当 \(a,b,c\to0\) 时，球面余弦定理的展开趋于平面余弦定理，盈量趋于零。更一般地，常曲率公式依曲率符号采用三角或双曲函数；极限阶数、尺度和曲率单位必须一起记录。这个接口通向非欧几何、测地学和广义相对论中的局部—整体差别。

### 4.6 数值与导航问题

接近零或 \(\pi\) 的边、近退化三角形、经度跨越日期变更线、半角公式与半正矢（haversine）公式，都影响浮点稳定性。传统半正矢计算与向量 `atan2` 公式各有条件，不能仅按公式长短判定稳定性。

## 5. 有限单位圆代数片段：精确范围

### 5.1 一个可审阅的形式定义

本档案所称片段 \( \mathfrak U_{\mathrm{fin}} \) 满足：

1. 输入含有限多个角度符号 \(x_1,\ldots,x_m\)，它们只经 \(\sin,\cos\) 出现；
2. 每个角度组合是固定整数系数的线性组合，倍数为给定输入的一部分但不接受自然数量词；
3. 引入 \(u_i,v_i\) 及 \(u_i^2+v_i^2=1\)，用加法公式消去组合角；
4. 允许定义域明确的正切等有理式，保留所有分母非零条件；
5. 允许多项式等式、不等式、布尔组合和有限一阶实量词；
6. 输出是 RCF 公式、真假或实代数证书，不承诺直接输出完整模 \(2\pi\) 解集。

### 5.2 两条代数化路线

**路线 A：单位圆多项式化。** 保留 \((u_i,v_i)\)，用

\[
\cos(x+y)=u_xu_y-v_xv_y,\qquad
\sin(x+y)=u_xv_y+v_xu_y
\]

递推。优点是覆盖整个单位圆；缺点是变量数增加。

**路线 B：半角有理参数化。** 令 \(t=\tan(x/2)\)，则

\[
(u,v)=\left(\frac{1-t^2}{1+t^2},\frac{2t}{1+t^2}\right).
\]

优点是单变量参数化；缺点是遗漏 \((-1,0)\)，且必须管理分母和正切定义域。

### 5.3 不能无条件去分母

从 \(P(t)/Q(t)=0\) 转为 \(P(t)=0\) 时必须保留 \(Q(t)\ne0\)；从不等式或存在量词中消去分母，还需根据符号和定义域作等价变换。参数化之外的特殊点应作为独立有限分案 检查。

### 5.4 能处理与不能处理的例子

| 输入 | 片段内？ | 原因或处理 |
|---|---:|---|
| 证明 \(\sin2x=2\sin x\cos x\) | 是 | 固定倍角多项式恒等式 |
| 判定有限个固定三角有理不等式 | 是 | 单位圆／半角代换加 RCF |
| 求单位圆与有限多条直线的交点 | 是 | 输出圆点，不自动输出所有角 |
| \(\sin x=x\) | 否 | \(x\) 自身仍出现，未被 \((u,v)\) 消去 |
| 对所有 \(n\in\mathbb N\) 判定 \(\sin nx\) 的某命题 | 一般否 | 频率成为量词化自然数参数 |
| 判定任意 Fourier 级数收敛 | 否 | 无穷级数与函数空间不在片段内 |
| 求 \(\arcsin a\) 的全部实角分支 | 不自动 | 需另加周期与反函数分支语义 |

### 5.5 \(\pi\) 与有理倍数 \(\pi\)

固定 \(k/n\) 时，\((\cos(2\pi k/n),\sin(2\pi k/n))\) 可用单位根或最小多项式表示。这是一批可逐个编码的代数点，不意味着 \(\pi\) 成为 RCF 的代数常数，也不意味着完整角度商结构被代数化。

## 6. 完整实正弦理论与初等函数判定边界

### 6.1 完整理论的不可判定性

结构 \((\mathbb R,+,\cdot,<,0,1,\sin)\) 中，\(\pi\) 可由最小正零点定义，随后

\[
n\in\mathbb Z\iff\sin(\pi n)=0.
\]

整数可定义使足够强的算术进入结构，完整一阶理论不可判定。证明的关键不是“正弦很复杂”，而是**全局周期函数把离散整数集编码进了实数语言**。

### 6.2 与单位圆片段为何不冲突

在片段中，角度符号只是生成单位圆点的标签，整数倍率固定，且没有定义“所有实数 \(x\) 的正弦零点”并提取最小正零点的同等语义能力。不可判定性依赖完整语言和全局函数；可判定性依赖有限表达和受限输入。把两个结论并置，恰好能说明语言边界不是技术细节。

### 6.3 Richardson、Caviness、Wang 必须按表达类引用

这些结果常被通俗材料压缩成“含正弦的问题都不可判定”，这是错误的。正确读法是：

- Richardson 讨论特定初等函数表达类的零点等问题，给出不可判定结果；
- Caviness 研究初等函数表达的规范形式与化简，并以 Richardson 的结果讨论相关不可判定性，不应与正弦零点定理或初等积分问题混为一谈；
- Wang 针对其明确规定的初等函数类给出零点等问题的不可判定结论；
- 各论文允许的常数、函数生成规则、定义域和“零值／未定义”处理不同。

因此，本档案不制造“Richardson–Wang 定理：所有三角题不可判定”这样的伪统一命题。

### 6.4 Laczkovich 的双向提醒

Laczkovich 的相关论文既含不可判定结果，也含正面算法结果：对论文明确给出的、由整数与 \(\sin x^n,\cos x^n\) 生成的特定环 \(S_2\)，可判定相应函数是否存在正值。引用时必须说明表达环和“存在正值”问题，不得扩张为所有初等函数正性均可判定。

### 6.5 不可判定不取消局部算法

不可判定性不排除：固定有限实例的算法、可判定子片段、半判定、带预言机的程序、数值认证或在额外猜想下的结果。它排除的是对该完整理论一切输入都终止且正确的统一算法。

## 7. 限制解析函数、o-minimality 与实指数域

### 7.1 为什么全局正弦不能进入 \(R_{\mathrm{an}}\)

\(R_{\mathrm{an}}\) 使用限制在有界闭盒上的解析函数。全局正弦的零点集是无限离散集，若在实轴上无限制使用，会破坏 o-minimal 结构所要求的有限性。限制在固定有界区间上的正弦与全局正弦不是同一个函数符号。

### 7.2 三个概念必须分开

- **o-minimality**：一维可定义集具有有限并结构；
- **模型完备性**：嵌入在公式保持方面满足特定条件；
- **量词消去**：公式可在指定语言中换成无量词等价式；
- **可判定性**：存在对理论全部语句终止且正确的算法。

前三者可提供强大的几何与可定义性控制，但没有自动给出第四项。补充常数、有效运算、函数符号和公理可判定性后，才可能进一步讨论算法。

### 7.3 Denef–van den Dries 与 van den Dries–Macintyre–Marker

Denef–van den Dries 关于 \(p\)-adic 和亚解析结构的工作、van den Dries–Macintyre–Marker 关于限制解析函数与指数／对数扩张的工作，是此接口的重要成果。引用时应写清结构、语言和结论类型，不把“量词消去”直接译成“实用判定软件”。

### 7.4 Wilkie 与 Macintyre–Wilkie

Wilkie 1996 证明实指数域模型完备并推出 o-minimality；这不是无条件可判定定理。Macintyre–Wilkie 1996 证明：若 Schanuel 猜想成立，则实指数域的一阶理论可判定。该条件必须随结论一起出现。

### 7.5 2026 年公理化工作的状态

Berarducci–Gallinaro 的 arXiv:2603.08365v3（2026-09-25）仍以 Schanuel 猜想为前提，给出实指数域完整理论的公理化结果并推出 Macintyre–Wilkie 的条件可判定性；对限制在 \((-1,1)\) 的类似指数公理另有无条件模型完备性结果。不能写成“实指数域无条件可判定已解决”，也不能把预印本写成已经期刊发表。

### 7.6 对 C3 的意义

这些结果不是旧 L3 的补强口号，而是新的语言边界：限制函数、全局函数、指数与正弦的组合、量词形式和常数可计算性都会改变答案。后续工作若要提出“带三角函数的判定器”，必须先提交表达类规范，再谈算法。

## 8. 精确算法、有理角与代数数

### 8.1 精确算法栈

| 任务 | 路线 | 输出或证书 | 主要风险 |
|---|---|---|---|
| 固定三角恒等式 | 单位圆多项式化／复指数 | 多项式恒等或 Gröbner 等证书 | 定义域和遗漏点 |
| 一阶单位圆公式 | RCF 量词消去 | 无量词公式或真假 | 双指数最坏复杂性 |
| 固定有理角特殊值 | 分圆多项式、单位根 | 最小多项式、实代数数隔离区间 | 共轭根选择和分支 |
| 三角方程实角解 | 先求圆点，再处理周期与分支 | 代数点加含整数参数解族 | 把点集误当角集 |
| 正切等有理函数 | 半角参数化 | 有理式与有限分案 | 分母、\((-1,0)\) |

### 8.2 Niven 定理的准确核心

若 \(x/\pi\) 与 \(\sin x\) 均为有理数，则

\[
\sin x\in\{0,\pm\tfrac12,\pm1\}.
\]

余弦有相应分类，正切在定义域内的有理值为 \(0,\pm1\)。这里“有理角”指弧度与 \(\pi\) 的比为有理数，等价于角度制下为有理度数；不指 \(x\) 本身作为实数是有理数。特殊角表是定理的推论之一，不是定理的完整证明。

### 8.3 Lehmer 次数公式

对互素整数 \(k,n\) 且 \(n>2\)，\(2\cos(2\pi k/n)\) 的代数次数为

\[
\frac{\varphi(n)}2.
\]

这把有理值分类连接到分圆域次数。需要注意：对象是 \(2\cos\) 而非 \(\cos\) 本身；省略系数 2 会改变代数整数性和最小多项式表述。

### 8.4 最小多项式与根选择

Watkins–Zeitlin 研究 \(\cos(2\pi/n)\) 的最小多项式。实际计算中，最小多项式只确定一个代数数共轭类，还必须用隔离区间、符号或嵌入信息选定具体根。仅有“最小多项式相同”不足以确定数值分支。

### 8.5 复指数与 de Moivre

\[
(\cos x+i\sin x)^n=\cos nx+i\sin nx
\]

在固定整数 \(n\) 下提供纯代数递推；Euler 公式进一步把三角函数与复指数连接。复数表示不会自动消除实角的周期商，也不会使全局正弦理论可判定。

## 9. 数值算法与认证计算

### 9.1 计算流水线

典型实现可拆为：

1. 读取浮点输入并识别特殊值；
2. 将 \(x\) 约化为 \(x=k(\pi/2)+r\) 或类似形式；
3. 在小区间用 Taylor、minimax 或其他多项式逼近；
4. 根据象限和奇偶性重建结果；
5. 做舍入、误差界或区间包含；
6. 对接近舍入边界的情形提高精度并重算。

每一步的错误来源不同，不能用一个总“机器精度”口号覆盖。

### 9.2 自变量约化与 Payne–Hanek

输入很大时，朴素地用近似 \(\pi\) 计算余数会丢失有效位。Payne–Hanek 方法通过保留足够的常数位和整数运算完成大幅角度约化。这里的核心不是“更多小数位”这一句，而是根据输入指数和所需余数精度决定保留多少位。

### 9.3 Taylor、minimax 与条件数

Taylor 展开适合局部分析，minimax 逼近优化给定区间上的最大误差。实际误差还包括系数舍入、Horner 求值、重建和最终舍入。函数在输入附近的变化率与条件数决定误差放大；在极值点附近绝对误差和相对误差的表现不同。

### 9.4 CORDIC

Volder 的 CORDIC 通过一串预计算角度和移位—加法迭代计算旋转、三角及相关函数，适合特定硬件和定点环境。它并非“无需乘法的万能精确算法”：迭代数、缩放因子、角度表、收敛范围和舍入仍需分析。

### 9.5 区间算法与认证数值

区间算术把舍入方向纳入包含关系，可用于验证根、排除区间和构造误差界。宽度膨胀、依赖问题和分支选择需要专门处理。区间包含比“两位软件输出相同”更强，但只有当区间运算和定理假设均正确时才构成证书。

### 9.6 正确舍入与 Table Maker’s Dilemma

要正确舍入 \(f(x)\)，必须排除真实值与舍入边界极近却落在错误一侧的可能。Ziv 策略逐步提高精度；Table Maker’s Dilemma 是确定保证特定函数、精度和输入范围正确舍入所需精度的困难。Lefèvre–Muller–Tisserand 等工作研究最难舍入情形。对二元函数和不同舍入模式，结论与搜索方法不可直接照搬。

### 9.7 MPFR 等实现的位置

MPFR 是正确舍入任意精度浮点计算的重要实现证据，但“某库提供正确舍入”仍需按版本、函数、舍入模式和文档范围核对。软件名不能替代误差定理，软件更新也不能追溯性地改变旧论文的发表状态。

### 9.8 四层验收表

| 宣称 | 最低证据 |
|---|---|
| 近似很准 | 明确输入域、误差指标、测试与误差界 |
| 区间包含真值 | 外舍入与完整区间证书 |
| 正确舍入 | 覆盖输入域与舍入模式的证明／验证 |
| 形式恒等式成立 | 精确代数或逻辑证明，不用浮点抽样替代 |

## 10. 复杂性与开放问题状态卡

### 10.1 RCF 的可判定与高代价

Tarski 的判定性、Collins 的柱形代数分解、Basu–Pollack–Roy 的算法体系提供不同层面的精确算法。Davenport–Heintz 1988 给出实量词消去的双指数空间下界，其构造也因此需要双指数时间，涉及特定公式和量词结构。它可以否决“普遍高效”的想象，但不能被误读为所有简单实例都需双指数资源。

### 10.2 状态卡 A：完整实正弦理论

- **问题**：完整一阶理论是否有统一判定算法？
- **状态**：不可判定。
- **理由**：可定义 \(\pi\) 和整数。
- **不得误写**：所有有限三角计算都不可解。

### 10.3 状态卡 B：实指数域

- **问题**：完整一阶理论是否无条件可判定？
- **状态**：Macintyre–Wilkie 给出以 Schanuel 猜想为前提的可判定性；无条件结论不能据此宣称。
- **2026 进展**：公理化预印本仍保留该前提。
- **不得误写**：模型完备＝可判定。

### 10.4 状态卡 C：初等函数零点与正性

- **问题**：是否存在统一算法？
- **状态**：依表达类而定，已有不可判定结果，也有特定环上的正面算法。
- **必要输入规范**：允许的常数、运算、函数、定义域和输出语义。
- **不得误写**：含正弦即一律不可判定。

### 10.5 状态卡 D：正确舍入

- **问题**：给定函数、格式、区间和舍入模式，如何确定最坏输入与足够中间精度？
- **状态**：有大量算法、实现和表搜索成果，但不是对所有初等函数和格式的一次性通用终结。
- **开放工作**：更高效的最难情形搜索、证明自动化、组合函数和新格式。
- **不得误写**：测试所有浮点数已实际完成，除非范围和证据确实如此。

### 10.6 状态卡 E：历史优先权

- **问题**：谁“最早”发明现代三角学？
- **状态**：问题本身通常定义不良；弦、半弦、球面定理、函数概念、符号体系与著作出版各有时间线。
- **方法**：分对象、分证据、分传播路线。
- **不得误写**：把有争议释读或现代等价公式当作无争议优先权证明。

## 11. 与高等数学的接轨区

### 11.1 Fourier 分析

\[
f(x)\sim\frac{a_0}{2}+\sum_{n\ge1}(a_n\cos nx+b_n\sin nx)
\]

背后的核心是内积、正交性、完备性、投影和收敛。点态、一致、\(L^2\)、几乎处处与分布收敛是不同命题。Fourier 系数公式并不自动证明级数在原点收敛到 \(f(x)\)。

### 11.2 复分析

Euler 公式连接 \(e^{ix}\) 与 \(\cos x+i\sin x\)；解析延拓后，三角函数成为整函数，具有零点、增长阶、无穷乘积和留数计算等性质。实变量的周期恒等式与复解析函数恒等式可互相启发，但定义域和解析性需分别说明。

### 11.3 谱理论与微分方程

在适当边界条件下，\(-d^2/dx^2\) 的特征函数可为正弦、余弦。Sturm–Liouville 理论、Laplace 算子、热方程和波动方程把三角函数置于算子谱中。边界条件改变谱与特征函数，不能只凭微分方程猜出基底。

### 11.4 球面调和与表示论

球面上的 Fourier 思想升级为球面调和与 Laplace–Beltrami 算子；旋转群的表示解释其组织方式。这里的“推广”不是把 \(x\) 换成两个角，而是引入群作用、不变算子和不可约表示。

### 11.5 代数数论

单位根、分圆域、Gauss 和与特殊三角值共享结构。Niven、Lehmer 和最小多项式只是入口；高等理论还需伽罗瓦群、迹、范数、整环和域嵌入。

### 11.6 几何与物理

旋转矩阵、四元数、刚体运动、交流信号、振动、波与导航大量使用三角函数。物理量纲、坐标约定和测量噪声不属于恒等式本身；数学模型中的角和传感器输出也不能不经标定就等同。

### 11.7 模型论与有效数学

限制解析函数、实指数域和全局正弦说明：同一个直观函数在不同结构中可以产生完全不同的可定义集和判定性质。这是 C3 与模型论接轨的核心，而不是把“塔斯基算法”作为所有后续问题的通用终点。

## 12. 前辈工作验收清单与后续接口

### 12.1 已完成的知识地图

- 多地域前史、弦表、半弦、球面传统与近代函数化；
- 平面和球面核心公式、定义域、解集和退化条件；
- 有限单位圆代数片段的两种转换路线；
- 完整实正弦不可判定性与初等函数表达类边界；
- 限制解析函数、实指数域与条件可判定性的区分；
- 有理角、分圆域和最小多项式接口；
- 精确、数值、区间和正确舍入四层计算；
- 复杂性与开放状态卡；
- Fourier、复分析、谱、表示、数论和模型论接口。

### 12.2 若未来制作教程，必须保留的接口

1. 在首次使用“万能代换”时列出缺失点和分母条件；
2. 在“解方程”中区分单位圆点与完整周期角解；
3. 在“可判定”前写表达类，不使用“一切三角问题”；
4. 在球面公式前固定曲率、边长与角度单位；
5. 在数值章节中把近似、认证和正确舍入分开；
6. 在历史章节中将原作、译注、现代史著和预印本分层；
7. 不把本档案当作已经写好的教程或习题库。

### 12.3 本分支对总登记册的唯一建议

将旧有无条件“一切／every”句替换为《简要说明》第 5 节给出的条件化文本。该建议目前只存在于 C3 档案内，等待项目维护者另行审核。

---

# C3 Trigonometry｜Survey

> **Purpose**: a predecessor-work supplement for a closed branch, supplying boundaries for a possible future knowledge map; it is not course text.  
> **Status snapshot**: 3 December 2026.  
> **Bibliography**: editions, scholarly positioning, and lawful access points are registered in Monographs and Primary Sources in this directory.  
> **Evidence convention**: mathematical theorems, finite computational procedures, historical interpretations, numerical experience, and open conjectures are recorded separately and may not be promoted into one another.

## 0. Executive conclusions and reading map

C3 contains at least four kinds of “trigonometry” that must not be conflated:

1. **geometric and mensurational traditions**: chords, half-chords, arcs, right triangles, spheres, and calendrical computation;
2. **elementary-function theory**: the unit circle, periodic functions, identities, triangle solution, and inverse functions;
3. **formal expression classes**: a finite algebraic unit-circle fragment, the full real theory with sine, restricted analytic functions, and elementary-function expressions;
4. **computation and analysis**: exact algebraic algorithms, floating-point implementation, certified numerics, Fourier methods, and spectral methods.

The most important negative conclusion is:

> “Finite trigonometric expressions can be algebraised” does not imply “full trigonometric theory is decidable”; “numerically computable to high accuracy” does not imply “logically decidable”; and “model complete or o-minimal” does not imply “an unconditional decision algorithm is available.”

| Area | Mature results | Conditions that must remain visible |
|---|---|---|
| Plane trigonometry | A complete elementary formula system, triangle solution, and inverse branches | Domains, the two-solution SSA case, periodic solution sets |
| Spherical trigonometry | Sine and cosine rules, duality, excess, navigation and astronomical algorithms | Whether sides and angles are lengths or angles, degeneracy, curvature units |
| Algebraic unit-circle fragment | Conversion to RCF and an exact decision route | Finitely fixed frequencies, denominator and omitted-point cases, complexity |
| Full real theory with sine | Definability of \(\pi\) and the integers; undecidability of the full first-order theory | Must not be labelled a direct corollary of C2 |
| Zeros and positivity of elementary functions | Positive algorithms or undecidability for different expression classes | Admissible functions and constants must be specified item by item |
| Restricted analytic functions and the real exponential field | Deep results on o-minimality, model completeness, and quantifier elimination | No automatic unconditional decidability; some results assume Schanuel’s conjecture |
| Numerical algorithms | Reduction, approximation, CORDIC, intervals, correct rounding | Input precision, conditioning, hard cases, certificates, rounding modes |

## 1. Conceptual foundation: an angle is not a single data type

### 1.1 Directed angles, geometric angles, radians, and unit-circle points

Distinguish at least:

- an undirected geometric angle between two rays;
- a directed angle with an orientation of rotation;
- a radian measure as a real number;
- a class of angles modulo \(2\pi\);
- a point \((u,v)\) on the unit circle;
- a complex number \(z=u+iv\) with \(|z|=1\).

If an angle is represented by a real \(x\), a complete solution set often contains \(2k\pi\). Retaining only \((\cos x,\sin x)\) discards the integer \(k\). That loss may be harmless for an identity, but it is decisive for equation solving, quantified frequencies, and definability of the integers.

### 1.2 Six standard functions and their domains

On the unit circle, \(\cos x=u\) and \(\sin x=v\), while

\[
\tan x=\frac{\sin x}{\cos x},\quad
\cot x=\frac{\cos x}{\sin x},\quad
\sec x=\frac1{\cos x},\quad
\csc x=\frac1{\sin x}.
\]

The last four are not everywhere defined. When written as rational expressions in \((u,v)\), their denominator conditions must travel with the formulas. Rationality, periodicity, parity, continuity, and differentiability belong respectively to algebraic, arithmetic, symmetry, topological, and analytic levels.

### 1.3 An inverse function is not merely a reversed formula

The usual principal branches are

\[
\arcsin:[-1,1]\to[-\pi/2,\pi/2],\qquad
\arccos:[-1,1]\to[0,\pi],
\]

\[
\arctan:\mathbb R\to(-\pi/2,\pi/2).
\]

The full real solution of \(\sin x=a\) is not the single value \(\arcsin a\); it is generated by principal values, symmetry, and periodicity. Inverse-trigonometric identities also require domains and branches. For example, an unrestricted formula for \(\arctan x+\arctan y\) may differ by \(\pi\).

### 1.4 Three kinds of “proof” are not interchangeable

- **formal proof**: derivation in a specified language and axiom system;
- **exact algebraic certificate**: roots of unity, minimal polynomials, real algebraic numbers, or quantifier-elimination certificates;
- **numerical certificate**: interval enclosure, error bounds, correct rounding, or evidence about a software implementation.

Numerical experiments can discover identities and counterexamples, but finitely many floating-point samples cannot prove an identity on all real numbers.

## 2. Pluriregional history: from tables to theories

### 2.1 A chronology is not a linear progress narrative

The table records changes in problems and traditions without asserting direct causal transmission between every pair of entries.

| Period and region | Representative objects | Mathematical significance | Historiographical caution |
|---|---|---|---|
| Babylon and Egypt before and outside the Hellenistic chord tradition | Mensuration, astronomical tables, right-angle relations, division problems | Computational and astronomical prehistory | Interpretations of Plimpton 322 and similar objects are disputed; do not call them modern trigonometric tables outright |
| Hellenistic world | The Hipparchan chord-table tradition and Ptolemy’s *Almagest* | Angle–chord relations, tables, eccentric models, spherical astronomy | Much of Hipparchus is lost; later testimony and reconstruction must be distinguished |
| Classical and medieval Indian astronomy | Aryabhata’s half-chord or sine table; later differences and approximation | A shift from whole chords to half-chords and an independent computational tradition | Sanskrit terminology, verse chronology, commentaries, and modern translations are distinct layers |
| Kerala traditions in India | Series attributed to Madhava and successors for sine, cosine, and arctangent | Interfaces with infinite series, error analysis, and the prehistory of calculus | Manuscript and modern publication dates must remain distinct; do not replace the tradition with later European names |
| Arabic and Islamic worlds | al-Battani, Abu al-Wafa, Nasir al-Din al-Tusi, and others | Function tables, spherical formulas, independent treatises, astronomical computation | al-Tusi’s systematic plane and spherical work belongs to the main narrative, not to a transitional footnote |
| Ancient to medieval China | Right triangles, double difference, arcs and sagittae, circle division, calendrical and surveying methods | Traditions of right-triangle measurement, arc approximation, and algorithms | Shared problems do not establish the modern six-function system |
| Late Ming Chinese–European calendrical exchange | *Da Ce*, *Ge Yuan Ba Xian Biao*, *Ce Liang Quan Yi*, and related *Chongzhen Lishu* compilation | Plane and spherical trigonometry and tables entered Chinese calendrical contexts | Titles, attribution, dates, and claims of “first transmission” require edition-specific and specialist review |
| Renaissance Europe | Regiomontanus, composed around the 1460s and printed in 1533 | A comparatively systematic treatise on plane and spherical triangles | Composition and first publication are separated by roughly seventy years |
| Sixteenth to eighteenth centuries in Europe | Viète, de Moivre, Euler | Algebraic identities, complex numbers and roots, functions, series, complex exponentials | Euler’s formula must not be retrojected into early chord tables |
| Nineteenth century onwards | Fourier, spherical harmonics, spectral theory, harmonic analysis | Trigonometric functions become orthogonal bases, eigenfunctions, and representation tools | Convergence theorems require function spaces and modes of convergence |

### 2.2 The real core of the Ptolemaic tradition

Ptolemy’s chord table rests on relations between arcs and chords, Ptolemy’s theorem, half-chord and supplementary-arc relations, and recursive table construction for astronomical models. Its importance is not the mechanical modern translation \(\operatorname{crd}\alpha=2R\sin(\alpha/2)\), but the following:

- a table is part of an algorithmic and interpolative system;
- chord lengths depend on radius and units;
- spherical astronomy is not an appendix to plane chord tables;
- Toomer’s modern English translation, Greek textual scholarship, and modern reconstructions are distinct evidence layers.

### 2.3 Indian half-chords and Kerala series

The half-chord brings the object closer to modern sine, but the historical significance is not merely a coefficient change. Tabular values, differences, interpolation, astronomical use, and commentaries jointly shaped the algorithms. Series in the Madhava tradition transform the problem into infinite approximation and remainder control; they belong to the history of analysis, not to a subsection on special-angle formulas.

### 2.4 al-Tusi and the independent status of spherical trigonometry

Nasir al-Din al-Tusi’s treatise systematically treats plane and spherical triangles and exemplifies an independent organisation of spherical trigonometry. Modern work should distinguish the Arabic text, Alexandre Carathéodory’s 1891 French translation and text, later scholarship, and the status of the 2026 preprint. A preprint intended for an edited volume is not thereby already formally published in that volume.

### 2.5 Two safeguards for Chinese history

First, right-triangle, double-difference, and arc–sagitta methods cannot be retrospectively identified with the modern system of trigonometric functions. Second, Chinese–European exchange cannot be summarised as “Xu Guangqi translated Euclid.” The first six books of the *Elements* and systematic trigonometry are not the same kind of work; specialised late Ming calendrical treatises, tables, and spherical astronomy require separate registration.

### 2.6 Early modernisation is not the end of conceptual history

Regiomontanus, Viète, de Moivre, and Euler changed modes of expression, but tabular computation did not immediately disappear. Navigation, astronomy, geodesy, engineering, and logarithmic tables relied on trigonometric tables for centuries. Only with electronic computation did the emphasis shift more strongly towards polynomial approximation, hardware iteration, and correct rounding. Conceptual history and the history of computational tools must run in parallel.

## 3. Map of core plane-trigonometric results

### 3.1 Addition formulas are the hub of algebraisation

\[
\sin(x+y)=\sin x\cos y+\cos x\sin y,
\]
\[
\cos(x+y)=\cos x\cos y-\sin x\sin y.
\]

In complex-exponential form, \(e^{i(x+y)}=e^{ix}e^{iy}\). If \(u=\cos x\) and \(v=\sin x\), then for each fixed integer \(n\), \(\cos nx\) and \(\sin nx\) are polynomial expressions in \(u,v\); Chebyshev polynomials satisfy

\[
T_n(\cos x)=\cos nx.
\]

“Fixed \(n\)” is different from “quantify over every natural number \(n\) in first order.” The former generates a finite polynomial for each instance; the latter introduces a parametrised problem family.

### 3.2 Strata of the identity system

| Stratum | Examples | Proof interface |
|---|---|---|
| Symmetry and period | Parity, \(2\pi\)-periodicity, shifts and reflections | Unit circle and definitions |
| Additive structure | Sum, difference, multiple and half angles, sum–product conversions | Rotations, complex exponentials, matrices |
| Algebraisation | \(\sin^2x+\cos^2x=1\), Chebyshev relations | Polynomials and the unit-circle variety |
| Triangles | Sine and cosine rules, area, circumcircle and incircle relations | Euclidean geometry, coordinates, vectors |
| Analysis | Derivatives, series, orthogonality, differential equations | Limits, power series, inner-product spaces |

Calling every stratum “identity memorisation” discards its distinctive hypotheses and proof methods.

### 3.3 Triangle solution and well-posedness

For plane-triangle sides \(a,b,c\) opposite angles \(A,B,C\),

\[
\frac a{\sin A}=\frac b{\sin B}=\frac c{\sin C}=2R,
\]
\[
a^2=b^2+c^2-2bc\cos A.
\]

Treat separately:

- **SSS**: triangle inequalities and degeneracy;
- **SAS**: unique determination and direct use of the cosine rule;
- **ASA/AAS**: angle sum and the sine rule;
- **SSA**: possibly zero, one, or two solutions; mechanical use of the principal arcsine is invalid;
- **AAA**: determines only a similarity class, not scale.

Numerically, nearly degenerate triangles are sensitive to input perturbations. Geometric uniqueness and floating-point stability are separate questions.

### 3.4 Area and coordinate interfaces

\[
K=\frac12ab\sin C
\]

connects determinants, cross products, oriented area, and surveying. Coordinates connect trigonometry to the inner product

\[
\langle X,Y\rangle=\|X\|\|Y\|\cos\theta.
\]

The angle can be defined through the inner product, allowing some formulas to be developed without presupposing transcendental tables. This does not place the entire real theory of angles inside RCF.

### 3.5 Periodic equations and solution-set output

When solving \(\sin x=a\), \(\cos x=a\), or \(\tan x=a\), output the principal branch, symmetry branch, and period parameter separately. Solving only for intersections with the unit circle yields a finite point set; solving for real angles yields families containing \(k\in\mathbb Z\). Conflating the two is a hidden defect of the former L3 formulation.

## 4. Map of core spherical-trigonometric results

### 4.1 Objects and units

A spherical triangle on the unit sphere is formed by great-circle arcs. Its sides \(a,b,c\) may be expressed by central angles in radians, while \(A,B,C\) are angles between the corresponding great circles. On a sphere of radius \(R\), arc length and central angle differ by a factor of \(R\); conventions must be fixed before formulas are used.

### 4.2 Sine and cosine rules

The cosine rule for sides is

\[
\cos a=\cos b\cos c+\sin b\sin c\cos A.
\]

The cosine rule for angles is

\[
\cos A=-\cos B\cos C+\sin B\sin C\cos a.
\]

The sine rule is

\[
\frac{\sin A}{\sin a}=\frac{\sin B}{\sin b}=\frac{\sin C}{\sin c}.
\]

The first formula follows from three-dimensional inner products and determinants. The second expresses spherical duality and cannot be obtained by a superficial rewriting of the plane cosine rule.

### 4.3 Polar triangles and duality

A polar triangle is constructed from poles of the great-circle sides, with sides and angles interchanged through supplementary relations. Duality explains the relation between the two cosine rules and provides an interface with spherical geometry, convex polyhedra, and the three-dimensional rotation group. The chosen poles and orientations must be explicit.

### 4.4 Spherical excess and area

The area of a spherical triangle on the unit sphere equals its spherical excess

\[
E=A+B+C-\pi.
\]

On a sphere of radius \(R\), the area is \(R^2E\). Thus the angle sum is not fixed at \(\pi\), but depends on area. This directly refutes the simplification that non-Euclidean geometry merely renames some trigonometric functions.

### 4.5 Small-triangle limits and constant-curvature interfaces

As \(a,b,c\to0\), expansions of the spherical cosine rule approach the plane cosine rule and the excess approaches zero. More generally, constant-curvature formulas use trigonometric or hyperbolic functions according to the sign of curvature. Limit order, scale, and curvature units must be recorded together. This is an interface with non-Euclidean geometry, geodesy, and local–global distinctions in general relativity.

### 4.6 Numerical and navigational issues

Sides near zero or \(\pi\), nearly degenerate triangles, longitude crossing the dateline, half-angle formulas, and haversine formulas all affect floating-point stability. Traditional haversine computation and vector `atan2` formulas have different conditioning regimes; formula length alone does not determine stability.

## 5. The finite algebraic unit-circle fragment: exact scope

### 5.1 A reviewable formal definition

The fragment \( \mathfrak U_{\mathrm{fin}} \) used in this archive satisfies:

1. an input contains finitely many angle symbols \(x_1,\ldots,x_m\), occurring only through sine and cosine;
2. every angle combination is a linear combination with fixed integer coefficients; multipliers are supplied with each input but are not quantified natural numbers;
3. introduce \(u_i,v_i\) with \(u_i^2+v_i^2=1\), and eliminate combined angles by addition formulas;
4. permit domain-explicit rational expressions such as tangent, preserving every nonzero-denominator condition;
5. permit polynomial equalities, inequalities, Boolean combinations, and finite first-order real quantification;
6. output an RCF formula, truth value, or real-algebraic certificate; direct output of a complete solution set modulo \(2\pi\) is not promised.

### 5.2 Two algebraisation routes

**Route A: polynomial unit-circle formulation.** Retain \((u_i,v_i)\) and recurse with

\[
\cos(x+y)=u_xu_y-v_xv_y,\qquad
\sin(x+y)=u_xv_y+v_xu_y.
\]

It covers the entire unit circle but increases the number of variables.

**Route B: rational half-angle parametrisation.** With \(t=\tan(x/2)\),

\[
(u,v)=\left(\frac{1-t^2}{1+t^2},\frac{2t}{1+t^2}\right).
\]

It gives a one-variable parametrisation but omits \((-1,0)\) and requires denominator and tangent-domain management.

### 5.3 Denominators may not be cleared unconditionally

Converting \(P(t)/Q(t)=0\) to \(P(t)=0\) requires \(Q(t)\ne0\). For inequalities or existential quantification, clearing denominators additionally requires sign- and domain-sensitive equivalence transformations. Points omitted by a parametrisation must be checked as separate finite cases.

### 5.4 Examples inside and outside the fragment

| Input | Inside? | Reason or treatment |
|---|---:|---|
| Prove \(\sin2x=2\sin x\cos x\) | Yes | A fixed multiple-angle polynomial identity |
| Decide finitely many fixed rational trigonometric inequalities | Yes | Unit-circle or half-angle conversion plus RCF |
| Find intersections of the unit circle with finitely many lines | Yes | Outputs circle points, not automatically all angles |
| \(\sin x=x\) | No | \(x\) itself remains and is not eliminated by \((u,v)\) |
| Decide a statement about \(\sin nx\) for all \(n\in\mathbb N\) | Generally no | Frequency becomes a quantified natural-number parameter |
| Decide convergence of an arbitrary Fourier series | No | Infinite series and function spaces lie outside the fragment |
| Find every real branch solving \(\arcsin a\) | Not automatically | Periodic and inverse-branch semantics must be added |

### 5.5 \(\pi\) and rational multiples of \(\pi\)

For fixed \(k/n\), \((\cos(2\pi k/n),\sin(2\pi k/n))\) can be represented by roots of unity or minimal polynomials. These are individually encodable algebraic points. They do not make \(\pi\) an algebraic constant of RCF or algebraise the full quotient structure of angles.

## 6. The full real theory with sine and elementary-function boundaries

### 6.1 Undecidability of the full theory

In \((\mathbb R,+,\cdot,<,0,1,\sin)\), \(\pi\) is definable as the least positive zero, and then

\[
n\in\mathbb Z\iff\sin(\pi n)=0.
\]

Definability of the integers brings sufficiently strong arithmetic into the structure, so its full first-order theory is undecidable. The key is not the vague claim that “sine is complicated,” but that **a global periodic function encodes a discrete set of integers into the real language**.

### 6.2 Why this does not conflict with the unit-circle fragment

In the fragment, angle symbols merely label generated unit-circle points, integral multipliers are fixed, and the language does not possess the same semantic capacity to define all real zeros of sine and extract the least positive one. Undecidability depends on the full language and global function; decidability depends on finite expressions and restricted inputs. Their juxtaposition shows why the language boundary is not a technicality.

### 6.3 Richardson, Caviness, and Wang must be cited by expression class

Popular accounts often compress these results into “every problem containing sine is undecidable,” which is false. The correct reading is:

- Richardson gives undecidability results for questions including zeros in particular elementary-function expression classes;
- Caviness studies canonical forms and simplification of elementary expressions, using Richardson’s result for related undecidability conclusions, and must not be conflated with a sine-zero theorem or with elementary integration;
- Wang gives undecidability for zeros and related questions in a precisely specified class of elementary functions;
- the papers differ in admissible constants, function-generation rules, domains, and treatment of zero or undefined expressions.

This archive therefore does not invent a pseudo-unified “Richardson–Wang theorem that all trigonometric problems are undecidable.”

### 6.4 Laczkovich as a two-way reminder

Laczkovich’s relevant paper contains both undecidability and positive algorithmic results. For a specific ring \(S_2\), explicitly generated in the paper from integers and \(\sin x^n,\cos x^n\), it is decidable whether the corresponding functions assume a positive value. The expression ring and the positivity question must be stated; the result does not make positivity decidable for all elementary functions.

### 6.5 Undecidability does not abolish local algorithms

Undecidability does not exclude algorithms for fixed finite instances, decidable subfragments, semi-decision procedures, oracle-based programs, numerical certification, or results under additional conjectures. It excludes one uniform algorithm that terminates correctly on every input of the full theory.

## 7. Restricted analytic functions, o-minimality, and the real exponential field

### 7.1 Why global sine cannot enter \(R_{\mathrm{an}}\)

\(R_{\mathrm{an}}\) uses analytic functions restricted to bounded closed boxes. The zero set of global sine is infinite and discrete; unrestricted use on the real line would destroy the finiteness required of an o-minimal structure. Sine restricted to a fixed bounded interval and global sine are not the same function symbol.

### 7.2 Four concepts must remain distinct

- **o-minimality**: one-dimensional definable sets have a finite-union structure;
- **model completeness**: embeddings preserve formulas in a specified sense;
- **quantifier elimination**: formulas have quantifier-free equivalents in a specified language;
- **decidability**: an algorithm terminates correctly on every sentence of the theory.

The first three provide strong geometric and definability control but do not automatically supply the fourth. Algorithms become discussable only after issues such as constants, effective operations, function symbols, and decidability of axioms have been addressed.

### 7.3 Denef–van den Dries and van den Dries–Macintyre–Marker

Work by Denef–van den Dries on \(p\)-adic and subanalytic structures, and by van den Dries–Macintyre–Marker on expansions by restricted analytic functions and exponentiation or logarithms, is central to this interface. Citations must specify structure, language, and conclusion type; “quantifier elimination” must not be translated into “a practical decision program.”

### 7.4 Wilkie and Macintyre–Wilkie

Wilkie’s 1996 result establishes model completeness of the real exponential field and yields o-minimality; it is not an unconditional decidability theorem. Macintyre–Wilkie 1996 proves that if Schanuel’s conjecture holds, then the first-order theory of the real exponential field is decidable. The hypothesis must accompany the conclusion.

### 7.5 Status of the 2026 axiomatisation work

Berarducci–Gallinaro, arXiv:2603.08365v3, 25 September 2026, still assumes Schanuel’s conjecture. It gives an axiomatisation of the complete theory of the real exponential field and derives the conditional Macintyre–Wilkie decidability result; for analogous exponential axioms restricted to \((-1,1)\), it separately gives unconditional model completeness. This must not be reported as an unconditional solution of decidability for the real exponential field, nor may a preprint be described as already journal-published.

### 7.6 Consequences for C3

These results are not slogans that repair the former L3 statement. They introduce new language boundaries: restricted functions, global functions, combinations of exponentiation and sine, quantifier shape, and effectiveness of constants can all change the answer. Any future “decision procedure with trigonometric functions” must first specify its expression class and only then its algorithm.

## 8. Exact algorithms, rational angles, and algebraic numbers

### 8.1 The exact algorithm stack

| Task | Route | Output or certificate | Principal risk |
|---|---|---|---|
| Fixed trigonometric identity | Unit-circle polynomials or complex exponentials | Polynomial identity or Gröbner-type certificate | Domains and omitted points |
| First-order unit-circle formula | RCF quantifier elimination | Quantifier-free formula or truth value | Doubly exponential worst-case complexity |
| Special value at a fixed rational angle | Cyclotomic polynomials and roots of unity | Minimal polynomial and isolating interval | Choice among conjugate roots and branches |
| Real-angle solution of a trigonometric equation | Solve for circle points, then period and branches | Algebraic points plus integer-parametrised angle families | Mistaking the point set for the angle set |
| Rational functions such as tangent | Half-angle parametrisation | Rational expressions and finite cases | Denominators and \((-1,0)\) |

### 8.2 The precise core of Niven’s theorem

If both \(x/\pi\) and \(\sin x\) are rational, then

\[
\sin x\in\{0,\pm\tfrac12,\pm1\}.
\]

Cosine has a corresponding classification, and the rational values of tangent, where defined, are \(0,\pm1\). Here a “rational angle” means that its radian measure divided by \(\pi\) is rational, equivalently that its degree measure is rational; it does not mean that \(x\) itself is a rational real number. A special-angle table is a corollary, not the complete proof.

### 8.3 Lehmer’s degree formula

For coprime integers \(k,n\) with \(n>2\), the algebraic degree of \(2\cos(2\pi k/n)\) is

\[
\frac{\varphi(n)}2.
\]

This connects rational-value classification with cyclotomic-field degrees. The object is \(2\cos\), not cosine itself; dropping the factor 2 changes statements about algebraic integrality and minimal polynomials.

### 8.4 Minimal polynomials and root selection

Watkins–Zeitlin study the minimal polynomial of \(\cos(2\pi/n)\). In computation, a minimal polynomial determines a conjugacy class of algebraic numbers; an isolating interval, sign, or embedding information is still needed to select the intended root. Equality of minimal polynomials alone does not determine a numerical branch.

### 8.5 Complex exponentials and de Moivre

\[
(\cos x+i\sin x)^n=\cos nx+i\sin nx
\]

provides a purely algebraic recurrence for each fixed integer \(n\). Euler’s formula further connects trigonometric functions with complex exponentials. Complex representation does not eliminate the periodic quotient of real angles or make the full theory with global sine decidable.

## 9. Numerical algorithms and certified computation

### 9.1 A computational pipeline

A typical implementation consists of:

1. reading floating-point input and recognising special values;
2. reducing \(x\) to \(x=k(\pi/2)+r\) or a related form;
3. approximating on a small interval by Taylor, minimax, or other polynomials;
4. reconstructing the result from quadrant and parity;
5. rounding, bounding error, or constructing an interval enclosure;
6. increasing precision and recomputing near a rounding boundary.

Each step has a different error source; a single slogan about “machine precision” cannot cover them all.

### 9.2 Argument reduction and Payne–Hanek

For very large inputs, naïve remainder computation using an approximation to \(\pi\) loses significant digits. Payne–Hanek reduction retains sufficiently many bits of the constant and uses integer arithmetic to perform large-argument reduction. The key is not merely “more decimal places,” but a choice of retained bits determined by the input exponent and required remainder accuracy.

### 9.3 Taylor, minimax, and conditioning

Taylor expansions support local analysis, while minimax approximation controls maximum error over a specified interval. Actual error also includes coefficient rounding, Horner evaluation, reconstruction, and final rounding. Local variation and conditioning determine error amplification; near extrema, absolute and relative error behave differently.

### 9.4 CORDIC

Volder’s CORDIC uses precomputed angles and shift–add iterations to compute rotations, trigonometric functions, and related operations in suitable hardware and fixed-point environments. It is not a “universal exact algorithm without multiplication”: iteration count, scale factor, angle table, convergence range, and rounding all require analysis.

### 9.5 Interval algorithms and certified numerics

Interval arithmetic incorporates directed rounding into enclosures and can verify roots, exclude intervals, and construct error bounds. Width inflation, dependency, and branch selection require specialised treatment. An interval enclosure is stronger than agreement between two software outputs, but it is a certificate only when both the interval operations and theorem hypotheses are correct.

### 9.6 Correct rounding and the Table Maker’s Dilemma

Correctly rounding \(f(x)\) requires excluding the possibility that the exact value lies extremely close to a rounding boundary but on the wrong side of an approximation. Ziv’s strategy progressively increases precision. The Table Maker’s Dilemma concerns the difficulty of determining precision sufficient to guarantee correct rounding for a specified function, precision, and input range. Lefèvre–Muller–Tisserand and subsequent work investigate hardest-to-round cases. Results and search methods for unary functions cannot simply be transferred to binary functions or other rounding modes.

### 9.7 The position of implementations such as MPFR

MPFR is important implementation evidence for correctly rounded arbitrary-precision floating-point computation, but claims of correct rounding must still be checked by version, function, rounding mode, and documented scope. A software name does not replace an error theorem, and a software update does not retroactively change the publication status of an older paper.

### 9.8 A four-level acceptance table

| Claim | Minimum evidence |
|---|---|
| The approximation is accurate | Input domain, error metric, tests, and error bounds |
| An interval contains the exact value | Outward rounding and a complete interval certificate |
| Correct rounding | Proof or verification covering the input domain and rounding modes |
| A formal identity holds | Exact algebraic or logical proof, not floating-point sampling |

## 10. Complexity and open-status cards

### 10.1 RCF decidability and high cost

Tarski’s decision result, Collins’s cylindrical algebraic decomposition, and the algorithmic framework of Basu–Pollack–Roy provide exact algorithms at different levels. Davenport–Heintz 1988 gives a doubly exponential space lower bound for real quantifier elimination, and hence doubly exponential time for its construction, involving particular formula and quantifier structures. It defeats an assumption of universal efficiency, but does not imply that every easy instance needs doubly exponential resources.

### 10.2 Status card A: the full real theory with sine

- **Question**: is there a uniform decision algorithm for the full first-order theory?
- **Status**: undecidable.
- **Reason**: \(\pi\) and the integers are definable.
- **Do not write**: every finite trigonometric computation is unsolvable.

### 10.3 Status card B: the real exponential field

- **Question**: is the full first-order theory unconditionally decidable?
- **Status**: Macintyre–Wilkie gives decidability conditional on Schanuel’s conjecture; no unconditional conclusion follows from that theorem.
- **2026 development**: the axiomatisation preprint retains the hypothesis.
- **Do not write**: model completeness equals decidability.

### 10.4 Status card C: zeros and positivity of elementary functions

- **Question**: is there a uniform algorithm?
- **Status**: expression-class dependent; undecidability results coexist with positive algorithms on specific rings.
- **Required input specification**: admissible constants, operations, functions, domains, and output semantics.
- **Do not write**: the presence of sine alone makes everything undecidable.

### 10.5 Status card D: correct rounding

- **Question**: for a given function, format, interval, and rounding mode, how can worst inputs and sufficient intermediate precision be determined?
- **Status**: many algorithms, implementations, and table searches exist, but there is no one-time universal termination for all elementary functions and formats.
- **Open work**: more efficient hard-case searches, proof automation, composite functions, and new formats.
- **Do not write**: every floating-point input has been tested unless the range and evidence actually support that claim.

### 10.6 Status card E: historical priority

- **Question**: who “first” invented modern trigonometry?
- **Status**: the question is usually ill-defined; chords, half-chords, spherical theorems, function concepts, notation, and publication have different timelines.
- **Method**: separate objects, evidence, and transmission routes.
- **Do not write**: a disputed reading or a modern equivalent formula is undisputed proof of priority.

## 11. Interfaces with advanced mathematics

### 11.1 Fourier analysis

Behind

\[
f(x)\sim\frac{a_0}{2}+\sum_{n\ge1}(a_n\cos nx+b_n\sin nx)
\]

lie inner products, orthogonality, completeness, projection, and convergence. Pointwise, uniform, \(L^2\), almost-everywhere, and distributional convergence are different propositions. A formula for Fourier coefficients does not itself prove convergence to \(f(x)\) at a specified point.

### 11.2 Complex analysis

Euler’s formula connects \(e^{ix}\) with \(\cos x+i\sin x\). After analytic continuation, trigonometric functions become entire functions with zeros, growth order, infinite products, and residue computations. Real-variable periodic identities and complex-analytic identities can illuminate one another, but domains and analyticity must be stated separately.

### 11.3 Spectral theory and differential equations

Under appropriate boundary conditions, eigenfunctions of \(-d^2/dx^2\) may be sines and cosines. Sturm–Liouville theory, Laplace operators, the heat equation, and the wave equation place trigonometric functions in operator spectra. Boundary conditions alter spectra and eigenfunctions; a basis cannot be inferred from the differential equation alone.

### 11.4 Spherical harmonics and representation theory

On the sphere, Fourier ideas develop into spherical harmonics and the Laplace–Beltrami operator; representations of rotation groups explain their organisation. This generalisation is not merely replacing \(x\) by two angles: it introduces group actions, invariant operators, and irreducible representations.

### 11.5 Algebraic number theory

Roots of unity, cyclotomic fields, Gauss sums, and special trigonometric values share structure. Niven, Lehmer, and minimal polynomials are only an entrance; advanced theory requires Galois groups, traces, norms, rings of integers, and field embeddings.

### 11.6 Geometry and physics

Rotation matrices, quaternions, rigid motion, alternating-current signals, vibrations, waves, and navigation make extensive use of trigonometric functions. Physical dimensions, coordinate conventions, and measurement noise are not part of the identities themselves; angles in a mathematical model and sensor outputs cannot be identified without calibration.

### 11.7 Model theory and effective mathematics

Restricted analytic functions, the real exponential field, and global sine show that the same intuitive function can produce radically different definable sets and decision properties in different structures. This is C3’s central interface with model theory, not a claim that “Tarski’s algorithm” ends every later question.

## 12. Acceptance checklist and future interfaces

### 12.1 The knowledge map completed here

- pluriregional prehistory, chord tables, half-chords, spherical traditions, and early modern functionalisation;
- core plane and spherical formulas, domains, solution sets, and degeneracy conditions;
- two conversion routes for the finite algebraic unit-circle fragment;
- undecidability of the full real theory with sine and expression-class boundaries for elementary functions;
- distinctions among restricted analytic functions, the real exponential field, and conditional decidability;
- interfaces among rational angles, cyclotomic fields, and minimal polynomials;
- four computational levels: exact, numerical, interval, and correctly rounded;
- complexity and open-status cards;
- interfaces with Fourier analysis, complex analysis, spectra, representations, number theory, and model theory.

### 12.2 Interfaces that any future course must preserve

1. On first using the “universal substitution,” list omitted points and denominator conditions.
2. In equation solving, distinguish unit-circle points from complete periodic angle solutions.
3. Before “decidable,” specify the expression class; never say “all trigonometric problems.”
4. Before spherical formulas, fix curvature, side-length, and angular units.
5. In numerical chapters, separate approximation, certification, and correct rounding.
6. In historical chapters, separate primary works, translations and commentaries, modern histories, and preprints.
7. Do not treat this archive as an already written course or exercise collection.

### 12.3 The branch’s sole recommendation to the master registry

Replace the former unconditional “一切／every” sentence with the conditional text in Section 5 of the Brief Overview. The recommendation currently exists only inside the C3 archive and awaits separate maintainer review.
