# 第二轮完整证明、敌对复核与闭合裁决·Round 2 Complete Proofs, Adversarial Review, and Closure Decision

## 中文版

### 0. 状态、对象与裁决摘要

- **项目与方向**：初等数学补完计划，B1《组合对策论》后续研究；一致有界深度的 LIA 可定义无偏博弈之完整胜负一阶理论。
- **轮次与核查日**：新方向第 2 轮，2026-12-05。
- **证明对象**：同目录《形式规格与候选定理》冻结的 UBD-S1—S10、累积公式 \(W_i,L_i\)、覆盖句 \(\operatorname{Cov}_i\) 和翻译 \(\mathcal R_i\)。
- **本轮交付**：P0—P8 的一般证明与逐项敌对复核；不交付程序实验、复杂度结论或公开问题解答。
- **数学状态**：`UBD_L1_PROVED`、`UBD_T1_PROVED`、`R2_COMPLETE_PROOF_PASS`。
- **复核状态**：`R2_ADVERSARIAL_REVIEW_PASS`；A0—A8 全部解析，另增 A9 检查无上界后继深度。
- **评级状态**：`UBD_SCOPED_L3_PASS`，仅适用于第 9 节逐字限定的对象、语言与承诺类。
- **论文状态**：`PAPER_ORIGINALITY_NOT_ESTABLISHED`。本轮不把数学正确性等同于足够的研究增量，也不宣称可独立形成三区以上论文。

第二轮的结论是：候选逐层引理和主定理在所冻结的承诺类上成立，指定完整一阶理论可判定，因此可以授予**局部 L3**。该结论不扩张为 L3-A 整体、B1 整支、组合对策论整体或任何具体公开问题的闭合。

### 1. 证明约定与语义清洁化

#### 1.1 固定记号

固定满足 UBD-S1—S5 的博弈 \(\Pi\)。写

\[
[C]=\{\bar x\in\mathbb Z^r:C(\bar x)\text{ 为真}\},
\qquad
\sigma(\bar x)=\{\bar y\in\mathbb Z^r:M(\bar x,\bar y)\}.
\]

合法迁移 \(M\) 已含两端合法条件。正常形式条件 (NF) 给出：对 \(\bar x\in[C]\)，

\[
E(\bar x)\quad\Longleftrightarrow\quad \sigma(\bar x)=\varnothing.
\]

所有对局均沿 \(M\) 前进；终止性意味着不存在从合法状态出发的无限对局。证明只使用有穷公式构造、对自然数层数 \(i\) 的数学归纳法，以及由无无限对局给出的良基归纳。任何时候都不假定状态集有限或分支有限。

#### 1.2 部分深度函数的无歧义读取

表达式 \(d_\Pi(\bar x)\le i\) 本身包含“\(d_\Pi(\bar x)\) 有定义”。为使逐层引理在全部终止输入上也有确定含义，采用以下部分函数读取：

1. 终端深度为 \(0\)；
2. 对获胜状态 \(\bar x\)，收集所有**已有定义**的失败后继深度。只要该自然数集合非空，就取其最小值并加 \(1\)；若为空，则深度无定义；
3. 对非终端失败状态 \(\bar x\)，要求全部后继深度均有定义，且这些深度组成的最大值存在，再取最大值加 \(1\)；否则深度无定义。

非空自然数集合总有最小值，但无限自然数集合未必有最大值。上述读取只澄清承诺类外的部分函数边界；在 \(\mathfrak U\) 内所有深度均有定义，因而与冻结规格的递归式完全一致。主定理不依赖任何对未定义深度的猜测。

#### 1.3 证据边界

第 2—6 节是本地一般推导。A0—A9 是解析反例与边界例，不承担全称证明。Presburger 判定只作为已建立的外部判定定理使用；本轮没有把有限枚举、求解器输出或后端 `unknown` 当作数学证据。

### 2. P0：良基胜负语义、穷尽性与互斥性

#### 2.1 引理：合法状态被唯一划分为胜负两类

**引理 UBD-P0。** 若 \(\Pi\) 满足 (NF) 且终止，则每个合法状态唯一属于 \(\mathcal W_\Pi\) 或 \(\mathcal L_\Pi\)，并满足

\[
\mathcal W_\Pi\cup\mathcal L_\Pi=[C],
\qquad
\mathcal W_\Pi\cap\mathcal L_\Pi=\varnothing.
\]

**证明。** 在合法状态上定义 \(\bar x\succ\bar y\) 当且仅当 \(M(\bar x,\bar y)\)。若良基归纳不适用于该关系，则会产生一条无限合法对局，违背终止性。因此对合法状态作沿后继方向的良基归纳。

若 \(\bar x\) 为终端，正规玩法直接令其为失败状态。若为非终端，(NF) 保证 \(\sigma(\bar x)\) 非空；归纳假设把每个后继唯一划分为获胜或失败。若存在失败后继，则 \(\bar x\) 获胜；否则全部后继均获胜，故 \(\bar x\) 失败。这给出穷尽性。

互斥性也在同一归纳中成立：终端没有失败后继，不会同时获胜；非终端若因某个失败后继而获胜，就不可能同时满足“全部后继均获胜”。因此没有剩余平局状态，也没有双重分类。证明没有对状态数或后继数作有限性假设。∎

由此，第一轮的正规玩法语义被固定为唯一胜负划分，P0 闭合。

### 3. P1—P3：累积逐层引理 UBD-L1

#### 3.1 定理陈述

**定理 UBD-L1。** 对任意满足 S1—S5 的 \(\Pi\)、任意 \(i\in\mathbb N\) 和任意整数状态 \(\bar x\)，

\[
\boxed{\bar x\models W_i
\quad\Longleftrightarrow\quad
\bar x\in\mathcal W_\Pi\text{ 且 }d_\Pi(\bar x)\le i,}
\]

\[
\boxed{\bar x\models L_i
\quad\Longleftrightarrow\quad
\bar x\in\mathcal L_\Pi\text{ 且 }d_\Pi(\bar x)\le i.}
\]

证明对 \(i\) 作数学归纳法，并在每一层分别证明两个方向。

#### 3.2 P1：深度零基例

由定义 \(W_0=\bot\)。获胜状态必有失败后继，其深度为某个最小值加一，故不存在深度 \(0\) 的获胜状态。因此 \(W_0\) 的等价式成立。

另一方面，\(L_0=C\land E\) 恰好选出合法终端。正规玩法下终端失败且深度为 \(0\)。反之，若非终端失败，则其深度为全部后继深度的最大值加一，至少为 \(1\)。所以失败且深度不超过 \(0\) 的状态恰好是合法终端，\(L_0\) 的等价式成立。P1 闭合。

#### 3.3 P2：获胜公式的双向归纳

设 \(i\ge1\)，并设 \(W_{i-1},L_{i-1}\) 已满足定理。只需处理新加入的

\[
A_i(\bar x)=C(\bar x)\land
\exists\bar y\,(M(\bar x,\bar y)\land L_{i-1}(\bar y)).
\]

**公式到语义。** 若 \(\bar x\models A_i\)，则存在合法后继 \(\bar y\) 满足 \(L_{i-1}\)。由归纳假设，\(\bar y\) 失败且 \(d_\Pi(\bar y)\le i-1\)。因此 \(\bar x\) 有失败后继，故为获胜状态。已有定义的失败后继深度集合非空，其最小值不超过 \(d_\Pi(\bar y)\)，于是

\[
d_\Pi(\bar x)
=1+\min\{d_\Pi(\bar z):\bar z\in\mathcal L_\Pi\cap\sigma(\bar x)\}
\le i.
\]

若 \(\bar x\models W_{i-1}\)，直接使用归纳假设。故 \(W_i=W_{i-1}\lor A_i\) 的每个成员均为深度至多 \(i\) 的获胜状态。

**语义到公式。** 设 \(\bar x\) 获胜且 \(d_\Pi(\bar x)\le i\)。若 \(d_\Pi(\bar x)\le i-1\)，归纳假设已给出 \(\bar x\models W_{i-1}\)。否则 \(d_\Pi(\bar x)=i\)。获胜深度的最小值由某个失败后继 \(\bar y\) 实际取得，且

\[
d_\Pi(\bar y)=i-1.
\]

由归纳假设，\(\bar y\models L_{i-1}\)，并有 \(M(\bar x,\bar y)\)。所以 \(\bar x\models A_i\)。两种情形均得 \(\bar x\models W_i\)。这里证明的不只是“存在失败后继”，还精确控制了失败后继深度的最小值。P2 闭合。

#### 3.4 P3：失败公式的双向归纳

仍设 \(i\ge1\) 及归纳假设。新加入的失败候选为

\[
B_i(\bar x)=C(\bar x)\land\neg E(\bar x)\land
\forall\bar y\,(M(\bar x,\bar y)\to W_{i-1}(\bar y)).
\]

**公式到语义。** 若 \(\bar x\models B_i\)，则它合法且非终端；(NF) 保证 \(\sigma(\bar x)\) 非空。对每个 \(\bar y\in\sigma(\bar x)\)，由 \(W_{i-1}\) 和归纳假设可知 \(\bar y\) 获胜且

\[
d_\Pi(\bar y)\in\{0,\ldots,i-1\}.
\]

故全部后继均获胜，\(\bar x\) 失败。虽然后继集合可以无限，但**深度值集合**是非空有限集合 \(\{0,\ldots,i-1\}\) 的子集，最大值存在且不超过 \(i-1\)。因此

\[
d_\Pi(\bar x)
=1+\max\{d_\Pi(\bar y):\bar y\in\sigma(\bar x)\}
\le i.
\]

若 \(\bar x\models L_{i-1}\)，直接使用归纳假设。故 \(L_i=L_{i-1}\lor B_i\) 的每个成员均为深度至多 \(i\) 的失败状态。

**语义到公式。** 设 \(\bar x\) 失败且 \(d_\Pi(\bar x)\le i\)。若为终端，则 \(\bar x\models L_0\)，从而属于 \(L_i\)。若为非终端，其所有后继均获胜；由于 \(d_\Pi(\bar x)\) 由这些后继深度的最大值加一得到，每个后继 \(\bar y\) 都有

\[
d_\Pi(\bar y)\le i-1.
\]

由归纳假设，所有后继均满足 \(W_{i-1}\)，故 \(\bar x\models B_i\)，从而满足 \(L_i\)。非终端条件和后继非空均由 (NF) 固定，没有对空集取最大值。P3 闭合。

至此，UBD-L1 的两个等价式对全部 \(i\) 成立。

#### 3.5 直接推论：合法性、单调性与不交性

由逐层等价式，\(W_i,L_i\) 都是 \([C]\) 的子集，并由 P0 互不相交。语法上的累积定义又直接给出

\[
W_i\to W_{i+1},
\qquad
L_i\to L_{i+1}.
\]

所以 \(\operatorname{Disj}_i\) 对每个 \(i\) 均为真。它是定理推论，而不是用有限测试代替定理的理由。

### 4. P4—P5：覆盖的精确语义与全局胜负公式

#### 4.1 覆盖定理

**定理 UBD-Cov。** 对满足 S1—S5 的 \(\Pi\)，以下两条件等价：

1. \(\operatorname{Cov}_i\) 为真；
2. 每个 \(\bar x\in[C]\) 的 \(d_\Pi(\bar x)\) 均有定义且不超过 \(i\)。

**证明。** 设条件 2 成立。P0 将每个合法状态分为获胜或失败；UBD-L1 分别给出 \(W_i\) 或 \(L_i\)，故 \(\operatorname{Cov}_i\) 成立。

反之，设 \(\operatorname{Cov}_i\) 成立并取合法状态 \(\bar x\)。若它获胜，覆盖给出 \(W_i\lor L_i\)；但 \(L_i\) 会使它同时失败，违背 P0 的互斥性，所以必有 \(W_i\)。UBD-L1 随即给出 \(d_\Pi(\bar x)\le i\)。失败情形同理。因此条件 2 成立。∎

由单调性，若 \(\operatorname{Cov}_i\) 成立且 \(j\ge i\)，则 \(\operatorname{Cov}_j\) 也成立。该定理把“覆盖全部状态”与“逐点有限”严格分开：前者要求一个共同的 \(i\)。

#### 4.2 P5 与 UBD-T1(a)

**定理 UBD-T1(a)。** 若 \(\Pi\in\mathfrak U_K\)，则 \(\operatorname{Cov}_K\) 为真，并且在全部整数状态上

\[
\boxed{\mathcal W_\Pi=\{\bar x:\bar x\models W_K\},}
\qquad
\boxed{\mathcal L_\Pi=\{\bar x:\bar x\models L_K\}.}
\]

**证明。** 一致上界假设给出 UBD-Cov 的条件 2，故 \(\operatorname{Cov}_K\) 成立。对任意状态，UBD-L1 已把 \(W_K\) 精确刻画为“获胜且深度至多 \(K\)”；在 \(\Pi\in\mathfrak U_K\) 时，所有获胜状态都满足该深度条件。反向包含同样由 UBD-L1 给出。失败关系完全同理。两公式都含合法状态约束，所以在非法状态上均为假；在合法状态上，它们由 P0 互为补集。∎

因此 P4、P5 和候选可定义性结论均闭合。覆盖不是对单个状态的命中测试，而是一次性合成全部合法状态上的胜负关系。

### 5. P6：任意对象公式的捕捉规避翻译

#### 5.1 翻译的完整递归定义

令 \(\mathfrak Z\) 表示不含胜负谓词的纯 Presburger 结构。对对象公式 \(\Phi\)，翻译 \(\mathcal R_i\) 按语法树递归：

\[
\mathcal R_i(\mathsf{Win}_\Pi(\bar t))=W_i(\bar t),
\qquad
\mathcal R_i(\mathsf{Lose}_\Pi(\bar t))=L_i(\bar t).
\]

纯 LIA 原子保持不变；对 \(\bot,\top,\neg,\land,\lor,\to,\leftrightarrow,\exists,\forall\) 均作同态递归。若使用定义性扩张，则

\[
\mathcal R_i(C(\bar t))=C(\bar t),\quad
\mathcal R_i(E(\bar t))=E(\bar t),\quad
\mathcal R_i(M(\bar t,\bar u))=M(\bar t,\bar u),
\]

其中右侧表示把相应定义公式捕捉规避地代入给定项。每次代入前，对代入项的自由变量与公式约束变量作冲突检查，并把约束变量改为新鲜变量。翻译保持自由变量集合，不依赖变量名的偶然差异。

#### 5.2 带赋值的翻译正确性

**引理 UBD-R。** 设 \(\Pi\in\mathfrak U_i\)。对任意对象公式 \(\Phi\)（包括含自由变量的公式）及任意整数赋值 \(\alpha\)，

\[
\boxed{
\mathfrak A_\Pi,\alpha\models\Phi
\quad\Longleftrightarrow\quad
\mathfrak Z,\alpha\models\mathcal R_i(\Phi).}
\]

这里 \(\mathfrak A_\Pi\) 可取核心结构或其定义性扩张。

**证明。** 对 \(\Phi\) 的语法结构作归纳。

*纯算术原子。* 两边具有相同的整数论域、项求值和算术关系，结论直接成立。

*胜负原子。* 令 \(\bar a\) 为 \(\bar t\) 在赋值 \(\alpha\) 下的整数元组。由 UBD-T1(a) 在层 \(i\) 的结论，

\[
\mathfrak A_\Pi,\alpha\models\mathsf{Win}_\Pi(\bar t)
\iff \bar a\in\mathcal W_\Pi
\iff \bar a\models W_i.
\]

标准代入引理给出

\[
\bar a\models W_i
\iff \mathfrak Z,\alpha\models W_i(\bar t),
\]

前提正是捕捉规避替换。失败原子同理。定义性扩张中的 \(C,E,M\) 原子也由同一定义展开和代入引理处理。

*布尔连接词。* 对归纳假设两侧分别应用同样的真值规则即可。

*量词。* 以存在量词为例：

\[
\begin{aligned}
\mathfrak A_\Pi,\alpha\models\exists z\,\Psi
&\iff \text{存在 }n\in\mathbb Z\text{ 使 }
  \mathfrak A_\Pi,\alpha[z\mapsto n]\models\Psi\\
&\iff \text{存在 }n\in\mathbb Z\text{ 使 }
  \mathfrak Z,\alpha[z\mapsto n]\models\mathcal R_i(\Psi)\\
&\iff \mathfrak Z,\alpha\models\exists z\,\mathcal R_i(\Psi).
\end{aligned}
\]

中间一步使用归纳假设；两边量词域均为 \(\mathbb Z\)。全称量词同理。因此任意量词交错都被覆盖。∎

#### 5.3 P6 与 UBD-T1(b)

对闭句 \(\Phi\) 不需要赋值，UBD-R 立即给出

\[
\boxed{
\mathfrak A_\Pi\models\Phi
\quad\Longleftrightarrow\quad
\mathfrak Z\models\mathcal R_i(\Phi).}
\]

右侧是纯 Presburger 闭句，可由 Presburger（1929）的判定结果及后续量词消去程序判定。因此：

**定理 UBD-T1(b)。** 对每个固定的 \(\Pi\in\mathfrak U\)，

\[
\operatorname{Th}(\mathfrak A_\Pi^{\mathrm{WL}})
\]

是可判定的完整一阶理论；定义性扩张 \(\mathfrak A_\Pi^{\mathrm{game}}\) 的完整理论同样可判定。固定 \(\Pi\) 属于 \(\mathfrak U\) 时，存在某个 \(K\in\mathbb N\) 使上述归约成立，所以即使不把 \(K\) 作为该固定理论的输入，判定算法仍然存在。

P6 闭合。该结论覆盖任意多次出现的胜负原子、任意项代入和任意量词交错，但仍是 S8 指定的一阶语言；它不覆盖量化博弈、策略、公式、深度或传递闭包。

### 6. P7：两种统一元算法及其输出规则

#### 6.1 已知上界模式

输入为 \((\Pi,K,\Phi)\)，承诺 \(\Pi\in\mathfrak U_K\)。算法为：

1. 检查有限语法编码和对象句的元数；语法错误直接拒绝，不输出真假；
2. 判定纯 LIA 句 (NF)，失败则拒绝该博弈描述；
3. 按有限递归构造 \(W_K,L_K\)，判定 \(\operatorname{Cov}_K\)；
4. 若覆盖失败，返回 `INVALID_BOUND`；
5. 若覆盖成功，计算 \(\mathcal R_K(\Phi)\)，以 Presburger 判定其真假，并分别返回 `TRUE` 或 `FALSE`。

**正确性与停机。** 语法构造只有有限步，(NF)、覆盖句和最终翻译句均由可判定的 Presburger 算术处理，所以各阶段均在有限时间结束。在承诺输入上，UBD-T1(a) 保证 \(\operatorname{Cov}_K\) 为真，随后 UBD-R 保证最终布尔答案与对象句真值一致。若覆盖失败，只能说明所给上界与输入假设不相容，不能据此给 \(\Phi\) 赋真假。

该程序的数学语义依赖承诺。对承诺外输入即使覆盖偶然成功，也不得把此次运行宣传为终止性或承诺类别的验证。

#### 6.2 未知上界但有存在承诺模式

输入为 \((\Pi,\Phi)\)，承诺 \(\Pi\in\mathfrak U\)。通过语法与 (NF) 检查后，依次对

\[
i=0,1,2,\ldots
\]

构造并判定 \(\operatorname{Cov}_i\)。在首次成功的层 \(i\) 上，翻译并判定 \(\mathcal R_i(\Phi)\)，返回 `TRUE` 或 `FALSE`。

**正确性与停机。** 因 \(\Pi\in\mathfrak U\)，存在 \(K\) 使所有合法状态深度至多 \(K\)。UBD-Cov 保证 \(\operatorname{Cov}_K\) 成功，所以枚举最迟在该层停止。首次成功层同样满足覆盖的精确语义，因此 UBD-R 保证输出正确。每次覆盖检查都是有限过程，故整个算法在承诺类上总停机。

对类外输入不承诺停机。类外偶然停机不构成 \(\Pi\in\mathfrak U\) 的判定证书；无限枚举、超时、后端 `unknown` 或异常也都不得被改写为对象句的布尔答案。数学算法使用总体的 Presburger 判定器；具体软件若不能给出确定结果，只能报告实现层未决或错误。

#### 6.3 无复杂度过界

两种程序只证明可判定性。构造至第 \(K\) 层、公式膨胀、量词消去成本和未知上界搜索时间均未给出渐近界；二进制编码的 \(K\) 也不被误当成一元输入长度。P7 闭合。

### 7. P8：A0—A8 的逐项敌对复核

#### 7.1 A0：空合法状态集

取 \(C=E=M=\bot\)。(NF) 的前提恒假，终止性 vacuously 成立；整数论域仍为非空的 \(\mathbb Z\)。由定义

\[
W_0=L_0=\bot,
\qquad
\operatorname{Cov}_0=\top.
\]

所有胜负关系为空，翻译把胜负原子替换为假。该例通过，且没有虚构一个终端状态。

#### 7.2 A1：全终端博弈

取 \(C(x)=x\ge0\)、\(E(x)=\top\)、\(M=\bot\)。所有合法状态均无后继且终端，(NF) 与终止性成立。由正规玩法，

\[
W_0=\bot,
\qquad L_0=C,
\qquad \operatorname{Cov}_0=\top.
\]

所有合法状态均为深度 \(0\) 的失败状态。零层停机正确。

#### 7.3 A2：捷径链

在 \(n\ge0\) 上，终端仅有 \(0\)，每个 \(n>0\) 可迁移到 \(0\) 或 \(n-1\)。每条迁移严格减小 \(n\)，故终止；(NF) 也成立。因为 \(0\models L_0\)，每个 \(n>0\) 都满足 \(A_1\)，所以

\[
L_1(n)\iff n=0,
\qquad
W_1(n)\iff n\ge1,
\qquad
\operatorname{Cov}_1=\top.
\]

同时沿逐一减一的边可从 \(n\) 走出长度 \(n\) 的对局，所以结论不是“每局至多一步”。该例通过，并确认使用的是胜负深度而非最长对局秩。

#### 7.4 A3：单步链

在 \(n\ge0\) 上，唯一非终端迁移为 \(n\to n-1\)。直接归纳得到

\[
L_i(n)\iff 0\le n\le i\text{ 且 }n\text{ 为偶数},
\]

\[
W_i(n)\iff 0\le n\le i\text{ 且 }n\text{ 为奇数}.
\]

因此 \(d(n)=n\)，每个状态最终出现于某一层，但对任何固定 \(i\)，状态 \(i+1\) 都未被 \(W_i\lor L_i\) 覆盖。故每个 \(\operatorname{Cov}_i\) 均为假，未知上界枚举在该例上不会成功停止。该困难例保留，证明它逐点有限深度却不属于 \(\mathfrak U\)。

#### 7.5 A4：无限分支失败根

根 \((0,0)\) 的后继为全部 \((1,n)\)，其中 \(n\ge0\)；每个 \((1,n)\) 只走到终端 \((2,0)\)。终端属于 \(L_0\)，所以全部 \((1,n)\) 属于 \(W_1\)。根非终端，且其全部后继属于 \(W_1\)，故根属于 \(L_2\)。

根的后继无限，但后继深度值集合是单点集 \(\{1\}\)，最大值为 \(1\)，根深度为 \(2\)。其余状态分别在第 \(0\) 层或第 \(1\) 层被覆盖，故

\[
\operatorname{Cov}_1=\bot,
\qquad
\operatorname{Cov}_2=\top.
\]

该例通过，P3 的证明没有使用有限分支。

#### 7.6 A5：非终端死状态

在 \(0\le x\le1\) 上令 \(E(x)=(x=0)\)、\(M=\bot\)。状态 \(1\) 合法、非终端且无后继，因此

\[
E(1)\leftrightarrow\neg\exists x'\,M(1,x')
\]

成为“假当且仅当真”，(NF) 失败。算法在正常形式阶段拒绝，不进入覆盖枚举，也不为空后继任意指定胜负深度。

#### 7.7 A6：自环非终止博弈

唯一合法状态 \(0\) 有后继 \(0\)，故 (NF) 成立；无限自环使终止承诺失败。由归纳法，

\[
W_i(0)=L_i(0)=\bot
\quad\text{对所有 }i.
\]

事实上，\(A_i\) 所需的 \(L_{i-1}\) 永远为假，而 \(B_i\) 的全称式必须把真实自环后继送入恒假的 \(W_{i-1}\)，也永远为假。因此所有 \(\operatorname{Cov}_i\) 均失败。该例既不进入承诺类，也不被用来声称一般终止性判定。

#### 7.8 A7：变量捕捉探针

设某个 \(W_K(x)\) 含约束变量 \(y\)，而对象原子为 \(\mathsf{Win}(y)\)，并出现在外层 \(\exists y\) 或 \(\forall y\) 内。若直接把 \(y\) 代入 \(W_K(x)\) 中的 \(x\)，代入项中的自由 \(y\) 可能被 \(W_K\) 内部的 \(\exists y\) 或 \(\forall y\) 捕获。

正确过程是先把内部约束变量改为新鲜变量 \(z\)，再作代入：

\[
W_K(x)\ \leadsto\ W_K^{[y\mapsto z]}(x),
\qquad
\mathcal R_K(\mathsf{Win}(y))=W_K^{[y\mapsto z]}(y).
\]

UBD-R 的赋值归纳和标准代入引理覆盖该情形；证明没有假设源变量名天然不同。该探针通过。

#### 7.9 A8：正规玩法隔离

A0—A4 均使用 \(L_0=C\land E\)，即终端失败。misère 玩法的终端为获胜，需交换基例并重新证明后续层语义。本轮所有定理只按正规玩法登记，没有自动扩展到 misère。

#### 7.10 增补 A9：终止但失败根的深度无定义

考虑变量 \((u,v)\)。合法状态为根 \((1,0)\) 及全部 \((0,n)\)（\(n\ge0\)）；唯一终端为 \((0,0)\)。链上迁移为

\[
(0,n)\to(0,n-1)\qquad(n>0),
\]

根迁移为

\[
(1,0)\to(0,n)\qquad n\text{ 为正奇数}.
\]

这些条件均可由 LIA 的等式、不等式和模 \(2\) 同余写出，迁移两端均合法。每条链严格减小 \(n\)，根离开后只能进入有限链，因此博弈终止且满足 (NF)。

每个正奇数 \(n=2k+1\) 的链起点具有深度 \(2k+1\)，故均为获胜状态；根的全部后继均获胜，所以根失败。但后继深度集合

\[
\{1,3,5,\ldots\}
\]

没有最大值，故根深度无定义。由 UBD-Cov，任何 \(\operatorname{Cov}_i\) 都不可能成立。该例与 F1 例 1 的结构一致，专门确认：**终止不等于逐点深度有定义，更不等于一致有界深度。** 它不是新定理，也不是对本方向主定理的反例，因为该博弈不在承诺类 \(\mathfrak U\) 内。

至此 A0—A8 全部解析，增补 A9 也未暴露证明漏洞；P8 闭合。

### 8. P0—P8 闭合总表与反向压力检查

| 义务 | 闭合位置 | 状态 | 决定性理由 |
|---|---|---|---|
| P0 | 第 2 节 | 已闭合 | 终止性支持良基归纳；(NF) 保证非终端后继非空 |
| P1 | 第 3.2 节 | 已闭合 | 正规玩法终端失败且深度为 0 |
| P2 | 第 3.3 节 | 已闭合 | 两个方向均控制失败后继深度的最小值 |
| P3 | 第 3.4 节 | 已闭合 | 非空后继的深度值落在有限集合，最大值存在 |
| P4 | 第 3.5、4.1 节 | 已闭合 | 单调、不交与覆盖的充要条件均已证明 |
| P5 | 第 4.2 节 | 已闭合 | 覆盖后在全部整数状态上合成胜负公式 |
| P6 | 第 5 节 | 已闭合 | 带赋值结构归纳、代入引理与量词域保持一致 |
| P7 | 第 6 节 | 已闭合 | 两种模式的停机、输出和类外行为分别界定 |
| P8 | 第 7 节 | 已闭合 | A0—A8 全部保留并解析，另增 A9 |

反向压力检查如下：

1. **删去一致有界而只留逐点有限**：A3 使所有固定层覆盖失败，证明路线不能推进到全局公式；
2. **删去终止性**：A6 表明 (NF) 单独不足，胜负划分与覆盖论证均不能无条件使用；
3. **删去 (NF)**：A5 使空后继与非终端声明冲突，失败深度的最大值语义失效；
4. **暗加有限分支**：A4 与 A9 均允许无限分支，现有证明只使用深度值集合的有限性或非空性；
5. **把深度改成最长对局秩**：A2 直接反驳，本轮没有作此替换；
6. **把覆盖搜索当成承诺识别**：A3、A6、A9 均显示类外搜索可以持续失败，算法不输出虚假的类别判断；
7. **把对象语言扩大**：传递闭包、Grundy 函数、策略量化等均不在翻译归纳的语法范围内，不得借本定理获判。

没有发现需要删除困难样例、降低全称量词范围或把后端未决改成布尔答案的情况。

### 9. 正式主定理与局部 L3 裁决

#### 9.1 主定理 UBD-T1

综合第 2—6 节，冻结的候选主定理现登记为：

- **UBD-T1(a)，可定义性**：若 \(\Pi\in\mathfrak U_K\)，则 \(W_K,L_K\) 分别在全部整数状态上定义 \(\mathcal W_\Pi,\mathcal L_\Pi\)；
- **UBD-T1(b)，完整理论**：每个固定 \(\Pi\in\mathfrak U\) 的 \(\operatorname{Th}(\mathfrak A_\Pi^{\mathrm{WL}})\) 可判定，定义性扩张的完整理论亦可判定；
- **UBD-T1(c)，统一元算法**：已知上界模式和未知上界存在承诺模式均按第 6 节给出有效判定程序，后者在承诺类上保证停机。

证明只依赖本方向的一般归纳、经典 Presburger 可判定性和标准代入引理。该登记不依赖有限程序实验。

#### 9.2 L3 的五项绑定

依据项目章程 v0.3 的 L3 定义，本次评级逐项绑定为：

| 项目 | 本次裁决 |
|---|---|
| 对象 | 每个固定 \(\Pi\in\mathfrak U\) 的完整胜负一阶理论及其指定定义性扩张 |
| 范围 | 满足 S1—S5 与 (NF) 的正规玩法 LIA 可定义无偏博弈；终止且所有合法状态的一致胜负深度有共同有限上界 |
| 级别 | L3 逻辑闭合，通过可判定性而非 L4 |
| 裁决依据 | 本文 UBD-P0、UBD-L1、UBD-Cov、UBD-R、UBD-T1(a)—(c)；Presburger（1929）及 Cooper（1972）的判定背景 |
| 核查日 | 2026-12-05 |

据此登记：

\[
\boxed{\texttt{UBD\_SCOPED\_L3\_PASS}.}
\]

这是一项**与固定有限减法集游戏方向同级、对象不同的局部闭合**。它不表示两者互相包含，也不把先前方向的结论用作本证明的未证前提。

#### 9.3 明确不授予的内容

本次 L3 不覆盖：逐点有限但无一致上界的全部博弈、仅终止博弈、任意或非终止 LIA 博弈、misère、有偏博弈、带平局理论、Grundy 值或函数符号、传递闭包、策略综合、一般承诺识别和任何未列入 S8 的高阶语言。

它也不表示 Grundy's game、Domineering、Cram 或其他具体公开问题获解，不授予 L4，不表示 B1 整支或组合对策论整体达到 L3。

### 10. 学术增量、路线收束与后续闸门

#### 10.1 数学正确性与论文价值分开

F1 的引理 6 已经给出相近的逐层胜负刻画。本方向第 3 节是在加强后的合法迁移与 (NF) 规格下写出的完整累积版本，但不能把这部分包装成显著独立的新定理。相对明确的接口增量是：

1. 用可判定的全局覆盖句识别一个足以定义全部胜负状态的有限层；
2. 把该层公式代入任意对象一阶句，而不只回答单个状态或验证候选公式；
3. 区分已知上界与未知上界存在承诺，并证明未知上界枚举在承诺类上停机。

这些步骤与经典 Presburger 归约的组合较为直接。本轮因此只确认**项目内局部 L3 闭合**，不确认独立论文原创性、三区以上可发表性或查新完成。若目标是高水平论文，需要另行寻找更强的新数学内容，而不是夸大本次闭合。

#### 10.2 路线裁决

预定停止规则是“第二轮仍不能形成完整证明候选或发现明确障碍则停止”。本轮已经完成 P0—P8，未出现不可修复障碍，所以不触发失败停止；相反，本路线的既定数学目标已经闭合：

\[
\boxed{\texttt{R2\_COMPLETE\_PROOF\_PASS},\qquad
\texttt{UBD\_SCOPED\_L3\_PASS}.}
\]

无需为了增加轮数而继续制造证明变体。任何后续实现、外部独立审稿、查新或论文评估都应作为新的明确任务，不是本次局部 L3 的隐含前提，也不自动获得开工授权。

#### 10.3 历史工件保护

第一轮的《文献与形式化审计》《形式规格与候选定理》保留其写作时的候选状态，不回改历史正文。本文件以第二轮日期和证明出处完成状态升级。既有固定有限减法集方向及其十轮材料同样不作修改。

# English Version

## 0. Status, Object, and Summary of the Verdict

- **Project and direction**: follow-up research in B1, *Combinatorial Game Theory*, within the Elementary Mathematics Completion Project; the full first-order win/loss theory of LIA-definable impartial games with uniformly bounded depth.
- **Round and verification date**: Round 2 of the new direction, 5 December 2026.
- **Objects proved**: the frozen specifications UBD-S1—S10, cumulative formulas \(W_i,L_i\), coverage sentences \(\operatorname{Cov}_i\), and translation \(\mathcal R_i\) in the companion *Formal Specification and Candidate Theorems*.
- **Delivered in this round**: general proofs of P0—P8 and item-by-item adversarial review. No program experiment, complexity claim, or solution to an open problem is delivered.
- **Mathematical status**: `UBD_L1_PROVED`, `UBD_T1_PROVED`, and `R2_COMPLETE_PROOF_PASS`.
- **Review status**: `R2_ADVERSARIAL_REVIEW_PASS`; A0—A8 are all resolved, and A9 is added to examine unbounded successor depths.
- **Rating status**: `UBD_SCOPED_L3_PASS`, restricted verbatim to the object, language, and promise class in Section 9.
- **Paper status**: `PAPER_ORIGINALITY_NOT_ESTABLISHED`. Mathematical correctness is not equated with a sufficient research increment or with standalone publishability at CAS Q3 or above.

The Round 2 conclusion is that the candidate layer lemma and main theorem hold on the frozen promise class. The specified full first-order theories are decidable, so a **scoped L3** verdict is warranted. This does not extend to L3-A as a whole, B1, combinatorial game theory, or any named open problem.

## 1. Proof Conventions and Semantic Hygiene

### 1.1 Fixed Notation

Fix a game \(\Pi\) satisfying UBD-S1—S5. Write

\[
[C]=\{\bar x\in\mathbb Z^r:C(\bar x)\text{ is true}\},
\qquad
\sigma(\bar x)=\{\bar y\in\mathbb Z^r:M(\bar x,\bar y)\}.
\]

The legal-move relation \(M\) already requires both endpoints to be legal. Normal form (NF) gives, for \(\bar x\in[C]\),

\[
E(\bar x)\quad\Longleftrightarrow\quad \sigma(\bar x)=\varnothing.
\]

Every play follows \(M\), and termination means that no infinite play starts at a legal state. The proofs use only finite formula construction, mathematical induction on the natural-number layer \(i\), and well-founded induction supplied by the absence of infinite plays. Neither finiteness of the state set nor finite branching is ever assumed.

### 1.2 Unambiguous Reading of the Partial Depth Function

The expression \(d_\Pi(\bar x)\le i\) itself asserts that \(d_\Pi(\bar x)\) is defined. To make the layer lemma unambiguous even on terminating inputs outside the promise class, we use the following partial-function reading:

1. a terminal has depth \(0\);
2. at a winning state \(\bar x\), collect all **defined** depths of losing successors. If this set of natural numbers is nonempty, take its minimum and add \(1\); otherwise depth is undefined;
3. at a nonterminal losing state \(\bar x\), require every successor depth to be defined and the maximum of those depths to exist, then add \(1\); otherwise depth is undefined.

Every nonempty set of natural numbers has a least element, whereas an infinite set of natural numbers need not have a greatest element. This reading only clarifies partiality outside the promise class. Within \(\mathfrak U\), every depth is defined, so it agrees exactly with the recursion in the frozen specification. The main theorem relies on no guess about undefined depths.

### 1.3 Evidential Boundary

Sections 2—6 are local general derivations. A0—A9 are analytic counterexamples and boundary cases; they carry no universal proof. Presburger decidability is used as an established external decision theorem. No finite enumeration, solver output, or backend `unknown` is treated as mathematical evidence in this round.

## 2. P0: Well-Founded Outcomes, Exhaustiveness, and Disjointness

### 2.1 Lemma: Legal States Have a Unique Win/Loss Partition

**Lemma UBD-P0.** If \(\Pi\) satisfies (NF) and terminates, every legal state belongs uniquely to \(\mathcal W_\Pi\) or \(\mathcal L_\Pi\), and

\[
\mathcal W_\Pi\cup\mathcal L_\Pi=[C],
\qquad
\mathcal W_\Pi\cap\mathcal L_\Pi=\varnothing.
\]

**Proof.** On legal states, define \(\bar x\succ\bar y\) iff \(M(\bar x,\bar y)\). If well-founded induction were unavailable for this relation, an infinite legal play would result, contrary to termination. We therefore perform well-founded induction along successors on legal states.

If \(\bar x\) is terminal, normal play makes it losing. If it is nonterminal, (NF) makes \(\sigma(\bar x)\) nonempty, and the induction hypothesis uniquely classifies every successor as winning or losing. If some successor is losing, \(\bar x\) is winning; otherwise every successor is winning, so \(\bar x\) is losing. This proves exhaustiveness.

Disjointness follows in the same induction. A terminal has no losing successor and cannot also be winning. A nonterminal winning because of a losing successor cannot simultaneously satisfy the condition that all successors are winning. Thus no draw state remains and no state receives both classifications. The proof assumes neither finitely many states nor finitely many successors. ∎

The normal-play semantics from Round 1 is therefore fixed as a unique outcome partition, and P0 is closed.

## 3. P1—P3: The Cumulative Layer Lemma UBD-L1

### 3.1 Statement

**Theorem UBD-L1.** For every \(\Pi\) satisfying S1—S5, every \(i\in\mathbb N\), and every integer state \(\bar x\),

\[
\boxed{\bar x\models W_i
\quad\Longleftrightarrow\quad
\bar x\in\mathcal W_\Pi\text{ and }d_\Pi(\bar x)\le i,}
\]

\[
\boxed{\bar x\models L_i
\quad\Longleftrightarrow\quad
\bar x\in\mathcal L_\Pi\text{ and }d_\Pi(\bar x)\le i.}
\]

The proof is by mathematical induction on \(i\), with both directions proved at each layer.

### 3.2 P1: The Depth-Zero Base Case

By definition, \(W_0=\bot\). A winning state has a losing successor, so its depth is one plus a minimum and cannot be \(0\). Thus the equivalence for \(W_0\) holds.

Meanwhile, \(L_0=C\land E\) selects exactly the legal terminals. Under normal play, a terminal is losing and has depth \(0\). Conversely, a nonterminal losing state has depth one plus the maximum of its successor depths, hence depth at least \(1\). Therefore the losing states of depth at most \(0\) are exactly the legal terminals, proving the equivalence for \(L_0\). P1 is closed.

### 3.3 P2: Both Directions for the Winning Formulas

Let \(i\ge1\), and assume the theorem for \(W_{i-1},L_{i-1}\). It suffices to handle the new disjunct

\[
A_i(\bar x)=C(\bar x)\land
\exists\bar y\,(M(\bar x,\bar y)\land L_{i-1}(\bar y)).
\]

**From formula to semantics.** If \(\bar x\models A_i\), there is a legal successor \(\bar y\) satisfying \(L_{i-1}\). By the induction hypothesis, \(\bar y\) is losing and \(d_\Pi(\bar y)\le i-1\). Thus \(\bar x\) has a losing successor and is winning. The set of defined depths of losing successors is nonempty, and its minimum is at most \(d_\Pi(\bar y)\). Consequently,

\[
d_\Pi(\bar x)
=1+\min\{d_\Pi(\bar z):\bar z\in\mathcal L_\Pi\cap\sigma(\bar x)\}
\le i.
\]

If \(\bar x\models W_{i-1}\), the induction hypothesis applies directly. Hence every member of \(W_i=W_{i-1}\lor A_i\) is winning of depth at most \(i\).

**From semantics to formula.** Suppose \(\bar x\) is winning and \(d_\Pi(\bar x)\le i\). If \(d_\Pi(\bar x)\le i-1\), the induction hypothesis already gives \(\bar x\models W_{i-1}\). Otherwise \(d_\Pi(\bar x)=i\). The minimum in the winning-depth recursion is attained by some losing successor \(\bar y\), and

\[
d_\Pi(\bar y)=i-1.
\]

The induction hypothesis gives \(\bar y\models L_{i-1}\), and \(M(\bar x,\bar y)\) holds. Hence \(\bar x\models A_i\). In either case, \(\bar x\models W_i\). This proves more than the existence of a losing successor: it controls exactly the minimum losing-successor depth. P2 is closed.

### 3.4 P3: Both Directions for the Losing Formulas

Again let \(i\ge1\) and assume the induction hypothesis. The new losing candidate is

\[
B_i(\bar x)=C(\bar x)\land\neg E(\bar x)\land
\forall\bar y\,(M(\bar x,\bar y)\to W_{i-1}(\bar y)).
\]

**From formula to semantics.** If \(\bar x\models B_i\), it is legal and nonterminal, and (NF) makes \(\sigma(\bar x)\) nonempty. For every \(\bar y\in\sigma(\bar x)\), the formula \(W_{i-1}\) and the induction hypothesis show that \(\bar y\) is winning and

\[
d_\Pi(\bar y)\in\{0,\ldots,i-1\}.
\]

Thus all successors are winning, so \(\bar x\) is losing. Although the successor set may be infinite, the **set of depth values** is a nonempty subset of the finite set \(\{0,\ldots,i-1\}\). Its maximum therefore exists and is at most \(i-1\). Hence

\[
d_\Pi(\bar x)
=1+\max\{d_\Pi(\bar y):\bar y\in\sigma(\bar x)\}
\le i.
\]

If \(\bar x\models L_{i-1}\), the induction hypothesis applies directly. Therefore every member of \(L_i=L_{i-1}\lor B_i\) is losing of depth at most \(i\).

**From semantics to formula.** Suppose \(\bar x\) is losing and \(d_\Pi(\bar x)\le i\). If it is terminal, then \(\bar x\models L_0\), and hence \(\bar x\models L_i\). If it is nonterminal, all its successors are winning. Since \(d_\Pi(\bar x)\) is obtained by adding one to their maximum depth, every successor \(\bar y\) satisfies

\[
d_\Pi(\bar y)\le i-1.
\]

By the induction hypothesis, every successor satisfies \(W_{i-1}\). Thus \(\bar x\models B_i\), and hence \(\bar x\models L_i\). Nonterminality and nonemptiness of the successor set are fixed by (NF); no maximum is taken over an empty set. P3 is closed.

Both equivalences of UBD-L1 therefore hold for every \(i\).

### 3.5 Immediate Consequences: Legality, Monotonicity, and Disjointness

The layer equivalences make \(W_i,L_i\) subsets of \([C]\), disjoint by P0. The cumulative syntax also immediately gives

\[
W_i\to W_{i+1},
\qquad
L_i\to L_{i+1}.
\]

Thus \(\operatorname{Disj}_i\) is true for every \(i\). This is a consequence of the theorem, not a finite-test substitute for it.

## 4. P4—P5: Exact Coverage Semantics and Global Outcome Formulas

### 4.1 The Coverage Theorem

**Theorem UBD-Cov.** For \(\Pi\) satisfying S1—S5, the following are equivalent:

1. \(\operatorname{Cov}_i\) is true;
2. for every \(\bar x\in[C]\), \(d_\Pi(\bar x)\) is defined and at most \(i\).

**Proof.** Assume Condition 2. P0 classifies every legal state as winning or losing, and UBD-L1 places it in \(W_i\) or \(L_i\), respectively. Hence \(\operatorname{Cov}_i\) holds.

Conversely, assume \(\operatorname{Cov}_i\) and take a legal state \(\bar x\). If it is winning, coverage gives \(W_i\lor L_i\). Membership in \(L_i\) would also make it losing, contrary to P0 disjointness, so \(W_i\) must hold. UBD-L1 then gives \(d_\Pi(\bar x)\le i\). The losing case is analogous. Thus Condition 2 holds. ∎

By monotonicity, if \(\operatorname{Cov}_i\) holds and \(j\ge i\), then \(\operatorname{Cov}_j\) holds as well. The theorem strictly separates coverage of all states from pointwise finiteness: coverage requires one common \(i\).

### 4.2 P5 and UBD-T1(a)

**Theorem UBD-T1(a).** If \(\Pi\in\mathfrak U_K\), then \(\operatorname{Cov}_K\) is true, and over all integer states

\[
\boxed{\mathcal W_\Pi=\{\bar x:\bar x\models W_K\},}
\qquad
\boxed{\mathcal L_\Pi=\{\bar x:\bar x\models L_K\}.}
\]

**Proof.** The uniform-bound assumption gives Condition 2 of UBD-Cov, so \(\operatorname{Cov}_K\) holds. UBD-L1 characterizes \(W_K\) as exactly the winning states of depth at most \(K\). Under \(\Pi\in\mathfrak U_K\), every winning state satisfies that depth condition; the reverse inclusion is also part of UBD-L1. The losing relation is identical in argument. Both formulas contain a legality constraint and are false outside the legal states; on legal states they are complementary by P0. ∎

Thus P4, P5, and the candidate definability conclusion are closed. Coverage is not a membership hit for one state, but a single synthesis of the outcome relations on all legal states.

## 5. P6: Capture-Avoiding Translation of Arbitrary Object Formulas

### 5.1 Complete Recursive Definition of the Translation

Let \(\mathfrak Z\) denote the pure Presburger structure without outcome predicates. For an object formula \(\Phi\), the translation \(\mathcal R_i\) recurses over its syntax tree by

\[
\mathcal R_i(\mathsf{Win}_\Pi(\bar t))=W_i(\bar t),
\qquad
\mathcal R_i(\mathsf{Lose}_\Pi(\bar t))=L_i(\bar t).
\]

Pure LIA atoms remain unchanged, and the translation is homomorphic for \(\bot,\top,\neg,\land,\lor,\to,\leftrightarrow,\exists,\forall\). For the definitional expansion, set

\[
\mathcal R_i(C(\bar t))=C(\bar t),\quad
\mathcal R_i(E(\bar t))=E(\bar t),\quad
\mathcal R_i(M(\bar t,\bar u))=M(\bar t,\bar u),
\]

where the right-hand sides denote capture-avoiding substitution of the given terms into the corresponding defining formulas. Before each substitution, free variables of the inserted terms are checked against bound variables of the formula, and conflicting bound variables are renamed to fresh ones. The translation preserves the set of free variables and does not rely on accidental differences between variable names.

### 5.2 Translation Correctness with Assignments

**Lemma UBD-R.** Let \(\Pi\in\mathfrak U_i\). For every object formula \(\Phi\), including formulas with free variables, and every integer assignment \(\alpha\),

\[
\boxed{
\mathfrak A_\Pi,\alpha\models\Phi
\quad\Longleftrightarrow\quad
\mathfrak Z,\alpha\models\mathcal R_i(\Phi).}
\]

Here \(\mathfrak A_\Pi\) may be either the core structure or its definitional expansion.

**Proof.** Proceed by induction on the syntax of \(\Phi\).

*Pure arithmetic atoms.* Both sides have the same integer domain, term evaluation, and arithmetic relations, so the claim is immediate.

*Outcome atoms.* Let \(\bar a\) be the integer tuple obtained by evaluating \(\bar t\) under \(\alpha\). By UBD-T1(a) at layer \(i\),

\[
\mathfrak A_\Pi,\alpha\models\mathsf{Win}_\Pi(\bar t)
\iff \bar a\in\mathcal W_\Pi
\iff \bar a\models W_i.
\]

The standard substitution lemma gives

\[
\bar a\models W_i
\iff \mathfrak Z,\alpha\models W_i(\bar t),
\]

precisely because substitution is capture-avoiding. The losing atom is analogous. Atoms \(C,E,M\) in the definitional expansion are handled by the same definitional unfolding and substitution lemma.

*Boolean connectives.* Apply the same truth rule on both sides of the induction hypothesis.

*Quantifiers.* For the existential case,

\[
\begin{aligned}
\mathfrak A_\Pi,\alpha\models\exists z\,\Psi
&\iff \text{there is }n\in\mathbb Z\text{ such that }
  \mathfrak A_\Pi,\alpha[z\mapsto n]\models\Psi\\
&\iff \text{there is }n\in\mathbb Z\text{ such that }
  \mathfrak Z,\alpha[z\mapsto n]\models\mathcal R_i(\Psi)\\
&\iff \mathfrak Z,\alpha\models\exists z\,\mathcal R_i(\Psi).
\end{aligned}
\]

The middle step is the induction hypothesis, and both quantifiers range over \(\mathbb Z\). The universal case is analogous. Arbitrary quantifier alternation is therefore covered. ∎

### 5.3 P6 and UBD-T1(b)

For a sentence \(\Phi\), no assignment is needed, and UBD-R immediately yields

\[
\boxed{
\mathfrak A_\Pi\models\Phi
\quad\Longleftrightarrow\quad
\mathfrak Z\models\mathcal R_i(\Phi).}
\]

The right-hand side is a pure Presburger sentence, decidable by Presburger's (1929) result and later quantifier-elimination procedures. Therefore:

**Theorem UBD-T1(b).** For every fixed \(\Pi\in\mathfrak U\),

\[
\operatorname{Th}(\mathfrak A_\Pi^{\mathrm{WL}})
\]

is a decidable complete first-order theory. The complete theory of the definitional expansion \(\mathfrak A_\Pi^{\mathrm{game}}\) is decidable as well. If a fixed \(\Pi\) belongs to \(\mathfrak U\), some \(K\in\mathbb N\) supports the reduction above, so a decision algorithm exists even when \(K\) is not supplied as an input to the fixed theory.

P6 is closed. The conclusion covers arbitrarily many outcome atoms, arbitrary term substitution, and arbitrary quantifier alternation, but only within the first-order language fixed by S8. It does not cover quantification over games, strategies, formulas, depths, or transitive closure.

## 6. P7: The Two Uniform Meta-Algorithms and Their Output Rules

### 6.1 Known-Bound Mode

The input is \((\Pi,K,\Phi)\), with the promise \(\Pi\in\mathfrak U_K\). The algorithm is:

1. check the finite syntactic encoding and the arities in the object sentence; reject malformed syntax without assigning a truth value;
2. decide the pure LIA sentence (NF), rejecting the game description if it fails;
3. construct \(W_K,L_K\) by finite recursion and decide \(\operatorname{Cov}_K\);
4. if coverage fails, return `INVALID_BOUND`;
5. if coverage succeeds, compute \(\mathcal R_K(\Phi)\), decide it by Presburger's procedure, and return `TRUE` or `FALSE`, respectively.

**Correctness and halting.** Every syntactic construction is finite, while (NF), coverage, and the final translated sentence are handled by decidable Presburger arithmetic. Every stage therefore finishes in finite time. On promised inputs, UBD-T1(a) makes \(\operatorname{Cov}_K\) true, and UBD-R then makes the final Boolean answer agree with the object sentence. If coverage fails, this shows only that the supplied bound is incompatible with the input assumption; it assigns no truth value to \(\Phi\).

The mathematical semantics of the procedure depends on the promise. Even if coverage accidentally succeeds on an input outside the promise, that run must not be advertised as verification of termination or membership in the promise class.

### 6.2 Unknown-Bound Mode with an Existence Promise

The input is \((\Pi,\Phi)\), with the promise \(\Pi\in\mathfrak U\). After the syntax and (NF) checks, construct and decide \(\operatorname{Cov}_i\) successively for

\[
i=0,1,2,\ldots.
\]

At the first successful layer \(i\), translate and decide \(\mathcal R_i(\Phi)\), returning `TRUE` or `FALSE`.

**Correctness and halting.** Since \(\Pi\in\mathfrak U\), there is some \(K\) such that every legal state has depth at most \(K\). UBD-Cov makes \(\operatorname{Cov}_K\) succeed, so enumeration stops no later than that layer. The first successful layer also satisfies the exact coverage semantics, and UBD-R therefore guarantees a correct answer. Each coverage check is finite, so the algorithm always halts on the promise class.

No halting is promised outside the class. Accidental halting outside the class is not a certificate deciding \(\Pi\in\mathfrak U\). Infinite enumeration, timeout, backend `unknown`, and exceptions must never be rewritten as Boolean answers to the object sentence. The mathematical algorithm uses a total Presburger decision procedure; if concrete software cannot return a definite result, it can report only an implementation-level undetermined state or error.

### 6.3 No Complexity Overreach

The procedures establish decidability only. No asymptotic bound is supplied for construction through layer \(K\), formula growth, quantifier elimination, or the search time in unknown-bound mode. A binary encoding of \(K\) is not silently treated as unary input length. P7 is closed.

## 7. P8: Item-by-Item Adversarial Review of A0—A8

### 7.1 A0: Empty Legal-State Set

Take \(C=E=M=\bot\). The antecedent of (NF) is always false, and termination holds vacuously; the integer domain remains the nonempty set \(\mathbb Z\). By definition,

\[
W_0=L_0=\bot,
\qquad
\operatorname{Cov}_0=\top.
\]

Both outcome relations are empty, and translation replaces outcome atoms by falsehood. This case passes without inventing a terminal state.

### 7.2 A1: All-Terminal Game

Take \(C(x)=x\ge0\), \(E(x)=\top\), and \(M=\bot\). Every legal state is successor-free and terminal, so (NF) and termination hold. Under normal play,

\[
W_0=\bot,
\qquad L_0=C,
\qquad \operatorname{Cov}_0=\top.
\]

Every legal state is losing of depth \(0\). Halting at layer zero is correct.

### 7.3 A2: The Shortcut Chain

On \(n\ge0\), \(0\) is the only terminal, and every \(n>0\) may move to \(0\) or \(n-1\). Every move strictly decreases \(n\), so the game terminates and satisfies (NF). Since \(0\models L_0\), every \(n>0\) satisfies \(A_1\). Hence

\[
L_1(n)\iff n=0,
\qquad
W_1(n)\iff n\ge1,
\qquad
\operatorname{Cov}_1=\top.
\]

Nevertheless, decrement-by-one edges yield a play of length \(n\) from \(n\). The conclusion is therefore not “every play has at most one move.” This case passes and confirms that the theorem uses outcome depth rather than longest-play rank.

### 7.4 A3: The Unit Chain

On \(n\ge0\), the only nonterminal move is \(n\to n-1\). Direct induction gives

\[
L_i(n)\iff 0\le n\le i\text{ and }n\text{ is even},
\]

\[
W_i(n)\iff 0\le n\le i\text{ and }n\text{ is odd}.
\]

Thus \(d(n)=n\). Every state eventually appears at some layer, but for every fixed \(i\), state \(i+1\) is not covered by \(W_i\lor L_i\). Every \(\operatorname{Cov}_i\) is therefore false, and unknown-bound enumeration does not successfully halt on this example. The difficult case is retained: it has pointwise finite depth but does not belong to \(\mathfrak U\).

### 7.5 A4: Infinitely Branching Losing Root

The successors of the root \((0,0)\) are all \((1,n)\) with \(n\ge0\); every \((1,n)\) moves only to the terminal \((2,0)\). The terminal belongs to \(L_0\), so every \((1,n)\) belongs to \(W_1\). The root is nonterminal and all its successors belong to \(W_1\), so the root belongs to \(L_2\).

The root has infinitely many successors, but their set of depth values is the singleton \(\{1\}\), whose maximum is \(1\); the root has depth \(2\). All remaining states are covered at layer \(0\) or \(1\). Hence

\[
\operatorname{Cov}_1=\bot,
\qquad
\operatorname{Cov}_2=\top.
\]

This case passes, and the proof of P3 uses no finite-branching assumption.

### 7.6 A5: Nonterminal Dead State

On \(0\le x\le1\), let \(E(x)=(x=0)\) and \(M=\bot\). State \(1\) is legal, nonterminal, and successor-free. Therefore

\[
E(1)\leftrightarrow\neg\exists x'\,M(1,x')
\]

becomes “false if and only if true,” so (NF) fails. The algorithm rejects the description at the normal-form stage, enters no coverage enumeration, and assigns no arbitrary outcome depth to an empty successor set.

### 7.7 A6: Nonterminating Self-Loop

The only legal state \(0\) has successor \(0\), so (NF) holds; the infinite self-loop violates the termination promise. By induction,

\[
W_i(0)=L_i(0)=\bot
\quad\text{for every }i.
\]

Indeed, \(A_i\) always requires the perpetually false \(L_{i-1}\), while the universal formula in \(B_i\) must send the actual self-loop successor into the perpetually false \(W_{i-1}\). Thus every \(\operatorname{Cov}_i\) fails. This example neither enters the promise class nor supports a claim of general termination decision.

### 7.8 A7: Variable-Capture Probe

Suppose \(W_K(x)\) contains bound variable \(y\), while the object atom is \(\mathsf{Win}(y)\) inside an outer \(\exists y\) or \(\forall y\). Naive string substitution of \(y\) for \(x\) in \(W_K(x)\) could capture the free \(y\) in the inserted term by an internal \(\exists y\) or \(\forall y\) of \(W_K\).

The correct procedure first renames the internal bound variable to a fresh \(z\), and only then substitutes:

\[
W_K(x)\ \leadsto\ W_K^{[y\mapsto z]}(x),
\qquad
\mathcal R_K(\mathsf{Win}(y))=W_K^{[y\mapsto z]}(y).
\]

The assignment induction in UBD-R and the standard substitution lemma cover this case; the proof does not assume that source variable names happen to differ. The probe passes.

### 7.9 A8: Isolation of Normal Play

A0—A4 use \(L_0=C\land E\), making terminals losing. Under misère play, terminals are winning, so the base cases must be exchanged and the layer semantics proved afresh. Every theorem in this round is registered only for normal play and is not automatically extended to misère.

### 7.10 Additional A9: A Terminating Losing Root with Undefined Depth

Consider variables \((u,v)\). The legal states are the root \((1,0)\) and all \((0,n)\) with \(n\ge0\); the only terminal is \((0,0)\). Moves along each chain are

\[
(0,n)\to(0,n-1)\qquad(n>0),
\]

and root moves are

\[
(1,0)\to(0,n)\qquad n\text{ a positive odd integer}.
\]

These conditions are expressible in LIA using equalities, inequalities, and congruence modulo \(2\); both endpoints of every move are legal. Every chain move strictly decreases \(n\), and after leaving the root only a finite chain remains. Thus the game terminates and satisfies (NF).

The starting state of every chain of positive odd length \(n=2k+1\) has depth \(2k+1\) and is therefore winning. All successors of the root are winning, so the root is losing. However, its set of successor depths is

\[
\{1,3,5,\ldots\},
\]

which has no greatest element, so the root's depth is undefined. By UBD-Cov, no \(\operatorname{Cov}_i\) can hold. The structure agrees with Example 1 of F1 and specifically confirms that **termination implies neither pointwise defined depth nor uniformly bounded depth.** It is not a new theorem and not a counterexample to this direction's main theorem, because the game lies outside the promise class \(\mathfrak U\).

All of A0—A8 have now been resolved, and additional A9 exposes no gap in the proof. P8 is closed.

## 8. P0—P8 Closure Matrix and Reverse Stress Checks

| Obligation | Closure location | Status | Decisive reason |
|---|---|---|---|
| P0 | Section 2 | Closed | Termination supports well-founded induction; (NF) gives nonterminal states nonempty successor sets |
| P1 | Section 3.2 | Closed | Normal-play terminals are losing of depth zero |
| P2 | Section 3.3 | Closed | Both directions control the minimum losing-successor depth |
| P3 | Section 3.4 | Closed | Nonempty successor depths lie in a finite value set, so a maximum exists |
| P4 | Sections 3.5 and 4.1 | Closed | Monotonicity, disjointness, and the coverage biconditional are proved |
| P5 | Section 4.2 | Closed | Coverage synthesizes global outcome formulas on all integer states |
| P6 | Section 5 | Closed | Structural induction with assignments, substitution, and identical quantifier domains |
| P7 | Section 6 | Closed | Halting, outputs, and off-promise behavior are separated for both modes |
| P8 | Section 7 | Closed | A0—A8 are retained and resolved, with A9 added |

The reverse stress checks are:

1. **Remove the uniform bound and retain only pointwise finiteness**: A3 defeats coverage at every fixed layer, so the route cannot proceed to global formulas;
2. **Remove termination**: A6 shows that (NF) alone is insufficient, and neither the outcome partition nor the coverage argument may be used unconditionally;
3. **Remove (NF)**: A5 makes empty successors conflict with a nonterminal declaration, destroying the stated maximum-depth semantics;
4. **Add finite branching secretly**: A4 and A9 permit infinite branching, while the present proof uses only finiteness or nonemptiness of sets of depth values;
5. **Replace outcome depth by longest-play rank**: A2 directly refutes this substitution, and no such replacement occurs;
6. **Treat coverage search as promise recognition**: A3, A6, and A9 show that search can continue to fail outside the class, and the algorithm emits no spurious classification;
7. **Enlarge the object language**: transitive closure, Grundy functions, strategy quantification, and similar constructions lie outside the syntax covered by the translation induction and cannot inherit this decision theorem.

No difficult example was deleted, no universal quantifier scope was weakened, and no backend undetermined result was converted into a Boolean answer.

## 9. Formal Main Theorem and Scoped L3 Verdict

### 9.1 Main Theorem UBD-T1

Combining Sections 2—6, the formerly candidate main theorem is now registered as follows:

- **UBD-T1(a), definability**: if \(\Pi\in\mathfrak U_K\), then \(W_K,L_K\) define \(\mathcal W_\Pi,\mathcal L_\Pi\), respectively, on all integer states;
- **UBD-T1(b), full theory**: for every fixed \(\Pi\in\mathfrak U\), \(\operatorname{Th}(\mathfrak A_\Pi^{\mathrm{WL}})\) is decidable, as is the full theory of the specified definitional expansion;
- **UBD-T1(c), uniform meta-algorithms**: known-bound mode and unknown-bound existence-promise mode give effective decision procedures as in Section 6, and the latter is guaranteed to halt on the promise class.

The proof uses only the general inductions in this direction, classical Presburger decidability, and the standard substitution lemma. Its registration does not depend on finite program experiments.

### 9.2 Five Bindings of the L3 Verdict

Under the definition of L3 in Charter v0.3, this rating is bound as follows:

| Item | Present verdict |
|---|---|
| Object | The full first-order win/loss theory of each fixed \(\Pi\in\mathfrak U\), together with its specified definitional expansion |
| Scope | Normal-play LIA-definable impartial games satisfying S1—S5 and (NF), terminating and having one common finite bound on the outcome depth of every legal state |
| Level | L3 logical closure through decidability, not L4 |
| Adjudication evidence | UBD-P0, UBD-L1, UBD-Cov, UBD-R, and UBD-T1(a)—(c) in this document; the decision background of Presburger (1929) and Cooper (1972) |
| Verification date | 5 December 2026 |

Accordingly, we register

\[
\boxed{\texttt{UBD\_SCOPED\_L3\_PASS}.}
\]

This is a **scoped closure at the same level as, but with a different object from, the fixed finite subtraction-game direction**. Neither direction is claimed to contain the other, and no unproved premise from the earlier direction is used here.

### 9.3 What Is Expressly Not Awarded

This L3 verdict does not cover all pointwise finite-depth games without a uniform bound, merely terminating games, arbitrary or nonterminating LIA games, misère play, partizan games, theories with draws, Grundy values or function symbols, transitive closure, strategy synthesis, general promise recognition, or any higher-order language omitted from S8.

Nor does it solve Grundy's game, Domineering, Cram, or any other named open problem. It awards no L4 and does not place all of B1 or combinatorial game theory at L3.

## 10. Research Increment, Route Closure, and Later Gates

### 10.1 Separate Mathematical Correctness from Paper Value

Lemma 6 of F1 already presents a closely related layer characterization of winning and losing states. Section 3 here writes a complete cumulative version under the strengthened legal-move and (NF) specifications, but this part must not be packaged as a substantially independent new theorem. The comparatively explicit interface increment is:

1. a decidable global coverage sentence identifying a finite layer sufficient to define all winning and losing states;
2. substitution of those layer formulas into arbitrary object first-order sentences, rather than only answering a single-state query or verifying a proposed formula; and
3. separation of a known bound from an unknown bound with an existence promise, including a proof that enumeration halts on the promise class.

These steps combine rather directly with the classical Presburger reduction. Accordingly, this round establishes only **scoped L3 closure within the project**. It establishes neither standalone paper originality, publishability at CAS Q3 or above, nor completion of a novelty search. If the goal is a high-level paper, stronger new mathematics must be sought separately rather than exaggerating this closure.

### 10.2 Route Verdict

The predetermined stopping rule was to stop if Round 2 failed to produce a complete proof candidate or revealed a definite obstruction. Round 2 has completed P0—P8 and found no irreparable obstruction, so failure-based stopping is not triggered. Instead, the route's stated mathematical objective is now closed:

\[
\boxed{\texttt{R2\_COMPLETE\_PROOF\_PASS},\qquad
\texttt{UBD\_SCOPED\_L3\_PASS}.}
\]

There is no need to manufacture further proof variants merely to increase the round count. Any later implementation, external independent review, novelty search, or publication assessment is a new explicit task, neither an implicit prerequisite of this scoped L3 verdict nor automatically authorized by it.

### 10.3 Protection of Historical Artifacts

Round 1's *Literature and Formalization Audit* and *Formal Specification and Candidate Theorems* retain the candidate status they had when written; their historical text is not retroactively revised. This document supplies the dated Round 2 proofs and status upgrade. The completed fixed finite subtraction-game direction and all ten rounds of its materials likewise remain unchanged.
