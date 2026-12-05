# 接轨边界与精确区间迭代·Junction Boundaries and Exact Interval Iteration

## 中文版

### 0. 文档状态、模型与证据分层

本文件是 B2《迭代与递推·Iteration and Recurrence》专著的第 6 轮单元。任务不是把“迭代会收敛”写成一句直觉，而是把三件不同的事分开：有理数据上的精确有限计算；在不动点已经存在时仍逐步成立的误差估计；必须借助实数完备性、连续性或选择工具的接轨定理。状态、轨道、最小周期和首次重复的语言承接[《公理与定义》](公理与定义·Axioms%20and%20Definitions.md)与[《有限状态与函数图》](有限状态与函数图·Finite%20States%20and%20Functional%20Graphs.md)；仿射归一化承接 D5-P8，有限整数稳定与实数单调收敛的区别承接 D5-P2。

除特别标注外，本章的核心模型是有理数集合 \(S\subseteq\mathbb Q\)，映射 \(f:S\to S\)，轨道由
\[
x_0\in S,\qquad x_{n+1}=f(x_n)
\]
生成。所有系数、断点、容差和轨道值均可用有理数精确表示。这里的“区间”若写成 \(J=[a,b]\cap\mathbb Q\)，只表示有理点的有序子集，不附带实闭区间的完备性、介值性或不动的几何直观。

证据标签如下：

- **一般证明**：在明示模型和假设下对所有允许参数成立；D6-P1—D6-P7 属于这一层。
- **`FINITE_COMPUTED local`**：精确有理程序核对了指定分支、网格、前缀或参数；有限通过不升级为全称定理。
- **`REAL_ANALYSIS junction`**：使用实数完备性、极限、介值定理、中值定理或导数连续性；D6-J1—D6-J4 属于这一层或更高层的专门理论。
- **`CHOICE junction`**：涉及 Hamel 基及选择工具；D6-J5 的无正则性部分属于这一层。

文献接口见[《专著与原始文献》](../专著与原始文献·Monographs%20and%20Primary%20Sources.md) v0.6：Rudin 用于实数单调有界与完备性背景；Banach 1922 只作完整定理的原始归属；Burns–Hasselblatt 2008 作者稿第 1—2 节支持 Sharkovskii 证明对连续性和介值工具的依赖；UC Berkeley MA128A 2017 秋第 3 周讲义 pp. 11—12、54—55 支持介值定理、中值定理和导数连续性的工具边界。所有核读等级均受该文献文件限制，不能从书目反推证明已经初等化。

### 1. 有理分段仿射映射：先固定分支，再谈轨道

#### 1.1 精确求值与有限轨道记录

设有理断点
\[
c_0<c_1<\cdots<c_r
\]
以及有理系数 \(a_i,b_i\)。在 \(J=[c_0,c_r]\cap\mathbb Q\) 上，把互不重叠的分支写成
\[
f(x)=a_ix+b_i\qquad
\bigl(x\in[c_{i-1},c_i)\cap\mathbb Q,\ 1\le i<r\bigr),
\]
最后一支采用 \([c_{r-1},c_r]\cap\mathbb Q\)。这样断点只属于一个明确分支，不需要暗中假设左右两支在断点处相等。若另行要求连续性，则必须单独验证接缝等式，不能把连续性当成“分段仿射”的定义附带物。

**命题 D6-P1（有理分段仿射映射的精确有限求值）。**

**模型与假设**：上述断点、系数和分支规则均为有理数据，给定 \(x_0\in J\)，并假设实际计算到的每一项都留在 \(J\) 内。

**结论**：对每个明确的有限上标 \(N\)，分支选择和
\[
x_0,x_1,\ldots,x_N
\]
都可由有限次有理比较、加法、乘法和除法精确确定；不存在舍入误差。若另有 \(f(J)\subseteq J\)，则同一规则对每个 \(N\) 都适用。

**证明**：对一个已有理数 \(x_n\)，至多比较 \(r\) 次即可找到唯一分支；有理数对该分支的仿射运算封闭，故 \(x_{n+1}\) 是有理数且可精确写出。对 \(n\) 作有限归纳即得轨道前缀。若已知整个 \(J\) 不变，则每一步的定义域条件自动满足。证毕。

**不可推出项**：有理轨道无限并不自动是有限状态轨道；分母可以增长。有界也不自动推出最终周期或稳定。D6-P1 只保证指定前缀可以无舍入地求值，不证明无限轨道收敛、进入循环或具有某种极限。

#### 1.2 有限不变集合上的首次重复

**命题 D6-P2（有限集合上的最终周期与正典参数；承接 D3-P1）。**

**模型与假设**：\(S\) 是有限集合，\(f:S\to S\)，\(x_0\in S\)，\(x_{n+1}=f(x_n)\)。设首次重复发生在时刻 \(t\)，即 \(x_t\) 等于某个更早的 \(x_s\)，且 \(t\) 是具备这种性质的最小正整数。

**结论**：首次重复中的较早下标必为 \(s=\mu\)，其中 \(\mu\) 是最小尾长；差 \(\lambda=t-s\) 是最小正周期，并且
\[
x_{\mu+\lambda}=x_\mu,\qquad
x_i\ne x_j\quad(0\le i<j<\mu+\lambda).
\]
从时刻 \(\mu\) 起，轨道以 \(\lambda\) 为周期重复。若首次重复算法逐一存储“值到最早下标”的映射，则第一次冲突便同时给出正典的 \((\mu,\lambda)\)。

**证明**：有限性保证至多列出 \(|S|+1\) 项就会重复，故 \(t\) 存在。首次性等价于 \(x_0,\ldots,x_{t-1}\) 两两不同。写 \(\mu=s\)、\(\lambda=t-s\)，则 \(x_{\mu+\lambda}=x_\mu\)。由此出发对步数归纳，确定性给出
\[
x_{n+\lambda}=x_n\qquad(n\ge\mu).
\]
所以 \(\mu\) 是尾长、\(\lambda\) 是周期。若环上有更小正周期 \(d<\lambda\)，则 \(x_{\mu+d}=x_\mu\) 会在时刻 \(\mu+d<t\) 造成更早重复，矛盾。若更早时刻 \(\mu'<\mu\) 已经进入某个最终周期，则 \(x_{\mu-1}\) 位于其自身轨道生成的环上；这个环经过 \(x_\mu\)，因而就是当前环，并会让 \(x_{\mu-1}\) 在 \(x_\mu,\ldots,x_{t-1}\) 中再次出现，违背首次性。故 \(\mu\) 与 \(\lambda\) 都是最小的。首次重复算法逐值保存最早下标，第一次冲突正好输出这组参数。证毕。

**不可推出项**：把 \(S\) 换成无限的有理区间后，不能仅凭精确性使用有限鸽巢。程序在一个有限网格上找到周期，只证明该网格、该映射和该起点的结果；它不证明网格外轨道，也不证明任意有理起点的周期。

#### 1.3 方法 M6-1：用精确分支表和首次重复表代替“看似如此”

**方法陈述**：先写出互斥且穷尽的分支；逐项记录输入、分支编号和精确输出；若状态集有限，再用首次重复求 \((\mu,\lambda)\)。把有限输出标为局部证据，把全称结论另交给归纳或 D6-P2。

**经典例题：帐篷映射与有限网格。** 在 \(J=[0,1]\cap\mathbb Q\) 上定义
\[
T(x)=
\begin{cases}
2x,&0\le x<\frac12,\\
2-2x,&\frac12\le x\le1.
\end{cases}
\]
从 \(x_0=1/5\) 出发得到
\[
\frac15,\ \frac25,\ \frac45,\ \frac25,\ \frac45,\ldots,
\]
故 \(\mu=1\)、\(\lambda=2\)。对有限集合
\[
G_m=\left\{\frac{k}{m}:0\le k\le m\right\},
\]
两支分别给出 \(2k/m\) 与 \(2(m-k)/m\)，故本例对每个正整数 \(m\) 都有 \(T(G_m)\subseteq G_m\)，D6-P2 对每条从 \(G_m\) 出发的轨道都适用。对一般分段仿射映射，这种网格不变性必须另行验证，不能由本例外推；\(m=5\) 的上述轨道只是其中一个可见实例。

**何时失效**：断点两边的公式若写反，整个轨道就会改变；只给绘图而不给断点归属，无法精确复现。若映射没有把有限网格映回自身，首次重复表可能在离开定义域后失效。即使所有轨道值都有理，只要状态集合无限，也不能把“尚未重复”解释成“永不重复”，更不能把一次重复之后的观察外推到别的起点。

#### 1.4 有理旋转：跳跃映射也能有完全的一般证明

对既约正有理数 \(\alpha=p/q\)，在 \([0,1)\cap\mathbb Q\) 上定义
\[
R_\alpha(x)=
\begin{cases}
x+\alpha,&0\le x<1-\alpha,\\
x+\alpha-1,&1-\alpha\le x<1.
\end{cases}
\]
这就是模 1 加 \(\alpha\) 的跳跃型分段仿射映射。

**命题 D6-P3（有理旋转的最小周期）。**

**模型与假设**：\(p,q\in\mathbb N\)，\(q>0\)，\(\gcd(p,q)=1\)，\(0<p/q<1\)，\(x_0\in[0,1)\cap\mathbb Q\)。

**结论**：对每个这样的有理起点，\(q\) 次迭代后回到起点，且最小正周期恰为 \(q\)。

**证明**：定义有理小数部分 \(\{y\}=y-\lfloor y\rfloor\)。分支规则归纳给出
\[
x_n=\left\{x_0+\frac{np}{q}\right\}.
\]
当 \(n=q\) 时，\(x_0+np/q=x_0+p\) 与 \(x_0\) 只差整数，故 \(x_q=x_0\)。若 \(x_n=x_0\)，则 \(np/q=x_n-x_0+\lfloor x_0+np/q\rfloor\) 是整数，故 \(q\mid np\)。由 \(\gcd(p,q)=1\) 得 \(q\mid n\)。因此任何回到起点的正时刻都是 \(q\) 的倍数，最小者为 \(q\)。证毕。

**不可推出项**：本命题完全在有理数内证明，不需要实数极限；但它不推广到无理 \(\alpha\)。无理旋转的稠密性等命题属于实分析或拓扑动力学接轨区。程序可以核对有限个 \(p,q,x_0\)，却不能取代上述互素论证。

### 2. 蛛网图：精确记账工具，不是收敛证明

#### 2.1 方法 M6-2：把竖直与水平线段分别写成轨道等式

**方法陈述**：对 \(x_{n+1}=f(x_n)\)，蛛网折线在第 \(n\) 步使用两个点
\[
V_n=(x_n,x_n),\qquad W_n=(x_n,x_{n+1}).
\]
从 \(V_n\) 竖直到 \(W_n\)，即把当前值代入 \(f\)；再水平到 \(V_{n+1}=(x_{n+1},x_{n+1})\)，即把输出重新放到横轴。若有理轨道的前缀已经精确求出，这些顶点也都是精确有理点。

**经典例题**：取 \(f(x)=(x+1)/2\)、\(x_0=0\)，前三次迭代为
\[
0,\ \frac12,\ \frac34,\ \frac78.
\]
相应折线顶点依次为
\[
(0,0),\ \left(0,\frac12\right),\
\left(\frac12,\frac12\right),\ \left(\frac12,\frac34\right),\
\left(\frac34,\frac34\right),\ \left(\frac34,\frac78\right).
\]
这张图帮助检查每次代入和坐标交换是否写对。若证明误差界，则仍须回到代数关系 \(1-f(x)=(1-x)/2\)，而不是测量图上距离。

另一个例子是 \(f(x)=1-x\)、\(x_0=0\)。轨道在 \(0,1\) 间交替，蛛网折线重复同一矩形。有限图既可展示接近不动点的轨道，也可展示周期来回；图形本身没有选择其中一种解释。

**何时失效**：截断图只包含有限个顶点，不能证明无限序列收敛，不能证明不动点存在，也不能排除以后离开图示区域。浮点绘图还可能把两个不同的有理点画成同一像素；即使使用精确顶点，视觉上的“越来越密”仍不是误差不等式。收敛结论必须另有证明，并写清所在数域和所用工具。

### 3. 压缩迭代：不动点存在与有限误差估计分开

#### 3.1 条件压缩不等式、唯一性与后验残差

**命题 D6-P4（不动点已存在时的有限误差界；标准压缩思想的初等有限片段，完整存在定理见 D6-J3）。**

**模型与假设**：\(S\subseteq\mathbb Q\)，\(f:S\to S\)，存在有理常数 \(0<q<1\)，使
\[
|f(x)-f(y)|\le q|x-y|\qquad(x,y\in S).
\]
**另外假设已经给定**一个不动点 \(x_*\in S\)，即 \(f(x_*)=x_*\)。轨道从 \(x_0\in S\) 出发。

**结论**：对所有非负整数 \(n,m\)，有
\[
\boxed{|x_n-x_*|\le q^n|x_0-x_*|},
\]
\[
\boxed{|x_{n+m}-x_n|\le
 q^n\frac{1-q^m}{1-q}|x_1-x_0|
 \le\frac{q^n}{1-q}|x_1-x_0|}.
\]
不动点在 \(S\) 中唯一。并且对任意 \(x\in S\)，后验残差估计成立：
\[
\boxed{|x-x_*|\le\frac{|x-f(x)|}{1-q}}.
\]

**证明**：由 \(x_{k+1}=f(x_k)\) 与 \(x_*=f(x_*)\)，
\[
|x_{k+1}-x_*|\le q|x_k-x_*|.
\]
对 \(k\) 归纳即得第一式。同理，相邻差满足
\[
|x_{j+2}-x_{j+1}|\le q|x_{j+1}-x_j|
\le q^{j+1}|x_1-x_0|.
\]
用三角不等式与有限几何和，
\[
|x_{n+m}-x_n|
\le\sum_{j=n}^{n+m-1}|x_{j+1}-x_j|
\le |x_1-x_0|\sum_{j=n}^{n+m-1}q^j,
\]
计算这个有限和即得第二式。若 \(y_*\) 也是不动点，则
\[
|x_*-y_*|=|f(x_*)-f(y_*)|\le q|x_*-y_*|,
\]
而 \(0<q<1\)，故只能有 \(x_*=y_*\)。最后，令 \(r=|x-f(x)|\)，则
\[
|x-x_*|\le |x-f(x)|+|f(x)-f(x_*)|
\le r+q|x-x_*|,
\]
移项并除以正数 \(1-q\) 即得残差界。证毕。

**不可推出项**：这些全部是有限不等式，不在有理数域中自行创造 \(x_*\)。第一式也不等于已经陈述实数极限；若要写 \(x_n\to x_*\)，还需说明所用数域、极限定义及 \(q^n\to0\) 的证明。第二式是有穷差估计，不自动把 \((x_n)\) 称为完备空间中的收敛列。残差小只能说明到已存在不动点的距离有上界，不能单独证明不动点存在。

#### 3.2 方法 M6-3：先列“存在性账户”，再列“误差账户”

**方法陈述**：把不动点论证拆成两栏。第一栏回答 \(x_*\) 从何而来：可以直接解出、由题目给定，或由实分析／完备度量空间定理提供。第二栏才使用 D6-P4 计算误差、唯一性和残差。若第一栏为空，不得用第二栏的误差变小来补齐存在性。

**经典例题**：在 \(S=\mathbb Q\cap[0,1]\) 上，\(f(x)=(x+1)/2\) 的不动点 \(1\) 可以直接解出，且
\[
|f(x)-f(y)|=\frac12|x-y|.
\]
从 \(x_0=0\) 出发，D6-P4 给出
\[
|x_n-1|\le2^{-n}.
\]
其实本例由 \(1-x_{n+1}=(1-x_n)/2\) 还得到精确等式 \(x_n=1-2^{-n}\)，所以该界不是只靠前若干项观察出来的。若在 \(x=3/4\) 处停止，残差为 \(|3/4-7/8|=1/8\)，后验界为
\[
|x-1|\le\frac{1/8}{1/2}=\frac14,
\]
本例恰好取等号。

**何时失效**：不知道不动点时，两个近似值很接近仍可能发生在没有不动点的空间中。即使实数完备化后存在极限，该极限也未必属于原来的有理集合。反之，若已经直接解出不动点，就不必为了使用有限误差估计而额外调用完整 Banach 定理。

#### 3.3 有理空间中的存在性缺口

**命题 D6-P5（有理压缩映射可以没有有理不动点）。**

**模型**：令
\[
S=\mathbb Q\cap[1,\frac32],\qquad
f(x)=x-\frac{x^2-2}{4}=\frac12+x-\frac{x^2}{4}.
\]

**结论**：\(f\) 把 \(S\) 映入 \(S\)，以 \(q=1/2\) 满足压缩不等式，但在 \(S\) 中没有不动点。

**证明**：有理数对多项式运算封闭，故只需核对范围与压缩。对 \(x,y\in S\)，
\[
f(x)-f(y)=(x-y)\left(1-\frac{x+y}{4}\right).
\]
由于 \(2\le x+y\le3\)，括号位于 \([1/4,1/2]\)，故
\[
|f(x)-f(y)|\le\frac12|x-y|.
\]
范围方面，
\[
f(x)-f(1)=(x-1)\left(1-\frac{x+1}{4}\right)\ge0,
\]
\[
f(\frac32)-f(x)=(\frac32-x)\left(1-\frac{x+\frac32}{4}\right)\ge0,
\]
所以
\[
\frac54=f(1)\le f(x)\le f(\frac32)=\frac{23}{16}<\frac32,
\]
从而 \(f(S)\subseteq S\)。若 \(x\in S\) 是不动点，则
\[
x=x-\frac{x^2-2}{4}
\quad\Longleftrightarrow\quad x^2=2.
\]
但 \(2\) 不是有理数的平方：若 \(2=(u/v)^2\) 且 \(u,v\) 为互素整数、\(v>0\)，则 \(u^2=2v^2\)，故 \(u\) 为偶数；代入又推出 \(v\) 为偶数，与互素矛盾。因此没有有理不动点。证毕。

**不可推出项**：本例不与 D6-P4 冲突，因为 D6-P4 明确以 \(x_*\) 已存在为前提。它也不否认实数中存在 \(\sqrt2\)；“实平方根存在”正是需要另行建立或引用的实数事实。有限程序只能核对选定有理点的范围、压缩和 \(f(x)\ne x\)，全称无不动点结论来自上述互素证明。

#### 3.4 不用对数的充分停止界

**命题 D6-P6（由 Bernoulli 不等式得到的充分停止指标）。**

**模型与假设**：在 D6-P4 的设定下，另有已知有理上界
\[
|x_0-x_*|\le E_0
\]
和有理容差 \(\varepsilon>0\)。这里继续使用 \(0<q<1\)。

**结论**：定义
\[
\boxed{N=\max\left\{0,\left\lceil
\frac{q}{1-q}\left(\frac{E_0}{\varepsilon}-1\right)
\right\rceil\right\}}.
\]
则对所有整数 \(n\ge N\)，都有
\[
q^nE_0\le\varepsilon,
\qquad\Longrightarrow\qquad |x_n-x_*|\le\varepsilon.
\]
这里 \(N\) 是充分指标，不声称为最小停止时刻。

**证明**：令
\[
h=\frac{1-q}{q}>0,
\qquad q=\frac1{1+h}.
\]
Bernoulli 不等式可由二项式展开或归纳得到：
\[
(1+h)^n\ge1+nh.
\]
因此
\[
q^n\le\frac1{1+nh}.
\]
若 \(n\ge N\)，由 \(N\) 的定义可得 \(1+nh\ge E_0/\varepsilon\)（右端小于 1 时结论直接成立），于是
\[
q^nE_0\le\frac{E_0}{1+nh}\le\varepsilon.
\]
再与 D6-P4 的第一式合并即可。证毕。

**不可推出项**：Bernoulli 估计通常宽松。例如 \(q=1/2\)、\(E_0=1\)、\(\varepsilon=1/1000\) 时，上述公式给出 \(N=999\)；而直接检查 \(2^{-n}\) 可知该误差表达式的最小非负指标是 \(10\)，因为 \(2^{-10}=1/1024\le1/1000\) 而 \(2^{-9}=1/512>1/1000\)。两者都正确，但回答的是“充分但较粗的保证”与“这个具体几何界的最小指标”两个不同问题。

#### 3.5 方法 M6-4：用可复核证书决定何时停止

**方法陈述**：若已有 \(q,x_*,E_0,\varepsilon\)，可用 D6-P6 给出事前指标；若已经算到当前近似 \(x\)，则直接计算残差 \(r=|x-f(x)|\)。当
\[
r\le(1-q)\varepsilon
\]
时，D6-P4 给出 \(|x-x_*|\le\varepsilon\)。整个停止证书只需精确有理运算。事前界便于预算，后验界利用当前状态；二者都不能填补不动点存在性缺口。

**经典例题**：继续取 \(f(x)=(x+1)/2\)、\(x_*=1\)、\(q=1/2\)。若要求 \(\varepsilon=1/100\)，则当前 \(x\) 的停止条件是
\[
|x-f(x)|\le\frac1{200}.
\]
在 \(x=99/100\) 处，\(f(x)=199/200\)，残差为 \(1/200\)，故证书恰好在这一点通过；实际距离 \(1/100\) 等于容差。

**何时失效**：若残差由浮点近似得到，就不再把有理等式直接套在浮点值上；必须另计舍入误差。若只有局部压缩常数，还须先证明当前点和后续轨道留在该局部区域。若 \(q\ge1\)，除以 \(1-q\) 的证书无效。

### 4. 实分析接轨区：把外加工具写到定理名称旁边

#### 4.1 接口 D6-J1：局部导数吸引判据

**命题 D6-J1（`REAL_ANALYSIS junction`；局部吸引的标准导数判据，本文重述并自证其分析推导）。**

**模型与假设**：\(I\subseteq\mathbb R\) 是区间，\(f:I\to I\)，\(x_*\in I\) 是已存在的不动点。\(f\) 在 \(x_*\) 的某个相对邻域内可微，\(f'\) 在 \(x_*\) 连续，并且
\[
|f'(x_*)|<1.
\]

**结论**：存在 \(\delta>0\)，使邻域
\[
U=(x_*-\delta,x_*+\delta)\cap I
\]
在 \(f\) 下不变；对每个 \(x_0\in U\)，实数轨道都收敛到 \(x_*\)，并有局部压缩误差界。

**证明**：选取 \(q\) 使 \(|f'(x_*)|<q<1\)。由 \(f'\) 在 \(x_*\) 连续，存在 \(\delta>0\)，使 \(x\in U\) 时 \(|f'(x)|\le q\)。对 \(x,y\in U\)，区间性质保证中值定理可用，故
\[
|f(x)-f(y)|\le q|x-y|.
\]
特别地，
\[
|f(x)-x_*|=|f(x)-f(x_*)|\le q|x-x_*|<\delta,
\]
所以 \(U\) 不变。对轨道反复使用该估计得 \(|x_n-x_*|\le q^n|x_0-x_*|\)。实数中 \(q^n\to0\)，故 \(x_n\to x_*\)。证毕。

**外加工具与不可推出项**：证明使用了导数连续性、中值定理和实数极限；UC Berkeley MA128A 2017 秋讲义的指定页也明确以这些工具处理不动点迭代。该判据给出局部而非全局吸引，并且仍以 \(x_*\) 存在为前提。边界 \(|f'(x_*)|=1\) 不在结论内：\(f(x)=x\) 的每一点都不动，而 \(f(x)=x+x^2\) 在 \(0\) 处导数为 1，从小的正数出发却会严格上升，不能统一宣称收敛到该不动点。

#### 4.2 接口 D6-J2：实数单调有界收敛

**命题 D6-J2（`REAL_ANALYSIS junction`；单调有界准则，教学背景见 Rudin 1976）。**

**模型与假设**：实数列 \((x_n)\) 非减且有上界，即 \(x_n\le x_{n+1}\)，且存在 \(B\) 使 \(x_n\le B\)。

**结论**：该实数列收敛，极限为其值集的上确界。

**接口证明**：实数完备性给出
\[
s=\sup\{x_n:n\in\mathbb N\}.
\]
对任意 \(\varepsilon>0\)，\(s-\varepsilon\) 不是上界，故存在 \(N\) 使 \(x_N>s-\varepsilon\)。当 \(n\ge N\) 时，非减性与上确界定义给出
\[
s-\varepsilon<x_N\le x_n\le s,
\]
所以 \(|x_n-s|<\varepsilon\)。证毕。非增有下界情形对 \(-x_n\) 应用同一结论。

**不可推出项**：核心是**上确界存在**，不是有限整数的逐项稳定。D5-P2 的有理例子 \(x_n=1-2^{-n}\) 在实数中可用本准则处理，但它在有理状态机上永不逐步稳定。不能把“实数中极限存在”改写为“有理轨道最终不变”，也不能仅凭有限前缀判断极限值。

#### 4.3 接口 D6-J3：完整 Banach 不动点定理

**命题 D6-J3（`REAL_ANALYSIS junction`；原始归属 Banach 1922，以下为标准证明路线的重述，不声称核读原文全文）。**

**模型与假设**：\((X,d)\) 是非空完备度量空间，\(f:X\to X\)，存在 \(0<q<1\) 使
\[
d(f(x),f(y))\le qd(x,y)\qquad(x,y\in X).
\]

**结论**：\(f\) 有唯一不动点 \(x_*\)。对任意 \(x_0\in X\)，由 \(x_{n+1}=f(x_n)\) 生成的序列收敛到 \(x_*\)，并满足相应的几何误差界。

**接口证明**：把 D6-P4 的绝对值证明改写为度量形式，先得到
\[
d(x_{n+m},x_n)\le\frac{q^n}{1-q}d(x_1,x_0).
\]
由 \(q^n\to0\)，该序列是 Cauchy 列。完备性给出极限 \(x_*\in X\)。压缩条件使 \(f\) 连续，因此
\[
x_*=\lim x_{n+1}=\lim f(x_n)=f(x_*).
\]
唯一性与误差估计再按 D6-P4 的同一不等式得到。证毕。

**不可推出项**：与第 3 节相比，新增的不是代数技巧，而是 **Cauchy 列、完备性和极限**。若 \(X\) 是有理区间且不完备，证明在“完备性给出极限”处停止；D6-P5 正说明这一步不能被删除。Banach 1922 的书目归属也不等于本项目已经逐页复核其原始证明。

#### 4.4 接口 D6-J4：Sharkovskii 定理与 Li–Yorke 的分离归属

在正整数上采用 Sharkovskii 序
\[
3\triangleright5\triangleright7\triangleright\cdots
\triangleright2\cdot3\triangleright2\cdot5\triangleright\cdots
\triangleright2^2\cdot3\triangleright2^2\cdot5\triangleright\cdots
\triangleright\cdots\triangleright2^3\triangleright2^2\triangleright2\triangleright1.
\]
其中先列奇数 \(3,5,7,\ldots\)，再列它们乘以 \(2\)、乘以 \(2^2\)，依此类推，最后按降幂列出纯二的幂。

**命题 D6-J4（外部专门定理；forcing 与 realization 两部分；原始归属 Sharkovskii 1964，证明工具接口见 Burns–Hasselblatt 2008 作者稿 §§1—2）。**

**模型与结论**：对闭实区间上的连续自映射 \(f\)：

1. **forcing**：若 \(f\) 有最小正周期 \(m\) 的点，且 \(m\triangleright n\)，则 \(f\) 也有最小正周期 \(n\) 的点。
2. **realization／尖锐性**：对每个正整数 \(n\)，存在连续区间映射具有最小正周期 \(n\) 的点，却没有任何满足 \(m\triangleright n\) 的最小正周期 \(m\)。

**证明状态与出处**：本章不复证全定理，保留为外部定理接口。Burns–Hasselblatt 2011 正式论文题名为“The Sharkovsky Theorem: A Natural Direct Proof”；实际核读的 2008 作者稿第 1 节区分 Theorem 1.1（forcing）与 Theorem 1.2（realization），第 2 节明确使用连续性和介值定理，Lemma 2.2、2.3 使用区间覆盖工具。因此“自然直接证明”不等于本项目意义下的严格初等核心证明。

**不可推出项**：连续性不是装饰假设，不能把这个定理直接用于任意有理分段映射或有限网格映射。周期 3 位于序列最前，所以连续区间映射一旦有最小周期 3，就有所有正整数最小周期；但反向不成立，例如最小周期 6 不强制最小周期 3。Li–Yorke 1975《Period Three Implies Chaos》与 Sharkovskii 1964 是不同论文：前者题名和研究范围还包括混沌，不能只写成对周期三特例的一次重新归属，更不能抹去后者的时间优先权。

#### 4.5 方法 M6-5：引用外部定理前逐项检查模型接口

**方法陈述**：按以下顺序审查：对象是有理还是实数；集合是否完备；映射是否连续；周期指“回到起点”还是“最小正周期”；结论是局部还是全局；存在性是否由另一条定理提供；是否用了选择工具。任何一项改变，都要重新核查定理，而不是保留结论、删去假设。

**经典例题**：若一个连续区间映射有最小周期 3，D6-J4 给出最小周期 6。若只有帐篷映射在某个有理网格上的周期 3 轨道，则还必须说明如何把该有限观察嵌入满足全定理假设的连续区间映射，不能把有限表直接叫作 Sharkovskii 定理的证明。类似地，D6-P3 的旋转周期是有理代数结论，与 Sharkovskii 的连续区间 forcing 不互相替代。

**何时失效**：把“连续”换成“分段仿射”不够，因为跳跃型分段仿射可以不连续；把“实闭区间”换成“有理区间”也不够，因为介值与完备性会失效。把最小周期写成“某次回到起点”还可能把一个非最小回返误认为周期结论。

### 5. Cauchy 方程：同一公式，三个逻辑层级

#### 5.1 有理数域上的初等片段

**命题 D6-P7（有理 Cauchy 方程的全部解）。**

**模型与假设**：函数 \(f:\mathbb Q\to\mathbb Q\) 满足
\[
f(x+y)=f(x)+f(y)\qquad(x,y\in\mathbb Q).
\]

**结论**：存在 \(c\in\mathbb Q\)，使
\[
\boxed{f(q)=cq\qquad(q\in\mathbb Q)},
\]
并且 \(c=f(1)\)。反之，每个这种线性函数都满足方程。

**证明**：先由
\[
f(0)=f(0+0)=f(0)+f(0)
\]
得 \(f(0)=0\)，再由 \(0=f(x+(-x))=f(x)+f(-x)\) 得 \(f(-x)=-f(x)\)。对自然数 \(n\) 归纳，
\[
f(nx)=nf(x),
\]
负整数情形由奇性得到。现在写 \(q=m/n\)，其中 \(m\in\mathbb Z\)、\(n\in\mathbb N\setminus\{0\}\)。则
\[
nf(q)=f(nq)=f(m)=mf(1),
\]
除以 \(n\) 得 \(f(q)=qf(1)\)。反向代入直接验证加性。证毕。

**不可推出项**：证明只使用整数归纳、相反数和除以非零整数，因此属于初等核心。它不能未经补充就搬到 \(f:\mathbb R\to\mathbb R\)，因为不能用一个正整数直接“除出”任意实数对有理数的表达。也不能由此断言实数域无正则性时仍只有线性解。

#### 5.2 接口 D6-J5：实数正则性与 Hamel 基分别陈述

**命题 D6-J5（两个不同层级：连续正则性为 `REAL_ANALYSIS junction`；无正则性构造为 `CHOICE junction`）。**

**第一部分：连续性假设。** 若 \(f:\mathbb R\to\mathbb R\) 满足同一加性方程且连续，则
\[
f(x)=xf(1)\qquad(x\in\mathbb R).
\]

**接口证明**：D6-P7 的归纳与除法同样给出 \(f(q)=qf(1)\) 对所有 \(q\in\mathbb Q\) 成立。固定实数 \(x\)，由有理数在实数中的稠密性取 \(q_k\in\mathbb Q\) 使 \(q_k\to x\)。连续性给出
\[
f(x)=\lim_{k\to\infty}f(q_k)
=\lim_{k\to\infty}q_kf(1)=xf(1).
\]
这里新增了有理稠密性、实数极限和连续性，不属于有理片段本身。证毕。

**第二部分：无正则性时的标准构造。** 在通常的选择公理框架下，把 \(\mathbb R\) 看作 \(\mathbb Q\) 上的向量空间，并取一个 Hamel 基 \(B\)。任意指定每个基向量 \(b\in B\) 的函数值，再按有限有理系数线性组合扩张：
\[
f\left(\sum_{b\in B}q_bb\right)=\sum_{b\in B}q_bf(b),
\]
其中每个和只有有限个非零项。这样得到实数上的加性函数。若对至少两个基向量的赋值不服从同一个实斜率关系，所得函数就不是 \(x\mapsto cx\)。因此“加性”本身不能替代连续性正则性。

**工具边界与出处**：Hamel 基存在性和上述任选基值的标准构造使用选择工具，本章不把其存在性当作初等核心自证结果。Hamel 1905 只作原始历史入口；Kuczma 2009 第 2 版与 Aczél–Dhombres 1989 只按共享文献中登记的等级使用，未把书目元数据冒充具体页内证明。这里不作“选择公理首次在初等问题中现身”的史学全称断言，也不断言 Hamel 基存在性或 Cauchy 实解问题与完整选择公理等价。

**不可推出项**：有理线性、连续实解线性和无正则性实解的构造是三条不同陈述。删除“连续”后不能保留第一部分的证明；拒绝或弱化选择工具时，也不能把第二部分的无条件存在性原样搬走。反之，存在病态解不妨碍在额外连续性假设下得到完全线性的分类。

### 6. 证据边界总表

| 对象 | 本章状态 | 有限程序可以做什么 | 有限程序不能证明什么 |
|---|---|---|---|
| 分支求值与截断轨道 | D6-P1，一般证明；实例为 `FINITE_COMPUTED local` | 精确比较分支、逐项对照闭式 | 任意无限轨道的收敛或稳定性 |
| 有限集合首次重复 | D6-P2，一般证明 | 在给定有限映射上核对正典 \((\mu,\lambda)\) | 无限有理状态集上的最终周期 |
| 有理旋转 | D6-P3，互素与整除的一般证明 | 核对有限个 \(p,q,x_0\) 的前缀 | 无理旋转的稠密性 |
| 条件压缩与残差 | D6-P4、D6-P6，一般证明 | 核对指定 \(q,n,m,E_0,\varepsilon\) 的精确不等式 | 不动点存在、实数完备性 |
| 蛛网图 | 精确顶点记账 | 生成并核对有限顶点 | 把视觉趋势升级为收敛证明 |
| 导数、单调有界、Banach | D6-J1—D6-J3，`REAL_ANALYSIS junction` | 不由本章程序验证外加分析工具 | 删除连续性或完备性后保留结论 |
| Sharkovskii | D6-J4，外部专门定理 | 核对有限周期表，仅供算术对照 | 全定理、连续性作用或 realization |
| Cauchy／Hamel | D6-P7 初等核心；D6-J5 分层接口 | 核对有限有理代入 | 全实解分类或 Hamel 基存在性 |

本章没有浮点实验，也没有外部计算机辅助证明、预印本主张或开放状态判断。独立验算程序见[《接轨边界与精确区间迭代独立验算》](../验证·Verification/接轨边界与精确区间迭代独立验算·Junction%20Boundaries%20and%20Exact%20Interval%20Iteration%20Independent%20Checks.py)，真实输出和复跑范围见[《验证记录》](../验证·Verification/接轨边界与精确区间迭代验证记录·Junction%20Boundaries%20and%20Exact%20Interval%20Iteration%20Verification%20Log.md)。

### 7. 习题

**R6-1（精确帐篷轨道）**：在本文帐篷映射 \(T\) 下，从 \(x_0=1/5\) 出发，列出直到首次重复的轨道，并给出 \((\mu,\lambda)\)。

**R6-2（跳跃旋转）**：取 \(\alpha=2/5\)、\(x_0=1/10\)。求最小正周期及 \(x_7\)，不得用浮点小数。

**R6-3（首次重复）**：在 \(S=\{0,1,2\}\) 上，\(f(0)=1\)、\(f(1)=2\)、\(f(2)=1\)。分别求从 0 和 1 出发的 \((\mu,\lambda)\)，并解释为什么第一个映射不是单射却没有破坏首次重复算法。

**R6-4（蛛网记账）**：对 \(f(x)=1-x\)、\(x_0=1/4\)，写出 \(V_0,W_0,V_1,W_1,V_2\)。这段折线能否证明轨道收敛？

**R6-5（误差与残差）**：在 \(S=\mathbb Q\cap[0,1]\) 上取 \(f(x)=(x+1)/2\)、\(x_0=0\)。写出到已存在不动点的误差界，并在 \(x=3/4\) 处计算后验残差界；核对它是否取等号。

**R6-6（唯一性）**：只使用 \(0<q<1\) 和压缩不等式，证明两个不动点必相同。指出证明在哪一步使用了 \(q<1\)。

**R6-7（充分界不等于最小界）**：对 \(q=1/2\)、\(E_0=1\)、\(\varepsilon=1/1000\)，计算 D6-P6 的 \(N\)，再独立求使 \(q^nE_0\le\varepsilon\) 的最小非负整数 \(n\)。

**R6-8（存在性缺口）**：对 D6-P5 的 \(f\)，验证 \(f(1)=5/4\)、\(f(3/2)=23/16\)，并用互素性证明不存在有理不动点。说明为什么逐步迭代仍全都精确有理，却不能据此产生有理不动点。

**R6-9（单调且永不稳定的有理轨道）**：对 \(x_n=1-2^{-n}\)，精确计算 \(x_{n+1}-x_n\)，证明没有 \(N\) 使 \(x_N=x_{N+1}\)。它是否与 D6-J2 矛盾？

**R6-10（Sharkovskii 序）**：对连续区间映射，分别回答：最小周期 3 是否强制最小周期 6？最小周期 6 是否强制最小周期 3？必须说明 forcing 的方向，不能只列举一张有限周期表。

**R6-11（有理 Cauchy）**：若 \(f:\mathbb Q\to\mathbb Q\) 加性且 \(f(1)=4\)，求 \(f(-5/6)\)。写出用到的整数倍与除法步骤。

**R6-12（层级辨别）**：把下列说法分别改写成合法结论或指出其错误：甲、有理加性函数必为有理齐次线性；乙、连续实加性函数必为实线性；丙、不用任何正则性也只能得到实线性解；丁、Cauchy 方程证明选择公理首次在初等问题中出现。

### 8. 同步解答

**R6-1 解答**：轨道为
\[
\frac15,\ \frac25,\ \frac45,\ \frac25.
\]
首次重复在 \(t=3\)，较早下标为 \(s=1\)，故
\[
(\mu,\lambda)=(1,2).
\]
此后在 \(2/5\) 与 \(4/5\) 之间交替。

**R6-2 解答**：\(2/5\) 已既约，D6-P3 给出最小正周期 \(5\)。并且
\[
x_7=\left\{\frac1{10}+7\cdot\frac25\right\}
=\left\{\frac{29}{10}\right\}=\frac9{10}.
\]
这里花括号是精确有理小数部分，不是近似小数。

**R6-3 解答**：从 0 出发得到
\[
0,1,2,1,
\]
故 \((\mu,\lambda)=(1,2)\)。从 1 出发得到
\[
1,2,1,
\]
故 \((\mu,\lambda)=(0,2)\)。虽然 \(f(0)=f(2)=1\)，映射不是单射，但算法只沿前向轨道记录已见值和最早下标，不需要反推前驱；D6-P2 的首次性论证也不使用单射性。

**R6-4 解答**：轨道为 \(1/4,3/4,1/4\)，所以
\[
V_0=(\frac14,\frac14),\quad W_0=(\frac14,\frac34),\quad
V_1=(\frac34,\frac34),\quad W_1=(\frac34,\frac14),\quad
V_2=(\frac14,\frac14).
\]
这段折线只证明有限项按规则交替，不能证明收敛；事实上此处已经显示一个二周期。即使另一幅图看似趋近某点，也仍需独立误差证明。

**R6-5 解答**：不动点为 \(1\)，压缩常数 \(q=1/2\)，故
\[
|x_n-1|\le2^{-n}.
\]
在 \(x=3/4\) 处，\(f(x)=7/8\)，残差 \(r=1/8\)，所以
\[
|x-1|\le\frac{r}{1-q}=\frac14.
\]
实际 \(|3/4-1|=1/4\)，故取等号。

**R6-6 解答**：若 \(f(u)=u\)、\(f(v)=v\)，则
\[
|u-v|=|f(u)-f(v)|\le q|u-v|.
\]
移项得 \((1-q)|u-v|\le0\)。正是 \(q<1\) 给出 \(1-q>0\)，再结合距离非负得 \(|u-v|=0\)，即 \(u=v\)。若 \(q=1\)，最后一步不能推出距离为零。

**R6-7 解答**：D6-P6 给出
\[
N=\left\lceil\frac{1/2}{1/2}(1000-1)\right\rceil=999.
\]
另一方面，\(2^{-10}=1/1024\le1/1000\)，而 \(2^{-9}=1/512>1/1000\)，且 \(2^{-n}\) 严格递减，所以最小非负指标为 \(10\)。999 仍是有效充分界，只是远远不尖锐。

**R6-8 解答**：直接代入得
\[
f(1)=\frac12+1-\frac14=\frac54,
\qquad
f(\frac32)=\frac12+\frac32-\frac{9}{16}=\frac{23}{16}.
\]
若 \(x=f(x)\)，则 \(x^2=2\)。若有理解 \(u/v\) 已约成最简，则 \(u^2=2v^2\)，所以 \(u\) 为偶数；写 \(u=2k\) 后得 \(2k^2=v^2\)，又使 \(v\) 为偶数，矛盾。迭代始终有理只是因为多项式保持有理数；它并不创造满足 \(x^2=2\) 的有理值。完备实数中的根是否存在是另一条接口问题。

**R6-9 解答**：
\[
x_{n+1}-x_n=(1-2^{-(n+1)})-(1-2^{-n})=2^{-(n+1)}>0.
\]
所以每一项都严格小于下一项，不存在 \(x_N=x_{N+1}\)。这不与 D6-J2 矛盾：D6-J2 讨论实数列的极限，本例在实数中确实以 1 为极限；“有极限”不等于“有限步后逐项稳定”，更不等于 D5-P2 的有限整数模型。

**R6-10 解答**：最小周期 3 **强制**最小周期 6，因为
\[
3\triangleright5\triangleright7\triangleright\cdots\triangleright2\cdot3=6.
\]
最小周期 6 **不强制**最小周期 3，因为 3 在 Sharkovskii 序中位于 6 之前，forcing 只向序列后方传递；realization 部分还保证存在具有周期 6 而没有序列中更早周期的连续区间映射。有限程序观察不能替代这两条全定理。

**R6-11 解答**：先用
\[
f(5)=5f(1)=20,
\qquad
6f(\frac56)=f(5)=20,
\]
得 \(f(5/6)=10/3\)。再由奇性，
\[
f(-\frac56)=-f(\frac56)=-\frac{10}{3}.
\]
也可直接由 D6-P7 写成 \(4\cdot(-5/6)\)。

**R6-12 解答**：甲合法，精确形式是 D6-P7 的 \(f(q)=qf(1)\)。乙合法，但必须保留连续性，证明使用有理稠密性与实数极限，即 D6-J5 第一部分。丙错误；在通常选择公理框架下，Hamel 基可产生非线性实加性函数，所以无正则性时不能作此分类。丁没有据此成立：一个具体方程的解法分层不能证明某项工具的史学“首次”，本章明确删除这种未经证明的全称断言。

### 9. 本轮完成边界

第 6 轮完成了有理分段仿射映射的精确模型、有限首次重复、旋转最小周期、蛛网图的非证明地位、条件压缩有限误差与残差、无对数充分停止界、有理无不动点反例和有理 Cauchy 分类；同时把局部导数判据、实数单调有界、完整 Banach、Sharkovskii 与实数 Cauchy／Hamel 分层放入接轨区。局部完成不预授 B2 整支 L1／L2／L3／L4，也不自动启动第 7 轮。

## English Version

### 0. Document Status, Models, and Evidence Levels

This is the Round-6 unit of the B2 treatise *Iteration and Recurrence*. Its task is not to turn “iteration converges” into an intuition, but to separate three different activities: exact finite computation with rational data; error estimates that remain valid step by step once a fixed point already exists; and junction theorems that require real completeness, continuity, or choice machinery. The language of states, orbits, least periods, and first repetition continues [*Axioms and Definitions*](公理与定义·Axioms%20and%20Definitions.md) and [*Finite States and Functional Graphs*](有限状态与函数图·Finite%20States%20and%20Functional%20Graphs.md). Affine normalization continues D5-P8, and the distinction between finite-integer stabilization and real monotone convergence continues D5-P2.

Unless expressly marked otherwise, the core model in this chapter is a rational set \(S\subseteq\mathbb Q\), a map \(f:S\to S\), and an orbit generated by
\[
x_0\in S,\qquad x_{n+1}=f(x_n).
\]
All coefficients, breakpoints, tolerances, and orbit values can be represented exactly as rationals. If an “interval” is written as \(J=[a,b]\cap\mathbb Q\), it means only this ordered subset of rational points; it carries neither the completeness nor the intermediate-value properties of a closed real interval, and no stationary geometric intuition is attached to it.

The evidence labels are:

- **General proof**: valid for all permitted parameters under the stated model and hypotheses; D6-P1–D6-P7 belong to this level.
- **`FINITE_COMPUTED local`**: an exact rational program checks specified branches, grids, prefixes, or parameters; finite passage is not promoted to a universal theorem.
- **`REAL_ANALYSIS junction`**: real completeness, limits, the intermediate value theorem, the mean value theorem, or derivative continuity is used; D6-J1–D6-J4 belong to this level or to a further specialized theory.
- **`CHOICE junction`**: Hamel bases and choice machinery are involved; the part of D6-J5 without regularity belongs to this level.

For bibliographic interfaces, see [*Monographs and Primary Sources*](../专著与原始文献·Monographs%20and%20Primary%20Sources.md), v0.6. Rudin supplies the background for monotone bounded real sequences and completeness. Banach 1922 supplies only the original attribution of the full theorem. Sections 1–2 of the 2008 Burns–Hasselblatt author manuscript support the dependence of a Sharkovskii proof on continuity and intermediate-value tools. Pages 11–12 and 54–55 of the UC Berkeley MA128A Week-3 handout, Fall 2017, support the tool boundary for the intermediate value theorem, mean value theorem, and derivative continuity. Every reading level is limited by that bibliography; bibliographic data do not imply that a proof has been elementarized.

### 1. Rational Piecewise-Affine Maps: Fix the Branches Before Discussing Orbits

#### 1.1 Exact Evaluation and Finite Orbit Records

Let there be rational breakpoints
\[
c_0<c_1<\cdots<c_r
\]
and rational coefficients \(a_i,b_i\). On \(J=[c_0,c_r]\cap\mathbb Q\), write the nonoverlapping branches as
\[
f(x)=a_ix+b_i\qquad
\bigl(x\in[c_{i-1},c_i)\cap\mathbb Q,\ 1\le i<r\bigr),
\]
with the last branch using \([c_{r-1},c_r]\cap\mathbb Q\). Thus each breakpoint belongs to exactly one explicit branch, and no hidden assumption is needed that the left and right formulas agree there. If continuity is additionally required, the matching equations at the joints must be checked separately; continuity is not an automatic part of “piecewise affine.”

**Proposition D6-P1 (Exact finite evaluation of a rational piecewise-affine map).**

**Model and hypotheses**: The breakpoints, coefficients, and branch rule above are rational data. A point \(x_0\in J\) is given, and every term actually computed is assumed to remain in \(J\).

**Conclusion**: For every specified finite superscript \(N\), branch selection and
\[
x_0,x_1,\ldots,x_N
\]
are determined exactly by finitely many rational comparisons, additions, multiplications, and divisions; there is no rounding error. If it is additionally known that \(f(J)\subseteq J\), the same rule applies for every \(N\).

**Proof**: For an existing rational \(x_n\), at most \(r\) comparisons find its unique branch. The rationals are closed under the affine operations on that branch, so \(x_{n+1}\) is rational and can be written exactly. Finite induction on \(n\) gives the orbit prefix. If the whole of \(J\) is known to be invariant, the domain condition at every step is automatic. QED.

**What does not follow**: An infinite rational orbit is not automatically a finite-state orbit; denominators may grow. Boundedness also implies neither eventual periodicity nor stabilization. D6-P1 guarantees only that a specified prefix can be evaluated without rounding. It proves neither convergence, entry into a cycle, nor existence of a limit for the infinite orbit.

#### 1.2 First Repetition on a Finite Invariant Set

**Proposition D6-P2 (Eventual periodicity and canonical parameters on a finite set; continuing D3-P1).**

**Model and hypotheses**: \(S\) is finite, \(f:S\to S\), \(x_0\in S\), and \(x_{n+1}=f(x_n)\). Let the first repetition occur at time \(t\): \(x_t\) equals some earlier \(x_s\), and \(t\) is the least positive integer with this property.

**Conclusion**: The earlier index at the first repetition is necessarily \(s=\mu\), where \(\mu\) is the least tail length; the difference \(\lambda=t-s\) is the least positive period, and
\[
x_{\mu+\lambda}=x_\mu,\qquad
x_i\ne x_j\quad(0\le i<j<\mu+\lambda).
\]
From time \(\mu\) onward, the orbit repeats with period \(\lambda\). If a first-repetition algorithm stores a map from each value to its earliest index, the first collision yields the canonical pair \((\mu,\lambda)\).

**Proof**: Finiteness guarantees a repetition after listing at most \(|S|+1\) terms, so \(t\) exists. Firstness is equivalent to pairwise distinctness of \(x_0,\ldots,x_{t-1}\). Write \(\mu=s\) and \(\lambda=t-s\), so that \(x_{\mu+\lambda}=x_\mu\). Induction on the number of steps from this equality, using determinism, gives
\[
x_{n+\lambda}=x_n\qquad(n\ge\mu).
\]
Thus \(\mu\) is a tail length and \(\lambda\) is a period. If the cycle had a smaller positive period \(d<\lambda\), then \(x_{\mu+d}=x_\mu\) would cause an earlier repetition at time \(\mu+d<t\), a contradiction. If an earlier time \(\mu'<\mu\) already lay on an eventually periodic tail, then \(x_{\mu-1}\) would lie on the cycle generated by its own orbit. That cycle passes through \(x_\mu\), hence is the current cycle and would make \(x_{\mu-1}\) reappear among \(x_\mu,\ldots,x_{t-1}\), contrary to firstness. Therefore both \(\mu\) and \(\lambda\) are minimal. A first-repetition algorithm stores the earliest index for each value, and its first collision returns exactly these parameters. QED.

**What does not follow**: After replacing \(S\) by an infinite rational interval, exactness alone does not permit the finite pigeonhole argument. A period found by a program on a finite grid proves only the result for that grid, map, and initial point. It proves nothing about orbits outside the grid or about arbitrary rational initial points.

#### 1.3 Method M6-1: Replace “It Looks Like This” by Exact Branch and First-Repetition Tables

**Method statement**: First write mutually exclusive and exhaustive branches. Record the input, branch number, and exact output term by term. If the state set is finite, use first repetition to find \((\mu,\lambda)\). Label finite output as local evidence, and assign universal conclusions separately to induction or D6-P2.

**Classical example: the tent map and finite grids.** Define on \(J=[0,1]\cap\mathbb Q\)
\[
T(x)=
\begin{cases}
2x,&0\le x<\frac12,\\
2-2x,&\frac12\le x\le1.
\end{cases}
\]
Starting from \(x_0=1/5\) gives
\[
\frac15,\ \frac25,\ \frac45,\ \frac25,\ \frac45,\ldots,
\]
so \(\mu=1\) and \(\lambda=2\). For the finite set
\[
G_m=\left\{\frac{k}{m}:0\le k\le m\right\},
\]
the two branches give \(2k/m\) and \(2(m-k)/m\), respectively. Hence this example satisfies \(T(G_m)\subseteq G_m\) for every positive integer \(m\), and D6-P2 applies to every orbit starting in \(G_m\). For a general piecewise-affine map, such grid invariance must be checked separately rather than extrapolated from this example; the orbit above for \(m=5\) is only one visible instance.

**When it fails**: Reversing the formulas on the two sides of a breakpoint changes the entire orbit. Supplying a picture without assigning the breakpoint does not determine an exact computation. If the map does not send a finite grid back into itself, a first-repetition table may fail after leaving the domain. Even if every orbit value is rational, an infinite state set does not permit “no repetition yet” to be read as “no repetition ever,” nor does one repeated orbit justify extrapolation to another initial point.

#### 1.4 Rational Rotation: A Jump Map with a Complete General Proof

For a reduced positive rational \(\alpha=p/q\), define on \([0,1)\cap\mathbb Q\)
\[
R_\alpha(x)=
\begin{cases}
x+\alpha,&0\le x<1-\alpha,\\
x+\alpha-1,&1-\alpha\le x<1.
\end{cases}
\]
This is a jump-type piecewise-affine map given by addition of \(\alpha\) modulo 1.

**Proposition D6-P3 (Least period of a rational rotation).**

**Model and hypotheses**: \(p,q\in\mathbb N\), \(q>0\), \(\gcd(p,q)=1\), \(0<p/q<1\), and \(x_0\in[0,1)\cap\mathbb Q\).

**Conclusion**: For every such rational initial point, the orbit returns after \(q\) iterations, and its least positive period is exactly \(q\).

**Proof**: Define the rational fractional part by \(\{y\}=y-\lfloor y\rfloor\). Induction using the branch rule gives
\[
x_n=\left\{x_0+\frac{np}{q}\right\}.
\]
When \(n=q\), the numbers \(x_0+np/q=x_0+p\) and \(x_0\) differ by an integer, so \(x_q=x_0\). If \(x_n=x_0\), then \(np/q=x_n-x_0+\lfloor x_0+np/q\rfloor\) is an integer, so \(q\mid np\). Since \(\gcd(p,q)=1\), it follows that \(q\mid n\). Therefore every positive return time is a multiple of \(q\), and the least one is \(q\). QED.

**What does not follow**: This proposition is proved entirely within the rationals and needs no real limit, but it does not extend to irrational \(\alpha\). Statements such as density for irrational rotations belong to real-analysis or topological-dynamics junctions. A program may check finitely many \(p,q,x_0\), but it does not replace the coprimality argument above.

### 2. Cobweb Diagrams: Exact Bookkeeping, Not a Convergence Proof

#### 2.1 Method M6-2: Write Vertical and Horizontal Segments as Separate Orbit Equations

**Method statement**: For \(x_{n+1}=f(x_n)\), the \(n\)-th step of a cobweb polyline uses the two points
\[
V_n=(x_n,x_n),\qquad W_n=(x_n,x_{n+1}).
\]
Move vertically from \(V_n\) to \(W_n\), thereby substituting the current value into \(f\); then move horizontally to \(V_{n+1}=(x_{n+1},x_{n+1})\), thereby placing the output back on the horizontal axis. If a prefix of the rational orbit has already been computed exactly, all these vertices are exact rational points.

**Classical example**: Take \(f(x)=(x+1)/2\) and \(x_0=0\). The first three iterates are
\[
0,\ \frac12,\ \frac34,\ \frac78.
\]
The successive polyline vertices are
\[
(0,0),\ \left(0,\frac12\right),\
\left(\frac12,\frac12\right),\ \left(\frac12,\frac34\right),\
\left(\frac34,\frac34\right),\ \left(\frac34,\frac78\right).
\]
The picture helps check whether each substitution and coordinate exchange has been written correctly. To prove an error bound, one must nevertheless return to the algebraic relation \(1-f(x)=(1-x)/2\), not measure distances in the drawing.

Another example is \(f(x)=1-x\) with \(x_0=0\). The orbit alternates between \(0,1\), and the cobweb polyline repeats one rectangle. A finite picture can display either an orbit approaching a fixed point or a periodic back-and-forth; the picture itself does not choose between these interpretations.

**When it fails**: A truncated picture contains only finitely many vertices. It cannot prove convergence of an infinite sequence, existence of a fixed point, or exclusion of a later exit from the displayed region. Floating-point plotting may also draw two distinct rationals as the same pixel; even with exact vertices, a visual impression of “getting denser” is still not an error inequality. A convergence conclusion requires a separate proof stating its number system and tools.

### 3. Contractive Iteration: Separate Fixed-Point Existence from Finite Error Estimates

#### 3.1 Conditional Contraction Inequalities, Uniqueness, and an A Posteriori Residual

**Proposition D6-P4 (Finite error bounds when a fixed point already exists; the elementary finite fragment of the standard contraction idea, with the full existence theorem in D6-J3).**

**Model and hypotheses**: Let \(S\subseteq\mathbb Q\) and \(f:S\to S\). Suppose that a rational constant \(0<q<1\) satisfies
\[
|f(x)-f(y)|\le q|x-y|\qquad(x,y\in S).
\]
**Assume in addition that a fixed point** \(x_*\in S\) **has already been given**, so \(f(x_*)=x_*\). The orbit starts at \(x_0\in S\).

**Conclusion**: For all nonnegative integers \(n,m\),
\[
\boxed{|x_n-x_*|\le q^n|x_0-x_*|},
\]
\[
\boxed{|x_{n+m}-x_n|\le
 q^n\frac{1-q^m}{1-q}|x_1-x_0|
 \le\frac{q^n}{1-q}|x_1-x_0|}.
\]
The fixed point in \(S\) is unique. Moreover, for every \(x\in S\), the a posteriori residual estimate holds:
\[
\boxed{|x-x_*|\le\frac{|x-f(x)|}{1-q}}.
\]

**Proof**: From \(x_{k+1}=f(x_k)\) and \(x_*=f(x_*)\),
\[
|x_{k+1}-x_*|\le q|x_k-x_*|.
\]
Induction on \(k\) gives the first formula. Similarly, successive differences satisfy
\[
|x_{j+2}-x_{j+1}|\le q|x_{j+1}-x_j|
\le q^{j+1}|x_1-x_0|.
\]
The triangle inequality and a finite geometric sum give
\[
|x_{n+m}-x_n|
\le\sum_{j=n}^{n+m-1}|x_{j+1}-x_j|
\le |x_1-x_0|\sum_{j=n}^{n+m-1}q^j,
\]
and evaluating this finite sum gives the second formula. If \(y_*\) is also a fixed point, then
\[
|x_*-y_*|=|f(x_*)-f(y_*)|\le q|x_*-y_*|,
\]
and \(0<q<1\) forces \(x_*=y_*\). Finally, put \(r=|x-f(x)|\). Then
\[
|x-x_*|\le |x-f(x)|+|f(x)-f(x_*)|
\le r+q|x-x_*|,
\]
and moving the last term and dividing by the positive number \(1-q\) give the residual bound. QED.

**What does not follow**: These are all finite inequalities; they do not create \(x_*\) within the rationals. Nor is the first formula by itself a statement about a real limit. To write \(x_n\to x_*\), one must specify the number system and the definition of limit and prove \(q^n\to0\). The second formula is a finite-difference estimate and does not automatically call \((x_n)\) a convergent sequence in a complete space. A small residual only bounds the distance to an already existing fixed point; by itself it does not prove fixed-point existence.

#### 3.2 Method M6-3: Keep an Existence Ledger and an Error Ledger

**Method statement**: Split a fixed-point argument into two columns. The first explains where \(x_*\) comes from: it may be solved directly, supplied by the problem, or provided by a real-analysis/complete-metric-space theorem. Only then does the second use D6-P4 for errors, uniqueness, and residuals. If the first column is empty, shrinking errors in the second may not be used to fill it.

**Classical example**: On \(S=\mathbb Q\cap[0,1]\), the fixed point \(1\) of \(f(x)=(x+1)/2\) can be solved directly, and
\[
|f(x)-f(y)|=\frac12|x-y|.
\]
Starting from \(x_0=0\), D6-P4 gives
\[
|x_n-1|\le2^{-n}.
\]
In fact, this example also yields the exact equality \(x_n=1-2^{-n}\) from \(1-x_{n+1}=(1-x_n)/2\), so the bound is not inferred by observing the first few terms. If one stops at \(x=3/4\), the residual is \(|3/4-7/8|=1/8\), and the a posteriori bound is
\[
|x-1|\le\frac{1/8}{1/2}=\frac14,
\]
with equality in this example.

**When it fails**: Without a known fixed point, two approximations may be very close even in a space having no fixed point. Even if a limit exists after real completion, it need not belong to the original rational set. Conversely, if a fixed point has been solved directly, there is no need to invoke the full Banach theorem merely to use a finite error estimate.

#### 3.3 The Existence Gap in a Rational Space

**Proposition D6-P5 (A rational contraction need not have a rational fixed point).**

**Model**: Put
\[
S=\mathbb Q\cap[1,\frac32],\qquad
f(x)=x-\frac{x^2-2}{4}=\frac12+x-\frac{x^2}{4}.
\]

**Conclusion**: The map \(f\) sends \(S\) into \(S\), satisfies the contraction inequality with \(q=1/2\), and has no fixed point in \(S\).

**Proof**: The rationals are closed under polynomial operations, so only the range and contraction need checking. For \(x,y\in S\),
\[
f(x)-f(y)=(x-y)\left(1-\frac{x+y}{4}\right).
\]
Since \(2\le x+y\le3\), the parenthesized factor lies in \([1/4,1/2]\), and therefore
\[
|f(x)-f(y)|\le\frac12|x-y|.
\]
For the range,
\[
f(x)-f(1)=(x-1)\left(1-\frac{x+1}{4}\right)\ge0,
\]
\[
f(\frac32)-f(x)=(\frac32-x)\left(1-\frac{x+\frac32}{4}\right)\ge0,
\]
so
\[
\frac54=f(1)\le f(x)\le f(\frac32)=\frac{23}{16}<\frac32,
\]
which proves \(f(S)\subseteq S\). If \(x\in S\) is a fixed point, then
\[
x=x-\frac{x^2-2}{4}
\quad\Longleftrightarrow\quad x^2=2.
\]
But \(2\) is not the square of a rational: if \(2=(u/v)^2\) with coprime integers \(u,v\) and \(v>0\), then \(u^2=2v^2\), so \(u\) is even; substitution then shows that \(v\) is even, contradicting coprimality. Hence no rational fixed point exists. QED.

**What does not follow**: This example does not conflict with D6-P4, which expressly assumes that \(x_*\) already exists. Nor does it deny the existence of \(\sqrt2\) in the reals; the existence of that real square root is a separate real-number fact requiring proof or citation. A finite program can check range, contraction, and \(f(x)\ne x\) at selected rationals, while the universal nonexistence statement comes from the coprimality proof above.

#### 3.4 A Sufficient Stopping Bound Without Logarithms

**Proposition D6-P6 (A sufficient stopping index from Bernoulli's inequality).**

**Model and hypotheses**: In the setting of D6-P4, suppose additionally that a known rational upper bound
\[
|x_0-x_*|\le E_0
\]
and a rational tolerance \(\varepsilon>0\) are given. Continue to assume \(0<q<1\).

**Conclusion**: Define
\[
\boxed{N=\max\left\{0,\left\lceil
\frac{q}{1-q}\left(\frac{E_0}{\varepsilon}-1\right)
\right\rceil\right\}}.
\]
Then for every integer \(n\ge N\),
\[
q^nE_0\le\varepsilon,
\qquad\Longrightarrow\qquad |x_n-x_*|\le\varepsilon.
\]
Here \(N\) is a sufficient index and is not claimed to be the least stopping time.

**Proof**: Put
\[
h=\frac{1-q}{q}>0,
\qquad q=\frac1{1+h}.
\]
Bernoulli's inequality, obtainable by the binomial expansion or induction, gives
\[
(1+h)^n\ge1+nh.
\]
Consequently,
\[
q^n\le\frac1{1+nh}.
\]
If \(n\ge N\), the definition of \(N\) gives \(1+nh\ge E_0/\varepsilon\) (and the conclusion is immediate when the right-hand side is below 1). Thus
\[
q^nE_0\le\frac{E_0}{1+nh}\le\varepsilon.
\]
Combine this with the first formula of D6-P4. QED.

**What does not follow**: Bernoulli's estimate is usually loose. For example, when \(q=1/2\), \(E_0=1\), and \(\varepsilon=1/1000\), the formula gives \(N=999\). Direct inspection of \(2^{-n}\), however, shows that the least nonnegative index for this error expression is \(10\), because \(2^{-10}=1/1024\le1/1000\) whereas \(2^{-9}=1/512>1/1000\). Both statements are correct, but they answer different questions: a sufficient coarse guarantee versus the least index of this particular geometric bound.

#### 3.5 Method M6-4: Use a Checkable Certificate to Decide When to Stop

**Method statement**: If \(q,x_*,E_0,\varepsilon\) are available, D6-P6 supplies an a priori index. If a current approximation \(x\) has already been computed, calculate the residual \(r=|x-f(x)|\) directly. When
\[
r\le(1-q)\varepsilon,
\]
D6-P4 gives \(|x-x_*|\le\varepsilon\). The whole stopping certificate needs only exact rational arithmetic. The a priori bound supports budgeting; the a posteriori bound uses the current state. Neither fills a gap in fixed-point existence.

**Classical example**: Again take \(f(x)=(x+1)/2\), \(x_*=1\), and \(q=1/2\). If \(\varepsilon=1/100\) is required, the stopping condition at the current \(x\) is
\[
|x-f(x)|\le\frac1{200}.
\]
At \(x=99/100\), one has \(f(x)=199/200\) and residual \(1/200\), so the certificate passes exactly at this point; the actual distance \(1/100\) equals the tolerance.

**When it fails**: If the residual comes from a floating-point approximation, the rational identity cannot simply be applied to the floating-point values; rounding error must also be accounted for. If only a local contraction constant is known, the current point and subsequent orbit must first be proved to remain in that local region. If \(q\ge1\), division by \(1-q\) supplies no valid certificate.

### 4. The Real-Analysis Junction: Put Additional Tools Beside the Theorem Name

#### 4.1 Interface D6-J1: The Local Derivative Attraction Criterion

**Proposition D6-J1 (`REAL_ANALYSIS junction`; the standard derivative criterion for local attraction, restated here with its analytic derivation proved in full).**

**Model and hypotheses**: Let \(I\subseteq\mathbb R\) be an interval, let \(f:I\to I\), and let \(x_*\in I\) be an already existing fixed point. Suppose \(f\) is differentiable on a relative neighborhood of \(x_*\), \(f'\) is continuous at \(x_*\), and
\[
|f'(x_*)|<1.
\]

**Conclusion**: There is a \(\delta>0\) such that the neighborhood
\[
U=(x_*-\delta,x_*+\delta)\cap I
\]
is invariant under \(f\). For every \(x_0\in U\), the real orbit converges to \(x_*\) and satisfies a local contraction error bound.

**Proof**: Choose \(q\) with \(|f'(x_*)|<q<1\). Continuity of \(f'\) at \(x_*\) supplies a \(\delta>0\) such that \(|f'(x)|\le q\) whenever \(x\in U\). For \(x,y\in U\), the interval property permits the mean value theorem, giving
\[
|f(x)-f(y)|\le q|x-y|.
\]
In particular,
\[
|f(x)-x_*|=|f(x)-f(x_*)|\le q|x-x_*|<\delta,
\]
so \(U\) is invariant. Repeated application along the orbit gives \(|x_n-x_*|\le q^n|x_0-x_*|\). Since \(q^n\to0\) in the reals, \(x_n\to x_*\). QED.

**Additional tools and non-implications**: The proof uses derivative continuity, the mean value theorem, and real limits. The designated pages of the UC Berkeley MA128A Fall-2017 handout likewise treat fixed-point iteration explicitly with these tools. The criterion gives local, not global, attraction and still assumes that \(x_*\) exists. The boundary \(|f'(x_*)|=1\) is not covered: for \(f(x)=x\), every point is fixed, whereas \(f(x)=x+x^2\) has derivative 1 at \(0\) but strictly increases from a small positive initial point. There is no uniform conclusion of convergence to that fixed point.

#### 4.2 Interface D6-J2: Monotone Bounded Real Sequences Converge

**Proposition D6-J2 (`REAL_ANALYSIS junction`; the monotone bounded criterion, with Rudin 1976 as instructional background).**

**Model and hypotheses**: A real sequence \((x_n)\) is nondecreasing and bounded above: \(x_n\le x_{n+1}\), and some \(B\) satisfies \(x_n\le B\).

**Conclusion**: The real sequence converges, and its limit is the supremum of its set of values.

**Junction proof**: Real completeness supplies
\[
s=\sup\{x_n:n\in\mathbb N\}.
\]
For every \(\varepsilon>0\), the number \(s-\varepsilon\) is not an upper bound, so there is an \(N\) with \(x_N>s-\varepsilon\). For \(n\ge N\), monotonicity and the definition of supremum give
\[
s-\varepsilon<x_N\le x_n\le s,
\]
so \(|x_n-s|<\varepsilon\). QED. For a nonincreasing sequence bounded below, apply the same conclusion to \(-x_n\).

**What does not follow**: The essential input is **existence of the supremum**, not termwise stabilization of finite integers. The rational example \(x_n=1-2^{-n}\) from D5-P2 can be treated by this criterion in the reals, but it never stabilizes term by term as a rational state machine. “A limit exists in the reals” may not be rewritten as “the rational orbit eventually becomes constant,” and a finite prefix alone does not identify the limit.

#### 4.3 Interface D6-J3: The Full Banach Fixed-Point Theorem

**Proposition D6-J3 (`REAL_ANALYSIS junction`; original attribution to Banach 1922. The following restates a standard proof route and claims no full reading of the original paper).**

**Model and hypotheses**: Let \((X,d)\) be a nonempty complete metric space and \(f:X\to X\). Suppose some \(0<q<1\) satisfies
\[
d(f(x),f(y))\le qd(x,y)\qquad(x,y\in X).
\]

**Conclusion**: The map \(f\) has a unique fixed point \(x_*\). For every \(x_0\in X\), the sequence generated by \(x_{n+1}=f(x_n)\) converges to \(x_*\) and satisfies the corresponding geometric error bound.

**Junction proof**: Rewrite the absolute-value proof of D6-P4 in metric form to obtain first
\[
d(x_{n+m},x_n)\le\frac{q^n}{1-q}d(x_1,x_0).
\]
Since \(q^n\to0\), the sequence is Cauchy. Completeness supplies a limit \(x_*\in X\). The contraction condition makes \(f\) continuous, and therefore
\[
x_*=\lim x_{n+1}=\lim f(x_n)=f(x_*).
\]
Uniqueness and the error estimate then follow from the same inequalities as in D6-P4. QED.

**What does not follow**: Compared with Section 3, the new ingredients are not algebraic tricks but **Cauchy sequences, completeness, and limits**. If \(X\) is a noncomplete rational interval, the proof stops where completeness would supply a limit; D6-P5 shows precisely why that step cannot be deleted. The bibliographic attribution to Banach 1922 also does not mean that this project has checked the original proof page by page.

#### 4.4 Interface D6-J4: Sharkovskii's Theorem and Separate Attribution to Li–Yorke

Use the Sharkovskii order on the positive integers:
\[
3\triangleright5\triangleright7\triangleright\cdots
\triangleright2\cdot3\triangleright2\cdot5\triangleright\cdots
\triangleright2^2\cdot3\triangleright2^2\cdot5\triangleright\cdots
\triangleright\cdots\triangleright2^3\triangleright2^2\triangleright2\triangleright1.
\]
It begins with the odd integers \(3,5,7,\ldots\), then lists them multiplied by \(2\), by \(2^2\), and so on, and ends with the pure powers of two in decreasing exponent order.

**Proposition D6-J4 (External specialized theorem, with forcing and realization parts; original attribution to Sharkovskii 1964, and proof-tool interface in §§1–2 of the 2008 Burns–Hasselblatt author manuscript).**

**Model and conclusions**: For a continuous self-map \(f\) of a closed real interval:

1. **Forcing**: If \(f\) has a point of least positive period \(m\) and \(m\triangleright n\), then \(f\) also has a point of least positive period \(n\).
2. **Realization/sharpness**: For every positive integer \(n\), there is a continuous interval map having a point of least positive period \(n\) but no point of any least positive period \(m\) with \(m\triangleright n\).

**Proof status and sources**: This chapter does not reprove the full theorem and retains it as an external interface. The formal 2011 Burns–Hasselblatt paper is titled “The Sharkovsky Theorem: A Natural Direct Proof.” Section 1 of the 2008 author manuscript actually checked distinguishes Theorem 1.1 (forcing) from Theorem 1.2 (realization). Section 2 expressly uses continuity and the intermediate value theorem, while Lemmas 2.2 and 2.3 use interval-covering tools. Thus “natural direct proof” does not mean a strictly elementary core proof in this project's sense.

**What does not follow**: Continuity is not decorative; the theorem cannot be applied directly to an arbitrary rational piecewise map or finite-grid map. Since period 3 occurs first, a continuous interval map with least period 3 has every positive integer as a least period. The converse fails: least period 6 does not force least period 3. Li–Yorke 1975, *Period Three Implies Chaos*, and Sharkovskii 1964 are distinct papers. The former's title and scope also include chaos, so it cannot be described merely as a reattribution of the period-three special case, still less in a way that erases the latter's chronological priority.

#### 4.5 Method M6-5: Check Every Model Interface Before Quoting an External Theorem

**Method statement**: Audit in this order: rational or real objects; completeness of the set; continuity of the map; “a return” versus “least positive period”; local versus global conclusions; the separate source of existence; and use of choice machinery. If any item changes, recheck the theorem rather than retaining its conclusion while deleting hypotheses.

**Classical example**: If a continuous interval map has least period 3, D6-J4 supplies least period 6. If one has only a period-three orbit of the tent map on a rational grid, one must still explain how that finite observation is embedded in a continuous interval map satisfying the full theorem's hypotheses; a finite table is not itself a proof of Sharkovskii's theorem. Likewise, the rotation periods in D6-P3 are rational-algebraic conclusions and do not replace, or get replaced by, continuous-interval forcing.

**When it fails**: Replacing “continuous” by “piecewise affine” is insufficient because a jump-type piecewise-affine map may be discontinuous. Replacing “closed real interval” by “rational interval” is also insufficient because intermediate-value and completeness arguments fail. Writing a return to the initial point as a least period may further mistake a nonminimal return for a periodicity conclusion.

### 5. The Cauchy Equation: One Formula, Three Logical Levels

#### 5.1 The Elementary Fragment over the Rationals

**Proposition D6-P7 (All solutions of the rational Cauchy equation).**

**Model and hypotheses**: A function \(f:\mathbb Q\to\mathbb Q\) satisfies
\[
f(x+y)=f(x)+f(y)\qquad(x,y\in\mathbb Q).
\]

**Conclusion**: There is a \(c\in\mathbb Q\) such that
\[
\boxed{f(q)=cq\qquad(q\in\mathbb Q)},
\]
and \(c=f(1)\). Conversely, every such linear function satisfies the equation.

**Proof**: First,
\[
f(0)=f(0+0)=f(0)+f(0)
\]
gives \(f(0)=0\), and then \(0=f(x+(-x))=f(x)+f(-x)\) gives \(f(-x)=-f(x)\). Induction on a natural number \(n\) gives
\[
f(nx)=nf(x),
\]
with negative integers handled by oddness. Now write \(q=m/n\), where \(m\in\mathbb Z\) and \(n\in\mathbb N\setminus\{0\}\). Then
\[
nf(q)=f(nq)=f(m)=mf(1),
\]
and division by \(n\) gives \(f(q)=qf(1)\). Direct substitution verifies the converse. QED.

**What does not follow**: The proof uses only integer induction, additive inverses, and division by a nonzero integer, so it belongs to the elementary core. It cannot be transferred without additions to \(f:\mathbb R\to\mathbb R\), because an arbitrary real number is not expressed as a rational multiple using one positive integer in this way. Nor does it imply that linear functions remain the only real solutions in the absence of regularity.

#### 5.2 Interface D6-J5: State Real Regularity and Hamel Bases Separately

**Proposition D6-J5 (Two distinct levels: continuous regularity is `REAL_ANALYSIS junction`; the construction without regularity is `CHOICE junction`).**

**Part I: the continuity hypothesis.** If \(f:\mathbb R\to\mathbb R\) satisfies the same additivity equation and is continuous, then
\[
f(x)=xf(1)\qquad(x\in\mathbb R).
\]

**Junction proof**: The induction and division in D6-P7 also give \(f(q)=qf(1)\) for every \(q\in\mathbb Q\). Fix a real \(x\). Density of the rationals in the reals supplies \(q_k\in\mathbb Q\) with \(q_k\to x\). Continuity gives
\[
f(x)=\lim_{k\to\infty}f(q_k)
=\lim_{k\to\infty}q_kf(1)=xf(1).
\]
Rational density, real limits, and continuity are new inputs here, not parts of the rational fragment itself. QED.

**Part II: the standard construction without regularity.** In the usual axiom-of-choice framework, regard \(\mathbb R\) as a vector space over \(\mathbb Q\) and choose a Hamel basis \(B\). Assign an arbitrary function value to each basis vector \(b\in B\), and extend by finite rational-coefficient linear combinations:
\[
f\left(\sum_{b\in B}q_bb\right)=\sum_{b\in B}q_bf(b),
\]
where each sum has only finitely many nonzero terms. This produces an additive function on the reals. If the assignments at at least two basis vectors do not obey one common real-slope relation, the resulting function is not \(x\mapsto cx\). Thus additivity alone cannot replace the regularity supplied by continuity.

**Tool boundary and sources**: Existence of a Hamel basis and the standard construction with arbitrarily chosen basis values use choice machinery. This chapter does not present that existence as a self-proved elementary-core result. Hamel 1905 is used only as a primary historical entry point. Kuczma 2009, second edition, and Aczél–Dhombres 1989 are used only at the levels registered in the shared bibliography; bibliographic metadata are not represented as page-specific proof reading. No unsupported historical universal claim is made that this is “the first appearance of the Axiom of Choice in an elementary problem,” nor is it asserted that Hamel-basis existence or the real Cauchy-solution problem is equivalent to the full Axiom of Choice.

**What does not follow**: Rational linearity, linearity of continuous real solutions, and the construction of real solutions without regularity are three distinct statements. Deleting “continuous” does not preserve the proof in Part I. Conversely, under rejected or weakened choice machinery, the unconditional existence assertion in Part II cannot be carried over unchanged. Pathological solutions, in turn, do not obstruct the completely linear classification under the additional hypothesis of continuity.

### 6. Evidence-Boundary Table

| Object | Status in this chapter | What a finite program can do | What a finite program cannot prove |
|---|---|---|---|
| Branch evaluation and truncated orbits | D6-P1, general proof; instances are `FINITE_COMPUTED local` | Compare branches exactly and check closed forms term by term | Convergence or stabilization of an arbitrary infinite orbit |
| First repetition on a finite set | D6-P2, general proof | Check canonical \((\mu,\lambda)\) for a given finite map | Eventual periodicity on an infinite rational state set |
| Rational rotation | D6-P3, general proof by coprimality and divisibility | Check prefixes for finitely many \(p,q,x_0\) | Density of an irrational rotation |
| Conditional contraction and residuals | D6-P4 and D6-P6, general proofs | Check exact inequalities for specified \(q,n,m,E_0,\varepsilon\) | Fixed-point existence or real completeness |
| Cobweb diagrams | Exact-vertex bookkeeping | Generate and check finitely many vertices | Promotion of a visual trend to a convergence proof |
| Derivatives, monotone boundedness, and Banach | D6-J1–D6-J3, `REAL_ANALYSIS junction` | No external analytic tool is verified by this chapter's program | Retention of conclusions after deleting continuity or completeness |
| Sharkovskii | D6-J4, external specialized theorem | Check finite period tables for arithmetic comparison only | The full theorem, the role of continuity, or realization |
| Cauchy/Hamel | D6-P7 elementary core; D6-J5 stratified interface | Check finitely many rational substitutions | Classification of all real solutions or existence of a Hamel basis |

This chapter contains no floating-point experiment, external computer-assisted proof, preprint claim, or open-status judgment. For the independent checker, see [*Junction Boundaries and Exact Interval Iteration Independent Checks*](../验证·Verification/接轨边界与精确区间迭代独立验算·Junction%20Boundaries%20and%20Exact%20Interval%20Iteration%20Independent%20Checks.py). For actual output and reproduction ranges, see the [*Verification Log*](../验证·Verification/接轨边界与精确区间迭代验证记录·Junction%20Boundaries%20and%20Exact%20Interval%20Iteration%20Verification%20Log.md).

### 7. Exercises

**R6-1 (Exact tent orbit)**: Under the tent map \(T\) of this chapter, start at \(x_0=1/5\). List the orbit through the first repetition and give \((\mu,\lambda)\).

**R6-2 (Jump rotation)**: Take \(\alpha=2/5\) and \(x_0=1/10\). Find the least positive period and \(x_7\), without using floating-point decimals.

**R6-3 (First repetition)**: On \(S=\{0,1,2\}\), let \(f(0)=1\), \(f(1)=2\), and \(f(2)=1\). Find \((\mu,\lambda)\) from 0 and from 1 separately, and explain why noninjectivity of the first map does not break the first-repetition algorithm.

**R6-4 (Cobweb bookkeeping)**: For \(f(x)=1-x\) and \(x_0=1/4\), write \(V_0,W_0,V_1,W_1,V_2\). Can this segment of the polyline prove convergence?

**R6-5 (Error and residual)**: On \(S=\mathbb Q\cap[0,1]\), take \(f(x)=(x+1)/2\) and \(x_0=0\). Write the error bound to the already existing fixed point, calculate the a posteriori residual bound at \(x=3/4\), and check whether equality holds.

**R6-6 (Uniqueness)**: Using only \(0<q<1\) and the contraction inequality, prove that any two fixed points coincide. Identify the step using \(q<1\).

**R6-7 (A sufficient bound need not be minimal)**: For \(q=1/2\), \(E_0=1\), and \(\varepsilon=1/1000\), calculate \(N\) in D6-P6, then independently find the least nonnegative integer \(n\) with \(q^nE_0\le\varepsilon\).

**R6-8 (The existence gap)**: For \(f\) in D6-P5, verify \(f(1)=5/4\) and \(f(3/2)=23/16\), and prove by coprimality that no rational fixed point exists. Explain why successive iterates remain exact rationals without thereby producing a rational fixed point.

**R6-9 (A monotone, nonstabilizing rational orbit)**: For \(x_n=1-2^{-n}\), compute \(x_{n+1}-x_n\) exactly and prove that no \(N\) satisfies \(x_N=x_{N+1}\). Does this contradict D6-J2?

**R6-10 (The Sharkovskii order)**: For continuous interval maps, answer separately: does least period 3 force least period 6? Does least period 6 force least period 3? State the direction of forcing rather than merely listing a finite period table.

**R6-11 (Rational Cauchy)**: If \(f:\mathbb Q\to\mathbb Q\) is additive and \(f(1)=4\), find \(f(-5/6)\). Write the integer-multiple and division steps used.

**R6-12 (Level discrimination)**: Rewrite each assertion as a valid conclusion or identify its error: A. every rational additive function is homogeneous linear over the rationals; B. every continuous real additive function is real linear; C. even without any regularity, only real linear solutions occur; D. the Cauchy equation proves that the Axiom of Choice first appeared in an elementary problem.

### 8. Synchronous Solutions

**Solution R6-1**: The orbit is
\[
\frac15,\ \frac25,\ \frac45,\ \frac25.
\]
The first repetition occurs at \(t=3\), with earlier index \(s=1\), so
\[
(\mu,\lambda)=(1,2).
\]
The orbit then alternates between \(2/5\) and \(4/5\).

**Solution R6-2**: Since \(2/5\) is reduced, D6-P3 gives least positive period \(5\). Moreover,
\[
x_7=\left\{\frac1{10}+7\cdot\frac25\right\}
=\left\{\frac{29}{10}\right\}=\frac9{10}.
\]
The braces denote exact rational fractional part, not decimal approximation.

**Solution R6-3**: From 0, the orbit is
\[
0,1,2,1,
\]
so \((\mu,\lambda)=(1,2)\). From 1, it is
\[
1,2,1,
\]
so \((\mu,\lambda)=(0,2)\). Although \(f(0)=f(2)=1\) makes the map noninjective, the algorithm only records seen values and their earliest indices along the forward orbit; it never infers predecessors. The firstness argument in D6-P2 likewise uses no injectivity.

**Solution R6-4**: The orbit is \(1/4,3/4,1/4\), so
\[
V_0=(\frac14,\frac14),\quad W_0=(\frac14,\frac34),\quad
V_1=(\frac34,\frac34),\quad W_1=(\frac34,\frac14),\quad
V_2=(\frac14,\frac14).
\]
This polyline proves only that the finite terms alternate under the rule; it cannot prove convergence. Indeed, it already displays a two-cycle. Even if another picture appears to approach a point, an independent error proof is still required.

**Solution R6-5**: The fixed point is \(1\), and the contraction constant is \(q=1/2\), so
\[
|x_n-1|\le2^{-n}.
\]
At \(x=3/4\), one has \(f(x)=7/8\) and residual \(r=1/8\), hence
\[
|x-1|\le\frac{r}{1-q}=\frac14.
\]
The actual distance is \(|3/4-1|=1/4\), so equality holds.

**Solution R6-6**: If \(f(u)=u\) and \(f(v)=v\), then
\[
|u-v|=|f(u)-f(v)|\le q|u-v|.
\]
Rearrangement gives \((1-q)|u-v|\le0\). It is precisely \(q<1\) that makes \(1-q>0\); together with nonnegativity of distance, this gives \(|u-v|=0\), hence \(u=v\). If \(q=1\), the last inference to zero distance fails.

**Solution R6-7**: D6-P6 gives
\[
N=\left\lceil\frac{1/2}{1/2}(1000-1)\right\rceil=999.
\]
On the other hand, \(2^{-10}=1/1024\le1/1000\), whereas \(2^{-9}=1/512>1/1000\). Since \(2^{-n}\) is strictly decreasing, the least nonnegative index is \(10\). The index 999 remains a valid sufficient bound, but it is far from sharp.

**Solution R6-8**: Direct substitution gives
\[
f(1)=\frac12+1-\frac14=\frac54,
\qquad
f(\frac32)=\frac12+\frac32-\frac{9}{16}=\frac{23}{16}.
\]
If \(x=f(x)\), then \(x^2=2\). If a rational solution \(u/v\) is in lowest terms, then \(u^2=2v^2\), so \(u\) is even. Writing \(u=2k\) gives \(2k^2=v^2\), which makes \(v\) even as well, a contradiction. Iteration remains rational only because polynomials preserve the rationals; it does not create a rational value satisfying \(x^2=2\). Whether a root exists in the complete reals is a separate interface question.

**Solution R6-9**:
\[
x_{n+1}-x_n=(1-2^{-(n+1)})-(1-2^{-n})=2^{-(n+1)}>0.
\]
Thus every term is strictly smaller than the next, and no \(x_N=x_{N+1}\) exists. This does not contradict D6-J2: D6-J2 concerns the limit of a real sequence, and this example does have limit 1 in the reals. “Having a limit” means neither “termwise stabilization after finitely many steps” nor the finite-integer model of D5-P2.

**Solution R6-10**: Least period 3 **does force** least period 6, because
\[
3\triangleright5\triangleright7\triangleright\cdots\triangleright2\cdot3=6.
\]
Least period 6 **does not force** least period 3, because 3 precedes 6 in the Sharkovskii order and forcing travels only toward the later part of the sequence. The realization part also guarantees a continuous interval map having period 6 but none of the earlier periods in the order. Finite program observations replace neither part of the full theorem.

**Solution R6-11**: First use
\[
f(5)=5f(1)=20,
\qquad
6f(\frac56)=f(5)=20,
\]
to get \(f(5/6)=10/3\). Oddness then gives
\[
f(-\frac56)=-f(\frac56)=-\frac{10}{3}.
\]
Equivalently, D6-P7 writes the value directly as \(4\cdot(-5/6)\).

**Solution R6-12**: A is valid; its precise form is \(f(q)=qf(1)\) from D6-P7. B is valid, but continuity must be retained; the proof uses rational density and real limits, namely Part I of D6-J5. C is false: within the usual axiom-of-choice framework, a Hamel basis yields nonlinear real additive functions, so no such classification is available without regularity. D does not follow: the solution stratification of one equation cannot establish a historical “first appearance” of a tool, and this chapter expressly deletes that unsupported universal claim.

### 9. Boundary Completed in This Round

Round 6 completes the exact model of rational piecewise-affine maps, finite first repetition, least periods of rotations, the non-proof status of cobweb diagrams, conditional finite contraction errors and residuals, a logarithm-free sufficient stopping bound, a rational example without a fixed point, and the rational Cauchy classification. It also places the local derivative criterion, real monotone boundedness, the full Banach theorem, Sharkovskii's theorem, and real Cauchy/Hamel theory into explicitly stratified junction zones. Local completion awards no L1/L2/L3/L4 level to B2 as a whole and does not automatically start Round 7.
