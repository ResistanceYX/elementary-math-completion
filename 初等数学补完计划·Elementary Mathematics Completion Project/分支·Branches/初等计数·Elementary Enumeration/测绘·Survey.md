# 初等计数·Elementary Enumeration：测绘

## 中文版

> **范围**：C5 封闭分支的学术史、教材正典、原始文献、方法地图、现代接口与反边界。
>
> **状态快照**：2026-12-03。
>
> **引用方式**：H、P、T、F、O 编号对应《专著与原始文献·Monographs and Primary Sources》。

### 0. 测绘目的与证据分层

本次测绘回答三个问题：初等计数的哪些内容已经形成稳定教材正典；这些正典如何从多地域历史和原典中形成；为什么这种 L2 闭合并不消灭现代研究困难。它不提供公理体系、完整定理证明、方法讲义或习题库。

| 层级 | 本档中的证据类型 | 可以支持的写法 | 不能越级推出的结论 |
|---|---|---|---|
| A | 已发表原典、期刊定理、正式版本专著 | “该版本证明／收录了……” | 不自动成为“当前最佳”或“最早” |
| B | 专业史学研究、标准教材、综合专著 | “教材正典通常组织为……” | 不替代具体原典和版本核验 |
| C | 作者预印本、在线报告 | “作者在某一版本报告……” | 不写成已经期刊审定的定理 |
| D | 独立有限计算、精确证书、形式化验证材料 | 按其实际内容写“计算得到”或“证书核验” | 不把计算资源不足等同于数学不可能 |
| E | 数值级数分析、模拟与估计 | “数值估计为……” | 不得改写为精确公式或严格界 |

测绘本身也遵守可维护性：期刊年、在线年、预印本版本和快照日期分别记录；无法访问某个页面只形成访问日志，不形成“文献不存在”的数学判断。

### 1. 对象、任务与答案形态

#### 1.1 四种任务不能混写

| 任务 | 典型输出 | 核心正确性条件 | 常见误判 |
|---|---|---|---|
| 计数 | 总数、递推、生成函数、近似值 | 数值或刻画正确，误差条件明确 | 认为总能给出短闭式 |
| 逐项生成 | 对象序列或迭代器 | 无重复、无遗漏、终止规则明确 | 用总数公式代替生成算法 |
| 排名／反排名 | 对象与序号互转 | 与固定全序一致且可逆 | 忽略编号从 0 或 1 开始 |
| 随机生成 | 一个随机对象 | 精确均匀或明确的距离／误差保证 | 把任意随机抽样称为均匀抽样 |

Nijenhuis–Wilf 的算法著作（T12）说明逐项生成、排名和随机选择早已形成独立技术体系。Jerrum–Valiant–Vazirani（F7）进一步说明均匀随机生成与近似计数之间存在经典联系，但这种联系有自归约等条件，不能被概括为“所有计数问题都能靠抽样解决”。

#### 1.2 答案不是一个模子

若 \(a_n\) 表示第 \(n\) 层的对象数，常见答案包括：

- 一个显式公式或有限和；
- 一个带初始条件的递推；
- 一个普通或指数生成函数；
- 一个证明等基数的双射；
- 一个渐近式或增长率；
- 一个精确有限计算、严格上下界或带保证的近似。

这些答案可以互相转化，但并不等价地提供相同信息。生成函数可能给出完整序列的精确编码，却不立即可读出任一项的有效公式；高精度数值可以极好地指导猜想，却不能替代恒等式证明。

### 2. 多地域根系：先分解，再谈优先权

#### 2.1 印度韵律与 Meru-prastāra

印度韵律研究要求计算满足时长或音节约束的排列方式，由此产生与二项式系数、递归列出和 Meru-prastāra 相关的知识。Plofker（H2）和 Wilson–Watkins 文集（H9）提供文本与文化语境，Biggs（H1）提供比较史视角。

测绘采用的谨慎结论是：这里存在重要的组合问题和系数组织方法。要断言某项现代定理，应继续核对梵文文本、年代、数学规则及其证明形式；不能仅凭三角形状相似就把全部后续理论前移，也不能因术语不同而抹去其组合内容。

#### 2.2 中国三角与垛积传统

贾宪、杨辉和朱世杰相关的三角、开方与垛积知识，是中国数学史中不可忽视的组成部分。Martzloff（H3）与 H9 的中国章节帮助区分文献传承、算法用途和数值表结构。

本档不使用“帕斯卡三角”一个后世名称覆盖全部历史，也不在缺少具体论证时宣布现代组合学已经完整形成。合理的写法是指出哪些表格、递推、求和或垛积关系见于何种文本，再讨论它们与后世二项式系数理论的结构对应。

#### 2.3 伊斯兰世界与 Ibn Munʿim

al-Samawʾal 等算术—代数传统以及 Ibn Munʿim 在马格里布的 combination analysis，说明系统组合问题并非近代欧洲独有。Djebbar（H4）对 *Fiqh al-ḥisāb* 的研究和 Rashed（H5）的第五章，是这一区域的主要档案支点。

这里的贡献应具体到词语、颜色和字母等对象的组合计数、一般程序和证明方式。把伊斯兰世界只写成保存并转传希腊或东方知识的中转站，会漏掉本地理论活动；反过来，笼统声称“全部现代组合学在此完成”同样超出证据。

#### 2.4 Levi ben Gershon

Levi ben Gershon 于 1321 年的 *Maaseh Hoshev* 中含排列组合结果及归纳式论证。H6 将原作、手稿和 Lange 的 1909 德译本分开，H9 提供犹太组合学的专章语境。

其意义不仅是若干数值公式，还包括对一般命题的组织与证明。档案应分别描述结果、论证步骤和后世史学解释，避免把“具有归纳结构”直接升级为“与现代归纳法在所有逻辑细节上完全相同”。

#### 2.5 Pascal、Leibniz 与 Jacob Bernoulli

Pascal 的著作通常记为 1654 成稿、1665 首刊（P1），Edwards（H7）追踪算术三角的观念史。Leibniz 1666 年《组合艺术》（P2）将组合置于符号和发现术纲领中，Knobloch（H8）则说明其未刊研究远超一本书。Jacob Bernoulli 1713 年《猜度术》（P3）把排列组合、伯努利数与古典概率连接起来。

这三者代表不同的系统化方向：对象性质的统一论述、符号与一般方法的设想、计数与机会计算的合成。它们的经典地位无需建立在“此前无人做过组合计数”之上。

#### 2.6 Euler 至 Rota：方法的正典化

Euler 1748 年著作（P4）把无穷乘积、级数与分拆联系起来；MacMahon 在 1915—1916 年两卷著作（P5）中系统汇编组合分析。Redfield 1927 年论文（P6）、Pólya 1937 年论文（P7）与 de Bruijn 1959 年推广（P8）形成对称计数的关键链条。Rota 1964 年论文（P9）则把反演和容斥推进到偏序集框架。

这条线不是简单“越来越抽象”的进步史。每一次正典化都选择了特定对象和语言：生成函数突出结构运算，循环指标突出群作用，Möbius 函数突出局部偏序。后来的教材把这些语言重新组合，才形成今天看似理所当然的初等计数课程。

### 3. 教材正典的分层，而非一本书决定边界

现有教材至少形成五层：

1. **入门与证明训练**：Levin（T10）和卢开澄、卢华明（T1）提供基本模型、组合证明、容斥与递推；
2. **以枚举为中心的课程**：Aigner（T2）和 van Lint–Wilson（T4）把计数放入更广组合学，但保持枚举主线；
3. **公式与特殊序列工具书**：Comtet（T3）汇集大量展开、系数和经典数列；
4. **生成函数与高级枚举**：Wilf（T5）和 Stanley 两卷（T6、T7）分别提供短路径与系统化研究生层框架；
5. **专门接轨**：Andrews（T8）深入分拆，Flajolet–Sedgewick（T9）进入解析组合学，Graham–Knuth–Patashnik（T11）连接离散计算、概率和渐近。

因此，L2 的依据不是“某一本经典书已经包含所有知识”，而是不同层级、语言和用途的教材已能稳定覆盖共同核心，并提供通向高级工作的清楚路径。新教程的边际价值主要在于组织偏好，而不是填补不存在的学科空白。

### 4. 基本模型：先说明对象，再选择公式

#### 4.1 加法、乘法与划分条件

加法原理要求所计情形形成无重叠的并；乘法原理要求每个对象能由一系列选择唯一恢复。若不同阶段的可选数目依赖先前选择，不能机械套用同一个乘数。

\[
|A\sqcup B|=|A|+|B|,\qquad
|A\times B|=|A|\cdot|B|.
\]

“有序／无序”“有放回／无放回”“可区分／不可区分”是对象定义的组成部分，不是题面之外可随意添加的口诀。T1、T2、T4、T10 的共同成熟之处，正是把这些条件转化为有限集、函数、等价类和划分的语言。

#### 4.2 排列、组合与十二重方式

从 \(n\) 个可区分对象中选取 \(k\) 个并按顺序排列，与只选无序子集，分别对应 \(n!/(n-k)!\) 与 \(\binom nk\)。但球与盒模型继续按球、盒是否可区分以及函数是否单射、满射细分，产生所谓十二重方式。

\[
\binom nk=\frac{n!}{k!(n-k)!},\qquad
(x+y)^n=\sum_{k=0}^{n}\binom nk x^ky^{n-k}.
\]

这类表格的价值在于统一模型，而不是鼓励脱离对象定义查表。尤其“不可区分盒”已经引入等价类，不能再把每个盒当作有名字的位置直接相乘。

### 5. 双射、双计数与补集：解释等式为何成立

双射把两类对象逐一配对，既证明等基数，也常揭示更深结构。双计数则用两种方式计算同一个有限总量，例如按行与按列求和。补集计数把目标转化为全集减去更易描述的反面，但前提是全集和补集确实被完整定义。

Aigner、van Lint–Wilson、Stanley 和 Graham–Knuth–Patashnik（T2、T4、T6、T11）把组合证明置于核心，而非只把它当作优雅补充。反射法、路径对应、 involution 等方法之所以重要，是因为它们能把交错和或恒等式转化为对象层面的抵消。

测绘据此把“公式正确”和“结构解释充分”分成两个维度。前者可由代数化简得到，后者通常需要构造对应；两者都属正典，但提供的数学理解不同。

### 6. 容斥、鸽巢与反演接口

#### 6.1 容斥不是盲目套正负号

容斥通过所有非空交集的交替和消除重复计数：

\[
\left|\bigcup_{i=1}^{m}A_i\right|
=\sum_{\varnothing\ne I\subseteq\{1,\ldots,m\}}(-1)^{|I|+1}
\left|\bigcap_{i\in I}A_i\right|.
\]

它要求交集可被有效描述；若交集本身极难，写出 \(2^m-1\) 项并不等于获得实用答案。Comtet、van Lint–Wilson、Stanley（T3、T4、T6）把容斥与筛法、反演和偏序结构连接起来，Björklund–Husfeldt–Koivisto（F8）则显示它还能组织精确指数时间算法。

#### 6.2 鸽巢是存在性原则

鸽巢原理回答“至少有一个盒子满足什么”，通常不直接给出对象总数。它是初等计数教材的常见组成，但与 Ramsey 理论等存在性研究接轨后，精确阈值可能极难。把“用了鸽巢思想”误写成“问题已完全枚举”是另一种任务混淆。

#### 6.3 Möbius 反演是进阶接口

Rota（P9）将经典反演与局部有限偏序集统一，Stanley 卷一（T6）将其纳入系统教材。对 C5 而言，知道容斥可以放入更一般的反演框架已经足够；关联代数、 Cohen–Macaulay 偏序等后续理论不属于初等核心。

### 7. 递推与形式生成函数

#### 7.1 递推保留结构，也保留计算问题

递推把第 \(n\) 层对象分解为较小对象，常能直接反映组合构造。它需要正确的初始条件，并警惕重叠分解导致重复计数。线性递推、卷积递推和多参数递推的求解工具不同，不能用“有递推”暗示已经有闭式或高效算法。

T1、T2、T5、T10、T11 已充分覆盖常见递推模型。更难的全局行为、可解性、D-有限性和算法复杂度则进入 T6、T7 及研究文献。

#### 7.2 普通与指数生成函数

\[
A(x)=\sum_{n\ge0}a_nx^n,\qquad
\widehat A(x)=\sum_{n\ge0}a_n\frac{x^n}{n!}.
\]

普通生成函数常用于无标号或顺序结构，指数生成函数常用于带标号结构；但真正的选择依据是组合构造与系数规则，而不是一条没有例外的口诀。乘积对应怎样的对象拼接、复合对应怎样的“结构之结构”，是 Wilf 与 Stanley（T5、T6、T7）所系统化的核心。

形式幂级数的加减乘、在适当条件下的代入与求逆，不要求先把每个级数当作某区间上的函数。相反，若要把奇点位置转化为系数渐近，就必须引入分析条件，进入 T9 的领域。旧登记把“生成函数”整体放到 C5 之外过粗；合理边界是“基本形式方法在内，系统解析渐近在外”。

### 8. 常见序列：模型网络，而非孤立名词

整数分拆、集合划分、Stirling 数、Bell 数和 Catalan 数之所以成为正典，不只是因为经常出现，而是因为它们连接大量等价模型。Catalan 数可对应合法括号、某类格路、二叉树和栈操作等；第二类 Stirling 数记录把 \(n\) 元集分为指定数量非空无序块的方式。

\[
C_n=\frac1{n+1}\binom{2n}{n},\qquad
B_n=\sum_{k=0}^{n}\left\{ {n\atop k}\right\}.
\]

Comtet、Stanley、Andrews（T3、T6、T7、T8）提供了远超名词表的模型网络。教学正典的目标是掌握模型转换与生成函数编码，而不是背诵一串前若干项。具体序列的新的恒等式、同余、log-concavity、精确枚举或增长问题仍可持续研究，不因序列“经典”而关闭。

### 9. 对称计数：先确定等价关系，再平均不动点

项链、染色、非同构图和化学异构体中的“不同”通常指在群作用下不同。若有限群 \(G\) 作用于有限集 \(X\)，Burnside 引理把轨道数写成各群元素不动点数的平均：

\[
|X/G|=\frac1{|G|}\sum_{g\in G}|X^g|.
\]

Pólya 的循环指标进一步把置换的循环类型编码为多项式，使颜色权重与对象结构可以统一代入。de Bruijn（P8）推广基本定理，Redfield（P6）则要求史学叙事保留更早的独立工作。

这套理论的教学核心已经成熟，Aigner（T2）等教材足以承担入门。真正容易出错的是建模而非公式：作用群是否包含反射、对象位置是否可区分、颜色是否有权重、两个对象何时视为相同，都会改变答案。对称计数不能被简化为“总数除以群阶”：后一公式要求每个轨道都含 \(|G|\) 个元素，即作用自由；一般群作用必须按 Burnside 引理平均不动点。

### 10. 渐近与概率：两个必须保留的接口

#### 10.1 从精确编码到系数渐近

当生成函数被视为复变函数时，主导奇点、解析延拓和围道方法可以给出系数渐近。Flajolet–Sedgewick（T9）是这一接轨的标准文献。此时答案形如主项、误差项或增长率，不应再冒充原始精确计数。

渐近结果可以极有用，例如说明某类对象数量级的指数增长与多项式因子；但它一般不给出某个固定 \(n\) 的精确整数。反过来说，递推或有限和的精确性也不保证能直接看出增长行为。

#### 10.2 计数为古典概率提供地基，但不提供全部假设

在有限等可能模型中，事件概率可写成有利对象数与全部对象数之比。Jacob Bernoulli（P3）展示了计数与机会计算的历史结合，Levin 与 Graham–Knuth–Patashnik（T10、T11）提供现代教学接口。

然而，等可能性不是计数原理自动推出的结论。非均匀样本空间、随机变量、条件概率、期望、极限定理和测度论基础均须另行定义。随机生成算法中的“均匀”也要相对于明确分布和对象编码陈述，不能用程序看起来随机代替证明。

### 11. 算法与复杂性：有限性并不提供效率保证

#### 11.1 精确计数与 #P

Valiant 的永久论文和枚举问题论文（F1、F2）建立了计数复杂性的核心语言。永久虽然只包含有限项求和，却成为 #P-完全性的代表；Toda（F3）进一步揭示计数能力与多项式时间层级的关系。

因此，算法讨论必须先写清输入：矩阵以何种形式给出，整数长度是否计入，输出本身有多少位，以及要求精确值还是近似值。只说“共有有限多种可能”没有复杂度内容。#P、FP、PP 与 NP 也不能按日常语言互称“困难程度”。

#### 11.2 近似计数与随机生成

Karp–Luby–Madras（F4）代表 Monte Carlo 近似枚举路线。通常的 FPRAS 要求运行时间对输入规模和 \(1/\varepsilon\) 为多项式，并以至少约定的高概率输出落在精确值 \((1\pm\varepsilon)\) 范围内的结果；成功概率常可通过重复放大。

Jerrum–Sinclair–Vigoda（F5）证明非负矩阵永久存在这样的随机近似算法，与精确永久的困难形成鲜明对照。Dyer–Frieze–Kannan（F6）把随机近似推进到凸体体积，但连续体积的结果不能无条件套到离散集合。F7 则说明近似计数与均匀随机生成可以在特定自归约框架下互相转化。

近似不是失败版本的精确计算，而是另一种有独立定义和保证的答案。反之，高精度小数若没有误差与失败概率证明，也不能自动获得 FPRAS 的标签。

#### 11.3 精确算法仍有丰富层次

Nijenhuis–Wilf（T12）关心无遗漏生成和对象—序号转换，F8 用容斥获得集合划分的精确指数时间算法。输出敏感复杂度、摊还时间、每对象延迟、空间与证书大小都影响实际价值。

所以“存在有限算法”只是可计算性的起点。对教学正典而言，应保留排列组合公式；对研究边界而言，还必须保留“精确计数困难、近似计数可有条件可行、逐项生成另有输出成本”这三层区分。

### 12. 开放问题状态示范：闭合判断的反证边界

下表不是 C5 的新研究计划，而是用于阻止 L2 被误读为“相关问题都已解决”。

| 问题 | 已确立结果 | 截至 2026-12-03 的未决核心 | 证据与状态 |
|---|---|---|---|
| Dedekind 数 | 两条独立计算路线得到相同的 \(D(9)\) | \(D(10)\) 精确值仍未解决 | O1 为 2023 期刊计算；O2 为 2024 期刊版、2023 预印本，属精确有限计算而非估计 |
| 自回避游走 | 蜂巢格 \(\mu=\sqrt{2+\sqrt2}\) 已证明 | 方格精确连接常数仍未知 | O3 为期刊定理；O4 为 2025 期刊上界；O5 为 2026 预印本与 Lean 材料；方格高精度小数另属数值估计 |
| 1324-avoiding permutations | Stanley–Wilf 猜想已由 Marcus–Tardos 结果及 Klazar 归约解决 | 精确枚举与精确增长率未知 | O9 是已解决状态守卫；O6 是 2020 期刊界；O7、O8 是 2026 预印本新界 |
| Ramsey 数 \(R(5,5)\) | 下界 43 与上界 46 已有文献支持 | 精确值仍未知 | O10 为构造下界；O11 为 2026 期刊计算机辅助上界，不能继续沿用旧上界 48 |

Dedekind 数的完整第九值固定为：

\[
D(9)=286386577668298411128469151667598498812366.
\]

方格自回避游走则必须同时保留三种不同陈述：约 \(2.63815853032790(3)\) 的小数是数值估计；Couronné（O4）的 \(2.662343\) 是期刊严格上界量级；Tomar（O5）在预印本中报告 \(<2.6586513\)，并附形式化材料。它们互不替代，也不等于精确值。

对 1324，2020 期刊给出 \(10.271\) 与 \(13.5\) 的界；2026 预印本分别报告下界 \(10.412263\) 和上界 \(13.167248\)。后两者可写成“最新预印本报告”，不可写成已经完成同行评议的最终最佳区间。尤其 Stanley–Wilf 猜想已解决，不能因 1324 仍困难就把它重新列作猜想。

Ramsey 数目前是

\[
43\leq R(5,5)\leq46.
\]

这个例子还说明有限搜索的逻辑边界：对固定 \(n\) 的 2-染色图可以有限枚举，并不意味着可以靠手算或无结构穷举决定所有临界情形。计算机辅助证明需要算法、证书、独立实现与可核验性说明。

### 13. L2 裁决与维护边界

| 正典已经充分，故不重复施工 | 仍未闭合，故不得夸大裁决 |
|---|---|
| 基本有限集与函数模型、排列组合、二项式与多项式系数 | 特定序列的新恒等式、结构猜想与精确值 |
| 双射、双计数、容斥、鸽巢、递推 | 极端参数下的渐近、增长率和严格界 |
| 普通与指数生成函数的形式基础 | 奇点分析、鞍点法及复杂解析组合问题 |
| 常见分拆、Stirling、Bell、Catalan 模型 | 特殊限制条件下的新枚举序列和计算边界 |
| Burnside、Pólya、de Bruijn 的标准对称计数 | 大型群作用、图枚举和相关算法问题 |
| 教材层的 Möbius 反演接口 | 偏序集、代数组合与关联代数的研究纲领 |
| 计数、生成、抽样和复杂性的基本区分 | #P、近似计数、随机生成及精确算法前沿 |

**最终裁决**：C5 保持 L2 教程闭合。其正典范围可清楚写成“有限集与函数的基本计数、结构证明、容斥与递推、形式生成函数、常见序列、对称计数及 Möbius 反演入门接口”。旧接轨区中的生成函数应按形式基础与解析渐近拆分；概率论、算法复杂性和开放问题则保留为独立接口。

后续维护只需要三类更新：教材出现重要新版时更新 T 类版本；原典馆藏或 DOI 入口变化时更新访问信息；O 类状态变化时连同证据层级和快照日期重核。没有必要因为一个新的上界、一项大型计算或一本新的枚举专著，就把 C5 整体重新开放施工。

# English Version

> **Scope**: the scholarly history, textbook canon, primary sources, methodological map, modern interfaces, and counter-boundaries of the closed branch C5.
>
> **Status snapshot**: 3 December 2026.
>
> **Citation scheme**: H, P, T, F, and O identifiers refer to *Monographs and Primary Sources*.

### 0. Purpose of the survey and evidential levels

The survey answers three questions: which parts of elementary enumeration have formed a stable textbook canon; how that canon emerged from multi-regional history and primary sources; and why L2 closure does not eliminate modern research difficulties. It does not supply an axiom system, complete theorem proofs, a methodological tutorial, or an exercise bank.

| Level | Evidence used in this archive | Permissible formulation | Conclusion that does not follow |
|---|---|---|---|
| A | Published primary sources, journal theorems, formally editioned monographs | “This edition proves／contains …” | It does not automatically become “current best” or “earliest” |
| B | Professional historical scholarship, standard textbooks, and syntheses | “The textbook canon is commonly organized as …” | It does not replace verification of particular primary texts and editions |
| C | Author preprints and online reports | “The author reports in a specified version …” | It is not rewritten as a journal-refereed theorem |
| D | Independent finite computations, exact certificates, and formal-verification materials | “Computed” or “certificate-checked,” according to the actual content | Lack of computational resources is not mathematical impossibility |
| E | Numerical series analysis, simulation, and estimation | “The numerical estimate is …” | It cannot become an exact formula or rigorous bound |

Maintainability also governs the survey: journal years, online years, preprint versions, and snapshot dates are recorded separately. Failure to access a page creates an access log entry, not a mathematical judgment that the source does not exist.

### 1. Objects, tasks, and forms of answer

#### 1.1 Four tasks must not be conflated

| Task | Typical output | Central correctness condition | Frequent misjudgment |
|---|---|---|---|
| Counting | Cardinality, recurrence, generating function, or approximation | Correct value or description with explicit error conditions | Assuming that a short closed form always exists |
| Exhaustive generation | Sequence of objects or iterator | No repetition, no omission, and a clear termination rule | Treating a cardinality formula as a generation algorithm |
| Ranking／unranking | Conversion between objects and indices | Consistency with a fixed total order and invertibility | Ignoring whether indexing begins at 0 or 1 |
| Random generation | One random object | Exact uniformity or an explicit distance／error guarantee | Calling an arbitrary random sampler uniform |

Nijenhuis–Wilf’s algorithmic work (T12) shows that exhaustive generation, ranking, and random selection long ago became an independent technical body. Jerrum–Valiant–Vazirani (F7) further establishes classical links between uniform random generation and approximate counting, but those links carry hypotheses such as self-reducibility and cannot be generalized into “sampling solves every counting problem.”

#### 1.2 Answers do not come in one mold

If \(a_n\) denotes the number of objects at level \(n\), standard answers include:

- an explicit formula or finite sum;
- a recurrence with initial conditions;
- an ordinary or exponential generating function;
- a bijection proving equality of cardinalities;
- an asymptotic formula or growth rate;
- an exact finite computation, rigorous lower and upper bounds, or an approximation with guarantees.

These answers may be convertible into one another without supplying the same information. A generating function may encode an entire sequence exactly without immediately yielding an efficient formula for an arbitrary coefficient. High-precision numerics may guide conjectures extremely well without replacing a proof of identity.

### 2. Multi-regional roots: decompose before discussing priority

#### 2.1 Indian prosody and the Meru-prastāra

Indian prosody required counting arrangements satisfying duration or syllabic constraints, giving rise to knowledge related to binomial coefficients, recursive listing, and the Meru-prastāra. Plofker (H2) and the Wilson–Watkins volume (H9) provide textual and cultural context, while Biggs (H1) supplies a comparative-historical perspective.

The cautious conclusion adopted here is that important combinatorial problems and methods for organizing coefficients were present. Claiming a particular modern theorem requires further verification of the Sanskrit text, its date, its mathematical rule, and its form of justification. Similarity in triangular shape alone does not move the entire later theory backwards in time, while difference in terminology does not erase its combinatorial content.

#### 2.2 Chinese traditions of arithmetical triangles and piled-up quantities

The triangles, root-extraction methods, and piled-up or figurate quantities associated with Jia Xian, Yang Hui, and Zhu Shijie are indispensable parts of Chinese mathematical history. Martzloff (H3) and the China chapter in H9 help distinguish textual transmission, algorithmic use, and numerical-table structure.

The archive does not use the later name “Pascal’s triangle” to cover the whole history, nor does it declare modern combinatorics fully formed without specific argument. A defensible account identifies the tables, recurrences, sums, or figurate relations found in particular texts and then discusses their structural correspondence with later theories of binomial coefficients.

#### 2.3 The Islamicate world and Ibn Munʿim

The arithmetical–algebraic tradition associated with al-Samawʾal and Ibn Munʿim’s combinatorial analysis in the Maghreb demonstrate that systematic combinatorial problems were not unique to early-modern Europe. Djebbar’s research on *Fiqh al-ḥisāb* (H4) and Rashed’s fifth chapter (H5) are the principal archival supports for this region.

Contributions should be specified in terms of combinatorial counting involving words, colors, letters, and other objects, together with general procedures and modes of justification. Presenting the Islamicate world merely as a relay preserving and transmitting Greek or Eastern knowledge omits local theoretical activity. The blanket counterclaim that “all modern combinatorics was completed there” would likewise exceed the evidence.

#### 2.4 Levi ben Gershon

Levi ben Gershon’s *Maaseh Hoshev* of 1321 contains results on permutations and combinations and inductive forms of argument. H6 separates the original work, its manuscripts, and Lange’s 1909 German edition, while H9 supplies the context of Jewish combinatorics.

Its importance lies not only in numerical formulas but also in the organization and proof of general propositions. Results, steps of argument, and later historiographical interpretations must be described separately; “having an inductive structure” should not be upgraded directly into “identical in every logical detail with modern mathematical induction.”

#### 2.5 Pascal, Leibniz, and Jacob Bernoulli

Pascal’s treatise is generally dated to composition in 1654 and first printing in 1665 (P1), and Edwards (H7) traces the history of the arithmetical triangle as an idea. Leibniz’s *Dissertatio de arte combinatoria* of 1666 (P2) places combinations within a program of symbolism and discovery, while Knobloch (H8) shows that his unpublished investigations extend far beyond one book. Jacob Bernoulli’s *Ars Conjectandi* of 1713 (P3) connects permutations and combinations, Bernoulli numbers, and classical probability.

These works represent different directions of systematization: a unified treatment of an object’s properties, a proposal for symbolism and general method, and a synthesis of counting with the calculation of chance. Their canonical status does not require the false premise that nobody had previously performed combinatorial enumeration.

#### 2.6 From Euler to Rota: canonization of methods

Euler’s 1748 work (P4) connects infinite products, series, and partitions; MacMahon’s two volumes of 1915–1916 (P5) systematically assemble combinatory analysis. Redfield’s 1927 paper (P6), Pólya’s 1937 paper (P7), and de Bruijn’s 1959 generalization (P8) form a crucial chain in enumeration under symmetry. Rota’s 1964 paper (P9) then places inversion and inclusion–exclusion within the framework of partially ordered sets.

This is not a simple progress narrative of ever-increasing abstraction. Each canonization selected particular objects and languages: generating functions emphasize structural operations, the cycle index emphasizes group actions, and Möbius functions emphasize local partial order. Modern elementary enumeration courses emerged only after textbooks recombined these languages.

### 3. Layers of the textbook canon rather than a boundary fixed by one book

The existing literature forms at least five layers:

1. **Introduction and proof training**: Levin (T10) and Lu–Lu (T1) cover basic models, combinatorial proofs, inclusion–exclusion, and recurrences;
2. **Courses centered on enumeration**: Aigner (T2) and van Lint–Wilson (T4) place counting within broader combinatorics while retaining an enumerative through-line;
3. **References for formulas and special sequences**: Comtet (T3) assembles expansions, coefficients, and classical sequences;
4. **Generating functions and advanced enumeration**: Wilf (T5) and Stanley’s two volumes (T6, T7) respectively offer a short route and a systematic graduate-level framework;
5. **Specialized interfaces**: Andrews (T8) develops partitions, Flajolet–Sedgewick (T9) enters analytic combinatorics, and Graham–Knuth–Patashnik (T11) connects discrete computation, probability, and asymptotics.

The basis for L2 is therefore not that “one classic book already contains everything.” Rather, textbooks at different levels, in different languages, and for different purposes stably cover a common core and provide clear routes to advanced work. The marginal value of another tutorial would lie mainly in organizational preference, not in filling a nonexistent disciplinary gap.

### 4. Basic models: define the objects before choosing a formula

#### 4.1 Sum, product, and the conditions for a partition

The sum rule requires the cases to form a disjoint union; the product rule requires every object to be uniquely recoverable from a sequence of choices. If the number of available choices at a later stage depends on earlier choices, one cannot mechanically multiply by the same factor.

\[
|A\sqcup B|=|A|+|B|,\qquad
|A\times B|=|A|\cdot|B|.
\]

“Ordered／unordered,” “with／without replacement,” and “distinguishable／indistinguishable” are parts of an object’s definition, not mnemonic labels to be attached arbitrarily after reading a problem. The shared maturity of T1, T2, T4, and T10 lies in translating these conditions into the language of finite sets, functions, equivalence classes, and partitions.

#### 4.2 Permutations, combinations, and the twelvefold way

Selecting \(k\) objects in order from \(n\) distinguishable objects differs from selecting an unordered subset; the respective counts are \(n!/(n-k)!\) and \(\binom nk\). Balls-and-boxes models are further subdivided according to whether balls and boxes are distinguishable and whether the function is injective or surjective, yielding the so-called twelvefold way.

\[
\binom nk=\frac{n!}{k!(n-k)!},\qquad
(x+y)^n=\sum_{k=0}^{n}\binom nk x^ky^{n-k}.
\]

The value of such a table lies in unifying models, not in encouraging lookup without defining the objects. Indistinguishable boxes in particular already introduce equivalence classes, so named positions cannot simply be multiplied as though every box still had an identity.

### 5. Bijection, double counting, and complementation: explaining why an identity holds

A bijection pairs two kinds of objects one-to-one, proving equal cardinality and often revealing deeper structure. Double counting evaluates one finite total in two ways, for example by summing over rows and then over columns. Complementary counting replaces a target by a total minus a more easily described opposite, provided that the total and complement are genuinely well defined.

Aigner, van Lint–Wilson, Stanley, and Graham–Knuth–Patashnik (T2, T4, T6, T11) place combinatorial proof at the center rather than treating it as an elegant optional extra. Reflection arguments, path correspondences, involutions, and related methods matter because they transform alternating sums or identities into cancellations at the level of objects.

The survey consequently separates “the formula is correct” from “the structural explanation is adequate.” Algebraic simplification can establish the former, whereas the latter usually requires a constructed correspondence. Both belong to the canon, but they supply different mathematical understanding.

### 6. Inclusion–exclusion, pigeonhole, and the inversion interface

#### 6.1 Inclusion–exclusion is not blind alternation of signs

Inclusion–exclusion eliminates repeated counting through an alternating sum over all nonempty intersections:

\[
\left|\bigcup_{i=1}^{m}A_i\right|
=\sum_{\varnothing\ne I\subseteq\{1,\ldots,m\}}(-1)^{|I|+1}
\left|\bigcap_{i\in I}A_i\right|.
\]

It requires the intersections to be describable effectively. If those intersections are themselves extremely difficult, writing down \(2^m-1\) terms does not produce a practical answer. Comtet, van Lint–Wilson, and Stanley (T3, T4, T6) connect inclusion–exclusion with sieves, inversion, and poset structure, while Björklund–Husfeldt–Koivisto (F8) show that it can also organize exact exponential-time algorithms.

#### 6.2 Pigeonhole is an existence principle

The pigeonhole principle answers “at least one box must satisfy what,” and normally does not directly determine a total number of objects. It is a standard component of elementary enumeration textbooks, but once it connects with existence research such as Ramsey theory, exact thresholds may become extremely difficult. Treating “the pigeonhole idea was used” as “the problem has been completely enumerated” is another confusion of tasks.

#### 6.3 Möbius inversion is an advanced interface

Rota (P9) unifies classical inversion with locally finite partially ordered sets, and Stanley’s first volume (T6) incorporates the theory into a systematic textbook. For C5 it is enough to know that inclusion–exclusion fits within a more general inversion framework. Incidence algebras, Cohen–Macaulay posets, and subsequent theories do not belong to the elementary core.

### 7. Recurrences and formal generating functions

#### 7.1 Recurrences preserve structure—and computational questions

A recurrence decomposes level-\(n\) objects into smaller ones and often directly reflects a combinatorial construction. It requires correct initial conditions and care that overlapping decompositions do not count objects repeatedly. Linear, convolution, and multiparameter recurrences require different tools; “having a recurrence” does not imply having either a closed form or an efficient algorithm.

T1, T2, T5, T10, and T11 amply cover standard recurrence models. Questions about global behavior, solvability, D-finiteness, and algorithmic complexity lead into T6, T7, and research literature.

#### 7.2 Ordinary and exponential generating functions

\[
A(x)=\sum_{n\ge0}a_nx^n,\qquad
\widehat A(x)=\sum_{n\ge0}a_n\frac{x^n}{n!}.
\]

Ordinary generating functions are often used for unlabeled or sequential structures and exponential generating functions for labeled structures, but the actual choice depends on the combinatorial construction and coefficient rules rather than an exceptionless slogan. What product corresponds to concatenation and what composition corresponds to a “structure of structures” are central to the systematic treatments by Wilf and Stanley (T5, T6, T7).

Addition, multiplication, substitution under appropriate conditions, and inversion of formal power series do not require every series first to be treated as a function on an interval. Conversely, converting singularity locations into coefficient asymptotics requires analytic hypotheses and belongs to the domain of T9. The old registry’s placement of “generating functions” entirely outside C5 was too coarse: the defensible boundary keeps elementary formal methods inside and systematic analytic asymptotics outside.

### 8. Standard sequences: networks of models rather than isolated names

Integer partitions, set partitions, Stirling numbers, Bell numbers, and Catalan numbers are canonical not merely because they recur frequently, but because they connect large families of equivalent models. Catalan numbers count valid parentheses, certain lattice paths, binary trees, stack operations, and many other structures; Stirling numbers of the second kind record partitions of an \(n\)-element set into a prescribed number of nonempty unordered blocks.

\[
C_n=\frac1{n+1}\binom{2n}{n},\qquad
B_n=\sum_{k=0}^{n}\left\{ {n\atop k}\right\}.
\]

Comtet, Stanley, and Andrews (T3, T6, T7, T8) supply networks of models far beyond lists of names. The aim of the teaching canon is to master model conversion and generating-function encoding, not to memorize initial terms. New identities, congruences, log-concavity results, exact-enumeration questions, and growth problems for particular sequences remain open to research even when the sequence itself is “classical.”


### 9. Enumeration under symmetry: determine the equivalence relation before averaging fixed points

For necklaces, colorings, nonisomorphic graphs, and chemical isomers, “different” usually means inequivalent under a group action. If a finite group \(G\) acts on a finite set \(X\), Burnside’s lemma expresses the number of orbits as the average number of fixed points over the group elements:

\[
|X/G|=\frac1{|G|}\sum_{g\in G}|X^g|.
\]

Pólya’s cycle index further encodes the cycle types of permutations in a polynomial, allowing color weights and object structure to be substituted uniformly. De Bruijn (P8) generalizes the basic theorem, while Redfield (P6) requires historical accounts to preserve earlier independent work.

The teaching core of this theory is mature, and textbooks such as Aigner (T2) suffice for an introduction. The genuine source of error is modeling rather than the formula: whether the acting group includes reflections, whether positions are distinguishable, whether colors carry weights, and when two objects count as identical all change the answer. Enumeration under symmetry cannot be reduced to “divide the total by the group order”: that formula requires every orbit to have \(|G|\) elements, equivalently for the action to be free; a general group action requires Burnside’s averaging of fixed points.

### 10. Asymptotics and probability: two interfaces that must remain explicit

#### 10.1 From exact encoding to coefficient asymptotics

When a generating function is treated as a complex function, dominant singularities, analytic continuation, and contour methods can yield asymptotics for its coefficients. Flajolet–Sedgewick (T9) is the standard reference for this interface. The answer now takes the form of a main term, an error term, or a growth rate and must no longer be presented as the original exact count.

Asymptotic results can be extremely useful, for example by identifying exponential growth and polynomial factors in the size of a class of objects, but they generally do not give the exact integer for a fixed \(n\). Conversely, the exactness of a recurrence or finite sum does not guarantee that its growth behavior is immediately visible.

#### 10.2 Counting supplies a foundation for classical probability, not all of its hypotheses

In a finite equiprobable model, the probability of an event can be written as the ratio of favorable objects to all objects. Jacob Bernoulli (P3) exemplifies the historical synthesis of counting and the calculation of chance, while Levin and Graham–Knuth–Patashnik (T10, T11) provide modern pedagogical interfaces.

Equiprobability, however, is not a consequence automatically supplied by counting principles. Nonuniform sample spaces, random variables, conditional probability, expectation, limit theorems, and measure-theoretic foundations all require separate definitions. “Uniform” in a random-generation algorithm must likewise be stated relative to an explicit distribution and object encoding; the appearance of randomness in a program is no substitute for proof.

### 11. Algorithms and complexity: finiteness provides no efficiency guarantee

#### 11.1 Exact counting and #P

Valiant’s papers on the permanent and on enumeration problems (F1, F2) established the central language of counting complexity. Although the permanent is only a finite sum, it became a representative of #P-completeness; Toda (F3) further revealed the relationship between counting power and the polynomial-time hierarchy.

Algorithmic discussion must therefore specify the input first: the form in which a matrix is given, whether integer bit lengths are counted, how many bits the output itself requires, and whether an exact or approximate value is requested. Merely saying that “there are finitely many possibilities” carries no complexity content. Nor can #P, FP, PP, and NP be interchanged as informal labels for degrees of difficulty.

#### 11.2 Approximate counting and random generation

Karp–Luby–Madras (F4) represents the Monte Carlo route to approximate enumeration. An FPRAS is ordinarily required to run in time polynomial in the input size and \(1/\varepsilon\), and, with at least a specified high probability, to output a result within a factor \((1\pm\varepsilon)\) of the exact value; the success probability can often be amplified by repetition.

Jerrum–Sinclair–Vigoda (F5) proves the existence of such a randomized approximation algorithm for the permanent of a nonnegative matrix, in sharp contrast to the difficulty of exact permanent computation. Dyer–Frieze–Kannan (F6) extends randomized approximation to the volume of a convex body, but results for continuous volume cannot be transferred unconditionally to discrete sets. F7 shows that approximate counting and uniform random generation can be interconverted within particular self-reducibility frameworks.

Approximation is not a failed form of exact computation, but a different kind of answer with its own definitions and guarantees. Conversely, a high-precision decimal without proved error and failure-probability bounds does not automatically earn the label FPRAS.

#### 11.3 Exact algorithms still have many levels

Nijenhuis–Wilf (T12) addresses exhaustive generation and conversion between objects and indices, while F8 uses inclusion–exclusion to obtain an exact exponential-time algorithm for set partitioning. Output-sensitive complexity, amortized time, delay per object, space, and certificate size all affect practical value.

The existence of a finite algorithm is therefore only the beginning of computability. The teaching canon should retain the formulas for permutations and combinations; the research boundary must also retain three distinctions: exact counting may be difficult, approximate counting may be conditionally feasible, and exhaustive generation has its own output costs.

### 12. Open-problem snapshots: counter-boundaries to the closure judgment

The following table is not a new research program for C5. Its purpose is to prevent L2 from being misread as “all related problems have been solved.”

| Problem | Established result | Unresolved core as of 3 December 2026 | Evidence and status |
|---|---|---|---|
| Dedekind numbers | Two independent computational routes obtain the same \(D(9)\) | The exact value of \(D(10)\) remains unresolved | O1 is a 2023 journal computation; O2 has a 2024 journal version and a 2023 preprint and is an exact finite computation, not an estimate |
| Self-avoiding walks | \(\mu=\sqrt{2+\sqrt2}\) has been proved for the honeycomb lattice | The exact connective constant of the square lattice remains unknown | O3 is a journal theorem; O4 is a 2025 journal upper bound; O5 is a 2026 preprint with Lean materials; the high-precision decimal for the square lattice is separately a numerical estimate |
| 1324-avoiding permutations | The Stanley–Wilf conjecture was resolved through the Marcus–Tardos result and Klazar’s reduction | Exact enumeration and the exact growth rate remain unknown | O9 is a resolved-status guard; O6 gives the 2020 journal bounds; O7 and O8 are new 2026 preprint bounds |
| Ramsey number \(R(5,5)\) | The lower bound 43 and upper bound 46 have published support | The exact value remains unknown | O10 supplies the constructive lower bound; O11 is a 2026 journal computer-assisted upper bound, so the old upper bound 48 must no longer be used |

The complete ninth Dedekind number is fixed as

\[
D(9)=286386577668298411128469151667598498812366.
\]

For self-avoiding walks on the square lattice, three different statements must be retained simultaneously: the decimal approximately \(2.63815853032790(3)\) is a numerical estimate; Couronné’s \(2.662343\) (O4) belongs to a rigorous journal-published upper bound; and Tomar (O5) reports \(<2.6586513\) in a preprint accompanied by formal-verification materials. None replaces another, and none is an exact value.

For 1324, the 2020 journal literature gives bounds of \(10.271\) and \(13.5\); 2026 preprints respectively report a lower bound of \(10.412263\) and an upper bound of \(13.167248\). The latter two may be described as “reported in the latest preprints,” but not as a final optimal interval that has completed peer review. In particular, the Stanley–Wilf conjecture has been resolved and cannot be returned to conjectural status merely because 1324 remains difficult.

The current Ramsey bounds are

\[
43\leq R(5,5)\leq46.
\]

This example also clarifies the logical boundary of finite search: the 2-colored graphs for a fixed \(n\) can be enumerated finitely, but this does not mean that all critical cases can be settled by hand calculation or unstructured brute force. A computer-assisted proof requires an account of algorithms, certificates, independent implementations, and verifiability.

### 13. L2 adjudication and maintenance boundary

| The canon is sufficient, so construction is not repeated | What remains open and must not be overstated as closed |
|---|---|
| Basic finite-set and function models, permutations and combinations, and binomial and multinomial coefficients | New identities, structural conjectures, and exact values for particular sequences |
| Bijection, double counting, inclusion–exclusion, pigeonhole, and recurrences | Asymptotics, growth rates, and rigorous bounds in extreme parameter regimes |
| Formal foundations of ordinary and exponential generating functions | Singularity analysis, saddle-point methods, and difficult problems in analytic combinatorics |
| Standard models for partitions, Stirling numbers, Bell numbers, and Catalan numbers | New enumerative sequences and computational boundaries under special restrictions |
| Standard enumeration under symmetry through Burnside, Pólya, and de Bruijn | Large group actions, graph enumeration, and associated algorithmic problems |
| The textbook-level interface to Möbius inversion | Research programs on posets, algebraic combinatorics, and incidence algebras |
| Basic distinctions among counting, generation, sampling, and complexity | Frontiers of #P, approximate counting, random generation, and exact algorithms |

**Final adjudication**: C5 remains closed at L2 as a tutorial branch. Its canonical scope can be stated precisely as “basic counting for finite sets and functions, structural proofs, inclusion–exclusion and recurrences, formal generating functions, standard sequences, enumeration under symmetry, and an introductory interface to Möbius inversion.” Generating functions in the old interface area should be divided into formal foundations and analytic asymptotics; probability theory, algorithmic complexity, and open problems remain separate interfaces.

Only three kinds of later maintenance are needed: update T entries when important new textbook editions appear; update access information when primary-source repositories or DOI gateways change; and, when an O entry changes status, recheck its evidential level and snapshot date together. A new upper bound, a large computation, or a new enumeration monograph is not by itself a reason to reopen C5 for wholesale construction.
