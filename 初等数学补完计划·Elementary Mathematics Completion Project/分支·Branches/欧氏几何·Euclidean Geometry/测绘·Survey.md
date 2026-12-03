# C1 欧氏几何 · 测绘

> 版本：v0.1｜状态快照：2026-12-03  
> 目的：整理欧氏几何的前辈工作、形式系统、核心成果与边界；不撰写正式教程。  
> 总判定：C1 保持 L3，但仅对明确的一阶初等几何理论成立；欧氏几何作为人类知识总域并未因此达到 L4。

---

# 中文版本

## 0. 版图总览

C1 不能用“作图—全等—相似—圆”一张中学目录覆盖。至少有三层相互嵌套而不等同的版图：

1. **知识与方法层**：古典综合几何、度量与割补、尺规构造、坐标化、向量与复数、等距和相似、反演、几何不等式、立体几何。
2. **基础与形式化层**：Euclid 的公设—公理结构、Pasch—Hilbert 的现代公理化、Birkhoff 的实数化系统、Tarski 的一阶系统、图形证明的形式化与证明助手。
3. **元数学与算法层**：平行公设的相对独立性、模型与相对一致性、实闭域的完备和可判定性、量词消去、吴氏方法、Gröbner 基、面积法、机器可读证明与 AI 辅助。

本项目说“C1＝L3”，钉住的是第三层中一个明确的形式理论；第一层仍然拥有不断扩展的问题史，第二层也存在多种目的不同的公理化方案。把三层压成一句“欧氏几何已完成”，会同时误解数学史和塔斯基定理。

## 1. 对象与判据

### 1.1 本项目的对象边界

| 区域 | 典型对象或问题 | 在 C1 中的位置 |
|---|---|---|
| 中性几何核心 | 关联、介于、顺序、线段与角的合同，不使用平行公设的部分 | C1 与双曲几何共享的基础；用于说明第五公设独立性 |
| 欧氏平面 | 平行、相似、勾股、三角形、四边形、圆、面积、尺规作图、变换 | C1 主体 |
| 欧氏立体 | 直线与平面、二面角、多面角、多面体、体积与割补 | C1 主体；部分结果接入拓扑、凸几何与代数 |
| 坐标与向量 | 直角坐标、仿射坐标、距离与内积、线性变换 | 与 C4 和线性代数交叉；作为方法登记，不另建教程 |
| 圆锥曲线 | 古典综合性质、焦点与准线、坐标分类 | 古典部分可登记，系统解析理论归 C4，射影统一列入接轨区 |
| 一般曲线与曲面 | 任意 Jordan 曲线、曲率、测地线、曲面面积 | 通常超出初等工具判据，归分析、拓扑或微分几何 |
| 离散与组合几何 | 单位距离、点线关联、染色、铺砌、凸体 | 多数转 B3+ 候选或组合几何，不因发生在欧氏平面就自动并入 L3 |

“发生在欧氏空间里”不是纳入 C1 逻辑闭合的充分条件。还必须问：命题能否在指定的一阶初等几何语言中表达，证明是否使用本项目允许的初等工具。

### 1.2 四种“初等”不可混淆

- **课程意义的初等**：不先修微积分的中学或大学基础几何。
- **Euclid 意义的构造与演绎**：来自《几何原本》的作图、比例和综合证明传统。
- **Tarski 意义的一阶 elementary**：在固定形式语言中以点为基本对象、以介于和等距等关系表达的一阶几何。这里的 *elementary* 是逻辑术语。
- **本章程的工具判据**：不以极限、拓扑公理、超出归纳法的无穷构造或抽象代数结构作为证明依据。

四者有交集，但谁也不能替换谁。Archimedes 的穷竭法在数学史上属于古典几何，却会碰到本项目的极限边界；Wantzel 的尺规不可能性证明使用代数，也不因结论是“初等作图不可能”就自动成为初等证明。

## 2. 前辈工作年表

| 时期 | 人物或文本 | 对 C1 的贡献与定位 |
|---|---|---|
| 约公元前 300 年 | Euclid《几何原本》 | 以定义、公设、公理和命题组织几何；第 I—VI、XI—XIII 卷是 C1 主要原典，其他卷须分归 C0、C2 或分析前史 |
| 公元前 3 世纪 | Archimedes | 圆、抛物线、球与圆柱的度量；割补和穷竭法并存，后者列为分析前史接轨 |
| 约公元前 200 年 | Apollonius《圆锥曲线论》 | 系统推进圆锥曲线综合理论；主要与 C4 和射影几何交叉 |
| 4 世纪 | Pappus《数学汇编》 | 保存并扩展希腊综合几何、轨迹和作图问题，是后世射影与解析思想的重要史料 |
| 汉代成书、263 年注 | 《九章算术》、刘徽 | 方田、少广、商功、勾股等章形成算法与出入相补传统；割圆术等内容另标无穷逼近边界 |
| 9—14 世纪 | 阿拉伯—波斯世界的译注与扩展 | 希腊几何的翻译、评注、作图与平行公设研究；Thabit、Ibn al-Haytham、Khayyam、al-Tusi 等构成非史前史的一部分 |
| 12 世纪以后 | 拉丁译传与欧洲评注传统 | 《几何原本》成为欧洲数学教育和基础研究的共同文本，版本史与命题史开始复杂化 |
| 1607；1857 | 利玛窦—徐光启；伟烈亚力—李善兰 | 中文《几何原本》的译介与续译，使希腊演绎传统与中国数学书写发生直接接轨 |
| 1637 | Descartes《几何学》 | 坐标化与代数化改变问题求解方式，为 C4、实代数判定和机器证明提供翻译桥梁 |
| 1672；1797 | Mohr；Mascheroni | 只用圆规完成经典尺规构造的可能性理论，后称 Mohr—Mascheroni 定理 |
| 1733 | Saccheri | 以归谬意图研究平行公设，实际系统展开双曲型结论，成为非欧几何先声 |
| 18—19 世纪 | Euler、Ceva 的后继研究、Feuerbach、Brocard、Lemoine 等 | 三角形中心、共点共线、九点圆、根轴及大量特殊点线圆构成现代初等几何的问题库；具体归属须逐项查原文 |
| 1796；1801 | Gauss | 正十七边形构造与《算术研究》第七节的正多边形理论，把作图问题转化为分圆代数 |
| 1822；1833 | Poncelet；Steiner | 直尺配合一个固定圆的作图理论，展示工具限制下的等价性 |
| 1829；1832 | Lobachevsky；Bolyai | 分别发表系统的双曲几何，第五公设不再被视为显然可由其余公设推出 |
| 1837 | Wantzel | 证明倍立方和一般角三等分不能尺规完成，并给出正多边形可构造性的经典代数判据 |
| 1868；1871 前后 | Beltrami；Klein | 用欧氏环境中的模型解释双曲几何，建立相对一致性与模型论视角 |
| 1872 | Klein《埃尔朗根纲领》 | 以变换群及其不变量比较不同几何，为现代几何分类提供框架 |
| 1882 | Pasch | 将顺序与平面分割等隐含直观提升为公理，直接为 Hilbert 的现代公理化铺路 |
| 1882 | Lindemann | 证明 π 超越，从而裁决古典化圆为方问题；证明工具属于高等接轨区 |
| 1899 | Hilbert《几何基础》 | 以关联、顺序、合同、平行和连续等公理组重建几何，并研究公理间的独立性与模型 |
| 1900—1901 | Hilbert 第三问题；Dehn | Dehn 以不变量证明等体积多面体未必可剖分相等，显示平面面积理论不能直接照搬到立体体积 |
| 1904；1908 | Veblen；Pieri | 探索不同公理系统与原始概念，说明“几何基础”并非只有一种标准形式化 |
| 1932 | Birkhoff | 以刻度与量角器为基础给出简洁的平面几何公设，适合与度量教学接轨，但元数学角色不同于 Tarski |
| 1948；1951 | Tarski | RAND 报告及修订版《初等代数与几何的判定方法》，由实数初等理论给出几何判定方法 |
| 1959 | Tarski | 《何谓初等几何？》明确一阶语言、公理和连续模式，成为 C1 逻辑闭合的直接文献 |
| 1975 | Collins | 以柱形代数分解推进实闭域量词消去，使通用实代数判定成为计算代数的重要算法领域 |
| 1977；1978 | 吴文俊 | 中文论文与英文论文建立初等几何定理机械化证明的新路线，强调可实际计算的非平凡定理证明 |
| 1983 | Schwabhäuser—Szmielew—Tarski | 《几何中的元数学方法》系统总结塔斯基几何及其元数学发展 |
| 1984；1986；1994 | 吴文俊 | 中文专著、英文综述和英文专著把特征列与三角化方法系统化；不能与 Gröbner 基简单混称 |
| 1988；1994 | Chou；Chou—Gao—Zhang | 吴氏方法专著与面积法等可读机器证明，把自动证明从“给出真假”推进到“生成可检查推导” |
| 2009 | Avigad—Dean—Mumma | 建立分析《几何原本》图形、构造与推理的形式系统，推动对欧氏证明自身结构的理解 |
| 2019 | Beeson—Narboux—Wiedijk | 用计算机证明检查方法复核《几何原本》第一卷，补出隐含缺口并记录修正 |
| 2024 | Trinh 等（AlphaGeometry） | 神经—符号结合求解奥林匹克几何成为显著交叉成果；它是受限问题分布上的求解系统，不是通用完备性定理 |

## 3. 核心成果地图

### 3.1 古典正典、度量与综合方法

- **《几何原本》的分卷归属**：第 I—IV、VI 卷构成平面几何核心；第 V 卷的比例理论是全书的结构枢纽；第 XI—XIII 卷进入立体几何。第 VII—IX 卷主归 C0，第 X 卷的不可公度量与代数边界相接，第 XII 卷的穷竭法属于分析前史。不能把十三卷无差别标成 C1。
- **中性几何**：不使用第五公设的部分可以同时在欧氏与双曲框架中成立。SAS、SSS 等合同结果、外角关系、顺序与分割结构，应与依赖平行线的相似和角度理论分开登记。
- **平行与相似**：Playfair 形式、同位角关系、平行线截比、Thales 型比例、勾股定理和面积关系共同组成欧氏平面的主干。不同教材可能采用不同的逻辑先后，不应把某一本教材的顺序当成唯一正典。
- **圆与轨迹**：垂径、切线、圆周角、弦切角、圆幂、根轴、Miquel 型构型和反演构成相互连通的方法群。它们不是零散“二级结论”，而是古典综合几何的组织节点。
- **中国算法—割补传统**：《九章算术》的方田、商功、勾股等章与刘徽注展示了面积体积计算、勾股测量和出入相补。其价值首先应按算法、模型和证明论证自身来理解，不宜只作为欧洲定理的“提前发现”清单。
- **立体与剖分**：平面多边形等积可剖分理论（Wallace—Bolyai—Gerwien）与 Dehn 对 Hilbert 第三问题的否定回答形成鲜明对照，说明“面积”和“体积”不能仅靠同一套初等割补直觉处理。

### 3.2 尺规构造与不可能性

| 问题族 | 前辈结果 | 边界意义 |
|---|---|---|
| 基本尺规作图 | Euclid 以作图命题建立复制线段、作垂线、平分角、作平行线等程序 | 构造本身即证明对象，不只是画图步骤 |
| 工具替换 | Mohr—Mascheroni：经典尺规可作的点通常可只用圆规获得；Poncelet—Steiner：有固定圆及圆心时可用直尺完成相应构造 | “工具较少就必然更弱”并不成立，须精确说明允许获得的点线圆 |
| 正多边形 | Gauss 给出正十七边形及一大类可构造正多边形；Wantzel 完善经典必要条件 | 与分圆域、代数次数和 Galois 理论接轨 |
| 倍立方与一般角三等分 | Wantzel 1837 年证明在标准尺规规则下不可能 | 是构造能力限制，不是命题不可判定；“某些特殊角可三等分”不与一般结论冲突 |
| 化圆为方 | Lindemann 1882 年证明 π 超越，排除尺规构造 | 结论属于古典作图史，证明使用超越数论工具 |
| 近似与机械作图 | 近似三等分、其他曲线、neusis（斜置尺）或带刻度直尺可超出标准尺规能力 | 必须标明改变了哪条规则，不能宣称“推翻 Wantzel” |

### 3.3 公理化、模型与独立性

- **Euclid 的历史地位与逻辑缺口并存**：《几何原本》是演绎体系的范本，但现代分析显示其中存在图形直观、顺序、重合与连续性方面的隐含前提。指出缺口不是否定其历史成就，而是精确描述它与现代形式系统的差别。
- **Pasch—Hilbert 路线**：把“点位于两点之间”“直线把平面分成两侧”等直观转为可推演结构。Hilbert 还通过构造不同模型研究公理之间的依赖关系。
- **平行公设的独立性**：Lobachevsky—Bolyai 的双曲几何及 Beltrami—Klein 的模型，给出相对于中性几何的独立性证据。准确说法是“第五公设不能由其余中性几何公理推出”，不是“欧氏几何不完备”。
- **连续性的不同强度**：Hilbert 式完整连续性或完备性假设与 Tarski 的一阶连续模式不能混为一谈。前者用于贴近标准实数几何，后者刻意留在一阶可判定范围内。
- **完备而非范畴**：实闭域并不只有标准实数一个模型；塔斯基理论的一阶完备性并不意味着所有模型同构。把这两个概念混同，会错误推出“塔斯基公理唯一确定通常的欧氏平面”。

### 3.4 坐标、变换与经典问题库

- **坐标化**：把点译为坐标、把长度和角度关系译为方程或不等式。它既是 C4 的基础，也是 Tarski 判定和计算代数证明的技术桥梁。
- **等距与相似**：平移、旋转、反射、位似和螺旋相似将分散的辅助线构造组织为变换观点；Klein 的纲领进一步把几何看作群作用下的不变量理论。
- **反演与复数**：反演把直线与圆纳入统一变换框架，复数和 Möbius 变换则提供简洁代数表达。复分析与射影几何属于接轨区。
- **三角形与现代初等几何**：Ceva—Menelaus 的共点共线判据、Euler 线、九点圆、Feuerbach 定理、Brocard 与 Lemoine 几何形成持续的专题文献。现代三角形几何应保留为 B3+ 候选，不因 C1 逻辑闭合就假定其分类已经完成。
- **几何不等式**：三角不等式、Euler 不等式、Weitzenböck、Erdős—Mordell 等连接综合几何、代数不等式与优化。涉及一般曲线等周问题时，则进入变分法、测度或凸分析边界。

### 3.5 塔斯基判定与实代数结构

塔斯基结果的技术链条可概括为：

> 固定维数的几何构型 → 坐标与多项式关系 → 实闭域上的一阶公式 → 量词消去与判定。

这里的关键不是“几何题都能交给计算机”，而是以下四点：

1. **形式范围明确**：点、直线、圆及其实代数关系可用固定维数的坐标表示；任意函数、任意点集和整数量词并不自动包括在内。
2. **理论完备**：同一理论中的每个一阶句子或其否定可由理论证明；不存在该理论内部既不能证也不能否证的句子。
3. **判定算法存在**：Tarski 提供原始方法，后来 Collins 的柱形代数分解、虚拟替换和实代数几何算法发展了不同的实现路线。
4. **复杂性仍是研究对象**：通用判定可能非常昂贵，且输出未必是人类愿意阅读的证明。逻辑闭合与实用机械化是两个独立评价维度。

### 3.6 机器证明、可读证明与形式化

| 路线 | 主要输入与输出 | 优势 | 必须保留的限制 |
|---|---|---|---|
| 吴文俊—Ritt 特征列 | 将构型化为多项式组，三角化、伪除并检查结论余式 | 对大量构造型等式定理有效，能揭示非退化条件 | 不是对所有含顺序、不等式或任意构型命题的通用替代；分支与退化情形必须处理 |
| Gröbner 基 | 将假设与结论置于多项式理想及其成员关系中 | 计算代数理论成熟，便于理想运算和消元 | 实数可行性、非退化条件和几何语义需要额外处理；与吴氏方法不是同一算法 |
| 实闭域量词消去 | 处理多项式等式、不等式和量词 | 理论通用，直接支撑可判定性 | 计算成本和输出规模可能很高 |
| 面积法、全角法等 | 用几何量及其消元规则生成证明 | 可生成较短、可读、几何意义明确的推导 | 适用的构型语言有特定范围，不等于覆盖全部实闭域句子 |
| 动态几何 | 数值构造、拖动、测量与猜想发现 | 教学和探索效率高 | 数值一致不构成一般性证明 |
| 形式化与证明助手 | 在明确逻辑中检查定义、推导和定理 | 可审计性高，能暴露原典和人工证明的隐含缺口 | 形式化成本大；验证的是所写形式命题，不自动保证原问题翻译无误 |
| 神经—符号与 AI 求解 | 在特定问题表示和训练／搜索机制下生成辅助构造与证明 | 在部分竞赛问题上表现突出 | 不是完备性定理；输出仍需符号系统或人工核验，不能以榜单表现取代正确性分析 |

## 4. 代表公理与形式系统对照

| 系统 | 原始结构与连续性处理 | 元数学状态 | 最适合回答的问题 |
|---|---|---|---|
| Euclid《几何原本》 | 定义、公设、公理、图形和构造；连续性多由直观或具体论证承担 | 不是现代意义的完备形式系统 | 古典证明如何组织，构造与命题如何相互依赖 |
| Pasch—Hilbert 传统 | 关联、顺序、合同、平行、连续分组；模型用于研究独立性 | 适合基础与模型研究；完整连续性版本不等于塔斯基一阶可判定理论 | 需要哪些公理才能恢复通常欧氏平面，公理之间如何独立 |
| Pieri／Veblen 等 | 更换原始概念或公理组织方式 | 展示等价形式化与不同概念基底 | 哪些概念可定义，哪些适合作为出发点 |
| Birkhoff 1932 | 以实数刻度、量角和度量关系为核心 | 简洁而利于教学，但把实数工具直接放进公设 | 如何以较少公设快速建立度量几何 |
| Tarski 1959 | 通常以点为一类对象，以介于和等距为原始关系，加一阶连续模式 | 固定维数的一阶初等几何完备且可判定；非范畴 | 一阶初等几何的逻辑闭合边界在哪里 |
| 实闭域坐标理论 | 有序域语言、实闭性、量词消去 | 完备、可判定，是塔斯基结果的代数支点 | 哪些几何句子可翻译为实代数句子并算法判定 |
| Avigad—Dean—Mumma 的 E | 显式建模图形、构造、区域和推理步骤 | 用于分析《几何原本》的证明结构，不与 Tarski 系统争作同一公理表 | 欧氏原典的图形推理如何被忠实而严格地表达 |

## 5. 问题状态图谱：五栏而非一句“已闭合”

| 状态 | 代表问题 | 正确结论 |
|---|---|---|
| 一阶理论内可判定 | 固定维数、能用实闭域坐标语言表达的几何句子 | Tarski 给出通用判定；完备性和可判定性属于该理论 |
| 相对于较弱理论独立 | 第五公设与中性几何 | 双曲模型证明不能由中性公理推出；不与完整欧氏一阶理论完备冲突 |
| 指定规则下不可构造 | 倍立方、一般角三等分、化圆为方 | Wantzel、Lindemann 等给出否定结果；这是作图不可能，不是逻辑不可判定 |
| 尚未解决且需另行测绘 | Hadwiger—Nelson 平面染色问题、Erdős 单位距离增长问题等 | 截至本快照仍属公开问题族；具体界值须带日期复核，主归组合或离散几何，不由 C1 的 L3 自动解决 |
| 超出该一阶语言或初等工具 | 任意实数集上的染色、任意曲线的一般命题、含整数量词的无穷问题族、微分几何命题 | 需集合论、组合、分析、拓扑或其他理论；不能强行套入塔斯基判定 |

开放问题一栏尤其说明：**“欧氏几何中的一阶初等理论可判定”与“所有使用欧氏空间表述的问题已解决”不是同一句话。** 对 2026 年新近出现、仍待广泛复核的预印本或 AI 生成声明，本包只记录其存在，不据此改写经典问题的开放状态或具体界值。

## 6. 接轨区

| 接轨方向 | 从 C1 出发的桥梁 | 为什么不能直接吞并 |
|---|---|---|
| C0 初等算术 | 《几何原本》第 VII—IX 卷、整数边长与可构造性中的算术条件 | 数论元数学与几何判定是不同形式理论 |
| C2 初等代数 | 坐标化、方程、可构造数、多项式理想、实闭域 | 抽象域论和 Galois 理论超出初等证明工具，但为作图不可能性提供裁决 |
| C3 三角学 | 角度度量、解三角形、三角形式的几何定理 | 系统三角恒等式和函数理论另有归属；不能假定所有含三角函数命题都自动实代数化 |
| C4 平面解析几何 | 坐标、轨迹、圆锥曲线、变换 | C4 的教程正典与 C1 的综合、公理和元数学任务不同 |
| B3+ 现代三角形几何 | 特殊点线圆、三角形中心、现代综合问题 | 分类与专题史尚未由本包测绘，不能因 L3 宣称分类闭合 |
| B3+ 组合几何 | 单位距离、关联、染色、铺砌、凸体 | 公开问题众多，量词结构和无穷族常超出单一一阶句子 |
| 非欧与射影几何 | 平行公设、模型、变换群、圆锥曲线统一 | 是平行理论或更广框架，不是欧氏几何的附属章节 |
| 实代数几何与计算代数 | 半代数集、量词消去、柱形代数分解、特征列、Gröbner 基 | 需要专门代数与算法基础，是证明和应用工具的高等来源 |
| 形式化与自动推理 | 图形形式系统、证明助手、自动构造与符号验证 | 关注可检查性和实现，不等同于发现一套新的几何公理 |
| 拓扑、分析与微分几何 | 连续性、一般曲线曲面、曲率、等周与测地问题 | 使用超出本项目初等判据的工具和对象 |

## 7. 旧登记校正与保留意见

### 7.1 必须限定的措辞

- 将“塔斯基 1948/1951 年证明初等几何完备且可判定”补足为：**Tarski 在 1948 年报告及 1951 年修订版中给出初等代数与几何的判定方法；对固定维数、明确一阶语言的初等几何，理论与实闭域相衔接并呈完备、可判定。**
- 将“吴文俊方法以 Gröbner 基证明几何定理”一类潜在混写拆开：**吴氏方法以 Ritt 特征列、三角化和伪除法为核心；Gröbner 基方法属于另一条可比较的计算代数路线。**
- 将“该路线至今仍在产出新定理”改为可核验的分层表述：**机器证明、形式化和 AI 辅助几何仍在发展；具体新定理或性能声明须逐项引用原始论文，不能以领域活跃度代替成果证明。**

### 7.2 可以保留的管理裁决

C1 保持 L3 与不重开正式教程是相容的：前者有 Tarski 的元数学依据，后者有 Euclid、Hilbert、Hartshorne、Greenberg、Coxeter 等正典和教材体系作为管理依据。但二者不能互相替代证明。

本包建议保留“C1＝L3”，同时给登记册加一条醒目边注：**“L3 是对一阶初等几何的形式判定，不是对欧氏几何全部问题、全部现代专题或全部计算实践的 L4 裁决。”**

## 8. 后续补档候选（不属于教程施工）

- 对《几何原本》选定一种原文—Heath 英译—中译的卷次、命题编号对照表，避免不同版本的“卷”“命题”混引。
- 增补阿拉伯—波斯评注传统、中文译介史和《九章算术》刘徽注的专门书目，逐条区分原典、校勘和现代解释。
- 建立 Mohr—Mascheroni、Poncelet—Steiner、Gauss—Wantzel 的原始文献与版本导引，不在没有原文依据时追加优先权结论。
- 单列 Tarski 公理的不同版本、依赖关系和模型论差异；不得只抄一张公理表而不标出版本。
- 增补吴氏方法、Gröbner 基、面积法和实闭域算法的适用命题类型对照，并记录非退化条件的处理方式。
- 对开放问题单独建立带日期的状态卡；AI 或预印本声明须区分“已发表定理”“公开预印本”“形式化已核验”“社区仍在复核”。

## 9. 本轮测绘验收结论

- **对象边界已画出**：区分平面、立体、坐标方法、离散几何和一般曲线曲面。
- **学术史主线已覆盖**：从古典正典、算法割补和构造理论到现代公理化、非欧模型、元数学与机器证明。
- **L3 依据已定位**：Tarski 1948/1951、1959 及后续实闭域和几何元数学文献。
- **关键误区已拆开**：完备／范畴、可判定／高效、L3／L4、独立／不可判定、作图不可能／逻辑不可判定、吴氏方法／Gröbner 基。
- **开放问题未被抹除**：组合几何等问题族明确保留，并标出超出塔斯基语言或需另行测绘的原因。
- **本轮仍非教程**：没有展开公理证明、定理链条、方法训练或习题答案。

---

# English Version

## 0. Overview of the Territory

C1 cannot be covered by a secondary-school sequence of “constructions—congruence—similarity—circles.” At least three nested but distinct maps are required:

1. **Knowledge and methods**: classical synthetic geometry, measurement and dissection, ruler-and-compass construction, coordinates, vectors and complex numbers, isometries and similarities, inversion, geometric inequalities and solid geometry.
2. **Foundations and formalization**: Euclid's postulates and common notions, the Pasch–Hilbert reconstruction, Birkhoff's real-number-based postulates, Tarski's first-order system, and formal treatments of diagrammatic proof and proof assistants.
3. **Metamathematics and algorithms**: relative independence of the parallel postulate, models and relative consistency, completeness and decidability of real closed fields, quantifier elimination, Wu's method, Gröbner bases, the area method, machine-checkable proofs and AI assistance.

The project's “C1 = L3” concerns a specified formal theory in the third layer. The first layer continues to generate new problems, and the second contains multiple axiomatizations designed for different purposes. Compressing all three into “Euclidean geometry is finished” would misunderstand both mathematical history and Tarski's theorem.

## 1. Objects and Criteria

### 1.1 Boundary of the Objects in This Project

| Region | Typical objects or questions | Position relative to C1 |
|---|---|---|
| Neutral geometry | Incidence, betweenness, order and congruence of segments and angles without the parallel postulate | Foundation shared by Euclidean and hyperbolic geometry; used to explain independence |
| Euclidean plane | Parallels, similarity, Pythagorean relations, triangles, quadrilaterals, circles, area, constructions and transformations | Core of C1 |
| Euclidean solid geometry | Lines and planes, dihedral and polyhedral angles, polyhedra, volume and dissection | Core of C1; selected results lead to topology, convexity and algebra |
| Coordinates and vectors | Cartesian and affine coordinates, distance and inner products, linear transformations | Junction with C4 and linear algebra; registered as methods, not rebuilt as a textbook |
| Conics | Classical synthetic properties, foci and directrices, coordinate classification | Classical material may be registered; systematic analytic theory belongs to C4 and projective unification to a junction |
| General curves and surfaces | Arbitrary Jordan curves, curvature, geodesics and surface area | Usually beyond the project's elementary-tool criterion; assigned to analysis, topology or differential geometry |
| Discrete and combinatorial geometry | Unit distances, point–line incidences, coloring, tilings and convex bodies | Mostly cross-registered with B3+ or combinatorial geometry; location in the Euclidean plane does not automatically imply L3 |

“Taking place in Euclidean space” is not sufficient for inclusion under C1's logical closure. One must also ask whether the proposition is expressible in the specified first-order language and whether its proof uses tools admitted by the project's elementary criterion.

### 1.2 Four Senses of “Elementary”

- **Curricular elementary**: school or introductory university geometry that does not require calculus.
- **Euclidean construction and deduction**: the tradition of constructions, proportion and synthetic proof arising from the *Elements*.
- **Tarski's first-order elementary geometry**: a formal first-order geometry with points as basic objects and relations such as betweenness and equidistance. Here *elementary* is a logical term.
- **The charter's tool criterion**: no reliance on limits, topological axioms, infinite constructions beyond induction, or abstract algebraic structures as grounds of inference.

These notions overlap but are not interchangeable. Archimedes' method of exhaustion belongs to classical geometry yet reaches the project's limit boundary. Wantzel's impossibility proofs use algebra and do not become elementary proofs merely because their conclusions concern elementary constructions.

## 2. Chronology of Prior Work

| Period | Person or text | Contribution and position in C1 |
|---|---|---|
| c. 300 BCE | Euclid, *Elements* | Organized geometry through definitions, postulates, common notions and propositions. Books I–VI and XI–XIII are the main C1 corpus; other books must be assigned to C0, C2 or the prehistory of analysis |
| Third century BCE | Archimedes | Measurement of circles, parabolas, spheres and cylinders; dissection coexists with exhaustion, the latter marked as a junction with early analysis |
| c. 200 BCE | Apollonius, *Conics* | A systematic advance in the synthetic theory of conics, principally crossing into C4 and projective geometry |
| Fourth century CE | Pappus, *Collection* | Preserved and extended Greek synthetic geometry, loci and construction problems; an important source for later projective and analytic ideas |
| Compiled across the Han period; commentary in 263 | *Nine Chapters on the Mathematical Art*, Liu Hui | Chapters on fields, volumes and right triangles formed an algorithmic and dissection tradition; circle division and related material require a separate infinite-approximation boundary |
| Ninth–fourteenth centuries | Arabic and Persian translation, commentary and research | Transmission and extension of Greek geometry, including constructions and work on the parallel postulate by figures such as Thabit, Ibn al-Haytham, Khayyam and al-Tusi |
| Twelfth century onward | Latin transmission and European commentary | The *Elements* became a shared text for education and foundational research, with increasingly complex textual and propositional history |
| 1607; 1857 | Ricci–Xu Guangqi; Wylie–Li Shanlan | Chinese translation and continuation of the *Elements*, directly connecting Greek deductive writing with Chinese mathematical scholarship |
| 1637 | Descartes, *La Géométrie* | Coordinates and algebra transformed problem solving and supplied the translation bridge later used by C4, real-algebraic decision and mechanical proving |
| 1672; 1797 | Mohr; Mascheroni | The possibility of performing classical ruler-and-compass constructions with compass alone, later called the Mohr–Mascheroni theorem |
| 1733 | Saccheri | His attempted reductio investigation of the parallel postulate systematically developed hyperbolic-type consequences and became a precursor of non-Euclidean geometry |
| Eighteenth–nineteenth centuries | Euler, researchers continuing the Ceva tradition, Feuerbach, Brocard, Lemoine and others | Triangle centers, concurrence and collinearity, the nine-point circle, radical axes and special configurations formed a modern elementary-geometry corpus; individual attributions require primary-source checks |
| 1796; 1801 | Gauss | Construction of the regular heptadecagon and Section VII of the *Disquisitiones*, transforming polygon construction into cyclotomic algebra |
| 1822; 1833 | Poncelet; Steiner | Constructions by straightedge with one fixed circle, demonstrating equivalence under carefully restricted tools |
| 1829; 1832 | Lobachevsky; Bolyai | Independent publication of systematic hyperbolic geometry; the fifth postulate could no longer be assumed derivable from the remaining postulates |
| 1837 | Wantzel | Proved the impossibility of duplicating the cube and trisecting a general angle by ruler and compass and supplied the classical algebraic criterion for constructible regular polygons |
| 1868; around 1871 | Beltrami; Klein | Models of hyperbolic geometry within a Euclidean setting established relative consistency and a model-theoretic perspective |
| 1872 | Klein's Erlangen Program | Compared geometries through transformation groups and their invariants, supplying a framework for modern classification |
| 1882 | Pasch | Turned implicit intuitions of order and plane separation into axioms, directly preparing Hilbert's reconstruction |
| 1882 | Lindemann | Proved π transcendental and thereby settled classical quadrature of the circle; the proof belongs to a higher junction |
| 1899 | Hilbert, *Foundations of Geometry* | Rebuilt geometry through incidence, order, congruence, parallels and continuity and studied independence through models |
| 1900–1901 | Hilbert's third problem; Dehn | Dehn's invariant showed that polyhedra of equal volume need not be equidecomposable, blocking a direct transfer of planar area theory to solid volume |
| 1904; 1908 | Veblen; Pieri | Alternative axiom systems and primitive notions demonstrated that there is no single mandatory formalization of geometric foundations |
| 1932 | Birkhoff | A concise scale-and-protractor system for plane geometry, useful for metric instruction but metamathematically different from Tarski's system |
| 1948; 1951 | Tarski | The RAND report and revised *A Decision Method for Elementary Algebra and Geometry*, obtaining a geometric decision method through the elementary theory of real numbers |
| 1959 | Tarski | *What Is Elementary Geometry?* specified the first-order language, axioms and continuity schema, providing the direct source for C1's logical closure |
| 1975 | Collins | Cylindrical algebraic decomposition advanced quantifier elimination for real closed fields and became central to algorithmic real algebra |
| 1977; 1978 | Wu Wen-Tsun | Chinese and English papers established a new route for mechanical proving in elementary geometry, emphasizing the computation of nontrivial theorems |
| 1983 | Schwabhäuser–Szmielew–Tarski | *Metamathematische Methoden in der Geometrie* synthesized Tarski-style geometry and its metamathematics |
| 1984; 1986; 1994 | Wu Wen-Tsun | A Chinese monograph, English survey and English monograph systematized characteristic-set and triangularization methods; these are not simply Gröbner bases under another name |
| 1988; 1994 | Chou; Chou–Gao–Zhang | A monograph on Wu's method and readable machine proofs such as the area method moved beyond truth verification toward inspectable derivations |
| 2009 | Avigad–Dean–Mumma | A formal system for diagrams, constructions and inference in the *Elements* advanced the analysis of Euclidean proof itself |
| 2019 | Beeson–Narboux–Wiedijk | Computer proof-checking of Book I exposed implicit gaps and recorded corrections while retaining close contact with Euclid's proofs |
| 2024 | Trinh et al., AlphaGeometry | Neuro-symbolic solving of olympiad geometry became a prominent junction. It is a solver for a restricted problem distribution, not a universal completeness theorem |

## 3. Map of Core Results

### 3.1 The Classical Canon, Measurement and Synthetic Methods

- **Allocation of the books of the *Elements***: Books I–IV and VI form the planar core; Book V supplies the structural theory of proportion; Books XI–XIII enter solid geometry. Books VII–IX principally belong to C0, Book X meets incommensurability and the algebraic boundary, and Book XII's exhaustion method belongs to the prehistory of analysis. The thirteen books cannot all be labeled C1 without distinction.
- **Neutral geometry**: results independent of the fifth postulate can hold in both Euclidean and hyperbolic settings. SAS and SSS congruence, exterior-angle relations, order and separation should be registered separately from similarity and angle results that depend on parallels.
- **Parallels and similarity**: Playfair's formulation, corresponding angles, intercept ratios, Thales-type proportionality, the Pythagorean theorem and area relations form the Euclidean backbone. Different textbooks may choose different logical orders; no single pedagogical sequence is the unique canon.
- **Circles and loci**: diameters and chords, tangents, inscribed and tangent–chord angles, power of a point, radical axes, Miquel-type configurations and inversion form an interconnected method group. They are organizational nodes of synthetic geometry, not isolated “secondary results.”
- **The Chinese algorithmic and dissection tradition**: the field, volume and right-triangle chapters of the *Nine Chapters*, together with Liu Hui's commentary, develop area and volume computation, right-triangle measurement and complementary dissection. They should first be understood through their own algorithms, models and justifications, not merely as a checklist of alleged anticipations of European theorems.
- **Solids and dissection**: the Wallace–Bolyai–Gerwien equidecomposition theory for polygons contrasts sharply with Dehn's negative solution of Hilbert's third problem. Area and volume cannot be treated by exactly the same elementary dissection intuition.

### 3.2 Ruler-and-Compass Constructions and Impossibility

| Problem family | Prior result | Boundary significance |
|---|---|---|
| Basic constructions | Euclid made procedures such as copying segments, erecting perpendiculars, bisecting angles and constructing parallels into propositions | Construction itself is an object of proof, not merely a drawing instruction |
| Tool substitution | Mohr–Mascheroni concerns obtaining classically constructible points by compass alone; Poncelet–Steiner concerns straightedge constructions with a fixed circle and its center | Fewer tools do not automatically mean a weaker theory; the permitted points, lines and circles must be specified exactly |
| Regular polygons | Gauss supplied the heptadecagon and a broad positive class; Wantzel completed the classical necessary condition | Junction with cyclotomic fields, algebraic degrees and Galois theory |
| Duplication of the cube and general angle trisection | Wantzel proved both impossible under standard ruler-and-compass rules in 1837 | A limitation on constructions, not logical undecidability; special trisectable angles do not contradict the general result |
| Quadrature of the circle | Lindemann's 1882 proof that π is transcendental rules out the construction | The conclusion belongs to classical construction history; its proof uses transcendental number theory |
| Approximation and other instruments | Approximate trisections, other curves, neusis or marked straightedges can exceed standard ruler-and-compass power | Any changed rule must be made explicit; such methods do not “refute Wantzel” |

### 3.3 Axiomatization, Models and Independence

- **Euclid's historical stature coexists with logical gaps**: the *Elements* is a model of deductive organization, but modern analysis identifies implicit appeals to diagrams, order, superposition and continuity. Identifying these gaps does not diminish Euclid's achievement; it describes the difference from a modern formal system.
- **The Pasch–Hilbert route**: betweenness and the separation of a plane by a line become inferential structures rather than unexamined pictures. Hilbert also used contrasting models to investigate dependencies among axioms.
- **Independence of the parallel postulate**: Lobachevsky–Bolyai hyperbolic geometry and the Beltrami–Klein models supplied evidence that the fifth postulate is independent of neutral geometry. The precise conclusion is that it cannot be derived from the remaining neutral axioms, not that Euclidean geometry is incomplete.
- **Different strengths of continuity**: Hilbert-style full continuity or completeness assumptions are not Tarski's first-order continuity schema. The former track the standard real geometry more closely; the latter deliberately remains within first-order decidability.
- **Complete but not categorical**: the standard reals are not the only real closed field. First-order completeness does not imply that all models are isomorphic, so Tarski's axioms should not be said to determine the usual Euclidean plane uniquely up to isomorphism.

### 3.4 Coordinates, Transformations and the Classical Problem Corpus

- **Coordinatization**: points become coordinates, while length and angle relations become equations or inequalities. This is simultaneously a foundation of C4 and the technical bridge to Tarski-style decision and computational-algebraic proving.
- **Isometries and similarities**: translations, rotations, reflections, homotheties and spiral similarities organize otherwise isolated auxiliary constructions. Klein's program further treats geometry as the theory of invariants under group actions.
- **Inversion and complex numbers**: inversion places lines and circles within one transformation framework, while complex numbers and Möbius transformations provide compact algebraic expressions. Complex analysis and projective geometry remain junction zones.
- **Triangles and modern elementary geometry**: Ceva–Menelaus concurrence and collinearity, the Euler line, nine-point circle, Feuerbach's theorem, and Brocard and Lemoine geometry generated a continuing specialist literature. Modern triangle geometry remains a B3+ candidate; C1's logical closure does not imply its taxonomic closure.
- **Geometric inequalities**: the triangle inequality, Euler's inequality, Weitzenböck's inequality and the Erdős–Mordell inequality connect synthetic geometry, algebraic inequalities and optimization. General isoperimetric problems for arbitrary curves cross into variational, measure-theoretic or convex-analytic territory.

### 3.5 Tarski's Decision Result and Real-Algebraic Structure

The technical chain can be summarized as:

> a geometric configuration of fixed dimension → coordinates and polynomial relations → a first-order formula over a real closed field → quantifier elimination and decision.

The point is not that “every geometry exercise can be handed to a computer,” but four precise claims:

1. **The formal scope is explicit**: points, lines, circles and their real-algebraic relations can be represented in coordinates of fixed dimension. Arbitrary functions, arbitrary point sets and integer quantification are not automatically included.
2. **The theory is complete**: for every first-order sentence of the theory, either it or its negation is provable. No sentence is left formally undecided by that theory.
3. **A decision algorithm exists**: Tarski supplied the original method. Cylindrical algebraic decomposition, virtual substitution and later algorithms in real algebraic geometry developed alternative routes.
4. **Complexity remains a research problem**: general decision can be extremely expensive, and the output need not be a proof that a human wishes to read. Logical closure and practical mechanization are separate dimensions.

### 3.6 Mechanical Proving, Readable Proofs and Formalization

| Route | Principal input and output | Strength | Qualification that must be retained |
|---|---|---|---|
| Wu–Ritt characteristic sets | Convert a configuration to polynomial systems, triangularize, pseudo-divide and inspect the remainder of the conclusion | Effective for many constructive equality theorems and capable of exposing nondegeneracy conditions | Not a universal substitute for every statement involving order, inequalities or arbitrary configurations; branches and degenerate cases require treatment |
| Gröbner bases | Place hypotheses and conclusions in polynomial ideals and ideal-membership relations | Mature computational-algebraic theory for ideal operations and elimination | Real feasibility, nondegeneracy and geometric semantics require additional treatment; not the same algorithm as Wu's method |
| Real-closed-field quantifier elimination | Handles polynomial equations, inequalities and quantifiers | General in theory and directly supports decidability | Computational cost and output size can be high |
| Area, full-angle and related methods | Use geometric quantities and elimination rules to generate proofs | Can produce short, readable and geometrically meaningful derivations | Their configuration languages have specific scopes; they do not automatically cover every real-closed-field sentence |
| Dynamic geometry | Numerical construction, dragging, measurement and conjecture generation | Excellent for instruction and exploration | Numerical agreement is not a general proof |
| Formalization and proof assistants | Check definitions, derivations and theorems in an explicit logic | Highly auditable and capable of exposing implicit gaps in historical and human proofs | Formalization is expensive; kernel verification does not itself prove that the informal problem was translated correctly |
| Neuro-symbolic and AI solvers | Generate auxiliary constructions and proofs within particular representations and training/search mechanisms | Strong performance on some olympiad problems | Not a completeness theorem; outputs still require symbolic or human verification, and benchmark performance is not a correctness proof |

## 4. Comparison of Representative Axiomatic and Formal Systems

| System | Primitive structure and treatment of continuity | Metamathematical status | Question it is best suited to answer |
|---|---|---|---|
| Euclid's *Elements* | Definitions, postulates, common notions, diagrams and constructions; continuity often carried by intuition or particular arguments | Not a complete formal system in the modern sense | How classical proofs, constructions and propositions are organized |
| Pasch–Hilbert tradition | Groups of incidence, order, congruence, parallel and continuity axioms; models investigate independence | Suitable for foundations and models; full-continuity versions are not the same as Tarski's decidable first-order theory | Which axioms recover the usual Euclidean plane and how they depend on one another |
| Pieri／Veblen and others | Alternative primitive notions and axiomatic organization | Demonstrates equivalent formalizations and different conceptual bases | Which notions are definable and which are best taken as primitive |
| Birkhoff 1932 | Real-number scales, angle measurement and metric relations | Concise and pedagogically effective, but builds real-number machinery directly into the postulates | How to establish metric geometry rapidly from few postulates |
| Tarski 1959 | Usually one sort of points, primitive betweenness and equidistance, and a first-order continuity schema | Complete and decidable for first-order elementary geometry of fixed dimension; not categorical | Where the logical closure boundary of first-order elementary geometry lies |
| Coordinate theory of real closed fields | Ordered-field language, real closure and quantifier elimination | Complete and decidable; the algebraic support of Tarski's result | Which geometric sentences translate into real-algebraic sentences and admit algorithmic decision |
| Avigad–Dean–Mumma's E | Explicit modeling of diagrams, constructions, regions and inference | Analyzes the proof structure of the *Elements*, rather than offering the same axiom list as Tarski | How Euclidean diagrammatic reasoning can be represented faithfully and rigorously |

## 5. Problem-Status Map: Five Columns Instead of “Closed”

| Status | Representative problem | Correct conclusion |
|---|---|---|
| Decidable within the first-order theory | A geometric sentence of fixed dimension expressible in coordinates over a real closed field | Tarski supplies a general decision method; completeness and decidability belong to that theory |
| Independent of a weaker theory | The fifth postulate relative to neutral geometry | Hyperbolic models show that it is not derivable from neutral axioms; this is compatible with completeness of the full Euclidean first-order theory |
| Impossible under specified construction rules | Duplication of the cube, general angle trisection and quadrature of the circle | Wantzel, Lindemann and others provide negative results; construction impossibility is not logical undecidability |
| Open and requiring a separate survey | The Hadwiger–Nelson plane-coloring problem, the growth problem for Erdős unit distances and related families | These remain open problem families at this snapshot. Numerical bounds require dated verification; their principal home is combinatorial or discrete geometry, and C1's L3 does not solve them |
| Beyond the first-order language or elementary tools | Colorings by arbitrary sets of reals, statements about arbitrary curves, infinite families with integer quantification, and differential-geometric assertions | These require set theory, combinatorics, analysis, topology or other frameworks and cannot be forced into Tarski's decision procedure |

The open-problem column makes the central distinction explicit: **decidability of a first-order elementary theory of Euclidean geometry is not the solution of every problem expressible using Euclidean space.** For newly announced 2026 preprints or AI-generated claims awaiting broad review, this package records their existence without using them to rewrite the open status or exact bounds of classical problems.

## 6. Junction Zones

| Junction | Bridge from C1 | Why it cannot simply be absorbed |
|---|---|---|
| C0 elementary arithmetic | Books VII–IX of the *Elements*, integer-sided configurations and arithmetical conditions for constructibility | Arithmetical and geometrical metamathematics concern different formal theories |
| C2 elementary algebra | Coordinates, equations, constructible numbers, polynomial ideals and real closed fields | Abstract field theory and Galois theory exceed elementary proof tools while supplying impossibility proofs for constructions |
| C3 trigonometry | Angle measure, triangle solving and trigonometric formulations of geometric theorems | Systematic identities and function theory have a separate home; not every statement containing trigonometric functions automatically becomes real-algebraic |
| C4 plane analytic geometry | Coordinates, loci, conics and transformations | C4's pedagogical canon differs from C1's synthetic, axiomatic and metamathematical tasks |
| B3+ modern triangle geometry | Special points, lines and circles, triangle centers and modern synthetic problems | Its taxonomy and specialist history have not been surveyed here; L3 does not imply L1 |
| B3+ combinatorial geometry | Unit distances, incidences, coloring, tilings and convex bodies | Numerous open problems and infinite families often exceed a single first-order sentence |
| Non-Euclidean and projective geometry | The parallel postulate, models, transformation groups and the unification of conics | These are parallel theories or broader frameworks, not mere appendices to Euclidean geometry |
| Real algebraic and computational algebraic geometry | Semialgebraic sets, quantifier elimination, cylindrical algebraic decomposition, characteristic sets and Gröbner bases | They require specialist algebra and algorithms and supply higher tools for proof and application |
| Formalization and automated reasoning | Diagrammatic formal systems, proof assistants, automated construction and symbolic verification | Their focus is checkability and implementation, not the invention of a new geometric axiom system |
| Topology, analysis and differential geometry | Continuity, general curves and surfaces, curvature, isoperimetric and geodesic problems | Their objects and instruments exceed the project's elementary criterion |

## 7. Corrections and Reservations Concerning the Old Registry

### 7.1 Wording That Requires Qualification

- Replace the unqualified “Tarski (1948/1951) proved elementary geometry complete and decidable” with: **Tarski's 1948 report and 1951 revised edition gave a decision method for elementary algebra and geometry; for elementary geometry of fixed dimension in an explicit first-order language, the theory connects with real closed fields and is complete and decidable.**
- Separate any conflation of Wu's method with Gröbner bases: **Wu's method centers on Ritt characteristic sets, triangularization and pseudo-division; Gröbner bases form a distinct but comparable computational-algebraic route.**
- Replace the broad claim that “this route continues to produce new theorems” with a verifiable layered statement: **mechanical proving, formalization and AI-assisted geometry continue to develop, but each claimed new theorem or performance result must be cited individually; field activity is not itself evidence for a particular theorem.**

### 7.2 The Management Decision That Can Be Retained

Retaining C1 at L3 and declining to rebuild the formal textbook are compatible. The former rests on Tarski's metamathematics; the latter has the canonical and pedagogical corpus of Euclid, Hilbert, Hartshorne, Greenberg, Coxeter and others as a management basis. Neither claim substitutes for evidence for the other.

The package recommends retaining “C1 = L3” while adding a prominent registry note: **“L3 is a formal adjudication of first-order elementary geometry, not an L4 adjudication of every problem, modern specialization or computational practice in Euclidean geometry.”**

## 8. Optional Future Archival Additions

- Prepare a book-and-proposition concordance for a selected Greek text, Heath translation and Chinese translation of the *Elements*, preventing incompatible numbering schemes from being mixed.
- Expand the bibliography on Arabic and Persian commentary, Chinese transmission, and the *Nine Chapters* with Liu Hui's commentary, separating primary texts, critical editions and modern interpretations.
- Build primary-source and edition guides for Mohr–Mascheroni, Poncelet–Steiner and Gauss–Wantzel without adding priority claims unsupported by the original texts.
- Compare versions of Tarski's axioms, their dependencies and their model-theoretic differences; never copy an axiom list without identifying its version.
- Add a comparison of the statement types handled by Wu's method, Gröbner bases, the area method and real-closed-field algorithms, including treatments of nondegeneracy.
- Maintain dated status cards for open problems, distinguishing peer-reviewed theorems, public preprints, formally checked claims and results still undergoing community review.

## 9. Acceptance Conclusion for This Survey

- **Object boundaries are drawn**: plane and solid geometry, coordinate methods, discrete geometry and general curves and surfaces are distinguished.
- **The principal historical traditions are covered**: the classical canon, algorithmic dissection, constructions, modern axiomatization, non-Euclidean models, metamathematics and mechanical proving.
- **The source of L3 is located**: Tarski 1948/1951 and 1959, followed by work on real closed fields and the metamathematics of geometry.
- **The central confusions are separated**: complete/categorical, decidable/efficient, L3/L4, independent/undecidable, construction-impossible/logically undecidable, and Wu's method/Gröbner bases.
- **Open problems are not erased**: relevant problem families remain visible, with reasons why they exceed Tarski's language or require a separate survey.
- **This is not a textbook**: no axiomatic derivations, theorem sequence, method training or exercise solutions are constructed in this round.
