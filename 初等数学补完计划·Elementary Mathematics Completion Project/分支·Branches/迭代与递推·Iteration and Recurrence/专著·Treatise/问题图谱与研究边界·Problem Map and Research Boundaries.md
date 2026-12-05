# 问题图谱与研究边界·Problem Map and Research Boundaries

## 中文版

### 0. 本轮对象、接口与证据纪律

本章是 B2《迭代与递推》第 8 轮正文。它把前七章已经建立的有限函数图、周期检测、精确递推、状态化和八坐标谱系，转化为可审查的**问题**登记。一个映射本身不是复杂度问题；一个固定有限轨道也没有渐近复杂度。只有写清对象、判定或求值谓词、输入编码和参数族之后，算法成员资格、困难性、不可判定性、形式系统内不可证性与开放状态才有可比较的意义。

本章承接[《迭代谱系与分类》](迭代谱系与分类·Iteration%20Taxonomy%20and%20Classification.md)的 I24、I25：I24 的 Conway 待核陈述在本章 P04—P05 中解决；I25 的原始 Collatz 延后项在 P11—P12 中登记。旧章保持冻结，本章不反向改写旧行。文献证据和实际核读版本见[《专著与原始文献》](../专著与原始文献·Monographs%20and%20Primary%20Sources.md) v0.8；有限复算只记录在[《问题图谱独立验算》](../验证·Verification/问题图谱独立验算·Problem%20Map%20Independent%20Checks.py)及其验证记录实际执行的范围内。

使用以下状态词。它们可以并列，但不能互相吞并：

| 状态 | 精确含义 |
|---|---|
| `PROVED` | 本章在明示模型和假设下给出一般证明；有限示例不是证明主体 |
| `COMPLEXITY_KNOWN` | 只表示已证明的算法成员资格或成本上界；若不另证困难性，不得读成完备性或最优性 |
| `FINITE_COMPUTED local` | 本轮程序在有限、精确、明确列出的范围内独立复算 |
| `FINITE_COMPUTED external` | 外部论文报告的大型有限计算；本轮没有重现其全部机器工作 |
| `EXTERNAL_THEOREM` | 外部来源中的定理或标准归约定理；登记精确对象、所用版本和未复证部分 |
| `UNDECIDABLE` | 不存在判定该精确问题的全算法；不是“尚未找到算法” |
| `PA_UNPROVABLE` | 指定算术命题不能由 PA 证明；不是无形式系统的“不可证明” |
| `OPEN_AS_OF 2026-12-05` | 按本日检索仍未找到经可靠渠道确认的完整解答；不是永远不可解 |
| `PREPRINT_CLAIM` | 预印本作者的主张或计划；不自动升级为同行评审定论或已完成计算 |
| `NOT_CHECKED` | 本轮未核该外部主张；不得用来填补证明缺口 |

一般证明、精确有限计算、浮点实验、外部计算机辅助证明、预印本主张和开放状态分账保存。本章没有浮点轨道实验，也不把截断轨道、图示或程序输出升级为全称定理。

### 1. 七字段问题总表

下表每行都包含：对象与规则、精确问题、输入编码、推广方式、证据状态、核查日期、不可推出项。`Pxx` 是问题单元编号，不是难度排名。除特别说明外，整数采用二进制编码，有理数采用互质整数对编码，有限列表长度计入输入长度。

| 编号 | 对象与规则 | 精确问题 | 输入编码 | 推广方式 | 证据状态 | 核查日期 | 不可推出项 |
|---|---|---|---|---|---|---|---|
| P01 | 显式有限函数图：给出 \(N\) 个顶点的后继函数 \(F\)，每点出度为 1 | 求 \(F^k(s)\)，判定是否到达 \(t\)，求首次重复的尾长与周期 \((\mu,\lambda)\) | 后继数组、顶点编号、\(k\) 的二进制；输入族随 \(N\) 变化 | 改变起点、目标、步数与图；也可改用 Floyd 的常数状态空间实现 | `PROVED`＋`COMPLEXITY_KNOWN`＋`FINITE_COMPUTED local` | 2026-12-05 | 固定一张图没有渐近复杂度；有限轨道不证明无限映射终止 |
| P02 | 紧凑有限函数图：布尔电路 \(C:\{0,1\}^m\to\{0,1\}^m\) 定义后继 | 判定从 \(x\) 是否可达 \(y\) | 电路本身和 \(x,y\)；状态数 \(2^m\) 不写开 | 改变电路、状态位数和端点 | `PROVED`＋`COMPLEXITY_KNOWN`，只证 PSPACE 成员资格 | 2026-12-05 | 成员资格不推出 PSPACE 困难或完备；指数状态数不推出不可判定 |
| P03 | 整数齐次线性递推 \(x_{n+1}=Ax_n\)；另登记模 \(m\) 剩余问题 | 求精确 \(x_n\)，或求 \(x_n\bmod m\) | 矩阵、初值、\(n\) 的二进制；剩余问题另给 \(m\) | 变阶、变维、非自治加权伸缩；但每项都须重列编码 | `PROVED`＋`COMPLEXITY_KNOWN`＋`FINITE_COMPUTED local` | 2026-12-05 | \(O(\log n)\) 次环运算不等于输出精确大整数的多项式比特时间；模周期不等于整数周期 |
| P04 | Conway 的整数分段有理仿射映射；核心子类为 \(g(n)=a_in\)，其中 \(a_i\) 按剩余类周期出现 | 给定此类 \(g\) 和 \(n\)，判定是否存在 \(k\ge1\) 使 \(g^k(n)=1\) | \(P\)、有理系数、\(n\)；映射是输入的一部分 | 可允许仿射常数项；也可固定 \(g\) 改问其他目标集 | `EXTERNAL_THEOREM`＋`UNDECIDABLE` | 2026-12-05 | 不推出原始 Collatz 不可判定，也不推出每个固定 \(g\) 的到 1 问题不可判定 |
| P05 | 由 Conway 主定理对选定部分可计算 \(f\) 构造一个固定 \(g\) | 判定 \(n\) 是否使某条从 \(2^n\) 出发的轨道首次到达 2 的幂 | 固定 \(g\) 不输入；只输入 \(n\)；目标集为 \(\{2^j:j\ge0\}\) | 改变 \(f\)、起点编码或目标集就成为另一个谓词 | `PROVED`，以外部主定理和不可判定定义域为归约前提 | 2026-12-05 | 这是固定映射的“2 的幂”谓词，不是 Conway 推论的逐字复制，更不是原始 Collatz 的到 1 谓词 |
| P06 | FRACTRAN：正整数状态依序乘首个使其仍为整数的正有理分数；无可用分数则停机 | 有界 \(T\) 步内是否停机；以及无界是否最终停机 | 有序分数列表、初始正整数；有界问题另给 \(T\) | 固定通用程序与输入，或把程序和输入都作为变量 | `PROVED`（有界与模拟构造）＋`EXTERNAL_THEOREM`＋`UNDECIDABLE`（无界） | 2026-12-05 | 有界可判定不矛盾于无界不可判定；通用性不转移到原始 Collatz |
| P07 | Goodstein 序列：遗传进制表示中把底数 \(b\) 换为 \(b+1\)，再减 1 | 每个给定初值和初始底数的序列是否最终到 0 | 初值、初始底数；全称定理另有量词 | 改变初值、底数或遗传记号规则，须重证对应终止性 | `EXTERNAL_THEOREM`＋本章序数下降证明纲要 | 2026-12-05 | 前若干项增长不反驳终止；序数证明不是 PA 内可证性的证明 |
| P08 | P07 中 Goodstein 终止命题的指定算术化：先固定初始底数 2，从任意 \(n>1\) 开始的推广另列 | PA 是否能证明 \(\forall m\,\exists k\,(m_k=0)\) 及其明示的推广 | 理论固定为 PA；命题经算术编码表达 | 可改理论为 \(I\Sigma_r\) 或更强理论，但结论须另核 | `EXTERNAL_THEOREM`＋`PA_UNPROVABLE`，以 PA 一致性为元理论前提 | 2026-12-05 | 不推出 Goodstein 命题为假，不推出 ZFC 不可证，也不等于 Gödel 句或 Paris–Harrington 命题 |
| P09 | 有效公理化且能解释足够算术的形式理论 \(T\)；采用 Gödel–Rosser 句法版本 | \(T\) 是否同时一致且完备 | 理论的可行公理与证明关系；不是把全部真算术当作无编码公理集 | 原 Gödel 版本可用更强的 \(\omega\)-一致性假设；Rosser 版本用一致性 | `EXTERNAL_THEOREM` | 2026-12-05 | 不推出每个具体命题都不可证，不推出算法不可判定，也不自动提供 Collatz 的独立句 |
| P10 | Paris–Harrington 1977 的有限组合命题 | 该命题与 PA 的可证性关系，而非 Goodstein 序列的数值行为 | 使用原文的有限组合编码；本章不擅自改写成 Goodstein 编码 | 作为另一项 PA 不可证结果单列 | `EXTERNAL_THEOREM`，本轮只核书目与独立归属 | 2026-12-05 | 不与 Goodstein、Gödel 不完备或原始 Collatz 合并；未核原文证明细节 |
| P11 | 原始正整数 Collatz 映射 \(C(n)=n/2\)（偶数），\(C(n)=3n+1\)（奇数） | 是否对所有 \(n\ge1\) 存在 \(k\ge0\) 使 \(C^k(n)=1\)；另登记有限范围验证 | 单个 \(n\) 用二进制；全称问题不以一个有限表为完整输入 | 可研究到 1 集合的可判定性、部分密度与有限上界，但均须分账 | `OPEN_AS_OF 2026-12-05`＋`FINITE_COMPUTED external`＋`FINITE_COMPUTED local`＋`PREPRINT_CLAIM` | 2026-12-05 | \(n<2^{71}\) 不含端点且不是全称证明；2026 预印本的 \(2^{75}\)、\(2^{77}\) 是计划而非完成记录 |
| P12 | 原始 Collatz 轨道的最小值与对数密度意义下的“几乎所有” | Tao 定理究竟证明了哪类部分下降结论 | 任意趋于无穷的阈值函数及自然数参数；采用论文的轨道最小值定义 | 改变密度、阈值或映射会产生新命题 | `EXTERNAL_THEOREM`，本轮核出版记录与摘要级精确陈述 | 2026-12-05 | “几乎所有”不推出“所有”；部分下降不推出最终到 1，也不提供单个起点的停机证书 |

### 2. 编码先行：固定实例、参数族与两种成本

**命题 D8-P1（复杂度陈述的四项前提）。** 一个可审查的渐近复杂度陈述必须同时指定：（i）随参数变化的输入族；（ii）判定、求值或搜索问题的精确输出；（iii）有限字符串编码及其长度；（iv）成本模型。固定有限实例只有有限工作量的记录，没有由该实例自身产生的渐近复杂度。

**证明。** 若输入族只有一个固定字符串，则其长度和所有合法输出都被常数界定；把该实例的解答硬编码进算法只改变常数，不能定义随输入长度增长的阶。若省略输出谓词，则“到达 1”“到达任意 2 的幂”和“首次到达 2 的幂”可以被误认为同一问题。若省略编码，显式列出 \(N\) 个状态与用 \(m=\log_2N\) 位电路隐式表示状态具有不同输入长度。若省略成本模型，一次任意精度乘法、一次模乘法和一次电路求值也不能被无说明地视作同一比特成本。故四项缺一不可。∎

本章同时保留两本账：**结构成本**统计函数求值、矩阵环运算或递归层数；**比特成本**还计输入长度、中间整数长度和输出长度。前者可以揭示算法结构，后者才能支撑图灵模型式的多项式时间陈述。下界的缺失也要明示：写“属于 PSPACE”不等于写“PSPACE 完备”，写“\(O(\log n)\) 次矩阵乘法”也不等于“精确输出具有 \(\operatorname{poly}(\log n)\) 比特”。

### 3. 显式有限函数图：求值、可达与周期

设 \(V=\{0,\ldots,N-1\}\)，后继数组直接给出 \(F:V\to V\)。从 \(s\) 出发记 \(x_i=F^i(s)\)。首次重复给出唯一分解

\[
x_0,\ldots,x_{\mu-1},\qquad
x_{\mu+j}=x_{\mu+(j\bmod\lambda)}\quad(j\ge0),
\]

其中 \(\mu\ge0\) 是尾长，\(\lambda\ge1\) 是最小周期，且 \(\mu+\lambda\le N\)。

**命题 D8-P2（显式有限核心的可判定性与成本）。** 在后继查询和顶点数组操作单位成本的模型中：

1. 判定从 \(s\) 是否到达 \(t\) 可在 \(O(N)\) 次后继查询内完成；
2. 求 \((\mu,\lambda)\) 可在 \(O(N)\) 次后继查询、\(O(N)\) 个顶点槽位内完成；Floyd 方案另以 \(O(\mu+\lambda)\) 次查询和常数个顶点状态实现同一正确性目标；
3. 给定二进制 \(k\)，求 \(F^k(s)\) 可用 \(O(\min(k,N)+1)\) 次后继查询：若 \(k\) 小则直接迭代，若跨越首次重复则用 \(F^k(s)=x_{\mu+((k-\mu)\bmod\lambda)}\)；
4. 因而这些问题都可判定，且在通常的显式数组编码下有多项式比特成本实现。

**证明。** 若目标在首次重复前出现，逐项扫描给出“是”；否则首个重复后轨道只重复已见状态，故永远不能再出现新目标，算法回答“否”。首次重复最迟在 \(N+1\) 项内出现，因为 \(N\) 个顶点不能产生更长的两两不同前缀。用长度为 \(N\) 的首次下标数组记录最早位置，首个冲突的最早位置给出 \(\mu\)，当前下标与它之差给出 \(\lambda\)；最小性来自这是首次冲突。对大的 \(k\)，由 \(k\ge\mu\) 及周期定义即得所述下标公式。Floyd 的正确性已在前章以相遇同余和第二阶段回扫证明，这里只调用其成本接口。最后，顶点编号和数组下标均为 \(O(\log N)\) 位，首次重复前只处理多项式多个这种对象，故可给出多项式比特实现；这不是紧凑电路输入的复杂度结论。∎

有限可判定性的本质是**重复证书同时封闭了无限后缀**。一旦回到已见状态，未来完全确定；这与无限状态系统“未重复便继续、但无法凭有限前缀宣布永不重复”形成根本差别。

### 4. 紧凑函数图：指数状态数与多项式空间

现在把后继函数改为输入电路 \(C:\{0,1\}^m\to\{0,1\}^m\)。合法输入不附长为 \(2^m\) 的后继表；电路规模 \(L\) 可以远小于状态数。定义 \(\mathsf{PATH}(u,v,i)\) 为“存在长度不超过 \(2^i\) 的 \(C\)-轨道从 \(u\) 到 \(v\)”。递归规则为

\[
\mathsf{PATH}(u,v,0)\iff (u=v\ \lor\ C(u)=v),
\]

\[
\mathsf{PATH}(u,v,i)\iff
\exists w\,\bigl(\mathsf{PATH}(u,w,i-1)\land\mathsf{PATH}(w,v,i-1)\bigr)
\quad(i\ge1).
\]

**命题 D8-P3（紧凑可达性的 PSPACE 上界，而非困难性断言）。** 给定多项式规模可求值的电路 \(C\)、\(m\) 位状态 \(x,y\)，判定 \(x\) 是否最终到达 \(y\) 属于 PSPACE。

**证明。** 若 \(y\) 可达，取一条不重复中间状态的最短轨道；其长度至多为 \(2^m-1\)，故 \(\mathsf{PATH}(x,y,m)\) 成立。反之，递归右端把两段长度至多 \(2^{i-1}\) 的轨道拼接起来，长度至多 \(2^i\)，所以 \(\mathsf{PATH}(x,y,m)\) 也蕴含可达。算法枚举中间状态 \(w\)，按上述规则深度优先复用空间。递归深度为 \(m\)，每层只保存常数个 \(m\) 位端点、一个枚举位置和常数控制位，总计 \(O(m^2)\) 位；底层的电路求值工作区另为电路输入规模的多项式。由于 \(m\) 不超过总输入长度，总空间为输入长度的多项式。算法可以极慢，但空间上界已经成立。∎

这里最易发生的本质错误是把“显式状态图有 \(2^m\) 个点”直接等同于“需要指数空间”。中点递归以时间换空间；反过来，多项式空间上界也绝不提供多项式时间或困难性结论。本章没有给出从已知 PSPACE 完备问题的归约，因此 P02 只登记成员资格。

### 5. 精确递推：二进制指标、环运算与输出长度

对固定维数 \(d\) 的整数线性递推，令 \(x_n\in\mathbb Z^d\)、\(A\in\mathbb Z^{d\times d}\)，并设 \(x_{n+1}=Ax_n\)。则 \(x_n=A^nx_0\)。二进制展开 \(n=\sum_{j=0}^r\varepsilon_j2^j\) 给出

\[
A^n=\prod_{j=0}^{r}(A^{2^j})^{\varepsilon_j},\qquad A^{2^{j+1}}=(A^{2^j})^2 .
\]

**命题 D8-P4（快速幂的两本成本账）。** 给定 \(A,x_0\) 和二进制 \(n\)：

1. 用朴素矩阵乘法计算 \(x_n\) 需要 \(O(d^3\log(n+1))\) 次整数环运算（加、减、乘），而不是逐次迭代所需的 \(n\) 次矩阵作用；
2. 若只求 \(x_n\bmod m\)，每步把矩阵和向量元素约化到 \(\{0,\ldots,m-1\}\)，则只需 \(O(d^3\log(n+1))\) 次模乘／模加，其比特时间为 \(d,\log(n+1)\) 及系数、模数输入长度的多项式；
3. 对精确整数输出，不能由第一项推出关于 \(\log n\) 的多项式总时间。即使 \(d=2\)，Fibonacci 递推的 \(F_n\) 也有 \(\Theta(n)\) 个二进制位，而 \(n\) 的输入长度只有 \(\Theta(\log n)\)。

**证明。** 平方—乘法沿二进制位至多执行常数轮矩阵平方和矩阵乘法；朴素三维循环给出每次 \(O(d^3)\) 个环运算，故得第一项。模问题中每次运算后立即约化，操作数始终只有 \(O(\log m)\) 位，输入系数首次读入和约化也是多项式成本，故得第二项。对 Fibonacci 数，Binet 公式中的主项给出 \(\log_2F_n=n\log_2\varphi+O(1)\)，其中 \(\varphi=(1+\sqrt5)/2\)；也可完全避免实数公式：由 \(F_{n+2}=F_{n+1}+F_n\ge2F_n\)，下界在 \(n=1,2\) 起作隔项归纳；由 \(F_{n+2}\le2F_{n+1}\)（即 \(F_n\le F_{n+1}\)），上界在 \(n=1\) 起逐项归纳。合起来得到 \(2^{\lfloor(n-1)/2\rfloor}\le F_n\le2^{n-1}\) 对所有 \(n\ge1\) 成立；需要时还可收紧常数。无论采用哪条路线，输出本身需要线性于 \(n\) 的位长，所以只读 \(\log n\) 位输入就宣称总时间多项式于 \(\log n\) 是不可能的。∎

本章程序用快速倍增与逐步递推交叉检查精确 Fibonacci 值，再用独立矩阵模幂检查大二进制指标的模剩余。模 \(m\) 的状态数有限，因此模轨道最终周期；但这只说明剩余序列，不说明未约化整数序列有界、重复或终止。非自治递推 \(x_{n+1}=a_nx_n+b_n\) 仍可用前章加权伸缩处理；一旦 \(a_n,b_n\) 也由紧凑程序生成，必须把它们自身的描述和求值成本写入 P03 的推广账，不能沿用固定矩阵的成本结论。

### 6. Conway 1972：原定理、原推论与固定映射推论

本章实际核读的是 Lagarias 主编 2010 年文集中的完整重印影像，重印页码为 219–222；1972 年会议录原页 49–52 只作书目记录。重印开头考虑

\[
g(n)=a_i n+b_i\qquad(n\equiv i\pmod P),
\]

其中有理数 \(a_i,b_i\) 被选择为使 \(g(n)\) 在定义域上总为整数。主定理强调即使所有 \(b_i=0\) 也有一般不可预测性；此时 \(g(n)/n=a_i\) 是周期有理值函数。

**外部主定理的精确登记。** 对任何部分可计算函数 \(f\)，存在上述周期有理比值型的 \(g\)，使得当 \(f(n)\) 有定义时，

\[
2^{f(n)}=g^k(2^n),
\]

其中 \(k\) 是使 \(g^k(2^n)\) 成为 2 的幂的最小正整数；该构造用于编码部分可计算性，而不是把任意轨道都变成 2 的幂。重印还明确解释“可计算”指 Minsky 程序可计算，等价于部分递归。

**外部推论的精确登记。** 不存在一个算法，在给定具有周期有理比值的 \(g\) 和给定数 \(n\) 后，总能判定是否存在 \(k\) 使 \(g^k(n)=1\)。这里 \(g\) 是输入的一部分，目标是 \(1\)。重印在推论中未另写 \(k\) 的下界；本章 P04 取 \(k\ge1\)，若改取 \(k\ge0\)，只须把 \(n=1\) 的零步情形另行判为“是”，不可判定性不变。重印另直白说明：特定这类游戏仍可有可预测性质，定理对 Collatz 游戏不作结论；它排除的是该类问题的通用解法，并表明存在不可解的特例。

**命题 D8-P5（固定映射的另一个不可判定谓词）。** 选取定义域不可判定的部分可计算函数 \(f\)，令 \(g_f\) 是 Conway 主定理给出的固定映射。若主定理的编码还保证 \(f(n)\) 无定义时不会到达 2 的幂，则集合

\[
D_{g_f}=\left\{n:\exists k\ge1\;g_f^k(2^n)\in\{2^j:j\ge0\}\right\}
\]

不可判定。该命题证明的是固定 \(g_f\)、特殊起点 \(2^n\) 和目标集 \(2^{\mathbb N}\) 的谓词，不改变 P04 的原推论措辞。

**证明。** 由编码等价关系，\(n\in D_{g_f}\) 当且仅当 \(f(n)\) 有定义：有定义时首个 2 的幂为 \(2^{f(n)}\)，无定义时依额外明示的编码约定没有此类到达。若某算法判定 \(D_{g_f}\)，同一算法就判定 \(f\) 的定义域，矛盾。∎

命题中的条件句不可省略。若某份资料只复述了“有定义时”的公式，却没有说明无定义情形，就不能静默补成等价关系。即使该条件在所用重印构造中成立，本命题也仍不是原始 Collatz 的不可判定证明：源问题的映射、输入和目标三者均被替换。Conway 原文对“不推出 Collatz”已有直接警示，本项目不再作任何更强转移。

### 7. FRACTRAN：有界停机、二计数器模拟与无界停机

一个 FRACTRAN 程序是有序正有理分数表 \((r_1,\ldots,r_s)\)。对当前正整数 \(N\)，找最小下标 \(i\) 使 \(Nr_i\in\mathbb Z_{>0}\)，把 \(N\) 换成 \(Nr_i\)；若不存在这样的 \(i\)，程序停机。出版页摘要核到的正是这一规则。给定 \(T\) 时，“至多 \(T\) 步内停机”显然可判定：逐步执行至多 \(T\) 次，每次检查有限分数表。无界停机问题不能由这个有界算法回答。

为把通用性变成可检查的对象，本章显式模拟二计数器 Minsky 机。机器指令位置 \(i\) 配一个与 2、3 均不同的素数标签 \(q_i\)，不同位置的标签两两不同。含计数器值 \(a,b\ge0\) 且位于指令 \(i\) 的机器状态编码为

\[
N=2^a3^bq_i .
\]

对“计数器 \(a\) 加 1，转到 \(j\)”加入分数 \(2q_j/q_i\)；对“若 \(a>0\) 则减 1 并转到 \(j\)，否则转到 \(k\)”，按顺序加入两个分数

\[
\frac{q_j}{2q_i},\qquad \frac{q_k}{q_i}.
\]

计数器 \(b\) 的指令把因子 2 换成因子 3。所有分数按指令表排列，但同一条件减法的正分支必须排在零分支之前；停机位置不给出分数。

**命题 D8-P6（逐步模拟与无界停机归约）。** 上述 FRACTRAN 程序在每个编码状态上执行的唯一一步，恰好模拟对应二计数器机的一步；前者停机当且仅当后者停机。若以“二计数器机的通用性及其无界停机不可判定性”作为外部标准定理输入，则 FRACTRAN 的无界停机问题不可判定；固定通用二计数器机还产生一个固定 FRACTRAN 程序的输入停机不可判定版本。

**证明。** 当前状态含唯一指令标签 \(q_i\)，所以其他指令的分数分母不能整除当前状态。加法指令的分数总可用，并把 \(2^a3^bq_i\) 变为 \(2^{a+1}3^bq_j\)。条件减法中，若 \(a>0\)，首个分数可用并产生 \(2^{a-1}3^bq_j\)；位置标签随之改变，零分支不会在新状态上补执行。若 \(a=0\)，首个分数因缺因子 2 而不可用，第二个分数产生 \(3^bq_k\)。计数器 \(b\) 同理。归纳即得两条轨道的逐步对应和停机等价。若存在 FRACTRAN 无界停机判定器，把它与上述可计算编译组合，就能判定二计数器机停机，违反所引用的外部定理。固定机器版本只是把通用机器和输入编码的位置写清，不把“程序固定”与“程序和程序输入均变化”混为一谈。∎

这条归约也说明 FRACTRAN 的结论与 Collatz 没有直接逻辑通道。要把停机不可判定性转给某个特定映射，必须另给一个计算上可实现的编码，并证明双方“是／否”实例保持一致；分数表的游戏规则与 \(n/2,3n+1\) 的两分支规则并不因都能迭代而自动等价。

### 8. Goodstein：终止定理与 PA 不可证性是两条定理

对正整数 \(m\) 和底数 \(b\ge2\)，遗传底数 \(b\) 表示把指数也递归写成同底数表示。一步 Goodstein 过程先把当前表示中的每个 \(b\) 换成 \(b+1\)，再从所得整数减 1；若当前值为 0，序列终止。把当前遗传表示中的底数替换为 \(\omega\)，按 Cantor 范式读取，就得到一个小于 \(\varepsilon_0\) 的序数 \(\alpha\)。

**命题 D8-P7（序数下降证明纲要及其元理论）。** 在能够处理 \(\varepsilon_0\) 以下序数及其良序性的通常数学元理论中，每条上述 Goodstein 序列最终到 0。底数替换保持对应的序数；若当前整数为正，减 1 并重新规范化后的序数严格变小。因此，若永不终止，就会产生无限严格下降的序数列，与良序性矛盾。

这里的关键不是数值每步变小。恰恰相反，数值可能长期高速增大；严格下降的是外加的序数证书。证明也没有声称“PA 内可用同一序数论证”。PA 的一阶算术语言不能直接把这个元理论证明原样搬入。

Kirby–Paris 1982 的 Theorem 1 把两件事并列：(i) Goodstein 终止命题成立；(ii) 以初始底数 2 定义的序列为例，形式化命题 \(\forall m\,\exists k\,(m_k=0)\) 不能由 PA 证明；文中还处理从任意 \(n>1\) 开始的推广。这里登记的第二件事以 PA 一致性为元理论前提，并依赖该文的序数分析，不由 D8-P7 的“数值看起来会下降”推出。

因此 P07 与 P08 不可合并成“Goodstein 已被证明不可证明”。准确说法是：**终止命题在通常数学中可证；其明确指定初始底数和量词的算术化命题在 PA 中不可证。** 若使用“独立于 PA”这一更强措辞，还必须分别处理反命题的不可证性及所用 soundness 假设；本章核心登记只使用原文 Theorem 1(ii) 明确给出的正向命题不可证性，不擅自扩张。

### 9. Gödel–Rosser 与 Paris–Harrington：三个不同账户

**Gödel–Rosser 句法账户。** 令 \(T\) 是一致、有效公理化并能解释 Robinson 算术 \(Q\) 的一阶理论。Rosser 加强版第一不完备定理给出一句 \(\sigma_T\)，使

\[
T\nvdash\sigma_T\qquad\qquad T\nvdash\neg\sigma_T .
\]

所以 \(T\) 不完备。Gödel 1931 原定理 VI 的历史形式使用递归公式类与 \(\omega\)-一致性等原假设；现代仅一致性的句法版本是 Rosser 加强，不应把两者写成同一年、同一假设的逐字定理。若在标准自然数模型中额外假定足够 soundness，才可进一步谈相应句子的标准真值；“一致”本身不等于“所有定理在标准模型中为真”。

这个账户的对象是**理论的可证明关系**，不是某个判定集的算法复杂度。它可以阻止一个完备且有效的算术理论存在，却不自动指明任一预先给定的迭代命题就是 \(\sigma_T\)。

**Paris–Harrington 账户。** Paris–Harrington 1977 是另一项与 PA 有关的有限组合不可证结果，书目为 *A Mathematical Incompleteness in Peano Arithmetic*，载 *Handbook of Mathematical Logic*，pp. 1133–1142。第 8 轮只核到该项独立归属，未核原文证明细节；因此不在这里复述其 Ramsey 型参数条件，也不把它当成 Goodstein 定理或 Gödel 句的别名。

三个账户的最小差异如下：

| 账户 | 已成立的结论 | 必须携带的系统／假设 | 禁止的合并 |
|---|---|---|---|
| Goodstein／Kirby–Paris | 特定算术化终止命题在 PA 中不可证 | PA、一致性前提、序数分析 | 不等于原始 Collatz 独立于 PA |
| Gödel–Rosser | 满足条件的一致有效理论不完备 | 有效公理化、解释 \(Q\)、一致性；原 Gödel 版另有历史假设 | 不等于每个命题都不可证 |
| Paris–Harrington | 另一有限组合命题的 PA 不可证性 | 其自身命题编码与 PA | 不等于 Goodstein 或 Gödel 构造句 |

**命题 D8-P8（三类否定不得互换）。** “集合 \(A\) 算法不可判定”“句子 \(\varphi\) 不能由理论 \(T\) 证明”和“命题在本日仍开放”是三个不同谓词；没有额外归约或独立性定理时，任何一个都不推出另外两个。

**证明。** 三者作用的对象依次是判定集、形式理论中的句子和带日期的知识状态。有限显式图的可达性已有算法，说明开放感或证明困难不构成不可判定性的证据；Goodstein 的 PA 不可证性由 Kirby–Paris 专门证明，而终止命题另有元理论证明，说明系统内不可证不等于无数学证明；原始 Collatz 的 `OPEN_AS_OF` 只记录本次检索状态，既未附不可判定归约，也未附 PA 或 ZFC 独立性定理。因此三种否定之间不存在所设想的无条件推出关系。∎

### 10. 原始 Collatz：开放、半可判定、有限计算与部分密度

对 \(n\ge1\)，原始映射为

\[
C(n)=
\begin{cases}
n/2,&n\equiv0\pmod2,\\
3n+1,&n\equiv1\pmod2.
\end{cases}
\]

令 \(R=\{n\ge1:\exists k\ge0\;C^k(n)=1\}\)。原始猜想是 \(R=\mathbb Z_{>0}\)。截至 2026-12-05，本轮检索未找到经可靠出版渠道确认的完整证明或反例；P11 因而保留 `OPEN_AS_OF 2026-12-05`。这是带日期的文献状态，不是逻辑不可解性的证明。

**命题 D8-P9（到 1 集合半可判定；有限证书核验与全称猜想分工）。** \(R\) 可半判定：对输入 \(n\)，逐项计算 \(C^k(n)\)，若到 1 就停机并接受，有限轨道本身是可检查证书。对任意固定 \(B\)，若另给一张逐起点列出有限到 1 轨道的候选证书表，则“该表是否恰好覆盖所有 \(1\le n<B\)，且每条轨道是否合法”可在有穷步骤内判定；完整合法的表严格证明这个有限范围命题。两者都不给出判定全部 \(R\) 的停机算法，也不证明 \(R=\mathbb Z_{>0}\)。

**证明。** 半判定程序的定义就是上述模拟；正确性由轨道等式直接检查。对证书表，先逐项检查起点覆盖范围，再按 \(C\) 的分段规则核对每个相邻状态和末值 1；表长和各轨道长度均有限，故核验必然终止。完整合法时，把各证书拼接成有限合取证明。若没有完整证书表，仅逐个模拟未决起点并不保证对含非成员的范围停机：若某起点永不到 1，模拟可能永不停止，所以“半可判定”不能被改写为“可判定”。即使所有 \(n<B\) 均有证书，量词仍只覆盖有限前段，对任意 \(n\ge B\) 没有结论。∎

外部有限计算单列。David Bařina 的 2025 年 *The Journal of Supercomputing* 论文，卷 81、文章号 810，DOI 为 [10.1007/s11227-025-07337-0](https://doi.org/10.1007/s11227-025-07337-0)，报告把收敛验证推进到 \(2^{71}\)；结合其算法语境及 2026 年后续论文的明确转述，本章采用的精确有限范围是 **所有 \(1\le n<2^{71}\)**。状态为 `FINITE_COMPUTED external`：本轮核了正式出版页、摘要和后续原文引用，但没有重现欧洲超级计算机上的全部任务，也没有把摘要中的“up to”自行改成包含端点。

本轮本地程序另以任意精度整数逐步复算所有 \(1\le n<100000\)，并对同一范围使用合并奇偶步的独立实现交叉核对。其状态仅为 `FINITE_COMPUTED local`。这个范围刻意远小于外部记录，作用是检查本文算法和边界条件，不是竞争计算纪录。

2026 年预印本 *An improved algorithm for checking the Collatz Conjecture for all \(n<2^N\)*（[arXiv:2602.10466](https://arxiv.org/abs/2602.10466)）提出新的逐位和筛法组合。原文把 \(2^{75}\) 写成较温和目标、把 \(2^{77}\) 写成在相似资源下“应当可能”的估计，结论只说希望未来报告某个 \(N\ge72\) 的验证。因此它们登记为 `PREPRINT_CLAIM`／研究计划，不登记为已完成有限验证。该预印本的算法效率主张也未被本轮独立复现。

Tao 2022 的结果属于另一账户。令 \(\operatorname{Col}_{\min}(N)\) 为从 \(N\) 出发的轨道最小值。论文 *Almost all orbits of the Collatz map attain almost bounded values*，*Forum of Mathematics, Pi* 10 (2022), e12，DOI [10.1017/fmp.2022.8](https://doi.org/10.1017/fmp.2022.8)，证明：对任意随 \(N\) 趋于无穷的函数 \(f\)，在对数密度 1 的自然数集合上有

\[
\operatorname{Col}_{\min}(N)\le f(N).
\]

这里的“几乎所有”采用对数密度，结论只说轨道最小值不超过任一缓慢增长阈值。它不推出每个轨道最终到 1，不消除对数密度 0 的例外集，也不把 P11 的有限验证端点扩大。

### 11. 可复用方法目录

**M8-1｜七字段问题编译器。** 先把自然语言中的“这个问题很难”编译为对象与规则、精确问题、输入编码、推广方式、证据状态、核查日期、不可推出项。若任一字段缺失，就先退回问题陈述，不写复杂度或不可判定结论。该方法直接用于 P01—P12。

**M8-2｜双成本账。** 每个算法同时登记结构操作数与比特成本。精确递推中把矩阵乘法次数、操作数位长和输出位长分列；紧凑图中把状态数和电路输入长度分列。若只证明成员资格，不补写困难性；若输出长度已经指数于输入长度，就明确否定不切实际的多项式总时间表述。

**M8-3｜归约证书。** 一次不可判定性转移至少要附六项：源问题、目标问题、可计算编码、源“是”到目标“是”、源“否”到目标“否”、以及映射／程序是否固定。P05 的起点 \(2^n\) 和目标 \(2^{\mathbb N}\)、P06 的状态 \(2^a3^bq_i\) 都是证书的一部分，不能用“它们都是迭代”替代。

**M8-4｜证据防火墙。** 对每条外部陈述同时记录出版层级、实际核读范围、核查日期和未复现工作。`FINITE_COMPUTED external` 不与本地复算合并，`PREPRINT_CLAIM` 不与期刊定理合并，`OPEN_AS_OF` 不与 `UNDECIDABLE` 合并。新证据到来时新增带日期记录，而不是抹掉旧状态的发生时间。

### 12. 失效矩阵与本轮边界

| 错误操作 | 直接后果 | 本质病因 | 本章阻断 |
|---|---|---|---|
| 给固定有限图标渐近复杂度 | 把常数实例伪装成算法问题 | 缺输入族和编码 | D8-P1、P01 |
| 由显式图 \(O(N)\) 推出紧凑图多项式时间 | 输入长度被偷偷从 \(N\) 换成 \(m\approx\log_2N\) | 表示压缩 | D8-P2、D8-P3 |
| 由 \(O(\log n)\) 次环运算推出精确 \(F_n\) 可多项式输出 | 忽略输出已有 \(\Theta(n)\) 位 | 环成本冒充比特成本 | D8-P4 |
| 由 Conway 一般化不可判定推出原始 Collatz 不可判定 | 更改映射后未给归约 | 把家族定理当成单点定理 | P04、D8-P5 |
| 把 Conway 的“给定 \(g,n\)”改写为“每个固定 \(g\)” | 量词方向被反转 | 通用判定与固定特例混淆 | P04、P05 |
| 把 FRACTRAN 通用性当作所有分段映射的 blanket proof | 未验证编码和停机保持 | 标签代替归约 | D8-P6 |
| 把 Goodstein 终止与 PA 不可证合并为一句“不可证明” | 丢失元理论和形式系统 | 真、可证、可计算混同 | D8-P7、P08 |
| 由 Gödel 不完备推出任一指定猜想独立于 ZFC | 缺对该命题的专门独立性证明 | 存在性定理被误作全称分类器 | P09 |
| 把 Paris–Harrington 当成 Goodstein 的另一叫法 | 不同命题被合并 | 只按“PA 不可证”表面相似归并 | P10 |
| 由 \(n<2^{71}\) 的外部验证推出全称 Collatz | 有限量词被换为全称量词 | 证据范围越界 | D8-P9、P11 |
| 把预印本的 \(2^{75}\)、\(2^{77}\) 计划写成新纪录 | 计划被误作已完成实验 | 时态和出版层级丢失 | P11 |
| 由 Tao 的“几乎所有”推出“所有” | 例外集被无条件删除 | 密度量词误读 | P12 |

本轮只形成问题图谱、证明和证据登记，不授予 B2 整支 L1／L2／L3／L4，也不预授第 9 轮的评级范围。第 7 轮的 `L1_CANDIDATE` 仍是第 7 轮自身的历史状态；本章新增内容须在全书复核中另行审查。

### 13. 习题与同步解答

**R8-1。** 一张 6 顶点函数图能否称为“线性时间可解”？若不能，补出最少缺项。

**解答 R8-1。** 不能把固定 6 顶点实例本身称为渐近线性时间。至少要给出随 \(N\) 变化的后继数组族、所问输出（例如可达性或周期）、顶点与步数编码，以及后继查询或比特成本模型。然后才能陈述如 D8-P2 的 \(O(N)\) 上界。

**R8-2。** 在 \(V=\{0,\ldots,5\}\) 上令后继数组为 \((1,2,3,4,2,0)\)。求从 \(s=0\) 出发的 \((\mu,\lambda)\) 和 \(F^{10}(0)\)。

**解答 R8-2。** 轨道为 \(0,1,2,3,4,2,3,4,\ldots\)，故首次重复给出 \(\mu=2,\lambda=3\)。因为 \(10\ge2\)，所求下标为 \(2+((10-2)\bmod3)=4\)，所以 \(F^{10}(0)=x_4=4\)。

**R8-3。** 为什么“紧凑函数图有指数多状态”既不推出不可判定，也不推出必须指数空间？

**解答 R8-3。** 有限状态仍保证最短可达轨道无需重复，故 PATH 递归在深度 \(m\) 后终止，给出可判定性。每层只保存常数个 \(m\) 位状态，空间为 \(O(m^2)\) 加电路求值工作区；枚举中点可能极慢，却以时间换空间。因此指数状态数不取消算法，也不迫使指数空间。

**R8-4。** 对二比特电路 \(C(x)=x+1\pmod4\)，用 PATH 递归说明从 0 到 3 可达，并给出一个中点分解。

**解答 R8-4。** 考察 \(\mathsf{PATH}(0,3,2)\)，长度界为 4。取 \(w=2\)：左侧 \(\mathsf{PATH}(0,2,1)\) 可取中点 1，因为 \(0\to1\to2\)；右侧 \(\mathsf{PATH}(2,3,1)\) 可取中点 3，因为 \(2\to3\) 后接长度 0 的 \(3\to3\)。实际轨道长度为 3，小于上界 4。

**R8-5。** 计算 \(F_{100}\) 的二进制位长，并解释它与二进制编码的 \(n=100\) 对快速幂成本结论的影响。

**解答 R8-5。** \(F_{100}=354224848179261915075\)，二进制位长为 69。输入 \(100\) 只需 7 位，快速倍增只需少量矩阵环运算；但精确输出已经要写出 69 位。一般地，对参数 \(n\)，\(F_n\) 的位长随 \(n\) 线性增长，故不能把环运算次数关于 \(\log n\) 的对数界改写成精确输出的多项式比特总时间。

**R8-6。** 把 Conway 推论分别改写为“对任意输入 \(g,n\) 有统一算法”和“每个固定 \(g\) 的到 1 问题均不可判定”，各错在哪里？

**解答 R8-6。** 第一句恰好与原推论相反：原推论否定统一算法。第二句把“不存在统一算法”强化成“每个固定映射都不可判定”，过强且与原文所说特定游戏可预测冲突。P05 的固定映射结论另选 \(g_f\)、特殊起点 \(2^n\) 和 2 的幂目标，并另给归约，不是第二句。

**R8-7。** 用 D8-P6 的构造，取 \(q_i=5,q_j=7,q_k=11\)。分别模拟计数器状态 \((a,b)=(0,2)\) 与 \((2,1)\) 的“对 \(a\) 条件减 1”指令。

**解答 R8-7。** 有序分数为 \(7/10\) 后接 \(11/5\)。第一状态编码为 \(3^2\cdot5=45\)，因无因子 2，首分数不可用，次分数给出 \(45\cdot11/5=99=3^2\cdot11\)，对应 \((0,2)\) 且转到 \(k\)。第二状态编码为 \(2^2\cdot3\cdot5=60\)，首分数给出 \(60\cdot7/10=42=2\cdot3\cdot7\)，对应 \((1,1)\) 且转到 \(j\)。

**R8-8。** 计算从 4、初始底数 2 开始的 Goodstein 序列前三个数值，并解释数值增大为何不与终止证明冲突。

**解答 R8-8。** \(4=2^2\)，换底再减 1 得 \(3^3-1=26\)。把 \(26=2\cdot3^2+2\cdot3+2\) 的底数换成 4 再减 1，得 \(2\cdot4^2+2\cdot4+1=41\)。所以前三项为 \(4,26,41\)。数值上升不冲突，因为下降的是对应的序数证书，例如前两个正值阶段从 \(\omega^\omega\) 降到 \(\omega^2\cdot2+\omega\cdot2+2\)，再降到 \(\omega^2\cdot2+\omega\cdot2+1\)。

**R8-9。** “Goodstein 为真但在 PA 中不可证”和“任何一致有效理论都证明不了 Collatz”是否都由 Gödel 第一不完备定理直接推出？

**解答 R8-9。** 都不是。第一句的终止真理由序数论证支持，PA 不可证性是 Kirby–Paris 的专门结果；第二句则完全没有对 Collatz 的专门独立性归约。Gödel–Rosser 只给满足条件理论中的某个不完备句，不让使用者任意指定该句为 Collatz。

**R8-10。** 起点 27 的原始 Collatz 轨道用 111 次转移首次到 1，轨道最大值为 9232。这条精确轨道证明什么，不证明什么？

**解答 R8-10。** 它证明 \(27\in R\)，并提供有限可核验证书。它不证明所有 \(n\) 属于 \(R\)，不证明 27 以外的任何未列起点 \(n\) 到 1，也不提供到 1 集合的通用否定判定程序。

**R8-11。** Tao 的阈值结论为什么即使把 \(f(N)=\log\log(N+2)\) 之类函数代入，也仍不等于原始猜想？

**解答 R8-11。** 该代入只在对数密度 1 的起点集合上给出轨道最小值不超过相应阈值；可能仍有密度 0 的例外集，而且“曾经不超过阈值”也不等于“最终到 1”。全称到 1 命题要求每一个正整数都出现目标值，两个量词和目标均不同。

**R8-12。** 某 2026 预印本写道，新算法有望在相似资源下检查到 \(2^{77}\)，并希望将来报告 \(N\ge72\) 的验证。应怎样登记？

**解答 R8-12。** 登记为 `PREPRINT_CLAIM` 和未来计划，保留作者、预印本编号、核查日期和原时态；不得登记为 `FINITE_COMPUTED external` 的 \(2^{77}\) 新纪录。当前可确认的外部论文记录仍为 Bařina 2025 报告的所有 \(n<2^{71}\)，而原始全称猜想仍单列 `OPEN_AS_OF 2026-12-05`。

## English Version

### 0. Scope, Interfaces, and Evidence Discipline in This Round

This is the Round-8 chapter of B2, *Iteration and Recurrence*. It turns the finite functional graphs, cycle detection, exact recurrences, state augmentation, and eight-coordinate taxonomy of the preceding seven rounds into auditable **problem** registrations. A map alone is not a complexity problem, and a fixed finite orbit has no asymptotic complexity. Algorithmic membership, hardness, undecidability, unprovability in a formal system, and open status become comparable only after the objects, decision or evaluation predicate, input encoding, and parameterized family have been fixed.

The chapter inherits I24 and I25 from [*Iteration Taxonomy and Classification*](迭代谱系与分类·Iteration%20Taxonomy%20and%20Classification.md): the pending Conway statement I24 is resolved in P04–P05, and the deferred original-Collatz item I25 is registered in P11–P12. Earlier chapters remain frozen; this chapter does not retroactively rewrite their rows. For source evidence and the versions actually consulted, see [*Monographs and Primary Sources*](../专著与原始文献·Monographs%20and%20Primary%20Sources.md), v0.8. Finite computations are claimed only within the ranges actually executed by the [*Problem Map Independent Checks*](../验证·Verification/问题图谱独立验算·Problem%20Map%20Independent%20Checks.py) and recorded in their verification log.

The following status labels may coexist, but none absorbs another:

| Status | Exact meaning |
|---|---|
| `PROVED` | A general proof is given in this chapter under explicit models and hypotheses; finite examples are not the substance of the proof |
| `COMPLEXITY_KNOWN` | Only the stated algorithmic membership or cost upper bound has been proved; without a separate hardness proof, this cannot be read as completeness or optimality |
| `FINITE_COMPUTED local` | This round's program independently checks an exact, finite, explicitly listed range |
| `FINITE_COMPUTED external` | An external publication reports a large finite computation whose full machine work was not reproduced here |
| `EXTERNAL_THEOREM` | A theorem or standard reduction from an external source; the exact object, version used, and unreproved components are registered |
| `UNDECIDABLE` | No total algorithm decides the exact problem; this is not “no algorithm has yet been found” |
| `PA_UNPROVABLE` | PA does not prove the specified arithmetical proposition; this is not system-free “unprovability” |
| `OPEN_AS_OF 2026-12-05` | Date-stamped searches found no complete solution confirmed through reliable channels; this does not mean permanently unsolvable |
| `PREPRINT_CLAIM` | A preprint author's claim or plan; it is not automatically a peer-reviewed theorem or a completed computation |
| `NOT_CHECKED` | The external claim was not checked in this round and cannot fill a proof gap |

General proofs, exact finite computations, floating-point experiments, external computer-assisted proofs, preprint claims, and open status remain separate accounts. This chapter contains no floating-orbit experiment, and it promotes no truncated orbit, picture, or program output into a universal theorem.

### 1. The Seven-Field Problem Registry

Every row specifies objects and rules, the exact problem, input encoding, generalization, evidence status, checking date, and non-implications. `Pxx` identifies a problem unit, not a difficulty rank. Unless stated otherwise, integers are binary-coded, rational numbers are coded by coprime integer pairs, and finite list lengths count toward input length.

| Unit | Objects and rules | Exact problem | Input encoding | Generalization | Evidence status | Checking date | Non-implications |
|---|---|---|---|---|---|---|---|
| P01 | Explicit finite functional graph: a successor function \(F\) on \(N\) vertices, with outdegree 1 at every vertex | Compute \(F^k(s)\), decide arrival at \(t\), and find the tail length and period \((\mu,\lambda)\) of the first repetition | Successor array, vertex names, and binary \(k\); the input family varies with \(N\) | Vary starts, targets, step counts, and graphs; alternatively use Floyd's constant-state-space implementation | `PROVED`＋`COMPLEXITY_KNOWN`＋`FINITE_COMPUTED local` | 2026-12-05 | A fixed graph has no asymptotic complexity; a finite orbit does not prove termination of an infinite-state map |
| P02 | Succinct finite functional graph: a Boolean circuit \(C:\{0,1\}^m\to\{0,1\}^m\) defines the successor | Decide whether \(y\) is reachable from \(x\) | The circuit itself and \(x,y\); the \(2^m\) states are not listed | Vary circuits, state widths, and endpoints | `PROVED`＋`COMPLEXITY_KNOWN`, with PSPACE membership only | 2026-12-05 | Membership implies neither PSPACE-hardness nor completeness; exponentially many states do not imply undecidability |
| P03 | Integer homogeneous linear recurrence \(x_{n+1}=Ax_n\), together with the residue problem modulo \(m\) | Compute exact \(x_n\), or compute \(x_n\bmod m\) | Matrix, initial value, and binary \(n\); the residue problem also supplies \(m\) | Vary order and dimension, or use nonautonomous weighted telescoping, restating the encoding each time | `PROVED`＋`COMPLEXITY_KNOWN`＋`FINITE_COMPUTED local` | 2026-12-05 | \(O(\log n)\) ring operations do not imply polynomial bit time for exact huge-integer output; modular periodicity is not integer periodicity |
| P04 | Conway's integer piecewise rational-affine maps; the central subclass has \(g(n)=a_in\), with \(a_i\) occurring periodically by residue class | Given such \(g\) and \(n\), decide whether some \(k\ge1\) satisfies \(g^k(n)=1\) | \(P\), rational coefficients, and \(n\); the map is part of the input | Allow affine constant terms, or fix \(g\) and change the target set | `EXTERNAL_THEOREM`＋`UNDECIDABLE` | 2026-12-05 | This implies neither undecidability of original Collatz nor undecidability of arrival at 1 for every fixed \(g\) |
| P05 | A fixed \(g\) constructed by Conway's main theorem from a chosen partial computable \(f\) | Decide whether \(n\) makes the orbit from \(2^n\) reach a power of 2 for the first time | The fixed \(g\) is not an input; only \(n\) is supplied; the target set is \(\{2^j:j\ge0\}\) | Changing \(f\), the start encoding, or the target set yields another predicate | `PROVED`, with the external main theorem and an undecidable domain as reduction premises | 2026-12-05 | This fixed-map power-of-2 predicate is not a verbatim copy of Conway's corollary and is certainly not the original Collatz arrival-at-1 predicate |
| P06 | FRACTRAN: a positive integer state is multiplied by the first positive rational fraction giving an integer; halt if none applies | Decide halting within a bound \(T\), and separately decide eventual unbounded halting | Ordered fraction list and positive initial integer; the bounded problem also supplies \(T\) | Fix a universal program and vary its input, or vary both program and input | `PROVED` (bounded case and simulation construction)＋`EXTERNAL_THEOREM`＋`UNDECIDABLE` (unbounded case) | 2026-12-05 | Bounded decidability is compatible with unbounded undecidability; universality does not transfer to original Collatz |
| P07 | Goodstein sequence: replace base \(b\) by \(b+1\) throughout hereditary notation, then subtract 1 | Whether every sequence with given initial value and initial base eventually reaches 0 | Initial value and base; the universal theorem carries additional quantifiers | Change the initial value, base, or hereditary notation rule, each requiring a new termination proof | `EXTERNAL_THEOREM`＋an ordinal-descent proof outline in this chapter | 2026-12-05 | Initial numerical growth does not refute termination; an ordinal proof is not a proof of provability inside PA |
| P08 | A specified arithmetization of Goodstein termination from P07: initial base 2 is fixed first, and the generalization from any \(n>1\) is listed separately | Whether PA proves \(\forall m\,\exists k\,(m_k=0)\) and its explicitly stated generalization | The theory is fixed to PA; the proposition is expressed through arithmetical coding | Replace PA by \(I\Sigma_r\) or a stronger theory, with each conclusion checked separately | `EXTERNAL_THEOREM`＋`PA_UNPROVABLE`, assuming PA's consistency in the metatheory | 2026-12-05 | This does not make Goodstein false, imply unprovability in ZFC, or identify the proposition with a Gödel or Paris–Harrington sentence |
| P09 | An effectively axiomatized formal theory \(T\) interpreting enough arithmetic, in the Gödel–Rosser syntactic version | Whether \(T\) can be both consistent and complete | Effective axioms and proof relation; one cannot silently use all true arithmetic as an unencoded axiom set | Gödel's original version uses the stronger \(\omega\)-consistency hypothesis; Rosser's version uses consistency | `EXTERNAL_THEOREM` | 2026-12-05 | It does not make every sentence unprovable, imply algorithmic undecidability, or automatically supply an independence sentence for Collatz |
| P10 | The Paris–Harrington finite combinatorial proposition of 1977 | Its provability relation to PA, not the numerical behavior of Goodstein sequences | The original finite combinatorial coding; this chapter does not rewrite it as Goodstein coding | Registered separately as another PA-unprovability result | `EXTERNAL_THEOREM`, with only bibliography and independent attribution checked here | 2026-12-05 | It is not merged with Goodstein, Gödel incompleteness, or original Collatz; the original proof details were not checked |
| P11 | The original positive-integer Collatz map \(C(n)=n/2\) for even \(n\), \(C(n)=3n+1\) for odd \(n\) | Whether every \(n\ge1\) has some \(k\ge0\) with \(C^k(n)=1\); finite-range verification is separately registered | An individual \(n\) is binary; the universal problem is not completely encoded by a finite table | Decidability of the arrival-at-1 set, partial-density results, and finite bounds may be studied in separate accounts | `OPEN_AS_OF 2026-12-05`＋`FINITE_COMPUTED external`＋`FINITE_COMPUTED local`＋`PREPRINT_CLAIM` | 2026-12-05 | \(n<2^{71}\) excludes the endpoint and is not a universal proof; the 2026 preprint's \(2^{75}\) and \(2^{77}\) are plans, not completed records |
| P12 | Minima of original Collatz orbits and “almost all” in logarithmic density | Exactly which partial-descent statement Tao's theorem proves | An arbitrary threshold function tending to infinity and a natural-number parameter, using the paper's orbit-minimum definition | Changing density, threshold, or map yields a new proposition | `EXTERNAL_THEOREM`, with publication data and the abstract-level exact statement checked | 2026-12-05 | “Almost all” does not imply “all”; partial descent implies neither eventual arrival at 1 nor a halting certificate for an individual start |

### 2. Encoding First: Fixed Instances, Families, and Two Cost Accounts

**Proposition D8-P1 (Four prerequisites for a complexity statement).** An auditable asymptotic complexity statement must specify: (i) an input family varying with parameters; (ii) the exact output of a decision, evaluation, or search problem; (iii) a finite-string encoding and its length; and (iv) a cost model. A fixed finite instance has a finite-work record, not an asymptotic complexity generated by that instance alone.

**Proof.** If the family contains only one fixed string, its length and every legal output are bounded by constants. Hard-coding its answer changes only constants and defines no growth order in input length. Without the output predicate, “reach 1,” “reach any power of 2,” and “reach a power of 2 for the first time” can be conflated. Without an encoding, listing \(N\) states explicitly and representing states implicitly by an \(m=\log_2N\)-bit circuit give different input lengths. Without a cost model, an arbitrary-precision multiplication, a modular multiplication, and a circuit evaluation cannot silently be assigned the same bit cost. All four items are therefore necessary.∎

This chapter keeps two ledgers: **structural cost** counts function evaluations, matrix ring operations, or recursion depth; **bit cost** also counts input length, intermediate integer length, and output length. The former exposes algorithmic structure, while the latter is required for a Turing-model polynomial-time claim. Missing lower bounds are stated explicitly: “in PSPACE” is not “PSPACE-complete,” and “\(O(\log n)\) matrix multiplications” is not “exact output has \(\operatorname{poly}(\log n)\) bits.”

### 3. Explicit Finite Functional Graphs: Evaluation, Reachability, and Period

Let \(V=\{0,\ldots,N-1\}\), with a successor array directly specifying \(F:V\to V\). From \(s\), write \(x_i=F^i(s)\). The first repetition gives the unique decomposition

\[
x_0,\ldots,x_{\mu-1},\qquad
x_{\mu+j}=x_{\mu+(j\bmod\lambda)}\quad(j\ge0),
\]

where \(\mu\ge0\) is the tail length, \(\lambda\ge1\) is the least period, and \(\mu+\lambda\le N\).

**Proposition D8-P2 (Decidability and cost of the explicit finite core).** In a unit-cost model for successor queries and vertex-array operations:

1. Arrival at \(t\) from \(s\) can be decided with \(O(N)\) successor queries;
2. The pair \((\mu,\lambda)\) can be computed with \(O(N)\) successor queries and \(O(N)\) vertex slots; Floyd's method achieves the same correctness target with \(O(\mu+\lambda)\) queries and a constant number of vertex states;
3. Given binary \(k\), \(F^k(s)\) can be computed with \(O(\min(k,N)+1)\) successor queries: iterate directly for small \(k\), but after crossing the first repetition use \(F^k(s)=x_{\mu+((k-\mu)\bmod\lambda)}\);
4. Consequently all these problems are decidable and have polynomial-bit-cost implementations under the usual explicit-array encoding.

**Proof.** If the target occurs before the first repetition, scanning answers “yes.” Otherwise, after the first repetition the orbit repeats only previously seen states, so no new target can occur and the algorithm answers “no.” The first repetition occurs within \(N+1\) terms because \(N\) vertices cannot support a longer pairwise-distinct prefix. A length-\(N\) first-index array records earliest positions; the earliest position in the first collision gives \(\mu\), and the difference between the current index and that position gives \(\lambda\). Minimality follows from this being the first collision. For large \(k\), the index formula follows from \(k\ge\mu\) and the definition of the period. Floyd correctness, including the meeting congruence and second-phase rescanning, was proved in the earlier chapter; only its cost interface is invoked here. Finally, vertex names and array indices have \(O(\log N)\) bits, and only polynomially many such objects are processed before the first repetition, yielding a polynomial-bit implementation. This is not a complexity claim for succinct circuit input.∎

The finite core is decidable because **a repetition certificate closes the entire infinite suffix**. Returning to a seen state determines the future completely. This differs fundamentally from an infinite-state system, where absence of repetition so far permits continued simulation but cannot justify a declaration that no repetition will ever occur.

### 4. Succinct Functional Graphs: Exponentially Many States in Polynomial Space

Now let the successor be an input circuit \(C:\{0,1\}^m\to\{0,1\}^m\). A valid input does not include a successor table of length \(2^m\); the circuit size \(L\) may be much smaller than the number of states. Define \(\mathsf{PATH}(u,v,i)\) to mean “a \(C\)-orbit of length at most \(2^i\) goes from \(u\) to \(v\).” The recursion is

\[
\mathsf{PATH}(u,v,0)\iff (u=v\ \lor\ C(u)=v),
\]

\[
\mathsf{PATH}(u,v,i)\iff
\exists w\,\bigl(\mathsf{PATH}(u,w,i-1)\land\mathsf{PATH}(w,v,i-1)\bigr)
\quad(i\ge1).
\]

**Proposition D8-P3 (A PSPACE upper bound for succinct reachability, not a hardness assertion).** Given a polynomial-time-evaluable circuit \(C\) and \(m\)-bit states \(x,y\), deciding whether \(x\) eventually reaches \(y\) is in PSPACE.

**Proof.** If \(y\) is reachable, take a shortest orbit with no repeated intermediate state. Its length is at most \(2^m-1\), so \(\mathsf{PATH}(x,y,m)\) holds. Conversely, the right-hand side of the recursion concatenates two orbits of lengths at most \(2^{i-1}\), producing length at most \(2^i\); hence \(\mathsf{PATH}(x,y,m)\) also implies reachability. The algorithm enumerates midpoints \(w\) and reuses space depth-first according to the recursion. Its depth is \(m\), and each level stores only constantly many \(m\)-bit endpoints, one enumeration position, and constant control information, totaling \(O(m^2)\) bits. Base-case circuit evaluation separately uses workspace polynomial in the circuit input size. Since \(m\) is bounded by the total input length, total space is polynomial in that length. The algorithm may be extremely slow, but the space bound holds.∎

The fundamental error to avoid is identifying “the explicit state graph has \(2^m\) vertices” with “exponential space is required.” Midpoint recursion trades time for space. Conversely, a polynomial-space upper bound supplies neither polynomial time nor hardness. No reduction from a known PSPACE-complete problem is given here, so P02 registers membership only.

### 5. Exact Recurrences: Binary Indices, Ring Operations, and Output Length

For an integer linear recurrence of fixed dimension \(d\), let \(x_n\in\mathbb Z^d\) and \(A\in\mathbb Z^{d\times d}\), with \(x_{n+1}=Ax_n\). Then \(x_n=A^nx_0\). The binary expansion \(n=\sum_{j=0}^r\varepsilon_j2^j\) gives

\[
A^n=\prod_{j=0}^{r}(A^{2^j})^{\varepsilon_j},\qquad A^{2^{j+1}}=(A^{2^j})^2 .
\]

**Proposition D8-P4 (The two cost ledgers of fast exponentiation).** Given \(A,x_0\) and binary \(n\):

1. Naive matrix multiplication computes \(x_n\) with \(O(d^3\log(n+1))\) integer ring operations (addition, subtraction, multiplication), rather than the \(n\) matrix applications of stepwise iteration;
2. If only \(x_n\bmod m\) is required, reduce every matrix and vector entry to \(\{0,\ldots,m-1\}\) after each step. Then \(O(d^3\log(n+1))\) modular multiplications/additions suffice, with bit time polynomial in \(d,\log(n+1)\) and the input lengths of coefficients and modulus;
3. For exact integer output, the first item does not imply total time polynomial in \(\log n\). Even with \(d=2\), the Fibonacci value \(F_n\) has \(\Theta(n)\) binary digits, whereas the input length of \(n\) is only \(\Theta(\log n)\).

**Proof.** Squaring and multiplication along the binary digits execute at most constantly many rounds of matrix squaring and multiplication per digit; the naive three-loop algorithm costs \(O(d^3)\) ring operations each time, proving the first item. In the modular problem, immediate reduction after every operation keeps operands at \(O(\log m)\) bits. Reading and initially reducing the input coefficients is polynomial as well, proving the second item. For Fibonacci numbers, the dominant term in Binet's formula gives \(\log_2F_n=n\log_2\varphi+O(1)\), where \(\varphi=(1+\sqrt5)/2\). Real formulas can also be avoided completely. Since \(F_{n+2}=F_{n+1}+F_n\ge2F_n\), the lower bound follows by induction on indices of the same parity, starting at \(n=1,2\). Since \(F_{n+2}\le2F_{n+1}\) (that is, \(F_n\le F_{n+1}\)), the upper bound follows by ordinary induction from \(n=1\). Together they give \(2^{\lfloor(n-1)/2\rfloor}\le F_n\le2^{n-1}\) for every \(n\ge1\); tighter constants can be supplied if needed. By either route, the output itself has length linear in \(n\), so it is impossible to read a \(\log n\)-bit input and claim total time polynomial in \(\log n\).∎

The accompanying program cross-checks exact Fibonacci values by fast doubling and stepwise recurrence, and independently checks modular residues at large binary indices by matrix modular exponentiation. The finite state set modulo \(m\) makes the modular orbit eventually periodic; this says nothing about boundedness, repetition, or termination of the unreduced integer sequence. The nonautonomous recurrence \(x_{n+1}=a_nx_n+b_n\) can still be treated by weighted telescoping from an earlier chapter. If \(a_n,b_n\) are themselves generated by succinct programs, however, their descriptions and evaluation costs must be added to P03's generalization ledger; the fixed-matrix cost conclusion does not persist automatically.

### 6. Conway 1972: Main Theorem, Original Corollary, and a Fixed-Map Consequence

The text actually checked for this chapter is the complete reprint scan in Lagarias's 2010 edited volume, at reprint pages 219–222; the original 1972 conference pages 49–52 are retained as bibliographic data. The reprint opening considers

\[
g(n)=a_i n+b_i\qquad(n\equiv i\pmod P),
\]

where rational \(a_i,b_i\) are chosen so that \(g(n)\) is always integral on the domain. The main theorem emphasizes general unpredictability even when all \(b_i=0\); in that case \(g(n)/n=a_i\) is a periodic rational-valued function.

**Exact registration of the external main theorem.** For every partial computable function \(f\), there is a \(g\) of the above periodic-rational-ratio type such that, when \(f(n)\) is defined,

\[
2^{f(n)}=g^k(2^n),
\]

where \(k\) is the least positive integer for which \(g^k(2^n)\) is a power of 2. The construction encodes partial computability; it does not turn every orbit into a power of 2. The reprint also explicitly explains that “computable” means computable by a Minsky program and is equivalent to partial recursive.

**Exact registration of the external corollary.** There is no algorithm which, given a \(g\) with periodic rational ratio and a number \(n\), always decides whether some \(k\) satisfies \(g^k(n)=1\). Here \(g\) is part of the input and the target is \(1\). The corollary in the reprint does not separately state a lower bound for \(k\); P04 uses \(k\ge1\). If \(k\ge0\) is allowed instead, only the zero-step case \(n=1\) need additionally be answered “yes,” and undecidability is unchanged. The reprint also states directly that particular games of this type can still have predictable properties and that the theorem says nothing about the Collatz game. It rules out a general solution for the class and shows that unsolvable special cases exist.

**Proposition D8-P5 (Another undecidable predicate for a fixed map).** Choose a partial computable function \(f\) with undecidable domain, and let \(g_f\) be the fixed map supplied by Conway's main theorem. If the main-theorem encoding also guarantees that no power of 2 is reached when \(f(n)\) is undefined, then the set

\[
D_{g_f}=\left\{n:\exists k\ge1\;g_f^k(2^n)\in\{2^j:j\ge0\}\right\}
\]

is undecidable. The proposition concerns fixed \(g_f\), special starts \(2^n\), and target set \(2^{\mathbb N}\); it does not alter the wording of the original corollary in P04.

**Proof.** By the encoding equivalence, \(n\in D_{g_f}\) if and only if \(f(n)\) is defined: when defined, the first power of 2 is \(2^{f(n)}\); when undefined, the additional explicit encoding convention prevents such an arrival. An algorithm deciding \(D_{g_f}\) would therefore decide the domain of \(f\), a contradiction.∎

The conditional clause cannot be omitted. If a source repeats only the formula for defined values without specifying the undefined case, one may not silently complete it into an equivalence. Even if that condition holds for the construction in the reprint used here, this proposition is still not an undecidability proof for original Collatz: the map, input, and target of the source problem have all been replaced. Conway's original text already warns directly against a Collatz inference, and this project makes no stronger transfer.

### 7. FRACTRAN: Bounded Halting, Two-Counter Simulation, and Unbounded Halting

A FRACTRAN program is an ordered list \((r_1,\ldots,r_s)\) of positive rational fractions. For the current positive integer \(N\), find the least index \(i\) with \(Nr_i\in\mathbb Z_{>0}\) and replace \(N\) by \(Nr_i\); if no such \(i\) exists, halt. This is exactly the rule checked in the publisher's abstract. Given \(T\), “halts within at most \(T\) steps” is plainly decidable: simulate at most \(T\) steps, inspecting a finite fraction list each time. This bounded algorithm does not answer unbounded halting.

To turn universality into a checkable object, this chapter explicitly simulates two-counter Minsky machines. Assign each instruction location \(i\) a prime tag \(q_i\) distinct from 2 and 3, with pairwise-distinct tags at different locations. A machine state with counter values \(a,b\ge0\) at instruction \(i\) is encoded by

\[
N=2^a3^bq_i .
\]

For “increment counter \(a\) and go to \(j\),” include the fraction \(2q_j/q_i\). For “if \(a>0\), decrement it and go to \(j\); otherwise go to \(k\),” include, in this order,

\[
\frac{q_j}{2q_i},\qquad \frac{q_k}{q_i}.
\]

Instructions for counter \(b\) replace factor 2 by factor 3. All fractions follow the instruction list, but the positive branch of a conditional decrement must precede its zero branch. Halting locations receive no fractions.

**Proposition D8-P6 (Stepwise simulation and the unbounded-halting reduction).** At every encoded state, the unique FRACTRAN step simulates exactly one step of the corresponding two-counter machine; the former halts if and only if the latter does. Taking universality of two-counter machines and undecidability of their unbounded halting problem as external standard-theorem inputs, FRACTRAN unbounded halting is undecidable. A fixed universal two-counter machine also yields a version with a fixed FRACTRAN program and undecidable input-halting set.

**Proof.** The current state contains the unique instruction tag \(q_i\), so denominators belonging to other instructions cannot divide it. The increment fraction is always applicable and maps \(2^a3^bq_i\) to \(2^{a+1}3^bq_j\). In a conditional decrement, if \(a>0\), the first fraction applies and produces \(2^{a-1}3^bq_j\). The location tag changes, so the zero branch does not execute again on the new state. If \(a=0\), the first fraction is inapplicable for lack of factor 2, and the second produces \(3^bq_k\). Counter \(b\) is analogous. Induction gives stepwise orbit correspondence and equivalence of halting. A decider for FRACTRAN unbounded halting, composed with this computable compilation, would decide two-counter-machine halting, contrary to the cited external theorem. The fixed-machine version merely distinguishes the universal machine from its input encoding; it does not conflate a fixed program with a problem in which both program and input vary.∎

This reduction also shows why FRACTRAN has no direct logical channel to Collatz. Transferring halting undecidability to a particular map requires a separate computable encoding and proofs that yes- and no-instances are preserved. The fraction-list rule and the two-branch \(n/2,3n+1\) rule are not equivalent merely because both iterate.

### 8. Goodstein: Termination and PA-Unprovability Are Distinct Theorems

For a positive integer \(m\) and base \(b\ge2\), hereditary base-\(b\) notation recursively writes exponents in the same base. One Goodstein step replaces every \(b\) in the current notation by \(b+1\) and then subtracts 1 from the resulting integer; if the current value is 0, the sequence terminates. Replacing the base in the current hereditary notation by \(\omega\) and reading the result in Cantor normal form yields an ordinal \(\alpha\) below \(\varepsilon_0\).

**Proposition D8-P7 (Outline of the ordinal-descent proof and its metatheory).** In ordinary mathematical metatheory capable of handling ordinals below \(\varepsilon_0\) and their well-ordering, every Goodstein sequence of the stated form eventually reaches 0. Base replacement preserves the associated ordinal; if the current integer is positive, the ordinal after subtraction and renormalization is strictly smaller. Nontermination would therefore produce an infinite strictly descending sequence of ordinals, contradicting well-ordering.

The key point is not numerical decrease at each step. On the contrary, the values may grow rapidly for a long time; what strictly decreases is the attached ordinal certificate. Nor does the proof claim that “the same ordinal argument is available inside PA.” The first-order arithmetical language of PA cannot simply import this metatheoretic proof verbatim.

Kirby–Paris 1982 places two statements side by side in Theorem 1: (i) Goodstein termination holds; (ii) for the sequence with initial base 2, for example, the formalized proposition \(\forall m\,\exists k\,(m_k=0)\) is not provable in PA. The paper also treats the generalization starting from any \(n>1\). The second statement registered here assumes PA's consistency in the metatheory and depends on that paper's ordinal analysis; it does not follow from D8-P7 merely because the numbers “look as though they decrease.”

P07 and P08 therefore cannot be merged into “Goodstein has been proved unprovable.” The accurate statement is: **termination is provable in ordinary mathematics, while its arithmetization with explicitly specified initial base and quantifiers is unprovable in PA.** Using the stronger phrase “independent of PA” also requires separate treatment of unprovability of the negation and the soundness hypotheses used. This chapter's core registration uses only the unprovability of the positive proposition explicitly stated in the original Theorem 1(ii), without silently enlarging it.

### 9. Gödel–Rosser and Paris–Harrington: Three Separate Accounts

**The Gödel–Rosser syntactic account.** Let \(T\) be a consistent, effectively axiomatized first-order theory interpreting Robinson arithmetic \(Q\). The Rosser-strengthened first incompleteness theorem supplies a sentence \(\sigma_T\) such that

\[
T\nvdash\sigma_T\qquad\qquad T\nvdash\neg\sigma_T .
\]

Thus \(T\) is incomplete. The historical form of Gödel's original 1931 Theorem VI concerns recursive classes of formulas and uses hypotheses including \(\omega\)-consistency; the modern consistency-only syntactic version is Rosser's strengthening. The two must not be presented as verbatim theorems from the same year under identical hypotheses. Standard truth of relevant sentences additionally requires sufficient soundness in the standard natural-number model; consistency alone does not say that every theorem is true in that model.

This account concerns **the provability relation of a theory**, not the algorithmic complexity of a decision set. It blocks a complete and effective theory of arithmetic, but does not identify any preassigned iteration proposition with \(\sigma_T\).

**The Paris–Harrington account.** Paris–Harrington 1977 is another finite combinatorial unprovability result concerning PA: *A Mathematical Incompleteness in Peano Arithmetic*, in *Handbook of Mathematical Logic*, pp. 1133–1142. Round 8 checked only its separate attribution, not the original proof details. Accordingly, its Ramsey-type parameter conditions are not reproduced here, and it is not treated as an alias for Goodstein's theorem or a Gödel sentence.

The minimum distinctions among the three accounts are:

| Account | Established conclusion | System/hypotheses that must be carried | Forbidden merger |
|---|---|---|---|
| Goodstein/Kirby–Paris | A specific arithmetized termination proposition is unprovable in PA | PA, a consistency premise, and ordinal analysis | Does not imply that original Collatz is independent of PA |
| Gödel–Rosser | Every consistent effective theory satisfying the hypotheses is incomplete | Effective axiomatization, interpretation of \(Q\), consistency; Gödel's original version has additional historical hypotheses | Does not make every proposition unprovable |
| Paris–Harrington | PA-unprovability of another finite combinatorial proposition | Its own proposition encoding and PA | Is neither Goodstein nor the Gödel constructed sentence |

**Proposition D8-P8 (Three kinds of negation are not interchangeable).** “The set \(A\) is algorithmically undecidable,” “the theory \(T\) does not prove the sentence \(\varphi\),” and “the proposition remains open on this date” are three distinct predicates. Without an additional reduction or independence theorem, none implies either of the others.

**Proof.** Their respective objects are a decision set, a sentence in a formal theory, and a date-stamped state of knowledge. Explicit finite-graph reachability already has an algorithm, so apparent difficulty or proof difficulty is not evidence of undecidability. Goodstein's PA-unprovability has a dedicated Kirby–Paris proof, while termination has a separate metatheoretic proof; unprovability in one system is therefore not absence of mathematical proof. Original Collatz's `OPEN_AS_OF` label records only this round's search status and comes with neither an undecidability reduction nor a PA or ZFC independence theorem. Hence no unconditional implication of the proposed kind exists among the three negations.∎

### 10. Original Collatz: Open Status, Semidecidability, Finite Computation, and Partial Density

For \(n\ge1\), the original map is

\[
C(n)=
\begin{cases}
n/2,&n\equiv0\pmod2,\\
3n+1,&n\equiv1\pmod2.
\end{cases}
\]

Let \(R=\{n\ge1:\exists k\ge0\;C^k(n)=1\}\). The original conjecture is \(R=\mathbb Z_{>0}\). As of 2026-12-05, this round's searches found no complete proof or counterexample confirmed through reliable publication channels; P11 therefore retains `OPEN_AS_OF 2026-12-05`. This is date-stamped literature status, not a proof of logical unsolvability.

**Proposition D8-P9 (The arrival-at-1 set is semidecidable; finite certificate checking and the universal conjecture have separate jobs).** \(R\) is semidecidable: on input \(n\), compute successive \(C^k(n)\), halt and accept if 1 is reached, and use the finite orbit itself as a checkable certificate. For every fixed \(B\), if a candidate certificate table separately lists a finite arrival-at-1 orbit for each start, then it is finitely decidable whether the table covers exactly all \(1\le n<B\) and whether every listed orbit is valid; a complete valid table rigorously proves that finite-range proposition. Neither fact gives a halting decision procedure for all of \(R\), nor proves \(R=\mathbb Z_{>0}\).

**Proof.** The simulation just described defines the semidecision procedure, and its correctness follows by directly checking the orbit equation. For a certificate table, first check coverage start by start, then use the piecewise rule for \(C\) to check every adjacent pair and the final value 1. The table and every listed orbit are finite, so this checker always halts. If the table is complete and valid, its entries combine into a finite conjunctive proof. Without a complete certificate table, merely simulating unresolved starts in turn need not halt on a range containing a nonmember: if some start never reaches 1, its simulation may run forever. Thus “semidecidable” cannot be rewritten as “decidable.” Even if every \(n<B\) has a certificate, the quantifier still covers only a finite initial segment and says nothing about arbitrary \(n\ge B\).∎

External finite computation is a separate account. David Bařina's 2025 paper in *The Journal of Supercomputing*, volume 81, article 810, DOI [10.1007/s11227-025-07337-0](https://doi.org/10.1007/s11227-025-07337-0), reports pushing convergence verification to \(2^{71}\). Combining its algorithmic context with the explicit statement in the 2026 successor paper, this chapter adopts the precise finite range **all \(1\le n<2^{71}\)**. Its status is `FINITE_COMPUTED external`: the formal publication page, abstract, and successor-paper citation were checked, but none of the full supercomputer workload was reproduced, and the abstract's “up to” was not silently changed into endpoint inclusion.

The local program separately recomputes every \(1\le n<100000\) step by step with arbitrary-precision integers and cross-checks the same range by an independent implementation combining odd and even steps. Its status is only `FINITE_COMPUTED local`. This deliberately much smaller range checks this chapter's algorithm and boundary conditions; it is not an attempt at a computational record.

The 2026 preprint *An improved algorithm for checking the Collatz Conjecture for all \(n<2^N\)* ([arXiv:2602.10466](https://arxiv.org/abs/2602.10466)) proposes a new combination of bitwise and sieve methods. Its text calls \(2^{75}\) a more modest goal and \(2^{77}\) something that “should be possible” with similar resources; the conclusion only expresses hope to report verification for some \(N\ge72\) in future work. These are therefore registered as `PREPRINT_CLAIM`／research plans, not completed finite verification. This round did not independently reproduce the preprint's efficiency claims either.

Tao's 2022 result belongs to yet another account. Let \(\operatorname{Col}_{\min}(N)\) be the minimum of the orbit from \(N\). The paper *Almost all orbits of the Collatz map attain almost bounded values*, *Forum of Mathematics, Pi* 10 (2022), e12, DOI [10.1017/fmp.2022.8](https://doi.org/10.1017/fmp.2022.8), proves that for every function \(f\) tending to infinity with \(N\), on a set of natural numbers of logarithmic density 1,

\[
\operatorname{Col}_{\min}(N)\le f(N).
\]

“Almost all” here uses logarithmic density, and the conclusion only says that the orbit minimum is at most any slowly growing threshold. It does not imply that every orbit eventually reaches 1, does not eliminate the possible logarithmic-density-0 exceptional set, and does not enlarge P11's finite-verification endpoint.

### 11. Reusable Method Catalog

**M8-1 | Seven-field problem compiler.** First compile “this problem is hard” into objects and rules, exact problem, input encoding, generalization, evidence status, checking date, and non-implications. If any field is absent, return to the problem statement rather than writing a complexity or undecidability conclusion. This method is applied directly to P01–P12.

**M8-2 | Dual cost ledger.** For every algorithm, register structural operation counts and bit costs separately. In exact recurrences, list matrix multiplications, operand lengths, and output length; in succinct graphs, distinguish the number of states from circuit input length. Membership alone is never supplemented with an unproved hardness claim, and if output length is already exponential in input length, the unrealistic polynomial-total-time wording is explicitly rejected.

**M8-3 | Reduction certificate.** Every transfer of undecidability requires at least six items: source problem, target problem, computable encoding, source-yes to target-yes, source-no to target-no, and whether the map/program is fixed. The starts \(2^n\) and target \(2^{\mathbb N}\) in P05, and the states \(2^a3^bq_i\) in P06, are parts of their certificates; “both are iterations” is not a substitute.

**M8-4 | Evidence firewall.** For every external statement, record publication level, passages actually checked, checking date, and unreproduced work. `FINITE_COMPUTED external` is not merged with local recomputation, `PREPRINT_CLAIM` is not merged with a journal theorem, and `OPEN_AS_OF` is not merged with `UNDECIDABLE`. New evidence calls for a new dated record, not erasure of when an earlier status held.

### 12. Failure Matrix and the Boundary of This Round

| Faulty operation | Immediate consequence | Underlying cause | Blocked by |
|---|---|---|---|
| Assign asymptotic complexity to a fixed finite graph | A constant instance is disguised as an algorithmic problem | Missing family and encoding | D8-P1, P01 |
| Infer polynomial time for succinct graphs from \(O(N)\) for explicit graphs | Input length is silently changed from \(N\) to \(m\approx\log_2N\) | Succinct representation | D8-P2, D8-P3 |
| Infer polynomial-time exact output of \(F_n\) from \(O(\log n)\) ring operations | The output already has \(\Theta(n)\) bits | Ring cost is confused with bit cost | D8-P4 |
| Infer original-Collatz undecidability from Conway's generalized undecidability | The map changes without a reduction | A family theorem is mistaken for a point theorem | P04, D8-P5 |
| Rewrite Conway's “given \(g,n\)” as “for every fixed \(g\)” | Quantifier direction is reversed | Uniform decision and fixed special cases are conflated | P04, P05 |
| Treat FRACTRAN universality as a blanket proof for all piecewise maps | Encoding and halting preservation are not checked | A label replaces a reduction | D8-P6 |
| Merge Goodstein termination and PA-unprovability into “unprovable” | Metatheory and formal system disappear | Truth, provability, and computability are conflated | D8-P7, P08 |
| Infer independence of any chosen conjecture from ZFC using Gödel incompleteness | No proposition-specific independence proof exists | An existence theorem is misused as a universal classifier | P09 |
| Treat Paris–Harrington as another name for Goodstein | Different propositions are merged | Superficial similarity of “PA-unprovable” labels | P10 |
| Infer universal Collatz from external verification for \(n<2^{71}\) | A bounded quantifier becomes universal | Evidence range is exceeded | D8-P9, P11 |
| Present the preprint's \(2^{75}\) or \(2^{77}\) plan as a new record | A plan is mistaken for a completed experiment | Tense and publication level are lost | P11 |
| Infer “all” from Tao's “almost all” | The exceptional set is deleted without justification | A density quantifier is misread | P12 |

This round produces a problem map, proofs, and evidence registrations only. It awards no branch-wide L1/L2/L3/L4 to B2 and preassigns no rating scope for Round 9. Round 7's `L1_CANDIDATE` remains that round's own historical status; the additions in this chapter require separate review during the whole-book audit.

### 13. Exercises with Immediate Solutions

**R8-1.** Can a six-vertex functional graph itself be called “solvable in linear time”? If not, supply the minimum missing items.

**Solution R8-1.** A fixed six-vertex instance alone cannot be assigned asymptotic linear time. At minimum one must supply a successor-array family varying with \(N\), the requested output (for example reachability or period), the encoding of vertices and step counts, and a successor-query or bit-cost model. Only then can a bound such as D8-P2's \(O(N)\) be stated.

**R8-2.** On \(V=\{0,\ldots,5\}\), let the successor array be \((1,2,3,4,2,0)\). Find \((\mu,\lambda)\) from \(s=0\) and compute \(F^{10}(0)\).

**Solution R8-2.** The orbit is \(0,1,2,3,4,2,3,4,\ldots\), so the first repetition gives \(\mu=2,\lambda=3\). Since \(10\ge2\), the required index is \(2+((10-2)\bmod3)=4\), and therefore \(F^{10}(0)=x_4=4\).

**R8-3.** Why does “a succinct functional graph has exponentially many states” imply neither undecidability nor a requirement for exponential space?

**Solution R8-3.** Finiteness still guarantees that a shortest reaching orbit need not repeat states, so the PATH recursion terminates after depth \(m\), giving decidability. Each level stores only constantly many \(m\)-bit states; space is \(O(m^2)\) plus circuit-evaluation workspace. Enumerating midpoints may be very slow, but trades time for space. Exponentially many states therefore neither abolish the algorithm nor force exponential space.

**R8-4.** For the two-bit circuit \(C(x)=x+1\pmod4\), use the PATH recursion to explain why 3 is reachable from 0, and give a midpoint decomposition.

**Solution R8-4.** Consider \(\mathsf{PATH}(0,3,2)\), with length bound 4. Choose \(w=2\): on the left, \(\mathsf{PATH}(0,2,1)\) may use midpoint 1 because \(0\to1\to2\); on the right, \(\mathsf{PATH}(2,3,1)\) may use midpoint 3 because \(2\to3\) is followed by the length-0 path \(3\to3\). The actual orbit has length 3, below the bound 4.

**R8-5.** Compute the binary length of \(F_{100}\), and explain its effect on fast-exponentiation cost claims when \(n=100\) is binary-coded.

**Solution R8-5.** \(F_{100}=354224848179261915075\), whose binary length is 69. The input \(100\) needs only 7 bits, and fast doubling needs few matrix ring operations, but exact output already requires writing 69 bits. In general the length of \(F_n\) grows linearly with \(n\), so a logarithmic-in-\(\log n\) ring-operation bound cannot be rewritten as polynomial total bit time for exact output.

**R8-6.** What is wrong with rewriting Conway's corollary respectively as “one uniform algorithm exists for every input \(g,n\)” and “arrival at 1 is undecidable for every fixed \(g\)”?

**Solution R8-6.** The first statement is the exact opposite of the corollary, which denies a uniform algorithm. The second strengthens “no uniform algorithm exists” into “every fixed map is undecidable”; this is excessive and conflicts with the original statement that particular games can be predictable. P05 instead chooses a particular \(g_f\), special starts \(2^n\), and a power-of-2 target, and supplies a separate reduction; it is not the second statement.

**R8-7.** Using D8-P6's construction, take \(q_i=5,q_j=7,q_k=11\). Simulate the conditional-decrement-\(a\) instruction at counter states \((a,b)=(0,2)\) and \((2,1)\).

**Solution R8-7.** The ordered fractions are \(7/10\), then \(11/5\). The first state is encoded by \(3^2\cdot5=45\). With no factor 2, the first fraction is inapplicable, and the second gives \(45\cdot11/5=99=3^2\cdot11\), corresponding to \((0,2)\) at location \(k\). The second state is encoded by \(2^2\cdot3\cdot5=60\). The first fraction gives \(60\cdot7/10=42=2\cdot3\cdot7\), corresponding to \((1,1)\) at location \(j\).

**R8-8.** Compute the first three numerical values of the Goodstein sequence starting at 4 with initial base 2, and explain why numerical growth is compatible with the termination proof.

**Solution R8-8.** \(4=2^2\), and base replacement followed by subtraction gives \(3^3-1=26\). Replacing the base in \(26=2\cdot3^2+2\cdot3+2\) by 4 and subtracting 1 gives \(2\cdot4^2+2\cdot4+1=41\). Thus the first three terms are \(4,26,41\). Growth is compatible because the ordinal certificate, not the value, decreases: at the first two positive stages, for example, it drops from \(\omega^\omega\) to \(\omega^2\cdot2+\omega\cdot2+2\), then to \(\omega^2\cdot2+\omega\cdot2+1\).

**R8-9.** Does Gödel's first incompleteness theorem directly imply either “Goodstein is true but unprovable in PA” or “no consistent effective theory can prove Collatz”?

**Solution R8-9.** Neither follows directly. In the first statement, ordinal reasoning supports termination and Kirby–Paris supplies the dedicated PA-unprovability theorem. The second statement has no dedicated independence reduction for Collatz at all. Gödel–Rosser supplies some incompleteness sentence for a theory satisfying its hypotheses; it does not let the user arbitrarily choose that sentence to be Collatz.

**R8-10.** The original Collatz orbit from 27 first reaches 1 after 111 transitions and has maximum value 9232. What does this exact orbit prove, and what does it not prove?

**Solution R8-10.** It proves \(27\in R\) and supplies a finite checkable certificate. It does not prove that every \(n\) belongs to \(R\), does not prove arrival at 1 for any unlisted start other than 27, and supplies no universal negative decision procedure for the arrival-at-1 set.

**R8-11.** Why does Tao's threshold conclusion still fail to imply the original conjecture even after substituting a function such as \(f(N)=\log\log(N+2)\)?

**Solution R8-11.** The substitution gives an orbit minimum at most the chosen threshold only on a start set of logarithmic density 1. An exceptional set of density 0 may remain, and “was once at most the threshold” is not “eventually reached 1.” The universal arrival proposition requires the target value for every positive integer; both the quantifier and the target differ.

**R8-12.** A 2026 preprint says that a new algorithm should make checking through \(2^{77}\) possible with similar resources and hopes to report verification with \(N\ge72\) later. How should this be registered?

**Solution R8-12.** Register `PREPRINT_CLAIM` and a future plan, preserving author, preprint identifier, checking date, and original tense. Do not register a new `FINITE_COMPUTED external` record at \(2^{77}\). The currently confirmed external-paper record remains Bařina 2025's report for all \(n<2^{71}\), while the original universal conjecture remains separately `OPEN_AS_OF 2026-12-05`.
