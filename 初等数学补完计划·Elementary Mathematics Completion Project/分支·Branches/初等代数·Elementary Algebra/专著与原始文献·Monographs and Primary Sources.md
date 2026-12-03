# C2 初等代数 · 专著与原始文献

> 版本：v0.1｜核对日期：2026-12-03  
> 本文件提供书目、版本、学术定位、阅读顺序与合法获取入口；不捆绑受版权保护的专著扫描件。  
> 选择原则：原典确定问题与表述，史学著作校正归属，教材建立结构，研究专著和原始论文支撑边界判断。

---

# 中文版本

## 1. 使用规则

1. **区分原作年份、手稿年份与所用版本**：Galois 的关键手稿、1846 年 Liouville 刊布和 Neumann 2011 年校勘英译是三个层次；Tarski 的 1930 年代结果、1948 RAND 报告、1951 修订版和 1998 重印也不能合并。
2. **区分否定定理的对象**：Abel–Ruffini 否定一般高次方程的根式通式，不否定复根、特殊方程、Galois 判据或数值算法。引用书名时也要检查作者在书中实际证明了什么。
3. **区分“初等代数”的不同含义**：学校课程、允许的初等表达形式、Tarski 的一阶 elementary algebra 不是同一范围。读 RCF 文献时必须写出论域、语言和量词。
4. **原典、史学、教材和算法专著分工不同**：al-Khwarizmi 用于理解原问题分类，Rashed 用于理解其历史语境，Stewart 用于学习 Galois 理论，Basu—Pollack—Roy 用于实代数算法，不能相互替代。
5. **算法须标明任务**：Sturm、结果式、Gröbner 基、吴氏特征列、CAD、虚拟替换和数值求根处理不同输入与输出，不混写为“计算机解方程”。
6. **2026 年材料按版本引用**：预印本记录 arXiv 编号和版本，专家博客只作解释材料，OpenAI 手稿与后续独立证明分开登记，正式期刊状态另行追踪。
7. **电子书只收合法入口**：本包保存公开版、作者稿、出版社和 DOI 链接，不镜像来源不明的扫描本；出版社页面可访问不等于授予再分发许可。
8. **开放问题保存快照**：书目本身也须带核对日期；旧版“仍开放”可能因 2026 年新预印本而失效，不能无日期复制。

## 2. 古典原典、早期方程文本与符号传统

| 文献 | 原作与推荐版本 | 用途与注意事项 | 入口 |
|---|---|---|---|
| 《九章算术》及刘徽注 | 汉代成书，刘徽 263 年注；Kangshen Shen、John N. Crossley、Anthony W.-C. Lun 英译与注评，Oxford University Press，1999 | “方程”章、正负术、开方和算法论证的关键入口；应结合校勘和筹算语境，不把方阵直接等同于现代矩阵教材 | [出版社书目](https://global.oup.com/academic/product/the-nine-chapters-on-the-mathematical-art-9780198539360) |
| Karine Chemla、郭书春，*Les neuf chapitres* | Dunod，2004 | 古汉语文本、刘徽与李淳风等注的现代法文校译和研究；用于深入文本史，不以现代代数术语覆盖原注释结构 | 书目导航 |
| al-Khwarizmi，*Al-Kitāb al-mukhtaṣar fī ḥisāb al-jabr wa-l-muqābala* | 约 820；Frederic Rosen 英译 *The Algebra of Mohammed ben Musa*，1831 | 方程分类、还原与对消及几何论证的早期正典；Rosen 是十九世纪英译，须与现代校勘和 Rashed 的史学解释对照 | [Internet Archive 公开版](https://archive.org/details/algebraofmohamme00khuwrich) |
| Girolamo Cardano，*Ars Magna* | 1545；T. Richard Witmer 英译 *Ars Magna or The Rules of Algebra*，MIT Press，1968；Dover 重印，1993 | 三次、四次方程及其历史语境的核心原典；阅读时区分 del Ferro、Tartaglia、Ferrari 的贡献与 Cardano 的编纂出版 | 出版社与图书馆书目；不收录来历不明的英译 PDF |
| Rafael Bombelli，*L'Algebra* | 1572 首版三卷，1579 版本扩展 | 复数运算与三次方程不可约情形的关键原典；不同版本的卷次和内容须分别注明 | 书目导航 |
| François Viète，*In artem analyticem isagoge* | 1591；T. R. Witmer 英译 *The Analytic Art*，Kent State University Press，1983；Dover 重印，2006 | 已知量、未知量和一般参数符号化的关键文本；不宜把现代教科书记号的每一细节都归于 Viète | 出版社与图书馆书目 |
| René Descartes，*La Géométrie* | 1637；D. E. Smith、M. L. Latham 英译 *The Geometry of René Descartes*，1925；Dover 重印，1954 | 坐标化、指数记法、方程与曲线翻译及符号法则的原始入口；与 C1、C4 交叉 | 公开版与图书馆书目 |
| Joseph-Louis Lagrange，*Réflexions sur la résolution algébrique des équations* | 1770—1771；后收入 *Œuvres de Lagrange* 第 3 卷 | 预解式、根置换和低次方程统一分析的原典；阅读重点是问题重组，而非寻找现代群论的现成术语 | 公共领域全集版本与 Gallica／图书馆书目 |
| Paolo Ruffini，*Teoria generale delle equazioni* 及后续著作 | 1799；后续修改与答辩包括 1813 年文本 | 一般五次根式不可解的早期证明尝试；须与 Abel、Galois 和现代史学共同阅读，既不能当作完整现代证明，也不能抹除其置换思想 | 公共领域版本与 Kiernan 1971 的史学导航 |
| Niels Henrik Abel，*Mémoire sur les équations algébriques…*；*Beweis der Unmöglichkeit…* | 1824 小册；1826 *Journal für die reine und angewandte Mathematik* 1，65–84；后收入 *Oeuvres complètes* | 一般五次方程根式不可解的原始证明文本；1824 与 1826 版本详略不同，引用应标明所用文本 | 公共领域 *Oeuvres* 与 Abel 文献馆藏 |
| Évariste Galois，方程论手稿与书信 | 1830—1832；Liouville 1846 年刊布 *Œuvres mathématiques d'Évariste Galois*；Peter M. Neumann 校勘英译，2011；2013 年更正第 2 次印刷 | 根式可解性、群与域思想的原始材料；优先用 Neumann 区分手稿层次、草稿、刊布文本和现代解释 | [Neumann 版 DOI](https://doi.org/10.4171/104) |
| Charles-François Sturm，*Mémoire sur la résolution des équations numériques* | 1829 摘要；1835 *Mémoires présentés par divers savants…* 6，273–318 | 实根计数定理的原始文献；先读现代算法教材理解定理，再回原典核对表述和范围 | 公共领域版本与图书馆书目 |
| Carl Friedrich Gauss，*Disquisitiones Arithmeticae* | 1801；英译及现代重印多种 | 分圆、同余和可构造性理论的基础原典，主与 C0、C1 和 Galois 理论交叉；不是专门的三次四次求根教材 | 公共领域原文与 Yale 英译书目 |

## 3. 多地域代数史与方程论史

| 专著 | 版本 | 学术定位与适用读者 |
|---|---|---|
| Jens Høyrup，*Lengths, Widths, Surfaces: A Portrait of Old Babylonian Algebra and Its Kin* | Springer，2002 | 古巴比伦“代数”概念的现代史学重建，强调文本、度量与实践语境；用于纠正把现代公式直接倒写进泥板的习惯。[DOI](https://doi.org/10.1007/978-1-4757-3685-4) |
| Roshdi Rashed，*The Development of Arabic Mathematics: Between Arithmetic and Algebra* | Kluwer，1994 | 阿拉伯数学中算术、代数及算法传统的权威研究；适合与 al-Khwarizmi 原典对读。[DOI](https://doi.org/10.1007/978-94-017-3274-1) |
| B. L. van der Waerden，*A History of Algebra: From al-Khwārizmī to Emmy Noether* | Springer，1985 | 从阿拉伯代数到近现代结构代数的长时段导航；覆盖广，具体优先权仍需与更新史学和原文互证。[DOI](https://doi.org/10.1007/978-3-642-51599-6) |
| B. M. Kiernan，*The Development of Galois Theory from Lagrange to Artin* | *Archive for History of Exact Sciences* 8，1971，40–154 | Galois 理论从预解式到现代域论的经典史学论文；校正“1832 年一次完成”的神话。[DOI](https://doi.org/10.1007/BF00327219) |
| Jean-Pierre Tignol，*Galois' Theory of Algebraic Equations* | 第 2 版，World Scientific，2016 | 以历史原文和概念发展组织 Galois 理论，兼顾方程论与现代数学；比单纯人名年表更适合核对思想演变。[DOI](https://doi.org/10.1142/9719) |
| Peter M. Neumann，*The Mathematical Writings of Évariste Galois* | European Mathematical Society，2011；2013 年更正第 2 次印刷 | Galois 手稿的校勘、英译与评论；研究原始文本时的首选现代版本。[DOI](https://doi.org/10.4171/104) |
| Jean-Claude Martzloff，*A History of Chinese Mathematics* | Springer 英译本，1997 | 中国数学文本、算法与社会语境的综合导航；用于定位《九章算术》和宋元代数，不替代专门校勘。[DOI](https://doi.org/10.1007/978-3-540-33783-6) |
| John Stillwell，*Mathematics and Its History* | 第 3 版，Springer，2010 | 将代数、几何、数论和分析放在相互关联的历史中，适合建立总图；专门归属仍需查原始文献。[DOI](https://doi.org/10.1007/978-1-4419-6053-5) |
| Peter Pesic，*Abel's Proof: An Essay on the Sources and Meaning of Mathematical Unsolvability* | MIT Press，2003 | Abel 不可解证明的来源和意义的短篇史学导引；适合入门，不替代 Abel 原文或 Kiernan 的详细研究 |
| Judith V. Grabiner，*The Origins of Cauchy's Rigorous Calculus* | MIT Press，1981；Dover 重印 | 用于理解十九世纪严格化背景及代数基本定理、不等式和分析之间的历史关系；属于分析接轨阅读 |

## 4. 方程论、Galois 理论与抽象代数教材

| 专著 | 版本 | 学术定位与阅读提示 |
|---|---|---|
| Ian Stewart，*Galois Theory* | 第 5 版，CRC Press，2022；部分书目按发行年记 2023 | 现代 Galois 理论入门正典，含历史动机、域扩张、群和方程；适合第一本系统教材，引用时以实际题名页为准。[DOI](https://doi.org/10.1201/9781003213949) |
| David A. Cox，*Galois Theory* | 第 2 版，Wiley，2012 | 强调多项式、计算、经典问题与 Galois 理论的联系，适合从初等方程进入结构理论。[DOI](https://doi.org/10.1002/9781118218457) |
| Harold M. Edwards，*Galois Theory* | Springer GTM 101，1984 | 接近历史问题与构造性方法的大学教材；适合与 Stewart 对照，不宜只读现代定义而跳过方程背景。[出版社书目](https://link.springer.com/book/9780387909806) |
| Emil Artin，*Galois Theory* | 第 2 版，Notre Dame Mathematical Lectures 2，1944；后有 Dover 等重印 | 现代抽象表述形成史上的短经典；篇幅精炼，需先有多项式和群论准备 |
| J. S. Milne，*Fields and Galois Theory* | 作者公开课程讲义；当前公开 v5.10（2022），页面说明该版冻结，后续修订见图书版 | 合法公开的域论与 Galois 理论参考，适合查定义和定理；下载时记录版本号和日期。[作者页面](https://www.jmilne.org/math/CourseNotes/ft.html) |
| Gunter Malle、B. Heinrich Matzat，*Inverse Galois Theory* | 第 2 版，Springer，2018 | 逆 Galois、刚性方法、正则实现与专门构造的研究专著；明显属于高等接轨。[DOI](https://doi.org/10.1007/978-3-662-55420-3) |
| David S. Dummit、Richard M. Foote，*Abstract Algebra* | 第 3 版，Wiley，2004 | 群、环、域、模和 Galois 理论的通用参考；用于补结构基础，不需为 C2 通读全部章节 |
| Serge Lang，*Algebra* | 修订第 3 版，Springer GTM 211，2002 | 内容广泛的抽象代数标准参考，适合查读而非零基础入门； Galois、多项式和域论章节可选取。[DOI](https://doi.org/10.1007/978-1-4613-0041-0) |
| B. L. van der Waerden，*Algebra* I–II | 德文原作与英译、重印版本众多 | 结构代数形成史上的经典教材；引用须标具体卷、版和语言，不能把 1930 年代初版与后世修订混为一谈 |

## 5. 实闭域、可判定性与元数学原始文献

| 年份 | 文献 | 核心用途与入口 |
|---|---|---|
| 1900；1927 | David Hilbert 第十七问题；Emil Artin，*Über die Zerlegung definiter Funktionen in Quadrate*，*Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg* 5，100–115 | 非负有理函数平方和表示的原始解答，与实闭域和正性理论相连。[DOI](https://doi.org/10.1007/BF02952513) |
| 1948；1951 | Alfred Tarski，*A Decision Method for Elementary Algebra and Geometry*，RAND R-109，J. C. C. McKinsey 协助出版 | RCF 判定、量词消去和初等代数范围的原始技术文献；先读引论和系统定义，再进入具体判定过程。[RAND 页面](https://www.rand.org/pubs/reports/R109.html)；[公开 PDF](https://www.rand.org/content/dam/rand/pubs/reports/2008/R109.pdf) |
| 1949 | Julia Robinson，*Definability and Decision Problems in Arithmetic*，*Journal of Symbolic Logic* 14(2)，98–114 | 在有理数域中一阶定义整数，证明其完整一阶理论不可判定；用于阻止把 RCF 推广到 $\mathbb Q$。[DOI](https://doi.org/10.2307/2266510) |
| 1954 | Abraham Seidenberg，*A New Decision Method for Elementary Algebra*，*Annals of Mathematics* 60(2)，365–374 | 实初等代数的新判定路线，Tarski–Seidenberg 传统的重要原始论文。[DOI](https://doi.org/10.2307/1969640) |
| 1961 | Martin Davis、Hilary Putnam、Julia Robinson，*The Decision Problem for Exponential Diophantine Equations*，*Annals of Mathematics* 74(3)，425–436 | DPRM 的关键前驱结果，连接可枚举集与指数丢番图集；与 1970 年最终定理分开引用。[DOI](https://doi.org/10.2307/1970289) |
| 1969 | Paul J. Cohen，*Decision Procedures for Real and p-adic Fields*，*Communications on Pure and Applied Mathematics* 22，131–151 | Cohen 的判定算法原文；可据此核查“实用”措辞究竟声称了什么。[DOI](https://doi.org/10.1002/cpa.3160220202) |
| 1970 | Yuri V. Matiyasevich，*Enumerable Sets Are Diophantine*，*Doklady Akademii Nauk SSSR* 191，279–282；英译 *Soviet Mathematics Doklady* 11，354–357 | 完成 DPRM 否定整数 Hilbert 第十问题的关键论文；引用时区分俄文原作与英译页码 |
| 1988 | Lou van den Dries，*Alfred Tarski's Elimination Theory for Real Closed Fields*，*Journal of Symbolic Logic* 53(1)，7–19 | 塔斯基消元理论、历史和现代模型论意义的权威导读；读 Tarski 原文前后均适用。[DOI](https://doi.org/10.2307/2274424) |
| 1993 | Yuri V. Matiyasevich，*Hilbert's Tenth Problem*，MIT Press | DPRM、丢番图可定义性和不可判定性的专著；用于 C0／C2 边界，不能被实代数判定教材替代 |
| 1998 | B. F. Caviness、J. R. Johnson 编，*Quantifier Elimination and Cylindrical Algebraic Decomposition*，Springer | 汇集 Tarski、Collins 等量词消去与 CAD 关键文本，并含后续说明；适合按篇选读。[DOI](https://doi.org/10.1007/978-3-7091-9459-1) |
| 2016 | Jochen Koenigsmann，*Defining $\mathbb Z$ in $\mathbb Q$*，*Annals of Mathematics* 183(1)，73–93 | 用全称公式在有理数域中定义整数的现代成果；与 Julia Robinson、Poonen 和 2026 年存在定义成果分层阅读。[DOI](https://doi.org/10.4007/annals.2016.183.1.2) |

## 6. 计算代数、实根与量词消去专著

| 专著 | 版本 | 学术定位 |
|---|---|---|
| David A. Cox、John Little、Donal O'Shea，*Ideals, Varieties, and Algorithms* | 第 4 版，Springer，2015 | Gröbner 基、理想、簇和消元的最佳入门主线之一；从计算例子进入交换代数与代数几何。[DOI](https://doi.org/10.1007/978-3-319-16721-3) |
| Thomas Becker、Volker Weispfenning，*Gröbner Bases: A Computational Approach to Commutative Algebra* | Springer，1993 | Gröbner 基与交换代数计算的深入专著；适合在 Cox—Little—O'Shea 之后查读。[DOI](https://doi.org/10.1007/978-1-4612-0913-3) |
| Bhubaneswar Mishra，*Algorithmic Algebra* | Springer，1993 | 多项式 gcd、结果式、实根、Gröbner 基、代数数和计算算法的宽广参考；特别适合连接 C2 各算法传统。[DOI](https://doi.org/10.1007/978-1-4612-4344-1) |
| Joachim von zur Gathen、Jürgen Gerhard，*Modern Computer Algebra* | 第 3 版，Cambridge University Press，2013 | 多项式算术、Euclid 算法、因式分解、Gröbner 基和复杂性的系统教材；用于补精确算法基础。[DOI](https://doi.org/10.1017/CBO9781139856065) |
| Saugata Basu、Richard Pollack、Marie-Françoise Roy，*Algorithms in Real Algebraic Geometry* | 第 2 版，Springer，2006 | 实闭域、半代数集、实根和判定算法的标准参考；支撑 RCF 的现代算法与复杂性表述。[DOI](https://doi.org/10.1007/3-540-33099-2) |
| Jacek Bochnak、Michel Coste、Marie-Françoise Roy，*Real Algebraic Geometry* | Springer 英译本，1998 | 实代数几何理论专著，覆盖实闭域、半代数集和实簇；属于高等接轨，不是不等式解题书。[DOI](https://doi.org/10.1007/978-3-662-03718-8) |
| Alexander Prestel、Charles N. Delzell，*Positive Polynomials: From Hilbert's 17th Problem to Real Algebra* | Springer，2001 | 从 Hilbert 第十七问题进入实代数、正性和平方和；用于澄清 Artin 定理及其后续。[DOI](https://doi.org/10.1007/978-3-662-04648-7) |
| Murray Marshall，*Positive Polynomials and Sums of Squares* | AMS Mathematical Surveys and Monographs 146，2008 | Positivstellensätze、平方和和矩问题的研究型导引；阅读时保留紧性与 Archimedean 条件。[DOI](https://doi.org/10.1090/surv/146) |
| Bernd Sturmfels，*Solving Systems of Polynomial Equations* | AMS CBMS 97，2002 | 多项式系统、结果式、Gröbner 基、代数数和数值方法的紧凑导引；适合比较不同“求解”含义。[DOI](https://doi.org/10.1090/cbms/097) |
| 吴文俊，*Mechanical Theorem Proving in Geometries: Basic Principles* | 中文原著，科学出版社，1984；Xiaofan Jin、Dongming Wang 英译，Springer，1994 | Ritt 特征列与三角化的系统专著；虽以几何为题，亦是 C2 多项式消元和机器证明的重要接轨文献。[DOI](https://doi.org/10.1007/978-3-7091-6639-0) |

## 7. 计算代数与实量词消去原始论文、综述

| 年份 | 文献 | 核心用途与入口 |
|---|---|---|
| 1829；1835 | Charles-François Sturm，*Analyse d'un mémoire…*；*Mémoire sur la résolution des équations numériques* | Sturm 定理的原始节点；现代引用须注明使用摘要还是 1835 完整论文 |
| 1965；2006 | Bruno Buchberger，博士论文及英译 *Bruno Buchberger's PhD Thesis 1965: An Algorithm for Finding the Basis Elements of the Residue Class Ring of a Zero Dimensional Polynomial Ideal*，*Journal of Symbolic Computation* 41，475–511 | Gröbner 基算法原始论文的英译；用于核对算法起点，不把后来的全部理论倒填进 1965 年。[DOI](https://doi.org/10.1016/j.jsc.2005.09.007) |
| 1975 | George E. Collins，*Quantifier Elimination for Real Closed Fields by Cylindrical Algebraic Decomposition*，LNCS 33，134–183 | CAD 原始会议论文；现代实闭域算法史关键节点。[DOI](https://doi.org/10.1007/3-540-07407-4_17) |
| 1976 | George E. Collins，*Quantifier Elimination for Real Closed Fields by Cylindrical Algebraic Decomposition: A Synopsis*，*ACM SIGSAM Bulletin* 10(1)，10–12 | CAD 的简短说明，可与 1975 长文及后续实现史对读。[DOI](https://doi.org/10.1145/1093390.1093393) |
| 1982 | A. K. Lenstra、H. W. Lenstra Jr.、L. Lovász，*Factoring Polynomials with Rational Coefficients*，*Mathematische Annalen* 261，515–534 | LLL 格约化用于有理系数多项式分解的原始论文。[DOI](https://doi.org/10.1007/BF01457454) |
| 1982／1983 | George E. Collins，*Quantifier Elimination for Real Closed Fields: A Guide to the Literature*，收入 *Computer Algebra: Symbolic and Algebraic Computation*，Computing Supplementum 4，Springer，79–81 | 回顾 Tarski、Seidenberg、Cohen 和 CAD 的成本及发展；校正“Cohen 已给出无条件实用程序”的直接文献。传统书目多记 1982，Springer 电子书记 1983，引用时标明所用版本。[章节 DOI](https://doi.org/10.1007/978-3-7091-7551-4_6) |
| 1997 | Volker Weispfenning，*Quantifier Elimination for Real Algebra—The Quadratic Case and Beyond*，*Applicable Algebra in Engineering, Communication and Computing* 8，85–101 | 低次实量词消去和虚拟替换传统的重要论文；用于说明特殊片段与通用 CAD 的差别。[DOI](https://doi.org/10.1007/s002000050055) |
| 2009 | Jeremy Avigad、Edward Dean、John Mumma，*A Formal System for Euclid's Elements* | 虽属 C1 交叉，可用于比较“形式证明系统”与“实闭域判定算法”；不因共享代数后台就视为同一方法。[DOI](https://doi.org/10.1017/S1755020309990098) |
| 2017 | Thomas Sturm，*A Survey of Some Methods for Real Quantifier Elimination, Decision, and Satisfiability and Their Applications*，*Mathematics in Computer Science* 11，483–502 | 现代实量词消去方法与应用的综合综述，适合选择后续专题和核查术语。[DOI](https://doi.org/10.1007/s11786-017-0319-z) |

## 8. 初等不等式与正性经典文献

| 文献 | 版本 | 用途与注意事项 |
|---|---|---|
| G. H. Hardy、J. E. Littlewood、G. Pólya，*Inequalities* | 第 2 版，Cambridge University Press，1952；初版 1934 | 经典不等式理论正典，系统连接代数、分析和积分形式；不属于纯中学技巧汇编 |
| J. Michael Steele，*The Cauchy-Schwarz Master Class: An Introduction to the Art of Mathematical Inequalities* | Cambridge University Press，2004 | 以问题和证明策略组织经典不等式，适合补方法网络；阅读时仍须记录定义域和等号条件。[DOI](https://doi.org/10.1017/CBO9780511817106) |
| T. S. Motzkin，*The Arithmetic-Geometric Inequality* | 收入 O. Shisha 编 *Inequalities*，Academic Press，1967，205–224 | 含经典非负但非多项式平方和的例子；引用时核查具体多项式和所在章节，不以二手口号替代原文 |
| Emil Artin，*Über die Zerlegung definiter Funktionen in Quadrate* | 1927 | Hilbert 第十七问题的原始解答；与 Prestel—Delzell、Marshall 对读，避免把有理函数平方和误写成多项式平方和。[DOI](https://doi.org/10.1007/BF02952513) |
| Konrad Schmüdgen，*The K-Moment Problem for Compact Semi-Algebraic Sets* | *Mathematische Annalen* 289，1991，203–206 | 紧半代数集上正性证书的重要原始论文；假设和结论不可简化为无条件“正即平方和”。[DOI](https://doi.org/10.1007/BF01446568) |
| Mihai Putinar，*Positive Polynomials on Compact Semi-Algebraic Sets* | *Indiana University Mathematics Journal* 42，1993，969–984 | 平方和证书与优化的重要原始文献；使用时标明二次模及 Archimedean 条件。[DOI](https://doi.org/10.1512/iumj.1993.42.42045) |

## 9. 2026 年状态变化的原始材料与解释材料

| 材料 | 当前版本与证据角色 | 使用规则 |
|---|---|---|
| OpenAI，*Hilbert's Tenth Problem over the Rational Numbers* | 2026-10-06 手稿；[官方仓库目录](https://github.com/openai/math/tree/main/preprints/Hilberts-tenth-problem-over-the-rational-numbers-October-6-2026) | 作为 2026 年否定解答的最初公开材料之一登记；其依赖的另两项宣布结果须分别核查，不与后续独立路线合并 |
| Manjul Bhargava、Ashay Burungale，*A Diophantine Definition of $\mathbb Z$ in $\mathbb Q$* | arXiv:2611.16130v2，2026-11-19；[摘要页](https://arxiv.org/abs/2611.16130) | 给出 $\mathbb Z$ 在 $\mathbb Q$ 中的丢番图定义并推出存在理论不可判定；引论声明不依赖 OpenAI 所宣布的 $2$-converse 与 $2$-adic Fontaine–Mazur 结果。当前按预印本引用 |
| Zhi-Wei Sun，*38 Unknowns for Hilbert's Tenth Problem over the Rationals* | arXiv:2610.20691v4，2026-11-27；[摘要页](https://arxiv.org/abs/2610.20691) | 题名的变量数随版本变化，引用必须写版本；用于跟踪定量改进，不用一个无版本的旧标题代表最新状态 |
| Xiaoyu Huang、Blake Jackson、Kyu-Hwan Lee、Bjorn Poonen、Rachel Pries、Shaowu Zhang，*The Mathieu Group $M_{23}$ Is a Galois Group over $\mathbb Q$* | arXiv:2608.08538v2，2026-10-07；[摘要页](https://arxiv.org/abs/2608.08538) | $M_{23}$ 的显式实现与散在单群清单补齐；不能作为一般逆 Galois 问题已解决的引文 |
| Shuhong Gao，*Counterexamples to the Jacobian Conjecture in Dimensions Greater than Two* | arXiv:2608.00222v2，2026-11-04；[摘要页](https://arxiv.org/abs/2608.00222)；[HTML 全文](https://arxiv.org/html/2608.00222v2) | 自包含记录三维反例背景并推广到所有 $n>2$，附精确有理数核验脚本；作者含 AI 参与披露，应按论文的证明、脚本和复核材料本身评价 |
| Terence Tao，*A Digestion of the Jacobian Conjecture Counterexample* | 2026-07-21；[作者博客](https://terrytao.wordpress.com/2026/07/21/a-digestion-of-the-jacobian-conjecture-counterexample/) | 专家对早期三维反例机制的解释，帮助理解 tangent-sweep 路线；博客不是正式期刊替代品，二维仍开放的限定必须保留 |
| Hyman Bass、Edwin H. Connell、David Wright，*The Jacobian Conjecture: Reduction of Degree and Formal Expansion of the Inverse* | *Bulletin of the AMS* 7，1982，287–330；[DOI](https://doi.org/10.1090/S0273-0979-1982-15032-7) | 2026 年前 Jacobian 理论和约化的经典论文；用于理解反例之前的理论背景，不用来否定新状态 |
| Arno van den Essen，*Polynomial Automorphisms and the Jacobian Conjecture* | Birkhäuser，2000 | Jacobian 猜想的标准专著和历史背景；其“猜想未决”的历史表述必须按 2026 年状态卡更新 |

## 10. 公开电子资源与合法获取

| 资源 | 内容 | 链接与使用提示 |
|---|---|---|
| RAND，Tarski R-109 | 1948 报告、1951 修订的公开产品页与 PDF | [产品页](https://www.rand.org/pubs/reports/R109.html)；[公开 PDF](https://www.rand.org/content/dam/rand/pubs/reports/2008/R109.pdf)。本包只给入口，不镜像文件 |
| Internet Archive，Rosen 1831 | al-Khwarizmi 的十九世纪英译公开扫描 | [公开版](https://archive.org/details/algebraofmohamme00khuwrich)；属公共领域历史译本，术语须与现代校勘对照 |
| J. S. Milne，课程讲义 | *Fields and Galois Theory* 等作者公开讲义 | [作者数学页面](https://www.jmilne.org/math/CourseNotes/)；下载时记录具体版本与日期 |
| arXiv，Bhargava—Burungale | $\mathbb Z$ 在 $\mathbb Q$ 中丢番图定义的预印本 | [arXiv:2611.16130](https://arxiv.org/abs/2611.16130)；引用 v2，后续版本须重新核对 |
| OpenAI Math，官方手稿库 | 2026 年 10 月数学手稿及辅助材料 | [相关目录](https://github.com/openai/math/tree/main/preprints/Hilberts-tenth-problem-over-the-rational-numbers-October-6-2026)；不因仓库公开就视为期刊审稿完成 |
| arXiv，Huang 等 | $M_{23}$ 在 $\mathbb Q$ 上的实现 | [arXiv:2608.08538](https://arxiv.org/abs/2608.08538)；显式计算与精确证明的角色须分开说明 |
| arXiv，Gao | 高维 Jacobian 反例与精确核验材料 | [arXiv:2608.00222v2](https://arxiv.org/abs/2608.00222v2)；HTML 附录列出脚本、运行环境和精确核验范围 |
| Tao，作者博客 | Jacobian 反例的专家解释 | [2026-07-21 文章](https://terrytao.wordpress.com/2026/07/21/a-digestion-of-the-jacobian-conjecture-counterexample/)；解释材料与原始预印本分开引用 |
| Springer／Cambridge／AMS／DOI | 现代专著和论文的合法书目入口 | 本文件各条 DOI 用于版本定位；机构订阅、作者公开稿和公共领域版本的访问权不同，不绕过付费墙 |
| 公共领域全集与数字图书馆 | Lagrange、Ruffini、Abel、Galois、Sturm 等历史文本 | 优先使用 Gallica、Internet Archive、大学图书馆或权威全集；记录实际扫描版本和页码，不使用无来源转载站 |

## 11. 推荐阅读路线

### 路线 A：多地域方程与算法史

**《九章算术》“方程”章 → al-Khwarizmi／Rosen 选段 → Høyrup、Rashed → 秦九韶、李冶、朱世杰的书目与 Martzloff 导航 → van der Waerden。** 目的不是排列“谁先发现”，而是比较问题表示、合法运算、证明和算法传统。

### 路线 B：三次、四次与符号代数

**Cardano 选章 → Bombelli → Viète → Descartes → Tignol 的历史章节。** 读每一步时分别记录求根公式、参数符号、复数运算和几何翻译，不将最终现代公式直接当成原文。

### 路线 C：Abel–Ruffini–Galois

**Lagrange 选段 → Ruffini／Abel 原文导航 → Kiernan 1971 → Stewart 或 Cox → Neumann 的 Galois 校勘本 → Malle—Matzat。** 若尚无群论和域论基础，先用 Stewart 建立结构，再回原始手稿。

### 路线 D：实根、不等式与实代数几何

**Mishra 的一元多项式与实根章节 → Sturm 原文选段 → Hardy—Littlewood—Pólya 或 Steele → Artin 1927 → Prestel—Delzell → Bochnak—Coste—Roy 或 Marshall。** 特别注意“不同实根数”“非负”“平方和”“有理函数平方和”四个概念。

### 路线 E：Tarski、RCF 与不可判定边界

**Tarski R-109 引论 → Seidenberg 1954 → Cohen 1969 → van den Dries 1988 → Julia Robinson 1949 与 DPRM → Bhargava—Burungale 2026。** 这条路线用于建立论域意识：$\mathbb R$、$\mathbb C$、$\mathbb Z$、$\mathbb Q$ 的判定性质不能互相代替。

### 路线 F：计算代数与量词消去

**Cox—Little—O'Shea → Mishra 或 von zur Gathen—Gerhard → Buchberger 原论文英译 → Collins 1975 → Weispfenning 1997 → Basu—Pollack—Roy → Sturm 2017。** 读每个算法时写下输入、输出、系数域、量词范围、非退化条件和最坏成本。

## 12. 引用与收藏注意事项

- 引用 Abel 时区分 **1824 小册与 1826 详细论文**；引用 Galois 时区分 **手稿、1846 刊布、Neumann 2011 校勘英译**。
- 引用 Tarski 时区分 **1930—1931 早期公布、1948 RAND、1951 修订、1998 重印**；不要只写“塔斯基 1951”而省略文本范围。
- Stewart 第 5 版存在 **2022／2023** 书目记录差异，正式参考文献以实际题名页和 DOI 元数据为准；Tignol 则须区分 **2001 初版与 2016 第 2 版**。
- Cohen 的“实用”问题必须结合原文与 Collins 的回顾；CAD 的效率也不能由“算法存在”直接推出。
- 引用 CAD、Gröbner 基和吴氏方法时，分别写清 **实公式／多项式理想／三角化与非退化条件**，不得互换算法名称。
- 对 2026 年预印本，保存 **标题、作者、编号、版本、提交日期、核验方式、AI 披露和期刊状态**；arXiv:2610.20691 的标题随版本变化，尤其不能只写标题不写版本。
- 对开放问题，保存“状态截至日期＋原始论文／可靠综述”；特例完成不能升级为一般问题解决，预印本也不能自动标成正式期刊论文。
- 电子书收藏应由使用者在本地完成；仓库保存书目和合法链接，不保存来源不明的扫描本。

---

*书目快照：2026-12-03。后续版本、期刊决定和预印本修订应作为带日期的新增记录，不应静默覆盖本快照。*

---

# English Version

## 1. Rules of Use

1. **Separate original, manuscript and edition dates**: Galois' key manuscripts, Liouville's 1846 publication and Neumann's 2011 critical English edition are three distinct levels. Tarski's results of the 1930s, the 1948 RAND report, the 1951 revision and the 1998 reprint likewise must not be merged.
2. **Identify the object of a negative theorem**: Abel–Ruffini rules out a general radical formula for higher-degree equations, not complex roots, special equations, the Galois criterion or numerical algorithms. Even when citing a book title, check precisely what its author proves.
3. **Distinguish senses of “elementary algebra”**: a school syllabus, an allowed class of elementary expressions and Tarski's first-order elementary algebra are not coextensive. RCF citations require an explicit universe, language and quantifier scope.
4. **Primary texts, histories, textbooks and algorithmic monographs have different jobs**: al-Khwarizmi presents historical problem classification, Rashed reconstructs its context, Stewart teaches Galois theory, and Basu–Pollack–Roy treats real-algebraic algorithms. None substitutes for the others.
5. **Identify the algorithmic task**: Sturm sequences, resultants, Gröbner bases, Wu characteristic sets, CAD, virtual substitution and numerical root-finding take different inputs and produce different outputs. They are not one operation called “computer equation solving.”
6. **Cite 2026 material by version**: give arXiv identifiers and versions for preprints, treat expert blogs as exposition, separate OpenAI's manuscript from subsequent independent proofs, and track journal status separately.
7. **Use legal electronic access**: this guide lists public editions, author manuscripts, publishers and DOI links rather than mirroring unsourced scans. Accessibility of a publisher page does not itself grant redistribution rights.
8. **Snapshot open-problem status**: even bibliographies need a consultation date. An older unqualified “open” may become obsolete after 2026 preprints and must not be copied without its date.

## 2. Classical Texts, Early Equation Texts and the Symbolic Tradition

| Work | Original and recommended edition | Purpose and qualification | Access |
|---|---|---|---|
| *Nine Chapters on the Mathematical Art* and Liu Hui's commentary | early imperial compilation, commentary of 263; English translation and commentary by Kangshen Shen, John N. Crossley and Anthony W.-C. Lun, Oxford University Press, 1999 | Key access to “Rectangular Arrays,” positive–negative rules, root extraction and algorithmic argument. Use textual and counting-board context rather than equating the arrays directly with a modern matrix textbook | [Publisher's record](https://global.oup.com/academic/product/the-nine-chapters-on-the-mathematical-art-9780198539360) |
| Karine Chemla and Guo Shuchun, *Les neuf chapitres* | Dunod, 2004 | Modern French critical translation and study of the ancient Chinese text and its commentaries. For serious textual history, without replacing the commentarial structure by modern algebraic terminology | Bibliographic navigation |
| al-Khwarizmi, *Al-Kitāb al-mukhtaṣar fī ḥisāb al-jabr wa-l-muqābala* | c. 820; English translation by Frederic Rosen, *The Algebra of Mohammed ben Musa*, 1831 | An early canon of equation classification, restoration, balancing and geometric argument. Rosen is a nineteenth-century translation and should be read with modern scholarship and Rashed | [Public edition at Internet Archive](https://archive.org/details/algebraofmohamme00khuwrich) |
| Girolamo Cardano, *Ars Magna* | 1545; English translation by T. Richard Witmer, *Ars Magna or The Rules of Algebra*, MIT Press, 1968; Dover reprint, 1993 | Central primary text for cubics, quartics and their historical setting. Distinguish the contributions of del Ferro, Tartaglia and Ferrari from Cardano's compilation and publication | Publisher and library records; no unsourced English PDF is included |
| Rafael Bombelli, *L'Algebra* | three books first published in 1572; expanded edition of 1579 | Key primary text for complex calculation and the cubic *casus irreducibilis*. Volumes and contents must be identified by edition | Bibliographic navigation |
| François Viète, *In artem analyticem isagoge* | 1591; English translation by T. R. Witmer, *The Analytic Art*, Kent State University Press, 1983; Dover reprint, 2006 | Key text for notation distinguishing knowns, unknowns and general parameters. Not every detail of present-day notation should be ascribed to Viète | Publisher and library records |
| René Descartes, *La Géométrie* | 1637; English translation by D. E. Smith and M. L. Latham, *The Geometry of René Descartes*, 1925; Dover reprint, 1954 | Primary access to coordinatization, exponent notation, equation–curve translation and the rule of signs; crosses C1 and C4 | Public editions and library records |
| Joseph-Louis Lagrange, *Réflexions sur la résolution algébrique des équations* | 1770–1771; later collected in volume 3 of *Œuvres de Lagrange* | Primary text on resolvents, permutations of roots and unified analysis of lower-degree equations. Read for the reorganization of the problem, not for ready-made modern group terminology | Public-domain collected works and Gallica／library records |
| Paolo Ruffini, *Teoria generale delle equazioni* and later works | 1799; subsequent revisions and replies including texts of 1813 | Early proof attempts for general quintic unsolvability by radicals. Read with Abel, Galois and modern historiography: neither a complete modern proof nor a contribution to be erased | Public-domain editions and Kiernan 1971 for historical navigation |
| Niels Henrik Abel, *Mémoire sur les équations algébriques…*; *Beweis der Unmöglichkeit…* | pamphlet of 1824; *Journal für die reine und angewandte Mathematik* 1, 1826, 65–84; later in *Oeuvres complètes* | Primary proofs of the general quintic's radical unsolvability. The 1824 and 1826 texts differ in detail and must be identified in citations | Public-domain *Oeuvres* and Abel archival collections |
| Évariste Galois, manuscripts and letters on equations | 1830–1832; Liouville's 1846 *Œuvres mathématiques d'Évariste Galois*; critical English edition by Peter M. Neumann, 2011; corrected second printing, 2013 | Primary material on radical solvability, groups and fields. Neumann is preferred for separating manuscript strata, drafts, published texts and modern interpretation | [DOI for Neumann's edition](https://doi.org/10.4171/104) |
| Charles-François Sturm, *Mémoire sur la résolution des équations numériques* | abstract of 1829; *Mémoires présentés par divers savants…* 6, 1835, 273–318 | Primary text for real-root counting. Learn the theorem from a modern algorithmic treatment before checking the original formulation and scope | Public-domain editions and library records |
| Carl Friedrich Gauss, *Disquisitiones Arithmeticae* | 1801; several English translations and modern reprints | Foundational text for cyclotomy, congruences and constructibility, chiefly crossing C0, C1 and Galois theory; not a dedicated cubic-and-quartic manual | Public-domain originals and Yale English-edition records |

## 3. Multi-Regional Histories of Algebra and Equations

| Monograph | Edition | Academic role and readership |
|---|---|---|
| Jens Høyrup, *Lengths, Widths, Surfaces: A Portrait of Old Babylonian Algebra and Its Kin* | Springer, 2002 | Modern historical reconstruction of Old Babylonian “algebra,” emphasizing text, metrology and practice. Corrects the habit of projecting modern formulas directly onto tablets.[DOI](https://doi.org/10.1007/978-1-4757-3685-4) |
| Roshdi Rashed, *The Development of Arabic Mathematics: Between Arithmetic and Algebra* | Kluwer, 1994 | Authoritative study of arithmetic, algebra and algorithms in Arabic mathematics; suitable for reading alongside al-Khwarizmi.[DOI](https://doi.org/10.1007/978-94-017-3274-1) |
| B. L. van der Waerden, *A History of Algebra: From al-Khwārizmī to Emmy Noether* | Springer, 1985 | Long-range navigation from Arabic algebra to modern structural algebra. Broad in coverage; particular priority claims still require comparison with newer scholarship and primary texts.[DOI](https://doi.org/10.1007/978-3-642-51599-6) |
| B. M. Kiernan, *The Development of Galois Theory from Lagrange to Artin* | *Archive for History of Exact Sciences* 8, 1971, 40–154 | Classic historical study of Galois theory from resolvents to modern field theory; corrects the myth of a theory completed once and for all in 1832.[DOI](https://doi.org/10.1007/BF00327219) |
| Jean-Pierre Tignol, *Galois' Theory of Algebraic Equations* | 2nd ed., World Scientific, 2016 | Organizes Galois theory through historical sources and conceptual development, joining equation theory with modern mathematics. More useful for conceptual genealogy than a bare list of names and dates.[DOI](https://doi.org/10.1142/9719) |
| Peter M. Neumann, *The Mathematical Writings of Évariste Galois* | European Mathematical Society, 2011; corrected second printing, 2013 | Critical text, English translation and commentary on Galois' manuscripts; the preferred modern edition for studying the primary record.[DOI](https://doi.org/10.4171/104) |
| Jean-Claude Martzloff, *A History of Chinese Mathematics* | English edition, Springer, 1997 | General navigation through Chinese mathematical texts, algorithms and social contexts. Locates the *Nine Chapters* and Song–Yuan algebra without replacing specialized critical editions.[DOI](https://doi.org/10.1007/978-3-540-33783-6) |
| John Stillwell, *Mathematics and Its History* | 3rd ed., Springer, 2010 | Places algebra, geometry, number theory and analysis in an interconnected history, useful for the overall map; specialized attributions still require primary sources.[DOI](https://doi.org/10.1007/978-1-4419-6053-5) |
| Peter Pesic, *Abel's Proof: An Essay on the Sources and Meaning of Mathematical Unsolvability* | MIT Press, 2003 | Short historical introduction to the sources and meaning of Abel's negative proof. A useful entrance, not a substitute for Abel or Kiernan |
| Judith V. Grabiner, *The Origins of Cauchy's Rigorous Calculus* | MIT Press, 1981; Dover reprint | Background for nineteenth-century rigorization and historical relations among the fundamental theorem, inequalities and analysis; belongs to the analysis junction |

## 4. Textbooks on Equations, Galois Theory and Abstract Algebra

| Monograph | Edition | Academic role and reading advice |
|---|---|---|
| Ian Stewart, *Galois Theory* | 5th ed., CRC Press, 2022; some catalogues use 2023 by issue year | A standard modern introduction with historical motivation, field extensions, groups and equations. Suitable as a first systematic textbook; use the actual title page when citing.[DOI](https://doi.org/10.1201/9781003213949) |
| David A. Cox, *Galois Theory* | 2nd ed., Wiley, 2012 | Emphasizes polynomials, computation, classical problems and their connection with Galois theory; a natural bridge from elementary equations to structure.[DOI](https://doi.org/10.1002/9781118218457) |
| Harold M. Edwards, *Galois Theory* | Springer GTM 101, 1984 | A university text close to historical problems and constructive methods. Useful alongside Stewart; do not read only modern definitions while skipping the equation background.[Publisher's record](https://link.springer.com/book/9780387909806) |
| Emil Artin, *Galois Theory* | 2nd ed., Notre Dame Mathematical Lectures 2, 1944; later Dover and other reprints | A short classic in the formation of the modern abstract formulation. Concise and best approached with prior polynomial and group preparation |
| J. S. Milne, *Fields and Galois Theory* | author's public course notes; current public v5.10 (2022), described on the page as frozen, with later corrections directed to the book edition | Legal public reference for definitions and theorems in field and Galois theory. Record version and date on download.[Author's page](https://www.jmilne.org/math/CourseNotes/ft.html) |
| Gunter Malle and B. Heinrich Matzat, *Inverse Galois Theory* | 2nd ed., Springer, 2018 | Research monograph on inverse Galois, rigidity, regular realization and specialized constructions; clearly a higher junction.[DOI](https://doi.org/10.1007/978-3-662-55420-3) |
| David S. Dummit and Richard M. Foote, *Abstract Algebra* | 3rd ed., Wiley, 2004 | General reference for groups, rings, fields, modules and Galois theory. Use it to fill structural prerequisites rather than reading every chapter for C2 |
| Serge Lang, *Algebra* | revised 3rd ed., Springer GTM 211, 2002 | Broad standard reference for abstract algebra, better for consultation than zero-prerequisite study; select the polynomial, field and Galois chapters.[DOI](https://doi.org/10.1007/978-1-4613-0041-0) |
| B. L. van der Waerden, *Algebra* I–II | numerous German originals, English translations and reprints | A classic textbook in the formation of structural algebra. Identify volume, edition and language; early 1930s texts and later revisions are not interchangeable |

## 5. Primary Literature on Real Closed Fields, Decidability and Metamathematics

| Year | Work | Core purpose and access |
|---|---|---|
| 1900; 1927 | David Hilbert's seventeenth problem; Emil Artin, *Über die Zerlegung definiter Funktionen in Quadrate*, *Abhandlungen aus dem Mathematischen Seminar der Universität Hamburg* 5, 100–115 | Original solution on representing nonnegative rational functions by sums of squares, connected with real closed fields and positivity.[DOI](https://doi.org/10.1007/BF02952513) |
| 1948; 1951 | Alfred Tarski, *A Decision Method for Elementary Algebra and Geometry*, RAND R-109, prepared with assistance from J. C. C. McKinsey | Primary technical source for RCF decision, quantifier elimination and the scope of elementary algebra. Read the introduction and system definitions before the detailed procedure.[RAND record](https://www.rand.org/pubs/reports/R109.html); [public PDF](https://www.rand.org/content/dam/rand/pubs/reports/2008/R109.pdf) |
| 1949 | Julia Robinson, *Definability and Decision Problems in Arithmetic*, *Journal of Symbolic Logic* 14(2), 98–114 | First-order definition of the integers in the rational field and undecidability of its full first-order theory; blocks extension of RCF to $\mathbb Q$.[DOI](https://doi.org/10.2307/2266510) |
| 1954 | Abraham Seidenberg, *A New Decision Method for Elementary Algebra*, *Annals of Mathematics* 60(2), 365–374 | A new decision route for real elementary algebra and a primary paper in the Tarski–Seidenberg tradition.[DOI](https://doi.org/10.2307/1969640) |
| 1961 | Martin Davis, Hilary Putnam and Julia Robinson, *The Decision Problem for Exponential Diophantine Equations*, *Annals of Mathematics* 74(3), 425–436 | Key precursor of DPRM connecting recursively enumerable and exponential Diophantine sets; cite separately from the final 1970 theorem.[DOI](https://doi.org/10.2307/1970289) |
| 1969 | Paul J. Cohen, *Decision Procedures for Real and p-adic Fields*, *Communications on Pure and Applied Mathematics* 22, 131–151 | Cohen's original decision algorithm; consult it to determine what any claim of practicality actually asserts.[DOI](https://doi.org/10.1002/cpa.3160220202) |
| 1970 | Yuri V. Matiyasevich, *Enumerable Sets Are Diophantine*, *Doklady Akademii Nauk SSSR* 191, 279–282; English translation *Soviet Mathematics Doklady* 11, 354–357 | The decisive paper completing DPRM's negative solution over the integers. Distinguish Russian original and English pagination |
| 1988 | Lou van den Dries, *Alfred Tarski's Elimination Theory for Real Closed Fields*, *Journal of Symbolic Logic* 53(1), 7–19 | Authoritative guide to Tarski's elimination theory, its history and modern model-theoretic meaning, useful before or after the original.[DOI](https://doi.org/10.2307/2274424) |
| 1993 | Yuri V. Matiyasevich, *Hilbert's Tenth Problem*, MIT Press | Monograph on DPRM, Diophantine definability and undecidability. Supports the C0／C2 boundary and is not replaced by real-algebraic decision texts |
| 1998 | B. F. Caviness and J. R. Johnson, eds., *Quantifier Elimination and Cylindrical Algebraic Decomposition*, Springer | Collects key texts by Tarski, Collins and others with later commentary; suitable for selective reading.[DOI](https://doi.org/10.1007/978-3-7091-9459-1) |
| 2016 | Jochen Koenigsmann, *Defining $\mathbb Z$ in $\mathbb Q$*, *Annals of Mathematics* 183(1), 73–93 | Modern universal definition of the integers in the rational field; read on a different level from Julia Robinson, Poonen and the existential definitions of 2026.[DOI](https://doi.org/10.4007/annals.2016.183.1.2) |

## 6. Monographs on Computer Algebra, Real Roots and Quantifier Elimination

| Monograph | Edition | Academic role |
|---|---|---|
| David A. Cox, John Little and Donal O'Shea, *Ideals, Varieties, and Algorithms* | 4th ed., Springer, 2015 | One of the best introductory routes to Gröbner bases, ideals, varieties and elimination, proceeding from computational examples into commutative algebra and algebraic geometry.[DOI](https://doi.org/10.1007/978-3-319-16721-3) |
| Thomas Becker and Volker Weispfenning, *Gröbner Bases: A Computational Approach to Commutative Algebra* | Springer, 1993 | An advanced monograph on Gröbner bases and computational commutative algebra, suitable for consultation after Cox–Little–O'Shea.[DOI](https://doi.org/10.1007/978-1-4612-0913-3) |
| Bhubaneswar Mishra, *Algorithmic Algebra* | Springer, 1993 | A broad reference on polynomial gcd, resultants, real roots, Gröbner bases, algebraic numbers and computational algorithms, especially useful for connecting C2's algorithmic traditions.[DOI](https://doi.org/10.1007/978-1-4612-4344-1) |
| Joachim von zur Gathen and Jürgen Gerhard, *Modern Computer Algebra* | 3rd ed., Cambridge University Press, 2013 | A systematic text on polynomial arithmetic, the Euclidean algorithm, factorization, Gröbner bases and complexity; supplies foundations for exact algorithms.[DOI](https://doi.org/10.1017/CBO9781139856065) |
| Saugata Basu, Richard Pollack and Marie-Françoise Roy, *Algorithms in Real Algebraic Geometry* | 2nd ed., Springer, 2006 | Standard reference for real closed fields, semialgebraic sets, real roots and decision algorithms; supports modern algorithmic and complexity statements about RCF.[DOI](https://doi.org/10.1007/3-540-33099-2) |
| Jacek Bochnak, Michel Coste and Marie-Françoise Roy, *Real Algebraic Geometry* | English edition, Springer, 1998 | Theoretical monograph covering real closed fields, semialgebraic sets and real varieties; a higher junction rather than a manual of inequality tricks.[DOI](https://doi.org/10.1007/978-3-662-03718-8) |
| Alexander Prestel and Charles N. Delzell, *Positive Polynomials: From Hilbert's 17th Problem to Real Algebra* | Springer, 2001 | Moves from Hilbert's seventeenth problem into real algebra, positivity and sums of squares; clarifies Artin's theorem and its successors.[DOI](https://doi.org/10.1007/978-3-662-04648-7) |
| Murray Marshall, *Positive Polynomials and Sums of Squares* | AMS Mathematical Surveys and Monographs 146, 2008 | Research guide to Positivstellensätze, sums of squares and moment problems. Compactness and Archimedean hypotheses must be retained while reading.[DOI](https://doi.org/10.1090/surv/146) |
| Bernd Sturmfels, *Solving Systems of Polynomial Equations* | AMS CBMS 97, 2002 | Compact guide to polynomial systems, resultants, Gröbner bases, algebraic numbers and numerical methods, useful for comparing different senses of “solving.”[DOI](https://doi.org/10.1090/cbms/097) |
| Wu Wen-tsün, *Mechanical Theorem Proving in Geometries: Basic Principles* | Chinese original, Science Press, 1984; English translation by Xiaofan Jin and Dongming Wang, Springer, 1994 | Systematic monograph on Ritt characteristic sets and triangularization. Although framed around geometry, it is also an important C2 junction for polynomial elimination and mechanical proving.[DOI](https://doi.org/10.1007/978-3-7091-6639-0) |

## 7. Original Papers and Surveys in Computer Algebra and Real Quantifier Elimination

| Year | Work | Core purpose and access |
|---|---|---|
| 1829; 1835 | Charles-François Sturm, *Analyse d'un mémoire…*; *Mémoire sur la résolution des équations numériques* | Original nodes of Sturm's theorem. Modern citations must specify whether they use the abstract or the full 1835 paper |
| 1965; 2006 | Bruno Buchberger, doctoral dissertation and English translation *Bruno Buchberger's PhD Thesis 1965: An Algorithm for Finding the Basis Elements of the Residue Class Ring of a Zero Dimensional Polynomial Ideal*, *Journal of Symbolic Computation* 41, 475–511 | English translation of the original paper on the Gröbner-basis algorithm, used to check the algorithmic starting point without retroactively assigning all later theory to 1965.[DOI](https://doi.org/10.1016/j.jsc.2005.09.007) |
| 1975 | George E. Collins, *Quantifier Elimination for Real Closed Fields by Cylindrical Algebraic Decomposition*, LNCS 33, 134–183 | Original CAD conference paper and a key node in the modern algorithmic history of real closed fields.[DOI](https://doi.org/10.1007/3-540-07407-4_17) |
| 1976 | George E. Collins, *Quantifier Elimination for Real Closed Fields by Cylindrical Algebraic Decomposition: A Synopsis*, *ACM SIGSAM Bulletin* 10(1), 10–12 | A short account of CAD to read alongside the 1975 full paper and the later history of implementations.[DOI](https://doi.org/10.1145/1093390.1093393) |
| 1982 | A. K. Lenstra, H. W. Lenstra Jr. and L. Lovász, *Factoring Polynomials with Rational Coefficients*, *Mathematische Annalen* 261, 515–534 | Original paper applying LLL lattice reduction to factorization of polynomials with rational coefficients.[DOI](https://doi.org/10.1007/BF01457454) |
| 1982／1983 | George E. Collins, *Quantifier Elimination for Real Closed Fields: A Guide to the Literature*, in *Computer Algebra: Symbolic and Algebraic Computation*, Computing Supplementum 4, Springer, 79–81 | Reviews Tarski, Seidenberg, Cohen, CAD costs and subsequent development; a direct source for correcting the claim that Cohen had supplied an unconditionally practical procedure. Traditional bibliographies often use 1982, while Springer's electronic record gives 1983; identify the edition cited.[Chapter DOI](https://doi.org/10.1007/978-3-7091-7551-4_6) |
| 1997 | Volker Weispfenning, *Quantifier Elimination for Real Algebra—The Quadratic Case and Beyond*, *Applicable Algebra in Engineering, Communication and Computing* 8, 85–101 | Important paper in the low-degree real quantifier-elimination and virtual-substitution tradition; clarifies the difference between special fragments and general CAD.[DOI](https://doi.org/10.1007/s002000050055) |
| 2009 | Jeremy Avigad, Edward Dean and John Mumma, *A Formal System for Euclid's Elements* | A C1 crossing useful for comparing a formal proof system with a real-closed-field decision algorithm; shared algebraic infrastructure does not make them the same method.[DOI](https://doi.org/10.1017/S1755020309990098) |
| 2017 | Thomas Sturm, *A Survey of Some Methods for Real Quantifier Elimination, Decision, and Satisfiability and Their Applications*, *Mathematics in Computer Science* 11, 483–502 | Comprehensive modern survey of real quantifier-elimination methods and applications, useful for selecting later topics and checking terminology.[DOI](https://doi.org/10.1007/s11786-017-0319-z) |

## 8. Classical Literature on Elementary Inequalities and Positivity

| Work | Year／edition | Purpose and qualification |
|---|---|---|
| G. H. Hardy, J. E. Littlewood and G. Pólya, *Inequalities* | 1934; 2nd ed., Cambridge, 1952 | Classic monograph on inequalities, means, convexity and analysis. More analytic than purely high-school algebra; select chapters for C2 and C3 |
| J. Michael Steele, *The Cauchy-Schwarz Master Class* | Cambridge／MAA, 2004 | A problem-driven modern text on Cauchy–Schwarz and related methods, with exercises and algorithmic insight; suitable after basic inequality manipulation.[DOI](https://doi.org/10.1017/CBO9780511817106) |
| T. S. Motzkin, *The Arithmetic-Geometric Inequality*, in *Inequalities*, ed. Oved Shisha | Academic Press, 1967, 205–224 | Classic source for the standard explicit example separating nonnegativity from polynomial sums of squares. When recording the explicit polynomial, give both formula and domain |
| Emil Artin, *Über die Zerlegung definiter Funktionen in Quadrate* | 1927 | Primary solution to Hilbert's seventeenth problem in the rational-function sense; do not abbreviate it into “every nonnegative polynomial is a sum of polynomial squares.”[DOI](https://doi.org/10.1007/BF02952513) |
| Konrad Schmüdgen, *The $K$-moment Problem for Compact Semi-Algebraic Sets* | *Mathematische Annalen* 289, 1991, 203–206 | Primary positivity theorem on compact basic closed semi-algebraic sets, retaining compactness and the precise representation statement.[DOI](https://doi.org/10.1007/BF01446568) |
| Mihai Putinar, *Positive Polynomials on Compact Semi-Algebraic Sets* | *Indiana University Mathematics Journal* 42(3), 1993, 969–984 | Primary representation theorem under an Archimedean quadratic-module hypothesis. Do not use it without the condition or as an unconditional statement about all positive polynomials.[DOI](https://doi.org/10.1512/iumj.1993.42.42045) |

## 9. Primary and Expository Material for the 2026 Changes of Status

| Material | Current version and evidential role | Rule of use |
|---|---|---|
| OpenAI, *Hilbert's Tenth Problem over the Rational Numbers* | manuscript of 2026-10-06; [official repository directory](https://github.com/openai/math/tree/main/preprints/Hilberts-tenth-problem-over-the-rational-numbers-October-6-2026) | Registered as one of the first public materials for the 2026 negative answer. The two further announced results on which it relies must be checked separately and not merged with the later independent route |
| Manjul Bhargava and Ashay Burungale, *A Diophantine Definition of $\mathbb Z$ in $\mathbb Q$* | arXiv:2611.16130v2, 2026-11-19; [abstract page](https://arxiv.org/abs/2611.16130) | Gives a Diophantine definition of $\mathbb Z$ in $\mathbb Q$ and derives undecidability of the existential theory. The introduction states that the proof does not rely on OpenAI's announced $2$-converse and $2$-adic Fontaine–Mazur results. Currently cited as a preprint |
| Zhi-Wei Sun, *38 Unknowns for Hilbert's Tenth Problem over the Rationals* | arXiv:2610.20691v4, 2026-11-27; [abstract page](https://arxiv.org/abs/2610.20691) | The number of unknowns in the title changes across versions, so every citation must include the version. Use it to track quantitative improvements, not to represent the latest state through an unversioned older title |
| Xiaoyu Huang, Blake Jackson, Kyu-Hwan Lee, Bjorn Poonen, Rachel Pries and Shaowu Zhang, *The Mathieu Group $M_{23}$ Is a Galois Group over $\mathbb Q$* | arXiv:2608.08538v2, 2026-10-07; [abstract page](https://arxiv.org/abs/2608.08538) | Explicit realization of $M_{23}$ and completion of the sporadic-simple-group checklist. It must not be cited as a solution of the general inverse Galois problem |
| Shuhong Gao, *Counterexamples to the Jacobian Conjecture in Dimensions Greater than Two* | arXiv:2608.00222v2, 2026-11-04; [abstract page](https://arxiv.org/abs/2608.00222); [full HTML](https://arxiv.org/html/2608.00222v2) | Gives a self-contained account of the three-dimensional counterexample background, generalizes it to every $n>2$, and supplies exact rational-arithmetic checking scripts. The paper discloses AI participation and should be assessed through its proofs, scripts and review materials themselves |
| Terence Tao, *A Digestion of the Jacobian Conjecture Counterexample* | 2026-07-21; [author's blog](https://terrytao.wordpress.com/2026/07/21/a-digestion-of-the-jacobian-conjecture-counterexample/) | Expert explanation of the mechanism of the early three-dimensional counterexample, aiding understanding of the tangent-sweep route. A blog is not a substitute for a journal publication, and the qualification that dimension two remains open must be retained |
| Hyman Bass, Edwin H. Connell and David Wright, *The Jacobian Conjecture: Reduction of Degree and Formal Expansion of the Inverse* | *Bulletin of the AMS* 7, 1982, 287–330; [DOI](https://doi.org/10.1090/S0273-0979-1982-15032-7) | Classic paper on pre-2026 Jacobian theory and reductions, used to understand the background before the counterexamples rather than to reject the new status |
| Arno van den Essen, *Polynomial Automorphisms and the Jacobian Conjecture* | Birkhäuser, 2000 | Standard monograph and historical background for the Jacobian conjecture. Its historical statement that the conjecture was unresolved must be updated through the 2026 status card |

## 10. Public Electronic Resources and Legal Access

| Resource | Contents | Links and usage notes |
|---|---|---|
| RAND, Tarski R-109 | public product page and PDF for the 1948 report and 1951 revision | [Product page](https://www.rand.org/pubs/reports/R109.html); [public PDF](https://www.rand.org/content/dam/rand/pubs/reports/2008/R109.pdf). This package supplies links only and does not mirror the file |
| Internet Archive, Rosen 1831 | public scan of the nineteenth-century English translation of al-Khwarizmi | [Public edition](https://archive.org/details/algebraofmohamme00khuwrich); a public-domain historical translation whose terminology must be compared with modern critical scholarship |
| J. S. Milne, course notes | *Fields and Galois Theory* and other notes published by the author | [Author's mathematics page](https://www.jmilne.org/math/CourseNotes/); record the exact version and date on download |
| arXiv, Bhargava–Burungale | preprint giving a Diophantine definition of $\mathbb Z$ in $\mathbb Q$ | [arXiv:2611.16130](https://arxiv.org/abs/2611.16130); cite v2 here and recheck later versions |
| OpenAI Math, official manuscript repository | mathematical manuscripts and supporting materials from October 2026 | [Relevant directory](https://github.com/openai/math/tree/main/preprints/Hilberts-tenth-problem-over-the-rational-numbers-October-6-2026); public repository status does not imply completed journal review |
| arXiv, Huang et al. | realization of $M_{23}$ over $\mathbb Q$ | [arXiv:2608.08538](https://arxiv.org/abs/2608.08538); distinguish the roles of explicit computation and exact proof |
| arXiv, Gao | higher-dimensional Jacobian counterexamples and exact-checking material | [arXiv:2608.00222v2](https://arxiv.org/abs/2608.00222v2); the HTML appendix lists scripts, environment and the scope of exact checking |
| Tao, author's blog | expert exposition of the Jacobian counterexample | [Article of 2026-07-21](https://terrytao.wordpress.com/2026/07/21/a-digestion-of-the-jacobian-conjecture-counterexample/); cite exposition and original preprints separately |
| Springer／Cambridge／AMS／DOI | lawful bibliographic entries for modern monographs and papers | DOI links in this file locate editions. Institutional subscriptions, public author manuscripts and public-domain editions carry different access rights; do not bypass paywalls |
| Public-domain collected works and digital libraries | historical texts by Lagrange, Ruffini, Abel, Galois, Sturm and others | Prefer Gallica, Internet Archive, university libraries or authoritative collected works. Record the actual scan and pagination, and avoid unattributed reposting sites |

## 11. Recommended Reading Routes

### Route A: Multi-Regional Histories of Equations and Algorithms

**“Rectangular Arrays” in the *Nine Chapters* → selections from al-Khwarizmi／Rosen → Høyrup and Rashed → bibliographies for Qin Jiushao, Li Ye and Zhu Shijie with Martzloff as guide → van der Waerden.** The aim is not to rank “who came first,” but to compare problem representations, admissible operations, proof and algorithmic traditions.

### Route B: Cubics, Quartics and Symbolic Algebra

**Selected chapters of Cardano → Bombelli → Viète → Descartes → Tignol's historical chapters.** At each step record the root formula, parameter notation, complex calculation and geometric translation separately rather than treating the final modern formula as the original text.

### Route C: Abel–Ruffini–Galois

**Lagrange selections → guided reading of Ruffini／Abel → Kiernan 1971 → Stewart or Cox → Neumann's critical Galois edition → Malle–Matzat.** Readers without group and field theory should first build the structure through Stewart and then return to the manuscripts.

### Route D: Real Roots, Inequalities and Real Algebraic Geometry

**Mishra's chapters on univariate polynomials and real roots → Sturm selections → Hardy–Littlewood–Pólya or Steele → Artin 1927 → Prestel–Delzell → Bochnak–Coste–Roy or Marshall.** Keep four notions distinct: number of distinct real roots, nonnegativity, sums of squares, and sums of squares of rational functions.

### Route E: Tarski, RCF and the Boundary of Undecidability

**Introduction to Tarski R-109 → Seidenberg 1954 → Cohen 1969 → van den Dries 1988 → Julia Robinson 1949 and DPRM → Bhargava–Burungale 2026.** This route builds awareness of universes: decision properties of $\mathbb R$, $\mathbb C$, $\mathbb Z$ and $\mathbb Q$ cannot substitute for one another.

### Route F: Computer Algebra and Quantifier Elimination

**Cox–Little–O'Shea → Mishra or von zur Gathen–Gerhard → English translation of Buchberger's original thesis → Collins 1975 → Weispfenning 1997 → Basu–Pollack–Roy → Sturm 2017.** For every algorithm, record input, output, coefficient field, quantifier scope, nondegeneracy conditions and worst-case cost.

## 12. Cautions for Citation and Collection

- When citing Abel, distinguish the **1824 pamphlet from the fuller 1826 paper**; when citing Galois, distinguish the **manuscripts, the 1846 publication and Neumann's 2011 critical English edition**.
- When citing Tarski, distinguish the **early announcements of 1930–1931, RAND 1948, the 1951 revision and the 1998 reprint**; do not write only “Tarski 1951” while omitting the textual scope.
- Stewart's fifth edition has **2022／2023** bibliographic-date variation, so a formal reference should follow the actual title page and DOI metadata. For Tignol, distinguish the **2001 first edition from the 2016 second edition**.
- Claims about Cohen's practicality must be assessed through the original paper and Collins' retrospective. CAD efficiency likewise cannot be inferred merely from the existence of an algorithm.
- When citing CAD, Gröbner bases and Wu's method, specify respectively **real formulas／polynomial ideals／triangularization and nondegeneracy conditions**; the algorithm names are not interchangeable.
- For 2026 preprints, preserve **title, authors, identifier, version, submission date, verification method, AI disclosure and journal status**. The title of arXiv:2610.20691 changes across versions, so a title without a version is especially inadequate.
- For open problems, preserve a **status-as-of date plus original paper or reliable survey**. A completed special case does not solve the general problem, and a preprint is not automatically a journal article.
- Electronic books should be collected locally by the user. The repository preserves bibliographies and lawful links, not unsourced scans.

---

*Bibliographic snapshot: 2026-12-03. Later editions, journal decisions and preprint revisions should be added as dated updates rather than silently overwriting this snapshot.*
