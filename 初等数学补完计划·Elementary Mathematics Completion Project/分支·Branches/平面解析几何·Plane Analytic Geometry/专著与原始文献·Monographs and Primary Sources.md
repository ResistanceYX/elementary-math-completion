# 专著与原始文献·Monographs and Primary Sources

## 中文版

> 分支：C4 平面解析几何／Plane Analytic Geometry  
> 用途：封闭分支前辈工作补档，不是重新开放施工  
> 状态快照：2026-12-03  
> 范围：原典、概念史、教材、实代数算法、数值稳健性与离散几何开放问题

### 0. 使用与证据规则

本册把“教材正典”“历史原典”“算法基础”“数值实现依据”和“前沿状态证据”分开。L2 只表示本项目不重复编写平面解析几何教材正典；它不等于整个坐标几何已经逻辑闭合，也不表示下列开放问题已经解决。

| 编号 | 类型 | 在本分支中的作用 |
|---|---|---|
| P1—P12 | 原始文献与早期经典 | 追溯坐标化、二次曲线代数化、齐次坐标和变换群思想 |
| H1—H6 | 史学与概念史 | 校正年代、优先权叙事及不同数学传统之间的接口 |
| T1—T7 | 教材与综合专著 | 支撑基础正典、射影接口和代数曲线进阶阅读 |
| F1—F10 | 形式理论、代数与机器证明 | 界定实闭域片段、量词消去、CAD、复杂性和几何证明 |
| N1—N5 | 数值与计算几何 | 处理误差、拟合、谓词稳健性和实际实现 |
| O1—O9 | 离散几何与开放问题 | 登记正式论文、预印本主张及其证据层级 |

使用规则：

1. **年份分层。** 原作年、手稿年、首次刊印年、翻译版、修订版、在线年与预印本版本分别记录，不把后期英文版年份倒填为原作年。
2. **入口合法。** 优先使用 DOI、出版社、作者公开稿、机构库、arXiv、RAND、Euler Archive 和公共领域扫描；不收录来源不明的现代专著 PDF。
3. **链接不是论据。** DOI 只证明书目定位；定理、界、页码和版本仍以正文或正式元数据为准。自动访问失败不等于文献不存在。
4. **原典不代替现代定理。** Apollonius、Omar Khayyam、Oresme 等文本用于理解前史，不把现代笛卡尔坐标系、实闭域算法或射影分类倒置给古人。
5. **前沿分层。** 同行评议论文、作者预印本、机器辅助或形式化材料、后续消化文本分别标注；截至快照日，不把预印本主张写成期刊评议已经完成。
6. **与《测绘》联动。** 《测绘》阅读路线中的 P、H、T、F、N、O 编号均在本册落地；新增条目不得悄悄改变既有编号。

### 1. 原始文献与早期经典（P1—P12）

#### P1. Apollonius of Perga，*Conics*；Pappus，*Collection* 第七卷

- **文献与版本：** Apollonius 的论著约于公元前 200 年成书；Thomas L. Heath，*Apollonius of Perga: Treatise on Conic Sections*，Cambridge University Press，1896，为带英文导论和注释的近代通行本。Pappus 活动于 3—4 世纪；Alexander Jones 校勘、英译并注释的 *Pappus of Alexandria: Book 7 of the Collection*，Springer，1986，为第七卷的现代研究入口。
- **本分支用途：** Apollonius 提供圆锥曲线综合理论、直径、共轭、渐近线与轨迹语言的前史；Pappus 保存轨迹、作图及分析—综合问题，构成近代代数化的重要问题库。
- **边界：** 不能把圆锥截线的综合性质或 Pappus 的轨迹问题直接称为现代坐标方程；近代术语是校勘者与译者提供的解释入口，不是古人原式。
- **入口：** Heath 1896 年版本通过 Cambridge、Internet Archive 或大学图书馆按题名检索，本档案不绑定未经复核的扫描副本；Pappus 第七卷见 [Jones 1986，Springer DOI](https://doi.org/10.1007/978-1-4612-4908-5)。

#### P2. Omar Khayyam，三次方程与圆锥曲线交点论著

- **文献与版本：** 代数学论著通常系于约 1070 年；Franz Woepcke，*L’algèbre d’Omar Alkhayyâmî*，1851，为早期法文整理；Daoud S. Kasir，*The Algebra of Omar Khayyam*，1931，为英文研究入口。
- **本分支用途：** 展示以圆锥曲线交点表示三次方程根的代数—几何接口。
- **边界：** 这里的“解”具有几何构造和存在性语境，不等同于现代实数域上的算法求解，也不等同笛卡尔坐标解析几何。
- **入口：** 以 Woepcke 1851、Kasir 1931 的题名在图书馆目录和公共领域馆藏中检索，并配合 H5 阅读。

#### P3. Nicole Oresme，量的图形表示相关论著

- **文献与版本：** 14 世纪中叶手稿与论著传统；Marshall Clagett，*Nicole Oresme and the Medieval Geometry of Qualities and Motions*，University of Wisconsin Press，1968，提供校勘、英译和研究。
- **本分支用途：** 研究以线、面图形表示强度和运动变化的坐标化前史。
- **边界：** 图形表示并不自动等于两条固定坐标轴、函数图像和方程求解组成的现代体系；不宜据此单独宣称“发明解析几何”。
- **入口：** 以 Clagett 1968 的出版社或大学图书馆记录为准；同时作为 H4 使用。

#### P4. Pierre de Fermat，*Ad locos planos et solidos isagoge*

- **文献与版本：** 史学资料中有约 1629 年成文、1636—1637 年流传等不同层级；首次正式刊印见 *Varia opera mathematica*，Toulouse，1679。Mahoney 的研究见 H2。
- **本分支用途：** 用不定方程研究平面与立体轨迹，建立代数表达式与几何轨迹之间的直接通道。
- **边界：** 不与 *Methodus ad disquirendam maximam et minimam et de tangentibus linearum curvarum* 混为同题；成文、通信流传和刊印必须分开写。
- **入口：** 以 1679 年 *Varia opera mathematica* 的馆藏目录、校勘本和 H2 为导航；具体扫描版本须核对题名页与所收篇目。

#### P5. René Descartes，*La Géométrie*

- **文献与版本：** 1637 年作为 *Discours de la méthode* 的附录出版；David Eugene Smith 与 Marcia L. Latham，*The Geometry of René Descartes*，Open Court，1925，为法英对照通行英译本。
- **本分支用途：** 线段运算、未知量、曲线方程、代数次数与几何作图的关系，是 C4 的直接原典。
- **边界：** Descartes 的图示和问题驱动方法不完全等同后世固定直角坐标轴教材；阅读时区分原文、译者术语和现代重述。
- **公共领域入口：** [Project Gutenberg：Smith–Latham 1925 版](https://www.gutenberg.org/ebooks/26400)。

#### P6. John Wallis，*De sectionibus conicis, nova methodo expositis, tractatus*

- **文献与版本：** 1655 年首次刊印；后收入 *Operum mathematicorum* 与 *Opera mathematica*，各合集卷次和分页不可混写。
- **本分支用途：** 将圆锥曲线作为二次代数曲线处理，是圆锥截线定义向二次方程定义转化的重要文本。
- **边界：** 不能只用“现代二次曲线分类已经完成”概括；须放回当时不可分量、代数与综合几何交织的语境。
- **公共领域入口：** [Zenodo 馆藏记录（链接至 Archive 扫描）](https://doi.org/10.5281/zenodo.7853313)。

#### P7. Jan de Witt，*Elementa curvarum linearum*

- **文献与版本：** 1659—1661 年 Frans van Schooten 扩展拉丁文版 *Geometria* 语境中的两部论著；Albert W. Grootendorst，*Jan de Witt’s Elementa curvarum linearum, Liber Primus*，Springer，2000，为第一部的现代校勘英译入口。
- **本分支用途：** 系统联结轨迹、方程、圆锥曲线及其分类，展示解析几何教科书化的早期形态。
- **边界：** “linear curves”是历史术语，不能只按现代“直线”理解；1659—1661 的合集年与后世校勘本年必须分开。
- **版本入口：** [Springer：Grootendorst 2000，DOI](https://doi.org/10.1007/978-1-4612-1238-6)。

#### P8. Leonhard Euler，*Introductio in analysin infinitorum*，第二卷

- **文献与版本：** Lausanne，1748；Euler Archive 编号 E102（第二卷）。
- **本分支用途：** 坐标、曲线方程、二次曲线及一般曲线分类的系统化，是从早期原典进入现代教材语言的关键桥梁。
- **边界：** 第二卷不能被压缩成现代二次曲线的几个判别式；其一般曲线理论、无穷远与分支讨论远超中学正典。
- **机构入口：** [Euler Archive at University of the Pacific：E102](https://scholarlycommons.pacific.edu/euler-works/102/)。

#### P9. August Ferdinand Möbius，*Der barycentrische Calcul*

- **文献与版本：** Leipzig，1827。
- **本分支用途：** 重心坐标、质量点与有向量的代数化，连接仿射几何、齐次表示和射影几何。
- **边界：** 重心坐标不是普通欧氏坐标的简单改名；须明确参考点、归一化与无穷远对象。
- **入口：** 以 1827 年题名在大学图书馆、Google Books 或公共领域数字馆藏中核对题名页；不在此绑定未复核的转载文件。

#### P10. Julius Plücker，*System der analytischen Geometrie*

- **文献与版本：** Berlin，Duncker und Humblot，1835。
- **本分支用途：** 点坐标与线坐标、对偶、曲线束及三次曲线理论，构成从二次曲线教材到代数曲线与射影方法的桥梁。
- **边界：** 不能把 Plücker 的全部工作归入二次曲线正典，也不能忽略其高次曲线内容。
- **公共领域入口：** [Internet Archive 书目与扫描入口](https://archive.org/details/systemderanalyt00plgoog)。

#### P11. George Salmon，圆锥曲线与平面曲线专著

- **文献与版本：** *A Treatise on Conic Sections* 首版 1848，后有多次修订；*A Treatise on the Higher Plane Curves* 首版 1852。引用时须注明具体版次。
- **本分支用途：** 19 世纪不变量、圆锥曲线、极线极点和高次平面曲线的综合文献。
- **边界：** 首版、修订版、德文改编版不能混为同一文本；现代读者还须区分经典不变量术语与现代矩阵语言。
- **入口：** 通过 Dublin／London 各版馆藏目录检索；本档案只以首版年作历史定位，不声称已逐页核对所有版次。

#### P12. Felix Klein，埃尔朗根纲领及英文译本

- **文献与版本：** 德文纲领 1872；M. W. Haskell 英译，*A Comparative Review of Recent Researches in Geometry*，*Bulletin of the New York Mathematical Society* 2（1893），215—249。
- **本分支用途：** 以变换群及其不变量组织欧氏、相似、仿射和射影几何，为 C4 的“变换—不变量”主线提供总纲。
- **边界：** 1872 德文、1893 英译和现代转载不是同一出版事件。
- **正式入口：** [AMS，DOI](https://doi.org/10.1090/S0002-9904-1893-00147-X)。

### 2. 史学与概念史（H1—H6）

#### H1. Carl B. Boyer，*History of Analytic Geometry*

- **版本：** Scripta Mathematica，1956；Dover 重印本 2004。
- **用途：** 从早期轨迹与坐标思想到近代的通史索引，适合建立原典检索线索。
- **边界：** 通史中的“发明”“首次”仍须回到 P 类原典和后续专门史研究核对。
- **入口：** 以 Dover Publications 与图书馆目录按 ISBN／题名检索；重印年不代替原作年。

#### H2. Michael Sean Mahoney，*The Mathematical Career of Pierre de Fermat, 1601–1665*

- **版本：** Princeton University Press，1973；第二版 1994。
- **用途：** 核查 Fermat 的成文、流传、出版层级及解析几何、极值、切线工作的关系。
- **边界：** 不能用一篇现代短文替代此书所呈现的文本史复杂性。
- **入口：** [Princeton University Press 书目入口](https://press.princeton.edu/books/paperback/the-mathematical-career-of-pierre-de-fermat-1601-1665)。

#### H3. Henk J. M. Bos，*Redefining Geometrical Exactness*

- **版本：** Springer，2001；副题 *Descartes’ Transformation of the Early Modern Concept of Construction*。
- **用途：** 理解 Descartes 如何重划几何作图、曲线和合法性的边界。
- **边界：** 把解析几何史只写成“坐标轴的发明”会漏掉作图严格性与曲线分类这一核心。
- **入口：** [Springer，DOI](https://doi.org/10.1007/978-1-4613-0087-8)。

#### H4. Marshall Clagett，*Nicole Oresme and the Medieval Geometry of Qualities and Motions*

- **版本：** University of Wisconsin Press，1968。
- **用途：** 既是 P3 的校勘翻译来源，也是中世纪量的图形表示研究专著。
- **边界：** 不把现代函数概念无条件投射到 Oresme 的文本。
- **入口：** 以 University of Wisconsin Press 和大学图书馆目录为准。

#### H5. Roshdi Rashed，阿拉伯数学与 Omar Khayyam 研究

- **版本：** *The Development of Arabic Mathematics: Between Arithmetic and Algebra*，Kluwer，1994，英文版；阿拉伯数学史研究与原文研究须分别注明。
- **用途：** 校正 Omar Khayyam 在算术、代数、方程和几何构造之间的位置，避免把其工作写成欧洲解析几何的简单预告。
- **边界：** 译本、论文合集和阿拉伯原典之间不能互相替代。
- **入口：** [Springer，DOI](https://doi.org/10.1007/978-94-017-3274-1)。

#### H6. Jean-Claude Martzloff，*A History of Chinese Mathematics*

- **版本：** 法文原版 1987；英文修订版 Springer，1997，Stephen S. Wilson 译。
- **用途：** 提供方程、测量、方格、地图与计算传统的背景，使“中国是否有解析几何”成为可分解的历史问题。
- **边界：** 方格或数值表具有坐标样特征，不足以证明已形成现代坐标解析几何；反之，也不能因缺少同一形式就抹去其独立代数传统。
- **入口：** [Springer，DOI](https://doi.org/10.1007/978-3-540-33783-6)。

### 3. 教材与综合专著（T1—T7）

#### T1. Gordon Fuller 与 Dalton Tarwater，*Analytic Geometry*

- **版本：** Addison-Wesley；第七版 1992。
- **用途：** 直线、圆、二次曲线、极坐标、参数方程和空间解析几何的传统教材参照。
- **边界：** 本书支持“教材正典完备”的判断，不支持“整个坐标几何已闭合”的扩张结论。
- **入口：** 以 Addison-Wesley／Pearson 和图书馆目录核对版次；不附现代教材的非授权扫描。

#### T2. Shang-Ching Chou、Xiao-Shan Gao 与 Jing-Zhong Zhang，*Machine Proofs in Geometry*

- **版本：** World Scientific，1994。
- **用途：** 面积法、消点与可读机器证明，把初等几何证明与坐标计算区别开。
- **边界：** 可读证明、代数恒等式证明与 RCF 判定输出不是同一种证书。
- **入口：** [World Scientific，DOI](https://doi.org/10.1142/2196)；亦见 F8。

#### T3. John Stillwell，*The Four Pillars of Geometry*

- **版本：** Springer，2005。
- **用途：** 欧氏、向量、射影与变换观点的简明综合，适合作为 C4 向多种几何观接轨的入口。
- **边界：** 不以一本综合教材替代 P 类原典或 F 类算法文献。
- **入口：** [Springer，DOI](https://doi.org/10.1007/0-387-29052-4)。

#### T4. Robin Hartshorne，*Geometry: Euclid and Beyond*

- **版本：** Springer，2000。
- **用途：** 公理化、构造、坐标化及几何基础，使“图形—方程”关系不失去逻辑地基。
- **边界：** 本书不是数值计算或实闭域算法教材。
- **入口：** [Springer，DOI](https://doi.org/10.1007/978-0-387-22676-7)。

#### T5. David A. Cox、John Little 与 Donal O’Shea，*Ideals, Varieties, and Algorithms*

- **版本：** 第四版，Springer，2015。
- **用途：** 多项式理想、Gröbner 基、消元与簇，为精确代数计算提供标准入口。
- **边界：** 复代数几何中的消元与实根、实不等式、量词消去不能直接互换；实代数部分须接 F4—F6。
- **入口：** [Springer，DOI](https://doi.org/10.1007/978-3-319-16721-3)。

#### T6. Frances Kirwan，*Complex Algebraic Curves*

- **版本：** Cambridge University Press，1992，London Mathematical Society Student Texts 23。
- **用途：** 从平面曲线进入复射影曲线、奇点、相交与黎曼面观点。
- **边界：** 复射影分类不能直接替代实仿射或欧氏分类；本书属于进阶接口。
- **入口：** [Cambridge，DOI](https://doi.org/10.1017/CBO9780511623929)。

#### T7. Robert Bix，*Conics and Cubics*

- **版本：** 第二版，Springer，2006；副题 *A Concrete Introduction to Algebraic Curves*。
- **用途：** 从圆锥曲线与三次曲线具体计算进入交点、射影平面和 Bézout 定理。
- **边界：** 使用 Bézout 定理时必须保留代数闭域、射影平面、重数和无公共分量等条件。
- **入口：** [Springer，DOI](https://doi.org/10.1007/0-387-39273-4)。

### 4. 形式理论、代数与机器证明（F1—F10）

#### F1. Alfred Tarski，*A Decision Method for Elementary Algebra and Geometry*

- **版本：** RAND Corporation，R-109，修订版 1951；其理论形成与正式出版具有更长历史，引用时不要只写一个无说明年份。
- **用途：** 初等代数与几何的判定、量词消去，是 C4 一阶半代数片段的基础文献。
- **边界：** “初等几何”在此有特定形式语言含义，不涵盖任意曲线、任意点集或所有二阶几何命题。
- **公开入口：** [RAND：R-109](https://www.rand.org/pubs/reports/R109.html)。

#### F2. Abraham Seidenberg，*A New Decision Method for Elementary Algebra*

- **版本：** *Annals of Mathematics* 60（1954），365—374。
- **用途：** 与 Tarski 并列的早期判定方法，帮助理解实代数判定史。
- **边界：** 不据“初等代数”标题推出所有代数与几何问题均可判定。
- **入口：** [JSTOR／DOI](https://doi.org/10.2307/1969640)。

#### F3. J. H. Davenport 与 J. Heintz，*Real Quantifier Elimination Is Doubly Exponential*

- **版本：** *Journal of Symbolic Computation* 5（1988），29—35。
- **用途：** 说明实量词消去在其构造和量词结构下的双指数资源现象。
- **边界：** 不写成“每个 RCF 输入都必须双指数”，更不推出每道二次曲线题都需要双指数时间。
- **入口：** [DOI（圆括号已编码）](https://doi.org/10.1016/S0747-7171%2888%2980004-X)。

#### F4. George E. Collins，柱形代数分解与实闭域量词消去

- **版本：** *Quantifier Elimination for Real Closed Fields by Cylindrical Algebraic Decomposition*，1975，LNCS 33，134—183；1998 年收入 Caviness–Johnson 文集。
- **用途：** CAD 的基础文献，连接实根表示、符号不变分解与量词消去。
- **边界：** 算法可判定性不等于其在实际输入上计算可行。
- **入口：** [原始论文 DOI](https://doi.org/10.1007/3-540-07407-4_17)；[1998 重印 DOI](https://doi.org/10.1007/978-3-7091-9459-1_4)。

#### F5. Saugata Basu、Richard Pollack 与 Marie-Françoise Roy，*Algorithms in Real Algebraic Geometry*

- **版本：** 第二版，Springer，2006。
- **用途：** 实根、符号判定、实代数数、量词消去、半代数集与算法复杂性的标准专著。
- **边界：** 不把复根算法的结果无条件搬到实数情形。
- **入口：** [Springer，DOI](https://doi.org/10.1007/3-540-33099-2)。

#### F6. Jacek Bochnak、Michel Coste 与 Marie-Françoise Roy，*Real Algebraic Geometry*

- **版本：** Springer，1998。
- **用途：** 实闭域、半代数集、实代数簇及其结构理论，为 RCF 语言提供数学地基。
- **边界：** 理论专著中的结构定理不自动给出高效实现。
- **入口：** [Springer，DOI](https://doi.org/10.1007/978-3-662-03718-8)。

#### F7. 吴文俊，几何定理机器证明与特征列方法

- **版本：** 《初等几何判定问题与机械化证明》，《中国科学》1978 年第 2 期，159—172；英文 *On the Decision Problem and the Mechanization of Theorem-Proving in Elementary Geometry*，*Scientia Sinica* 21（1978），并重印于 *Automated Theorem Proving: After 25 Years*，*Contemporary Mathematics* 29，1984，213—234；*Some Recent Advances in Mechanical Theorem-Proving of Geometries*，同文集，1984，235—242；*Basic Principles of Mechanical Theorem Proving in Elementary Geometries*，*Journal of Systems Science and Mathematical Sciences* 4(3)，1984，207—235，并重刊于 *Journal of Automated Reasoning* 2(3)，1986，221—252；英文专著 *Mechanical Theorem Proving in Geometries*，Springer，1994。
- **用途：** 吴氏方法、特征列、代数化与几何定理机器证明，是中国数学机械化工作的核心主线。
- **边界：** 中文原文、英文论文、1984 年文集文本、1984／1986 年 *Basic Principles* 版本和 1994 年专著分别引用；不能把不同文本页码合并，也不能把 1986 年重刊 DOI 挂到 *Some Recent Advances* 上。
- **入口：** [1978 中文入口](https://www.sciengine.com/doi/10.1360/ya1978-21-2-159)；[1984 年 *On the Decision Problem* 文集版 DOI](https://doi.org/10.1090/conm/029/12)；[1984 年 *Some Recent Advances* DOI](https://doi.org/10.1090/conm/029/13)；[1986 年 *Basic Principles* 重刊 DOI](https://doi.org/10.1007/BF02328447)；[1994 专著 DOI](https://doi.org/10.1007/978-3-7091-6639-0)。

#### F8. Shang-Ching Chou，几何机器证明专著

- **版本：** *Mechanical Geometry Theorem Proving*，D. Reidel，© 1988；Crossref 注册记录列发行年 1987；Chou–Gao–Zhang 1994 见 T2。
- **用途：** 几何代数化、自动推理与证明构造的系统呈现。
- **边界：** 机器得到证明与证明可读、可独立检查是不同要求。
- **入口：** [Crossref DOI 注册元数据](https://api.crossref.org/works/10.1007%2F978-94-009-4037-6)；注册 DOI 为 `10.1007/978-94-009-4037-6`。其当前出版社目标为旧失效路径，故以注册记录和纸本 ISBN 核定，不把 DOI 解析失效误写成专著不存在。

#### F9. B. F. Caviness、J. R. Johnson 与 C. W. Brown，量词消去／CAD 文集与复杂性综述

- **版本：** Caviness–Johnson（编），*Quantifier Elimination and Cylindrical Algebraic Decomposition*，Springer，1998；Brown–Davenport，*The Complexity of Quantifier Elimination and Cylindrical Algebraic Decomposition*，ISSAC 2007，54—60。
- **用途：** 汇总 CAD 的投影、提升、实现、历史与复杂性，是把基础算法接到现实软件前的重要文献。
- **边界：** 文集中不同算法的适用条件和正确性证明不能互相借用。
- **入口：** [1998 文集 DOI](https://doi.org/10.1007/978-3-7091-9459-1)；[2007 综述 DOI](https://doi.org/10.1145/1277548.1277557)。

#### F10. Jürgen Richter-Gebert，*Perspectives on Projective Geometry*

- **版本：** Springer，2011。
- **用途：** 射影几何、动态几何、坐标计算与几何实现的综合视角。
- **边界：** 射影坐标与动态几何软件中的数值显示不能混为精确证明。
- **入口：** [Springer，DOI](https://doi.org/10.1007/978-3-642-17286-1)。

### 5. 数值与计算几何（N1—N5）

#### N1. Jonathan Richard Shewchuk，*Adaptive Precision Floating-Point Arithmetic and Fast Robust Geometric Predicates*

- **版本：** *Discrete & Computational Geometry* 18（1997），305—363。
- **用途：** 方向与内切圆谓词、浮点展开和自适应精度，是稳健几何实现的直接依据。
- **边界：** 谓词稳健不等于整条几何流水线或全部曲线求交都已稳健。
- **入口：** [DOI](https://doi.org/10.1007/PL00009321)；[作者公开页面](https://www.cs.cmu.edu/~quake/robust.html)。

#### N2. Nicholas J. Higham，*Accuracy and Stability of Numerical Algorithms*

- **版本：** 第二版，SIAM，2002。
- **用途：** 浮点误差、条件数、向后稳定性和算法评估，为近切交点、几乎平行直线及矩阵计算提供误差语言。
- **边界：** 不能把双精度输出位数当成正确性证明。
- **入口：** [SIAM，DOI](https://doi.org/10.1137/1.9780898718027)。

#### N3. Franco P. Preparata 与 Michael Ian Shamos，*Computational Geometry: An Introduction*

- **版本：** Springer，1985。
- **用途：** 计算几何基本问题、几何搜索、相交与组合结构的经典入口。
- **边界：** 经典教材的算法模型与后续稳健实现要求须分开。
- **入口：** [Springer，DOI](https://doi.org/10.1007/978-1-4612-1098-6)。

#### N4. Mark de Berg、Marc van Kreveld、Mark Overmars 与 Otfried Schwarzkopf，*Computational Geometry*

- **版本：** 第三版，Springer，2008；副题 *Algorithms and Applications*。
- **用途：** 几何算法、排列、求交、Voronoi 图与 Delaunay 三角剖分等现代教材入口。
- **边界：** 算法渐近复杂度不直接回答退化输入、舍入误差和证书检查问题。
- **入口：** [Springer，DOI](https://doi.org/10.1007/978-3-540-77974-2)。

#### N5. Radim Halíř 与 Jan Flusser，*Numerically Stable Direct Least Squares Fitting of Ellipses*

- **版本：** *Proceedings of the 6th International Conference in Central Europe on Computer Graphics and Visualization*（WSCG ’98），第一卷，1998，125—132。
- **用途：** 椭圆拟合的数值稳定性，提醒读者区分代数距离最小二乘与正交几何距离拟合。
- **边界：** 拟合优度、参数约束、欧氏不变性和测量噪声模型不能混为一谈。
- **入口：** [ResearchGate 书目与公开稿记录](https://www.researchgate.net/publication/2835907_Numerically_Stable_Direct_Least_Squares_Fitting_of_Ellipses)；若自动访问受限，以作者与会议书目检索，不据访问失败否定文献。

### 6. 离散几何与开放问题（O1—O9）

#### O1. Paul Erdős，*On Sets of Distances of n Points*；Spencer–Szemerédi–Trotter 与 Székely 的经典界

- **版本：** Erdős 原文见 *The American Mathematical Monthly* 53（1946），248—250。Joel Spencer、Endre Szemerédi 与 William T. Trotter，*Unit Distances in the Euclidean Plane*，收入 Béla Bollobás 编 *Graph Theory and Combinatorics*，Academic Press，1984，293—303；László A. Székely，*Crossing Numbers and Hard Erdős Problems in Discrete Geometry*，*Combinatorics, Probability and Computing* 6（1997），第 3 期，353—358。
- **用途：** Erdős 原文是不同距离与单位距离问题的经典起点；Spencer–Szemerédi–Trotter 给出平面单位距离对数 \(O(n^{4/3})\) 的经典上界，Székely 以交叉数方法给出简短证明并连接点线关联等问题。
- **边界：** 原问题提出、经典上界、后来的下界、猜想被反驳及真实增长阶必须分别记录；不同距离与单位距离也不能混写。
- **入口：** [Erdős 1946，DOI](https://doi.org/10.1080/00029890.1946.11991674)；[Spencer–Szemerédi–Trotter 1984，Trotter 机构公开稿](https://trotter.math.gatech.edu/papers/44.pdf)；[Székely 1997，DOI](https://doi.org/10.1017/S0963548397002976)。

#### O2. Larry Guth 与 Nets Hawk Katz，*On the Erdős Distinct Distances Problem in the Plane*

- **版本：** *Annals of Mathematics* 181（2015），155—190；arXiv 预印本最初公开于 2010。
- **用途：** 给出不同距离数 \(d(n)=\Omega(n/\log n)\) 的正式下界。
- **边界：** 经典网格仍给出 \(O(n/\sqrt{\log n})\) 上界，二者存在对数因子间隙；不与单位距离问题混写。
- **入口：** [Annals，DOI](https://doi.org/10.4007/annals.2015.181.1.2)；[arXiv:1011.4105](https://arxiv.org/abs/1011.4105)。

#### O3. OpenAI 原始构造与 Will Sawin，*An Explicit Lower Bound for the Unit Distance Problem*

- **版本：** OpenAI，*Planar Point Sets with Many Unit Distances*，2026-05-20，机构公开稿；Will Sawin，arXiv:2605.20579，版本 1 公开于 2026-05-20，截至本快照按预印本登记。
- **用途：** OpenAI 的构造证明存在固定 \(\delta>0\)，使无穷多个 \(n\) 上的最大单位距离对数至少为 \(n^{1+\delta}\)，从而反驳 Erdős 的近线性猜想；Sawin 进一步构造任意大 \(n\) 上具有超过 \(n^{1.014}\) 个单位距离点对的点集，给出显式指数。
- **边界：** 机构公开稿、arXiv 预印本与期刊同行评议版本须分层；反驳猜想不等于确定真实增长阶，本档案也不把某一显式常数写成永久最佳界。
- **入口：** [OpenAI 原始公开稿](https://cdn.openai.com/pdf/74c24085-19b0-4534-9c90-465b8e29ad73/unit-distance-proof.pdf)；[Sawin，arXiv:2605.20579](https://arxiv.org/abs/2605.20579)。

#### O4. Noga Alon 等九位作者，*Remarks on the Disproof of the Unit Distance Conjecture*

- **版本：** arXiv:2605.20695，2026-05-20 提交；作者为 Noga Alon、Thomas F. Bloom、W. T. Gowers、Daniel Litt、Will Sawin、Arul Shankar、Jacob Tsimerman、Victor Wang、Melanie Matchett Wood。
- **用途：** 给出 OpenAI 生成反例的简短、经消化且由人工核验的版本，并附九位作者对该构造及其背景的一系列反思。
- **边界：** 摘要中的“human-verified”描述该文本的整理与核验状态，不等同于期刊同行评议已经完成；该文是“关于反驳的评述”，不能误写成对原猜想的肯定证明。
- **入口：** [arXiv:2605.20695](https://arxiv.org/abs/2605.20695)。

#### O5. Aubrey D. N. J. de Grey，*The Chromatic Number of the Plane Is at Least 5*

- **版本：** *Geombinatorics* 28（2018），18—31；arXiv:1804.02385。
- **用途：** Hadwiger–Nelson 平面色数的正式长期下界基线。
- **边界：** 2018 年正式下界与 2026 年预印本主张须分层，不应覆盖旧记录而应保留状态史。
- **入口：** [arXiv:1804.02385](https://arxiv.org/abs/1804.02385)。

#### O6. OpenAI，*The Euclidean Plane Is Not Five-Colorable*

- **版本：** 文稿落款 2026-09-23，公开材料日期 2026-10-06；截至本快照按机构预印本及配套形式化材料登记。
- **用途：** 报告不附加颜色类可测性等正则条件的平面不可五色证明，并给出可核材料；后续文献已据此使用 \(6\le\chi(\mathbb R^2)\le7\)。
- **边界：** 本档案不写成期刊评议已经完成，也不声称平面色数精确值已经确定。
- **公开入口：** [OpenAI GitHub 预印本 PDF](https://github.com/openai/math/blob/main/preprints/The-Euclidean-plane-is-not-five-colorable-September-23-2026/paper.pdf)。

#### O7. Jonathan Davidson，*Coloring Monomial Cayley Graphs: The One-Parameter Case*

- **版本：** arXiv:2610.09474，版本 1 公开于 2026-10-07；含附属数据与验证脚本。
- **用途：** 检查后续研究如何引用 O6，以及是否明确采用 \(6\le\chi(\mathbb R^2)\le7\) 的状态。
- **边界：** 后续引用是交叉证据，不替代 O6 的证明本身，也不等于期刊评议状态证明。
- **入口：** [arXiv:2610.09474](https://arxiv.org/abs/2610.09474)。

#### O8. Marcus Schaefer，*Complexity of Some Geometric and Topological Problems*

- **版本：** *Graph Drawing 2009*，LNCS 5849，Springer，2010，334—344；作者公开稿与会议版应分别标注。
- **用途：** 几何与拓扑问题的 \(\exists\mathbb R\)-完全性，连接图绘制、线段排列和实现问题。
- **边界：** \(\mathrm{NP}\subseteq\exists\mathbb R\subseteq\mathrm{PSPACE}\) 不是相等关系已经解决的声明。
- **入口：** [DOI](https://doi.org/10.1007/978-3-642-11805-0_32)；[作者公开稿](https://ovid.cs.depaul.edu/documents/convex.pdf)。

#### O9. Ben-Or–Kozen–Reif、Canny 与 Schaefer–Cardinal–Miltzow：复杂性原典及综述

- **版本：** Michael Ben-Or、Dexter Kozen 与 John Reif，*The Complexity of Elementary Algebra and Geometry*，*Journal of Computer and System Sciences* 32（1986），第 2 期，251—264；John F. Canny，*Some Algebraic and Geometric Computations in PSPACE*，STOC 1988，ACM，460—467；Marcus Schaefer、Jean Cardinal 与 Tillmann Miltzow，*The Existential Theory of the Reals as a Complexity Class: A Compendium*，arXiv:2407.18006，2024；正式章节版见 *Courses in Discrete and Computational Geometry*，Bolyai Society Mathematical Studies 31，Springer，2026，167—313；另含 Marcus Schaefer 与 Daniel Štefankovič，*Fixed Points, Nash Equilibria, and the Existential Theory of the Reals*，*Theory of Computing Systems* 60(2)，2017，172—193，在线首发于 2015-11-04。
- **用途：** Ben-Or–Kozen–Reif 推进初等代数与几何的复杂性研究；Canny 给出实数存在理论的 PSPACE 上界；综述汇总实数存在理论作为复杂性类的定义、归约与问题谱系。另参 Schaefer–Štefankovič 2017 年关于不动点、Nash 均衡与 \(\exists\mathbb R\) 的论文。
- **用途边界：** 具体问题的 \(\exists\mathbb R\)-完全性必须逐项有归约证据，不能因“看起来是几何问题”就归类；一般 PSPACE 上界也不等于任意量词公式都具有相同实际难度。
- **入口：** [Ben-Or–Kozen–Reif 1986，DOI](https://doi.org/10.1016/0022-0000%2886%2990029-2)；[Canny 1988，DOI](https://doi.org/10.1145/62212.62257) 及 [Berkeley 公开技术报告](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1988/CSD-88-439.pdf)；[2026 正式综述章节 DOI](https://doi.org/10.1007/978-3-032-10503-5_5)；[arXiv:2407.18006](https://arxiv.org/abs/2407.18006)；[Schaefer–Štefankovič 2017，DOI](https://doi.org/10.1007/s00224-015-9662-0)。

### 7. 与《测绘》配套的阅读路线

1. **基础正典：** T1 → T3 → T4；需要传统题库和公式体系时查 T1，需要多种几何观时查 T3，需要公理与构造地基时查 T4。
2. **原典与历史：** P1—P4 作为前史；P5—P8 进入坐标与二次曲线正典化；P9—P12 进入重心、齐次、对偶和变换群；H1—H6 负责校正叙事。
3. **射影与代数曲线：** P9—P12 → T5—T7 → F10；先分清实／复、仿射／射影，再使用交点计数。
4. **形式与算法：** F1—F3 → F4—F6 → F7—F9；T5 提供多项式理想工具，F10 提供射影实现视角。
5. **数值稳健：** N2 的误差语言 → N1 的精确谓词 → N3—N4 的几何算法 → N5 的拟合案例。
6. **开放问题：** O1—O4 为不同距离／单位距离主线；O5—O7 为平面色数主线；O8—O9 为复杂性主线。

### 8. 引用与状态注意事项

- 引用二次曲线分类时，优先写清 \(Q_2\)、完整矩阵 \(Q\)、秩、符号差和实点条件，不把 \(B^2-4AC\) 当作完整分类器。
- 引用 RCF 时，先列出语言、系数域、函数字典、量词结构与所求证书，再说“可判定”。
- 引用复杂性时，区分一般上界、特定构造下界、某个问题的完全性和实际软件性能。
- 引用 2026 年结果时，必须保留 arXiv 版本或机构预印本状态；后续更新应新增状态记录，不覆盖历史快照。
- 本册没有收入教程正文，也没有修改《封闭分支登记册》。旧条目的澄清只留在 C4 档案，等待项目维护者审核。

## English Version

> Branch: C4 Plane Analytic Geometry  
> Purpose: predecessor-work documentation for a closed branch, not a reopening of tutorial construction  
> Status snapshot: 2026-12-03  
> Scope: primary texts, conceptual history, textbooks, real-algebraic algorithms, numerical robustness, and open problems in discrete geometry

### 0. Rules of Use and Evidence

This catalogue separates the textbook canon, historical primary texts, algorithmic foundations, evidence for numerical implementations, and evidence for the current frontier. L2 means only that this project will not rewrite the textbook canon of plane analytic geometry. It does not mean that coordinate geometry as a whole is logically closed, and it does not imply that the open problems below have been solved.

| IDs | Type | Role in this branch |
|---|---|---|
| P1—P12 | Primary texts and early classics | Trace coordinatization, the algebraization of conics, homogeneous coordinates, and transformation-group ideas |
| H1—H6 | History and conceptual history | Check chronology, priority narratives, and interfaces among distinct mathematical traditions |
| T1—T7 | Textbooks and synthetic monographs | Support the basic canon and further reading on projective and algebraic curves |
| F1—F10 | Formal theory, algebra, and machine proof | Delimit the real-closed-field fragment, quantifier elimination, CAD, complexity, and geometric proof |
| N1—N5 | Numerical and computational geometry | Address error, fitting, predicate robustness, and practical implementation |
| O1—O9 | Discrete geometry and open problems | Record refereed papers, preprint claims, and their respective evidence levels |

Rules of use:

1. **Separate the dates.** Record the date of composition, manuscript circulation, first printing, translation, revision, online publication, and preprint version separately. Never backdate a later English edition as the date of the original work.
2. **Use lawful access points.** Prefer DOIs, publishers, author-hosted manuscripts, institutional repositories, arXiv, RAND, Euler Archive, and public-domain scans. Do not include unverified scans of modern copyrighted monographs.
3. **A link is not an argument.** A DOI locates a bibliographic record; the text or authoritative metadata remains the basis for a theorem, bound, page range, or edition. Automated-access failure does not show that a work does not exist.
4. **Primary texts do not replace modern theorems.** Apollonius, Omar Khayyam, Oresme, and related texts illuminate prehistory. Modern Cartesian coordinates, real-closed-field algorithms, and projective classifications must not be retrojected into them.
5. **Stratify frontier evidence.** Distinguish peer-reviewed papers, author preprints, machine-assisted or formalized material, and later human-digested accounts. As of the snapshot date, a preprint claim is not described as having completed journal review.
6. **Coordinate with the Survey.** Every P, H, T, F, N, and O identifier used in the Survey's reading routes is instantiated here. New material must not silently renumber the existing entries.

### 1. Primary Texts and Early Classics (P1—P12)

#### P1. Apollonius of Perga, *Conics*; Pappus, *Collection*, Book 7

- **Texts and editions:** Apollonius's treatise was composed around 200 BCE. Thomas L. Heath, *Apollonius of Perga: Treatise on Conic Sections*, Cambridge University Press, 1896, is a standard modern English edition with introduction and notes. Pappus was active in the third–fourth century; Alexander Jones's edited, translated, and annotated *Pappus of Alexandria: Book 7 of the Collection*, Springer, 1986, is a modern research access point for Book 7.
- **Use in this branch:** Apollonius supplies the prehistory of the synthetic theory of conics, including diameters, conjugates, asymptotes, and locus language. Pappus preserves locus, construction, and analysis–synthesis problems that formed an important problem corpus for later algebraization.
- **Boundary:** Neither synthetic properties of sections of a cone nor Pappus's locus problems are thereby modern coordinate equations. Modern terminology supplied by editors and translators is an interpretive aid, not the ancient authors' notation.
- **Access:** Search Cambridge, Internet Archive, or university-library catalogues for Heath's 1896 edition; this catalogue does not bind itself to an unchecked scan. For Pappus, Book 7, see [Jones 1986, Springer DOI](https://doi.org/10.1007/978-1-4612-4908-5).

#### P2. Omar Khayyam, treatise on cubic equations and intersections of conics

- **Text and editions:** The algebraic treatise is usually dated to around 1070. Franz Woepcke, *L’algèbre d’Omar Alkhayyâmî*, 1851, is an early French edition; Daoud S. Kasir, *The Algebra of Omar Khayyam*, 1931, is an English research access point.
- **Use in this branch:** Shows an algebra–geometry interface in which intersections of conics represent roots of cubic equations.
- **Boundary:** “Solution” here belongs to a context of geometric construction and existence. It is neither algorithmic solving over the modern real field nor Cartesian analytic geometry.
- **Access:** Search library catalogues and public-domain collections under Woepcke 1851 and Kasir 1931, and read alongside H5.

#### P3. Nicole Oresme, texts on graphical representations of quantities

- **Text and editions:** A fourteenth-century manuscript and treatise tradition, centered on the mid-century. Marshall Clagett, *Nicole Oresme and the Medieval Geometry of Qualities and Motions*, University of Wisconsin Press, 1968, supplies edited texts, English translations, and analysis.
- **Use in this branch:** Investigates the prehistory of coordinatization through linear and planar representations of intensities and changing motions.
- **Boundary:** Graphical representation does not automatically amount to the modern system of two fixed coordinate axes, graphs of functions, and equation solving. It does not, by itself, establish Oresme as the inventor of analytic geometry.
- **Access:** Use publisher or university-library records for Clagett 1968; the same work also serves as H4.

#### P4. Pierre de Fermat, *Ad locos planos et solidos isagoge*

- **Text and editions:** Historical sources distinguish composition around 1629, circulation in 1636—1637, and other layers. First formal printing appeared in *Varia opera mathematica*, Toulouse, 1679. See H2 for Mahoney's study.
- **Use in this branch:** Applies indeterminate equations to plane and solid loci, creating a direct channel between algebraic expressions and geometric loci.
- **Boundary:** Do not conflate this title with *Methodus ad disquirendam maximam et minimam et de tangentibus linearum curvarum*. Composition, circulation in correspondence, and printing must be reported separately.
- **Access:** Navigate through catalogue records, critical editions, and H2 for the 1679 *Varia opera mathematica*. Check the title page and contents of any scan before treating it as this text.

#### P5. René Descartes, *La Géométrie*

- **Text and editions:** Published in 1637 as an appendix to *Discours de la méthode*. David Eugene Smith and Marcia L. Latham, *The Geometry of René Descartes*, Open Court, 1925, is a standard French–English edition.
- **Use in this branch:** A direct primary source for operations on segments, unknowns, equations of curves, algebraic degree, and geometric construction.
- **Boundary:** Descartes's diagrams and problem-driven method are not identical to the later textbook system of fixed perpendicular axes. Distinguish the original text, translators' terminology, and modern paraphrase.
- **Public-domain access:** [Project Gutenberg: Smith–Latham 1925 edition](https://www.gutenberg.org/ebooks/26400).

#### P6. John Wallis, *De sectionibus conicis, nova methodo expositis, tractatus*

- **Text and editions:** First printed in 1655 and later included in *Operum mathematicorum* and *Opera mathematica*. The collected volumes and paginations must not be conflated.
- **Use in this branch:** An important text in the transition from conics as sections of a cone to conics as second-degree algebraic curves.
- **Boundary:** It cannot be summarized merely as “the modern classification of conics is complete”; its treatment belongs to a setting in which indivisibles, algebra, and synthetic geometry interacted.
- **Public-domain access:** [Zenodo collection record linking to an Archive scan](https://doi.org/10.5281/zenodo.7853313).

#### P7. Jan de Witt, *Elementa curvarum linearum*

- **Text and editions:** Two books in the setting of Frans van Schooten's expanded Latin *Geometria* of 1659—1661. Albert W. Grootendorst, *Jan de Witt’s Elementa curvarum linearum, Liber Primus*, Springer, 2000, is a modern edited English access point to Book I.
- **Use in this branch:** Systematically connects loci, equations, conics, and their classification, displaying an early textbook form of analytic geometry.
- **Boundary:** “Linear curves” is a historical term and cannot be read simply as modern “straight lines.” The 1659—1661 collection dates and modern edition dates must remain distinct.
- **Edition access:** [Springer: Grootendorst 2000, DOI](https://doi.org/10.1007/978-1-4612-1238-6).

#### P8. Leonhard Euler, *Introductio in analysin infinitorum*, Volume II

- **Text and editions:** Lausanne, 1748; Euler Archive E102 for Volume II.
- **Use in this branch:** Systematizes coordinates, equations of curves, conics, and general curve classification, forming a key bridge from early primary texts to modern textbook language.
- **Boundary:** Volume II cannot be reduced to a few modern conic discriminants. Its treatment of general curves, infinity, and branches extends far beyond the school canon.
- **Institutional access:** [Euler Archive at University of the Pacific: E102](https://scholarlycommons.pacific.edu/euler-works/102/).

#### P9. August Ferdinand Möbius, *Der barycentrische Calcul*

- **Text and editions:** Leipzig, 1827.
- **Use in this branch:** Algebraizes barycentric coordinates, mass points, and directed magnitudes, linking affine geometry, homogeneous representations, and projective geometry.
- **Boundary:** Barycentric coordinates are not a mere renaming of ordinary Euclidean coordinates; reference points, normalization, and points at infinity must be explicit.
- **Access:** Verify the title page of the 1827 work through university libraries, Google Books, or public-domain digital collections. No unchecked reposted file is fixed here.

#### P10. Julius Plücker, *System der analytischen Geometrie*

- **Text and editions:** Berlin, Duncker und Humblot, 1835.
- **Use in this branch:** Point and line coordinates, duality, pencils of curves, and cubic curves form a bridge from the conic canon to algebraic curves and projective methods.
- **Boundary:** Plücker's work cannot be confined to the conic canon, and its higher-degree content must not be ignored.
- **Public-domain access:** [Internet Archive bibliographic and scan entry](https://archive.org/details/systemderanalyt00plgoog).

#### P11. George Salmon, monographs on conics and plane curves

- **Text and editions:** *A Treatise on Conic Sections*, first edition 1848, followed by repeated revisions; *A Treatise on the Higher Plane Curves*, first edition 1852. Citations must identify the edition used.
- **Use in this branch:** A synthetic nineteenth-century source for invariants, conics, poles and polars, and higher plane curves.
- **Boundary:** First editions, revised editions, and German adaptations are not one text. Modern readers must also distinguish classical invariant terminology from modern matrix language.
- **Access:** Search catalogues of the Dublin and London editions. This catalogue uses first-edition years only for historical placement and does not claim to have checked every edition page by page.

#### P12. Felix Klein, the Erlangen Program and its English translation

- **Text and editions:** German program 1872; M. W. Haskell's English translation, *A Comparative Review of Recent Researches in Geometry*, *Bulletin of the New York Mathematical Society* 2 (1893), 215—249.
- **Use in this branch:** Organizes Euclidean, similarity, affine, and projective geometry through transformation groups and their invariants, supplying a framework for C4's “transformations and invariants” strand.
- **Boundary:** The 1872 German text, the 1893 translation, and modern reprints are distinct publication events.
- **Official access:** [AMS, DOI](https://doi.org/10.1090/S0002-9904-1893-00147-X).

### 2. History and Conceptual History (H1—H6)

#### H1. Carl B. Boyer, *History of Analytic Geometry*

- **Edition:** Scripta Mathematica, 1956; Dover reprint 2004.
- **Use:** A general-history index from early loci and coordinate ideas to the modern period, useful for generating primary-source leads.
- **Boundary:** Claims of “invention” or “first use” in a general history still require checking against P-class primary texts and later specialist studies.
- **Access:** Search Dover Publications and library catalogues by title or ISBN; the reprint year does not replace the original year.

#### H2. Michael Sean Mahoney, *The Mathematical Career of Pierre de Fermat, 1601–1665*

- **Edition:** Princeton University Press, 1973; second edition 1994.
- **Use:** Checks the layers of composition, circulation, and publication in Fermat and the relations among his work on analytic geometry, extrema, and tangents.
- **Boundary:** A short modern essay cannot replace the textual complexity documented in this study.
- **Access:** [Princeton University Press catalogue entry](https://press.princeton.edu/books/paperback/the-mathematical-career-of-pierre-de-fermat-1601-1665).

#### H3. Henk J. M. Bos, *Redefining Geometrical Exactness*

- **Edition:** Springer, 2001; subtitle *Descartes’ Transformation of the Early Modern Concept of Construction*.
- **Use:** Explains how Descartes redrew the boundaries of geometric construction, curves, and legitimacy.
- **Boundary:** A history of analytic geometry framed only as “the invention of coordinate axes” misses the central issues of constructive exactness and curve classification.
- **Access:** [Springer, DOI](https://doi.org/10.1007/978-1-4613-0087-8).

#### H4. Marshall Clagett, *Nicole Oresme and the Medieval Geometry of Qualities and Motions*

- **Edition:** University of Wisconsin Press, 1968.
- **Use:** Both the edition and translation source for P3 and a research monograph on medieval graphical representations of quantities.
- **Boundary:** Do not project the modern function concept unconditionally onto Oresme's texts.
- **Access:** Use University of Wisconsin Press and university-library catalogues.

#### H5. Roshdi Rashed, studies of Arabic mathematics and Omar Khayyam

- **Edition:** *The Development of Arabic Mathematics: Between Arithmetic and Algebra*, Kluwer, 1994, English edition. Research on Arabic mathematical history and study of the original texts must be identified separately.
- **Use:** Clarifies Omar Khayyam's position among arithmetic, algebra, equations, and geometric construction, avoiding a treatment of his work as merely an anticipation of European analytic geometry.
- **Boundary:** Translations, essay collections, and Arabic primary texts are not interchangeable.
- **Access:** [Springer, DOI](https://doi.org/10.1007/978-94-017-3274-1).

#### H6. Jean-Claude Martzloff, *A History of Chinese Mathematics*

- **Edition:** French original 1987; revised English edition, Springer, 1997, translated by Stephen S. Wilson.
- **Use:** Supplies context for traditions of equations, surveying, grids, maps, and computation, turning “Did China have analytic geometry?” into a decomposable historical question.
- **Boundary:** Coordinate-like features of grids or numerical tables do not establish modern coordinate analytic geometry. Conversely, the absence of an identical form does not erase an independent algebraic tradition.
- **Access:** [Springer, DOI](https://doi.org/10.1007/978-3-540-33783-6).

### 3. Textbooks and Synthetic Monographs (T1—T7)

#### T1. Gordon Fuller and Dalton Tarwater, *Analytic Geometry*

- **Edition:** Addison-Wesley; seventh edition 1992.
- **Use:** A traditional textbook reference for lines, circles, conics, polar coordinates, parametric equations, and solid analytic geometry.
- **Boundary:** The book supports the judgment that the textbook canon is complete; it does not support the expanded conclusion that coordinate geometry as a whole is closed.
- **Access:** Check editions through Addison-Wesley/Pearson and library catalogues. No unauthorized scan of the modern textbook is attached.

#### T2. Shang-Ching Chou, Xiao-Shan Gao, and Jing-Zhong Zhang, *Machine Proofs in Geometry*

- **Edition:** World Scientific, 1994.
- **Use:** Area methods, point elimination, and readable machine proofs, distinguishing elementary-geometric proof construction from coordinate computation.
- **Boundary:** A readable proof, an algebraic-identity proof, and the output of an RCF decision procedure are not the same kind of certificate.
- **Access:** [World Scientific, DOI](https://doi.org/10.1142/2196); see also F8.

#### T3. John Stillwell, *The Four Pillars of Geometry*

- **Edition:** Springer, 2005.
- **Use:** A concise synthesis of Euclidean, vector, projective, and transformation viewpoints, suitable as an interface from C4 to multiple conceptions of geometry.
- **Boundary:** One synthetic textbook does not replace P-class primary texts or F-class algorithmic literature.
- **Access:** [Springer, DOI](https://doi.org/10.1007/0-387-29052-4).

#### T4. Robin Hartshorne, *Geometry: Euclid and Beyond*

- **Edition:** Springer, 2000.
- **Use:** Axiomatization, construction, coordinatization, and geometric foundations, preserving the logical basis of the figure–equation relationship.
- **Boundary:** This is not a textbook of numerical computation or real-closed-field algorithms.
- **Access:** [Springer, DOI](https://doi.org/10.1007/978-0-387-22676-7).

#### T5. David A. Cox, John Little, and Donal O’Shea, *Ideals, Varieties, and Algorithms*

- **Edition:** Fourth edition, Springer, 2015.
- **Use:** A standard introduction to polynomial ideals, Gröbner bases, elimination, and varieties for exact algebraic computation.
- **Boundary:** Elimination in complex algebraic geometry is not interchangeable with real roots, real inequalities, or quantifier elimination. For real-algebraic questions, continue to F4—F6.
- **Access:** [Springer, DOI](https://doi.org/10.1007/978-3-319-16721-3).

#### T6. Frances Kirwan, *Complex Algebraic Curves*

- **Edition:** Cambridge University Press, 1992, London Mathematical Society Student Texts 23.
- **Use:** Moves from plane curves to complex projective curves, singularities, intersections, and the Riemann-surface viewpoint.
- **Boundary:** Complex projective classification cannot directly replace real affine or Euclidean classification; this is an advanced interface.
- **Access:** [Cambridge, DOI](https://doi.org/10.1017/CBO9780511623929).

#### T7. Robert Bix, *Conics and Cubics*

- **Edition:** Second edition, Springer, 2006; subtitle *A Concrete Introduction to Algebraic Curves*.
- **Use:** Moves from concrete computations with conics and cubics to intersections, the projective plane, and Bézout's theorem.
- **Boundary:** Uses of Bézout's theorem must retain the hypotheses of an algebraically closed field, the projective plane, intersection multiplicities, and absence of a common component.
- **Access:** [Springer, DOI](https://doi.org/10.1007/0-387-39273-4).

### 4. Formal Theory, Algebra, and Machine Proof (F1—F10)

#### F1. Alfred Tarski, *A Decision Method for Elementary Algebra and Geometry*

- **Edition:** RAND Corporation, R-109, revised edition 1951. The formation of the theory and its formal publication have a longer history; a citation should not give one year without explanation.
- **Use:** A foundational text for decision and quantifier elimination in elementary algebra and geometry, underlying C4's first-order semialgebraic fragment.
- **Boundary:** “Elementary geometry” has a specific formal-language meaning here. It does not cover arbitrary curves, arbitrary point sets, or every second-order geometric statement.
- **Public access:** [RAND: R-109](https://www.rand.org/pubs/reports/R109.html).

#### F2. Abraham Seidenberg, *A New Decision Method for Elementary Algebra*

- **Edition:** *Annals of Mathematics* 60 (1954), 365—374.
- **Use:** An early decision method alongside Tarski's, useful for understanding the history of real-algebraic decision procedures.
- **Boundary:** The phrase “elementary algebra” in the title does not imply that every problem in algebra and geometry is decidable.
- **Access:** [JSTOR/DOI](https://doi.org/10.2307/1969640).

#### F3. J. H. Davenport and J. Heintz, *Real Quantifier Elimination Is Doubly Exponential*

- **Edition:** *Journal of Symbolic Computation* 5 (1988), 29—35.
- **Use:** Demonstrates doubly exponential resource behavior for real quantifier elimination in the construction and quantifier structure studied.
- **Boundary:** Do not turn this into “every RCF input requires doubly exponential resources,” still less into a claim that every conic exercise needs doubly exponential time.
- **Access:** [DOI, with parentheses percent-encoded](https://doi.org/10.1016/S0747-7171%2888%2980004-X).

#### F4. George E. Collins, cylindrical algebraic decomposition and quantifier elimination for real closed fields

- **Edition:** *Quantifier Elimination for Real Closed Fields by Cylindrical Algebraic Decomposition*, 1975, LNCS 33, 134—183; reprinted in the Caviness–Johnson collection in 1998.
- **Use:** A foundational CAD text connecting real-root representation, sign-invariant decomposition, and quantifier elimination.
- **Boundary:** Algorithmic decidability does not imply computational feasibility on practical inputs.
- **Access:** [Original-paper DOI](https://doi.org/10.1007/3-540-07407-4_17); [1998-reprint DOI](https://doi.org/10.1007/978-3-7091-9459-1_4).

#### F5. Saugata Basu, Richard Pollack, and Marie-Françoise Roy, *Algorithms in Real Algebraic Geometry*

- **Edition:** Second edition, Springer, 2006.
- **Use:** A standard monograph on real roots, sign determination, real algebraic numbers, quantifier elimination, semialgebraic sets, and algorithmic complexity.
- **Boundary:** Results about complex-root algorithms cannot be transferred unconditionally to the real setting.
- **Access:** [Springer, DOI](https://doi.org/10.1007/3-540-33099-2).

#### F6. Jacek Bochnak, Michel Coste, and Marie-Françoise Roy, *Real Algebraic Geometry*

- **Edition:** Springer, 1998.
- **Use:** Real closed fields, semialgebraic sets, real algebraic varieties, and their structure theory, providing mathematical foundations for the RCF language.
- **Boundary:** A structural theorem in a theoretical monograph does not automatically supply an efficient implementation.
- **Access:** [Springer, DOI](https://doi.org/10.1007/978-3-662-03718-8).

#### F7. Wen-Tsun Wu, mechanical proof of geometric theorems and characteristic-set methods

- **Editions:** “Decision problems and mechanical proof in elementary geometry,” *Scientia Sinica* 21 (1978), no. 2, 159—172; the English *On the Decision Problem and the Mechanization of Theorem-Proving in Elementary Geometry*, *Scientia Sinica* 21 (1978), reprinted in *Automated Theorem Proving: After 25 Years*, *Contemporary Mathematics* 29, 1984, 213—234; *Some Recent Advances in Mechanical Theorem-Proving of Geometries*, in the same collection, 1984, 235—242; *Basic Principles of Mechanical Theorem Proving in Elementary Geometries*, *Journal of Systems Science and Mathematical Sciences* 4(3), 1984, 207—235, reprinted in *Journal of Automated Reasoning* 2(3), 1986, 221—252; and the English monograph *Mechanical Theorem Proving in Geometries*, Springer, 1994.
- **Use:** Wu's method, characteristic sets, algebraization, and mechanical proof of geometric theorems form a central strand of Chinese mathematical mechanization.
- **Boundary:** The Chinese original, English paper, 1984 collection texts, 1984/1986 versions of *Basic Principles*, and 1994 monograph must be cited separately. Their page references cannot be merged, and the DOI of the 1986 reprint must not be attached to *Some Recent Advances*.
- **Access:** [1978 Chinese entry](https://www.sciengine.com/doi/10.1360/ya1978-21-2-159); [DOI for the 1984 collection version of *On the Decision Problem*](https://doi.org/10.1090/conm/029/12); [DOI for *Some Recent Advances*, 1984](https://doi.org/10.1090/conm/029/13); [DOI for the 1986 reprint of *Basic Principles*](https://doi.org/10.1007/BF02328447); [1994-monograph DOI](https://doi.org/10.1007/978-3-7091-6639-0).

#### F8. Shang-Ching Chou, monograph on mechanical geometric proof

- **Edition:** *Mechanical Geometry Theorem Proving*, D. Reidel, © 1988; the Crossref registration records the issue year as 1987; Chou–Gao–Zhang 1994 appears as T2.
- **Use:** A systematic presentation of geometric algebraization, automated reasoning, and proof construction.
- **Boundary:** Obtaining a proof by machine and making that proof readable and independently checkable are different requirements.
- **Access:** [Crossref DOI registration metadata](https://api.crossref.org/works/10.1007%2F978-94-009-4037-6); the registered DOI is `10.1007/978-94-009-4037-6`. Its current publisher target is an obsolete, broken path, so the registration and print ISBN are used for verification; failure of DOI resolution must not be misreported as nonexistence of the monograph.

#### F9. B. F. Caviness, J. R. Johnson, and C. W. Brown, quantifier-elimination/CAD collection and complexity survey

- **Editions:** Caviness–Johnson, eds., *Quantifier Elimination and Cylindrical Algebraic Decomposition*, Springer, 1998; Brown–Davenport, *The Complexity of Quantifier Elimination and Cylindrical Algebraic Decomposition*, ISSAC 2007, 54—60.
- **Use:** Brings together CAD projection, lifting, implementation, history, and complexity, forming an important bridge from the basic algorithm to practical software.
- **Boundary:** Applicability conditions and correctness proofs for different algorithms in the collection cannot be borrowed from one another.
- **Access:** [1998-collection DOI](https://doi.org/10.1007/978-3-7091-9459-1); [2007-survey DOI](https://doi.org/10.1145/1277548.1277557).

#### F10. Jürgen Richter-Gebert, *Perspectives on Projective Geometry*

- **Edition:** Springer, 2011.
- **Use:** A synthetic perspective on projective geometry, dynamic geometry, coordinate computation, and geometric implementation.
- **Boundary:** Projective coordinates and numerical displays in dynamic-geometry software must not be conflated with exact proof.
- **Access:** [Springer, DOI](https://doi.org/10.1007/978-3-642-17286-1).

### 5. Numerical and Computational Geometry (N1—N5)

#### N1. Jonathan Richard Shewchuk, *Adaptive Precision Floating-Point Arithmetic and Fast Robust Geometric Predicates*

- **Edition:** *Discrete & Computational Geometry* 18 (1997), 305—363.
- **Use:** Orientation and incircle predicates, floating-point expansions, and adaptive precision provide direct foundations for robust geometric implementations.
- **Boundary:** Robust predicates do not imply that an entire geometric pipeline or every curve-intersection routine is robust.
- **Access:** [DOI](https://doi.org/10.1007/PL00009321); [author's public page](https://www.cs.cmu.edu/~quake/robust.html).

#### N2. Nicholas J. Higham, *Accuracy and Stability of Numerical Algorithms*

- **Edition:** Second edition, SIAM, 2002.
- **Use:** Floating-point error, condition numbers, backward stability, and algorithm assessment supply an error language for near-tangent intersections, nearly parallel lines, and matrix computation.
- **Boundary:** The number of printed double-precision digits is not a proof of correctness.
- **Access:** [SIAM, DOI](https://doi.org/10.1137/1.9780898718027).

#### N3. Franco P. Preparata and Michael Ian Shamos, *Computational Geometry: An Introduction*

- **Edition:** Springer, 1985.
- **Use:** A classic entry point to basic computational-geometry problems, geometric searching, intersections, and combinatorial structures.
- **Boundary:** The algorithmic model in a classic textbook must be distinguished from later requirements for robust implementation.
- **Access:** [Springer, DOI](https://doi.org/10.1007/978-1-4612-1098-6).

#### N4. Mark de Berg, Marc van Kreveld, Mark Overmars, and Otfried Schwarzkopf, *Computational Geometry*

- **Edition:** Third edition, Springer, 2008; subtitle *Algorithms and Applications*.
- **Use:** A modern textbook entry to geometric algorithms, arrangements, intersections, Voronoi diagrams, Delaunay triangulations, and related structures.
- **Boundary:** Asymptotic algorithmic complexity does not directly answer questions about degenerate inputs, rounding error, and certificate checking.
- **Access:** [Springer, DOI](https://doi.org/10.1007/978-3-540-77974-2).

#### N5. Radim Halíř and Jan Flusser, *Numerically Stable Direct Least Squares Fitting of Ellipses*

- **Edition:** *Proceedings of the 6th International Conference in Central Europe on Computer Graphics and Visualization* (WSCG ’98), Volume I, 1998, 125—132.
- **Use:** Numerical stability in ellipse fitting, reminding the reader to distinguish algebraic-distance least squares from orthogonal geometric-distance fitting.
- **Boundary:** Goodness of fit, parameter constraints, Euclidean invariance, and the measurement-noise model cannot be treated as one issue.
- **Access:** [ResearchGate bibliographic and public-manuscript record](https://www.researchgate.net/publication/2835907_Numerically_Stable_Direct_Least_Squares_Fitting_of_Ellipses); if automated access is restricted, search by the author and conference bibliography rather than treating access failure as nonexistence.

### 6. Discrete Geometry and Open Problems (O1—O9)

#### O1. Paul Erdős, *On Sets of Distances of n Points*; classical bounds by Spencer–Szemerédi–Trotter and Székely

- **Editions:** Erdős's original paper appeared in *The American Mathematical Monthly* 53 (1946), 248—250. Joel Spencer, Endre Szemerédi, and William T. Trotter, *Unit Distances in the Euclidean Plane*, in Béla Bollobás, ed., *Graph Theory and Combinatorics*, Academic Press, 1984, 293—303; László A. Székely, *Crossing Numbers and Hard Erdős Problems in Discrete Geometry*, *Combinatorics, Probability and Computing* 6 (1997), no. 3, 353—358.
- **Use:** Erdős's paper is the classic starting point for the distinct-distances and unit-distance problems. Spencer–Szemerédi–Trotter established the classical \(O(n^{4/3})\) upper bound for planar unit-distance pairs; Székely gave a short crossing-number proof and connected it with point–line incidences and related problems.
- **Boundary:** The original problem statement, classical upper bounds, later lower bounds, disproof of a conjecture, and determination of the true growth order must be recorded separately. Distinct distances and unit distances must not be conflated.
- **Access:** [Erdős 1946, DOI](https://doi.org/10.1080/00029890.1946.11991674); [Spencer–Szemerédi–Trotter 1984, Trotter's institutional manuscript](https://trotter.math.gatech.edu/papers/44.pdf); [Székely 1997, DOI](https://doi.org/10.1017/S0963548397002976).

#### O2. Larry Guth and Nets Hawk Katz, *On the Erdős Distinct Distances Problem in the Plane*

- **Edition:** *Annals of Mathematics* 181 (2015), 155—190; the arXiv preprint was first posted in 2010.
- **Use:** Establishes the formal lower bound \(d(n)=\Omega(n/\log n)\) for the number of distinct distances.
- **Boundary:** The classical grid still gives the upper bound \(O(n/\sqrt{\log n})\), leaving a logarithmic-factor gap. Do not conflate this with the unit-distance problem.
- **Access:** [Annals, DOI](https://doi.org/10.4007/annals.2015.181.1.2); [arXiv:1011.4105](https://arxiv.org/abs/1011.4105).

#### O3. The original OpenAI construction and Will Sawin, *An Explicit Lower Bound for the Unit Distance Problem*

- **Versions:** OpenAI, *Planar Point Sets with Many Unit Distances*, 2026-05-20, institutional public manuscript; Will Sawin, arXiv:2605.20579, version 1 posted 2026-05-20 and registered as a preprint as of this snapshot.
- **Use:** OpenAI's construction proves that for some fixed \(\delta>0\), the maximum number of unit-distance pairs is at least \(n^{1+\delta}\) for infinitely many \(n\), thereby disproving Erdős's near-linear conjecture. Sawin then constructs arbitrarily large \(n\)-point sets with more than \(n^{1.014}\) unit-distance pairs, giving an explicit exponent.
- **Boundary:** Institutional public manuscripts, arXiv preprints, and journal-refereed versions must be stratified. Disproving the conjecture does not determine the true growth order, and no explicit constant is described here as a permanent best bound.
- **Access:** [OpenAI's original public manuscript](https://cdn.openai.com/pdf/74c24085-19b0-4534-9c90-465b8e29ad73/unit-distance-proof.pdf); [Sawin, arXiv:2605.20579](https://arxiv.org/abs/2605.20579).

#### O4. Noga Alon and eight coauthors, *Remarks on the Disproof of the Unit Distance Conjecture*

- **Version:** arXiv:2605.20695, submitted 2026-05-20; authors Noga Alon, Thomas F. Bloom, W. T. Gowers, Daniel Litt, Will Sawin, Arul Shankar, Jacob Tsimerman, Victor Wang, and Melanie Matchett Wood.
- **Use:** Presents a short, digested, human-verified version of the OpenAI-generated counterexample, followed by the nine authors' reflections on the construction and its background.
- **Boundary:** “Human-verified” in the abstract describes the organization and checking status of this text; it does not mean that journal peer review has been completed. These are remarks on a disproof, not an affirmative proof of the original conjecture.
- **Access:** [arXiv:2605.20695](https://arxiv.org/abs/2605.20695).

#### O5. Aubrey D. N. J. de Grey, *The Chromatic Number of the Plane Is at Least 5*

- **Edition:** *Geombinatorics* 28 (2018), 18—31; arXiv:1804.02385.
- **Use:** The long-standing formal lower-bound baseline for the Hadwiger–Nelson chromatic number of the plane.
- **Boundary:** The 2018 formal lower bound and the 2026 preprint claim must be stratified. Preserve the state history rather than overwriting the old record.
- **Access:** [arXiv:1804.02385](https://arxiv.org/abs/1804.02385).

#### O6. OpenAI, *The Euclidean Plane Is Not Five-Colorable*

- **Version:** Manuscript dated 2026-09-23 and public materials dated 2026-10-06; registered as an institutional preprint with accompanying formalization material as of this snapshot.
- **Use:** Reports a proof that the plane is not five-colorable without imposing regularity conditions such as measurability on the color classes, and supplies checkable material. Later literature has consequently used \(6\le\chi(\mathbb R^2)\le7\).
- **Boundary:** This catalogue does not state that journal review has been completed, and it does not claim that the exact chromatic number has been determined.
- **Public access:** [OpenAI GitHub preprint PDF](https://github.com/openai/math/blob/main/preprints/The-Euclidean-plane-is-not-five-colorable-September-23-2026/paper.pdf).

#### O7. Jonathan Davidson, *Coloring Monomial Cayley Graphs: The One-Parameter Case*

- **Version:** arXiv:2610.09474, version 1 posted 2026-10-07; ancillary data and verification scripts are included.
- **Use:** Cross-checks how later research cites O6 and whether it explicitly adopts the state \(6\le\chi(\mathbb R^2)\le7\).
- **Boundary:** A later citation is corroborating evidence; it neither replaces O6's proof nor certifies a journal-review status.
- **Access:** [arXiv:2610.09474](https://arxiv.org/abs/2610.09474).

#### O8. Marcus Schaefer, *Complexity of Some Geometric and Topological Problems*

- **Edition:** *Graph Drawing 2009*, LNCS 5849, Springer, 2010, 334—344; the author-hosted manuscript and conference version should be identified separately.
- **Use:** \(\exists\mathbb R\)-completeness for geometric and topological problems, connecting graph drawing, segment arrangements, and realizability questions.
- **Boundary:** \(\mathrm{NP}\subseteq\exists\mathbb R\subseteq\mathrm{PSPACE}\) is not a declaration that any of these equalities has been resolved.
- **Access:** [DOI](https://doi.org/10.1007/978-3-642-11805-0_32); [author-hosted manuscript](https://ovid.cs.depaul.edu/documents/convex.pdf).

#### O9. Ben-Or–Kozen–Reif, Canny, and Schaefer–Cardinal–Miltzow: primary complexity papers and compendium

- **Editions:** Michael Ben-Or, Dexter Kozen, and John Reif, *The Complexity of Elementary Algebra and Geometry*, *Journal of Computer and System Sciences* 32 (1986), no. 2, 251—264; John F. Canny, *Some Algebraic and Geometric Computations in PSPACE*, STOC 1988, ACM, 460—467; Marcus Schaefer, Jean Cardinal, and Tillmann Miltzow, *The Existential Theory of the Reals as a Complexity Class: A Compendium*, arXiv:2407.18006, 2024; formal chapter version in *Courses in Discrete and Computational Geometry*, Bolyai Society Mathematical Studies 31, Springer, 2026, 167—313; also includes Marcus Schaefer and Daniel Štefankovič, *Fixed Points, Nash Equilibria, and the Existential Theory of the Reals*, *Theory of Computing Systems* 60(2), 2017, 172—193, first published online on 4 November 2015.
- **Use:** Ben-Or–Kozen–Reif advanced the complexity theory of elementary algebra and geometry; Canny established the PSPACE upper bound for the existential theory of the reals; the compendium surveys its definition, reductions, and problem spectrum as a complexity class. See also Schaefer–Štefankovič's 2017 paper on fixed points, Nash equilibria, and \(\exists\mathbb R\).
- **Boundary of use:** An \(\exists\mathbb R\)-completeness claim for a particular problem requires problem-specific reduction evidence; a problem cannot be classified merely because it “looks geometric.” Nor does the general PSPACE upper bound imply the same practical difficulty for arbitrarily quantified formulas.
- **Access:** [Ben-Or–Kozen–Reif 1986, DOI](https://doi.org/10.1016/0022-0000%2886%2990029-2); [Canny 1988, DOI](https://doi.org/10.1145/62212.62257) and [Berkeley public technical report](https://www2.eecs.berkeley.edu/Pubs/TechRpts/1988/CSD-88-439.pdf); [2026 formal compendium-chapter DOI](https://doi.org/10.1007/978-3-032-10503-5_5); [arXiv:2407.18006](https://arxiv.org/abs/2407.18006); [Schaefer–Štefankovič 2017, DOI](https://doi.org/10.1007/s00224-015-9662-0).

### 7. Reading Routes Coordinated with the Survey

1. **Basic canon:** T1 → T3 → T4. Consult T1 for the traditional exercise and formula system, T3 for multiple geometric viewpoints, and T4 for axiomatic and constructive foundations.
2. **Primary texts and history:** P1—P4 as prehistory; P5—P8 for coordinates and the canonization of conics; P9—P12 for barycentric and homogeneous methods, duality, and transformation groups; H1—H6 for correcting the narrative.
3. **Projective and algebraic curves:** P9—P12 → T5—T7 → F10. Distinguish real from complex and affine from projective before counting intersections.
4. **Formal theory and algorithms:** F1—F3 → F4—F6 → F7—F9. T5 supplies polynomial-ideal tools, while F10 supplies a projective implementation perspective.
5. **Numerical robustness:** N2's error language → N1's exact predicates → N3—N4's geometric algorithms → N5's fitting case study.
6. **Open problems:** O1—O4 for the distinct-distances/unit-distance strand; O5—O7 for the chromatic-number strand; O8—O9 for complexity.

### 8. Citation and Status Notes

- When citing conic classification, state \(Q_2\), the full matrix \(Q\), rank, signature, and real-point conditions. Do not treat \(B^2-4AC\) as a complete classifier.
- When citing RCF, specify the language, coefficient field, function vocabulary, quantifier structure, and requested certificate before saying “decidable.”
- When citing complexity, distinguish a general upper bound, a lower bound for a specific construction, completeness of a particular problem, and practical software performance.
- When citing a 2026 result, retain its arXiv version or institutional-preprint status. Later updates should append a new state record rather than overwrite the historical snapshot.
- This catalogue contains no tutorial body and does not modify the Registry of Closed Branches. Clarifications to the old entry remain in the C4 archive pending review by the project maintainer.
