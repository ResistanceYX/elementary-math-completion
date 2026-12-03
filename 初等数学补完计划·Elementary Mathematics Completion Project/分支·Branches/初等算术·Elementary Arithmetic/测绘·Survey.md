# C0 初等算术 · 测绘

> 版本：v0.1｜状态快照：2026-12-03  
> 目标：整理前辈学术工作，绘制对象、理论、成果、未决问题与接轨区；不展开教材证明。  
> 配套文献：《专著与原始文献·Monographs and Primary Sources.md》。

---

# 中文版本

## 0. 版图总览

C0 不是一张“算术知识点清单”，而是三层版图：

1. **对象层**：自然数、整数及其加法、乘法、序、整除、素数、同余和丢番图问题。
2. **形式化层**：归纳、递归、公理系统及其强弱分级；代表系统包括 Presburger 算术、Skolem 算术、Q、PRA、PA 与 Th(ℕ)。
3. **元数学层**：这些系统的完备性、可判定性、证明强度、可计算内容、独立命题和模型。

六条学术传统共同构成 C0：**古典数论 → 公理化 → 可判定片段 → 不完全性与可计算性 → 证明论与独立命题 → 非标准模型**。其中任何一条都不能单独代表全部初等算术。

**总边界判断**：保留 C0＝∞，但必须写成关于“一致、有效公理化且足够强的形式系统”的命题，而不是“算术整体不可研究”的泛化口号。∞ 也不排除局部片段达到 L2 或 L3。

## 1. 对象与判据

### 1.1 本项目中的“初等算术”

本项目采用工具判据，而非学段判据。一个内容是否属于 C0，取决于其陈述与证明能否避免极限、连续性公理、超出归纳法的无穷构造和抽象代数结构，而不取决于它是否出现在中小学课程中。

因此：

- 欧几里得算法、整除与同余、二次互反律的初等表述可进入对象层；
- PA 的一阶句子可在对象层被陈述，关于 PA 的证明强度和模型则属于元数学层或接轨区；
- 素数定理虽然存在“初等证明”，其标准陈述包含渐近与极限概念，不能只因证明名称而归入本项目定义的初等数学；
- Collatz 猜想具有算术陈述，但核心方法属于迭代与递推，主登记仍在 B2，C0 只留交叉引用。

### 1.2 三种“算术”不可混淆

| 用法 | 含义 | 典型内容 |
|---|---|---|
| 课程意义的算术 | 数的表示、运算和基础应用 | 位值制、四则运算、分数与比例 |
| 数论意义的初等算术 | 整数及其可有限陈述的性质 | 整除、素数、同余、丢番图方程 |
| 逻辑意义的算术理论 | 在指定语言与公理下研究可证性 | Q、PRA、PA、Th(ℕ)、可判定片段 |

本测绘以后两者为主，不重写课程教材。

## 2. 前辈工作年表

年表记录“对版图产生结构性影响的工作”，不是算术通史。原始论文的完整书目信息见配套文献文档。

| 时期 | 人物与著作 | 对 C0 版图的作用 |
|---|---|---|
| 约公元前 300 年 | 欧几里得《几何原本》第 VII—IX 卷 | 系统呈现整除、比例、素数与辗转相除传统；为后来的整数理论提供古典语料。 |
| 约 3—5 世纪，成书年代有争议 | 《孙子算经》“物不知数” | 给出具体联立同余问题及解法，是中国剩余定理史的重要语料；不能直接等同于现代一般定理的完整陈述。 |
| 1247 | 秦九韶《数书九章》 | 以“大衍求一术”系统处理同余问题，代表中国古典同余算法传统。 |
| 1801 | 高斯《算术研究》 | 以同余记号、二次剩余、二次型等建立现代数论的系统性典范。 |
| 1888 | Richard Dedekind，*Was sind und was sollen die Zahlen?* | 从自然数结构、归纳与递归刻画算术基础；与后来的二阶 Peano 公理范畴性传统相连。 |
| 1889 | Giuseppe Peano，*Arithmetices principia, nova methodo exposita* | 以符号逻辑陈述自然数公理，形成 Peano 公理化传统。 |
| 1900／1902 | David Hilbert，数学问题第二题 | 将算术公理的一致性问题提升为基础研究纲领。 |
| 1923 | Thoralf Skolem，原始递归算术奠基工作 | 以原始递归方式发展初等算术，构成 PRA 与有穷主义研究的重要源头。 |
| 1929／1930 | Mojżesz Presburger | 证明只有加法的整数算术完备且可判定；论文于 1929 年会议报告、1930 年收入会议录。 |
| 1930 | Thoralf Skolem | 证明只有乘法的正整数算术可判定，显示“含乘法”并非不完全性的充分条件。 |
| 1931 | Kurt Gödel | 发表第一、第二不完备定理的原始论文，改变形式算术与证明论的边界。 |
| 1933／1934 | Thoralf Skolem | 构造算术的非标准模型，说明一阶形式化不能以范畴性锁定标准自然数。 |
| 1934／1939 | Hilbert—Bernays，《数学基础》两卷 | 系统整理形式算术、递归与证明论，是战前元数学的重要总集。 |
| 1936 | Gerhard Gentzen | 发表 PA 一致性证明；以到达 ε₀ 的超限归纳原则为关键附加工具，开创序数分析传统。 |
| 1936 | J. Barkley Rosser | 加强第一不完备定理的表述，将 Gödel 原证明中的 ω-一致性条件弱化为通常一致性条件。 |
| 1944 | Reuben L. Goodstein | 证明 Goodstein 序列终止定理，将有限数列与 ε₀ 以下序数表示联系起来。 |
| 1950／1952 | Raphael M. Robinson | 提出有限公理化的 Robinson 算术 Q；成为本质不可判定与不完全性研究的弱基座。 |
| 1952 | Stephen C. Kleene，《元数学导论》 | 系统整合适归函数、形式系统与 Gödel 结果，形成后续教学标准。 |
| 1961 | Davis—Putnam—Robinson | 证明指数丢番图方程可解性不可判定，为 Hilbert 第十问题的负解完成关键一步。 |
| 1970 | Yuri Matiyasevich | 补上 Fibonacci 关系的关键构造，完成 MRDP 定理：一般丢番图方程可解性不可算法判定。 |
| 1977 | Jeff Paris—Leo Harrington | 给出自然有限组合形式的 PA 独立命题，即加强的有限 Ramsey 型命题。 |
| 1982 | Laurie Kirby—Jeff Paris | 证明 Goodstein 定理不在 PA 中可证，建立模型论方法与快速增长函数传统之间的重要联系。 |
| 1991—1998 | Kaye、Hájek—Pudlák、Buss 等专著 | 将 PA 模型论、一阶算术元数学与证明论整理为现代研究入口。 |

## 3. 核心成果地图

### 3.1 古典与初等数论传统

| 成果群 | 前辈工作 | 在 C0 中的位置 |
|---|---|---|
| 整除与算法 | 欧几里得传统 | 算术算法与可计算性的史前层；不重写为算法教程。 |
| 素数与唯一分解 | 欧几里得语料；高斯的系统化 | 乘法结构的核心；为后来的算术表示与编码提供直觉背景。 |
| 同余与中国剩余问题 | 《孙子算经》、秦九韶、高斯 | 连接古典算法、现代初等数论与加法结构。 |
| 二次剩余与二次型 | 高斯 1801 | 初等数论正典；其后续代数化方向进入接轨区。 |
| 丢番图问题 | 古典数论至现代 MRDP | 既包含具体方程研究，也包含一般可解性算法的负结果。 |

### 3.2 公理化与形式系统

- **Dedekind（1888）**：自然数不是仅靠计算规则给出，而可由后继、归纳与递归结构刻画。全二阶语义下的 Peano 公理具有范畴性，但全二阶语义不是一个具有完备有效证明系统的替代品。
- **Peano（1889）**：提供符号化公理陈述。现代 PA 与其历史原文有关，但不能把当代一阶 PA 的全部形式细节原样倒投到 Peano 文本。
- **Skolem（1923）与 PRA**：以原始递归函数及受限归纳形成重要弱基座，常用于有穷主义或元数学背景理论。
- **Robinson Q（1950/1952）**：公理很少且没有完整归纳图式，却足以表达足够递归内容，成为不完全性与本质不可判定性的标准弱理论。

### 3.3 不完全性、不可判定性与不可解性

- **Gödel（1931）与 Rosser（1936）**：不完备性关于指定形式系统中的可证性，不是关于“绝对不可证明”的断言。
- **第二不完备定理**：满足适当条件的一致理论不能在自身内部证明其标准化的一致性句子；这不排除在更强或不同前提的元理论中证明一致性。
- **MRDP（1961—1970）**：不存在统一算法判定任意整系数多项式方程是否有整数解。它不排除特定方程或特定方程族存在判定算法。
- **真算术 Th(ℕ)**：作为标准模型中全部真一阶句子的集合是完备的，但其复杂度高，不可判定且不可有效公理化。完备性因此不自动等于可教学化或可机械化。

### 3.4 证明论与自然独立命题

- **Gentzen（1936）**：PA 一致性可在适当基础理论上借助 ε₀ 的超限归纳证明；这给出了“超出 PA、但可精确描述”的证明论标尺。
- **Gentzen（1943）**：研究纯数论中超限归纳初始情形的可证与不可证性。它不能取代 1936 年作为 PA 首个已发表一致性证明的出处。
- **Paris—Harrington（1977）**：加强的有限 Ramsey 型命题在标准自然数中为真而不在 PA 中可证，是自然有限组合独立性的代表。
- **Goodstein（1944）／Kirby—Paris（1982）**：终止定理由 Goodstein 证明；其 PA 不可证性由 Kirby—Paris 证明。两项工作相隔近四十年，必须分开署名。

### 3.5 非标准模型

Skolem（1933/1934）的非标准模型工作表明，一阶算术公理不能排除含“非标准自然数”的模型。后来 PA 模型论进一步研究模型的序结构、端扩张、饱和性与可计算性。该传统与 C0 的对象层相连，但方法主要属于模型论接轨区；本包只登记 Kaye、Smoryński、Hájek—Pudlák 等入口，不展开技术正文。

## 4. 代表系统对照

| 系统或理论 | 语言／归纳特征 | 关键状态 | 测绘结论 |
|---|---|---|---|
| Presburger 算术 | 加法，不含乘法 | 完备、可判定（Presburger 1929/1930） | 局部可达到 L3；反驳“凡算术皆不可判定”的泛化。 |
| Skolem 算术 | 正整数乘法，不含加法 | 可判定（Skolem 1930） | 乘法单独存在不足以触发 Gödel 型现象。 |
| PRA | 原始递归函数；通常采用无约束量词归纳的表述 | 重要弱基座；不穷尽全部一阶算术真理 | 适合元数学背景与有穷主义讨论。 |
| Robinson Q | 加、乘、后继；有限条公理；无完整归纳图式 | 本质不可判定；在标准条件下不完全 | 足够弱又足够强的边界基点。 |
| PA | Q 的基本内容加一阶归纳图式 | 可有效公理化；一致时不完全；不可判定 | C0＝∞ 的主要形式系统依据。 |
| Th(ℕ) | 标准自然数模型中全部真一阶算术句子 | 完备；不可判定；不可有效公理化 | “全部真句子”与“可生成全部定理”必须分开。 |
| 全二阶语义下的 Peano 公理 | 二阶归纳，采用全二阶语义 | 范畴性；无与之匹配的完备有效证明系统 | 属基础与二阶逻辑接轨区，不是绕开不完备性的简单办法。 |

**关键判读**：Gödel 现象不是由“自然数”“加法”或“乘法”任一单词触发，而取决于语言、可表达内容、公理和逻辑共同形成的系统强度。

## 5. 未决、不可判定、独立：三栏问题图谱

| 状态 | 准确含义 | C0 示例 | 不应推出的结论 |
|---|---|---|---|
| 未决（open） | 当前学界尚无被接受的答案 | 截至本快照，二元 Goldbach 猜想、孪生素数猜想仍列为未决问题 | 不能推出它们独立于 PA 或 ZFC。 |
| 一般问题类不可判定 | 不存在对类中每个输入都给出正确答案的单一算法 | 全体丢番图方程的整数可解性（MRDP） | 不能推出每个具体方程都无算法可解。 |
| 命题独立于理论 T | T 既不证明该命题，也不证明其否定 | 在适当条件下，某些 Gödel／Rosser 命题；Paris—Harrington 命题相对于 PA | 不能改写成“任何理论都无法证明”。 |
| 命题在 T 中不可证 | 仅断言 T 不能证明该命题 | Goodstein 定理相对于 PA（Kirby—Paris 1982） | 若未同时证明否定也不可证，不应自动使用“独立”一词。 |

开放问题只用于显示研究前沿，不是 C0＝∞ 的逻辑依据。它们的状态需要按日期复核，而 Gödel、MRDP 等定理是稳定成果。

## 6. 接轨区

1. **证明论与序数分析**：Gentzen、ε₀、证明论序数、快速增长函数；向前接 Takeuti、Buss、Pohlers。
2. **可计算性与递归论**：原始递归、一般递归、可枚举集、MRDP；向前接 Kleene、Davis、Matiyasevich。
3. **模型论**：非标准模型、端扩张、饱和模型；向前接 Kaye、Kossak—Schmerl。
4. **弱算术与计算复杂性**：有界算术、证明复杂性与命题证明系统；向前接 Buss、Krajíček。
5. **反推数学与二阶算术**：研究定理所需的集合存在公理强度；向前接 Simpson。
6. **解析与代数数论**：极限、L 函数、数域与代数结构超出 C0 工具边界，但许多命题可回溯到整数问题。
7. **B2 迭代与递推**：Collatz、算术动力学和递推序列共享对象，但方法主档归 B2。

## 7. 旧登记校正与保留意见

### 7.1 必须校正

- 将“Gentzen 1943 以 ε₀ 证 PA 无矛盾”改为“Gentzen 1936 发表 PA 一致性证明；1938 年另有版本，1943 年论文处理相关超限归纳问题”。
- 将“Goodstein 独立性由 Paris—Harrington 1977 重新发现并推广”改为“Goodstein 定理的 PA 不可证性由 Kirby—Paris 1982 证明；Paris—Harrington 1977 是另一项有限组合独立性结果”。
- 将“任何含 PA 的递归可公理系统皆存在真而不可证命题”补足一致性、语言与可解释性等条件，避免无条件泛化。

### 7.2 保留意见

“C0＝∞”可作为本项目的管理裁决保留，但它不表示整个 C0 的每个子领域都不可闭合。Presburger、Skolem 等片段具有明确的完备或可判定结果，未来若建立子分支，应单独定级，不继承总标签而掩盖局部状态。

## 8. 后续补档候选（不属于教程施工）

- 对 Dedekind、Peano、Hilbert—Bernays 的原文版本与中译情况做逐版书目核对。
- 增补中国古典同余算法的原文、现代校勘和英文研究文献，避免只以现代定理倒写历史。
- 单列有界算术与弱算术谱系，但须先明确其是否属于 C0 元数学补档或独立候选分支。
- 扩充非标准模型与反推数学的现代专著导引。
- 对开放问题状态建立带日期的复核记录，不将猜想状态混入定理表。

## 9. 本轮测绘验收结论

本包已给出：对象定义、历史语料、核心定理地图、代表系统对照、开放问题与逻辑状态区分、可判定性状态、接轨位置、旧登记校正项及专著导引。它完成的是**前辈工作测绘 v0.1**，不是 C0 正文、习题体系或新的公理系统。

---

# English Version

## 0. Overview of the Territory

C0 is not a checklist of school-arithmetic facts. It has three layers:

1. **Object layer**: natural numbers and integers, together with addition, multiplication, order, divisibility, primes, congruences and Diophantine problems.
2. **Formal layer**: induction, recursion, axiomatic systems and their comparative strength; representative systems include Presburger arithmetic, Skolem arithmetic, Q, PRA, PA and Th(ℕ).
3. **Metamathematical layer**: completeness, decidability, proof strength, computable content, independence and models of these systems.

Six traditions jointly constitute C0: **classical number theory → axiomatization → decidable fragments → incompleteness and computability → proof theory and independence → nonstandard models**. No single strand represents the whole territory.

**Boundary judgment**: retain C0 = ∞, but formulate it as a claim about consistent, effectively axiomatized and sufficiently strong formal systems, not as the slogan that arithmetic as a whole cannot be investigated. The label does not prevent local fragments from attaining L2 or L3.

## 1. Objects and Criteria

### 1.1 “Elementary arithmetic” in this project

The project uses a tool criterion rather than an educational-level criterion. Membership in C0 depends on whether statement and proof can avoid limits, continuity axioms, infinite constructions beyond induction and abstract algebraic structures, not on whether the material appears in school.

Accordingly:

- The Euclidean algorithm, divisibility, congruences and elementary formulations of quadratic reciprocity may enter the object layer.
- First-order sentences of PA can be stated at the object layer, while the proof strength and models of PA belong to the metamathematical layer or a junction zone.
- The prime number theorem has an “elementary proof,” but its standard statement involves asymptotic and limiting notions; the name of the proof alone does not make the result elementary under this project's criterion.
- The Collatz conjecture has an arithmetical statement, but its principal methods belong to iteration and recurrence. Its main registration remains in B2, with only a cross-reference in C0.

### 1.2 Three senses of “arithmetic”

| Usage | Meaning | Typical contents |
|---|---|---|
| Curricular arithmetic | Representation, operations and elementary applications of numbers | Place value, four operations, fractions and ratios |
| Arithmetical number theory | Finitely expressible properties of integers | Divisibility, primes, congruences and Diophantine equations |
| Arithmetic theories in logic | Provability in a specified language and axiom system | Q, PRA, PA, Th(ℕ) and decidable fragments |

This survey emphasizes the latter two and does not rewrite a school curriculum.

## 2. Chronology of Prior Work

The chronology records works that changed the structure of the territory; it is not a comprehensive history of arithmetic. Full bibliographic details appear in the companion literature document.

| Period | Person or work | Contribution to the C0 map |
|---|---|---|
| c. 300 BCE | Euclid, *Elements*, Books VII–IX | A systematic classical corpus on divisibility, proportion, primes and the Euclidean algorithm. |
| c. third–fifth century, dating disputed | *Sunzi Suanjing*, the “unknown number” problem | A concrete simultaneous-congruence problem and solution; it should not be identified without qualification with the full modern general theorem. |
| 1247 | Qin Jiushao, *Mathematical Treatise in Nine Sections* | The Dayan method systematized congruence computations and represents the classical Chinese algorithmic tradition. |
| 1801 | Gauss, *Disquisitiones Arithmeticae* | A systematic modern canon of congruences, quadratic residues and quadratic forms. |
| 1888 | Richard Dedekind, *Was sind und was sollen die Zahlen?* | A structural account of natural numbers, induction and recursion, connected with the later categoricity tradition for second-order Peano axioms. |
| 1889 | Giuseppe Peano, *Arithmetices principia, nova methodo exposita* | A symbolic-logical formulation of natural-number axioms. |
| 1900／1902 | David Hilbert, the second problem | Consistency of arithmetical axioms became a central foundational programme. |
| 1923 | Thoralf Skolem, foundational work on primitive recursive arithmetic | Developed elementary arithmetic by primitive recursive reasoning, an important source of PRA and finitist investigations. |
| 1929／1930 | Mojżesz Presburger | Proved additive integer arithmetic complete and decidable; reported at the 1929 congress and published in its 1930 proceedings. |
| 1930 | Thoralf Skolem | Proved multiplicative arithmetic of positive integers decidable, showing that multiplication alone is not sufficient for Gödelian incompleteness. |
| 1931 | Kurt Gödel | Published the original incompleteness paper, transforming the boundaries of formal arithmetic and proof theory. |
| 1933／1934 | Thoralf Skolem | Constructed nonstandard models of arithmetic, demonstrating that first-order formalization does not categorically isolate the standard natural numbers. |
| 1934／1939 | Hilbert–Bernays, *Grundlagen der Mathematik*, two volumes | A major systematic synthesis of formal arithmetic, recursion and proof theory. |
| 1936 | Gerhard Gentzen | Published a consistency proof of PA using, over an appropriate base, transfinite induction up to ε₀; this initiated the ordinal-analysis tradition. |
| 1936 | J. Barkley Rosser | Strengthened the first incompleteness theorem by replacing Gödel's original ω-consistency hypothesis with ordinary consistency. |
| 1944 | Reuben L. Goodstein | Proved the termination of Goodstein sequences, relating finite numerical sequences to ordinal notations below ε₀. |
| 1950／1952 | Raphael M. Robinson | Introduced the finitely axiomatized Robinson arithmetic Q, a weak base for essential undecidability and incompleteness. |
| 1952 | Stephen C. Kleene, *Introduction to Metamathematics* | A standard synthesis of recursive functions, formal systems and Gödel's results. |
| 1961 | Davis–Putnam–Robinson | Proved undecidability for exponential Diophantine solvability, a decisive stage toward the negative solution of Hilbert's tenth problem. |
| 1970 | Yuri Matiyasevich | Supplied the crucial Fibonacci-relation construction, completing the MRDP theorem: no general algorithm decides Diophantine solvability. |
| 1977 | Jeff Paris–Leo Harrington | Exhibited a mathematically natural finite combinatorial principle independent of PA, namely a strengthened finite Ramsey-type statement. |
| 1982 | Laurie Kirby–Jeff Paris | Proved Goodstein's theorem unprovable in PA, linking model-theoretic methods with the fast-growing-function tradition. |
| 1991–1998 | Monographs by Kaye, Hájek–Pudlák, Buss and others | Organized PA model theory, first-order arithmetic metamathematics and proof theory into modern research entrances. |

## 3. Map of Core Results

### 3.1 Classical and elementary number theory

| Result group | Prior work | Position in C0 |
|---|---|---|
| Divisibility and algorithms | Euclidean tradition | A prehistory of arithmetic algorithms and computability; not rewritten here as an algorithms textbook. |
| Primes and unique factorization | Euclidean corpus; Gaussian systematization | Central multiplicative structure and background for later arithmetical representation and coding. |
| Congruences and Chinese remainder problems | *Sunzi Suanjing*, Qin Jiushao and Gauss | Connects classical algorithms, modern elementary number theory and additive structure. |
| Quadratic residues and forms | Gauss (1801) | Part of the elementary number-theoretic canon; later algebraic developments enter junction zones. |
| Diophantine problems | Classical number theory through MRDP | Includes both particular equations and the negative result for a universal solvability algorithm. |

### 3.2 Axiomatization and formal systems

- **Dedekind (1888)**: natural numbers can be characterized through successor, induction and recursion rather than computation rules alone. Under full second-order semantics, the Peano axioms are categorical, but full second-order semantics does not supply a complete effective proof system.
- **Peano (1889)**: supplied a symbolic axiomatic presentation. Modern PA is historically related to that text, but its present first-order details should not be projected verbatim onto Peano's original formulation.
- **Skolem (1923) and PRA**: primitive recursive functions and restricted induction provide an important weak base, frequently used in finitist and metamathematical contexts.
- **Robinson's Q (1950/1952)**: despite few axioms and no full induction scheme, Q expresses enough recursive content to serve as a standard weak theory for incompleteness and essential undecidability.

### 3.3 Incompleteness, undecidability and unsolvability

- **Gödel (1931) and Rosser (1936)**: incompleteness concerns derivability in a specified formal system, not “absolute unprovability.”
- **Second incompleteness theorem**: a consistent theory satisfying suitable conditions cannot prove its own standard consistency sentence internally. This does not preclude a consistency proof in a stronger metatheory or under additional principles.
- **MRDP (1961–1970)**: no single algorithm decides whether every polynomial equation with integer coefficients has an integer solution. Particular equations and particular families can still admit decision procedures.
- **True arithmetic Th(ℕ)**: the set of all first-order sentences true in the standard model is complete, but undecidable and not effectively axiomatizable. Completeness therefore does not automatically yield pedagogical or mechanical accessibility.

### 3.4 Proof theory and natural independence

- **Gentzen (1936)**: PA consistency can be proved over an appropriate base theory with transfinite induction up to ε₀, giving a precise proof-theoretic scale just beyond PA.
- **Gentzen (1943)**: investigated provability and unprovability of initial cases of transfinite induction in number theory. This does not replace 1936 as the citation for the first published PA consistency proof.
- **Paris–Harrington (1977)**: a strengthened finite Ramsey-type statement is true in the standard natural numbers but unprovable in PA, providing a representative natural finite-combinatorial independence phenomenon.
- **Goodstein (1944)／Kirby–Paris (1982)**: Goodstein proved the termination theorem; Kirby and Paris proved its unprovability in PA. Nearly four decades separate the two contributions, which must be credited separately.

### 3.5 Nonstandard models

Skolem's work (1933/1934) showed that first-order arithmetical axioms admit models containing “nonstandard natural numbers.” Later model theory of PA investigated order structure, end extensions, saturation and computability. This tradition connects with the C0 object layer, but its methods lie mainly in the model-theoretic junction zone. This package registers entrances through Kaye, Smoryński and Hájek–Pudlák without developing the technical theory.

## 4. Comparison of Representative Systems

| System or theory | Language／induction | Key status | Survey judgment |
|---|---|---|---|
| Presburger arithmetic | Addition, without multiplication | Complete and decidable (Presburger 1929/1930) | A local L3 territory; a counterexample to the claim that all arithmetic is undecidable. |
| Skolem arithmetic | Multiplication of positive integers, without addition | Decidable (Skolem 1930) | Multiplication alone is insufficient for the Gödelian phenomenon. |
| PRA | Primitive recursive functions; commonly formulated with quantifier-free induction | An important weak base; does not exhaust all first-order arithmetical truth | Suitable for metamathematical background and finitist discussion. |
| Robinson Q | Successor, addition and multiplication; finitely many axioms; no full induction scheme | Essentially undecidable and, under standard conditions, incomplete | A weak yet sufficiently expressive boundary point. |
| PA | Basic Q content plus the first-order induction scheme | Effectively axiomatized; incomplete if consistent; undecidable | The main formal-system basis for C0 = ∞. |
| Th(ℕ) | All first-order arithmetical sentences true in the standard model | Complete, undecidable and not effectively axiomatizable | Separate “all true sentences” from “an effectively generated set of theorems.” |
| Peano axioms under full second-order semantics | Second-order induction with full semantics | Categorical, without a matching complete effective proof system | A junction with foundations and second-order logic, not a simple escape from incompleteness. |

**Key judgment**: Gödelian phenomena are not triggered by the words “natural numbers,” “addition” or “multiplication” in isolation. They depend on the combined expressive and deductive strength of language, axioms and logic.

## 5. Open, Undecidable and Independent: A Three-Column Problem Map

| Status | Precise meaning | C0 example | What does not follow |
|---|---|---|---|
| Open | No answer currently accepted by the scholarly community | As of this snapshot, the binary Goldbach and twin-prime conjectures remain registered as open | They are not thereby independent of PA or ZFC. |
| A general problem class is undecidable | No single algorithm correctly answers every input in the class | Solvability of arbitrary Diophantine equations over the integers (MRDP) | It does not follow that every particular equation is algorithmically unsolvable. |
| A sentence is independent of T | T proves neither the sentence nor its negation | Suitable Gödel／Rosser sentences; the Paris–Harrington principle relative to PA | It is not “unprovable in every theory.” |
| A sentence is unprovable in T | T does not prove the sentence | Goodstein's theorem relative to PA (Kirby–Paris 1982) | Do not automatically call it independent unless unprovability of the negation is also established. |

Open problems indicate research frontiers; they are not the logical basis for C0 = ∞. Their status requires dated review, whereas results such as Gödel's theorems and MRDP are stable.

## 6. Junction Zones

1. **Proof theory and ordinal analysis**: Gentzen, ε₀, proof-theoretic ordinals and fast-growing functions; onward to Takeuti, Buss and Pohlers.
2. **Computability and recursion theory**: primitive recursion, general recursion, computably enumerable sets and MRDP; onward to Kleene, Davis and Matiyasevich.
3. **Model theory**: nonstandard models, end extensions and saturation; onward to Kaye and Kossak–Schmerl.
4. **Weak arithmetic and computational complexity**: bounded arithmetic, proof complexity and propositional proof systems; onward to Buss and Krajíček.
5. **Reverse mathematics and second-order arithmetic**: measuring the set-existence principles required by theorems; onward to Simpson.
6. **Analytic and algebraic number theory**: limits, L-functions, number fields and algebraic structures exceed the C0 tool boundary, although many questions originate in integers.
7. **B2 iteration and recurrence**: Collatz, arithmetic dynamics and recurrent sequences share objects with C0, but their methodological home remains B2.

## 7. Corrections and Reservations Concerning the Old Registry

### 7.1 Required corrections

- Replace “Gentzen (1943) proved PA consistent using ε₀” with “Gentzen published a PA consistency proof in 1936; another version appeared in 1938, while the 1943 paper treats related transfinite-induction questions.”
- Replace “Goodstein independence was rediscovered and generalized by Paris–Harrington (1977)” with “Kirby–Paris (1982) proved Goodstein's theorem unprovable in PA; Paris–Harrington (1977) is a separate finite-combinatorial independence result.”
- Qualify “every recursively axiomatized system containing PA has a true unprovable sentence” with the appropriate consistency, language and interpretability conditions.

### 7.2 Reservation

C0 = ∞ may remain a project-level administrative judgment, but it does not imply that every subfield is unclosable. Presburger and Skolem fragments have precise completeness or decidability results. If subbranches are later created, they should receive separate assessments rather than inheriting a label that obscures their local status.

## 8. Optional Future Archival Additions

- Collate original editions and Chinese translations of Dedekind, Peano and Hilbert–Bernays.
- Add primary texts, modern critical editions and English-language scholarship for the classical Chinese congruence tradition, rather than projecting modern formulations backwards.
- Consider a separate map of bounded and weak arithmetic after deciding whether it belongs to C0's metamathematical archive or to an independent candidate branch.
- Expand the modern bibliography for nonstandard models and reverse mathematics.
- Maintain dated status checks for open problems and keep conjectures separate from the theorem table.

## 9. Acceptance Conclusion for This Survey

The package supplies object definitions, a historical corpus, a core-theorem map, a comparison of formal systems, distinctions among open and logical statuses, decidability information, junctions, corrections to the old registry and a monograph guide. It completes **Prior-Work Survey v0.1**, not a C0 textbook, exercise system or new axiomatic theory.
