# C0 初等算术 · 简要说明

> 版本：v0.1｜文献与开放问题状态快照：2026-12-03  
> 文档性质：封闭分支的前辈工作补档；只整理学术史、成果与边界，不开始教程施工。  
> 项目分级：∞ 不可闭合。该分级是本项目的管理术语，不是学界通用分类。

---

# 中文版本

## 1. 一句话定位

C0 研究自然数与整数的算术结构，以及人类试图把这些知识组织为算法、定理体系和形式公理系统时所发现的边界；它既包括欧几里得—高斯的数论传统，也包括 Dedekind—Peano 的公理化传统和 Gödel 以后的元数学研究。

**初等算术不等于小学算术。** 四则计算只是入口，整除、素数、同余、丢番图方程、归纳与递归，以及这些概念的可证明性和可计算性，都属于本分支的测绘范围。

## 2. 范围

| 层次 | 本包登记的内容 | 暂不开展的内容 |
|---|---|---|
| 对象层 | 自然数与整数；加法、乘法、序；整除、素数、同余；算术算法与丢番图问题 | 四则运算技能训练、题库、课程进度设计 |
| 公理层 | 后继、归纳、递归；Presburger 算术、Skolem 算术、Robinson 算术 Q、PRA、PA | 新编一套“从零到前沿”的算术教程 |
| 元数学层 | 完备性、可判定性、可计算性、不完全性、独立命题、非标准模型 | 把超限归纳、集合论或模型论工具改写成 C0 正文 |
| 历史层 | 古典著作、原始论文、标准教材、研究专著与开放获取入口 | 收录来源不明或仍受版权保护的专著 PDF |

解析数论、代数数论、证明论、递归论、模型论和反推数学列为**接轨区**。一个结果的证明即使被称为“初等证明”，若命题本身依赖极限或渐近表述，也不能仅凭证明名称就纳入本项目所定义的初等数学。

## 3. 六条前辈工作主线

1. **古典算术与数论**：欧几里得《几何原本》第 VII—IX 卷、《孙子算经》与秦九韶的同余算法传统、高斯《算术研究》（1801）。
2. **自然数公理化**：Dedekind（1888）说明自然数、递归与归纳的结构；Peano（1889）给出符号化公理体系；Hilbert—Bernays 将形式算术纳入证明论纲领。
3. **可判定片段**：Presburger（1929/1930）证明只有加法的算术完备且可判定；Skolem（1930）证明只有乘法的正整数算术可判定。
4. **不完全性与可计算性**：Gödel（1931）、Rosser（1936）、Robinson Q（1950/1952），以及 Davis—Putnam—Robinson（1961）和 Matiyasevich（1970）通向 MRDP 定理的工作。
5. **证明论与自然独立命题**：Gentzen（1936）的 PA 一致性证明、Goodstein（1944）的序列终止定理、Paris—Harrington（1977）的有限组合独立命题、Kirby—Paris（1982）的 Goodstein 定理不可证性。
6. **算术模型**：Skolem（1933/1934）的非标准模型工作，以及后来以 Kaye、Hájek—Pudlák 等专著系统化的 PA 模型论和算术元数学。

## 4. ∞ 的准确含义

C0 的 ∞ 标记应理解为：**任何一致、可有效公理化、并能表达足够多算术的单一形式系统，都不可能穷尽全部算术真理。** 这不意味着“算术无法学习”，也不意味着“每个算术命题都无法证明”。

必须同时保留以下四个看似相反、实则相容的事实：

- **PA 不完备**：在标准一致性条件下，存在 PA 既不能证明也不能否证的算术命题。
- **真算术 Th(ℕ) 是完备的**：对标准自然数模型中的每个一阶算术句子，它或其否定都在 Th(ℕ) 中；但 Th(ℕ) 不可判定，也不能被有效公理化。
- **弱片段可以完备可判定**：只有加法的 Presburger 算术和只有乘法的 Skolem 算术就是重要例子。
- **未决不等于独立**：Goldbach 猜想、孪生素数猜想等未决问题不能用来证明 PA 不完备；“尚未知道”“没有通用算法”“独立于指定理论”是三种不同状态。

## 5. 对旧登记的三项校正

1. **Gentzen 年份**：PA 的首个已发表一致性证明应引 **Gentzen 1936**，不是笼统写作 1943；1943 年的论文处理的是纯数论中超限归纳初始情形的可证与不可证问题。
2. **Goodstein 归属**：Goodstein 于 **1944** 年证明序列终止定理；其在 PA 中不可证由 **Kirby—Paris 1982** 证明，不是 Paris—Harrington 1977 的再发现。
3. **Paris—Harrington 是另一项工作**：1977 年的命题是加强的有限 Ramsey 型组合命题，应与 Goodstein 定理并列登记，而非混为同一结果。

本包不直接修改《封闭分支登记册》，上述校正待项目审核人确认后统一回写。

## 6. 本包文件与阅读顺序

1. 先读本文件，掌握范围与术语。
2. 再读《测绘·Survey.md》，查看学术史年表、系统对照、成果地图和边界。
3. 最后按《专著与原始文献·Monographs and Primary Sources.md》选择原始材料。

建议入门路线：**Hardy—Wright 选章 → Dedekind／Peano → Peter Smith 的 Gödel 定理导论 → 原始论文 → Hájek—Pudlák／Kaye／Buss**。不建议在缺乏一阶逻辑基础时直接啃 PA 模型论专著。

## 7. 本轮没有做什么

- 没有重开 C0 教程施工，没有撰写公理—定理—方法—习题四模块正文。
- 没有把“所有算术问题”改称不可解，也没有为未决猜想作独立性宣判。
- 没有改动章程、登记册、B1 或 B2。
- 没有捆绑受版权保护的专著全文；公开版本只提供合法入口。

---

# English Version

## 1. One-Sentence Definition

C0 concerns the arithmetic structure of the natural numbers and integers, together with the boundaries discovered when humanity attempted to organize that knowledge into algorithms, theorem systems, and formal axiomatic theories. It encompasses the Euclidean–Gaussian number-theoretic tradition, the Dedekind–Peano foundational tradition, and post-Gödel metamathematics.

**Elementary arithmetic is not primary-school arithmetic.** Basic computation is only an entrance. Divisibility, primes, congruences, Diophantine problems, induction and recursion, and the provability and computability of these notions all belong to the survey.

## 2. Scope

| Layer | Registered in this package | Not undertaken here |
|---|---|---|
| Objects | Natural numbers and integers; addition, multiplication and order; divisibility, primes and congruences; arithmetic algorithms and Diophantine problems | Drill exercises, problem banks and curriculum pacing |
| Axioms | Successor, induction and recursion; Presburger arithmetic, Skolem arithmetic, Robinson arithmetic Q, PRA and PA | A new “beginner to frontier” arithmetic textbook |
| Metamathematics | Completeness, decidability, computability, incompleteness, independence and nonstandard models | Recasting transfinite induction, set theory or model theory as C0 textbook content |
| History | Classical works, original papers, standard textbooks, research monographs and open-access routes | Unsourced or copyright-protected monograph PDFs |

Analytic number theory, algebraic number theory, proof theory, recursion theory, model theory and reverse mathematics are **junction zones**. A result does not become elementary under this project's tool criterion merely because its proof is called “elementary”; a statement involving limits or asymptotics remains outside unless the statement itself is suitably rewritten.

## 3. Six Strands of Prior Work

1. **Classical arithmetic and number theory**: Books VII–IX of Euclid's *Elements*, the congruence-algorithm tradition represented by the *Sunzi Suanjing* and Qin Jiushao, and Gauss's *Disquisitiones Arithmeticae* (1801).
2. **Axiomatizing natural numbers**: Dedekind (1888) on natural-number structure, recursion and induction; Peano's symbolic axioms (1889); and the Hilbert–Bernays proof-theoretic programme.
3. **Decidable fragments**: Presburger (1929/1930) on complete and decidable additive arithmetic, and Skolem (1930) on decidable multiplicative arithmetic of positive integers.
4. **Incompleteness and computability**: Gödel (1931), Rosser (1936), Robinson's Q (1950/1952), and the work of Davis–Putnam–Robinson (1961) and Matiyasevich (1970) leading to the MRDP theorem.
5. **Proof theory and mathematically natural independence**: Gentzen's consistency proof (1936), Goodstein's termination theorem (1944), the Paris–Harrington finite combinatorial principle (1977), and Kirby–Paris's proof that Goodstein's theorem is unprovable in PA (1982).
6. **Models of arithmetic**: Skolem's nonstandard-model work (1933/1934), followed by the systematic treatments associated with Kaye, Hájek–Pudlák and other modern authors.

## 4. The Precise Meaning of ∞

The ∞ label means that **no single consistent, effectively axiomatized formal system expressing sufficient arithmetic can exhaust all arithmetical truth**. It does not mean that arithmetic cannot be taught or that no arithmetical statement can be proved.

Four compatible facts must be kept together:

- **PA is incomplete**: under standard consistency assumptions, some arithmetical sentences are neither provable nor refutable in PA.
- **True arithmetic Th(ℕ) is complete**: for every first-order arithmetical sentence, either it or its negation belongs to Th(ℕ); nevertheless, Th(ℕ) is undecidable and not effectively axiomatizable.
- **Weaker fragments can be complete and decidable**: Presburger arithmetic with addition only and Skolem arithmetic with multiplication only are the standard examples.
- **Open is not independent**: unresolved problems such as the Goldbach and twin-prime conjectures do not prove PA incomplete. “Not yet known,” “no general algorithm,” and “independent of a specified theory” are distinct statuses.

## 5. Three Corrections to the Old Registry Entry

1. **Gentzen's date**: the first published consistency proof of PA should be cited as **Gentzen 1936**, not generically as 1943. The 1943 paper concerns provability and unprovability of initial cases of transfinite induction in number theory.
2. **Attribution for Goodstein**: Goodstein proved his termination theorem in **1944**; **Kirby and Paris (1982)** proved it unprovable in PA. It was not rediscovered by Paris–Harrington in 1977.
3. **Paris–Harrington is a separate result**: their 1977 principle is a strengthened finite Ramsey-type combinatorial statement and should be registered alongside, not conflated with, Goodstein's theorem.

This package does not directly modify the *Registry of Closed Branches*. These corrections await the project reviewer's approval before being written back.

## 6. Files and Reading Order

1. Begin with this overview for scope and terminology.
2. Continue with `测绘·Survey.md` for the chronology, comparison of formal systems, theorem map and boundaries.
3. Use `专著与原始文献·Monographs and Primary Sources.md` to select primary and secondary literature.

Suggested route: **selected Hardy–Wright chapters → Dedekind／Peano → Peter Smith's introduction to Gödel's theorems → original papers → Hájek–Pudlák／Kaye／Buss**. Entering PA model theory without a prior course in first-order logic is not recommended.

## 7. What This Round Does Not Do

- It does not reopen C0 textbook construction or write the four modules of axioms, theorems, methods and exercises.
- It does not call every arithmetical problem unsolvable or declare open conjectures independent.
- It does not modify the charter, registry, B1 or B2.
- It does not bundle copyright-protected monographs; public versions are accessed through legal links.
