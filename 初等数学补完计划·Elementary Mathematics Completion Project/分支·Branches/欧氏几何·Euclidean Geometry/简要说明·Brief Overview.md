# C1 欧氏几何 · 简要说明

> 版本：v0.1｜文献与开放问题状态快照：2026-12-03  
> 文档性质：封闭分支的前辈工作补档；只整理学术史、成果与边界，不开始教程施工。  
> 项目分级：L3 逻辑闭合。该结论仅针对塔斯基意义的一阶初等几何，不是“全部几何问题均已解决”的宣告。

---

# 中文版本

## 1. 一句话定位

C1 研究欧氏空间中的点、线、圆、角、全等、相似、面积、体积与几何构造，也研究人类如何把图形经验组织为证明体系、坐标算法、现代公理系统和可判定的形式理论。

**欧氏几何不等于中学平面几何题。** 尺规作图、三角形与圆只是其中一部分；《几何原本》的演绎传统、非欧模型带来的公设独立性问题、Hilbert 与 Tarski 的基础重建、实闭域上的判定算法，以及吴文俊以后的机器证明，都属于本分支的前辈工作版图。

## 2. 范围

| 层次 | 本包登记的内容 | 暂不开展的内容 |
|---|---|---|
| 对象层 | 关联、顺序、平行、垂直、全等、相似；三角形、圆、多边形、多面体；面积、体积与割补 | 解题技巧训练、竞赛题库、课程进度设计 |
| 方法层 | 综合法、坐标法、向量与复数法、变换法、反演、割补法、代数化与机器证明 | 新编一套“从零到前沿”的欧氏几何教程 |
| 公理层 | Euclid、Pasch、Hilbert、Pieri、Birkhoff、Tarski 等系统；平行公设与连续性假设 | 以本项目名义另造一套“终极公理体系” |
| 元数学层 | 相对一致性、独立性、完备性、可判定性、实闭域、量词消去与计算复杂性 | 把 L3 扩张为“所有几何问题闭合”或“所有算法都实用” |
| 历史层 | 古典著作、原始论文、标准教材、研究专著与合法电子入口 | 收录来源不明或仍受版权保护的专著 PDF |

解析几何的主要教程归 C4，三角恒等式体系归 C3，现代三角形几何和组合几何列为 B3+ 候选或交叉登记。非欧几何、射影几何、微分几何、凸几何、实代数几何和计算代数几何列为**接轨区**；本包只登记它们如何改变或扩展 C1，不将其全部吞入“初等几何”。

## 3. 七条前辈工作主线

1. **古典正典与多地域传统**：Euclid《几何原本》约公元前 300 年建立演绎正典；Archimedes、Apollonius、Pappus 扩展度量、圆锥曲线与综合方法。《九章算术》及刘徽注（263 年）代表勾股、面积体积和出入相补的算法—割补传统，不应被硬写成希腊式公理体系。
2. **构造与不可能性**：尺规作图从《几何原本》的构造命题发展为 Mohr—Mascheroni、Poncelet—Steiner 的作图限制理论；Gauss（1796/1801）、Wantzel（1837）和 Lindemann（1882）分别通向正多边形、倍立方与一般角三等分、化圆为方等问题的代数裁决。
3. **平行公设与非欧模型**：Saccheri（1733）、Lobachevsky（1829）、Bolyai（1832）及 Beltrami（1868）、Klein 的模型工作，使“证明第五公设”转向“理解其独立性与模型多样性”。非欧几何在此是 C1 的边界镜鉴，不是本包施工对象。
4. **现代公理化**：Pasch（1882）补足顺序结构，Hilbert（1899）按关联、顺序、合同、平行和连续重建几何，Pieri（1908）探索不同原始概念，Birkhoff（1932）给出基于刻度与量角器的简洁系统，Tarski 则建立适合元数学分析的一阶体系。
5. **坐标、变换与经典定理体系**：Descartes（1637）的坐标化把几何问题翻译为代数问题；Klein（1872）以变换群比较几何；Ceva—Menelaus、Euler 线、九点圆、根轴、反演、等距与相似变换等构成经典综合方法库。
6. **塔斯基元数学闭合**：Tarski（1948；1951 修订）给出初等代数与几何的判定方法，1959 年进一步阐明“初等几何”的形式范围。固定维数的一阶初等几何可经坐标化解释为实闭域理论，因而完备且可判定。
7. **机器证明与形式化**：吴文俊（1977/1978）开创以多项式三角化、特征列和伪除法为核心的机械化证明路线；Chou、Gao、Zhang 等发展可读机器证明；Avigad—Dean—Mumma（2009）研究《几何原本》的形式系统，Beeson—Narboux—Wiedijk（2019）用证明检查器复核《几何原本》第一卷，现代 AI 几何求解则属于新的交叉区。

## 4. L3 的准确含义

C1 的 L3 标记应理解为：**在一个明确的一阶语言、固定维数和指定公理系统内，初等几何的每个句子都可由算法判定其在该理论中的真假；该理论也是完备的。** 结论依赖实闭域理论，不依赖“中学教材已经很全”这一经验判断。

必须同时保留以下五个事实：

- **完备不等于范畴性**：塔斯基的一阶理论可以有不同的实闭域模型；完备指这些模型满足相同的一阶句子，不是说它们彼此同构。
- **可判定不等于高效**：通用量词消去和实代数算法可能极其昂贵；“原则上可判定”不保证可读的短证明或现实可行的运行时间。
- **L3 不等于 L4**：任意染色、任意点集、自然数参数化的无穷问题族、一般曲线和拓扑命题可能超出该一阶语言，仍有大量公开问题。
- **独立性与不完备性不可混淆**：第五公设相对于较弱的中性几何独立，不妨碍包含平行公理的塔斯基欧氏理论完备。
- **作图不可能不等于逻辑不可判定**：倍立方、一般角三等分和化圆为方是在特定尺规规则下不可构造，不是说相关命题无法被数学理论判定。

## 5. 对旧登记的三项澄清

1. **补上一阶与固定维数限定**：建议将“塔斯基证明初等几何完备且可判定”明确写为“塔斯基意义的一阶初等几何理论完备且可判定”，并说明其实闭域坐标化依据；不能把结论推广到所有高阶几何陈述。
2. **区分吴文俊方法与 Gröbner 基**：吴氏方法主要沿 Ritt 特征列、多项式三角化和伪除法展开；Gröbner 基是相关但不同的计算代数路线。两者可以比较和组合，不能互相改名。
3. **把不重开教程与 L3 依据分开**：“正典已存在”可以作为不重复施工的管理理由，却不是逻辑闭合的数学证明；L3 的出处应落在 Tarski 的判定与完备性工作上，且 L3 不推出全部公开问题获解。

本包不直接修改《封闭分支登记册》，上述措辞待项目审核人确认后统一回写。

## 6. 本包文件与阅读顺序

1. 先读本文件，掌握范围、七条传统与 L3 边界。
2. 再读《测绘·Survey.md》，查看历史年表、成果地图、代表系统对照和问题状态分栏。
3. 最后按《专著与原始文献·Monographs and Primary Sources.md》选择原典、教材和研究专著。

建议入门路线：**Euclid 选卷 → Hartshorne 或 Greenberg → Hilbert／Tarski → Coxeter 的综合与变换视角 → Wu、Chou 或形式化文献**。没有一阶逻辑与多项式代数基础时，不宜直接从 Schwabhäuser—Szmielew—Tarski 或实代数几何算法专著入手。

## 7. 本轮没有做什么

- 没有重开 C1 教程施工，没有撰写公理—定理—方法—习题四模块正文。
- 没有把塔斯基定理写成“全部欧氏几何问题已经解决”，也没有为公开问题作独立性宣判。
- 没有把数值拖动、动态几何软件或 AI 输出当作形式证明。
- 没有改动章程、登记册、C0、B1 或 B2。
- 没有捆绑受版权保护的专著全文；公开版本只提供合法入口。

---

# English Version

## 1. One-Sentence Definition

C1 concerns points, lines, circles, angles, congruence, similarity, area, volume and geometric constructions in Euclidean space, together with the historical transformation of pictorial experience into proof systems, coordinate algorithms, modern axiomatic theories and decidable formal systems.

**Euclidean geometry is not merely a collection of secondary-school plane-geometry problems.** Ruler-and-compass constructions, triangles and circles form only part of the territory. The deductive canon of the *Elements*, the independence issues revealed by non-Euclidean models, the foundational reconstructions of Hilbert and Tarski, decision procedures over real closed fields, and post-Wu mechanical theorem proving all belong to this archival survey.

## 2. Scope

| Layer | Registered in this package | Not undertaken here |
|---|---|---|
| Objects | Incidence, order, parallelism, perpendicularity, congruence and similarity; triangles, circles, polygons and polyhedra; area, volume and dissection | Problem-solving drills, olympiad problem banks and curriculum pacing |
| Methods | Synthetic, coordinate, vector and complex-number methods; transformations, inversion, dissection, algebraization and mechanical proving | A new “beginner to frontier” textbook of Euclidean geometry |
| Axioms | Systems associated with Euclid, Pasch, Hilbert, Pieri, Birkhoff and Tarski; the parallel postulate and continuity assumptions | A new purportedly “ultimate” axiom system in the project's name |
| Metamathematics | Relative consistency, independence, completeness, decidability, real closed fields, quantifier elimination and computational complexity | Extending L3 to “every geometric problem is closed” or “every algorithm is practical” |
| History | Classical works, original papers, standard textbooks, research monographs and legal electronic access | Unsourced or copyright-protected monograph PDFs |

The main analytic-geometry syllabus belongs to C4 and systematic trigonometric identities to C3. Modern triangle geometry and combinatorial geometry are cross-registered with the B3+ candidate pool. Non-Euclidean, projective, differential, convex, real-algebraic and computational algebraic geometry are **junction zones**: this package records how they reshape or extend C1 without absorbing them wholesale into “elementary geometry.”

## 3. Seven Strands of Prior Work

1. **The classical canon and multiple regional traditions**: Euclid's *Elements* (c. 300 BCE) established a deductive canon; Archimedes, Apollonius and Pappus expanded measurement, conics and synthetic methods. The *Nine Chapters on the Mathematical Art* and Liu Hui's commentary (263 CE) represent an algorithmic and dissection tradition of right triangles, areas and volumes, not a Greek-style axiomatic system under another name.
2. **Constructions and impossibility**: ruler-and-compass construction developed from the *Elements* into the restricted-tool theories associated with Mohr–Mascheroni and Poncelet–Steiner. Gauss (1796/1801), Wantzel (1837) and Lindemann (1882) led respectively to algebraic adjudication of regular polygons, duplication of the cube and general angle trisection, and quadrature of the circle.
3. **The parallel postulate and non-Euclidean models**: Saccheri (1733), Lobachevsky (1829), Bolyai (1832), Beltrami (1868) and Klein shifted the issue from “prove the fifth postulate” to “understand its independence and the multiplicity of models.” Non-Euclidean geometry serves here as a boundary mirror for C1, not as a new construction site.
4. **Modern axiomatization**: Pasch (1882) supplied the modern analysis of order; Hilbert (1899) rebuilt geometry through incidence, order, congruence, parallels and continuity; Pieri (1908) investigated alternative primitive notions; Birkhoff (1932) proposed a concise scale-and-protractor system; and Tarski designed a first-order system suitable for metamathematical analysis.
5. **Coordinates, transformations and the classical theorem corpus**: Descartes (1637) translated geometry into algebra; Klein (1872) compared geometries through transformation groups. Ceva–Menelaus configurations, the Euler line, nine-point circle, radical axes, inversion, isometries and similarities form a classical synthetic method library.
6. **Tarski's metamathematical closure**: Tarski (1948; revised 1951) supplied a decision method for elementary algebra and geometry, and his 1959 essay delimited elementary geometry more explicitly. First-order elementary geometry of a fixed dimension interprets in the theory of real closed fields through coordinates and is therefore complete and decidable.
7. **Mechanical proving and formalization**: Wu Wen-Tsun (1977/1978) initiated a route based on polynomial triangularization, characteristic sets and pseudo-division. Chou, Gao, Zhang and others developed readable machine proofs. Avigad–Dean–Mumma (2009) analyzed a formal system for the *Elements*; Beeson–Narboux–Wiedijk (2019) proof-checked Book I. Contemporary AI geometry solvers form a new junction rather than a replacement for these exact methods.

## 4. The Precise Meaning of L3

The L3 label means: **within a specified first-order language, fixed dimension and axiomatic theory, an algorithm decides every sentence of elementary geometry, and the theory is complete.** The result rests on the theory of real closed fields, not on the contingent claim that existing school textbooks cover everything.

Five compatible qualifications must be retained:

- **Complete is not categorical**: Tarski's first-order theory admits different real-closed models. Completeness says that they satisfy the same first-order sentences, not that they are isomorphic.
- **Decidable is not efficient**: general quantifier elimination and real-algebraic algorithms can be extremely expensive. Decidability in principle guarantees neither a short readable proof nor a feasible running time.
- **L3 is not L4**: arbitrary colorings, arbitrary point sets, infinite families parametrized by natural numbers, general curves and topological statements may exceed the first-order language. Open problems remain.
- **Independence is not incompleteness of the full theory**: the fifth postulate is independent of weaker neutral geometry; this does not contradict the completeness of Tarski's Euclidean theory, which includes the parallel axiom.
- **Impossible construction is not logical undecidability**: duplication of the cube, trisection of a general angle and quadrature of the circle are impossible under specified construction rules, not undecidable mathematical statements.

## 5. Three Clarifications to the Old Registry Entry

1. **Add the first-order and fixed-dimension qualifications**: “Tarski proved elementary geometry complete and decidable” should explicitly refer to Tarski's first-order theory and its interpretation in real closed fields. The result does not cover every higher-order geometric assertion.
2. **Distinguish Wu's method from Gröbner bases**: Wu's method primarily uses Ritt characteristic sets, polynomial triangularization and pseudo-division. Gröbner bases form a related but distinct computational-algebraic route; the two may be compared or combined but are not synonyms.
3. **Separate the no-reconstruction policy from the proof of L3**: “a canon already exists” is a management reason not to rebuild the textbook, not a mathematical proof of logical closure. The citation for L3 belongs to Tarski's completeness and decidability results, and L3 does not imply the solution of every open problem.

This package does not directly modify the *Registry of Closed Branches*. These formulations await approval before being written back.

## 6. Files and Reading Order

1. Begin with this overview for the scope, seven traditions and the boundary of L3.
2. Continue with `测绘·Survey.md` for the chronology, map of results, comparison of formal systems and problem-status table.
3. Use `专著与原始文献·Monographs and Primary Sources.md` to select primary texts, textbooks and research monographs.

Suggested route: **selected books of Euclid → Hartshorne or Greenberg → Hilbert／Tarski → Coxeter on synthetic geometry and transformations → Wu, Chou or the formalization literature**. Schwabhäuser–Szmielew–Tarski and algorithmic real algebraic geometry require prior preparation in first-order logic and polynomial algebra.

## 7. What This Round Does Not Do

- It does not reopen C1 textbook construction or write the four modules of axioms, theorems, methods and exercises.
- It does not interpret Tarski's theorem as the solution of every problem in Euclidean geometry or declare open problems independent.
- It does not treat numerical dragging, dynamic-geometry software or AI-generated output as a formal proof.
- It does not modify the charter, registry, C0, B1 or B2.
- It does not bundle copyright-protected monographs; public versions are accessed through legal links.
