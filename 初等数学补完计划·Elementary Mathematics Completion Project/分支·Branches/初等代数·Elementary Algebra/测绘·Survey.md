# C2 初等代数 · 测绘

> 版本：v0.1｜状态快照：2026-12-03  
> 目的：整理初等代数的前辈工作、形式系统、核心成果、算法与边界；不撰写正式教程。  
> 总判定：C2 保持 L3，但仅对明确的一阶实闭域理论等形式对象成立；初等代数作为人类知识总域并未因此达到 L4。

---

# 中文版本

## 0. 版图总览

C2 不能用“整式—分式—根式—方程—不等式”一张中学目录覆盖。至少有四层相互嵌套而不等同的版图：

1. **对象与方法层**：符号运算、恒等式、因式分解、方程和方程组、多项式根、对称函数、行列式、不等式、实根隔离与消元。
2. **结构与历史层**：多地域算法文本、三次和四次方程、复数与符号系统、代数基本定理、域扩张、Galois 群、可解群与根式可解性。
3. **基础与形式化层**：有序域、实闭域、代数闭域、整数环和有理数域的一阶理论，量词消去、完备性、可判定性、不可判定性与模型差异。
4. **算法与应用层**：精确符号计算、结果式、Gröbner 基、特征列、柱形代数分解、虚拟替换、认证数值算法、代数复杂性和优化证书。

本项目说“C2＝L3”，钉住的是第三层中一个明确的形式理论；第一层仍不断产生问题，第二层仍连接活跃研究，第四层仍有复杂性与实现难题。把四层压成一句“初等代数已完成”，会同时误解数学史、Galois 理论和塔斯基定理。

## 1. 对象与判据

### 1.1 本项目的对象边界

| 区域 | 典型对象或问题 | 在 C2 中的位置 |
|---|---|---|
| 符号与恒等变形 | 字母、参数、代数式、展开、配方、因式分解、部分分式、根式化简 | C2 主体；须注明定义域和等价变形条件 |
| 单方程与方程组 | 线性、二次、三次、四次及高次多项式方程，有理与根式方程，线性和非线性系统 | C2 主体；复根、实根、整数解和有理数解分别登记 |
| 多项式结构 | 次数、首项系数、整除、最大公因式、不可约性、重根、对称函数、判别式 | C2 主体，并向交换代数和代数数论接轨 |
| 不等式与符号条件 | 一元和多元多项式不等式、绝对值、正性、半代数集、经典不等式 | C2 主体；一般函数不等式和变分问题归分析或优化 |
| 消元与可构造性 | 代入、线性消元、结果式、判别式、Gröbner 消元、特征列、实量词消元 | C2 方法与算法核心 |
| 数与根 | 有理数、代数数、实根、复根、根式、特殊函数表达 | 代数数与根式为主；超越数论和特殊函数理论列为接轨 |
| 线性代数初等部分 | 线性方程组、行列式、秩、逆矩阵、Cramer 法则、线性变换的基本代数 | 作为 C2 与大学线性代数的交叉；特征值、谱理论不全部纳入 |
| 丢番图与同余 | 整数解、有理数解、同余、数论函数 | 主归 C0；只在本包用于对照 RCF 的边界 |

“含有字母和多项式”不是纳入 C2 逻辑闭合的充分条件。还必须问：变量在哪个域或环上取值，命题能否在指定一阶语言表达，要求的是根存在、根式表达、实根计数、精确证书还是数值近似。

### 1.2 四种“初等”不可混淆

- **课程意义的初等**：不先修微积分的中学或大学基础代数。
- **表达形式的初等**：只用有限次四则运算、比较、开方或指定特殊函数写出答案。允许的运算不同，“可解”结论就不同。
- **Tarski 意义的一阶 elementary**：在实闭域等明确形式语言中，以有限一阶公式表达代数命题。这里的 *elementary* 是逻辑术语，不表示题目容易。
- **本章程的工具判据**：不以极限、拓扑公理、超出归纳法的无穷构造或抽象结构作为初等证明依据；但前辈工作补档可以登记用高等工具作出的裁决。

四者有交集，但谁也不能替换谁。Galois 理论以群和域回答古典方程问题，证明本身属于高等接轨；Tarski 算法可以判定一个很长的实代数句子，却不保证给出任何简短公式。

### 1.3 每次登记先问六个问题

1. **论域是什么**：$\mathbb Z$、$\mathbb Q$、$\mathbb R$、$\mathbb C$、一般域、实闭域还是有限域？
2. **语言是什么**：是否只有 $0,1,+,-,\times,=,<$，是否另加整数谓词、指数函数、任意常数或集合量词？
3. **有限性在哪里**：公式和方程组是否有限，变量个数是否作为输入，是否讨论自然数参数化的无穷族？
4. **“解”是什么**：存在性、精确根式、代数数表示、隔离区间、近似值、参数化解还是可读证明？
5. **证据是什么**：一般证明、精确计算证书、形式化核验、数值实验、预印本还是正式期刊论文？
6. **成本是什么**：最坏情形、平均表现、输出规模、条件数、系数位长和软件实现是否分开报告？

## 2. 前辈工作年表

| 时期 | 人物或文本 | 对 C2 的贡献与定位 |
|---|---|---|
| 约公元前 1800 年 | 古巴比伦数学泥板 | 含二次型问题和线性问题的程序化解法；应以修辞、度量与问题语境阅读，不把现代求根公式直接倒写为原文形式 |
| 约公元前 1650 年 | Rhind 纸草书等埃及文本 | 线性问题、试位法和单位分数计算；主与 C0 交叉，展示非现代符号的算法表达 |
| 约公元前 300 年 | Euclid《几何原本》第 II、V、X 卷等 | 以几何方式处理代数关系、比例和不可公度量；所谓“几何代数”是现代解释框架，不宜当作原作者自我命名 |
| 约 3 世纪 | Diophantus《算术》 | 缩写记号、确定与不定方程问题；整数和有理数解的主线接 C0 与代数数论，不等于现代多项式方程论全貌 |
| 汉代成书、263 年注 | 《九章算术》、刘徽 | “方程”章以筹算方阵和正负术处理线性系统，开方与数值算法构成独立传统；“方程”古义不能直接等同现代 equation 的全部范围 |
| 628；12 世纪 | Brahmagupta；Bhaskara II 等 | 负数、零、二次方程和代数计算规则的重要印度传统；具体“首创”归属须逐项核对，不写笼统优先权 |
| 约 820 年 | al-Khwarizmi | 将一次、二次方程按正项分类，以还原与对消及几何论证组织解法；原书没有现代字母公式体系 |
| 9—14 世纪 | al-Karaji、Khayyam、Sharaf al-Din al-Tusi 等 | 推进多项式运算、三次方程分类、几何交点与数值方法；阿拉伯代数学不是单纯保存希腊文本的中转站 |
| 1247；1248；1303 | 秦九韶；李冶；朱世杰 | 《数书九章》的高次数值方程算法、《测圆海镜》的天元术、《四元玉鉴》的多未知数表示与消元，形成中国宋元代数高峰 |
| 1515—1545 | del Ferro、Tartaglia、Cardano、Ferrari | 三次和四次方程根式解法公开并系统化；优先权史复杂，Cardano 是出版者而非全部方法的唯一发现者 |
| 1572／1579 | Bombelli《代数学》 | 发展复数运算并处理三次方程中实根经复数中间量表达的情形，推动“不可约情形”的理解 |
| 1591 | Viète《分析术引论》 | 以字母系统区分已知量和未知量，推进一般符号代数与方程结构研究 |
| 1629；1637 | Girard；Descartes | 根与系数关系、根的数目思想、现代指数记法、坐标化和符号法则逐步成形；代数基本定理的叙述与证明史须分阶段 |
| 1683；1693；1750 | Seki；Leibniz；Cramer | 早期行列式思想和用行列式表示线性系统解；不能将现代矩阵记号原样投射到十七世纪文本 |
| 1770—1771 | Lagrange | 《代数方程解法的思考》系统研究预解式和根置换，为后来的群论转向提供直接前史 |
| 1799；1813 | Ruffini | 尝试证明一般五次方程不能根式求解，论证存在缺口但含重要置换思想；不应简单写成“毫无贡献的错误证明” |
| 1799 及以后 | Gauss | 发表代数基本定理证明并在后续著作中多次重返；现代评述会区分当时证明与后世严格化，不用“唯一首次严格证明”口号 |
| 1824；1826 | Abel | 先发表一般五次方程根式不可解的证明，再给出更完整论述；结论针对一般根式公式，不针对所有五次方程的根存在性 |
| 1829；1835 | Sturm | 公布并完整刊布实根计数方法，将符号变化与 Euclid 型余式序列用于区间内不同实根的精确计数 |
| 1830—1832；1846 | Galois；Liouville 刊布 | Galois 手稿发展根式可解性的群判据；Liouville 于 1846 年刊布其数学著作，历史影响不能只标“1832” |
| 19 世纪中叶 | Sylvester、Cayley、Cauchy 等 | 结果式、行列式、矩阵与消元理论逐步系统化；现代线性代数术语和记法经过后续重组织 |
| 1858 以后 | Hermite 等 | 以椭圆模函数等工具表达一般五次方程的解，说明“无根式通解”不排除其他函数类中的表达理论 |
| 1821；1859—1906 | Cauchy、Bunyakovsky、Schwarz、Hölder、Minkowski、Jensen 等 | 经典不等式体系形成；不同归属年份和积分／有限和形式需按原文区分，不以一个现代名称覆盖全部前史 |
| 1888；1900；1927 | Hilbert；Artin | Hilbert 的非负形式研究与第十七问题，Artin 于 1927 年给出平方和解答；实闭域和实代数几何由此获得重要推动 |
| 1890；1893 | Hilbert | 基定理和零点定理成为多项式理想与代数几何的枢纽；属于 C2 的高等接轨，不是初等恒等变形的同义语 |
| 1930—1931；1948；1951 | Tarski | 早期公布实数可定义集与判定结果，RAND 报告及修订版给出初等代数与几何的判定方法；不同年份对应不同文本 |
| 1930—1950 年代 | Ritt | 微分代数与特征列思想为多项式三角化和后来的吴氏机械化方法提供基础；应用范围须逐项说明 |
| 1926—1927；1954 | Artin—Schreier；Seidenberg | 实闭域代数理论与新的初等代数判定方法相衔接，形成 Tarski–Seidenberg 传统 |
| 1949 | Julia Robinson | 证明整数在有理数域中可一阶定义，从而有理数域完整一阶理论不可判定；与 RCF 形成鲜明对照 |
| 1961；1970 | Davis—Putnam—Robinson；Matiyasevich | 指数丢番图结果与最终 DPRM 定理否定整数 Hilbert 第十问题；属于 C0 与 C2 的元数学边界 |
| 1965；2006 | Buchberger；论文英译 | 博士论文建立 Gröbner 基算法，2006 年英译使其原始表述更易核查；理想成员、消元和标准形由此系统化 |
| 1967 | Motzkin | 给出经典非负而非多项式平方和的例子，澄清 Hilbert 第十七问题的有理函数平方和结论不能降格为多项式结论 |
| 1969 | Paul J. Cohen | 发表新的实闭域判定算法，推动算法改进；“实用”必须相对于当时方法、输入规模和后续 CAD 评价 |
| 1975 | George E. Collins | 以柱形代数分解给出实闭域量词消去路线，成为计算机实代数的基础算法之一 |
| 1977—1978 及以后 | 吴文俊 | 将 Ritt 特征列、三角化和伪除法用于几何定理与多项式系统，形成与 Gröbner 基不同而可比较的路线 |
| 1982 | Lenstra—Lenstra—Lovász | LLL 格约化及有理系数多项式分解算法把格方法带入计算代数；理论多项式时间与实际实现须分别评价 |
| 1988；1992 | van den Dries；Renegar 等 | 实闭域消元理论史与现代复杂性研究得到系统整理和推进；通用判定与特殊输入类算法分头发展 |
| 1990 年代 | Weispfenning、Loos、Brown 等 | 虚拟替换、线性和低次实量词消去、CAD 改进等发展，说明特殊结构往往比完全通用算法更关键 |
| 1993 | Mishra；Becker—Weispfenning | 《Algorithmic Algebra》与《Gröbner Bases》系统整理计算代数算法、理想和消元理论 |
| 1998；2006 | Bochnak—Coste—Roy；Basu—Pollack—Roy | 实代数几何理论与算法分别形成标准专著，连接半代数集、量词消去、拓扑和复杂性 |
| 2017 | Thomas Sturm | 综述实量词消去、判定、可满足性方法及应用，适合用来区分 CAD、虚拟替换和现代实现的任务范围 |
| 2026 | OpenAI；Bhargava—Burungale 等 | 有理数域 Hilbert 第十问题出现否定解答及独立的 $\mathbb Z$ 在 $\mathbb Q$ 中丢番图定义预印本；本包按当前预印本状态登记，不再沿用“仍开放”的旧句 |
| 2026 | Huang—Jackson—Lee—Poonen—Pries—Zhang | $M_{23}$ 在 $\mathbb Q$ 上实现的预印本补齐 26 个散在单群；这是一项重要特例，不等于一般逆 Galois 问题解决 |
| 2026 | Alpöge、Gallagher、Speyer、Gao、Tao 等 | 三维 Jacobian 猜想出现公开反例，后续给出高维构造、几何解释和精确算术核验材料；二维情形仍开放，证据状态按版本记录 |

## 3. 核心成果地图

### 3.1 符号、恒等式与等价变形

- **恒等式与条件等式不同**：$(x+y)^2=x^2+2xy+y^2$ 是交换环中的恒等式；$x^2=4$ 是条件方程。把前者当作“永远成立的方程”用于教学可以方便，但形式登记必须区分全称恒等与存在解。
- **定义域属于命题的一部分**：约去 $x-1$、分母有理化、偶次根式化简、对数或三角代换都可能改变允许取值。等价变形、单向推出和增根检验不能混写。
- **参数与未知量角色可交换**：Viète 的符号革新使一般系数成为可研究对象。一个公式可以对参数全称量化、对根存在量化，也可以在参数空间上作分段讨论；这三种读法的算法任务不同。
- **标准形不是唯一的**：展开式、因子式、部分分式、Gröbner 标准形和三角列各有用途。所谓“最简”必须相对于目标、排序和系数域定义。
- **恒等证明与方程求解不同**：在固定多项式环中展开比较可以证明恒等式；求所有实数解则涉及符号和顺序。把“会化简”当作“会判定所有方程”会漏掉论域和量词。

### 3.2 多项式、根与系数

- **带余除法与因式定理**：在域上的一元多项式环中，带余除法导出余数定理、因式定理和 Euclid 算法。最大公因式、互素、重根检测和 squarefree 分解由此进入精确算法。
- **代数基本定理**：非常数复系数多项式在 $\mathbb C$ 中有根，从而在代数闭包意义下分解为一次因子。它是根存在性定理，不提供根式公式，也不直接说明哪些根为实数。
- **Vieta 关系与对称函数**：根的和、积及初等对称多项式可由系数读出；在适当特征条件下，对称多项式可表示为初等对称多项式的多项式，Newton 恒等式连接幂和与初等对称函数。
- **判别式与重根**：在通常的特征零、首项系数非零等条件下，判别式为零对应重根存在。判别式的符号在低次数可提供额外实根信息，但不能在高次数一般情形中单独充当完整实根分类器。
- **不可约与无根不同**：域上无根不总意味着不可约，二次、三次多项式与更高次情形必须分开；换域后不可约性也可能改变。整系数、域系数和有限系数环中的因式分解不是同一问题。
- **代数数的精确表示**：一个代数数可由最小多项式加隔离区间或根编号约定表示。只有“$x^5-x-1=0$ 的那个根”并不足以无歧义指定根，必须说明区间、排序或额外符号条件。

### 3.3 三次、四次方程与复数

- **降次与预解式思想**：消去次高项得到 depressed cubic 或 quartic，再以代换和预解式降低求解难度。现代公式是长期重组的结果，不应把最终排版原样归属于某一位十六世纪作者。
- **三次与四次根式公式**：一般三次和四次方程可用四则运算与开方求解；四次通常经三次预解方程。公式含参数分支和根的选择，机械代入时不注意分支可能得到错误根。
- **不可约情形的历史意义**：实系数三次方程有三个不同实根时，经典实根式路线可能必须借助非实复数中间量。Bombelli 的计算说明复数不只是“为了 $x^2+1=0$ 硬造的符号”，而进入实根表达自身的算法。
- **复根与实根两种任务**：Cardano—Bombelli 传统处理根式表达，代数基本定理处理复根存在，Sturm 传统处理实根计数，Galois 传统处理根式可解性。四者不可互相替代。
- **公式可用不等于计算稳健**：高次求根公式可能很长、分支复杂且数值不稳定；实际软件通常使用因式分解、代数数表示、隔离或数值迭代，而非把 Cardano 公式当作唯一正解。

### 3.4 Abel–Ruffini–Galois：不可解的准确内容

准确的否定命题是：**对一般 $n\geq5$ 次方程，不存在一个只由一般系数、四则运算和有限次开方组成、适用于所有参数的求根公式。** 它包含四个限定：一般方程、允许运算、统一公式、次数范围。

| 容易误写的句子 | 正确澄清 |
|---|---|
| “五次方程没有根” | 代数基本定理保证复根；否定的是一般根式公式 |
| “任何五次方程都不能根式求解” | 可分解、分圆及许多特殊五次方程可根式求解 |
| “Galois 群是 $S_5$ 的方程不能求根” | 仍可有根、可隔离、可数值近似；只是不能按定义由根式表达 |
| “Abel 已经给出任意方程的可解群判据” | Abel 的核心是否定一般根式解；任意给定方程的群结构判据归于 Galois 路线 |
| “Galois 在 1832 年公开发表完整现代理论” | 关键文本为手稿，1846 年由 Liouville 刊布，现代域论表述又经后人重组 |
| “换用其他函数也违反定理” | 椭圆模函数、超几何函数或算法表示不属于定理所禁用的根式公式 |

在特征零的标准情形中，给定多项式可根式求解，当且仅当其 Galois 群为可解群。一般 $n$ 次方程的 Galois 群为 $S_n$，而 $S_n$ 在 $n\geq5$ 时不可解，从而得到一般方程的结论。这个判据把“找公式”转化为可计算的群与域问题，但并不自动给出最短计算、最佳数值算法或所有特殊函数表达。

逆 Galois 问题问每个有限群是否都能实现为 $\mathbb Q$ 上某个有限 Galois 扩张的 Galois 群。它与“给定方程是否根式可解”方向相反：前者要求构造具有指定对称性的扩张，后者分析给定扩张的群。2026 年 $M_{23}$ 预印本补齐散在单群清单，是特例进展，不是一般问题的解决。

### 3.5 实根计数、隔离与符号条件

- **Descartes 符号法则**：按系数符号变化给出正根计数的带重数上界，并与奇偶差信息结合；它不是任意情形下的精确实根个数公式。
- **Sturm 定理**：由多项式及其导数构造余式序列，比较区间端点符号变化，得到开区间内不同实根数。使用前须处理端点根和重根；把“不同实根数”误写成“带重数总和”会直接出错。
- **根界与隔离**：先给出包含所有实根的区间，再细分为每个区间恰含一个根，可形成精确实根表示。结合有理数端点和符号判定，整个过程可脱离浮点误差。
- **根的重数与扰动**：重根、近重根和病态条件会使数值隔离困难，但精确 Sturm、平方自由分解和有理运算仍可处理相应符号问题。精确与稳定不是同一性质。
- **半代数集**：有限多项式等式、严格与非严格不等式定义实半代数集。RCF 的量词消去对应半代数集在投影下仍可半代数描述，这是 Tarski–Seidenberg 原理的几何意义之一。

### 3.6 消元、结果式、线性系统与多项式理想

| 工具 | 核心对象 | 能得到什么 | 主要边界 |
|---|---|---|---|
| 代入与线性消元 | 线性方程组 | 解、秩、相容性和参数分支 | 主元为零或参数退化需分情形；浮点主元还涉及稳定性 |
| 行列式与 Cramer 法则 | 方阵及线性系统 | 可逆判据和封闭表达 | 表达价值高，不等于一般大规模计算的最佳算法 |
| 结果式 | 两个或多个多项式 | 公共根、消去变量、投影条件 | 首项系数退化、重根和参数特化须谨慎；多变量推广更复杂 |
| 判别式 | 单多项式及其导数 | 重根和某些分支条件 | 不等于完整实根分类，也不直接给出根的位置 |
| Gröbner 基 | 多项式理想及单项序 | 理想成员、标准形、消元、维数与零维系统结构 | 依赖单项序和系数域；实数符号条件需另加实代数工具 |
| 特征列与吴氏三角化 | 多项式组、变元序 | 三角化、伪除、非退化分支与机器证明 | 不等式和顺序需补充；饱和、可约性与分支条件不能省略 |
| CAD／实量词消去 | 实多项式公式 | 符号不变胞腔、投影和无量词公式 | 通用成本高，胞腔数量和输出可急剧膨胀 |

结果式与 Gröbner 基都可“消元”，但一个主要给出特定公共零点条件或投影关系，另一个为理想提供系统的计算基底。把二者与 CAD 混称，会丢失复数／实数、等式／不等式和理想／公式三类区别。

### 3.7 初等不等式、非负性与平方和

- **经典不等式是条件网络**：AM–GM 需要非负条件，Cauchy–Schwarz 可在内积结构中出现，Hölder、Minkowski、Jensen 各有指数、符号、凸性或测度条件。等号条件和定义域不是附属装饰。
- **有限代数不等式可形式化**：给定有限变量和有理系数多项式，诸如 $\forall x\,(P(x)\geq0)$ 或带半代数约束的蕴涵可写为 RCF 句子。自然数 $n$ 任意的统一不等式族则需要归纳、对称性或其他元理论组织。
- **Hilbert 第十七问题与 Artin**：在其定义域内处处非负的实有理函数可表示为有理函数平方和，Artin 的解答与实闭域理论密切相关。它不是说每个非负多项式都是多项式平方和。
- **Motzkin 反例的意义**：全局非负多项式未必有多项式平方和证书。因此“配方失败”不等于“非负性失败”，反之“数值非负”也不等于存在精确证书。
- **Positivstellensätze 与优化**：Schmüdgen、Putinar 等后续结果在明确紧性和 Archimedean 条件下提供正性证书框架，并连接半定规划与矩方法。省略假设就说“正多项式都可平方和表示”是严重误述。

### 3.8 实闭域与 Tarski–Seidenberg 闭合

实闭域可按“有序域、每个正元素有平方根、每个奇次多项式有根”等代数条件刻画。实数域 $\mathbb R$ 是实闭域，但还存在非阿基米德实闭域；因此 RCF 的一阶完备性不是范畴性，也不是对标准实数全部二阶性质的捕捉。

技术链条可概括为：

> 有限多项式等式与不等式 → 有序域一阶公式 → 量词消去 → 无量词公式 → 对句子的真假判定。

这里有五个彼此独立的成果：

1. **量词消去**：每个一阶公式等价于同理论中的无量词公式，带自由变量时通常得到参数空间上的半代数条件。
2. **完备性**：每个不含自由变量的句子或其否定由 RCF 推出，所有实闭域满足相同的一阶句子。
3. **可判定性**：存在统一算法，对输入的每个有限 RCF 句子在有限步内给出真假。
4. **投影闭性**：实半代数集的投影仍为半代数集，这是几何形式的 Tarski–Seidenberg 内容。
5. **算法发展**：Tarski、Seidenberg、Cohen、Collins、虚拟替换和现代实代数算法在复杂性与可实现性上并不等价。

## 4. 代表形式理论对照

| 理论或结构 | 语言与核心性质 | 判定状态 | 对 C2 边界的意义 |
|---|---|---|---|
| RCF | 有序域语言；实闭性、量词消去、o-minimal 的核心范例 | 完备、可判定；非范畴 | C2 的 L3 直接依据，处理实多项式等式、不等式与量词 |
| $\mathrm{ACF}_0$／$\mathrm{ACF}_p$ | 域语言；代数闭且固定特征 | 各理论完备、可判定并有量词消去 | 处理复数或其他代数闭域的构造集投影，不直接处理实数顺序 |
| $\mathbb R$ 的纯域语言 | 不加 $<$ 时，非负性可由平方存在定义，顺序仍可恢复 | 与实闭域核心判定传统相连 | “忘记写 $<$”不必然失去实顺序，但加入新函数则是另一理论 |
| $\mathbb Z$ 的环理论 | 整数对象、加法乘法；可解释足够算术 | 完整一阶理论不可判定；存在 fragment 由 DPRM 否定通用算法 | 整数丢番图问题不能送入 RCF 判定器，主归 C0 |
| $\mathbb Q$ 的域理论 | Julia Robinson 可一阶定义 $\mathbb Z$ | 完整一阶理论不可判定 | 有理数域不享有 RCF 式闭合 |
| $\mathbb Q$ 的存在理论 | 只问整系数多项式系统是否有有理解 | 2026 年出现否定解答与独立丢番图定义预印本，见状态卡 | 旧教材“仍开放”的句子必须带版本日期，不能当作永久定义 |
| 加指数、正弦或其他函数的实数理论 | 在 RCF 语言外加入函数符号及相应公理 | 各扩展的模型论和判定状态不同，不能由 RCF 自动推出 | 含超越函数的“初等式”不自动属于 Tarski 初等代数 |
| 二阶实数或带任意集合量词的理论 | 可表达完备戴德金性、任意子集等 | 超出 RCF 一阶完备可判定结论 | 能刻画标准实数更多性质，不等于保留同样算法性质 |

RCF 的输入还需要有限表示。通常使用有理系数或精确代数系数；“任意给定一个实数”若没有可计算表示，就不能凭空成为算法输入。这里的限制不是 RCF 定理失败，而是算法模型必须先说清数据编码。

## 5. 算法谱系与任务分工

| 路线 | 输入与输出 | 优势 | 必须保留的限制 |
|---|---|---|---|
| Euclid 算法与 Sturm 序列 | 一元精确多项式；gcd、重根信息、实根计数与隔离 | 理论清楚、可精确认证、适合代数数计算 | 系数增长和重根情形需管理；多元系统不能简单照搬 |
| 因式分解算法 | 有理、代数或有限域系数多项式 | 揭示结构、降低问题、支持 Galois 与符号积分 | 不同系数域算法不同；不可约分解不等于实根隔离 |
| 结果式与消元 | 少量多项式、公共根和投影 | 封闭公式明确、便于理论和低维计算 | 中间表达式膨胀、参数退化与重根需处理 |
| Gröbner 基 | 多项式理想和单项序 | 理想计算、标准形、消元、零维系统 | 不自动处理实顺序；最坏成本、基大小和排序敏感性须登记 |
| 吴氏特征列与三角化 | 多项式组、变元序、非退化条件 | 适合三角化、几何机器证明和结构分解 | 与 Gröbner 基不同；饱和、分支、实解与不等式需另处理 |
| Tarski／Seidenberg／Cohen | RCF 一阶公式 | 奠定通用判定与不同算法路线 | 历史重要性不等于当前软件的最佳默认选择 |
| Collins CAD | 实多项式公式和投影结构 | 通用量词消去、半代数描述、实解分类 | 最坏情形可对变量数出现双指数级爆炸；实现需大量改进 |
| 虚拟替换与特殊片段 | 线性、二次或满足特定次数条件的实公式 | 在适当片段中高效，适合 SMT 与应用 | 不是无条件替代全次数 CAD；量词块和次数限制要保留 |
| 数值求根与线性代数 | 浮点或高精度输入，近似根、分解和解 | 大规模实践高效、软件生态成熟 | 收敛、舍入、条件数和认证需另行证明；数值残差小不等于根存在证书 |
| 认证数值与区间算法 | 区间、误差界、精确谓词与数值搜索结合 | 兼顾速度和证明，可认证隔离或排除 | 实现复杂，最坏情形仍需回退到精确或更高精度计算 |
| 平方和与半定规划 | 非负性、优化和证书 | 连接凸优化、实代数几何和可检验证书 | 松弛可能不精确；紧性、Archimedean 条件及数值证书有理化不可省略 |

选择算法时，先按“复数理想问题／实半代数问题／整数问题／数值近似”分类，再谈软件。把所有任务都交给同一个“解方程”按钮，是工具使用上的范畴错误。

## 6. 问题状态图谱：六栏而非一句“已闭合”

| 状态 | 代表问题 | 正确结论 |
|---|---|---|
| RCF 内统一可判定 | 有限实多项式等式、不等式和任意有限一阶量词组合 | Tarski 给出通用判定，后续算法改善不同输入类；不承诺短公式或实用时间 |
| ACF 内可判定 | 复数域中多项式构造集、公共零点存在等一阶问题 | 固定特征 ACF 有量词消去和可判定性；实根和顺序须另用实理论 |
| 指定表达类下不可解 | 一般五次及以上方程的根式公式 | Abel–Ruffini 否定通用根式公式，Galois 给出给定方程的群判据；不否定根存在或其他算法 |
| 已证明逻辑不可判定 | 整数丢番图通用判定、整数和有理数完整一阶理论 | DPRM、Julia Robinson 等给出否定结果；与 RCF 可判定完全不冲突 |
| 计算困难而非不可判定 | 通用实量词消去、巨大 Gröbner 基、精确因式分解的病态实例 | 算法存在但时间、空间或输出可不可行；须以复杂性和输入参数陈述 |
| 公开问题或语言外问题 | 一般逆 Galois、二维 Jacobian、代数复杂性、任意函数与集合命题 | 不由 RCF 的 L3 自动解决；逐项记录论域、参数和状态日期 |

### 6.1 2026 年 Jacobian 猜想状态卡

- **经典问题**：若多项式映射 $F:\mathbb C^n\to\mathbb C^n$ 的 Jacobian 行列式为非零常数，是否必有多项式逆？
- **2026 年变化**：Gao 的修订预印本记录，Alpöge 于 7 月 19 日公布三维反例，Gallagher 随后给出一族构造，Speyer 提出 tangent-sweep 几何解释，Tao 发表解析文章；Gao 进一步构造所有维数 $n>2$ 的反例并给出非等价结果。
- **精确核验**：Gao v2 声明所有相关恒等式均用精确有理数运算核验，并附自包含脚本与版本信息。这属于精确计算证书和作者公开的可复核材料，不是浮点实验。
- **当前结论**：按 2026-12-03 的公开预印本与专家解析，三维及更高维已有明确反例；**二维 Jacobian 猜想仍开放**。
- **证据级别**：反例、几何解释、独立或半独立复核、AI 辅助声明和正式期刊状态应分栏保存。本包引用预印本，不把“公开且可核查”改写为“已经完成正式期刊终审”。
- **与 RCF／ACF 的关系**：即使某个固定维数、固定次数的映射条件可代数化，对所有维数、所有次数统一求结构结论也不是一句 RCF 判定即可完成；反例构造还使用几何与等价分类思想。

### 6.2 2026 年有理数域 Hilbert 第十问题状态卡

- **经典背景**：DPRM 已否定整数上的通用丢番图判定；Julia Robinson 1949 年证明 $\mathbb Z$ 可在 $\mathbb Q$ 中一阶定义，因此 $\mathbb Q$ 的完整一阶理论不可判定。这两者长期以来都不同于“纯存在的有理解判定”。
- **2026 年 10 月**：OpenAI 发布《Hilbert’s tenth problem over the rational numbers》手稿，声称否定解答，并使用另文宣布的 $2$-converse 与 $2$-adic Fontaine–Mazur 结果。
- **2026 年 11 月独立路线**：Bhargava—Burungale 的 arXiv:2611.16130v2 证明 $\mathbb Z$ 是 $\mathbb Q$ 的丢番图子集，从而把整数不可判定性归约到有理解判定；其引论明确说明不依赖 OpenAI 所宣布的上述两项结果。
- **当前登记**：旧句“$\mathbb Q$ 上 Hilbert 第十问题仍开放”已不适合作为无条件现状。本包写为：**2026 年已出现否定解答及独立预印本证明，结论按预印本证据级别登记，正式出版与持续复核状态另行追踪。**
- **不再误推**：这一变化不意味着每一个具体多项式的有理解都已实际求出，也不意味着所有代数簇上的弱逼近、局部—整体原则或高度界问题随之解决。

### 6.3 一般逆 Galois 与 $M_{23}$ 状态卡

- **一般问题**：每个有限群是否都是 $\mathbb Q$ 上某个 Galois 扩张的 Galois 群？截至本快照，一般形式仍开放。
- **2026 年特例**：Huang—Jackson—Lee—Poonen—Pries—Zhang 的 arXiv:2608.08538v2（2026-10-07）给出 $M_{23}$ 的显式实现，从而补齐 26 个散在有限单群；论文含数值 Belyi 图计算及后续精确证明的组合。
- **不可混写**：所有散在单群得到实现，不等于所有有限群得到实现；一个群的显式多项式证书，也不等于一般分类定理。
- **与 Abel–Ruffini 的关系**：可解群判据分析给定多项式，逆 Galois 构造指定群的扩张；两者同属 Galois 理论，却不是同一个问题方向。

## 7. 接轨区

| 接轨方向 | 从 C2 出发的桥梁 | 为什么不能直接吞并 |
|---|---|---|
| C0 初等算术 | 整系数多项式、整数解、有理数解、DPRM、算术可定义性 | 论域和元数学性质不同，RCF 判定不能替代整数理论 |
| C1 欧氏几何 | 坐标化、可构造数、Wantzel、几何机器证明、实闭域 | 几何公理和图形语义不是多项式算法的同义语 |
| C3 三角学 | 有理参数化、单位圆、代数恒等式、特殊角的代数数 | 含一般三角函数、周期和无穷多时不能无条件多项式化 |
| C4 平面解析几何 | 曲线方程、圆锥曲线、消元、结果式与交点 | 几何对象、射影条件和实图象需要额外结构 |
| 抽象代数与 Galois 理论 | 域扩张、分裂域、可解群、有限群实现 | 已明显超出中学工具，但负责裁决根式可解性 |
| 交换代数与代数几何 | 多项式理想、Hilbert 基定理、Nullstellensatz、Gröbner 基 | 理想、概形与几何分类不是初等恒等变形的简单延长 |
| 实代数几何 | 实闭域、半代数集、正性、CAD、Positivstellensätze | 有独立拓扑、代数与算法理论，不能只视为不等式技巧 |
| 代数数论 | 代数整数、数域、Galois 表示、有理点和椭圆曲线 | 有理数解与高维算术几何需要远多于 RCF 的工具 |
| 计算代数与形式化 | 精确算法、证明助手、SMT、代数数实现 | 正确性依赖表示、公理和实现验证，不能只看输出答案 |
| 数值分析与优化 | 求根、条件数、区间算法、半定规划、平方和松弛 | 近似稳定与精确存在是不同目标，证书需单独建立 |

## 8. 证据与更新规则

1. **原始命题优先**：定理陈述尽量回到原论文或标准专著，史学归属再用权威史学研究交叉核对。
2. **原作年与出版年分开**：Abel 1824／1826、Galois 手稿与 1846 刊布、Tarski 1930 年代结果与 1948／1951 文本不得合并为一个模糊年份。
3. **固定实例与无穷族分开**：一个具体反例可用精确计算核验，无穷维数或任意次数的一般定理需要一般证明，不能以有限脚本替代。
4. **预印本状态单列**：记录 arXiv 编号、版本和日期；正式期刊、专家解析、作者核验与独立复算分别标注。
5. **AI 参与不作一元判定**：既不因 AI 参与自动否定，也不因输出精确或附带脚本自动接受；检查对象仍是命题、证明、假设、证书和独立可复核性。
6. **开放问题必须带快照日期**：2026 年 Jacobian、$\mathbb Q$ 上 Hilbert 第十问题和 $M_{23}$ 均说明旧综述可能迅速过时。
7. **本包不改登记册**：所有校正只作为 C2 前辈工作档案中的建议，等待项目统一审核。

---

# English Version

## 0. Overview of the Territory

C2 cannot be covered by a school outline reading “integral expressions—rational expressions—radicals—equations—inequalities.” At least four nested but nonidentical layers are required:

1. **Objects and methods**: symbolic calculation, identities, factorization, equations and systems, polynomial roots, symmetric functions, determinants, inequalities, real-root isolation and elimination.
2. **Structures and history**: algorithmic texts from several regions, cubic and quartic equations, complex numbers and notation, the fundamental theorem of algebra, field extensions, Galois groups, solvable groups and radical solvability.
3. **Foundations and formalization**: first-order theories of ordered fields, real closed fields, algebraically closed fields, the integer ring and rational field; quantifier elimination, completeness, decidability, undecidability and differences among models.
4. **Algorithms and applications**: exact symbolic computation, resultants, Gröbner bases, characteristic sets, cylindrical algebraic decomposition, virtual substitution, certified numerical algorithms, algebraic complexity and optimization certificates.

The label “C2 = L3” refers to a specified formal theory in the third layer. The first layer continues to generate problems, the second remains connected to active research, and the fourth retains complexity and implementation challenges. Compressing all four into “elementary algebra is finished” would misread the history, Galois theory and Tarski's theorem alike.

## 1. Objects and Criteria

### 1.1 The Project's Boundary of Objects

| Area | Typical objects or questions | Position in C2 |
|---|---|---|
| Symbols and identities | letters, parameters, algebraic expressions, expansion, completing the square, factorization, partial fractions and radical simplification | Core C2; domains and equivalence conditions must be stated |
| Single equations and systems | linear, quadratic, cubic, quartic and higher polynomial equations, rational and radical equations, linear and nonlinear systems | Core C2; complex, real, integer and rational solutions are registered separately |
| Polynomial structure | degree, leading coefficient, divisibility, gcd, irreducibility, repeated roots, symmetric functions and discriminants | Core C2, with junctions to commutative algebra and algebraic number theory |
| Inequalities and sign conditions | univariate and multivariate polynomial inequalities, absolute values, positivity, semialgebraic sets and classical inequalities | Core C2; general functional inequalities and variational problems belong to analysis or optimization |
| Elimination and constructibility | substitution, linear elimination, resultants, discriminants, Gröbner elimination, characteristic sets and real quantifier elimination | Methodological and algorithmic core of C2 |
| Numbers and roots | rationals, algebraic numbers, real and complex roots, radicals and expressions in special functions | Algebraic numbers and radicals are central; transcendence and special-function theories are junctions |
| Elementary linear algebra | linear systems, determinants, rank, inverse matrices, Cramer's rule and basic algebra of linear transformations | A crossing with university linear algebra; eigenvalues and spectral theory are not absorbed wholesale |
| Diophantine and congruence problems | integer solutions, rational solutions, congruences and arithmetic functions | Primarily C0; used here to delimit RCF |

“Containing letters and polynomials” is not sufficient for inclusion in C2's logical closure. One must also ask over which field or ring the variables range, whether the statement is expressible in the specified first-order language, and whether the task is root existence, radical expression, real-root counting, exact certification or numerical approximation.

### 1.2 Four Senses of “Elementary”

- **Curricular elementary**: school or introductory university algebra without calculus prerequisites.
- **Elementary form of expression**: an answer written with finitely many field operations, comparisons, radicals or specified special functions. Changing the permitted operations changes the meaning of “solvable.”
- **Tarski's first-order elementary**: algebraic statements expressed by finite first-order formulas in a specified language such as RCF. Here *elementary* is a logical term and says nothing about easiness.
- **The charter's tool criterion**: elementary proofs do not rely on limits, topological axioms, infinitary constructions beyond induction or abstract structures. This archival package may nevertheless register adjudications that use higher tools.

These senses overlap but cannot replace one another. Galois theory answers classical equation questions through groups and fields while belonging to a higher junction. Tarski's algorithm may decide a very long real-algebraic sentence without supplying any short formula.

### 1.3 Six Questions for Every Registration

1. **What is the universe**: $\mathbb Z$, $\mathbb Q$, $\mathbb R$, $\mathbb C$, a general field, a real closed field or a finite field?
2. **What is the language**: only $0,1,+,-,\times,=,<$, or also an integer predicate, exponential function, arbitrary constants or set quantifiers?
3. **Where is finiteness located**: are the formula and system finite, is the number of variables part of the input, or is an infinite family parametrized by natural numbers under discussion?
4. **What counts as a solution**: existence, exact radicals, an algebraic-number representation, an isolating interval, an approximation, a parametric solution or a readable proof?
5. **What is the evidence**: a general proof, exact computational certificate, formal verification, numerical experiment, preprint or journal article?
6. **What is the cost**: are worst case, typical performance, output size, conditioning, coefficient bit length and software implementation reported separately?

## 2. Chronology of Prior Work

| Period | Person or text | Contribution and position in C2 |
|---|---|---|
| c. 1800 BCE | Old Babylonian mathematical tablets | Procedural treatments of quadratic-type and linear problems. Read them in their rhetorical, metrological and problem contexts rather than projecting modern formulas onto the texts |
| c. 1650 BCE | Rhind papyrus and other Egyptian texts | Linear problems, false position and unit-fraction computation. Primarily a C0 crossing and an example of algorithmic expression without modern notation |
| c. 300 BCE | Euclid, *Elements*, especially Books II, V and X | Geometric treatment of algebraic relations, ratio and incommensurability. “Geometric algebra” is a modern interpretive label, not the author's own name for a syllabus |
| c. third century CE | Diophantus, *Arithmetica* | Syncopated notation and determinate or indeterminate problems. Integer and rational solutions lead chiefly to C0 and algebraic number theory, not to the whole of modern polynomial theory |
| Early imperial compilation; commentary of 263 | *Nine Chapters* and Liu Hui | “Rectangular Arrays” handles linear systems through counting-board arrays and positive–negative rules; root extraction and numerical algorithms form an independent tradition. The historical term cannot simply be identified with every modern sense of *equation* |
| 628; twelfth century | Brahmagupta; Bhaskara II and others | Major Indian traditions concerning negatives, zero, quadratics and algebraic calculation. Claims of priority require itemized evidence rather than a blanket “first” |
| c. 820 | al-Khwarizmi | Classification of linear and quadratic equations with positive terms, organized by restoration, balancing and geometric argument; the original does not use modern letter formulas |
| Ninth–fourteenth centuries | al-Karaji, Khayyam, Sharaf al-Din al-Tusi and others | Polynomial calculation, classification of cubics, geometric intersections and numerical methods. Arabic algebra was not merely a relay preserving Greek texts |
| 1247; 1248; 1303 | Qin Jiushao; Li Ye; Zhu Shijie | Higher-degree numerical equations in the *Mathematical Treatise in Nine Sections*, the celestial-element method in *Sea Mirror of Circle Measurements*, and several-unknown representation and elimination in *Jade Mirror of the Four Unknowns* |
| 1515–1545 | del Ferro, Tartaglia, Cardano and Ferrari | Publication and systematization of radical solutions of cubics and quartics. Priority is complicated, and Cardano the publisher was not the sole discoverer of every method |
| 1572／1579 | Bombelli, *L'Algebra* | Complex-number calculation and treatment of real roots of cubics requiring complex intermediates, advancing understanding of the *casus irreducibilis* |
| 1591 | Viète, *In artem analyticem isagoge* | Systematic letters for known and unknown quantities, promoting general symbolic algebra and the structural study of equations |
| 1629; 1637 | Girard; Descartes | Root–coefficient relations, ideas about the number of roots, modern exponent notation, coordinatization and the rule of signs. Statement and proof history of the fundamental theorem must be staged |
| 1683; 1693; 1750 | Seki; Leibniz; Cramer | Early determinant ideas and determinant expressions for linear systems. Modern matrix notation must not be projected unchanged into seventeenth-century texts |
| 1770–1771 | Lagrange | *Réflexions sur la résolution algébrique des équations* systematized resolvents and permutations of roots, directly preparing the group-theoretic turn |
| 1799; 1813 | Ruffini | Attempts to prove radical unsolvability of the general quintic. The arguments had gaps but contained important permutation ideas; they should not be dismissed as worthless error |
| 1799 and afterward | Gauss | A proof of the fundamental theorem and several later returns to it. Modern scholarship distinguishes contemporary arguments from later rigorization rather than repeating a slogan of unique first rigor |
| 1824; 1826 | Abel | A published proof of the general quintic's radical unsolvability followed by a fuller account. The result concerns general radical formulas, not the existence of roots of every quintic |
| 1829; 1835 | Sturm | Announcement and full publication of real-root counting, using sign variations in a Euclidean remainder sequence to count distinct real roots in an interval |
| 1830–1832; 1846 | Galois; publication by Liouville | Galois' manuscripts developed a group criterion for radical solvability; Liouville published the mathematical works in 1846. The history cannot be reduced to “1832” |
| Mid-nineteenth century | Sylvester, Cayley, Cauchy and others | Systematization of resultants, determinants, matrices and elimination. Modern linear-algebraic terminology and notation emerged through later reorganization |
| From 1858 | Hermite and others | Expressions for the general quintic through elliptic modular and related functions, showing that absence of a radical formula does not exclude expression in other function classes |
| 1821; 1859–1906 | Cauchy, Bunyakovsky, Schwarz, Hölder, Minkowski, Jensen and others | Formation of the classical inequality corpus. Attribution dates and finite-sum or integral forms must be distinguished by source |
| 1888; 1900; 1927 | Hilbert; Artin | Hilbert's work on nonnegative forms and the seventeenth problem, solved by Artin in 1927 through sums of squares; major impulses for real closed fields and real algebraic geometry |
| 1890; 1893 | Hilbert | The basis theorem and Nullstellensatz as hinges between polynomial ideals and algebraic geometry. These are higher junctions, not synonyms for elementary manipulation |
| 1930–1931; 1948; 1951 | Tarski | Early announcements on definable sets and decision results, followed by the RAND report and revised decision method for elementary algebra and geometry. The dates mark different texts |
| 1930s–1950s | Ritt | Differential algebra and characteristic-set ideas supplied foundations for polynomial triangularization and Wu's later mechanical methods; scope must be stated case by case |
| 1926–1927; 1954 | Artin–Schreier; Seidenberg | The algebraic theory of real closed fields joined with a new decision method for elementary algebra, forming the Tarski–Seidenberg tradition |
| 1949 | Julia Robinson | A first-order definition of the integers in the rational field, hence undecidability of its full first-order theory—a sharp contrast with RCF |
| 1961; 1970 | Davis–Putnam–Robinson; Matiyasevich | Exponential Diophantine results and the final DPRM theorem gave a negative solution to Hilbert's tenth problem over the integers, on the C0–C2 metamathematical boundary |
| 1965; 2006 | Buchberger; English translation | The dissertation established the Gröbner-basis algorithm; the 2006 translation facilitates consultation of the original formulation. Ideal membership, elimination and normal forms became systematic |
| 1967 | Motzkin | A classical nonnegative polynomial that is not a sum of squares of polynomials, blocking a weakened misstatement of Artin's rational-function theorem |
| 1969 | Paul J. Cohen | A new real-closed-field decision algorithm. “Practical” must be assessed relative to earlier methods, input size and later CAD analysis |
| 1975 | George E. Collins | Cylindrical algebraic decomposition as a route to real-closed-field quantifier elimination and a foundational algorithm of computer real algebra |
| 1977–1978 and afterward | Wu Wen-Tsun | Ritt characteristic sets, triangularization and pseudo-division applied to geometric theorems and polynomial systems, distinct from but comparable with Gröbner bases |
| 1982 | Lenstra–Lenstra–Lovász | LLL lattice reduction and factorization of rational polynomials brought lattice methods into computer algebra. Polynomial-time theory and practical implementation require separate assessment |
| 1988; 1992 | van den Dries; Renegar and others | Systematic historical and modern complexity analyses of real elimination, with general decision and special input classes developing in different directions |
| 1990s | Weispfenning, Loos, Brown and others | Virtual substitution, linear and low-degree real quantifier elimination, and CAD improvements showed the importance of special structure |
| 1993 | Mishra; Becker–Weispfenning | *Algorithmic Algebra* and *Gröbner Bases* systematized computer-algebra algorithms, ideals and elimination |
| 1998; 2006 | Bochnak–Coste–Roy; Basu–Pollack–Roy | Standard monographs on the theory and algorithms of real algebraic geometry, connecting semialgebraic sets, quantifier elimination, topology and complexity |
| 2017 | Thomas Sturm | A survey of real quantifier elimination, decision, satisfiability and applications, useful for distinguishing CAD, virtual substitution and modern implementations |
| 2026 | OpenAI; Bhargava–Burungale and others | A negative answer to Hilbert's tenth problem over $\mathbb Q$ and an independent preprint giving a Diophantine definition of $\mathbb Z$ in $\mathbb Q$. Registered by current preprint status rather than the obsolete unqualified “open” |
| 2026 | Huang–Jackson–Lee–Poonen–Pries–Zhang | A preprint realizing $M_{23}$ over $\mathbb Q$, completing the 26 sporadic simple groups. This important special case does not solve the general inverse Galois problem |
| 2026 | Alpöge, Gallagher, Speyer, Gao, Tao and others | Public counterexamples in dimension three, higher-dimensional constructions, geometric explanations and exact-arithmetic certificates for the Jacobian conjecture. Dimension two remains open; evidence is versioned |

## 3. Map of Core Results

### 3.1 Symbols, Identities and Equivalent Transformations

- **Identities differ from conditional equations**: $(x+y)^2=x^2+2xy+y^2$ is an identity in commutative rings, whereas $x^2=4$ is a conditional equation. Informal teaching may call both “equations,” but formal registration distinguishes universal identity from existential solution.
- **The domain belongs to the proposition**: cancelling $x-1$, rationalizing a denominator, simplifying an even radical, or making a logarithmic or trigonometric substitution may change admissible values. Equivalence, one-way implication and checks for extraneous roots are not interchangeable.
- **Parameters and unknowns can exchange roles**: Viète's notation made general coefficients objects of study. A formula may universally quantify parameters and existentially quantify roots, or it may split parameter space into cases; these are different algorithmic tasks.
- **There is no unique normal form**: expanded, factored, partial-fraction, Gröbner and triangular forms serve different aims. “Simplest” must be defined relative to a goal, ordering and coefficient domain.
- **Proving identities differs from solving equations**: expansion and comparison can prove an identity in a fixed polynomial ring; finding all real solutions involves signs and order. Facility in simplification is not a universal decision procedure.

### 3.2 Polynomials, Roots and Coefficients

- **Division with remainder and the factor theorem**: in a univariate polynomial ring over a field, division with remainder yields the remainder and factor theorems and the Euclidean algorithm. Gcd, coprimality, repeated-root detection and squarefree factorization thereby enter exact computation.
- **The fundamental theorem of algebra**: every nonconstant complex polynomial has a root in $\mathbb C$ and consequently splits into linear factors over an algebraic closure. It supplies neither a radical formula nor a direct count of real roots.
- **Vieta and symmetric functions**: sums, products and elementary symmetric polynomials of roots are read from coefficients. Under appropriate characteristic hypotheses, symmetric polynomials are polynomial expressions in the elementary ones, and Newton's identities connect power sums with elementary symmetric functions.
- **Discriminants and repeated roots**: under the usual characteristic-zero and nonzero-leading-coefficient hypotheses, vanishing discriminant corresponds to a repeated root. Its sign gives additional low-degree information but is not a complete real-root classifier in general higher degree.
- **Irreducibility differs from absence of roots**: having no root over a field does not always imply irreducibility; quadratic, cubic and higher-degree cases must be distinguished, and irreducibility may change after a field extension. Factorization over integers, fields and finite coefficient rings presents different problems.
- **Exact representation of algebraic numbers**: an algebraic number may be represented by its minimal polynomial together with an isolating interval or a precise root-indexing convention. “That root of $x^5-x-1=0$” is ambiguous without an interval, ordering or further sign conditions.

### 3.3 Cubics, Quartics and Complex Numbers

- **Depression and resolvents**: removing the next-highest term gives a depressed cubic or quartic, after which substitutions and resolvents reduce the problem. The modern displayed formula results from long reorganization and should not be ascribed verbatim to one sixteenth-century author.
- **Radical formulas for cubics and quartics**: general cubics and quartics are solvable by field operations and radicals, with quartics commonly passing through a cubic resolvent. Parameter branches and choices of roots matter; blind substitution can select incorrect branches.
- **The historical force of the *casus irreducibilis***: a real cubic with three distinct real roots may require nonreal complex intermediates in the classical radical route. Bombelli's calculations show that complex numbers entered algorithms for expressing real roots themselves, not merely an artificial solution of $x^2+1=0$.
- **Complex and real roots are different tasks**: Cardano–Bombelli addresses radical expression, the fundamental theorem complex existence, Sturm real-root counting and Galois radical solvability. None substitutes for the others.
- **A usable formula need not be numerically robust**: higher-degree formulas can be long, branch-sensitive and unstable. Practical systems commonly use factorization, algebraic-number representation, isolation or numerical iteration rather than treating Cardano's formula as the uniquely correct algorithm.

### 3.4 Abel–Ruffini–Galois: the Precise Negative Result

The negative statement is: **for the general equation of degree $n\geq5$, there is no single solution formula, valid for all parameters, built only from its general coefficients, field operations and finitely many radicals.** Four qualifications matter: general equations, permitted operations, one uniform formula and the degree range.

| Misstatement | Correction |
|---|---|
| “A quintic has no roots” | The fundamental theorem gives complex roots; the negative result concerns general radical formulas |
| “No quintic is solvable by radicals” | Reducible, cyclotomic and many special quintics are solvable by radicals |
| “An equation with Galois group $S_5$ has no roots” | Its roots exist, can be isolated and approximated; they simply cannot be expressed by radicals in the stipulated sense |
| “Abel already supplied the solvable-group criterion for every equation” | Abel's central result was the general negative theorem; the group-structural criterion for a given equation belongs to Galois' route |
| “Galois publicly published the complete modern theory in 1832” | The key texts were manuscripts published by Liouville in 1846, and the modern field-theoretic formulation was reorganized by successors |
| “Using other functions violates the theorem” | Elliptic modular functions, hypergeometric functions and algorithmic representations are not the forbidden radical formulas |

In the standard characteristic-zero setting, a given polynomial is solvable by radicals if and only if its Galois group is solvable. The general degree-$n$ equation has Galois group $S_n$, which is unsolvable for $n\geq5$, yielding the general result. This turns formula-hunting into group-and-field computation, but supplies neither shortest computation, optimal numerical algorithm nor every possible special-function expression.

The inverse Galois problem asks whether every finite group occurs as the Galois group of a finite Galois extension of $\mathbb Q$. Its direction is opposite to deciding radical solvability of a given equation: it constructs an extension with prescribed symmetry rather than analyzing a given one. The 2026 $M_{23}$ preprint completes the sporadic simple-group list but leaves the general problem open.

### 3.5 Real-Root Counting, Isolation and Sign Conditions

- **Descartes' rule of signs**: coefficient sign variations give an upper bound, with multiplicity and parity information, for positive roots. It is not an exact real-root formula in every case.
- **Sturm's theorem**: a remainder sequence constructed from a polynomial and its derivative compares sign variations at interval endpoints to count distinct real roots in the open interval. Endpoint roots and multiplicities must be treated; “distinct roots” must not be misread as “total multiplicity.”
- **Bounds and isolation**: one first bounds all real roots and then refines intervals until each contains exactly one root, yielding exact real-root representations. Rational endpoints and sign tests can eliminate floating-point uncertainty.
- **Multiplicity and perturbation**: repeated and nearly repeated roots create numerical conditioning problems, while exact Sturm methods, squarefree factorization and rational arithmetic can still handle the corresponding symbolic questions. Exactness and numerical stability are different properties.
- **Semialgebraic sets**: finitely many polynomial equalities and strict or nonstrict inequalities define real semialgebraic sets. RCF quantifier elimination corresponds to preservation of semialgebraic definability under projection, one geometric meaning of the Tarski–Seidenberg principle.

### 3.6 Elimination, Resultants, Linear Systems and Polynomial Ideals

| Tool | Core object | What it yields | Principal limitation |
|---|---|---|---|
| Substitution and linear elimination | linear systems | solutions, rank, consistency and parametric cases | zero or parametric pivots require cases; floating-point pivots also raise stability issues |
| Determinants and Cramer's rule | square matrices and linear systems | invertibility tests and closed expressions | high expressive value but not generally the best large-scale algorithm |
| Resultants | two or more polynomials | common-root conditions, variable elimination and projection | leading-coefficient degeneration, multiplicities and specialization require care; multivariate generalizations are more complex |
| Discriminants | a polynomial and its derivative | repeated-root and certain branching conditions | not a complete real-root classifier and not a root-location algorithm |
| Gröbner bases | a polynomial ideal and monomial order | ideal membership, normal forms, elimination, dimension and zero-dimensional structure | order- and coefficient-dependent; real sign conditions require real-algebraic tools |
| Characteristic sets and Wu triangularization | polynomial systems and variable orders | triangularization, pseudo-division, nondegenerate branches and mechanical proving | order and inequalities need additions; saturation, reducibility and branch conditions cannot be omitted |
| CAD／real quantifier elimination | real polynomial formulas | sign-invariant cells, projections and quantifier-free formulas | high general cost, with potentially explosive cell counts and output |

Resultants and Gröbner bases both “eliminate,” but the former principally yield particular common-zero or projection conditions, while the latter provide systematic computational bases for ideals. Conflating either with CAD erases the distinctions between complex and real, equalities and inequalities, and ideals and formulas.

### 3.7 Elementary Inequalities, Nonnegativity and Sums of Squares

- **Classical inequalities form a conditional network**: AM–GM requires nonnegativity, Cauchy–Schwarz has an inner-product formulation, and Hölder, Minkowski and Jensen carry exponent, sign, convexity or measure hypotheses. Equality conditions and domains are integral to the results.
- **Finite algebraic inequalities can be formalized**: for finitely many variables and rational-coefficient polynomials, assertions such as $\forall x\,(P(x)\geq0)$ or implications with semialgebraic hypotheses are RCF sentences. A uniform family with arbitrary natural-number $n$ requires induction, symmetry or another metatheoretic organization.
- **Hilbert's seventeenth problem and Artin**: a real rational function nonnegative wherever defined is a sum of squares of rational functions. Artin's solution is closely connected with real closed fields; it does not assert that every nonnegative polynomial is a sum of squares of polynomials.
- **The point of Motzkin's example**: global nonnegativity need not possess a polynomial sum-of-squares certificate. Failure to complete squares does not refute nonnegativity, and apparent numerical nonnegativity does not supply an exact certificate.
- **Positivstellensätze and optimization**: Schmüdgen, Putinar and later results provide positivity-certificate frameworks under explicit compactness and Archimedean hypotheses, connecting semidefinite programming and moment methods. Omitting these hypotheses to say “positive polynomials are sums of squares” is a serious error.

### 3.8 Real Closed Fields and Tarski–Seidenberg Closure

A real closed field can be characterized by algebraic conditions such as being an ordered field in which every positive element has a square root and every odd-degree polynomial has a root. The field $\mathbb R$ is real closed, but non-Archimedean real closed fields also exist. Thus first-order completeness of RCF is neither categoricity nor a capture of every second-order property of standard real numbers.

The technical chain is:

> finite polynomial equalities and inequalities → first-order ordered-field formulas → quantifier elimination → quantifier-free formulas → truth decisions for sentences.

Five related but distinct achievements must be kept apart:

1. **Quantifier elimination**: every first-order formula is equivalent in the theory to a quantifier-free formula; with free variables this commonly gives a semialgebraic condition on parameters.
2. **Completeness**: for every sentence without free variables, either it or its negation follows from RCF, and all real closed fields satisfy the same first-order sentences.
3. **Decidability**: one uniform algorithm decides every finite RCF sentence supplied as input in finitely many steps.
4. **Closure under projection**: a projection of a real semialgebraic set is semialgebraic, a geometric form of Tarski–Seidenberg.
5. **Algorithmic development**: Tarski, Seidenberg, Cohen, Collins, virtual substitution and modern real-algebraic algorithms differ in complexity and implementation.

## 4. Comparison of Representative Formal Theories

| Theory or structure | Language and central properties | Decision status | Significance for the C2 boundary |
|---|---|---|---|
| RCF | ordered-field language; real closure, quantifier elimination and a central o-minimal example | complete and decidable; not categorical | Direct basis of C2's L3 label; handles real polynomial equalities, inequalities and quantifiers |
| $\mathrm{ACF}_0$／$\mathrm{ACF}_p$ | field language; algebraic closure with fixed characteristic | each theory complete, decidable and quantifier-eliminable | Handles constructible projections over $\mathbb C$ or other algebraically closed fields, not real order directly |
| $\mathbb R$ in the pure field language | without a primitive $<$, nonnegativity is definable by existence of a square root, so order can be recovered | connected with the same real-closed decision tradition | Omitting a primitive $<$ need not lose real order, but adding new functions produces another theory |
| Ring theory of $\mathbb Z$ | integer objects with addition and multiplication, interpreting sufficient arithmetic | full first-order theory undecidable; DPRM rules out a general algorithm for the existential Diophantine fragment | Integer Diophantine problems cannot be sent to an RCF decision procedure; primarily C0 |
| Field theory of $\mathbb Q$ | Julia Robinson defined $\mathbb Z$ in first-order terms | full first-order theory undecidable | The rational field has no RCF-style closure |
| Existential theory of $\mathbb Q$ | asks whether systems of integer polynomials have rational solutions | negative answers and independent Diophantine-definition preprints appeared in 2026; see the status card | The older unqualified “open” statement must be versioned by date |
| Real theories with exponentiation, sine or other functions | additional function symbols and axioms beyond RCF | model-theoretic and decision properties vary and do not follow automatically from RCF | An “elementary expression” containing transcendental functions is not automatically Tarski elementary algebra |
| Second-order reals or theories with arbitrary set quantification | can express Dedekind completeness and arbitrary subsets | beyond first-order RCF completeness and decidability | Capturing more properties of standard reals does not preserve the same algorithmic properties |

RCF inputs also require finite representations, normally rational or exact algebraic coefficients. An “arbitrary given real number” without a computable representation cannot simply become algorithmic input. This is not a failure of the RCF theorem; it is a requirement that the data encoding be stated before computation begins.

## 5. Algorithmic Lineages and Division of Labor

| Route | Input and output | Strength | Qualification |
|---|---|---|---|
| Euclidean algorithm and Sturm sequences | exact univariate polynomials; gcd, multiplicity data, real-root counting and isolation | clear theory, exact certification and suitability for algebraic-number computation | coefficient growth and multiplicities require management; multivariate systems cannot simply copy the method |
| Factorization algorithms | polynomials over rational, algebraic or finite fields | reveals structure, reduces problems and supports Galois theory and symbolic integration | algorithms differ by coefficient domain; irreducible factorization is not real-root isolation |
| Resultants and elimination | small polynomial systems, common roots and projections | explicit closed formulas, useful in theory and low dimension | intermediate expression swell, parametric degeneration and multiplicities require care |
| Gröbner bases | polynomial ideals and monomial orders | ideal computation, normal forms, elimination and zero-dimensional systems | does not automatically handle real order; worst-case cost, basis size and order sensitivity must be recorded |
| Wu characteristic sets and triangularization | polynomial systems, variable orders and nondegeneracy conditions | triangularization, geometric mechanical proving and structural decomposition | distinct from Gröbner bases; saturation, branches, real solutions and inequalities need additional treatment |
| Tarski／Seidenberg／Cohen | RCF first-order formulas | foundations of general decision and several algorithmic routes | historical importance does not make each the best current default implementation |
| Collins CAD | real polynomial formulas and projection structure | general quantifier elimination, semialgebraic descriptions and real-solution classification | worst-case behavior can be doubly exponential in the number of variables; practical implementations require many refinements |
| Virtual substitution and special fragments | linear, quadratic or specially degree-bounded real formulas | efficient on suitable fragments and valuable in SMT and applications | not an unconditional replacement for CAD at arbitrary degree; quantifier blocks and degree restrictions remain |
| Numerical roots and linear algebra | floating-point or high-precision inputs, approximate roots, factorizations and solutions | efficient at large practical scales with mature software | convergence, rounding, conditioning and certification require separate argument; small residual is not an existence certificate |
| Certified numerical and interval algorithms | intervals, error bounds, exact predicates and numerical search | combines speed with proof for certified isolation or exclusion | implementation is complex, and worst cases may require exact fallback or higher precision |
| Sums of squares and semidefinite programming | nonnegativity, optimization and certificates | connects convex optimization, real algebraic geometry and checkable certificates | relaxations may be inexact; compactness, Archimedean hypotheses and rationalization of numerical certificates matter |

Choose an algorithm only after classifying the task as a complex ideal problem, a real semialgebraic problem, an integer problem or numerical approximation. Sending every task to one generic “solve” button is a category error.

## 6. Problem-Status Map: Six Columns Rather Than “Closed”

| Status | Representative problems | Correct conclusion |
|---|---|---|
| Uniformly decidable inside RCF | finite real polynomial equalities, inequalities and any finite first-order quantifier combination | Tarski supplies general decidability and later algorithms improve different input classes; neither short formulas nor practical time is promised |
| Decidable inside ACF | first-order questions about constructible sets and common complex zeros | ACF of fixed characteristic admits quantifier elimination and decidability; real roots and order need a real theory |
| Unsolvable in a specified expression class | radical formulas for general equations of degree at least five | Abel–Ruffini rules out the general radical formula and Galois gives a group criterion for a given equation; roots and other algorithms remain |
| Proven logically undecidable | general integer Diophantine decision, full first-order theories of integers and rationals | DPRM and Julia Robinson give negative results, fully compatible with RCF decidability |
| Computationally hard but decidable | general real quantifier elimination, enormous Gröbner bases and ill-conditioned exact factorization instances | algorithms exist while time, space or output may be infeasible; state complexity and input parameters |
| Open or outside the language | general inverse Galois, two-dimensional Jacobian, algebraic complexity, arbitrary functions and set statements | not settled by RCF's L3 label; record universe, parameters and status date item by item |

### 6.1 Status Card: the Jacobian Conjecture in 2026

- **Classical question**: if a polynomial map $F:\mathbb C^n\to\mathbb C^n$ has a nonzero constant Jacobian determinant, must it have a polynomial inverse?
- **The 2026 change**: Gao's revised preprint records Alpöge's July 19 announcement of a three-dimensional counterexample, Gallagher's subsequent family, Speyer's tangent-sweep explanation and Tao's expository article. Gao constructs counterexamples in every dimension $n>2$ and proves non-equivalence results.
- **Exact certification**: Gao v2 states that all relevant identities were checked in exact rational arithmetic and supplies self-contained scripts with version information. This is an exact computational certificate and publicly reproducible author material, not a floating-point experiment.
- **Current conclusion**: according to public preprints and expert exposition available on 2026-12-03, explicit counterexamples exist in dimensions three and higher; **the two-dimensional Jacobian conjecture remains open**.
- **Evidence levels**: counterexamples, geometric explanations, independent or partly independent checking, AI-assistance disclosures and journal status belong in separate columns. This package cites preprints and does not rewrite “public and checkable” as “formal journal review completed.”
- **Relation to RCF／ACF**: even when a fixed dimension and degree give an algebraizable mapping condition, a uniform structural theorem for all dimensions and degrees is not obtained by one RCF invocation. The counterexamples also use geometry and equivalence classification.

### 6.2 Status Card: Hilbert's Tenth Problem over $\mathbb Q$ in 2026

- **Classical background**: DPRM gave a negative answer to general Diophantine decision over the integers. Julia Robinson's 1949 first-order definition of $\mathbb Z$ in $\mathbb Q$ implies undecidability of the full first-order theory of $\mathbb Q$. Both were long distinct from the purely existential question of rational solvability.
- **October 2026**: OpenAI released the manuscript *Hilbert's tenth problem over the rational numbers*, claiming a negative answer and using separately announced $2$-converse and $2$-adic Fontaine–Mazur results.
- **Independent November route**: Bhargava–Burungale's arXiv:2611.16130v2 proves that $\mathbb Z$ is Diophantine in $\mathbb Q$, reducing integer undecidability to rational solvability. Its introduction explicitly states that it does not rely on the two OpenAI announcements just named.
- **Current registration**: the old sentence “Hilbert's tenth problem over $\mathbb Q$ remains open” is no longer suitable as an unqualified current statement. This package writes: **a negative answer and an independent preprint proof appeared in 2026; the conclusion is registered at preprint evidence level, with formal publication and continuing review tracked separately.**
- **What does not follow**: not every concrete polynomial has thereby been solved in practice, nor are weak approximation, local-to-global principles or height-bound questions for arbitrary varieties settled.

### 6.3 Status Card: General Inverse Galois and $M_{23}$

- **General question**: is every finite group the Galois group of a Galois extension of $\mathbb Q$? At this snapshot the general form remains open.
- **A 2026 special case**: Huang–Jackson–Lee–Poonen–Pries–Zhang's arXiv:2608.08538v2 (2026-10-07) gives an explicit realization of $M_{23}$, completing the 26 sporadic finite simple groups. The paper combines numerical Belyi-map computation with subsequent exact proof.
- **Do not conflate**: realizing every sporadic simple group is not realizing every finite group, and an explicit polynomial certificate for one group is not a general classification theorem.
- **Relation to Abel–Ruffini**: the solvable-group criterion analyzes a given polynomial, while inverse Galois constructs an extension with a specified group. They belong to the same theory but run in different directions.

## 7. Junction Zones

| Direction | Bridge from C2 | Why it is not absorbed |
|---|---|---|
| C0 elementary arithmetic | integer polynomials, integer and rational solutions, DPRM and arithmetical definability | different universes and metamathematics; RCF decision cannot replace integer theories |
| C1 Euclidean geometry | coordinates, constructible numbers, Wantzel, geometric mechanical proving and real closed fields | geometric axioms and diagrammatic semantics are not synonyms for polynomial algorithms |
| C3 trigonometry | rational parametrization, the unit circle, algebraic identities and algebraic numbers of special angles | general trigonometric functions, periodicity and infinite processes cannot unconditionally be polynomialized |
| C4 plane analytic geometry | curve equations, conics, elimination, resultants and intersections | geometric objects, projective conditions and real graphs require additional structure |
| Abstract and Galois algebra | field extensions, splitting fields, solvable groups and finite-group realization | well beyond school tools but responsible for adjudicating radical solvability |
| Commutative algebra and algebraic geometry | polynomial ideals, Hilbert basis theorem, Nullstellensatz and Gröbner bases | ideals, schemes and geometric classification are not simple extensions of elementary manipulation |
| Real algebraic geometry | real closed fields, semialgebraic sets, positivity, CAD and Positivstellensätze | has its own topological, algebraic and algorithmic theory, not merely inequality techniques |
| Algebraic number theory | algebraic integers, number fields, Galois representations, rational points and elliptic curves | rational solutions and higher arithmetic geometry require far more than RCF |
| Computational algebra and formalization | exact algorithms, proof assistants, SMT and algebraic-number implementations | correctness depends on representations, axioms and implementation verification, not output alone |
| Numerical analysis and optimization | root-finding, conditioning, interval algorithms, semidefinite programming and sums-of-squares relaxations | approximate stability and exact existence are different goals, and certificates must be established separately |

## 8. Rules of Evidence and Updating

1. **Prefer original statements**: theorem formulations should return to original papers or standard monographs, with historical attribution cross-checked through authoritative scholarship.
2. **Separate composition and publication years**: Abel 1824／1826, Galois' manuscripts versus the 1846 publication, and Tarski's 1930s results versus the 1948／1951 texts must not collapse into one vague date.
3. **Separate fixed instances from infinite families**: a concrete counterexample may be exactly machine-checked, while a general theorem in arbitrary dimension or degree requires a general proof, not a finite script alone.
4. **Version preprints explicitly**: record arXiv identifier, version and date; distinguish journal publication, expert exposition, author verification and independent recomputation.
5. **Do not reduce AI involvement to one verdict**: neither automatic rejection because AI participated nor automatic acceptance because output is exact or scripted. Examine the proposition, proof, hypotheses, certificates and independent reproducibility.
6. **Date every open-problem status**: the 2026 Jacobian, $\mathbb Q$-Hilbert-tenth and $M_{23}$ developments show how quickly older surveys can become obsolete.
7. **This package does not edit the registry**: every correction remains a proposal in the C2 archival record pending unified project review.
