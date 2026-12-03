# C2 初等代数 · 简要说明

> 版本：v0.1｜文献与开放问题状态快照：2026-12-03  
> 文档性质：封闭分支的前辈工作补档；只整理学术史、成果与边界，不开始教程施工。  
> 项目分级：L3 逻辑闭合。该结论仅针对实闭域等明确的一阶形式理论，不是“全部初等代数问题均已解决”的宣告。

---

# 中文版本

## 1. 一句话定位

C2 研究字母与数的符号运算、代数式与恒等变形、方程与方程组、不等式、多项式及其根、消元与精确算法，也研究这些计算对象如何被组织为符号代数、方程可解性理论、域与群的结构理论，以及可判定的形式系统。

**初等代数不等于中学公式手册。** 配方、因式分解和求根公式只是表层；多地域的算法传统、三次与四次方程引发的符号和复数变革、Ruffini—Abel—Galois 的根式可解性研究、Sturm 的实根计数、结果式与 Gröbner 基的消元、实闭域的量词消去，以及精确计算与数值近似的分工，都属于本分支的前辈工作版图。

## 2. 范围

| 层次 | 本包登记的内容 | 暂不开展的内容 |
|---|---|---|
| 对象层 | 代数式、多项式、有理式、根式、方程与方程组、行列式、初等不等式、实根与复根 | 解题技巧训练、竞赛题库、课程进度设计 |
| 方法层 | 配方、代入、待定系数、因式分解、对称函数、消元、结果式、判别式、Sturm 序列、线性消元与根隔离 | 新编一套“从零到前沿”的初等代数教程 |
| 结构层 | 数域扩张、代数闭域、实闭域、Galois 群与根式可解性、对称函数和不变量的基本思想 | 以本项目名义重建抽象代数或交换代数全体系 |
| 元数学层 | 一阶语言、完备性、量词消去、可判定性、不可判定性、模型差异与计算复杂性 | 把 L3 扩张为“所有代数问题闭合”或“所有判定算法都实用” |
| 算法层 | 精确符号计算、代数数表示、实根隔离、CAD、Gröbner 基、吴氏三角化、认证数值方法 | 把浮点输出、实验拟合或 AI 答案当作一般性证明 |
| 历史与文献层 | 古典文本、原始论文、标准教材、研究专著、版本信息与合法电子入口 | 收录来源不明或仍受版权保护的专著 PDF |

整数丢番图问题、数论函数和同余理论主归 C0；三角恒等式主归 C3；坐标曲线与圆锥曲线主归 C4。抽象代数、代数数论、交换代数、代数几何、实代数几何、代数复杂性、优化与数值分析列为**接轨区**：本包登记它们如何裁决、扩展或重新组织 C2，而不把它们全部吞入“初等代数”。

## 3. 九条前辈工作主线

1. **多地域的方程与算法传统**：古巴比伦泥板含二次型问题的程序化解法，但原文并不是现代符号公式；《九章算术》“方程”章以筹算方阵处理线性方程组，宋元天元术、四元术和高次数值方程方法形成另一条计算传统。印度数学、al-Khwarizmi 及后继阿拉伯代数学分别推进负数、方程分类、配方法、文字论证与数值算法。不能用一条“欧洲单线发明代数”的叙事覆盖这些材料。
2. **符号代数与三次、四次方程**：十六世纪 del Ferro、Tartaglia、Cardano、Ferrari 的工作使一般三次和四次方程获得根式解法；Bombelli 处理复数运算，Viète 将已知量与未知量纳入系统的字母符号，Descartes 推进现代记法和几何—代数翻译。求根公式、符号系统和复数合法化是相互关联而不同的成果。
3. **根、对称函数与代数基本定理**：Girard、Descartes、Newton 等推动根与系数关系的认识，代数基本定理在十八、十九世纪获得多种证明；Vieta 关系、初等对称多项式、Newton 恒等式和判别式把“根的整体”转化为“系数可计算的不变量”。复根存在性并不直接给出实根个数或根式表达。
4. **Ruffini—Abel—Galois 的可解性转向**：Lagrange 的预解式和根置换研究改变问题组织方式；Ruffini 在 1799 年及以后给出不完善的证明尝试，Abel 于 1824 年发表一般五次方程根式不可解的证明、1826 年给出更详细版本，Galois 在 1830—1832 年手稿中发展以群结构判定根式可解性的路线，相关著作由 Liouville 于 1846 年系统刊布。重点由“再找一条公式”转为“研究根的置换结构”。
5. **实根、消元与线性系统**：Sturm（1829；1835）给出区间中不同实根的精确计数方法，Descartes 符号法则、根界和隔离算法形成实根计算传统；结果式、判别式、Sylvester 矩阵和消元理论处理公共根与投影。中国和欧洲的线性方程组算法、行列式与矩阵理论则把代入消元发展为一般线性结构。
6. **初等不等式与正性证书**：AM–GM、Cauchy–Schwarz、Hölder、Minkowski、Jensen、重排等构成经典不等式网络；Hilbert 第十七问题、Artin 1927 年的解答以及后续 Positivstellensätze 将“全局非负”与平方和证书、实代数几何和优化连接起来。非负多项式并不都能写成多项式平方和，不能把 Artin 的有理函数结论降格误述。
7. **实闭域的元数学闭合**：Tarski 在 1930 年代形成结果、1948 年发表 RAND 报告并于 1951 年修订，给出实数初等代数与几何的判定方法；Seidenberg（1954）给出另一判定路线，Cohen（1969）作出算法改进。实闭域的有序域一阶理论完备、可判定并支持量词消去，这是 C2 的 L3 依据。
8. **计算代数与实代数算法**：Buchberger 的 Gröbner 基、Collins 的柱形代数分解、吴文俊的特征列与三角化、虚拟替换和现代实代数算法分别处理理想消元、实量词消去、多项式系统与低次数特殊情形。它们相互关联但任务、输入和正确性条件不同，不能统称“同一个计算机代数方法”。
9. **精确计算、数值近似与复杂性**：有理数运算、最小多项式加隔离区间、结果式和实根隔离可提供精确证书；Newton 型迭代、联立根迭代和浮点线性代数提供高效近似，但必须另给收敛与误差条件。可判定性不消除最坏情形爆炸、输出过长、病态条件和软件实现问题。

## 4. L3 的准确含义

C2 的 L3 标记应理解为：**在实闭域的有序域一阶语言中，每个有限公式都可经算法消去量词，每个句子都可判定其在实闭域理论中的真假；该理论完备且可判定。** 任意有限多个变量、有限多个多项式等式与不等式、以及有限一阶量词交替都在这一范围内，算法可以统一接收公式作为输入。

必须同时保留以下七个事实：

- **一阶实代数不是全部数学**：自然数对象、整数量词、任意实数集、任意函数、无穷合取或无穷问题族的元陈述不自动属于 RCF 语言。
- **RCF 不是 ACF**：实闭域带顺序并处理实代数符号条件；代数闭域理论处理代数闭包中的存在性。固定特征的 ACF 也完备、可判定并有量词消去，但它不能替代实数顺序理论。
- **RCF 不是整数或有理数算术**：整数环和有理数域的完整一阶理论均不可判定；不能因多项式系数是整数，就把整数解或有理数解问题交给 Tarski 算法。
- **根式不可解不是根不存在**：一般五次及以上方程没有仅用系数、四则运算和开方的通用公式；这不否定复根存在、特殊方程可根式解、Galois 判据、数值求根或其他特殊函数表达。
- **可判定不等于高效或可读**：通用实量词消去可有极高的最坏情形成本，输出也未必是短证明；Cohen、Collins 及后续算法是不同历史阶段，不能统称为“已经实用化的万能程序”。
- **量词消去不等于求出所有根**：它把公式化为无量词形式；根的显式表示、隔离、近似、参数分支和人类可读推导还需其他算法与解释。
- **L3 不推出 L4**：逆 Galois 问题、二维 Jacobian 猜想、代数复杂性与高效证书等问题仍可能开放；2026 年若干旧开放问题状态变化也必须逐项登记，而不能由 L3 一并宣判。

## 5. 对旧登记的四项澄清

1. **校正根式不可解的归属**：不宜写成“五次以上方程根式不可解由伽罗瓦 1832 年单独裁定”。建议分别记录 Ruffini 的证明尝试、Abel 的一般五次否定定理、Galois 的可解群判据及 1846 年身后出版；并补上“特殊高次方程仍可根式求解”的限定。
2. **弱化“Cohen 给出实用判定程序”的无条件措辞**：Cohen 1969 年确实给出重要的新判定算法，但 Collins 后来回顾早期方法时仍强调其计算成本。建议写成“Cohen 改进判定算法；Collins 以 CAD 推动可实现的通用量词消去；实际效率须按输入类别与复杂性另行评价”。
3. **分开两条裁决链**：RCF 的完备、可判定与量词消去属于模型论和实代数算法；Abel–Ruffini–Galois 属于根式可解性、域扩张和群论。两者可以互相照亮，但任何一条都不是另一条的证明或替代。
4. **把 L3 的对象和状态日期写清**：建议明确“实闭域有序域一阶理论”，并增加“整数、有理数、无限参数族、效率与公开问题不在该结论内”。新文献的状态须带日期；本包不将预印本、专家解释、精确计算核验和正式期刊出版混为同一证据级别。

本包不直接修改《封闭分支登记册》，上述措辞待项目审核人确认后统一回写。

## 6. 本包文件与阅读顺序

1. 先读本文件，掌握范围、九条传统与 L3 边界。
2. 再读《测绘·Survey.md》，查看多地域年表、成果地图、形式理论对照、算法分工和问题状态卡。
3. 最后按《专著与原始文献·Monographs and Primary Sources.md》选择原典、史学著作、教材和研究专著。

建议入门路线：**《九章算术》“方程”章与 al-Khwarizmi 选段 → van der Waerden／Høyrup／Rashed 的史学导航 → Stewart 或 Cox 的 Galois 理论 → Tarski 引论与 van den Dries 综述 → Cox–Little–O'Shea 或 Mishra → Basu–Pollack–Roy**。没有线性代数、多项式和一阶逻辑准备时，不宜直接从 CAD 复杂性或实代数几何研究专著入手。

## 7. 本轮没有做什么

- 没有重开 C2 教程施工，没有撰写公理—定理—方法—习题四模块正文。
- 没有把塔斯基定理写成“全部代数问题已经解决”，也没有把 Abel–Ruffini 定理写成“五次方程没有根”。
- 没有把 Gröbner 基、吴氏方法、CAD、Sturm 序列和数值求根混成同一种算法。
- 没有把浮点计算、数值实验、预印本声明或 AI 输出自动升级为形式证明与正式出版结论。
- 没有改动章程、登记册、C0、C1 或其他分支。
- 没有捆绑受版权保护的专著全文；公开版本只提供合法入口。

---

# English Version

## 1. One-Sentence Definition

C2 concerns symbolic operations on letters and numbers, algebraic expressions and identities, equations and systems, inequalities, polynomials and their roots, elimination and exact algorithms, together with the historical organization of these objects into symbolic algebra, theories of solvability, field-and-group structures and decidable formal systems.

**Elementary algebra is not merely a secondary-school formula handbook.** Completing the square, factorization and solution formulas form only its visible surface. Its archival territory includes multiple regional algorithmic traditions; the transformation of notation and complex numbers prompted by cubic and quartic equations; Ruffini–Abel–Galois solvability; Sturm's real-root counting; resultants and Gröbner elimination; quantifier elimination over real closed fields; and the division of labor between exact computation and numerical approximation.

## 2. Scope

| Layer | Registered in this package | Not undertaken here |
|---|---|---|
| Objects | Algebraic expressions, polynomials, rational and radical expressions, equations and systems, determinants, elementary inequalities, real and complex roots | Problem-solving drills, olympiad problem banks and curriculum pacing |
| Methods | Completing the square, substitution, undetermined coefficients, factorization, symmetric functions, elimination, resultants, discriminants, Sturm sequences, linear elimination and root isolation | A new “beginner to frontier” textbook of elementary algebra |
| Structures | Field extensions, algebraically closed and real closed fields, Galois groups and radical solvability, basic ideas of symmetric functions and invariants | Rebuilding the whole of abstract or commutative algebra in the project's name |
| Metamathematics | First-order languages, completeness, quantifier elimination, decidability, undecidability, differences among models and computational complexity | Extending L3 to “every algebraic problem is closed” or “every decision algorithm is practical” |
| Algorithms | Exact symbolic computation, algebraic-number representations, real-root isolation, CAD, Gröbner bases, Wu triangularization and certified numerical methods | Treating floating-point output, experimental fitting or AI answers as general proofs |
| History and sources | Classical texts, original papers, standard textbooks, research monographs, edition data and legal electronic access | Unsourced or copyright-protected monograph PDFs |

Integer Diophantine problems, arithmetic functions and congruences belong primarily to C0; trigonometric identities to C3; coordinate curves and conics to C4. Abstract algebra, algebraic number theory, commutative algebra, algebraic geometry, real algebraic geometry, algebraic complexity, optimization and numerical analysis are **junction zones**: this package records how they adjudicate, extend or reorganize C2 without absorbing them wholesale into “elementary algebra.”

## 3. Nine Strands of Prior Work

1. **Multiple regional traditions of equations and algorithms**: Old Babylonian tablets contain procedural solutions of quadratic-type problems, but their texts are not modern symbolic formulas. The “Rectangular Arrays” chapter of the *Nine Chapters* treats linear systems through counting-board arrays; Song–Yuan celestial-element, four-unknown and higher-degree numerical methods form another computational tradition. Indian mathematics, al-Khwarizmi and later Arabic algebra advanced negative numbers, equation classification, completion methods, verbal argument and numerical algorithms. None of this should be compressed into a single European invention narrative.
2. **Symbolic algebra and the cubic and quartic**: sixteenth-century work by del Ferro, Tartaglia, Cardano and Ferrari produced radical solutions of general cubics and quartics. Bombelli developed complex-number calculation, Viète systematized letters for both known and unknown quantities, and Descartes advanced modern notation and geometry–algebra translation. Solution formulas, notation and the legitimation of complex numbers are connected but distinct achievements.
3. **Roots, symmetric functions and the fundamental theorem of algebra**: Girard, Descartes, Newton and others clarified relations between roots and coefficients, while the fundamental theorem received several proofs in the eighteenth and nineteenth centuries. Vieta's relations, elementary symmetric polynomials, Newton's identities and discriminants turn collective root data into coefficient-computable invariants. Existence of complex roots yields neither a real-root count nor a radical expression by itself.
4. **The Ruffini–Abel–Galois turn to solvability**: Lagrange reorganized the question through resolvents and permutations of roots. Ruffini made imperfect proof attempts from 1799 onward; Abel published a proof of the general quintic's unsolvability by radicals in 1824 and a fuller account in 1826; Galois developed a group-structural criterion in manuscripts of 1830–1832, systematically published by Liouville in 1846. The aim shifted from finding one more formula to studying the permutation structure of roots.
5. **Real roots, elimination and linear systems**: Sturm (1829; 1835) supplied exact counting of distinct real roots in an interval; Descartes' rule, root bounds and isolation algorithms formed a real-root tradition. Resultants, discriminants, Sylvester matrices and elimination theory address common roots and projection. Chinese and European algorithms for linear systems, determinants and matrices turned substitution and elimination into a general linear structure.
6. **Elementary inequalities and positivity certificates**: AM–GM, Cauchy–Schwarz, Hölder, Minkowski, Jensen and rearrangement form a classical network. Hilbert's seventeenth problem, Artin's 1927 solution and later Positivstellensätze connect global nonnegativity with sums-of-squares certificates, real algebraic geometry and optimization. A nonnegative polynomial need not be a sum of squares of polynomials; Artin's rational-function theorem must not be weakened into this false statement.
7. **Metamathematical closure for real closed fields**: Tarski obtained the underlying results in the 1930s, published the RAND report in 1948 and revised it in 1951. Seidenberg (1954) supplied another decision route and Cohen (1969) an algorithmic improvement. The first-order ordered-field theory of real closed fields is complete, decidable and admits quantifier elimination; this is the basis of C2's L3 label.
8. **Computational and real-algebraic algorithms**: Buchberger's Gröbner bases, Collins' cylindrical algebraic decomposition, Wu's characteristic sets and triangularization, virtual substitution and modern real-algebraic algorithms respectively address ideal elimination, real quantifier elimination, polynomial systems and important low-degree fragments. Their tasks, inputs and correctness conditions differ; they are not one generic “computer algebra method.”
9. **Exact computation, numerical approximation and complexity**: rational arithmetic, a minimal polynomial with an isolating interval, resultants and real-root isolation provide exact certificates. Newton-type iterations, simultaneous root iteration and floating-point linear algebra offer efficient approximation but require separate convergence and error conditions. Decidability does not remove worst-case blow-up, long output, ill conditioning or implementation difficulties.

## 4. The Precise Meaning of L3

The L3 label means: **in the first-order ordered-field language of real closed fields, every finite formula can algorithmically be converted to a quantifier-free form, and every sentence can be decided in the theory; the theory is complete and decidable.** Any finite set of variables, polynomial equalities and inequalities, and finite first-order quantifier alternations lies in this scope, with formulas supplied uniformly as input.

Seven qualifications must be retained:

- **First-order real algebra is not all of mathematics**: natural-number objects, integer quantification, arbitrary sets of reals, arbitrary functions, infinite conjunctions and metastatements about infinite families are not automatically in the RCF language.
- **RCF is not ACF**: real closed fields carry order and real sign conditions; algebraically closed fields concern existence in an algebraic closure. ACF of fixed characteristic is also complete, decidable and quantifier-eliminable, but it does not replace the theory of real order.
- **RCF is not integer or rational arithmetic**: the full first-order theories of the integer ring and rational field are undecidable. Integer or rational solvability does not become a Tarski instance merely because the polynomial coefficients are integers.
- **Unsolvability by radicals is not nonexistence of roots**: no general formula using only coefficients, field operations and radicals solves every equation of degree five or higher. This does not deny complex roots, radical solvability of special equations, the Galois criterion, numerical approximation or expressions in other special functions.
- **Decidable is not efficient or readable**: general real quantifier elimination can have very high worst-case cost and need not produce a short proof. Cohen, Collins and later algorithms represent different historical stages, not an unconditionally practical universal program.
- **Quantifier elimination is not universal root display**: it produces a quantifier-free equivalent. Explicit representation, isolation, approximation, parametric case analysis and readable derivation require additional algorithms and interpretation.
- **L3 does not imply L4**: the inverse Galois problem, the two-dimensional Jacobian conjecture, algebraic complexity and efficient certificates remain research territories. Status changes in 2026 must be recorded item by item rather than settled wholesale by L3.

## 5. Four Clarifications to the Old Registry Entry

1. **Correct the attribution of radical unsolvability**: do not write that Galois alone settled it in 1832. Record separately Ruffini's attempts, Abel's negative theorem for the general quintic, Galois' solvable-group criterion and the 1846 posthumous publication; add that particular higher-degree equations may still be solvable by radicals.
2. **Qualify “Cohen gave a practical decision procedure”**: Cohen's 1969 algorithm was important, but Collins' retrospective discussion still emphasized the cost of earlier methods. A better formulation is: “Cohen improved decision algorithms; Collins advanced implementable general quantifier elimination through CAD; practical efficiency must be assessed by input class and complexity.”
3. **Separate two chains of adjudication**: RCF completeness, decidability and quantifier elimination belong to model theory and real-algebraic algorithms. Abel–Ruffini–Galois belongs to radical solvability, field extensions and groups. They illuminate one another, but neither proves or replaces the other.
4. **Specify the object and status date of L3**: name the first-order ordered-field theory of real closed fields and exclude integers, rationals, infinite parametrized families, efficiency and open problems from the blanket claim. Preprints, expert exposition, exact computational certificates and formal journal publication must remain distinct evidence categories.

This package does not directly modify the *Registry of Closed Branches*. These formulations await approval before being written back.

## 6. Files and Reading Order

1. Begin with this overview for the scope, nine traditions and the boundary of L3.
2. Continue with `测绘·Survey.md` for the multi-regional chronology, map of results, comparison of formal theories, division of algorithmic labor and problem-status cards.
3. Use `专著与原始文献·Monographs and Primary Sources.md` to select primary texts, historical studies, textbooks and research monographs.

Suggested route: **the “Rectangular Arrays” chapter and selections from al-Khwarizmi → historical navigation through van der Waerden, Høyrup and Rashed → Stewart or Cox on Galois theory → Tarski's introduction and van den Dries' survey → Cox–Little–O'Shea or Mishra → Basu–Pollack–Roy**. CAD complexity and research monographs in real algebraic geometry require prior preparation in linear algebra, polynomials and first-order logic.

## 7. What This Round Does Not Do

- It does not reopen C2 textbook construction or write the four modules of axioms, theorems, methods and exercises.
- It does not interpret Tarski's theorem as the solution of every algebraic problem or Abel–Ruffini as the claim that quintics have no roots.
- It does not conflate Gröbner bases, Wu's method, CAD, Sturm sequences and numerical root-finding.
- It does not automatically promote floating-point calculations, numerical experiments, preprint claims or AI output into formal proofs and formally published results.
- It does not modify the charter, registry, C0, C1 or any other branch.
- It does not bundle copyright-protected monographs; public versions are accessed through legal links.
