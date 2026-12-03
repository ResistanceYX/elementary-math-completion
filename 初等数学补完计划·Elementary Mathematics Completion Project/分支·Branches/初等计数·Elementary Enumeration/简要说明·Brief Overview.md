# 初等计数·Elementary Enumeration：简要说明

## 中文版

> **文档性质**：C5 封闭分支前辈工作补档，不是重新开放施工，也不是正式教程。
>
> **状态快照**：2026-12-03。
>
> **配套文档**：《测绘·Survey》与《专著与原始文献·Monographs and Primary Sources》。

### 0. 档案身份

| 项目 | 本档记录 |
|---|---|
| 分支 | 初等计数·Elementary Enumeration |
| 编号 | C5 |
| 封闭级别 | L2：教程闭合 |
| 登记册旧依据 | “排列组合、二项式定理与常见计数模型已有完备教材体系。” |
| 旧接轨区 | 生成函数、渐近分析、概率论 |
| 本轮工作 | 整理既有学术谱系、正典教材、原始文献、现代边界与代表性未解决问题 |
| 本轮不做 | 不撰写“公理—定理—方法—习题”教程；不修改登记册；不重开分支 |

L2 的判断是：**作为基础教学领域，核心概念、标准模型和证明语言已有稳定而充分的教材正典，无须在本计划中另造一套教程。** 它不是“所有枚举组合学均已解决”的判断，更不是对计算复杂性、具体整数序列或研究前沿的封闭宣告。

本档对旧依据作一项必要澄清：旧条目直接点名的只有排列组合、二项式定理与常见计数模型；本次补档将双射、容斥、递推、形式生成函数和对称计数纳入同一正典地图，是因为它们已经是初等计数教材的标准组成，而不是要把 C5 扩张为整个组合数学。此项澄清只写入 C5 档案，是否回写登记册由项目维护者另行审核。

### 1. 这个分支研究什么

初等计数研究有限对象在明确规则下“有多少个”，以及怎样用可检验的结构回答这个问题。典型对象包括有限集与函数、排列、组合、子集、字、分拆、集合划分、路径、染色和带对称性的构形。

“计数”在这里至少有四项必须区分的任务：

1. **求总数**：给出基数、递推、生成函数或其他精确刻画；
2. **逐项列出**：按确定顺序无重复、无遗漏地生成对象；
3. **排名与反排名**：在对象与序号之间转换；
4. **随机生成**：按指定分布抽样，通常还要求均匀性或可证明的近似均匀性。

一个有限集合原则上可以逐一列举，并不意味着存在实际可完成的算法。输入规模、输出规模、运行时间、空间、随机性和误差保证必须分别说明。因而，“这是有限计数题”与“这题很容易算”不是同一句话。

### 2. 正典答案形态

初等计数并不只崇拜闭式。一个答案可以是精确整数、有限和、递推、生成函数、双射证明、渐近式或带误差保证的近似。它们的证据含量不同。

\[
A(x)=\sum_{n\ge 0}a_nx^n,\qquad
\widehat A(x)=\sum_{n\ge 0}a_n\frac{x^n}{n!}.
\]

普通生成函数与指数生成函数把序列编码为形式幂级数。形式运算首先依赖系数规则，并不自动要求讨论收敛；只有进入奇点分析、鞍点法或其他系数渐近方法时，解析条件才成为核心。精确公式、数值估计和渐近等价也不能互相冒名。

双射与双计数尤其能体现这一分支的认识论：好的计数答案不仅给出数值，还解释为什么两类对象同样多、为什么一个量被恰好计算了指定次数。容斥则把重叠结构组织为交替和：

\[
\left|\bigcup_{i=1}^{m}A_i\right|
=\sum_{\varnothing\ne I\subseteq\{1,\ldots,m\}}(-1)^{|I|+1}
\left|\bigcap_{i\in I}A_i\right|.
\]

这些公式在本档中只用于标明前辈工作的共同语言，不构成教程推导。

### 3. 已经形成的教材正典

| 正典模块 | 已稳定的核心内容 | 代表性档案入口 |
|---|---|---|
| 基本模型 | 加法与乘法原理；有序／无序；有放回／无放回；可区分／不可区分 | T1、T2、T4、T10 |
| 结构证明 | 双射、双计数、补集计数、反射与对应思想 | T2、T4、T6、T11 |
| 系数与恒等式 | 二项式、多项式系数、Vandermonde 型恒等式及其组合解释 | P1、P3、T3、T11 |
| 重叠与存在性 | 容斥、鸽巢原理及其适用条件 | T3、T4、T6 |
| 序列方法 | 递推、普通与指数生成函数、复合结构 | P4、T5、T6、T7 |
| 常见序列 | 分拆数、Stirling 数、Bell 数、Catalan 数及其模型转换 | T3、T6、T7、T8 |
| 对称计数 | 群作用、轨道、Burnside 引理、Pólya 与 de Bruijn 的加权方法 | P6、P7、P8、T2 |
| 反演与偏序接口 | 从经典容斥到偏序集 Möbius 反演 | P9、T6 |

“正典”并不意味着只有一本书或一种编排。Comtet、Aigner、Stanley、Wilf、van Lint–Wilson 等著作的层级与目标不同；它们共同证明的是教学体系已经成熟，而不是彼此可以无差别替代。中文教学可先用卢开澄、卢华明教材建立术语，再按需要进入生成函数、对称计数或偏序集方法。

### 4. 多地域谱系，而非单点发明故事

计数史不能被压缩成“ Pascal 发明了三角，随后欧洲建立组合学”的直线。印度韵律传统中的 Meru-prastāra、中国贾宪—杨辉—朱世杰的三角与垛积传统、伊斯兰世界尤其是 Ibn Munʿim 的组合分析、Levi ben Gershon 的排列组合与归纳论证，都必须进入档案。Pascal、Leibniz、Jacob Bernoulli、Euler 的贡献则放在这张更宽的地图上理解。

本档采用三项史学纪律：

- **分开对象**：数表、递推、组合解释、一般定理、证明方法和学科自我命名不是同一件事；
- **分开时间**：成稿年、首次刊印年、手稿年、翻译年、校勘版年与在线版年分别记录；
- **分开证据**：原文能支持什么就写什么，史学研究的解释不伪装成原文自述。

因此，“某传统已有同类表格”不自动等于“现代组合数学已在该地完整形成”；反过来，欧洲后期术语和理论的系统化也不能抹去更早的非欧洲成果。优先权问题应分解为具体结果、表示、证明和传播路径，而非举行一个含义不清的“最早发明”竞赛。

### 5. 封闭判断的四条反边界

**第一，初等计数不等于全部组合数学。** 极值组合、图论整体、设计理论、代数组合、拓扑组合与概率方法均有各自更宽的研究纲领。本档只收纳与有限集计数正典直接相关的接口。

**第二，教材闭合不等于问题闭合。** Dedekind 数、方格自回避游走、1324-avoiding permutations 与 Ramsey 数等例子说明，定义很短、对象很有限，精确值仍可能未知。开放问题在《测绘》中只作反边界和状态示范，不转化为 C5 的新施工任务。

**第三，有限可算不等于高效可算。** Valiant 的永久与 #P 工作、Toda 定理以及近似计数研究表明，计数复杂性拥有独立理论。FP、#P、精确计数、随机近似与 FPRAS 不可混写。

**第四，计数不等于概率。** 古典概率常以“有利场合数／全部等可能场合数”为入口，但样本空间、等可能假设与概率公理必须另行给出。生成函数可以服务概率论，并不意味着计数分支吞并概率论。

### 6. 与旧接轨区的重新划界

旧登记把生成函数整体列为接轨区，容易造成一个误会：仿佛最基本的生成函数也不属于初等计数。现代教材的实际分工更合理：

- **留在 C5 正典地图**：形式普通生成函数、形式指数生成函数、基本乘积与复合规则、由递推得到生成函数、由生成函数恢复系数；
- **进入进阶接轨**：奇点分析、鞍点法、系统渐近展开、复杂的解析与概率生成函数方法；
- **进入概率论**：概率模型、随机变量、极限定理及不以计数为核心的随机结构；
- **进入算法与复杂性**：输入输出约定、精确与近似算法、计数复杂性类及归约证明。

这只是档案边界澄清，不改变 C5 的 L2 状态，也不要求另建生成函数教程。

### 7. 建议使用方式

若目的是补课，可按“基本模型 → 双射与双计数 → 容斥与递推 → 生成函数 → 特殊序列 → 对称计数”的顺序使用 T1、T10、T2、T5、T6，再按研究需要进入 T7、T8、T9。若目的是核对史学，应先读 H1—H9，再对照 P1—P9 的原典或馆藏版本。若目的是判断一个有限计数问题是否“显然可算”，应同时阅读 F1—F8，而不能只查排列组合公式。

开放问题状态必须带日期与证据层级阅读。期刊定理、作者预印本、计算机辅助证明、形式化验证、数值估计与未解决问题在档案中分别标记；网络访问失败、限流或搜索零结果则只说明当次检索状态，不能反向证明文献不存在。

**结论**：C5 维持 L2 教程闭合。需要保存的不是另一套排列组合讲义，而是一张可追溯的知识地图：它既承认基础计数教学的成熟，也保留现代枚举理论在精确值、增长率、算法与复杂性上的真实困难。

# English Version

> **Document type**: archival supplementation of prior work for the closed branch C5; neither a reopening of construction nor a formal tutorial.
>
> **Status snapshot**: 3 December 2026.
>
> **Companion documents**: *Survey* and *Monographs and Primary Sources*.

### 0. Archival identity

| Item | Record in this archive |
|---|---|
| Branch | Elementary Enumeration |
| Code | C5 |
| Closure level | L2: tutorial closure |
| Former registry rationale | “Permutations and combinations, the binomial theorem, and standard counting models already have a complete textbook system.” |
| Former interfaces | Generating functions, asymptotic analysis, probability theory |
| Work in this round | Organize the existing scholarly lineage, canonical textbooks, primary sources, modern boundaries, and representative open problems |
| Exclusions | No “axioms–theorems–methods–exercises” tutorial; no amendment of the registry; no reopening of the branch |

The L2 judgment is that **the core concepts, standard models, and proof vocabulary of this foundational teaching area already possess a stable and ample textbook canon, so this project need not manufacture another tutorial.** It is not a judgment that all enumerative combinatorics has been solved, and it certainly does not close computational complexity, particular integer sequences, or research frontiers.

This archive adds one necessary clarification to the former rationale. The registry entry explicitly named only permutations and combinations, the binomial theorem, and standard counting models. Bijections, inclusion–exclusion, recurrences, formal generating functions, and enumeration under symmetry are included in the present canonical map because they are already standard components of elementary enumeration textbooks, not because C5 is being expanded into all of combinatorics. The clarification remains local to the C5 archive; any corresponding registry amendment requires separate maintainer review.

### 1. What this branch studies

Elementary enumeration asks how many finite objects satisfy explicitly stated rules, and how that question can be answered by a verifiable structure. Typical objects include finite sets and functions, permutations, combinations, subsets, words, integer partitions, set partitions, paths, colorings, and configurations with symmetry.

At least four tasks must be distinguished under the broad heading of “enumeration”:

1. **Counting**: determine a cardinality, recurrence, generating function, or other exact description;
2. **Exhaustive listing**: generate every object without repetition or omission in a determinate order;
3. **Ranking and unranking**: convert between objects and their indices;
4. **Random generation**: sample from a specified distribution, often with exact uniformity or a proven approximation guarantee.

A finite set may be listable in principle without admitting any practically feasible algorithm. Input size, output size, running time, space, randomness, and error guarantees must be stated separately. Thus “this is a finite counting problem” and “this is easy to compute” are not equivalent statements.

### 2. Canonical forms of an answer

Elementary enumeration does not privilege closed forms alone. An answer may be an exact integer, a finite sum, a recurrence, a generating function, a bijective proof, an asymptotic formula, or an approximation with a stated error guarantee. These carry different evidential content.

\[
A(x)=\sum_{n\ge 0}a_nx^n,\qquad
\widehat A(x)=\sum_{n\ge 0}a_n\frac{x^n}{n!}.
\]

Ordinary and exponential generating functions encode sequences as formal power series. Formal manipulation initially depends on coefficient rules and does not automatically require convergence. Analytic hypotheses become central only when one enters singularity analysis, saddle-point methods, or other techniques for coefficient asymptotics. Exact formulas, numerical estimates, and asymptotic equivalences must not be substituted for one another.

Bijection and double counting reveal the epistemology of the field particularly clearly. A good enumerative answer does more than produce a number: it explains why two kinds of objects are equinumerous or why a quantity has been counted exactly the stated number of times. Inclusion–exclusion organizes overlap into an alternating sum:

\[
\left|\bigcup_{i=1}^{m}A_i\right|
=\sum_{\varnothing\ne I\subseteq\{1,\ldots,m\}}(-1)^{|I|+1}
\left|\bigcap_{i\in I}A_i\right|.
\]

These formulas appear here only to identify the shared language of prior work; they are not tutorial derivations.

### 3. The established textbook canon

| Canonical module | Stabilized core | Representative archival entries |
|---|---|---|
| Basic models | Sum and product rules; ordered／unordered; with／without replacement; distinguishable／indistinguishable | T1, T2, T4, T10 |
| Structural proofs | Bijection, double counting, complementary counting, reflection and correspondence arguments | T2, T4, T6, T11 |
| Coefficients and identities | Binomial and multinomial coefficients, Vandermonde-type identities, and their combinatorial interpretations | P1, P3, T3, T11 |
| Overlap and existence | Inclusion–exclusion, the pigeonhole principle, and their hypotheses | T3, T4, T6 |
| Sequential methods | Recurrences, ordinary and exponential generating functions, and combinatorial composition | P4, T5, T6, T7 |
| Standard sequences | Partition numbers, Stirling numbers, Bell numbers, Catalan numbers, and translations among their models | T3, T6, T7, T8 |
| Enumeration under symmetry | Group actions, orbits, Burnside’s lemma, and the weighted methods of Pólya and de Bruijn | P6, P7, P8, T2 |
| Inversion and the poset interface | From classical inclusion–exclusion to Möbius inversion on partially ordered sets | P9, T6 |

“Canonical” does not mean that one book or one organization is uniquely correct. Comtet, Aigner, Stanley, Wilf, and van Lint–Wilson address different levels and purposes. Their coexistence demonstrates the maturity of the teaching system, not their unrestricted interchangeability. For Chinese-language study, the textbook by Lu Kai-cheng and Lu Hua-ming supplies a terminological foundation, after which generating functions, symmetry, or poset methods can be added as needed.

### 4. A multi-regional lineage rather than a single-invention story

The history cannot be reduced to a straight line in which “Pascal invented the triangle and Europe subsequently created combinatorics.” The Meru-prastāra tradition in Indian prosody, the Chinese traditions associated with Jia Xian, Yang Hui, and Zhu Shijie, combinatorial analysis in the Islamicate world—especially Ibn Munʿim—and Levi ben Gershon’s work on permutations, combinations, and inductive argument all belong in the archive. Pascal, Leibniz, Jacob Bernoulli, and Euler are then situated within this wider map.

Three historiographical rules govern this archive:

- **Separate the objects**: a numerical table, a recurrence, a combinatorial interpretation, a general theorem, a proof method, and the self-naming of a discipline are not the same achievement;
- **Separate dates**: composition, first printing, manuscript production, translation, critical edition, and online release receive distinct dates;
- **Separate evidence**: claims are limited to what a primary text supports, while a historian’s interpretation is not disguised as the author’s own statement.

Consequently, the presence of an analogous table in one tradition does not by itself prove that modern combinatorics had already been fully formed there. Conversely, later European systematization of terminology and theory cannot erase earlier non-European achievements. Priority disputes should be decomposed into particular results, representations, proofs, and transmission routes rather than treated as an ill-defined contest for “first invention.”

### 5. Four counter-boundaries to the closure judgment

**First, elementary enumeration is not all of combinatorics.** Extremal combinatorics, graph theory as a whole, design theory, algebraic combinatorics, topological combinatorics, and the probabilistic method each possess broader research programs. Only interfaces directly tied to the finite-set enumeration canon are retained here.

**Second, tutorial closure is not problem closure.** Dedekind numbers, square-lattice self-avoiding walks, 1324-avoiding permutations, and Ramsey numbers show that very short definitions and finite objects can coexist with unknown exact values. Open problems appear in the *Survey* only as counter-boundaries and status examples; they do not become new C5 construction tasks.

**Third, finite computability is not efficient computability.** Valiant’s work on the permanent and #P, Toda’s theorem, and research on approximate counting demonstrate that counting complexity is an independent theory. FP, #P, exact counting, randomized approximation, and FPRAS must not be conflated.

**Fourth, counting is not probability.** Classical probability often begins with “favorable equally likely cases divided by all equally likely cases,” but the sample space, equiprobability assumption, and probability axioms require separate specification. Generating functions can serve probability theory without making probability theory part of the enumeration branch.

### 6. Re-drawing the former interfaces

The old registry placed generating functions as a whole in the interface area, which could misleadingly suggest that even their most elementary forms lie outside elementary enumeration. Actual textbook practice supports a finer division:

- **Retained in the C5 canonical map**: formal ordinary and exponential generating functions, basic product and composition rules, passage from recurrences to generating functions, and recovery of coefficients;
- **Advanced interfaces**: singularity analysis, saddle-point methods, systematic asymptotic expansions, and advanced analytic or probabilistic generating-function techniques;
- **Probability theory**: probability models, random variables, limit theorems, and random structures not centered on counting;
- **Algorithms and complexity**: input／output conventions, exact and approximate algorithms, counting complexity classes, and reduction proofs.

This is an archival boundary clarification only. It neither changes the L2 status of C5 nor calls for a separate generating-functions tutorial.

### 7. Recommended use

For foundational study, a workable route is “basic models → bijection and double counting → inclusion–exclusion and recurrences → generating functions → special sequences → enumeration under symmetry,” using T1, T10, T2, T5, and T6 before proceeding as needed to T7, T8, and T9. For historiographical checking, begin with H1–H9 and then compare P1–P9 in primary or library-held versions. To decide whether a finite counting problem is “obviously computable,” consult F1–F8 as well as formulas for permutations and combinations.

Open-problem statements must always be read with their dates and evidential levels. Journal theorems, author preprints, computer-assisted proofs, formal verification, numerical estimates, and unresolved problems are marked separately. A network failure, rate limit, or empty search result records only the status of that attempt; it never proves that a source does not exist.

**Conclusion**: C5 remains closed at L2 for tutorial purposes. What deserves preservation is not another set of permutation-and-combination notes but a traceable map of knowledge—one that recognizes the maturity of basic enumeration teaching while retaining the genuine modern difficulties surrounding exact values, growth rates, algorithms, and complexity.
