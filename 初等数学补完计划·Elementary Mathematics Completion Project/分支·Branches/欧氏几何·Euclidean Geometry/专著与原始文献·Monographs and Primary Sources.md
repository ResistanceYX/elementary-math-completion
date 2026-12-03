# C1 欧氏几何 · 专著与原始文献

> 版本：v0.1｜核对日期：2026-12-03  
> 本文件提供书目、版本、学术定位、阅读顺序与合法获取入口；不捆绑受版权保护的专著扫描件。  
> 选择原则：原典确定归属，教材帮助理解，研究专著支撑边界判断；不以无出处讲义替代原始文献。

---

# 中文版本

## 1. 使用规则

1. **区分原作年份与所用版本**：Hilbert 的原作是 1899 年，Townsend 英译是 1902 年；引用命题时应注明所用版本。
2. **区分“初等几何”的不同含义**：读 Tarski 时必须按一阶逻辑理解 *elementary*，不能用中学课程范围解释其定理。
3. **原典、教材、元数学专著分工不同**：Euclid 用于理解古典证明，Hartshorne 用于连接原典与现代基础，Schwabhäuser—Szmielew—Tarski 用于研究形式理论，不能互相替代。
4. **定理归属须落到原文或权威史学**：Euler 线、九点圆、Simson 线等名称不总等于实际首创者；没有核对原文时，不写“某某首次发现”。
5. **机器证明须标明方法**：吴氏特征列、Gröbner 基、实闭域量词消去、面积法、动态几何和 AI 求解是不同技术，不混写为同一种“计算机证明”。
6. **电子书只收合法入口**：本包保存公开版、作者稿、出版社和 DOI 链接，不镜像来源不明的扫描本。

## 2. 古典原典、译传与基础重建

| 文献 | 原作与推荐版本 | 用途与注意事项 | 入口 |
|---|---|---|---|
| Euclid，*Elements* | 约公元前 300 年；T. L. Heath 英译三卷本，1908；D. E. Joyce 在线导读 | C1 的首要原典。第 I—VI、XI—XIII 卷重点阅读，其他卷按 C0、C2 和分析前史分流 | [Joyce 在线版](https://mathcs.clarku.edu/~djoyce/java/elements/elements.html) |
| Archimedes，*Measurement of a Circle*、*On the Sphere and Cylinder* 等 | 公元前 3 世纪；Heath 编译 *The Works of Archimedes*，1897 | 古典度量、割补与穷竭法；后一方法须标注极限前史，不直接算作本项目初等证明 | 书目导航，宜选用具体原版或权威影印本 |
| Apollonius，*Conics* | 约公元前 200 年；Heath 英译，1896 | 圆锥曲线综合理论的标准史料；主归 C4 与射影几何交叉，不必通读后才开始 C1 | 书目导航 |
| 《九章算术》及刘徽注 | 汉代成书，刘徽 263 年注；Kangshen Shen、John N. Crossley、Anthony W.-C. Lun 英译与注评，Oxford University Press，1999 | 方田、商功、勾股和出入相补传统的关键入口；应结合校勘与注评阅读，不以现代公式倒写全部历史 | [出版社书目](https://global.oup.com/academic/product/the-nine-chapters-on-the-mathematical-art-9780198539360) |
| Jean-Claude Martzloff，*A History of Chinese Mathematics* | 英译本，Springer，1997；法文原作更早 | 中国数学史背景、文本和算法传统的综合导航；用于校正“单一欧洲起源叙事”，也不替代专门校勘 | [DOI](https://doi.org/10.1007/978-3-540-33783-6) |
| René Descartes，*La Géométrie* | 1637；D. E. Smith 与 M. L. Latham 英译，1925 | 坐标与代数化的转折点；阅读重点是几何—方程翻译，而非把它当作现代解析几何教材 | 书目导航 |
| David Hilbert，*Grundlagen der Geometrie* | 1899；E. J. Townsend 英译 *The Foundations of Geometry*，1902 | 现代公理化原典，重点看公理分组、独立性和模型；Townsend 版对应早期文本，不代表所有后世修订 | [Project Gutenberg 公开版](https://www.gutenberg.org/ebooks/17384) |
| George D. Birkhoff，*A Set of Postulates for Plane Geometry, Based on Scale and Protractor* | 1932，*Annals of Mathematics* 33(2)，329–345 | 实数刻度和量角系统的原始论文；与 Tarski 的一阶元数学目标不同 | [DOI](https://doi.org/10.2307/1968336) |
| Felix Klein，埃尔朗根纲领 | 德文 1872；M. W. Haskell 英译 *A Comparative Review of Recent Researches in Geometry*，1893 | 变换群与不变量视角的基础文献；属于高等接轨，不是中学“几何变换技巧”的直接来源 | [DOI](https://doi.org/10.1090/S0002-9904-1893-00147-X) |
| John Stillwell，*Sources of Hyperbolic Geometry* | 1996，History of Mathematics 10，AMS | 汇集并解说 Beltrami、Klein、Poincaré 等双曲几何原始文献，适合核查非欧模型史 | [DOI](https://doi.org/10.1090/hmath/010) |

## 3. 标准教材与综合专著

| 专著 | 版本 | 学术定位与适用读者 |
|---|---|---|
| Robin Hartshorne，*Geometry: Euclid and Beyond* | Springer UTM，2000 | 从 Euclid、Hilbert 平面到非欧和代数化的现代大学教材；连接原典与公理基础的首选主线。[DOI](https://doi.org/10.1007/978-0-387-22676-7) |
| Marvin J. Greenberg，*Euclidean and Non-Euclidean Geometries: Development and History* | 第 4 版，W. H. Freeman，学术书目多记 2008，出版社页面标 2007 | 平行公设、非欧几何和基础问题的经典教材；适合与 Hartshorne 对照，不宜只读历史概述而跳过证明 |
| H. S. M. Coxeter，*Introduction to Geometry* | 第 2 版，Wiley，1969 | 综合几何、变换、非欧和几何构型的宽广正典；适合建立超越三角形解题的几何版图 |
| H. S. M. Coxeter & S. L. Greitzer，*Geometry Revisited* | MAA，1967 | 精炼的经典平面几何专题书，适合在基础之后重建综合方法网络，而不是作为零基础公理教材 |
| Nathan Altshiller-Court，*College Geometry* | 第 2 版，1952；Dover 重印，2007 | 三角形、圆、反演和现代初等几何的传统专题总集；查读价值高，部分术语和编排有时代感 |
| Edwin E. Moise，*Elementary Geometry from an Advanced Standpoint* | 第 3 版，Addison-Wesley，1990 | 从较高观点连接度量几何、基础与教学，适合检查“显然”的拓扑和顺序假设 |
| I. M. Yaglom，*Geometric Transformations* I–III | MAA，英译各卷陆续出版于 1962—1973 | 等距、相似、仿射与射影变换的问题—理论传统；第三卷以后内容更明显地进入接轨区 |
| John Stillwell，*The Four Pillars of Geometry* | Springer UTM，2005 | 以 Euclid、坐标、向量和变换等多视角组织几何，适合作为不同方法之间的导航。[DOI](https://doi.org/10.1007/0-387-29052-4) |
| Wanda Szmielew，*From Affine to Euclidean Geometry: An Axiomatic Approach* | 英译本，PWN／D. Reidel，1983 | 从仿射到欧氏的严格公理展开；适合已有一阶逻辑和公理化经验的读者 |
| Marcel Berger，*Geometry I–II* | Springer，英译 1987 | 内容广泛的现代几何参考书，覆盖仿射、欧氏、射影、二次曲面等；适合查读，不宜作为第一本入门书 |
| Ross Honsberger，*Episodes in Nineteenth and Twentieth Century Euclidean Geometry* | MAA，1995 | 近现代初等几何专题的短篇导引，可用于发现现代三角形几何等后续测绘对象 |

## 4. 元数学、非欧史与实代数专著

| 专著 | 版本 | 用途 |
|---|---|---|
| Alfred Tarski，*A Decision Method for Elementary Algebra and Geometry* | RAND R-109，1948；1951 修订版，J. C. C. McKinsey 协助出版 | C1 逻辑闭合的原始技术文献。先读引论和系统范围，再决定是否进入判定细节；不能从标题推出“所有几何问题已解”。[RAND 页面](https://www.rand.org/pubs/reports/R109.html) |
| Wolfram Schwabhäuser、Wanda Szmielew、Alfred Tarski，*Metamathematische Methoden in der Geometrie* | Springer，1983 | 塔斯基几何及元数学的系统研究专著，德文；适合形式化研究，不是入门教材。[DOI](https://doi.org/10.1007/978-3-642-69418-9) |
| Saugata Basu、Richard Pollack、Marie-Françoise Roy，*Algorithms in Real Algebraic Geometry* | 第 2 版，Springer，2006 | 实闭域、半代数集和判定算法的标准参考；用于理解塔斯基结果的现代算法背景。[DOI](https://doi.org/10.1007/3-540-33099-2) |
| Jacek Bochnak、Michel Coste、Marie-Françoise Roy，*Real Algebraic Geometry* | Springer，1998 | 实代数几何理论专著，适合进一步理解实闭域与半代数几何；明显属于高等接轨。[DOI](https://doi.org/10.1007/978-3-662-03718-8) |
| Roberto Bonola，*Non-Euclidean Geometry: A Critical and Historical Study of Its Development* | H. S. Carslaw 英译，1912；Dover 重印，1955 | 平行公设和非欧几何的经典史学入口，并含相关原始文本；须与现代研究对照，不把早期历史叙述当成最终定论 |
| Jeremy J. Gray，*Worlds Out of Nothing: A Course in the History of Geometry in the 19th Century* | Springer，2007 | 十九世纪几何、非欧与射影转型的现代史学课程，适合校正只记人名和年份的简史 |
| Peter Brass、William Moser、János Pach，*Research Problems in Discrete Geometry* | Springer，2005 | 单位距离、染色、关联和凸体等公开问题的专题导航；主供 B3+ 交叉区，具体状态必须另查更新文献 |

## 5. 原始论文与关键综述

| 年份 | 文献 | 核心用途与入口 |
|---|---|---|
| 1837 | Pierre L. Wantzel，*Recherches sur les moyens de reconnaître si un problème de géométrie peut se résoudre avec la règle et le compas*，*Journal de Mathématiques Pures et Appliquées* 2，366–372 | 倍立方、一般角三等分和正多边形可构造性的原始论文；引用时不要把后世域论术语直接冒充原文表述 |
| 1882 | Ferdinand Lindemann，*Ueber die Zahl π*，*Mathematische Annalen* 20，213–225 | π 超越性的原始论文，为化圆为方不可能性提供关键依据。[DOI](https://doi.org/10.1007/BF01446522) |
| 1932 | George D. Birkhoff，*A Set of Postulates for Plane Geometry, Based on Scale and Protractor* | 实数化公设原典；与 Hilbert、Tarski 对照阅读。[DOI](https://doi.org/10.2307/1968336) |
| 1946 | Paul Erdős，*On Sets of Distances of n Points*，*American Mathematical Monthly* 53，248–250 | 离散几何距离问题的经典原始论文；说明欧氏平面不断产生超出单一一阶句子的组合问题。[DOI](https://doi.org/10.1080/00029890.1946.11991674) |
| 1959 | Alfred Tarski，*What Is Elementary Geometry?*，收入 *The Axiomatic Method*，16–29 | 一阶初等几何语言、公理与连续模式的直接来源；C1 边界声明的核心文献。[DOI](https://doi.org/10.1016/S0049-237X%2809%2970017-5) |
| 1975 | George E. Collins，*Quantifier Elimination for Real Closed Fields by Cylindrical Algebraic Decomposition*，LNCS 33，134–183 | 柱形代数分解原始会议论文，现代实闭域算法史的关键节点。[DOI](https://doi.org/10.1007/3-540-07407-4_17) |
| 1978 | 吴文俊，*On the Decision Problem and the Mechanization of Theorem-Proving in Elementary Geometry*，*Scientia Sinica* 21，159–172 | 吴氏机械化证明路线的标志性英文论文；注意其开篇明确限定不考虑介于关系，不能无限扩大适用范围。[期刊页面](https://www.sciengine.com/doi/10.1360/ya1978-21-2-159) |
| 1986 | 吴文俊，*Basic Principles of Mechanical Theorem Proving in Elementary Geometries*，*Journal of Automated Reasoning* 2，221–252 | 吴氏方法基本原理论述，适合在 1978 论文之后阅读。[DOI](https://doi.org/10.1007/BF02328447) |
| 1999 | Alfred Tarski & Steven Givant，*Tarski's System of Geometry*，*Bulletin of Symbolic Logic* 5(2)，175–214 | 公理系统、历史与元数学的权威综述；核查 Tarski 体系时优先使用。[Cambridge](https://www.cambridge.org/core/journals/bulletin-of-symbolic-logic/article/tarskis-system-of-geometry/C09B82FD277EB5D05BF303C43DD11156) |
| 2009 | Jeremy Avigad、Edward Dean、John Mumma，*A Formal System for Euclid's Elements*，*Review of Symbolic Logic* 2(4)，700–768 | 研究欧氏图形与构造推理的形式系统；连接数学史、逻辑和形式化。[DOI](https://doi.org/10.1017/S1755020309990098) |
| 2019 | Michael Beeson、Julien Narboux、Freek Wiedijk，*Proof-checking Euclid*，*Annals of Mathematics and Artificial Intelligence* 85，213–257 | 对《几何原本》第一卷进行计算机证明检查，展示补缺口与保持原证明风格之间的关系。[DOI](https://doi.org/10.1007/s10472-018-9606-x) |
| 2024 | Trieu H. Trinh、Yuhuai Wu、Quoc V. Le、He He、Thang Luong，*Solving Olympiad Geometry without Human Demonstrations*，*Nature* 625，476–482 | AlphaGeometry 原始论文；用于比较神经—符号求解与经典完备判定、吴氏方法和形式化证明。[DOI](https://doi.org/10.1038/s41586-023-06747-5) |

## 6. 机器证明与形式化专著

| 专著 | 版本 | 学术定位 |
|---|---|---|
| 吴文俊，*Mechanical Theorem Proving in Geometries: Basic Principles* | 中文原著，科学出版社，1984；Xiaofan Jin 与 Dongming Wang 英译，Springer，1994 | 特征列与几何定理机械化的系统专著；引用时须区分中文原著与英译年份。[DOI](https://doi.org/10.1007/978-3-7091-6639-0) |
| Shang-Ching Chou，*Mechanical Geometry Theorem Proving* | Mathematics and Its Applications 41，D. Reidel；常见书目为 1988，Crossref 图书记录为 1987 | 吴氏方法及其计算实现的早期系统专著，也讨论 Gröbner 基方法；正适合用来区分不同算法。DOI：`10.1007/978-94-009-4037-6`（Crossref 元数据有效；出版社落地页当前失效） |
| Shang-Ching Chou、Xiao-Shan Gao、Jing-Zhong Zhang，*Machine Proofs in Geometry* | World Scientific，1994 | 面积法等可读机器证明的重要专著，适合研究“判定为真”与“生成可读证明”的差别。[DOI](https://doi.org/10.1142/2196) |

## 7. 公开电子资源

| 资源 | 内容 | 链接与使用提示 |
|---|---|---|
| D. E. Joyce，Euclid's *Elements* | 十三卷英文文本、图形与导读 | [Clark University](https://mathcs.clarku.edu/~djoyce/java/elements/elements.html)；适合按卷命题导航，但引用版本仍应注明 Joyce／Heath |
| Project Gutenberg，Hilbert | Townsend 英译 *The Foundations of Geometry* | [公开电子书](https://www.gutenberg.org/ebooks/17384)；属早期英译，不等于 1899 以后全部德文修订 |
| RAND，Tarski R-109 | 1948 报告、1951 修订的公开产品页与 PDF | [产品页](https://www.rand.org/pubs/reports/R109.html)；[公开 PDF](https://www.rand.org/content/dam/rand/pubs/reports/2008/R109.pdf)。链接访问不等于获得再分发授权，本包不镜像文件 |
| arXiv，Avigad—Dean—Mumma | *A Formal System for Euclid's Elements* 作者公开稿 | [arXiv:0810.4315](https://arxiv.org/abs/0810.4315)；正式引用优先使用 2009 期刊版书目 |
| Cambridge，Tarski—Givant | *Tarski's System of Geometry* 期刊页面与公开 PDF | [官方 PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C09B82FD277EB5D05BF303C43DD11156/S1079898600007010a.pdf/tarskis_system_of_geometry.pdf) |
| Science China／SciEngine，吴文俊 1978 | 英文论文页面与摘要 | [期刊入口](https://www.sciengine.com/doi/10.1360/ya1978-21-2-159)；中文前身见《中国科学》1977 年相关版本，引用时分别标年 |
| Stanford Encyclopedia of Philosophy，Tarski | 塔斯基生平、逻辑与元数学工作的学术导航 | [条目](https://plato.stanford.edu/entries/tarski/)；用于定位，不替代原始判定论文 |
| arXiv，de Grey 2018 | *The Chromatic Number of the Plane Is at Least 5* | [arXiv:1804.02385](https://arxiv.org/abs/1804.02385)；只用于组合几何交叉区的历史节点，平面色数精确值及最新界值必须另行复核 |

## 8. 推荐阅读路线

### 路线 A：古典正典与现代综合几何

**Euclid 第 I—IV、VI 卷选读 → Hartshorne → Coxeter & Greitzer → Coxeter → Altshiller-Court／Honsberger。** 目的不是重复做题，而是理解原典结构、方法网络和近现代专题如何生长。

### 路线 B：公理、平行公设与模型

**Hilbert 1902 英译选章 → Greenberg → Stillwell 的双曲原始文献选编 → Tarski—Givant 1999。** 适合修正“第五公设只是五条中较难证明的一条”的朴素理解。

### 路线 C：尺规构造与代数裁决

**Euclid 作图命题 → Hartshorne 的构造与域相关章节 → Gauss／Wantzel 原始书目 → Lindemann 1882。** 若没有抽象代数基础，先接受结论的边界并补 C2，不要假装原文证明都是纯初等几何。

### 路线 D：塔斯基元数学与实代数算法

**Tarski R-109 引论 → Tarski 1959 → Tarski—Givant 1999 → Schwabhäuser—Szmielew—Tarski 或 Basu—Pollack—Roy。** 一阶逻辑、有序域和基本多项式代数是必要准备。

### 路线 E：机器证明、形式化与 AI 交叉

**吴文俊 1978／1986 → 吴文俊 1994 或 Chou → Chou—Gao—Zhang 1994 → Avigad—Dean—Mumma 2009 → Beeson—Narboux—Wiedijk 2019 → AlphaGeometry 2024。** 读每一步时都记录输入语言、非退化条件、输出形式和正确性保证。

## 9. 引用与收藏注意事项

- 引用 Tarski 时，区分 **1948 RAND 报告、1951 修订版、1959 公理化论文、1967 年《初等代数与几何的完备性》**，不要以一个年份覆盖不同工作。
- 引用吴文俊时，区分 **1977 中文论文、1978 英文论文、1984 中文专著、1986 英文综述、1994 英文专著**。
- Chou 的 *Mechanical Geometry Theorem Proving* 存在 **1987／1988** 书目记录差异，Greenberg 第 4 版存在 **2007／2008** 记录差异；正式参考文献应写明实际使用版本的题名页或 DOI 元数据。
- 对古典命题，引用“卷—命题”必须指定版本；对现代三角形几何的人名定理，不在未查原文时追加首创权判断。
- 对开放问题，保存“状态截至日期＋原始论文／可靠综述”；预印本、AI 声明和形式化核验应分栏记录。
- 电子书收藏应由使用者在本地完成；仓库保存书目和合法链接，不保存来源不明的扫描本。

---

# English Version

## 1. Rules of Use

1. **Separate the original year from the edition used**: Hilbert's original work is dated 1899 and Townsend's English translation 1902. Proposition citations should identify the edition actually consulted.
2. **Distinguish the senses of “elementary geometry”**: in Tarski, *elementary* is a first-order logical term and cannot be interpreted as the scope of a school syllabus.
3. **Primary texts, textbooks and metamathematical monographs have different jobs**: Euclid presents classical proof, Hartshorne connects the canon with modern foundations, and Schwabhäuser–Szmielew–Tarski investigates the formal theory. None substitutes for the others.
4. **Attribution requires primary or authoritative historical evidence**: names such as Euler line, nine-point circle and Simson line do not always identify the actual originator. Do not write “first discovered by” without checking the source.
5. **Identify the method used in a machine proof**: Wu characteristic sets, Gröbner bases, real-closed-field quantifier elimination, the area method, dynamic geometry and AI solvers are different technologies, not interchangeable labels for “computer proof.”
6. **Use legal electronic access**: this guide lists public editions, author manuscripts, publishers and DOI links rather than mirroring unsourced scans.

## 2. Classical Texts, Transmission and Foundational Reconstruction

| Work | Original and recommended edition | Purpose and qualification | Access |
|---|---|---|---|
| Euclid, *Elements* | c. 300 BCE; English translation and commentary by T. L. Heath, three volumes, 1908; online guide by D. E. Joyce | The primary C1 text. Focus on Books I–VI and XI–XIII; allocate the other books to C0, C2 or the prehistory of analysis as appropriate | [Joyce's online edition](https://mathcs.clarku.edu/~djoyce/java/elements/elements.html) |
| Archimedes, *Measurement of a Circle*, *On the Sphere and Cylinder* and others | Third century BCE; *The Works of Archimedes*, edited and translated by Heath, 1897 | Classical measurement, dissection and exhaustion. The last must be marked as a limit-related precursor rather than automatically accepted as an elementary proof under the charter | Bibliographic navigation; use an identified original or authoritative facsimile |
| Apollonius, *Conics* | c. 200 BCE; English translation by Heath, 1896 | Standard historical source for the synthetic theory of conics; principally a junction with C4 and projective geometry, not a prerequisite for beginning C1 | Bibliographic navigation |
| *Nine Chapters on the Mathematical Art* with Liu Hui's commentary | Compiled across the Han period, commentary in 263; English translation and commentary by Kangshen Shen, John N. Crossley and Anthony W.-C. Lun, Oxford University Press, 1999 | Key access to field measurement, volumes, right triangles and complementary dissection. Read with the critical commentary rather than rewriting the entire history in modern formulas | [Publisher record](https://global.oup.com/academic/product/the-nine-chapters-on-the-mathematical-art-9780198539360) |
| Jean-Claude Martzloff, *A History of Chinese Mathematics* | English edition, Springer, 1997; earlier French original | A broad guide to the texts, algorithms and historical setting of Chinese mathematics. It helps correct a single-origin European narrative but does not replace specialist critical editions | [DOI](https://doi.org/10.1007/978-3-540-33783-6) |
| René Descartes, *La Géométrie* | 1637; English translation by D. E. Smith and M. L. Latham, 1925 | The turning point of coordinates and algebraization. Read for the geometry–equation translation, not as a modern analytic-geometry textbook | Bibliographic navigation |
| David Hilbert, *Grundlagen der Geometrie* | 1899; *The Foundations of Geometry*, translated by E. J. Townsend, 1902 | The primary text of modern axiomatization, especially axiom groups, independence and models. Townsend represents an early text, not every later German revision | [Project Gutenberg public edition](https://www.gutenberg.org/ebooks/17384) |
| George D. Birkhoff, *A Set of Postulates for Plane Geometry, Based on Scale and Protractor* | 1932, *Annals of Mathematics* 33(2), 329–345 | Primary paper for the real-number scale-and-protractor system; its objective differs from Tarski's first-order metamathematics | [DOI](https://doi.org/10.2307/1968336) |
| Felix Klein, the Erlangen Program | German original 1872; *A Comparative Review of Recent Researches in Geometry*, translated by M. W. Haskell, 1893 | Foundational source for transformation groups and invariants. It is a higher junction, not merely the origin of school “transformation tricks” | [DOI](https://doi.org/10.1090/S0002-9904-1893-00147-X) |
| John Stillwell, *Sources of Hyperbolic Geometry* | 1996, History of Mathematics 10, American Mathematical Society | Primary-source selections and commentary on Beltrami, Klein, Poincaré and others; an excellent way to verify the history of non-Euclidean models | [DOI](https://doi.org/10.1090/hmath/010) |

## 3. Standard Textbooks and Synthetic Monographs

| Monograph | Edition | Academic role and intended reader |
|---|---|---|
| Robin Hartshorne, *Geometry: Euclid and Beyond* | Springer UTM, 2000 | A modern university text leading from Euclid and Hilbert planes to non-Euclidean geometry and algebraization; the recommended main bridge between the classical canon and foundations. [DOI](https://doi.org/10.1007/978-0-387-22676-7) |
| Marvin J. Greenberg, *Euclidean and Non-Euclidean Geometries: Development and History* | 4th ed., W. H. Freeman; scholarly bibliographies commonly give 2008, while the publisher page lists 2007 | A classic treatment of the parallel postulate, non-Euclidean geometry and foundations. Use alongside Hartshorne and do not substitute the historical overview for the proofs |
| H. S. M. Coxeter, *Introduction to Geometry* | 2nd ed., Wiley, 1969 | A broad canon of synthetic geometry, transformations, non-Euclidean geometry and configurations; useful for moving beyond a triangle-problem conception of the field |
| H. S. M. Coxeter & S. L. Greitzer, *Geometry Revisited* | Mathematical Association of America, 1967 | A concise collection of classical plane-geometry topics for rebuilding the synthetic method network after the basics, not a zero-background axiomatic text |
| Nathan Altshiller-Court, *College Geometry* | 2nd ed., 1952; Dover reprint, 2007 | A traditional compendium on triangles, circles, inversion and modern elementary geometry. Valuable for reference, with some period-specific terminology and organization |
| Edwin E. Moise, *Elementary Geometry from an Advanced Standpoint* | 3rd ed., Addison-Wesley, 1990 | Connects metric geometry, foundations and instruction from an advanced viewpoint; useful for examining apparently obvious topological and order assumptions |
| I. M. Yaglom, *Geometric Transformations* I–III | MAA, English volumes published successively in 1962–1973 | A problem-and-theory tradition for isometries, similarities, affine and projective transformations; later material enters the junction zones more explicitly |
| John Stillwell, *The Four Pillars of Geometry* | Springer UTM, 2005 | Organizes geometry through several perspectives, including Euclid, coordinates, vectors and transformations; a useful map among methods. [DOI](https://doi.org/10.1007/0-387-29052-4) |
| Wanda Szmielew, *From Affine to Euclidean Geometry: An Axiomatic Approach* | English translation, PWN／D. Reidel, 1983 | A rigorous axiomatic development from affine to Euclidean geometry for readers with prior logical and axiomatic preparation |
| Marcel Berger, *Geometry I–II* | Springer, English translation 1987 | A broad modern reference covering affine, Euclidean, projective and quadratic geometry; best used selectively rather than as a first textbook |
| Ross Honsberger, *Episodes in Nineteenth and Twentieth Century Euclidean Geometry* | MAA, 1995 | Short introductions to modern elementary-geometry topics, useful for identifying subjects such as modern triangle geometry for later surveys |

## 4. Monographs on Metamathematics, Non-Euclidean History and Real Algebra

| Monograph | Edition | Purpose |
|---|---|---|
| Alfred Tarski, *A Decision Method for Elementary Algebra and Geometry* | RAND R-109, 1948; revised edition 1951, prepared for publication with the assistance of J. C. C. McKinsey | The original technical source for C1's logical closure. Read the introduction and scope before entering the decision details; the title does not imply that every geometric problem has been solved. [RAND record](https://www.rand.org/pubs/reports/R109.html) |
| Wolfram Schwabhäuser, Wanda Szmielew and Alfred Tarski, *Metamathematische Methoden in der Geometrie* | Springer, 1983 | A systematic German research monograph on Tarski-style geometry and its metamathematics; intended for formal research rather than beginners. [DOI](https://doi.org/10.1007/978-3-642-69418-9) |
| Saugata Basu, Richard Pollack and Marie-Françoise Roy, *Algorithms in Real Algebraic Geometry* | 2nd ed., Springer, 2006 | A standard reference on real closed fields, semialgebraic sets and decision algorithms; useful for the modern algorithmic setting of Tarski's result. [DOI](https://doi.org/10.1007/3-540-33099-2) |
| Jacek Bochnak, Michel Coste and Marie-Françoise Roy, *Real Algebraic Geometry* | Springer, 1998 | A theoretical monograph for further study of real closed fields and semialgebraic geometry; clearly a higher junction. [DOI](https://doi.org/10.1007/978-3-662-03718-8) |
| Roberto Bonola, *Non-Euclidean Geometry: A Critical and Historical Study of Its Development* | English translation by H. S. Carslaw, 1912; Dover reprint, 1955 | A classic historical entrance to the parallel postulate and non-Euclidean geometry, with related primary texts. Compare with modern scholarship rather than treating every early historical judgment as final |
| Jeremy J. Gray, *Worlds Out of Nothing: A Course in the History of Geometry in the 19th Century* | Springer, 2007 | A modern historical course on nineteenth-century geometry, non-Euclidean and projective transformations; a corrective to histories consisting only of names and dates |
| Peter Brass, William Moser and János Pach, *Research Problems in Discrete Geometry* | Springer, 2005 | A specialist guide to open problems on distances, coloring, incidences and convex bodies. Intended mainly for the B3+ junction; current statuses require more recent literature |

## 5. Original Papers and Key Surveys

| Year | Work | Principal use and access |
|---|---|---|
| 1837 | Pierre L. Wantzel, *Recherches sur les moyens de reconnaître si un problème de géométrie peut se résoudre avec la règle et le compas*, *Journal de Mathématiques Pures et Appliquées* 2, 366–372 | Primary paper on duplication of the cube, general angle trisection and constructible regular polygons. Do not project later field-theoretic wording unchanged onto the original text |
| 1882 | Ferdinand Lindemann, *Ueber die Zahl π*, *Mathematische Annalen* 20, 213–225 | The primary proof that π is transcendental, supplying the key ingredient for the impossibility of squaring the circle. [DOI](https://doi.org/10.1007/BF01446522) |
| 1932 | George D. Birkhoff, *A Set of Postulates for Plane Geometry, Based on Scale and Protractor* | Primary source for the real-number-based postulates; read alongside Hilbert and Tarski. [DOI](https://doi.org/10.2307/1968336) |
| 1946 | Paul Erdős, *On Sets of Distances of n Points*, *American Mathematical Monthly* 53, 248–250 | A classic source for distance problems in discrete geometry, illustrating how the Euclidean plane generates combinatorial problems beyond a single first-order sentence. [DOI](https://doi.org/10.1080/00029890.1946.11991674) |
| 1959 | Alfred Tarski, *What Is Elementary Geometry?*, in *The Axiomatic Method*, pp. 16–29 | The direct source for the first-order language, axioms and continuity schema of elementary geometry; central to C1's boundary statement. [DOI](https://doi.org/10.1016/S0049-237X%2809%2970017-5) |
| 1975 | George E. Collins, *Quantifier Elimination for Real Closed Fields by Cylindrical Algebraic Decomposition*, LNCS 33, pp. 134–183 | The original conference paper on cylindrical algebraic decomposition and a key node in algorithmic real-closed-field history. [DOI](https://doi.org/10.1007/3-540-07407-4_17) |
| 1978 | Wu Wen-Tsun, *On the Decision Problem and the Mechanization of Theorem-Proving in Elementary Geometry*, *Scientia Sinica* 21, 159–172 | The landmark English paper on Wu's route. Its introduction explicitly sets betweenness aside, so its scope must not be exaggerated. [Journal page](https://www.sciengine.com/doi/10.1360/ya1978-21-2-159) |
| 1986 | Wu Wen-Tsun, *Basic Principles of Mechanical Theorem Proving in Elementary Geometries*, *Journal of Automated Reasoning* 2, 221–252 | A presentation of the basic principles of Wu's method, suitable after the 1978 paper. [DOI](https://doi.org/10.1007/BF02328447) |
| 1999 | Alfred Tarski & Steven Givant, *Tarski's System of Geometry*, *Bulletin of Symbolic Logic* 5(2), 175–214 | An authoritative survey of the axiom system, its history and metamathematics; a preferred source when checking Tarski's system. [Cambridge](https://www.cambridge.org/core/journals/bulletin-of-symbolic-logic/article/tarskis-system-of-geometry/C09B82FD277EB5D05BF303C43DD11156) |
| 2009 | Jeremy Avigad, Edward Dean and John Mumma, *A Formal System for Euclid's Elements*, *Review of Symbolic Logic* 2(4), 700–768 | A formal analysis of Euclidean diagrams and constructive inference, connecting history, logic and formalization. [DOI](https://doi.org/10.1017/S1755020309990098) |
| 2019 | Michael Beeson, Julien Narboux and Freek Wiedijk, *Proof-checking Euclid*, *Annals of Mathematics and Artificial Intelligence* 85, 213–257 | Computer proof-checking of Book I, showing how implicit gaps can be filled while remaining close to Euclid's proofs. [DOI](https://doi.org/10.1007/s10472-018-9606-x) |
| 2024 | Trieu H. Trinh, Yuhuai Wu, Quoc V. Le, He He and Thang Luong, *Solving Olympiad Geometry without Human Demonstrations*, *Nature* 625, 476–482 | The primary AlphaGeometry paper, useful for comparing neuro-symbolic solving with classical decision, Wu's method and formal proof. [DOI](https://doi.org/10.1038/s41586-023-06747-5) |

## 6. Monographs on Mechanical Proving and Formalization

| Monograph | Edition | Academic role |
|---|---|---|
| Wu Wen-Tsun, *Mechanical Theorem Proving in Geometries: Basic Principles* | Chinese original, Science Press, 1984; English translation by Xiaofan Jin and Dongming Wang, Springer, 1994 | A systematic monograph on characteristic sets and mechanical geometry proving. Distinguish the Chinese-original and English-translation years. [DOI](https://doi.org/10.1007/978-3-7091-6639-0) |
| Shang-Ching Chou, *Mechanical Geometry Theorem Proving* | Mathematics and Its Applications 41, D. Reidel; commonly catalogued as 1988, while the Crossref book record gives 1987 | An early systematic monograph on Wu's method and its computational implementation, also discussing the Gröbner-basis method; especially useful for distinguishing the algorithms. DOI: `10.1007/978-94-009-4037-6` (valid Crossref metadata; the publisher landing page is currently unavailable) |
| Shang-Ching Chou, Xiao-Shan Gao and Jing-Zhong Zhang, *Machine Proofs in Geometry* | World Scientific, 1994 | A major monograph on readable machine proofs, including the area method; useful for studying the difference between deciding truth and generating a readable derivation. [DOI](https://doi.org/10.1142/2196) |

## 7. Open Electronic Resources

| Resource | Content | Link and usage note |
|---|---|---|
| D. E. Joyce, Euclid's *Elements* | English text of all thirteen books, diagrams and introductory guidance | [Clark University](https://mathcs.clarku.edu/~djoyce/java/elements/elements.html); useful for book-and-proposition navigation, while formal citations should identify Joyce／Heath as applicable |
| Project Gutenberg, Hilbert | Townsend's English translation of *The Foundations of Geometry* | [Public ebook](https://www.gutenberg.org/ebooks/17384); an early English edition, not a composite of every later German revision |
| RAND, Tarski R-109 | Public product page and PDF of the 1948 report with 1951 revision | [Product page](https://www.rand.org/pubs/reports/R109.html); [public PDF](https://www.rand.org/content/dam/rand/pubs/reports/2008/R109.pdf). Linking does not grant redistribution permission, and this package does not mirror the file |
| arXiv, Avigad–Dean–Mumma | Author-public manuscript of *A Formal System for Euclid's Elements* | [arXiv:0810.4315](https://arxiv.org/abs/0810.4315); cite the 2009 journal version for the formal bibliography |
| Cambridge, Tarski–Givant | Journal page and public PDF of *Tarski's System of Geometry* | [Official PDF](https://www.cambridge.org/core/services/aop-cambridge-core/content/view/C09B82FD277EB5D05BF303C43DD11156/S1079898600007010a.pdf/tarskis_system_of_geometry.pdf) |
| Science China／SciEngine, Wu 1978 | Journal page and abstract of the English paper | [Journal access](https://www.sciengine.com/doi/10.1360/ya1978-21-2-159); the Chinese predecessor appeared in 1977, and the two versions should be dated separately |
| Stanford Encyclopedia of Philosophy, Tarski | Scholarly navigation through Tarski's life, logic and metamathematics | [Entry](https://plato.stanford.edu/entries/tarski/); use for orientation rather than as a substitute for the original decision paper |
| arXiv, de Grey 2018 | *The Chromatic Number of the Plane Is at Least 5* | [arXiv:1804.02385](https://arxiv.org/abs/1804.02385); a historical node in the combinatorial-geometry junction only. The exact chromatic number and latest bounds require separate verification |

## 8. Recommended Reading Routes

### Route A: The Classical Canon and Modern Synthetic Geometry

**Selected Books I–IV and VI of Euclid → Hartshorne → Coxeter & Greitzer → Coxeter → Altshiller-Court／Honsberger.** The goal is not to repeat exercises, but to understand the structure of the canon, its method network and the growth of modern specializations.

### Route B: Axioms, the Parallel Postulate and Models

**Selected chapters of Hilbert in Townsend's 1902 translation → Greenberg → Stillwell's primary sources on hyperbolic geometry → Tarski–Givant 1999.** This route corrects the naive view that the fifth postulate was merely one difficult theorem waiting for a proof.

### Route C: Ruler-and-Compass Construction and Algebraic Adjudication

**Euclid's construction propositions → Hartshorne on constructions and fields → the Gauss／Wantzel primary bibliography → Lindemann 1882.** Without abstract algebra, first register the exact scope of the conclusions and build the C2 background; do not pretend that all the original impossibility proofs are pure elementary geometry.

### Route D: Tarski's Metamathematics and Real-Algebraic Algorithms

**Introduction to Tarski's R-109 → Tarski 1959 → Tarski–Givant 1999 → Schwabhäuser–Szmielew–Tarski or Basu–Pollack–Roy.** First-order logic, ordered fields and basic polynomial algebra are necessary preparation.

### Route E: Mechanical Proving, Formalization and the AI Junction

**Wu 1978／1986 → Wu 1994 or Chou → Chou–Gao–Zhang 1994 → Avigad–Dean–Mumma 2009 → Beeson–Narboux–Wiedijk 2019 → AlphaGeometry 2024.** At each stage, record the input language, nondegeneracy conditions, output form and correctness guarantee.

## 9. Citation and Collection Notes

- When citing Tarski, distinguish the **1948 RAND report, 1951 revised edition, 1959 axiomatic paper and the 1967 *Completeness of Elementary Algebra and Geometry***; one year must not cover all of these different works.
- When citing Wu, distinguish the **1977 Chinese paper, 1978 English paper, 1984 Chinese monograph, 1986 English survey and 1994 English monograph**.
- Chou's *Mechanical Geometry Theorem Proving* has **1987／1988** cataloguing variation, and Greenberg's fourth edition has **2007／2008** variation. A formal reference should identify the title page or DOI metadata of the version actually used.
- For classical propositions, a “book–proposition” citation must identify its edition. For eponymous results in modern triangle geometry, do not add priority claims without consulting the original source.
- For open problems, retain a “status as of” date together with the primary paper or reliable survey. Preprints, AI-generated claims and formal verification should be recorded in separate evidence categories.
- Electronic collections should be built locally by the user. The repository stores bibliographies and legal links, not unsourced scans.
