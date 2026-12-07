# 固定有限减法集博弈在后继封闭 LIA 位置集上的有限析取和之秩、Grundy 值、胜负与制胜迁移完整一阶理论

## 形式规格与候选定理

内部代号：`L3-A-CDS`  
轮次：第一轮  
日期：2026-12-07  
状态：`ROUND_1_SPEC_FROZEN`  
证明状态：`CANDIDATE_PROOF_PENDING`  
局部 L3 状态：`L3_NOT_AWARDED`

本文件只冻结形式对象、语义、候选定理和后续证明义务，不把有限计算或证明草图登记为一般证明。

## 1. 合法输入

一个输入实例为

\[
\mathfrak I=(m,S_1,\ldots,S_m,C),
\]

其中：

1. \(m\in\mathbb Z_{>0}\) 是本次输入中固定的有限堆数；
2. 每个 \(S_i\subseteq\mathbb Z_{>0}\) 非空且有限；
3. \(C(x_1,\ldots,x_m)\) 是一个自由变量恰为 \(x_1,\ldots,x_m\) 的 LIA／Presburger 公式；
4. \(C\) 在 \(\mathbb N^m\) 上定义的位置集非空；
5. 对每个 \(i\in\{1,\ldots,m\}\) 和每个 \(s\in S_i\)，均有

   \[
   \forall \bar x\in\mathbb N^m\;
   \bigl(C(\bar x)\land x_i\ge s
   \Longrightarrow C(\bar x-s\bar e_i)\bigr).
   \]

最后一项称为**后继封闭性**。这里 \(\bar e_i\) 是第 \(i\) 个标准基向量，其他坐标不变。

非空性和后继封闭性都是纯 Presburger 条件。元算法必须分别判定它们；失败时返回独立的非法输入状态，不能把非法输入转译成对象句的 `FALSE`。

### 1.1 后继封闭性的语义作用

目标语义不是在任意 \(C\) 上另行规定“只有落入 \(C\) 的后继才可走”。目标算法拒绝非后继封闭输入。对合法输入，从 \(C\) 内位置出发，无约束析取和的每一个合法后继天然仍在 \(C\) 内；因此整条有限游戏树都保留在 \(C\) 内。

若删去后继封闭性并改用“界外后继被删除”的替代语义，则 Grundy 值和最长对局秩都可能改变。该替代语义不是本方向的对象，只用于反例说明。

## 2. 无约束析取和及其在 \(C\) 上的限制

对 \(\bar x\in\mathbb N^m\)，无约束合法迁移关系为

\[
\bar x\longrightarrow\bar y
\]

当且仅当存在 \(i\) 和 \(s\in S_i\)，使得 \(x_i\ge s\)、\(y_i=x_i-s\)，且对所有 \(j\ne i\) 有 \(y_j=x_j\)。

对合法输入，目标博弈的位置集为 \(C(\mathbb N^m)\)，迁移关系就是上述关系在 \(C\) 上的限制。后继封闭性保证这不会删除任何从 \(C\) 内位置出发的无约束合法迁移。

每次行动使坐标和至少减少

\[
a_{\min}:=\min\bigcup_{i=1}^m S_i>0,
\]

故不存在无限对局，且每个位置的后续游戏图有限。

## 3. 四个精确语义

### 3.1 最长对局秩

令 \(\operatorname{Play}(\bar x)\) 为从 \(\bar x\) 出发的全部有限对局，\(|\pi|\) 为对局 \(\pi\) 的行动数。定义

\[
\rho_\Sigma(\bar x)=\max\{|\pi|:\pi\in\operatorname{Play}(\bar x)\}.
\]

等价地，\(\rho_\Sigma(\bar x)=0\) 当 \(\bar x\) 无合法行动；否则

\[
\rho_\Sigma(\bar x)
=1+\max_{\bar x\to\bar y}\rho_\Sigma(\bar y).
\]

这里使用的是**最长对局秩／图高度**，不是以最优策略尽快或尽量延迟终局定义的 remoteness。

### 3.2 Grundy 值

对 \(\bar x\in C\)，递归定义

\[
g_\Sigma(\bar x)
=\operatorname{mex}\{g_\Sigma(\bar y):\bar x\to\bar y\}.
\]

由于后继有限且无环，该定义唯一。关系 \(G_\Sigma\) 只在 \(C\) 内成立。

### 3.3 正规玩法胜负

\(W_\Sigma(\bar x)\) 表示当前行动方在正规玩法下有必胜策略。递归语义为

\[
W_\Sigma(\bar x)
\iff \exists\bar y\;(\bar x\to\bar y\land\neg W_\Sigma(\bar y)).
\]

### 3.4 制胜迁移

定义

\[
O_\Sigma(\bar x,\bar y)
\iff
M_\Sigma(\bar x,\bar y)
\land W_\Sigma(\bar x)
\land\neg W_\Sigma(\bar y),
\]

其中 \(M_\Sigma\) 是带 \(C(\bar x)\land C(\bar y)\) 限定的合法迁移关系。

## 4. 对象语言

对象结构以 \(\mathbb N\) 为论域，包含：

- 常量 \(0,1\)，加法 \(+\)，相等和顺序关系；
- \(m\) 元关系 \(C\)；
- \(2m\) 元关系 \(M_\Sigma\)；
- \(m\) 元关系 \(W_\Sigma\)；
- \(m+1\) 元关系 \(R_\Sigma\)，语义为 \(R_\Sigma(\bar x,r)\iff\bar x\in C\land\rho_\Sigma(\bar x)=r\)；
- \(m+1\) 元关系 \(G_\Sigma\)，语义为 \(G_\Sigma(\bar x,k)\iff\bar x\in C\land g_\Sigma(\bar x)=k\)；
- \(2m\) 元关系 \(O_\Sigma\)。

允许布尔联结词以及任意交错的 \(\exists,\forall\) 量词。关系符号可作用于 Presburger 项，并允许跨坐标加减常数、比较和布尔组合。

对象语言不允许：

- 量化堆数、堆列表、规则集、游戏、策略、公式或自然数以外的对象；
- 量化关系本身；
- 传递闭包或二阶量化；
- 一个行动同时改变多个分量的一般耦合移动；
- 乘法扩张、loopy、有偏或 misère 语义。

元算法可以接收任意有限的 \(m\)，但每个实例的对象语言把 \(m\) 固定为常数。

## 5. 候选定理

以下命题全部为 `CANDIDATE`。第二轮必须给出覆盖全部合法输入的一般证明，不能只引用第一轮有限测试。

### 候选定理 A：单分量 Grundy 层级的有限前缀—周期表达

对每个固定非空有限 \(S\subseteq\mathbb Z_{>0}\)，单分量 Grundy 函数

\[
g_S(n)=\operatorname{mex}\{g_S(n-s):s\in S,\ n\ge s\}
\]

满足：

1. \(0\le g_S(n)\le |S|\)；
2. 存在有效可构造的 \(N_S,p_S\)，使所有 \(n\ge N_S\) 都有

   \[
   g_S(n+p_S)=g_S(n);
   \]
3. 每个层级 \(\{n:g_S(n)=j\}\) 都是纯 LIA 可定义集合。

该部分是本项目“固定有限减法集游戏的 Grundy 层级一阶理论”的复用引理，不计为本方向独立新增量。

### 候选定理 B：整体 Grundy 值的 XOR 公式

令 \(g_{S_i}\) 为第 \(i\) 个单分量游戏的 Grundy 函数。则对所有合法输入和 \(\bar x\in C\)，

\[
\boxed{
g_\Sigma(\bar x)=
\bigoplus_{i=1}^{m}g_{S_i}(x_i)
}
\]

且

\[
W_\Sigma(\bar x)
\iff \bigoplus_{i=1}^{m}g_{S_i}(x_i)\ne0.
\]

证明义务包括：后继封闭性使受限游戏树与无约束析取和游戏树一致；随后使用经典 Sprague–Grundy 析取和定理。经典 XOR 定理和本项目既有固定规则集族的 XOR 数值关系均不得重复包装为新成果。

### 候选定理 C：精确最长对局秩公式

令 \(a_i=\min S_i\)。则单分量最长对局秩为

\[
\rho_{S_i}(n)=\left\lfloor\frac n{a_i}\right\rfloor,
\]

整体最长对局秩为

\[
\boxed{
\rho_\Sigma(\bar x)=
\sum_{i=1}^{m}\left\lfloor\frac{x_i}{a_i}\right\rfloor
}
\qquad(\bar x\in C).
\]

证明义务包括：

1. 第 \(i\) 个分量每步至少减少 \(a_i\)，故至多行动 \(\lfloor x_i/a_i\rfloor\) 次；
2. 每次选择 \(a_i\) 可实现该行动数；
3. 析取和的一条对局把各分量中的行动交错排列，总长度为各分量行动数之和；
4. 各分量的最长行动序列可同时实现，故整体上界可达。

### 候选定理 D：全部关系均可消去为纯 Presburger 公式

对每个合法输入，存在有效构造的纯 LIA 公式 \(\widehat C,\widehat M,\widehat W,\widehat R,\widehat G,\widehat O\)，分别在原对象结构上满足：

\[
C\leftrightarrow\widehat C,\quad
M_\Sigma\leftrightarrow\widehat M,\quad
W_\Sigma\leftrightarrow\widehat W,
\]

\[
R_\Sigma\leftrightarrow\widehat R,\quad
G_\Sigma\leftrightarrow\widehat G,\quad
O_\Sigma\leftrightarrow\widehat O.
\]

候选构造如下。

#### D1. Grundy 关系

设 \(V_i=\{0,\ldots,|S_i|\}\)，\(A_{i,j}(n)\) 是 \(g_{S_i}(n)=j\) 的纯 LIA 公式。则

\[
\widehat G(\bar x,k):=
C(\bar x)\land
\bigvee_{\substack{(j_1,\ldots,j_m)\in V_1\times\cdots\times V_m\\
j_1\oplus\cdots\oplus j_m=k}}
\bigwedge_{i=1}^{m}A_{i,j_i}(x_i).
\]

若 \(k\) 是变量，则额外枚举所有可能出现的有限 XOR 值 \(c\)，使用 \(k=c\) 的析取。

#### D2. 秩关系

对每个 \(i\)，用常数带余除法公式

\[
D_i(x_i,q_i):=
\exists r_i\;
(x_i=a_iq_i+r_i\land0\le r_i<a_i).
\]

然后定义

\[
\widehat R(\bar x,r):=
C(\bar x)\land
\exists q_1,\ldots,q_m\;
\left(\bigwedge_iD_i(x_i,q_i)\land r=q_1+\cdots+q_m\right).
\]

#### D3. 胜负、迁移和制胜迁移

取

\[
\widehat W(\bar x):=\neg\widehat G(\bar x,0),
\]

\[
\widehat M(\bar x,\bar y):=
C(\bar x)\land C(\bar y)\land
\bigvee_{i=1}^{m}\bigvee_{s\in S_i}
\left(y_i=x_i-s\land\bigwedge_{j\ne i}y_j=x_j\right),
\]

\[
\widehat O(\bar x,\bar y):=
\widehat M(\bar x,\bar y)\land
\widehat W(\bar x)\land\neg\widehat W(\bar y).
\]

上述 \(y_i=x_i-s\) 与自然数论域共同表达 \(x_i\ge s\)。

### 候选定理 E：完整一阶理论可判定

存在统一元算法，接收任意合法输入和任意闭合对象句 \(\varphi\)，有限终止并输出 `TRUE` 或 `FALSE`，且输出恰等于 \(\varphi\) 在本文件定义的结构中的真值。

候选路线：

1. 判定输入非空性和后继封闭性；
2. 构造每个分量的前缀—周期证书；
3. 用候选定理 D 消去新增关系；
4. 在消去过程中采用捕获规避替换，保持所有量词交错；
5. 对所得纯 Presburger 闭合句调用完整判定器；
6. 以输入验证、候选定理 A—D、替换引理和 Presburger 完备性证明 soundness 与 completeness。

候选定理 E 不是“存在某些可计算样例”，而是对任意有限 \(m\)、任意合法减法集族、任意后继封闭 LIA 公式和任意对象句的统一结论。

## 6. 元算法输出契约

后续实现必须区分：

- `VALID_INPUT`；
- `INVALID_EMPTY_POSITION_SET`；
- `INVALID_NOT_SUCCESSOR_CLOSED`；
- 其他明确的语法或编码错误；
- 对象句 `TRUE`；
- 对象句 `FALSE`；
- 资源限制或求解器不能决定时的 `UNKNOWN`。

`UNKNOWN`、超时或错误字段不得转换为布尔答案。有限测试通过数、生成文件数和求解器状态均不能替代候选定理 A—E 的一般证明。

## 7. 与相邻结果的边界

1. 本方向不是单堆减法集周期性的重新证明；
2. 本方向不是经典 Sprague–Grundy 定理的重新证明；
3. 本项目已有固定规则集族、固定堆数的 XOR 数值关系，本方向必须在其上处理多维高元关系、后继封闭 LIA 约束、无统一秩界的精确秩、胜负和制胜迁移完整理论；
4. 本方向不要求所有合法状态共享统一秩上界，因此不能直接套用一致有界最长对局秩模型；
5. 一般多维固定差向量游戏允许一个向量同时改变多个坐标，甚至可能含负坐标；本方向只允许单坐标减法。外部困难性、半线性猜想和算法结论均不能未经归约相互套用；
6. 不主张解决一般非负差向量游戏的 P 位置半线性猜想，不主张覆盖任意耦合移动，也不主张多项式时间或最优复杂度。

## 8. 第一轮有限基线的证据地位

第一轮有限程序只承担：

- 对候选 Grundy、秩、胜负和制胜迁移公式做独立语义对照；
- 对代表性后继封闭条件做有限穷举与求解器样本检查；
- 保留非后继封闭和耦合移动反例；
- 为后续统一翻译器提供具体回归样例。

即使全部有限检查通过，状态仍保持 `CANDIDATE_PROOF_PENDING` 和 `L3_NOT_AWARDED`。

## 9. 后续证明与验收门槛

第二轮至少需要完成：

1. 候选定理 A—E 的完整一般证明；
2. 后继封闭性引理和受限／无约束游戏树等值证明；
3. 秩公式的上下界与可达性证明；
4. 捕获规避替换的语法和语义引理；
5. 对全部合法输入的有限终止、soundness 和 completeness 证明；
6. 明确列出经典引用、本项目复用和本方向新增部分。

只有后续统一实现、对抗验证、独立复核和综合终审全部通过，才可另行裁决局部 L3。当前不授予局部 L3，不改变既有“3A、1B、2C、1D，共 7 个”的完成计数。
