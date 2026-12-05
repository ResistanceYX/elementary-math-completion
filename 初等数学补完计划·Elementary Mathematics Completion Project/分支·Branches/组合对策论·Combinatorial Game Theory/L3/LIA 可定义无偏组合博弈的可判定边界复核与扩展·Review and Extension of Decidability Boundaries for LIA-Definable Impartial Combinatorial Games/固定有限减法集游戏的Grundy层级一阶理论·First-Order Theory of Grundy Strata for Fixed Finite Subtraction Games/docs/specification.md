# 形式规格与候选定理·Formal Specification and Candidate Theorems

## 中文版

### 0. 状态与使用方式

本文件冻结新方向第 1 轮的形式对象、语义承诺、输入模式和候选算法。核查日为 2026-12-05，文献定义及出处见同目录《第一轮文献与形式化审计》。

- **规格状态**：`UBD_R1_SPEC_FROZEN`。
- **逐层引理**：`UBD_L1_CANDIDATE`，尚未完成正式证明登记。
- **主定理**：`UBD_T1_CANDIDATE`，尚未完成正式证明登记。
- **闭合状态**：`CANDIDATE_PROOF_PENDING`、`L3_NOT_AWARDED`。
- **本轮不交付**：求解器实现、有限测试冒充的证明、复杂度结论、公开问题解答或独立论文原创性结论。

下文把“一致有界深度”固定为**一致有界胜负深度**，并显式要求终止性。最长对局秩只是一项用于比较的辅助概念，不是本方向的隐藏替代假设。

### 1. 十项冻结规格

#### UBD-S1：状态维数与博弈描述

一个输入博弈写为

\[
\Pi=(r,\mathcal A,C,E,(T_a)_{a\in\mathcal A}),
\]

其中：

1. \(r\ge1\) 是固定状态维数，状态为 \(\bar x=(x_1,\ldots,x_r)\in\mathbb Z^r\)；
2. \(\mathcal A\) 是有限动作集，动作名只用于元层描述；
3. \(C(\bar x)\)、\(E(\bar x)\) 分别是以 \(\bar x\) 为自由变量的 LIA 合法状态、终端状态公式；
4. 每个 \(T_a(\bar x,\bar x')\) 是前态 \(\bar x\) 与后态 \(\bar x'\) 上的 LIA 公式。

双方在同一状态拥有同一个由 \(\mathcal A\) 与迁移公式决定的后继集，所以该模型无偏。状态不另含“轮到谁”的变量；每次行动后自然交换行动者。

#### UBD-S2：LIA 的语法和语义

论域始终为 \(\mathbb Z\)。项由整数常量、变量、加法、减法和固定整数常数倍的简写组成；不允许两个变量相乘。原子包括

\[
t=u,\qquad t\le u,
\]

并允许固定模数 \(q\ge2\) 的同余 \(t\equiv_q u\)，其含义为 \(q\mid(t-u)\)。公式允许 \(\bot,\top,\neg,\land,\lor,\to,\leftrightarrow\) 以及任意整数变量上的 \(\exists,\forall\)。

所有替换均指**捕捉规避替换**，必要时先重命名约束变量。固定常数倍、\(\ge\)、严格不等式和同余都可按标准方式归入 Presburger 算术，不引入一般乘法。

#### UBD-S3：合法迁移与正常形式

定义全局迁移及合法迁移关系

\[
T(\bar x,\bar x'):=\bigvee_{a\in\mathcal A}T_a(\bar x,\bar x'),
\]

\[
M(\bar x,\bar x'):=C(\bar x)\land T(\bar x,\bar x')\land C(\bar x').
\]

对合法状态 \(\bar x\)，其后继集为

\[
\sigma(\bar x)=\{\bar y\in\mathbb Z^r:M(\bar x,\bar y)\}.
\]

输入必须满足**正常形式条件**

\[
\forall\bar x\,\left[C(\bar x)\to
 \left(E(\bar x)\leftrightarrow
 \neg\exists\bar x'\,M(\bar x,\bar x')\right)\right].
\tag{NF}
\]

因此，合法终端恰好是无合法后继者，合法非终端至少有一个后继。迁移两端均为合法状态，避免非法状态通过空泛的后继量词混入胜负递归。

(NF) 是纯 LIA 句，可以判定。终止性和一致深度上界则是另外的语义承诺，不由 (NF) 替代。

#### UBD-S4：对局与终止承诺

从任意合法状态出发，一步对局必须沿 \(M\) 迁移。博弈**终止**当且仅当不存在从任何合法状态出发的无限对局；允许状态数无限，也允许单个状态有无限多个后继。

本方向只处理满足 (NF) 且终止的 \(\Pi\)。终止不是由“每条策略最终会赢”替代，也不是由存在有限胜负深度自动替代；它约束所有合法对局。

#### UBD-S5：正规玩法胜负语义

在终止承诺下，合法状态由逆迁移关系上的良基递归分为：

\[
\bar x\in\mathcal L_\Pi
\quad\text{若}\quad E(\bar x),
\]

\[
\bar x\in\mathcal W_\Pi
\quad\text{若存在}\quad \bar y\in\sigma(\bar x)
\text{ 使 }\bar y\in\mathcal L_\Pi,
\]

以及非终端情形

\[
\bar x\in\mathcal L_\Pi
\quad\text{若所有}\quad \bar y\in\sigma(\bar x)
\text{ 均属于 }\mathcal W_\Pi.
\]

正规玩法下当前行动者在终端失败。终止性给出 \(\mathcal W_\Pi\cup\mathcal L_\Pi=[C]\) 且二者不交，其中 \([C]\) 是合法状态集。没有平局谓词留给本理论另行猜测。

#### UBD-S6：胜负深度与承诺类

沿用 F1 定义 11 的递归：

\[
d_\Pi(\bar x)=
\begin{cases}
0,&\bar x\text{ 为终端},\\[2pt]
1+\min\{d_\Pi(\bar y):\bar y\in\mathcal L_\Pi\cap\sigma(\bar x)\},
 &\bar x\in\mathcal W_\Pi,\\[2pt]
1+\max\{d_\Pi(\bar y):\bar y\in\sigma(\bar x)\},
 &\bar x\in\mathcal L_\Pi.
\end{cases}
\]

若相应最小值或最大值不存在，则该深度无定义。定义

\[
\mathfrak U_K=\{\Pi:\Pi\text{ 满足 S1—S5 且 }
 \forall\bar x\in[C],\ d_\Pi(\bar x)\text{ 有定义且 }\le K\},
\]

\[
\mathfrak U=\bigcup_{K\in\mathbb N}\mathfrak U_K.
\]

本方向的对象是 \(\mathfrak U\)。逐点有限深度只要求各状态分别有定义，不能保证 \(\Pi\in\mathfrak U\)。

#### UBD-S7：最长对局秩只作比较

在终止博弈中，把最长对局秩记为

\[
\rho_\Pi(\bar x)=0\quad(\text{终端}),\qquad
\rho_\Pi(\bar x)=1+\sup_{\bar y\in\sigma(\bar x)}\rho_\Pi(\bar y)
\quad(\text{非终端}),
\]

仅在这些值具有所讨论的有限意义时使用“一致有界秩”的说法。

一致有限秩上界可通过归纳推出一致胜负深度上界；反向不成立。文献审计中的捷径链满足所有非终端 \(d=1\)，却有 \(\rho(n)=n\)。故本方向绝不在证明中把 \(d_\Pi\) 换成 \(\rho_\Pi\)，也不把结论写成“所有对局至多 \(K\) 步”。

#### UBD-S8：对象语言与完整理论

核心一阶结构为

\[
\mathfrak A_\Pi^{\mathrm{WL}}=
 (\mathbb Z,0,1,+,-,\le,(\equiv_q)_{q\ge2},
  \mathcal W_\Pi,\mathcal L_\Pi),
\]

其中 \(\mathcal W_\Pi\) 与 \(\mathcal L_\Pi\) 是固定的 \(r\) 元关系，分别由对象符号 \(\mathsf{Win}_\Pi\) 与 \(\mathsf{Lose}_\Pi\) 解释。

**完整胜负一阶理论**指

\[
\operatorname{Th}(\mathfrak A_\Pi^{\mathrm{WL}}),
\]

即该语言中所有在该结构内为真的闭句。闭句可以含任意量词交错，并把胜负谓词作用于任意 \(r\) 个 LIA 项；以 \(r=1\) 为例，可有

\[
\forall x\,\exists y\,
 (y>x\land\mathsf{Win}_\Pi(y)\land
  \neg\mathsf{Lose}_\Pi(y+x)).
\]

另设定义性扩张 \(\mathfrak A_\Pi^{\mathrm{game}}\)，加入 \(r\) 元谓词 \(C,E\) 和 \(2r\) 元谓词 \(M\)。它们本已 LIA 可定义，加入只是为了方便书写，不增加表达力。

对象语言不含量化博弈、动作、公式、策略、深度或规则集的变量；不含迁移的传递闭包、Grundy 函数、一般递归函数或变量乘法。元层算法可以读取 \(\Pi\) 和句子的语法，但这不等于把这些对象加入一阶结构。

#### UBD-S9：有效输入编码与两种模式

\(r\)、有限动作表、公式语法树、变量索引和整数常量均有有限编码；整数常量以二进制编码，已给上界 \(K\) 也以二进制编码。该选择只固定可计算输入，不附带复杂度主张。

算法分两种模式：

1. **已知上界模式**：输入 \((\Pi,K,\Phi)\)，承诺 \(\Pi\in\mathfrak U_K\)，\(\Phi\) 是对象语言闭句；
2. **未知上界承诺模式**：输入 \((\Pi,\Phi)\)，只承诺 \(\Pi\in\mathfrak U\)，不给 \(K\) 数值。

两种模式都先检查语法和 (NF)。语义承诺由输入前提承担；本方向不声称能够一般地判定终止性或 \(\Pi\in\mathfrak U\)。已知上界模式若发现覆盖失败，返回 `INVALID_BOUND`，而不是把该失败当作对象句的真假。

#### UBD-S10：排除项与评级边界

本方向暂不覆盖：misère、严格有偏博弈、带平局的一般非终止博弈、Grundy 值或函数符号、策略综合、传递闭包、任意特定公开游戏攻关，以及一般承诺识别。

即使候选定理随后获证，也只能考虑对**上述固定语言、上述承诺类**授予局部 L3。它不等于 L3-A 整体闭合，不等于 B1 或全部组合对策论闭合，也不等于 Grundy's game、Domineering、Cram 等公开问题获解。

### 2. 累积逐层公式

#### 2.1 定义

以下公式均以状态变量 \(\bar x\) 为自由变量，\(\bar y\) 为新鲜变量。定义

\[
W_0(\bar x):=\bot,\qquad
L_0(\bar x):=C(\bar x)\land E(\bar x).
\]

对 \(i\ge1\)，先定义当层候选

\[
A_i(\bar x):=C(\bar x)\land
 \exists\bar y\,\bigl(M(\bar x,\bar y)\land L_{i-1}(\bar y)\bigr),
\]

\[
B_i(\bar x):=C(\bar x)\land\neg E(\bar x)\land
 \forall\bar y\,\bigl(M(\bar x,\bar y)\to W_{i-1}(\bar y)\bigr),
\]

再显式取累积并集

\[
\boxed{W_i:=W_{i-1}\lor A_i},\qquad
\boxed{L_i:=L_{i-1}\lor B_i}.
\]

每一步都是有限 LIA 公式；是否再执行量词消去只影响表示，不改变语义。\(W_{i-1}\) 与 \(L_{i-1}\) 的显式保留使单调性成为语法事实，\(B_i\) 的 \(\neg E\) 防止把终端基例依赖在空真量词的偶然性质上。

#### 2.2 候选逐层引理 UBD-L1

**候选陈述。** 对任意满足 S1—S5 的 \(\Pi\) 和每个 \(i\in\mathbb N\)，在整数语义下：

\[
\bar x\models W_i
\quad\Longleftrightarrow\quad
\bar x\in\mathcal W_\Pi\text{ 且 }d_\Pi(\bar x)\le i,
\]

\[
\bar x\models L_i
\quad\Longleftrightarrow\quad
\bar x\in\mathcal L_\Pi\text{ 且 }d_\Pi(\bar x)\le i.
\]

特别地，\(W_i,L_i\) 都是合法状态的子集，二者不交，并对 \(i\) 单调。

**证明路线，不作为完成证明。** 基例应当是终端失败且深度 0。获胜步需要把“存在一个低层失败后继”与深度定义中的最小值对应；失败步需要把“所有后继均为低层获胜”与最大值对应。对无限分支失败状态，必须利用全部后继深度落在有限集合 \(\{0,\ldots,i-1\}\) 且后继非空来取得最大值，不能暗中使用有限分支假设。上述每一步将在第 2 轮写成双向归纳，而不是以几个例子代替。

### 3. 覆盖证书与候选主定理

#### 3.1 覆盖句

定义纯 LIA 闭句

\[
\operatorname{Cov}_i:=
 \forall\bar x\,\bigl(C(\bar x)\to
 W_i(\bar x)\lor L_i(\bar x)\bigr).
\]

由候选逐层引理，\(\operatorname{Cov}_i\) 为真当且仅当所有合法状态的胜负深度均不超过 \(i\)。反向包含 \(W_i\lor L_i\to C\) 由逐层公式自身保证，所以覆盖检查使用从 \(C\) 到并集的方向即可。

另可检查

\[
\operatorname{Disj}_i:=
 \forall\bar x\,\neg(W_i(\bar x)\land L_i(\bar x)),
\]

作为实现期的冗余防护，但它不是替代逐层引理的经验测试。

#### 3.2 候选可定义性结论 UBD-T1(a)

若 \(\Pi\in\mathfrak U_K\)，则 \(\operatorname{Cov}_K\) 应当为真，且候选逐层引理应给出

\[
\mathcal W_\Pi=\{\bar x:\bar x\models W_K\},\qquad
\mathcal L_\Pi=\{\bar x:\bar x\models L_K\}.
\]

因此胜负关系均应为 LIA 可定义，并在合法状态上互为补集。这里尚未登记该结论的证明；它是第 2 轮必须完成的第一项主结果。

#### 3.3 候选完整理论结论 UBD-T1(b)

对每个固定的 \(\Pi\in\mathfrak U\)，\(\operatorname{Th}(\mathfrak A_\Pi^{\mathrm{WL}})\) 应为可判定理论。定义性扩张 \(\mathfrak A_\Pi^{\mathrm{game}}\) 的完整理论也应可判定。

候选翻译 \(\mathcal R_i\) 递归遍历对象公式：

\[
\mathcal R_i(\mathsf{Win}_\Pi(\bar t))=W_i(\bar t),
\qquad
\mathcal R_i(\mathsf{Lose}_\Pi(\bar t))=L_i(\bar t),
\]

并按同态处理全部 LIA 原子、布尔连接词和量词。若使用定义性扩张，再令

\[
\mathcal R_i(C(\bar t))=C(\bar t),\quad
\mathcal R_i(E(\bar t))=E(\bar t),\quad
\mathcal R_i(M(\bar t,\bar u))=M(\bar t,\bar u).
\]

所有代入均捕捉规避。覆盖成立后，候选正确性应是

\[
\mathfrak A_\Pi\models\Phi
\quad\Longleftrightarrow\quad
\mathbb Z\models\mathcal R_K(\Phi).
\]

右端为纯 Presburger 句，由 Presburger（1929）及后续量词消去程序判定。对象句中的量词数量不受限制；判定不是只处理无数量词或单个胜负原子的片段。

#### 3.4 候选统一元算法 UBD-T1(c)

存在如下两种有效程序：

- **已知上界**：构造 \(W_K,L_K\)，判定 \(\operatorname{Cov}_K\)。若覆盖失败，返回 `INVALID_BOUND`；若覆盖成功，在输入承诺下翻译并判定 \(\Phi\)，输出 `TRUE` 或 `FALSE`。
- **未知上界但有存在承诺**：依次枚举 \(i=0,1,2,\ldots\)，构造并判定 \(\operatorname{Cov}_i\)，在首次成功时以该层翻译并判定 \(\Phi\)。若 \(\Pi\in\mathfrak U\)，该过程应终止。

未知上界模式是**承诺类上的总算法**，不是一般输入上的部分猜测器。对类外输入不承诺停机；即使某次类外运行停机，也不得据此宣称算法已经判定 \(\Pi\in\mathfrak U\) 或验证了终止性。

候选定理不给出运行时间上界，也不声称未知上界模式的停机时间可由输入长度以某个已知函数统一控制。

### 4. 第二轮证明义务清单

| 编号 | 必须完成的事项 | 本轮状态 | 主要失败风险 |
|---|---|---|---|
| P0 | 由终止性和 (NF) 固定胜负良基语义及穷尽互斥 | 待证 | 把有限状态归纳误用于无限状态或无限分支 |
| P1 | 证明 \(W_0,L_0\) 的深度 0 基例 | 待证 | 混淆正规玩法与 misère |
| P2 | 对 \(W_i\) 作双向归纳 | 待证 | 只证存在失败后继，未控制最小深度 |
| P3 | 对 \(L_i\) 作双向归纳 | 待证 | 对空后继或无限后继错误取最大值 |
| P4 | 证明单调、不交及 \(\operatorname{Cov}_i\) 的精确语义 | 待证 | 把逐点有限误作一致有界 |
| P5 | 证明覆盖后 \(W_i,L_i\) 是全局胜负公式 | 待证 | 只验证单状态命中 |
| P6 | 对任意对象公式作翻译正确性归纳 | 待证 | 变量捕捉、自由变量或量词交错处理错误 |
| P7 | 证明两种输入模式的终止与输出规则 | 待证 | 把承诺识别、超时或 `unknown` 混入布尔答案 |
| P8 | 逐项解析下列边界例并确认结论范围 | 待复核 | 删除困难例或以有限测试替代一般证明 |

只有 P0—P8 全部闭合，才可讨论局部 L3。若第 2 轮结束仍不能形成完整证明候选，或发现无法修复的实质障碍，应停止本路线，不以追加轮数掩盖停滞。

### 5. 敌对反例与边界测试册

以下均为**解析测试规格**，本轮没有把它们登记为程序实验结果。

#### A0：空合法状态集

\[
C=\bot,\qquad E=\bot,\qquad M=\bot.
\]

(NF) 与终止性 vacuously 成立。预期 \(W_0=L_0=\bot\)，且 \(\operatorname{Cov}_0\) 为真。该例检查算法是否能处理合法状态集为空的情形，而不是把整数论域变为空，也不是错误地要求至少一个终端。

#### A1：全终端博弈

\[
C(x):=x\ge0,\qquad E(x):=\top,\qquad M:=\bot.
\]

所有合法状态均为失败且深度 0。预期 \(L_0=C\)、\(W_0=\bot\)，覆盖在 \(i=0\) 成功。该例检查终端基例和零层停机。

#### A2：一致胜负深度、无界最长秩

采用文献审计第 4.2 节的捷径链。预期所有 \(n\ge1\) 都属于 \(W_1\)，0 属于 \(L_1\)，故 \(\operatorname{Cov}_1\) 为真；同时不得输出“最长对局至多一步”的错误结论。

#### A3：逐点有限、深度无一致上界

采用文献审计第 4.1 节的单步链。预期每个 \(n\) 最终出现在其对应层，但任何固定 \(i\) 都只能覆盖有限前缀，\(\operatorname{Cov}_i\) 永不对整个 \(C\) 为真。该例不得被删去，也不得被有限截断后冒充覆盖成功。

#### A4：无限分支的失败根

令

\[
\begin{aligned}
C(r,n):={}&(r=0\land n=0)\lor(r=1\land n\ge0)
 \lor(r=2\land n=0),\\
E(r,n):={}&r=2,
\end{aligned}
\]

\[
\begin{aligned}
M(r,n,r',n'):={}&(r=0\land n=0\land r'=1\land n'\ge0)\\
 &\lor(r=1\land n\ge0\land r'=2\land n'=0).
\end{aligned}
\]

根 \((0,0)\) 有无限多个后继 \((1,n)\)。每个 \((1,n)\) 只走到终端 \((2,0)\)，故均为深度 1 的获胜状态；根为深度 2 的失败状态。无限多个后继的深度集合仍为单点集 \(\{1\}\)，最大值存在。预期 \(\operatorname{Cov}_2\) 成立，此例专门阻止证明暗用有限分支。

#### A5：非终端死状态

采用文献审计第 4.3 节的描述。它违反 (NF)，应在语法／正常形式阶段被拒绝，不得进入覆盖算法。

#### A6：自环非终止博弈

\[
C(x):=x=0,\qquad E(x):=\bot,\qquad M(x,x'):=(x=0\land x'=0).
\]

(NF) 成立，但存在无限自环对局，违反终止承诺。该例说明 (NF) 不是终止性检查，也不能把覆盖算法的任何偶然行为当成一般终止性判定。

#### A7：变量捕捉探针

对任意含约束变量的 \(W_K,L_K\)，翻译必须先在内部重命名，再代入对象项。特别检查 \(\mathsf{Win}(\bar t)\) 出现在 \(\exists y\) 或 \(\forall y\) 内、而 \(W_K\) 自身也使用 \(y\) 的情形。正确性证明必须覆盖该情形，不能假定源码中的变量名天然不同。

#### A8：正规玩法隔离

A0—A4 均以终端失败为基例。若换成 misère，终端应获胜，现有 \(W_0,L_0\) 不再适用。本轮不得把任何正规玩法结果自动扩展到 misère。

### 6. 本轮结论与下一轮闸门

本轮已经固定可判定的语法／正常形式检查、不可偷偷省略的终止与一致深度承诺、完整一阶结构、两种上界输入模式、累积逐层公式和候选翻译路线。最重要的校准是：

1. 目标是完整理论，不是 WinState 或 WinForm；
2. 深度是胜负深度，不是最长对局秩；
3. 逐点有限不等于一致有界；
4. 覆盖搜索依赖承诺，不判定承诺；
5. 无限分支不能通过隐藏有限性假设处理。

**当前裁决：第一轮形式化完成，候选定理待证，L3 不授予。** 下一轮只应完成 P0—P8 的一般证明与敌对复核；证明未闭合前，不写实现驱动的“通过”结论。

# English Version

## 0. Status and Use

This document freezes the formal objects, semantic promises, input modes, and candidate algorithm for Round 1 of the new direction. The verification date is 5 December 2026. Source definitions and references appear in the companion *Round 1 Literature and Formalization Audit*.

- **Specification status**: `UBD_R1_SPEC_FROZEN`.
- **Layer lemma**: `UBD_L1_CANDIDATE`; no formal proof is registered.
- **Main theorem**: `UBD_T1_CANDIDATE`; no formal proof is registered.
- **Closure status**: `CANDIDATE_PROOF_PENDING` and `L3_NOT_AWARDED`.
- **Not delivered in this round**: a solver implementation, finite tests masquerading as proofs, complexity claims, solutions to open problems, or a conclusion of standalone-paper originality.

“Uniformly bounded depth” is fixed below to mean **uniformly bounded outcome depth**, with termination required explicitly. Longest-play rank is only an auxiliary comparison notion, not a hidden substitute hypothesis.

## 1. Ten Frozen Specifications

### UBD-S1: State Dimension and Game Description

An input game is written

\[
\Pi=(r,\mathcal A,C,E,(T_a)_{a\in\mathcal A}),
\]

where:

1. \(r\ge1\) is the fixed state dimension, and states are \(\bar x=(x_1,\ldots,x_r)\in\mathbb Z^r\);
2. \(\mathcal A\) is a finite action set, whose names belong only to the meta-level description;
3. \(C(\bar x)\) and \(E(\bar x)\) are LIA formulas with free variables \(\bar x\), denoting legal and terminal states, respectively; and
4. each \(T_a(\bar x,\bar x')\) is an LIA formula over predecessor variables \(\bar x\) and successor variables \(\bar x'\).

At any state, both players have the same successor set determined by \(\mathcal A\) and the transition formulas, so the model is impartial. No additional “player to move” state variable is needed; the mover alternates after each action.

### UBD-S2: Syntax and Semantics of LIA

The domain is always \(\mathbb Z\). Terms consist of integer constants, variables, addition, subtraction, and abbreviations for multiplication by fixed integer constants; multiplication of two variables is forbidden. Atoms include

\[
t=u,\qquad t\le u,
\]

together with congruences \(t\equiv_q u\) for fixed moduli \(q\ge2\), meaning \(q\mid(t-u)\). Formulas permit \(\bot,\top,\neg,\land,\lor,\to,\leftrightarrow\), and arbitrary \(\exists,\forall\) over integer variables.

Every substitution is **capture-avoiding**, with bound variables renamed whenever necessary. Fixed constant multiples, \(\ge\), strict inequalities, and congruences belong to Presburger arithmetic by standard encodings; no general multiplication is introduced.

### UBD-S3: Legal Transitions and Normal Form

Define the global transition and legal-move relations by

\[
T(\bar x,\bar x'):=\bigvee_{a\in\mathcal A}T_a(\bar x,\bar x'),
\]

\[
M(\bar x,\bar x'):=C(\bar x)\land T(\bar x,\bar x')\land C(\bar x').
\]

The successor set of a legal state \(\bar x\) is

\[
\sigma(\bar x)=\{\bar y\in\mathbb Z^r:M(\bar x,\bar y)\}.
\]

An input must satisfy the **normal-form condition**

\[
\forall\bar x\,\left[C(\bar x)\to
 \left(E(\bar x)\leftrightarrow
 \neg\exists\bar x'\,M(\bar x,\bar x')\right)\right].
\tag{NF}
\]

Thus a legal terminal is exactly a state without a legal successor, and every legal nonterminal has at least one successor. Both endpoints of a transition are legal, preventing illegal states from entering the outcome recursion through vacuous successor quantification.

Condition (NF) is a pure LIA sentence and is decidable. Termination and a uniform depth bound are separate semantic promises, not replacements for or consequences silently substituted for (NF).

### UBD-S4: Plays and the Termination Promise

From every legal state, each step of a play follows \(M\). A game **terminates** exactly when no infinite play starts from any legal state. Infinitely many states and infinite branching at a state are both permitted.

This direction treats only \(\Pi\) satisfying (NF) and termination. Termination is not replaced by “every strategy eventually wins,” nor silently inferred from finite outcome depths; it constrains every legal play.

### UBD-S5: Normal-Play Outcome Semantics

Under the termination promise, legal states are classified by well-founded recursion along the converse transition relation:

\[
\bar x\in\mathcal L_\Pi
\quad\text{if}\quad E(\bar x),
\]

\[
\bar x\in\mathcal W_\Pi
\quad\text{if there exists}\quad \bar y\in\sigma(\bar x)
\text{ with }\bar y\in\mathcal L_\Pi,
\]

and, in the nonterminal case,

\[
\bar x\in\mathcal L_\Pi
\quad\text{if every}\quad \bar y\in\sigma(\bar x)
\text{ belongs to }\mathcal W_\Pi.
\]

Under normal play, the player to move loses at a terminal. Termination yields \(\mathcal W_\Pi\cup\mathcal L_\Pi=[C]\) and disjointness, where \([C]\) is the set of legal states. No draw predicate is left for the theory to guess separately.

### UBD-S6: Outcome Depth and the Promise Class

Following Definition 11 of F1, define recursively

\[
d_\Pi(\bar x)=
\begin{cases}
0,&\bar x\text{ is terminal},\\[2pt]
1+\min\{d_\Pi(\bar y):\bar y\in\mathcal L_\Pi\cap\sigma(\bar x)\},
 &\bar x\in\mathcal W_\Pi,\\[2pt]
1+\max\{d_\Pi(\bar y):\bar y\in\sigma(\bar x)\},
 &\bar x\in\mathcal L_\Pi.
\end{cases}
\]

The depth is undefined if the required minimum or maximum does not exist. Set

\[
\mathfrak U_K=\{\Pi:\Pi\text{ satisfies S1—S5 and }
 \forall\bar x\in[C],\ d_\Pi(\bar x)\text{ is defined and }\le K\},
\]

\[
\mathfrak U=\bigcup_{K\in\mathbb N}\mathfrak U_K.
\]

The object of this direction is \(\mathfrak U\). Pointwise finite depth requires only that each state's depth be defined individually; it does not ensure \(\Pi\in\mathfrak U\).

### UBD-S7: Longest-Play Rank Is Only a Comparison

In a terminating game, write longest-play rank as

\[
\rho_\Pi(\bar x)=0\quad(\text{terminal}),\qquad
\rho_\Pi(\bar x)=1+\sup_{\bar y\in\sigma(\bar x)}\rho_\Pi(\bar y)
\quad(\text{nonterminal}),
\]

using “uniformly bounded rank” only when the values under discussion have the relevant finite meaning.

A uniform finite rank bound implies a uniform outcome-depth bound by induction; the converse fails. The shortcut chain in the literature audit has \(d=1\) at every nonterminal but \(\rho(n)=n\). Accordingly, no proof may replace \(d_\Pi\) by \(\rho_\Pi\), and no conclusion may be restated as “every play has at most \(K\) moves.”

### UBD-S8: Object Language and Complete Theory

The core first-order structure is

\[
\mathfrak A_\Pi^{\mathrm{WL}}=
 (\mathbb Z,0,1,+,-,\le,(\equiv_q)_{q\ge2},
  \mathcal W_\Pi,\mathcal L_\Pi),
\]

where \(\mathcal W_\Pi\) and \(\mathcal L_\Pi\) are fixed \(r\)-ary relations interpreting the object symbols \(\mathsf{Win}_\Pi\) and \(\mathsf{Lose}_\Pi\), respectively.

The **full first-order win/loss theory** is

\[
\operatorname{Th}(\mathfrak A_\Pi^{\mathrm{WL}}),
\]

the set of all sentences in this language true in the structure. Sentences may have arbitrary quantifier alternation and apply outcome predicates to arbitrary tuples of \(r\) LIA terms. For example, when \(r=1\), one may write

\[
\forall x\,\exists y\,
 (y>x\land\mathsf{Win}_\Pi(y)\land
  \neg\mathsf{Lose}_\Pi(y+x)).
\]

A definitional expansion \(\mathfrak A_\Pi^{\mathrm{game}}\) additionally contains the \(r\)-ary predicates \(C,E\) and the \(2r\)-ary predicate \(M\). These are already LIA-definable and are included only for notational convenience; they add no expressive power.

The object language contains no variables ranging over games, actions, formulas, strategies, depths, or rule sets. It contains no transition transitive closure, Grundy function, general recursive function, or variable multiplication. The meta-level algorithm may read the syntax of \(\Pi\) and a sentence, but that does not add these objects to the first-order structure.

### UBD-S9: Effective Input Encodings and Two Modes

The dimension \(r\), finite action table, formula syntax trees, variable indices, and integer constants all have finite encodings. Integer constants and any supplied bound \(K\) are encoded in binary. This fixes computable inputs without making a complexity claim.

There are two algorithmic modes:

1. **Known-bound mode**: the input is \((\Pi,K,\Phi)\), with the promise \(\Pi\in\mathfrak U_K\), and \(\Phi\) is an object-language sentence;
2. **Unknown-bound promise mode**: the input is \((\Pi,\Phi)\), with only the promise \(\Pi\in\mathfrak U\) and no numerical value of \(K\).

Both modes first check syntax and (NF). Semantic promises are input assumptions; this direction does not claim to decide termination or \(\Pi\in\mathfrak U\) in general. If coverage fails in known-bound mode, the algorithm returns `INVALID_BOUND`; it does not interpret that failure as the truth value of the object sentence.

### UBD-S10: Exclusions and Rating Boundary

The present direction excludes misère, strictly partizan games, general nonterminating games with draws, Grundy values or function symbols, strategy synthesis, transitive closure, campaigns on named open games, and general promise recognition.

Even if the candidate theorem is later proved, only a local L3 verdict for **the fixed language and promise class above** may be considered. It would not imply closure of L3-A as a whole, B1, or combinatorial game theory, nor would it solve Grundy's game, Domineering, Cram, or any other named open problem.

## 2. Cumulative Layer Formulas

### 2.1 Definition

All formulas below have free state variables \(\bar x\), with \(\bar y\) fresh. Define

\[
W_0(\bar x):=\bot,\qquad
L_0(\bar x):=C(\bar x)\land E(\bar x).
\]

For \(i\ge1\), first define the current-layer candidates

\[
A_i(\bar x):=C(\bar x)\land
 \exists\bar y\,\bigl(M(\bar x,\bar y)\land L_{i-1}(\bar y)\bigr),
\]

\[
B_i(\bar x):=C(\bar x)\land\neg E(\bar x)\land
 \forall\bar y\,\bigl(M(\bar x,\bar y)\to W_{i-1}(\bar y)\bigr),
\]

and then take explicit cumulative unions

\[
\boxed{W_i:=W_{i-1}\lor A_i},\qquad
\boxed{L_i:=L_{i-1}\lor B_i}.
\]

Every stage is a finite LIA formula; optional quantifier elimination changes only its representation, not its semantics. Explicitly retaining \(W_{i-1}\) and \(L_{i-1}\) makes monotonicity syntactic, while the \(\neg E\) guard in \(B_i\) prevents the terminal base case from depending accidentally on vacuous universal quantification.

### 2.2 Candidate Layer Lemma UBD-L1

**Candidate statement.** For every \(\Pi\) satisfying S1—S5 and every \(i\in\mathbb N\), over integer semantics,

\[
\bar x\models W_i
\quad\Longleftrightarrow\quad
\bar x\in\mathcal W_\Pi\text{ and }d_\Pi(\bar x)\le i,
\]

\[
\bar x\models L_i
\quad\Longleftrightarrow\quad
\bar x\in\mathcal L_\Pi\text{ and }d_\Pi(\bar x)\le i.
\]

In particular, \(W_i,L_i\) are subsets of legal states, are disjoint, and are monotone in \(i\).

**Proof route, not a registered proof.** The base case should identify losing terminals of depth zero. The winning step must connect existence of a lower-layer losing successor with the minimum in the depth definition. The losing step must connect the assertion that all successors are lower-layer winning states with the maximum. For an infinitely branching losing state, one must use nonemptiness and the fact that all successor depths lie in the finite set \(\{0,\ldots,i-1\}\) to obtain a maximum; finite branching may not be assumed. Round 2 must write each direction as an induction rather than substituting examples.

## 3. Coverage Certificates and Candidate Main Theorem

### 3.1 Coverage Sentence

Define the pure LIA sentence

\[
\operatorname{Cov}_i:=
 \forall\bar x\,\bigl(C(\bar x)\to
 W_i(\bar x)\lor L_i(\bar x)\bigr).
\]

Under the candidate layer lemma, \(\operatorname{Cov}_i\) is true exactly when every legal state has outcome depth at most \(i\). The reverse inclusion \(W_i\lor L_i\to C\) is built into the layer formulas, so coverage need only check the direction from \(C\) to the union.

One may additionally check

\[
\operatorname{Disj}_i:=
 \forall\bar x\,\neg(W_i(\bar x)\land L_i(\bar x)),
\]

as redundant protection in an implementation, but this does not replace the layer lemma by an empirical test.

### 3.2 Candidate Definability Conclusion UBD-T1(a)

If \(\Pi\in\mathfrak U_K\), then \(\operatorname{Cov}_K\) should be true, and the candidate layer lemma should yield

\[
\mathcal W_\Pi=\{\bar x:\bar x\models W_K\},\qquad
\mathcal L_\Pi=\{\bar x:\bar x\models L_K\}.
\]

Thus both outcome relations should be LIA-definable and complementary on legal states. This conclusion is not yet registered as proved; it is the first main result that Round 2 must establish.

### 3.3 Candidate Full-Theory Conclusion UBD-T1(b)

For every fixed \(\Pi\in\mathfrak U\), \(\operatorname{Th}(\mathfrak A_\Pi^{\mathrm{WL}})\) should be decidable. The full theory of the definitional expansion \(\mathfrak A_\Pi^{\mathrm{game}}\) should also be decidable.

The proposed translation \(\mathcal R_i\) recursively traverses an object formula:

\[
\mathcal R_i(\mathsf{Win}_\Pi(\bar t))=W_i(\bar t),
\qquad
\mathcal R_i(\mathsf{Lose}_\Pi(\bar t))=L_i(\bar t),
\]

and acts homomorphically on all LIA atoms, Boolean connectives, and quantifiers. For the definitional expansion, also set

\[
\mathcal R_i(C(\bar t))=C(\bar t),\quad
\mathcal R_i(E(\bar t))=E(\bar t),\quad
\mathcal R_i(M(\bar t,\bar u))=M(\bar t,\bar u).
\]

Every substitution is capture-avoiding. Once coverage holds, the proposed correctness property is

\[
\mathfrak A_\Pi\models\Phi
\quad\Longleftrightarrow\quad
\mathbb Z\models\mathcal R_K(\Phi).
\]

The right-hand side is a pure Presburger sentence, decidable by Presburger's (1929) result and later quantifier-elimination procedures. The object sentence may contain arbitrarily many quantifiers; the decision problem is not restricted to quantifier-free formulas or a single outcome atom.

### 3.4 Candidate Uniform Meta-Algorithm UBD-T1(c)

The following two effective procedures are proposed:

- **Known bound**: construct \(W_K,L_K\) and decide \(\operatorname{Cov}_K\). If coverage fails, return `INVALID_BOUND`. If it holds, translate and decide \(\Phi\) under the input promise, returning `TRUE` or `FALSE`.
- **Unknown bound with an existence promise**: enumerate \(i=0,1,2,\ldots\), constructing and deciding \(\operatorname{Cov}_i\). At the first success, translate and decide \(\Phi\) at that layer. If \(\Pi\in\mathfrak U\), this process should terminate.

Unknown-bound mode is a **total algorithm on the promise class**, not a partial guesser on arbitrary inputs. No termination is promised outside the class. Even if a particular run outside the class happens to halt, that does not justify a claim that the algorithm decides \(\Pi\in\mathfrak U\) or verifies termination.

The candidate theorem supplies no runtime bound and does not claim that the halting time of unknown-bound mode is uniformly controlled by a known function of input length.

## 4. Proof Obligations for Round 2

| ID | Required item | Current status | Principal failure risk |
|---|---|---|---|
| P0 | Fix well-founded outcome semantics and exhaustive disjointness using termination and (NF) | Pending | Applying finite-state induction to infinitely many states or infinite branching |
| P1 | Prove the depth-zero base case for \(W_0,L_0\) | Pending | Confusing normal play with misère |
| P2 | Prove both directions for \(W_i\) | Pending | Showing only a losing successor, without controlling minimum depth |
| P3 | Prove both directions for \(L_i\) | Pending | Taking a maximum incorrectly over empty or infinite successors |
| P4 | Prove monotonicity, disjointness, and the exact semantics of \(\operatorname{Cov}_i\) | Pending | Confusing pointwise finiteness with a uniform bound |
| P5 | Prove that coverage makes \(W_i,L_i\) global outcome formulas | Pending | Verifying only membership of one state |
| P6 | Prove translation correctness for arbitrary object formulas | Pending | Variable capture, free variables, or quantifier alternation handled incorrectly |
| P7 | Prove termination and output rules for both input modes | Pending | Mixing promise recognition, timeout, or `unknown` into a Boolean answer |
| P8 | Resolve every boundary example below and confirm the conclusion's scope | Pending review | Deleting difficult examples or replacing general proofs by finite tests |

Only after P0—P8 are all closed may a local L3 verdict be considered. If Round 2 ends without a complete proof candidate, or if a material irreparable obstruction emerges, this route should stop rather than conceal stagnation by adding rounds.

## 5. Adversarial Counterexamples and Boundary Test Register

These are **analytic test specifications**. Round 1 does not register them as results of program experiments.

### A0: Empty Legal-State Set

\[
C=\bot,\qquad E=\bot,\qquad M=\bot.
\]

Condition (NF) and termination hold vacuously. The expectation is \(W_0=L_0=\bot\), with \(\operatorname{Cov}_0\) true. This checks that the algorithm handles an empty set of legal states, without making the integer domain empty and without wrongly demanding at least one terminal.

### A1: All-Terminal Game

\[
C(x):=x\ge0,\qquad E(x):=\top,\qquad M:=\bot.
\]

Every legal state is losing of depth zero. The expectation is \(L_0=C\), \(W_0=\bot\), and coverage succeeds at \(i=0\). This checks the terminal base case and stopping at layer zero.

### A2: Uniform Outcome Depth but Unbounded Longest Rank

Use the shortcut chain in Section 4.2 of the literature audit. The expectation is that every \(n\ge1\) belongs to \(W_1\), zero belongs to \(L_1\), and \(\operatorname{Cov}_1\) holds. No erroneous conclusion that “every play has at most one move” may be drawn.

### A3: Pointwise Finite but Not Uniformly Bounded Depth

Use the unit chain in Section 4.1 of the literature audit. Every \(n\) should eventually occur in its corresponding layer, but any fixed \(i\) covers only a finite prefix, so \(\operatorname{Cov}_i\) never holds for all of \(C\). This example must not be deleted, and finite truncation must not be presented as successful coverage.

### A4: Infinitely Branching Losing Root

Let

\[
\begin{aligned}
C(r,n):={}&(r=0\land n=0)\lor(r=1\land n\ge0)
 \lor(r=2\land n=0),\\
E(r,n):={}&r=2,
\end{aligned}
\]

\[
\begin{aligned}
M(r,n,r',n'):={}&(r=0\land n=0\land r'=1\land n'\ge0)\\
 &\lor(r=1\land n\ge0\land r'=2\land n'=0).
\end{aligned}
\]

The root \((0,0)\) has infinitely many successors \((1,n)\). Each \((1,n)\) moves only to the terminal \((2,0)\), so it is winning of depth one; the root is losing of depth two. The infinite successor-depth set is nevertheless the singleton \(\{1\}\), whose maximum exists. Coverage \(\operatorname{Cov}_2\) is expected to hold. This example specifically prevents a proof from assuming finite branching.

### A5: Nonterminal Dead State

Use the description in Section 4.3 of the literature audit. It violates (NF) and must be rejected at the syntax/normal-form stage rather than enter the coverage algorithm.

### A6: Nonterminating Self-Loop

\[
C(x):=x=0,\qquad E(x):=\bot,\qquad M(x,x'):=(x=0\land x'=0).
\]

Condition (NF) holds, but the infinite self-loop violates termination. This shows that (NF) is not a termination check and that accidental behavior of coverage cannot be advertised as a general termination decision.

### A7: Variable-Capture Probe

Whenever \(W_K,L_K\) contain bound variables, translation must rename internally before substituting object terms. In particular, inspect \(\mathsf{Win}(\bar t)\) inside \(\exists y\) or \(\forall y\) when \(W_K\) itself uses \(y\). The correctness proof must cover this case rather than assume that source-code variable names happen to differ.

### A8: Isolation of Normal Play

A0—A4 all use losing terminals as the base case. Under misère, terminals are winning and the present \(W_0,L_0\) no longer apply. No normal-play result in this round automatically extends to misère.

## 6. Round 1 Conclusion and Gate to Round 2

Round 1 has fixed the decidable syntax/normal-form check, the termination and uniform-depth promises that may not be omitted, the full first-order structure, both bound-input modes, cumulative layer formulas, and the proposed translation route. Its principal calibrations are:

1. the target is a full theory, not WinState or WinForm;
2. depth means outcome depth, not longest-play rank;
3. pointwise finiteness does not imply a uniform bound;
4. coverage search relies on a promise and does not decide that promise; and
5. infinite branching must not be handled by a hidden finiteness assumption.

**Current verdict: Round 1 formalization is complete; the candidate theorem remains unproved; L3 is not awarded.** Round 2 should do only the general proofs and adversarial review required by P0—P8. No implementation-driven “pass” conclusion may be written before the proof closes.
