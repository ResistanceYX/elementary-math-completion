# 核心定理 III：有偏博弈与有限 Conway 数·Core Theorems III: Partizan Games and Finite Conway Numbers

## 中文版

### 0. 适用范围与前提

本章属于 B1 第 6 轮。除第 6 节明确列出的反例与 misère 对照外，所有定理都在**有限、终止、正规玩法的有偏博弈**中陈述。双方称为 Left 与 Right；双方可以拥有不同的合法行动集合，但信息完全、轮流行动、无随机、无同时行动，且不存在和局。无法行动者负。

本章直接扩展第 2 轮的析取和，不把有偏位置伪装成无偏位置，也不对一般有偏位置使用 mex 或 Sprague–Grundy 异或公式。理论出处回指 Albert–Nowakowski–Wolfe 2019 [T2]、Berlekamp–Conway–Guy 2001–2004 [T4]、Conway 1976／2001 [T5a]、[T5b] 与 Siegel 2013 [T6]；完整书目信息见[《专著与原始文献》](../专著与原始文献·Monographs%20and%20Primary%20Sources.md)。下文自行写出证明，不以书目代替论证，也不声称逐页复刻原著。

随附[独立验算与验证记录](../验证·Verification/核心定理%20III%20验证记录·Core%20Theorems%20III%20Verification%20Log.md)。程序从合法行动直接复算结局与比较；有限计算只支持明确列出的实例。

### 1. 有偏位置与四种结局

#### 1.1 递归形式与生日

一个有偏位置写成

\[
G=\{G^L\mid G^R\},
\]

其中 \(G^L\) 是 Left 行动后可到达的位置集合，\(G^R\) 是 Right 行动后可到达的位置集合。空集允许出现；双方均无行动的位置记为

\[
\mathbf0=\{\mid\}.
\]

本章只讨论短博弈：每个位置只有有限个直接选项，且位置图无无限行动序列。位置的**生日**是从终端起计的最长后继链长度：

\[
\beta(\mathbf0)=0,
\qquad
\beta(G)=1+\max_{H\in G^L\cup G^R}\beta(H).
\]

第二式用于选项非空的位置。生日只衡量递归深度，不是步数最优值、Grundy 值或 Conway 数值。

#### 1.2 定理 D6-A：四结局递归

分别令 \(W_L(G)\) 表示 Left 先手时的胜者，\(W_R(G)\) 表示 Right 先手时的胜者，胜者只取 \(L\) 或 \(R\)。终端位置满足

\[
W_L(\mathbf0)=R,
\qquad
W_R(\mathbf0)=L.
\]

**定理 D6-A（有限有偏确定性；现代框架见 [T2]、[T6]）。** 对每个有限、终止、正规玩法的有偏位置，以下递归成立：

\[
W_L(G)=L
\quad\Longleftrightarrow\quad
\exists H\in G^L:\ W_R(H)=L,
\]

\[
W_R(G)=R
\quad\Longleftrightarrow\quad
\exists H\in G^R:\ W_L(H)=R.
\]

因此每个位置恰属下表四种结局之一。

| 结局类 | \(W_L(G)\) | \(W_R(G)\) | 含义 |
|---|---|---|---|
| \(\mathcal L\) | \(L\) | \(L\) | 无论谁先行动，Left 都胜 |
| \(\mathcal R\) | \(R\) | \(R\) | 无论谁先行动，Right 都胜 |
| \(\mathcal N\) | \(L\) | \(R\) | 当前行动者胜 |
| \(\mathcal P\) | \(R\) | \(L\) | 后行动者胜 |

**证明。** 对 \(\beta(G)\) 作强归纳。Left 先手时，Left 选择一个左选项，随后在对局中由 Right 先手；Left 有获胜策略，当且仅当至少一个选项使 Left 在后续对局中获胜。若没有左选项，Left 立即负。Right 先手的递归完全对称。由于每次行动严格降低生日，归纳终止；正规玩法与无和局假设保证每方先手的胜者恰为一方。证毕。

五个基本例子为

\[
\mathbf0=\{\mid\}\in\mathcal P,
\qquad
\mathbf1=\{0\mid\}\in\mathcal L,
\qquad
\mathbf{-1}=\{\mid0\}\in\mathcal R,
\]

\[
*=\{0\mid0\}\in\mathcal N,
\qquad
\{1\mid-1\}\in\mathcal N.
\]

这里 \(\mathcal P\) 与 \(\mathcal N\) 只是有偏理论中的两个结局类；第 3 轮无偏理论只有这两类，是因为无偏性排除了 \(\mathcal L\) 与 \(\mathcal R\) 的非对称情形。

### 2. 析取和、负博弈与比较

#### 2.1 和与负的递归定义

有偏博弈的析取和仍要求每步恰在一个独立分量中行动。递归写为

\[
G+H=
\{G^L+H,\ G+H^L\mid G^R+H,\ G+H^R\}.
\]

式中每一组选项都取集合并集。负博弈通过交换双方角色及其全部后续行动得到：

\[
-G=\{-G^R\mid-G^L\}.
\]

例如

\[
-\mathbf0=\mathbf0,
\qquad
-\mathbf1=\mathbf{-1},
\qquad
-*=*.
\]

和与负都保持有限终止性：每步只降低一个分量的生日，另一分量不变；取负不改变位置图的深度。

#### 2.2 与零比较及一般比较

定义

\[
G\geq0\iff W_R(G)=L,
\qquad
G\leq0\iff W_L(G)=R.
\]

也就是说，\(G\geq0\) 表示 Left 作为后手能胜，\(G\leq0\) 表示 Right 作为后手能胜。一般比较通过差位置定义：

\[
G-H=G+(-H),
\qquad
G\geq H\iff G-H\geq0.
\]

并定义

\[
G=H\iff G-H\in\mathcal P,
\qquad
G\parallel H\iff G-H\in\mathcal N.
\]

前者称为相等，后者称为混淆或不可比较。严格大小由 \(G-H\in\mathcal L\) 与 \(G-H\in\mathcal R\) 分别给出 \(G>H\) 和 \(G<H\)。与零比较时，四结局和符号的关系如下。

| \(G\) 的结局 | 与 \(0\) 的关系 |
|---|---|
| \(\mathcal L\) | \(G>0\) |
| \(\mathcal R\) | \(G<0\) |
| \(\mathcal N\) | \(G\parallel0\) |
| \(\mathcal P\) | \(G=0\) |

相等是博弈值的相等，不要求递归写法、位置图或行动数目相同。

#### 2.3 定理 D6-B：逆元与后手策略的合成

**定理 D6-B（有限短博弈的基本比较运算；见 [T5b]、[T6]）。** 在本章模型中：

1. 对任意 \(G\)，有
   \[
   G-G=0.
   \]
2. 若 \(A\geq0\) 且 \(B\geq0\)，则
   \[
   A+B\geq0.
   \]
3. 比较可传递，并可与加法同步使用：
   \[
   A\geq B,\ B\geq C\Longrightarrow A\geq C,
   \qquad
   A\geq B\Longrightarrow A+C\geq B+C.
   \]
4. 两个零值的和仍为零值：
   \[
   A,B\in\mathcal P\Longrightarrow A+B\in\mathcal P.
   \]

**证明。** 第一式由后手镜像证明。Left 若在 \(G\) 中行动，Right 就在 \(-G\) 的对应分量中作角色互换后的同一行动；Right 先行动时由 Left 对称回应。每次回应后，剩余位置仍是同一形式与其负形式之和，且生日严格下降，所以后手最终获胜。

第二式用分量内后手策略合成。Right 在和位置中行动后，Left 在 Right 刚刚行动的分量内采用该分量的后手获胜回应，另一分量不动。回应之后，被改变的分量仍满足 Left 作为后手可胜，未改变的分量也保持原假设；对两个分量的生日和作归纳，Right 最终无行动而负。

由第二式及其取负形式可知，两个 \(\mathcal P\) 位置的和既非负又非正，因而仍为 \(\mathcal P\)。若 \(Z\in\mathcal P\)，则 \(X+Z-X\) 是 \(Z\) 与 \(X-X\) 的和，故仍为零值；这说明加零值不改变博弈值。最后，把 \(A-B\geq0\) 与 \(B-C\geq0\) 相加，并利用 \(B-B=0\)，得到传递性；把 \(A-B\geq0\) 与 \(C-C=0\) 相加，得到加法兼容性。证毕。

#### 2.4 星号的第一个对照

由 \(-*=*\) 与定理 D6-B，

\[
*+*=0.
\]

但 \(*\in\mathcal N\)，所以

\[
*\neq0,
\qquad
*\parallel0.
\]

“自身加倍为零”与“自身就是零”是两件事；零值也不要求位置没有合法行动。

### 3. 数字形式与简单性规则

#### 3.1 数字形式、选项界与比较判据

递归地，若一个短博弈的所有选项都是数字，并且每个左选项都严格小于每个右选项，则称其为**数字形式**：

\[
x=\{X^L\mid X^R\},
\qquad
\forall x^L\in X^L,\ \forall x^R\in X^R:\ x^L<x^R.
\]

本章把有限数字形式所代表的博弈值称为**有限 Conway 数**。空选项集满足全称条件，因此 \(\mathbf0\) 是首个数字形式。相反，\(*=\{0\mid0\}\) 不满足 \(0<0\)，而 \(\{1\mid-1\}\) 不满足 \(1<-1\)，二者都不是数字形式。

**引理 D6-C1（数字的选项界与比较判据；见 [T5b]、[T6]）。** 对任意有限数字 \(x\)，其所有选项满足

\[
x^L<x<x^R.
\]

并且，对任意有限数字 \(x,y\)，有

\[
x\leq y
\quad\Longleftrightarrow\quad
\left(\forall x^L\in X^L:\ x^L<y\right)
\ \land\
\left(\forall y^R\in Y^R:\ x<y^R\right).
\]

特别地，任意两个有限数字都可比较。

**证明。** 先对生日归纳证明选项界。固定 \(x\) 的左选项 \(l\)。在 \(x-l\) 中，若 Left 先手，Left 直接把 \(x\) 走到 \(l\)，得到零位置并作为后手获胜。若 Right 先手并在 \(x\) 中走到右选项 \(r\)，数字条件与归纳假设给出 \(l<r\)，故 Left 在 \(r-l\) 中获胜；若 Right 在 \(-l\) 中行动，该行动对应 \(l\) 的某个左选项 \(l^L\)，Left 回应把 \(x\) 走到 \(l\)，由归纳假设 \(l^L<l\)，Left 仍胜。因此 \(l<x\)。对称地检查 \(x-r\)，即得 \(x<r\)。

再证比较判据。若某个 \(x^L\geq y\)，Left 在 \(x-y\) 中先走到 \(x^L-y\)，便能作为后手获胜，所以 \(x\leq y\) 不成立；若某个 \(y^R\leq x\)，Left 在 \(-y\) 中作对应行动，同样破坏 \(x\leq y\)。反之，若所有 \(x^L<y\) 且所有 \(x<y^R\)，Left 在差位置中的每个首步都留下严格负位置，Right 必胜，故 \(x\leq y\)。

最后，对 \(\beta(x)+\beta(y)\) 归纳证明可比较性。若判据右侧成立，则 \(x\leq y\)。若不成立，对选项与另一整个数字的比较使用归纳假设，可得某个 \(x^L\geq y\) 或某个 \(y^R\leq x\)。结合已经证明的选项界 \(x^L<x\) 与 \(y<y^R\)，两种情形都给出 \(y<x\)。证毕。

#### 3.2 定理 D6-C2：简单性规则

**定理 D6-C2（有限数字的简单性规则；Conway 构造见 [T5a]、[T5b]，现代证明框架见 [T6]）。** 设 \(G=\{G^L\mid G^R\}\) 是有限数字形式。在满足

\[
\forall l\in G^L:\ l<x,
\qquad
\forall r\in G^R:\ x<r
\]

的所有数字中，生日最小者的博弈值唯一；记该值为 \(x\)，则

\[
G=x.
\]

这里的“最简单”专指**生日最小**，不是分子最小、分母最小、书写最短或区间中点。

**证明。** 由引理 D6-C1，\(G\) 自身满足这些严格不等式，所以候选集非空；取生日最小的候选 \(x\)。证明 \(G-x\in\mathcal P\)，逐类检查首步。

若 Left 在 \(G\) 中走到 \(l\)，则 \(l-x<0\)，Right 获胜；若 Right 在 \(G\) 中走到 \(r\)，则 \(r-x>0\)，Left 获胜。

若 Left 在 \(-x\) 中行动，该行动对应 \(x\) 的某个右选项 \(x^R\)。由选项界，\(x^R>x\)，所以 \(x^R\) 大于所有 \(l\in G^L\)。但 \(x^R\) 的生日更小，不能也满足原候选条件，否则与 \(x\) 的最小性矛盾。因此必有某个 \(r\in G^R\) 使 \(r\leq x^R\)。Right 回应把 \(G\) 走到 \(r\)，留下 \(r-x^R\leq0\)，Right 作为后手获胜。

若 Right 在 \(-x\) 中行动，该行动对应某个 \(x^L<x\)。同理，必有某个 \(l\in G^L\) 使 \(x^L\leq l\)。Left 回应把 \(G\) 走到 \(l\)，留下 \(l-x^L\geq0\)，Left 作为后手获胜。

四种首步全部覆盖，故 \(G-x\) 为后手胜，即 \(G=x\)。若另有一个同样最小生日的候选 \(y\)，同一论证给出 \(G=y\)，所以 \(x=y\)。证毕。

#### 3.3 简单性规则的直接计算

从 \(\mathbf0\) 出发，第 1 天新增 \(\mathbf1\) 与 \(\mathbf{-1}\)。于是下表中的等式都由严格约束与最小生日确定，而不是由书写外观猜测。

| 数字形式 | 严格约束 | 最早满足约束的值 |
|---|---|---|
| \(\{0\mid1\}\) | \(0<x<1\) | \(\frac12\) |
| \(\{0\mid2\}\) | \(0<x<2\) | \(1\) |
| \(\{-1\mid1\}\) | \(-1<x<1\) | \(0\) |
| \(\{0\mid\frac12\}\) | \(0<x<\frac12\) | \(\frac14\) |
| \(\{\frac12\mid1\}\) | \(\frac12<x<1\) | \(\frac34\) |
| \(\{0\mid\frac34\}\) | \(0<x<\frac34\) | \(\frac12\) |

例如，\(\{0\mid2\}=1\)，因为 \(0<1<2\)，而更早出生的 \(0\) 不满足左端严格不等式。另一方面，\(\{0\mid\frac34\}=\frac12\)，并非取算术中点得到 \(\frac38\)。

### 4. 有限 Conway 数的二进有理数表示

#### 4.1 整数与二进有理数的典范形式

非负整数和非正整数依次构造为

\[
\mathbf0=\{\mid\},
\qquad
\mathbf{n+1}=\{\mathbf n\mid\},
\qquad
\mathbf{-(n+1)}=\{\mid\mathbf{-n}\}
\quad(n\geq0).
\]

对其余二进有理数，使用最简奇数分子表示。若 \(k\geq0\)，\(m\in\mathbb Z\)，则

\[
x=\frac{2m+1}{2^{k+1}},
\qquad
a=\frac m{2^k},
\qquad
b=\frac{m+1}{2^k},
\]

并定义

\[
\mathbf x=\{\mathbf a\mid\mathbf b\}.
\]

这里有理数恒等式 \(a<x<b\) 保证了数字条件。典范形式的生日由构造自动有限；例如

\[
\beta(0)=0,
\qquad
\beta(1)=1,
\qquad
\beta\left(\frac12\right)=2,
\qquad
\beta\left(\frac34\right)=3,
\qquad
\beta\left(\frac58\right)=4.
\]

#### 4.2 定理 D6-D：有限数恰为二进有理数

**定理 D6-D（有限 Conway 数的表示；见 [T5b]、[T6]）。** 每个有限 Conway 数都等于唯一一个由上述典范形式给出的二进有理数；反之，每个二进有理数都由一个有限 Conway 数表示，并且博弈比较与通常有理数大小一致。

**证明。** 对生日作强归纳。生日为 \(0\) 时只有值 \(0\)。假设所有生日小于 \(n\) 的数字都已表示为二进有理数，并考虑生日为 \(n\) 的数字形式 \(G\)。其所有选项都落在更早出生的有限有序数集中。

由简单性规则，只需寻找满足全部左、右严格约束的最早数字。若有更早出生的数字满足约束，则 \(G\) 等于该旧值，归纳假设已经给出二进表示。若没有旧值满足约束，则最大左选项与最小右选项在旧值的有序集合中必为相邻元素；否则夹在它们之间的旧值会更早满足约束。此时最早新增值是这两个相邻二进有理数的中点，恰由第 4.1 节的形式给出。

若只有左端约束，旧值中不能有大于该左端的元素，否则它会更早满足约束；故左端是当前最大整数端点，新增值是下一个整数。只有右端约束时对称地得到前一个整数。两端皆空时，\(0\) 已经满足约束。上述新增形式的选项均早于第 \(n\) 天；若其生日小于 \(n\)，就会与“没有旧值满足约束”矛盾，所以它们正是本轮最早新增值。由简单性规则，\(G\) 等于相应的中点或整数。

反过来，第 4.1 节的递归显然只产生有限形式，并以普通有理数不等式保证数字条件。对这些典范形式的生日和作归纳，使用引理 D6-C1 的比较判据，即得 \(a<b\) 当且仅当 \(\mathbf a<\mathbf b\)。因此表示唯一，且没有遗漏任何二进有理数。证毕。

特别地，\(\frac13\) 不属于本章的有限 Conway 数。它在完整超现实数体系中的位置属于接轨区，不能借本章有限定理提前宣称已经构造。

#### 4.3 和的两个数值恒等式

令 \(\frac12=\{0\mid1\}\)。由和的定义与简单性规则，

\[
\frac12+1=\{1\mid2\}=\frac32,
\]

从而

\[
\frac12+\frac12
=\left\{\frac12\ \middle|\ \frac32\right\}
=1,
\]

因为 \(1\) 是严格位于 \(\frac12\) 与 \(\frac32\) 之间的最早数字。独立程序还直接复算了

\[
\frac14+\frac14=\frac12,
\qquad
\frac34+\frac14=1.
\]

这些恒等式展示有限数的加法与有理数直觉相符，但本章不展开完整超现实数算术。

### 5. 经典例题：小型 Domineering

#### 5.1 规则与基本位置

Domineering 中，Left 每步覆盖一对相邻的竖格，Right 每步覆盖一对相邻的横格；被覆盖格子移除，无法行动者负。记两格竖板、两格横板与二乘二方板分别为 \(V_2,H_2,Q_2\)。

单格板没有合法行动，所以值为 \(0\)。两格板只有一方能行动：

\[
V_2=\{0\mid\}=1,
\qquad
H_2=\{\mid0\}=-1.
\]

在 \(Q_2\) 中，Left 的每个首步都留下一个两格竖板，Right 的每个首步都留下一个两格横板，因此

\[
Q_2=\{V_2\mid H_2\}=\{1\mid-1\}.
\]

它属于 \(\mathcal N\)：Left 先手后 Right 无行动，Right 先手后 Left 无行动。它还是非数字形式，说明“当前行动者胜”既不能推出无偏，也不能推出星号值。

#### 5.2 一个直接的零值和

在两格竖板与两格横板的析取和中，若 Left 先占竖板，Right 就占横板；若 Right 先占横板，Left 就占竖板。后手行动后对方无行动，因此

\[
V_2+H_2=0.
\]

这与 \(1+(-1)=0\) 一致，但上述结论已由实际合法行动直接证明，不依赖数值公式。

#### 5.3 为什么不能套 SG 异或

\(V_2\) 的左选项集为 \(\{0\}\)，右选项集为空，双方行动集合不同，故它不是无偏位置。第 4 轮的 Grundy 递归与异或分解不能在没有额外定理的情况下赋予它一个 SG 值。无偏博弈可以作为双方选项相同的有偏特例嵌入本章框架；反向把任意有偏位置压入无偏框架则不成立。

### 6. 失效分析矩阵

| 错误操作或过度推断 | 最小反例／失效原因 | 本章采用的边界 |
|---|---|---|
| 只使用 P／N 两类描述一般有偏博弈 | \(1\in\mathcal L\)，而 \(-1\in\mathcal R\) | 使用 \(\mathcal L,\mathcal R,\mathcal N,\mathcal P\) 四结局 |
| 对任意有偏位置使用 Grundy 值与异或 | \(V_2\) 的双方选项不同，不满足无偏假设 | SG 只用于满足其假设的无偏分量 |
| 不检查数字条件便使用简单性规则 | \(*=\{0\mid0\}\) 中 \(0<0\) 为假 | 先验证所有选项为数字且每个左选项小于每个右选项 |
| 把“最简单”理解为算术中点 | \(\{0\mid\frac34\}=\frac12\)，而不是 \(\frac38\) | 简单性按生日，不按区间中点 |
| 把博弈值相等理解为形式或终端性相同 | \(\{-1\mid1\}=0\)，但该形式有合法行动 | 相等由差位置为 \(\mathcal P\) 判定 |
| 认为有限 Conway 数包括所有有理数 | \(\frac13\) 不是二进有理数 | 有限数恰为二进有理数；其余数进入接轨区 |
| 认为非数字形式必为当前行动者胜 | \(\{\frac12\mid\frac14\}\) 不是数字形式，但属于 \(\mathcal L\) | 数字性与四结局分别判定 |
| 把正规玩法结论直接移到 misère | 正规玩法下 \(V_2\in\mathcal L\)，misère 下 \(V_2\in\mathcal R\) | 终端规则改变后重新递归，不沿用原胜负 |
| 把有限枚举当成一般证明 | 程序只检查 \(64\) 个低生日形式 | 一般结论仍由 D6-A—D6-D 的归纳证明承担 |

### 7. 习题

1. 只用合法行动与定理 D6-A，判定 \(\mathbf0,\mathbf1,\mathbf{-1},*,\{1\mid-1\}\) 的结局类。
2. 证明 \(-*=*\) 与 \(*+*=0\)，并解释为什么不能由此推出 \(*=0\)。
3. 用简单性规则计算 \(\{0\mid\frac34\}\)、\(\{0\mid2\}\) 与 \(\{-1\mid1\}\)。
4. 判定 \(\{\frac12\mid\frac14\}\) 是否为数字形式，并求其结局类。数字性失败是否足以决定结局？
5. 对 Domineering 位置 \(V_2+H_2\) 与 \(Q_2\)，分别给出不依赖 Conway 数值公式的胜负策略。
6. 为什么 \(\frac13\) 不在定理 D6-D 的有限数范围内？本轮的 \(64\) 个形式枚举能与不能支持什么结论？

### 8. 习题解答

1. 终端位置为 \(\mathcal P\)。在 \(\mathbf1\) 中，Left 先手可走到终端，Right 先手立即无行动，故为 \(\mathcal L\)；\(\mathbf{-1}\) 对称为 \(\mathcal R\)。在 \(*\) 中，无论谁先手都能走到终端，故为 \(\mathcal N\)。在 \(\{1\mid-1\}\) 中，Left 先手走到 \(1\) 后 Right 无右选项，Right 先手走到 \(-1\) 后 Left 无左选项，故也为 \(\mathcal N\)。
2. 取负交换左右选项，而 \(*\) 的两侧都只有 \(0\)，所以结构不变。双方在和位置的两个星号中互相回应，后手获胜，故 \(*+*=0\)。但是单独一个星号是当前行动者胜，而零位置是后手胜，所以 \(*\neq0\)。
3. 三个值依次为 \(\frac12,1,0\)。分别是：\(\frac12\) 是 \(0\) 与 \(\frac34\) 之间最早出生的数字；\(1\) 是 \(0\) 与 \(2\) 之间最早出生的数字；\(0\) 已严格位于 \(-1\) 与 \(1\) 之间，且生日最小。
4. 因为 \(\frac12>\frac14\)，数字条件失败。Left 先手走到 \(\frac12\)，Right 作为先手在正位置中不能使 Right 获胜；Right 先手走到 \(\frac14\)，Left 作为先手在正位置中获胜。因此该位置属于 \(\mathcal L\)。可见数字性失败本身不能决定结局。
5. 在 \(V_2+H_2\) 中，后手占掉另一块两格板，先手随后无行动，所以该和为后手胜。在 \(Q_2\) 中，Left 先占任一竖对后 Right 无横对可占；Right 先占任一横对后 Left 无竖对可占，所以当前行动者胜。
6. 定理 D6-D 已证明有限数恰为二进有理数，而 \(\frac13\) 的最简分母不是 \(2\) 的幂，因此不属于该范围。枚举只复核所列形式的结局、比较与等式，并帮助发现反例；它不证明所有有限数字的表示定理，也不构造完整超现实数中的 \(\frac13\)。

### 9. 本轮闭合与后续接口

本轮闭合了有限正规玩法有偏博弈的四结局递归、负博弈与基本比较、数字的选项界与简单性规则，以及有限 Conway 数同二进有理数的表示关系。Domineering 例题把这些抽象定义落回可逐步执行的合法行动。

完整超现实数体系、无限或 loopy 博弈、深入温度理论、misère 统一理论、一般典范化算法与具体游戏的大规模求解均未展开。有限计算只覆盖验证记录列出的实例。本轮仍只完成 B1 的局部核心单元，不提前授予整支 L1 或 L2；下一轮的游戏谱系施工不因本章完成而自动开始。

# English Version

## 0. Scope and Prerequisites

This chapter belongs to Round 6 of B1. Except for the counterexamples and the misère contrast explicitly identified in Section 6, every theorem is stated for **finite, terminating, normal-play partizan games**. The players are called Left and Right. Their legal move sets may differ, but information is perfect, play alternates, and there is no chance, simultaneity, or draw. A player unable to move loses.

This chapter directly extends the disjunctive sum defined in Round 2. It does not disguise partizan positions as impartial ones, nor does it apply mex or the Sprague–Grundy XOR formula to general partizan positions. The theoretical back-references are Albert–Nowakowski–Wolfe 2019 [T2], Berlekamp–Conway–Guy 2001–2004 [T4], Conway 1976/2001 [T5a], [T5b], and Siegel 2013 [T6]. Full bibliographic records appear in [Monographs and Primary Sources](../专著与原始文献·Monographs%20and%20Primary%20Sources.md). The proofs below are written out directly; citations do not replace arguments, and no claim of page-by-page reproduction is made.

The accompanying [independent checks and verification log](../验证·Verification/核心定理%20III%20验证记录·Core%20Theorems%20III%20Verification%20Log.md) recompute outcomes and comparisons directly from legal moves. Finite computation supports only the explicitly listed instances.

## 1. Partizan Positions and Four Outcome Classes

### 1.1 Recursive Forms and Birthdays

A partizan position is written

\[
G=\{G^L\mid G^R\},
\]

where \(G^L\) is the set of positions reachable after a Left move and \(G^R\) is the set reachable after a Right move. Either set may be empty. The position with no move for either player is denoted

\[
\mathbf0=\{\mid\}.
\]

Only short games are considered here: every position has finitely many immediate options, and the position graph admits no infinite play. The **birthday** of a position is the length of the longest option chain measured upward from terminal positions:

\[
\beta(\mathbf0)=0,
\qquad
\beta(G)=1+\max_{H\in G^L\cup G^R}\beta(H).
\]

The second equation applies when the option sets are not both empty. Birthday measures recursive depth; it is not an optimal length, a Grundy value, or a Conway numerical value.

### 1.2 Theorem D6-A: The Four-Outcome Recursion

Let \(W_L(G)\) denote the winner when Left moves first and \(W_R(G)\) the winner when Right moves first; each winner is either \(L\) or \(R\). At a terminal position,

\[
W_L(\mathbf0)=R,
\qquad
W_R(\mathbf0)=L.
\]

**Theorem D6-A (Finite partizan determinacy; see [T2] and [T6] for the modern framework).** For every finite, terminating, normal-play partizan position, the following recurrences hold:

\[
W_L(G)=L
\quad\Longleftrightarrow\quad
\exists H\in G^L:\ W_R(H)=L,
\]

\[
W_R(G)=R
\quad\Longleftrightarrow\quad
\exists H\in G^R:\ W_L(H)=R.
\]

Consequently, every position belongs to exactly one of the four outcome classes in the following table.

| Outcome class | \(W_L(G)\) | \(W_R(G)\) | Meaning |
|---|---|---|---|
| \(\mathcal L\) | \(L\) | \(L\) | Left wins regardless of who starts |
| \(\mathcal R\) | \(R\) | \(R\) | Right wins regardless of who starts |
| \(\mathcal N\) | \(L\) | \(R\) | The player to move wins |
| \(\mathcal P\) | \(R\) | \(L\) | The second player wins |

**Proof.** Use strong induction on \(\beta(G)\). When Left starts, Left selects a left option, after which Right starts in the resulting play. Left has a winning strategy exactly when at least one option lets Left win the continuation. If no left option exists, Left loses immediately. The recursion for Right starting is completely symmetric. Every move strictly decreases birthday, so the induction terminates. Normal play and the exclusion of draws ensure that each starting condition has exactly one winner. QED.

Five basic examples are

\[
\mathbf0=\{\mid\}\in\mathcal P,
\qquad
\mathbf1=\{0\mid\}\in\mathcal L,
\qquad
\mathbf{-1}=\{\mid0\}\in\mathcal R,
\]

\[
*=\{0\mid0\}\in\mathcal N,
\qquad
\{1\mid-1\}\in\mathcal N.
\]

Here \(\mathcal P\) and \(\mathcal N\) are merely two outcome classes within partizan theory. The impartial theory of Round 3 has only these two classes because impartiality excludes the asymmetric cases \(\mathcal L\) and \(\mathcal R\).

## 2. Disjunctive Sums, Negatives, and Comparison

### 2.1 Recursive Definitions of Sum and Negative

A disjunctive sum of partizan games still requires each move to occur in exactly one independent component. Recursively,

\[
G+H=
\{G^L+H,\ G+H^L\mid G^R+H,\ G+H^R\}.
\]

Each displayed family of options is interpreted as a union of sets. The negative is obtained by exchanging the players' roles and all their subsequent moves:

\[
-G=\{-G^R\mid-G^L\}.
\]

For example,

\[
-\mathbf0=\mathbf0,
\qquad
-\mathbf1=\mathbf{-1},
\qquad
-*=*.
\]

Sums and negatives preserve finite termination: each move lowers the birthday of one component and leaves the other unchanged, while negation leaves the depth of the position graph unchanged.

### 2.2 Comparison with Zero and General Comparison

Define

\[
G\geq0\iff W_R(G)=L,
\qquad
G\leq0\iff W_L(G)=R.
\]

Thus \(G\geq0\) means that Left can win as second player, and \(G\leq0\) means that Right can win as second player. General comparison is defined through the difference position:

\[
G-H=G+(-H),
\qquad
G\geq H\iff G-H\geq0.
\]

Also define

\[
G=H\iff G-H\in\mathcal P,
\qquad
G\parallel H\iff G-H\in\mathcal N.
\]

The first relation is equality and the second is confusion or incomparability. Strict inequalities \(G>H\) and \(G<H\) are respectively given by \(G-H\in\mathcal L\) and \(G-H\in\mathcal R\). For comparison with zero, outcome classes and signs are related as follows.

| Outcome of \(G\) | Relation to \(0\) |
|---|---|
| \(\mathcal L\) | \(G>0\) |
| \(\mathcal R\) | \(G<0\) |
| \(\mathcal N\) | \(G\parallel0\) |
| \(\mathcal P\) | \(G=0\) |

Equality is equality of game values. It requires neither identical recursive presentations nor identical position graphs or numbers of moves.

### 2.3 Theorem D6-B: Inverses and Composition of Second-Player Strategies

**Theorem D6-B (Basic comparison operations for finite short games; see [T5b] and [T6]).** In the model of this chapter:

1. For every \(G\),
   \[
   G-G=0.
   \]
2. If \(A\geq0\) and \(B\geq0\), then
   \[
   A+B\geq0.
   \]
3. Comparison is transitive and compatible with addition:
   \[
   A\geq B,\ B\geq C\Longrightarrow A\geq C,
   \qquad
   A\geq B\Longrightarrow A+C\geq B+C.
   \]
4. A sum of two zero values is again zero:
   \[
   A,B\in\mathcal P\Longrightarrow A+B\in\mathcal P.
   \]

**Proof.** The first identity is proved by second-player mirroring. If Left moves in \(G\), Right makes the corresponding role-swapped move in \(-G\); if Right starts, Left replies symmetrically. After every reply, the remaining position is again a sum of the same form and its negative, and its birthday has strictly decreased. The second player therefore wins eventually.

The second assertion combines second-player strategies within components. After Right moves in the sum, Left uses the local winning second-player reply in the component where Right just moved and leaves the other component unchanged. After that reply, the modified component still allows Left to win as second player, and the untouched component retains its hypothesis. Induction on the sum of the two component birthdays shows that Right eventually has no move and loses.

The second assertion and its negated form imply that a sum of two \(\mathcal P\) positions is both nonnegative and nonpositive, hence remains \(\mathcal P\). If \(Z\in\mathcal P\), then \(X+Z-X\) is a sum of \(Z\) and \(X-X\), so it is again zero; adding a zero value therefore does not change a game value. Finally, add \(A-B\geq0\) and \(B-C\geq0\), using \(B-B=0\), to obtain transitivity. Add \(A-B\geq0\) and \(C-C=0\) to obtain compatibility with addition. QED.

### 2.4 A First Contrast Involving Star

Since \(-*=*\), Theorem D6-B gives

\[
*+*=0.
\]

But \(*\in\mathcal N\), so

\[
*\neq0,
\qquad
*\parallel0.
\]

“Doubling a game gives zero” and “the game itself is zero” are different assertions; a zero-valued position need not lack legal moves.

## 3. Numeric Forms and the Simplicity Rule

### 3.1 Numeric Forms, Option Bounds, and the Comparison Criterion

Recursively, a short game is a **numeric form** if all its options are numbers and every left option is strictly smaller than every right option:

\[
x=\{X^L\mid X^R\},
\qquad
\forall x^L\in X^L,\ \forall x^R\in X^R:\ x^L<x^R.
\]

The game values represented by finite numeric forms are called **finite Conway numbers** in this chapter. Universal conditions over empty option sets hold vacuously, so \(\mathbf0\) is the first numeric form. By contrast, \(*=\{0\mid0\}\) fails \(0<0\), while \(\{1\mid-1\}\) fails \(1<-1\); neither is a numeric form.

**Lemma D6-C1 (Option bounds and comparison criterion for numbers; see [T5b] and [T6]).** For every finite number \(x\), all its options satisfy

\[
x^L<x<x^R.
\]

Moreover, for any finite numbers \(x,y\),

\[
x\leq y
\quad\Longleftrightarrow\quad
\left(\forall x^L\in X^L:\ x^L<y\right)
\ \land\
\left(\forall y^R\in Y^R:\ x<y^R\right).
\]

In particular, any two finite numbers are comparable.

**Proof.** First prove the option bounds by induction on birthdays. Fix a left option \(l\) of \(x\). In \(x-l\), if Left starts, Left moves \(x\) directly to \(l\), reaches a zero position, and wins as second player. If Right starts by moving in \(x\) to a right option \(r\), the numeric condition and the induction hypothesis give \(l<r\), so Left wins in \(r-l\). If Right instead moves in \(-l\), that move corresponds to some left option \(l^L\) of \(l\); Left replies by moving \(x\) to \(l\), and the induction hypothesis \(l^L<l\) again gives Left a win. Hence \(l<x\). A symmetric examination of \(x-r\) gives \(x<r\).

Now prove the comparison criterion. If some \(x^L\geq y\), Left can move first in \(x-y\) to \(x^L-y\) and then win as second player, so \(x\leq y\) fails. If some \(y^R\leq x\), Left makes the corresponding move in \(-y\), again defeating \(x\leq y\). Conversely, if every \(x^L<y\) and every \(x<y^R\), every opening move by Left in the difference leaves a strictly negative position, so Right wins and \(x\leq y\) holds.

Finally, prove comparability by induction on \(\beta(x)+\beta(y)\). If the right-hand side of the criterion holds, then \(x\leq y\). If it fails, the induction hypothesis applied to comparisons between an option and the other whole number gives some \(x^L\geq y\) or some \(y^R\leq x\). Together with the already proved option bounds \(x^L<x\) and \(y<y^R\), either case yields \(y<x\). QED.

### 3.2 Theorem D6-C2: The Simplicity Rule

**Theorem D6-C2 (The simplicity rule for finite numbers; see [T5a] and [T5b] for Conway's construction and [T6] for the modern proof framework).** Let \(G=\{G^L\mid G^R\}\) be a finite numeric form. Among all numbers satisfying

\[
\forall l\in G^L:\ l<x,
\qquad
\forall r\in G^R:\ x<r
\]

there is a unique game value of minimum birthday. If that value is denoted by \(x\), then

\[
G=x.
\]

Here “simplest” means specifically **of minimum birthday**, not of smallest numerator, smallest denominator, shortest notation, or midpoint location.

**Proof.** By Lemma D6-C1, \(G\) itself satisfies these strict inequalities, so the candidate set is nonempty. Choose a candidate \(x\) of minimum birthday. To prove \(G-x\in\mathcal P\), examine every type of opening move.

If Left moves in \(G\) to \(l\), then \(l-x<0\), so Right wins. If Right moves in \(G\) to \(r\), then \(r-x>0\), so Left wins.

If Left moves in \(-x\), the move corresponds to some right option \(x^R\) of \(x\). By the option bounds, \(x^R>x\), so \(x^R\) exceeds every \(l\in G^L\). But \(x^R\) has smaller birthday and cannot also satisfy the original candidate conditions, for that would contradict the minimality of \(x\). Therefore some \(r\in G^R\) satisfies \(r\leq x^R\). Right replies by moving \(G\) to \(r\), leaving \(r-x^R\leq0\), and Right wins as second player.

If Right moves in \(-x\), the move corresponds to some \(x^L<x\). By the same reasoning, some \(l\in G^L\) satisfies \(x^L\leq l\). Left replies by moving \(G\) to \(l\), leaving \(l-x^L\geq0\), and Left wins as second player.

All four types of opening move have been covered. Hence \(G-x\) is a second-player win, namely \(G=x\). If another candidate \(y\) had the same minimum birthday, the same argument would give \(G=y\), so \(x=y\). QED.

### 3.3 Direct Computations with the Simplicity Rule

Starting from \(\mathbf0\), the new numbers born on day 1 are \(\mathbf1\) and \(\mathbf{-1}\). The equalities in the following table are therefore determined by strict constraints and minimum birthdays, not guessed from notation.

| Numeric form | Strict constraints | Earliest-born value satisfying them |
|---|---|---|
| \(\{0\mid1\}\) | \(0<x<1\) | \(\frac12\) |
| \(\{0\mid2\}\) | \(0<x<2\) | \(1\) |
| \(\{-1\mid1\}\) | \(-1<x<1\) | \(0\) |
| \(\{0\mid\frac12\}\) | \(0<x<\frac12\) | \(\frac14\) |
| \(\{\frac12\mid1\}\) | \(\frac12<x<1\) | \(\frac34\) |
| \(\{0\mid\frac34\}\) | \(0<x<\frac34\) | \(\frac12\) |

For example, \(\{0\mid2\}=1\), because \(0<1<2\), whereas the earlier-born \(0\) fails the strict left inequality. On the other hand, \(\{0\mid\frac34\}=\frac12\); taking the arithmetic midpoint to obtain \(\frac38\) would be incorrect.

## 4. Dyadic-Rational Representation of Finite Conway Numbers

### 4.1 Canonical Forms for Integers and Dyadic Rationals

Nonnegative and nonpositive integers are constructed successively by

\[
\mathbf0=\{\mid\},
\qquad
\mathbf{n+1}=\{\mathbf n\mid\},
\qquad
\mathbf{-(n+1)}=\{\mid\mathbf{-n}\}
\quad(n\geq0).
\]

For every other dyadic rational, use its reduced odd-numerator representation. If \(k\geq0\) and \(m\in\mathbb Z\), put

\[
x=\frac{2m+1}{2^{k+1}},
\qquad
a=\frac m{2^k},
\qquad
b=\frac{m+1}{2^k},
\]

and define

\[
\mathbf x=\{\mathbf a\mid\mathbf b\}.
\]

The ordinary rational inequalities \(a<x<b\) guarantee the numeric condition. These canonical forms automatically have finite birthdays; for example,

\[
\beta(0)=0,
\qquad
\beta(1)=1,
\qquad
\beta\left(\frac12\right)=2,
\qquad
\beta\left(\frac34\right)=3,
\qquad
\beta\left(\frac58\right)=4.
\]

### 4.2 Theorem D6-D: Finite Numbers Are Exactly the Dyadic Rationals

**Theorem D6-D (Representation of finite Conway numbers; see [T5b] and [T6]).** Every finite Conway number equals exactly one dyadic rational represented by the canonical forms above. Conversely, every dyadic rational is represented by a finite Conway number, and game comparison agrees with the ordinary rational order.

**Proof.** Use strong induction on birthdays. At birthday \(0\), the only value is \(0\). Assume that every number of birthday less than \(n\) has been represented as a dyadic rational, and consider a numeric form \(G\) of birthday \(n\). All its options lie in the finite ordered set of earlier-born values.

By the simplicity rule, it suffices to find the earliest number satisfying every strict left and right constraint. If some earlier-born number satisfies the constraints, then \(G\) equals that old value, and the induction hypothesis supplies its dyadic representation. If no old value satisfies them, the largest left option and the smallest right option must be consecutive elements of the ordered set of old values; otherwise an old value between them would satisfy the constraints earlier. The earliest new value is then the midpoint of these two consecutive dyadic rationals, exactly as given by the form in Section 4.1.

If there are only left constraints, no old value can exceed the largest left endpoint, or it would satisfy the constraints earlier. That endpoint is therefore the current greatest integer endpoint, and the new value is the next integer. With only right constraints, the symmetric argument gives the preceding integer. With no constraints at either end, \(0\) already qualifies. Every option of these new forms predates day \(n\). If such a form had birthday less than \(n\), it would contradict the absence of an old value satisfying the constraints, so these are precisely the earliest new values of the present stage. By the simplicity rule, \(G\) equals the corresponding midpoint or integer.

Conversely, the recursion in Section 4.1 visibly produces only finite forms, and ordinary rational inequalities ensure the numeric condition. Induction on the sum of birthdays of these canonical forms, using the comparison criterion in Lemma D6-C1, shows that \(a<b\) exactly when \(\mathbf a<\mathbf b\). The representation is therefore unique, and no dyadic rational is omitted. QED.

In particular, \(\frac13\) is not among the finite Conway numbers of this chapter. Its place within the full surreal-number system belongs to the interface region and cannot be claimed as already constructed on the basis of this finite theorem.

### 4.3 Two Numerical Identities for Sums

Let \(\frac12=\{0\mid1\}\). The definition of sum and the simplicity rule give

\[
\frac12+1=\{1\mid2\}=\frac32,
\]

and consequently

\[
\frac12+\frac12
=\left\{\frac12\ \middle|\ \frac32\right\}
=1,
\]

because \(1\) is the earliest number strictly between \(\frac12\) and \(\frac32\). The independent program also directly recomputes

\[
\frac14+\frac14=\frac12,
\qquad
\frac34+\frac14=1.
\]

These identities show that addition of finite numbers agrees with rational-number intuition, but this chapter does not develop the full arithmetic of surreal numbers.

## 5. Classical Worked Example: Small Domineering Positions

### 5.1 Rules and Basic Positions

In Domineering, Left covers an adjacent vertical pair of cells on each move, while Right covers an adjacent horizontal pair. Covered cells are removed, and a player unable to move loses. Denote the two-cell vertical board, the two-cell horizontal board, and the two-by-two square by \(V_2,H_2,Q_2\), respectively.

A one-cell board has no legal move and therefore has value \(0\). On either two-cell board, only one player can move:

\[
V_2=\{0\mid\}=1,
\qquad
H_2=\{\mid0\}=-1.
\]

In \(Q_2\), every opening move by Left leaves a two-cell vertical board, and every opening move by Right leaves a two-cell horizontal board. Hence

\[
Q_2=\{V_2\mid H_2\}=\{1\mid-1\}.
\]

It belongs to \(\mathcal N\): after Left starts, Right has no move, and after Right starts, Left has no move. It is also a nonnumeric form, demonstrating that a win for the player to move implies neither impartiality nor the value star.

### 5.2 A Direct Zero-Valued Sum

In the disjunctive sum of a two-cell vertical board and a two-cell horizontal board, if Left first occupies the vertical board, Right occupies the horizontal one; if Right first occupies the horizontal board, Left occupies the vertical one. After the second player's move, the first player has no move. Therefore

\[
V_2+H_2=0.
\]

This agrees with \(1+(-1)=0\), but the conclusion has just been proved directly from legal moves without relying on a numerical formula.

### 5.3 Why SG XOR Cannot Be Applied

The left option set of \(V_2\) is \(\{0\}\), while its right option set is empty. The players have different move sets, so this is not an impartial position. The Grundy recursion and XOR decomposition of Round 4 cannot assign it an SG value without an additional theorem. Impartial games can be embedded into this chapter's framework as partizan games with identical options for both players; the reverse reduction of an arbitrary partizan position to the impartial framework is invalid.

## 6. Failure-Analysis Matrix

| Invalid operation or overreach | Minimal counterexample or cause of failure | Boundary adopted in this chapter |
|---|---|---|
| Describe general partizan games using only P/N classes | \(1\in\mathcal L\), whereas \(-1\in\mathcal R\) | Use the four classes \(\mathcal L,\mathcal R,\mathcal N,\mathcal P\) |
| Apply Grundy values and XOR to arbitrary partizan positions | The players have different options in \(V_2\), so impartiality fails | Restrict SG to impartial components satisfying its hypotheses |
| Use the simplicity rule without checking the numeric condition | In \(*=\{0\mid0\}\), the assertion \(0<0\) is false | First verify that all options are numbers and every left option is smaller than every right option |
| Interpret “simplest” as the arithmetic midpoint | \(\{0\mid\frac34\}=\frac12\), not \(\frac38\) | Simplicity is determined by birthday, not by an interval midpoint |
| Identify equality of game values with identical forms or terminality | \(\{-1\mid1\}=0\), although this form has legal moves | Equality means that the difference position belongs to \(\mathcal P\) |
| Assume that finite Conway numbers include every rational number | \(\frac13\) is not a dyadic rational | Finite numbers are exactly the dyadic rationals; other numbers belong to the interface region |
| Assume that every nonnumeric form is a win for the player to move | \(\{\frac12\mid\frac14\}\) is not numeric but belongs to \(\mathcal L\) | Determine numeric status and outcome class separately |
| Transfer a normal-play conclusion directly to misère play | Under normal play \(V_2\in\mathcal L\), but under misère play \(V_2\in\mathcal R\) | Recompute the recursion after changing the terminal rule |
| Treat finite enumeration as a general proof | The program checks only \(64\) low-birthday forms | Universal conclusions remain the responsibility of the inductive proofs D6-A—D6-D |

## 7. Exercises

1. Using only legal moves and Theorem D6-A, determine the outcome classes of \(\mathbf0,\mathbf1,\mathbf{-1},*,\{1\mid-1\}\).
2. Prove \(-*=*\) and \(*+*=0\), and explain why these do not imply \(*=0\).
3. Use the simplicity rule to evaluate \(\{0\mid\frac34\}\), \(\{0\mid2\}\), and \(\{-1\mid1\}\).
4. Decide whether \(\{\frac12\mid\frac14\}\) is numeric and determine its outcome class. Does failure of numericity alone determine the outcome?
5. For the Domineering positions \(V_2+H_2\) and \(Q_2\), give winning strategies that do not depend on Conway numerical formulas.
6. Why is \(\frac13\) outside the finite-number scope of Theorem D6-D? What can and cannot be supported by this round's enumeration of \(64\) forms?

## 8. Solutions

1. The terminal position belongs to \(\mathcal P\). In \(\mathbf1\), Left can move to a terminal position when starting, while Right has no move when starting, so the class is \(\mathcal L\); symmetrically, \(\mathbf{-1}\) belongs to \(\mathcal R\). In \(*\), either player can move to a terminal position, so the class is \(\mathcal N\). In \(\{1\mid-1\}\), Left starts by moving to \(1\), after which Right has no right option; Right starts by moving to \(-1\), after which Left has no left option. Hence this class is also \(\mathcal N\).
2. Negation exchanges the left and right options, but both sides of \(*\) contain only \(0\), so its structure is unchanged. The players answer one another in the two star components of the sum, making it a second-player win, so \(*+*=0\). A single star, however, is a win for the player to move, whereas the zero position is a second-player win; therefore \(*\neq0\).
3. The three values are respectively \(\frac12,1,0\). Indeed, \(\frac12\) is the earliest-born number between \(0\) and \(\frac34\); \(1\) is the earliest-born number between \(0\) and \(2\); and \(0\), which has minimum possible birthday, already lies strictly between \(-1\) and \(1\).
4. The numeric condition fails because \(\frac12>\frac14\). If Left starts by moving to \(\frac12\), Right, as the starting player in a positive position, cannot make Right the winner. If Right starts by moving to \(\frac14\), Left wins as the starting player in a positive position. The position therefore belongs to \(\mathcal L\). Failure of numericity alone does not determine the outcome.
5. In \(V_2+H_2\), the second player occupies the other two-cell board, after which the first player has no move, so the sum is a second-player win. In \(Q_2\), after Left occupies either vertical pair, Right has no horizontal pair to occupy; after Right occupies either horizontal pair, Left has no vertical pair to occupy. The player to move therefore wins.
6. Theorem D6-D proves that finite numbers are exactly the dyadic rationals. The reduced denominator of \(\frac13\) is not a power of \(2\), so it lies outside that scope. Enumeration only cross-checks the outcomes, comparisons, and equalities of the listed forms and helps reveal counterexamples. It proves neither the representation theorem for all finite numbers nor a construction of \(\frac13\) in the full surreal numbers.

## 9. Round Closure and Later Interfaces

This round closes the four-outcome recursion for finite normal-play partizan games, negatives and basic comparison, option bounds and the simplicity rule for numbers, and the representation of finite Conway numbers as dyadic rationals. The Domineering examples connect these abstract definitions to explicitly executable legal moves.

The full surreal-number system, infinite or loopy games, advanced temperature theory, a unified misère theory, general canonicalization algorithms, and large-scale solutions of particular games have not been developed. Finite computation covers only the instances listed in the verification log. This round still completes only a local core unit of B1 and awards neither an L1 nor an L2 label to the whole branch. The next round's game-taxonomy work does not start automatically merely because this chapter is complete.
