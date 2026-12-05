# 第四轮深度关系扩张、完整证明与可复现验证·Round 4 Depth-Relation Extension, Complete Proofs, and Reproducible Verification

## 中文版

### 0. 状态、目标与裁决摘要

- **方向**：一致有界深度的 LIA 可定义无偏博弈之完整胜负一阶理论。
- **轮次与核查日**：新方向第 4 轮，2026-12-05。
- **新数学目标**：把第二轮的胜负语言扩张为带完整深度值关系 \(\mathsf{Depth}(\bar x,d)\) 的一阶语言。
- **证明状态**：`UBD_D1_PROVED`、`UBD_D2_PROVED`、`UBD_T2_PROVED`。
- **实现状态**：`R4_DEPTH_IMPLEMENTATION_PASS`。
- **回归状态**：`R4_REGRESSION_116_OF_116_PASS`。
- **复现状态**：`R4_STANDALONE_REPRODUCTION_PASS`。
- **新增评级**：`UBD_DEPTH_SCOPED_L3_PASS`，仅适用于同一承诺类上的深度关系语言扩张。
- **既有评级**：`UBD_SCOPED_L3_PASS` 保持不变。
- **论文状态**：`PAPER_ORIGINALITY_NOT_ESTABLISHED` 保持不变。

第三轮只增强既有胜负定理的可复现证据；第四轮则有明确的新数学内容：精确深度层、深度奇偶与胜负的等价、深度关系的有限层定义，以及含深度原子任意一阶句的翻译正确性和可判定性。有限测试仍不承担一般证明。

### 1. 扩张对象与深度语义

#### 1.1 深度关系不是最长对局秩

固定满足第二轮 S1—S5 的博弈 \(\Pi\)，沿用部分胜负深度函数 \(d_\Pi\)。定义语义关系

\[
\mathcal D_\Pi:=
\{(\bar x,n)\in\mathbb Z^{r+1}:
\bar x\in[C],\ d_\Pi(\bar x)=n\}.
\]

这里 \(d_\Pi(\bar x)=n\) 包含“深度有定义”。因此，非法状态、非终止状态以及 A9 中深度无定义的失败根都不属于该关系。对象原子

\[
\mathsf{Depth}_\Pi(\bar t,u)
\]

在赋值 \(\alpha\) 下为真，当且仅当

\[
([\![\bar t]\!]_\alpha,[\![u]\!]_\alpha)\in\mathcal D_\Pi.
\]

状态项 \(\bar t\) 和深度值项 \(u\) 都可以是任意合法 LIA 项，不要求只是变量或常量。

该深度仍由最优胜负递归给出，不表示最长对局长度。A2 捷径链的每个正状态深度均为 \(1\)，尽管沿逐一减一的边可以进行任意长的对局。

#### 1.2 扩张后的结构

写纯 Presburger 部分为 \(\mathfrak Z\) 的签名，定义

\[
\mathfrak A_\Pi^{\mathrm{D}}=
(\mathbb Z,0,1,+,-,\le,(\equiv_q)_{q\ge2},\mathcal D_\Pi),
\]

以及同时含胜负和深度关系的结构

\[
\mathfrak A_\Pi^{\mathrm{WLD}}=
(\mathbb Z,0,1,+,-,\le,(\equiv_q)_{q\ge2},
\mathcal W_\Pi,\mathcal L_\Pi,\mathcal D_\Pi).
\]

第二轮的原语言没有量化深度；本轮是对该语言的显式扩张，不回写或伪装成第二轮已经覆盖的内容。

### 2. UBD-D1：精确深度层

#### 2.1 覆盖层与相邻层之差

对每个 \(i\in\mathbb N\)，定义纯 LIA 公式

\[
H_i(\bar x):=W_i(\bar x)\lor L_i(\bar x).
\]

由 UBD-P0 和 UBD-L1，对任意满足 S1—S5 的 \(\Pi\)，甚至不需要一致有界假设，就有

\[
\boxed{
\bar x\models H_i
\iff
\bar x\in[C],\ d_\Pi(\bar x)\text{ 有定义且 }d_\Pi(\bar x)\le i.}
\tag{D-H}
\]

定义精确深度公式

\[
D_0:=H_0,
\qquad
D_i:=H_i\land\neg H_{i-1}\quad(i\ge1).
\tag{D-layer}
\]

这里的 \(D_i\) 是公式，不要把它的记号与语义关系 \(\mathcal D_\Pi\) 混淆。

#### 2.2 定理与证明

**定理 UBD-D1。** 对任意满足 S1—S5 的 \(\Pi\)、任意 \(i\in\mathbb N\) 和任意整数状态 \(\bar x\)，

\[
\boxed{
\bar x\models D_i
\iff
\bar x\in[C]\text{ 且 }d_\Pi(\bar x)=i.}
\]

**证明。** 当 \(i=0\) 时，(D-H) 直接给出深度有定义且不超过 \(0\)，自然数深度故恰为 \(0\)。当 \(i\ge1\) 时，右侧合取的第一项由 (D-H) 等价于“合法、深度有定义且至多 \(i\)”，第二项等价于“并非深度至多 \(i-1\)”。两者合起来恰好是 \(d_\Pi(\bar x)=i\)。反向同样由这两个等价式得到。∎

该证明不需要 \(\operatorname{Cov}_i\) 成功。即使 A3 单步链不属于 \(\mathfrak U\)，仍有 \(D_i(n)\) 在 \(n=i\) 时成立；不能把局部精确层公式误当成全局深度关系的完整定义。

#### 2.3 直接推论

由 (D-H) 的单调性及自然数深度的唯一性：

1. 各 \(D_i\) 两两不交；
2. 每个 \(D_i\) 都蕴含 \(C\)；
3. 若 \(\Pi\in\mathfrak U_K\)，则每个合法状态恰满足一个 \(D_0,\ldots,D_K\)；
4. 若 \(j>K\)，一致上界使 \(D_j\) 在该博弈上不可满足，尽管公式本身仍可构造。

### 3. UBD-D2：深度的奇偶精确刻画胜负

#### 3.1 一般奇偶定理

**定理 UBD-D2。** 对任意满足 S1—S5 的 \(\Pi\)，只要 \(d_\Pi(\bar x)\) 有定义，就有

\[
\boxed{
\bar x\in\mathcal L_\Pi\iff d_\Pi(\bar x)\equiv0\pmod2,}
\]

\[
\boxed{
\bar x\in\mathcal W_\Pi\iff d_\Pi(\bar x)\equiv1\pmod2.}
\]

**证明。** 对深度 \(n=d_\Pi(\bar x)\) 作强归纳。

*基例 \(n=0\)。* 深度为零的状态是合法终端，正规玩法下为失败状态；不存在深度为零的获胜状态。零为偶数，故两个等价式成立。

*归纳步：获胜状态。* 设 \(\bar x\) 获胜且深度为 \(n\ge1\)。其深度由某个失败后继 \(\bar y\) 的最小深度取得：

\[
n=1+d_\Pi(\bar y).
\]

因为 \(d_\Pi(\bar y)=n-1<n\)，归纳假设说明 \(n-1\) 为偶数，所以 \(n\) 为奇数。

*归纳步：失败状态。* 设 \(\bar x\) 失败且深度为 \(n\ge1\)。它不是终端，全部后继均获胜，并有某个后继 \(\bar y\) 取得最大深度 \(n-1\)。归纳假设说明 \(n-1\) 为奇数，所以 \(n\) 为偶数。

由于每个有定义深度的状态唯一属于胜负之一，上述两个方向合起来给出两个充要条件。证明只需要各深度值严格下降，不需要有限状态、有限分支或一致上界。∎

#### 3.2 承诺类上的有限析取形式

若 \(\Pi\in\mathfrak U_K\)，UBD-D1 与 UBD-D2 合并得到

\[
\boxed{
W_K(\bar x)\iff
\bigvee_{\substack{0\le j\le K\\j\equiv1\pmod2}}D_j(\bar x),}
\tag{D-Win}
\]

\[
\boxed{
L_K(\bar x)\iff
\bigvee_{\substack{0\le j\le K\\j\equiv0\pmod2}}D_j(\bar x).}
\tag{D-Lose}
\]

右侧不含胜负语义谓词，只有精确深度公式。反之，在对象语言中可直接写

\[
\mathsf{Win}(\bar x)\leftrightarrow
\exists d\,(\mathsf{Depth}(\bar x,d)\land d\equiv_2 1),
\tag{Parity-Win}
\]

\[
\mathsf{Lose}(\bar x)\leftrightarrow
\exists d\,(\mathsf{Depth}(\bar x,d)\land d\equiv_2 0).
\tag{Parity-Lose}
\]

对非法状态或深度无定义状态，\(\mathsf{Depth}\) 的存在式为假，因此不会把 A9 的无定义失败根误判为某个偶数深度。

### 4. UBD-T2：完整深度关系的翻译与可判定性

#### 4.1 有限析取定义

设 \(\Pi\in\mathfrak U_K\)。定义

\[
\boxed{
\Delta_K(\bar x,u):=
\bigvee_{j=0}^{K}
\left(u=j\land D_j(\bar x)\right).}
\tag{Delta}
\]

**引理 UBD-Delta。** 在全部 \(\bar x\in\mathbb Z^r\) 和 \(u\in\mathbb Z\) 上，

\[
\bar x,u\models\Delta_K
\iff
(\bar x,u)\in\mathcal D_\Pi.
\]

**证明。** 若右侧成立，一致上界给出 \(0\le d_\Pi(\bar x)\le K\)。令 \(j=d_\Pi(\bar x)=u\)，UBD-D1 给出 \(D_j(\bar x)\)，故相应析取项成立。反之，若某个析取项成立，则 \(u=j\) 且 UBD-D1 给出 \(d_\Pi(\bar x)=j\)，故右侧成立。不同析取项是否同时为真并不影响这一等价关系；事实上，由精确深度的唯一性，至多一项为真。∎

#### 4.2 任意深度对象公式的翻译

把第二轮翻译 \(\mathcal R_K\) 扩张为 \(\mathcal R_K^{\mathrm D}\)：纯算术原子保持不变，胜负原子仍分别换成 \(W_K,L_K\)，连接词与量词同态递归，并新增

\[
\boxed{
\mathcal R_K^{\mathrm D}
(\mathsf{Depth}(\bar t,u))
=\Delta_K(\bar t,u).}
\tag{R-Depth}
\]

右侧表示对每个 \(j\)，把 \(D_j\) 的状态变量捕捉规避地同时代入为 \(\bar t\)，并构造 \(u=j\)。\(u\) 不必是新鲜变量；若它含任意复合项，也按该项本身处理。所有代入沿用第三轮实现的约束变量换新规则。

**引理 UBD-RD。** 若 \(\Pi\in\mathfrak U_K\)，则对扩张语言中的任意公式 \(\Phi\) 和任意整数赋值 \(\alpha\)，

\[
\boxed{
\mathfrak A_\Pi^{\mathrm{WLD}},\alpha\models\Phi
\iff
\mathfrak Z,\alpha\models\mathcal R_K^{\mathrm D}(\Phi).}
\]

**证明。** 对 \(\Phi\) 作结构归纳。新增的深度原子情形由 UBD-Delta 和标准代入引理得到：先在 \(\alpha\) 下求值 \(\bar t,u\)，再应用 \(\Delta_K\) 的全局语义。原有胜负、纯算术和定义性扩张原子由 UBD-R 处理。布尔连接词直接保持真值；量词情形使用同一整数论域上的赋值归纳假设，因此允许任意量词交错。∎

#### 4.3 主定理与两种算法

**定理 UBD-T2。** 下列结论成立：

1. **全局可定义性**：若 \(\Pi\in\mathfrak U_K\)，则 \(\Delta_K\) 在全部整数状态和整数值上定义 \(\mathcal D_\Pi\)；
2. **完整理论**：每个固定 \(\Pi\in\mathfrak U\) 的 \(\operatorname{Th}(\mathfrak A_\Pi^{\mathrm{WLD}})\) 与 \(\operatorname{Th}(\mathfrak A_\Pi^{\mathrm D})\) 都可判定；
3. **统一元算法**：已知上界和未知上界存在承诺两种模式，均可先按第二轮找到有效覆盖层，再翻译并判定任意含深度原子的对象句；后者在承诺类上保证停机；
4. **互为定义性扩张**：胜负关系可由深度关系按奇偶定义，深度关系又可由累积胜负层按 (Delta) 定义，因此 \(\mathfrak A_\Pi^{\mathrm{WLD}}\) 是二者的共同定义性扩张。

**证明。** 第 1 项即 UBD-Delta；第 2 项对 WLD 结构由 UBD-RD 和 Presburger 可判定性得到。第 3 项的覆盖与输出规则不变，只把最后的翻译换成 \(\mathcal R_K^{\mathrm D}\)。第 4 项的一半由 (Parity-Win)、(Parity-Lose) 给出，另一半由 (Delta) 给出；由此，纯深度结构的理论可先定义胜负，再使用同一归约，故也可判定。∎

#### 4.4 不停机猜测与复杂度过界

对任意输入，第四轮仍不判定终止性或 \(\Pi\in\mathfrak U\)。覆盖失败返回 `INVALID_BOUND`，测试层数耗尽返回 `SEARCH_LIMIT`，后端 `unknown` 和异常保持非布尔状态。某个具体 \(\mathsf{Depth}(\bar a,n)\) 在局部为真，也不能替代全局覆盖证书。

本轮只证明有限构造与可判定性，没有给出关于 \(K\)、公式大小或求解时间的渐近复杂度界。

### 5. 敌对复核

| 编号 | 攻击点 | 复核结论 |
|---|---|---|
| B0 | 非法状态是否被赋予深度零 | 否。每个 \(D_j\) 都经 \(H_j\) 含有合法状态约束 |
| B1 | 相邻层之差是否遗漏此前未覆盖的状态 | 否。(D-H) 对全部 S1—S5 输入成立，差集恰好是深度 \(i\) |
| B2 | 奇偶证明是否偷用一致上界 | 否。强归纳只沿严格下降的深度进行，适用于所有有定义深度 |
| B3 | 奇偶是否给 A9 的无定义失败根赋值 | 否。该根不属于 \(\mathcal D_\Pi\)，两个深度存在式均为假 |
| B4 | 是否把深度改为最长对局秩 | 否。A2 的全部正状态深度为 \(1\)，同时存在任意长对局 |
| B5 | 是否暗加有限分支 | 否。A4 的无限分支失败根仍由全部后继的有限深度值集处理 |
| B6 | 无一致上界时是否仍使用有限析取冒充全局关系 | 否。A3 的覆盖失败使完整算法拒绝给布尔答案 |
| B7 | 深度值项是否只能是变量或常量 | 否。UBD-RD 覆盖任意 LIA 项，并实际测试复合项 |
| B8 | 同名约束变量是否捕获状态项或深度值项 | 否。捕捉规避代入与后端独立绑定继续适用，并新增换名证书 |
| B9 | 后端未决是否变成深度句的真假 | 否。最终阶段的注入 `unknown` 返回 `UNKNOWN` 和空真值 |

特别保留一个容易误判的情形：A3 中 \(\mathsf{Depth}(3,3)\) 的局部数学语义为真，但输入 \(K=3\) 时 \(\operatorname{Cov}_3\) 为假。完整算法必须返回 `INVALID_BOUND`，因为本轮定理判定的是整个深度关系的一阶理论，而不是绕开承诺回答一个局部原子。

### 6. 第四轮参考实现

新程序为 `验证·Verification/一致有界深度博弈深度关系判定器·Bounded-Depth Relation Decider.txt`，版本 `R4.0`。它保留第三轮全部语法、算法和测试，并新增：

1. `Depth(terms, value)` 不可变语法节点；
2. 状态元数、深度值项类型和自由变量检查；
3. \(H_i\) 与 \(D_i\) 的缓存构造；
4. \(\Delta_K\) 的有限析取构造；
5. 任意对象语法树中的深度原子翻译；
6. 深度句子的已知／未知上界端到端判定；
7. 深度元数拒绝、局部精确层、变量捕捉和最终阶段 `unknown` 探针。

翻译后仍强制验证输出不含对象原子且自由变量集合不变。第四轮程序是第三轮实现的扩张，不冒充外部独立实现或新的数学证明。

### 7. 回归结果

#### 7.1 二十七个完整深度一阶句

A2 的手工语义为

\[
\mathcal D(0,0),\qquad
\mathcal D(n,1)\quad(n\ge1),
\]

且没有其他深度对。A4 的根、无限个中间状态、终端分别具有深度 \(2,1,0\)。A1 的全部非负整数深度为 \(0\)，A0 的深度关系为空。所有预期值在运行前由这些解析语义固定。

| 探针 | 检查内容 | 预期／观察 |
|---|---|---|
| `D2_terminal_depth_zero` | A2 终端深度为零 | 真／真 |
| `D2_positive_depth_one` | A2 每个正状态深度为一 | 真／真 |
| `D2_exact_depth_zero` | 深度零当且仅当状态为零 | 真／真 |
| `D2_exact_depth_one` | 深度一当且仅当状态为正 | 真／真 |
| `D2_depth_functional` | 同一状态的两个深度值相等 | 真／真 |
| `D2_legal_depth_exists` | 每个合法状态存在深度值 | 真／真 |
| `D2_depth_implies_legal` | 有深度则状态合法 | 真／真 |
| `D2_depth_range` | 深度值位于零到一 | 真／真 |
| `D2_no_depth_two` | 不存在深度二的状态 | 真／真 |
| `D2_not_total_on_all_integers` | 不要求非法整数有深度 | 假／假 |
| `D2_all_winning_depth_zero` | 错误地要求所有获胜状态深度为零 | 假／假 |
| `D2_winning_parity` | 获胜当且仅当存在奇数深度 | 真／真 |
| `D2_losing_parity` | 失败当且仅当存在偶数深度 | 真／真 |
| `D2_depth_determines_outcomes` | 每个深度值同时确定两种胜负归属 | 真／真 |
| `D2_self_depth_capture` | \(\mathsf{Depth}(y,y)\) 与外层同名量词 | 真／真 |
| `D2_nested_state_term` | 状态项 \(y+x\) 与量词交错 | 真／真 |
| `D2_successor_value_not_depth` | 深度值项 \(d+1\) 与单值性 | 真／真 |
| `D2_shadowed_depth_quantifier` | 内层同名量词正确遮蔽 | 真／真 |
| `D4_root_depth_two` | A4 无限分支失败根深度为二 | 真／真 |
| `D4_root_not_depth_one` | 错误地把根深度设为一 | 假／假 |
| `D4_all_middle_depth_one` | 全部无限中间状态深度为一 | 真／真 |
| `D4_terminal_depth_zero` | A4 唯一终端深度为零 | 真／真 |
| `D4_no_depth_three` | A4 不存在深度三 | 真／真 |
| `D4_root_even_losing` | 根的偶数深度与失败归属一致 | 真／真 |
| `D1_all_terminal_exact_zero` | A1 合法状态恰好都是深度零 | 真／真 |
| `D1_no_positive_depth` | A1 不存在正深度 | 真／真 |
| `D0_empty_has_no_depth` | A0 深度关系为空 | 真／真 |

两个深度捕捉探针都实际出现新鲜变量标记，且所有翻译输出均不含残留 `Depth` 原子。

#### 7.2 九个深度算法探针

| 探针 | 状态 | 真值 | 层 |
|---|---|---|---|
| A2 已知 \(K=0\)，局部原子实际为真 | `INVALID_BOUND` | `null` | 0 |
| A2 已知 \(K=1\) | `TRUE` | `true` | 1 |
| A2 未知上界，\(\mathsf{Depth}(5,1)\) | `TRUE` | `true` | 1 |
| A2 未知上界，存在深度二 | `FALSE` | `false` | 1 |
| A4 已知 \(K=1\) | `INVALID_BOUND` | `null` | 1 |
| A4 未知上界，根深度二 | `TRUE` | `true` | 2 |
| A3 已知 \(K=3\)，局部 \(\mathsf{Depth}(3,3)\) 为真 | `INVALID_BOUND` | `null` | 3 |
| A3 capped 搜索 | `SEARCH_LIMIT` | `null` | 检查 0—3 层 |
| A9 capped 搜索 | `SEARCH_LIMIT` | `null` | 检查 0—3 层 |

另有两个 A3 局部精确层检查：状态三满足 \(D_3\) 而不满足 \(D_2\)。这两个检查只验证 UBD-D1 的局部语义，不被当成全局算法输出。

#### 7.3 总计与真值纪律

| 类别 | 检查数 |
|---|---:|
| 第三轮完整回归 | 73 |
| 完整深度一阶句 | 27 |
| 深度端到端算法 | 9 |
| 无一致上界时的局部精确层 | 2 |
| 深度语法拒绝 | 2 |
| 深度最终阶段故障传播 | 1 |
| 深度捕捉换名证书 | 2 |
| **合计** | **116** |

结果为 **116／116 通过，0 失败**。真实 Z3 查询共 153 次，其中 `unsat` 94 次、`sat` 59 次，没有真实 `unknown` 或异常。脚本后端在最终判定阶段注入 `unknown`，程序返回 `UNKNOWN`、空真值和 `FINAL` 阶段，没有改写为布尔答案。人工故障探针不计入真实查询。

### 8. 文件、复现与历史完整性

- 参考程序：1468 行，55,582 字节；SHA-256 `ad6f61daa7115c708dbf55a7ddf62b3fdc98ba3ee67128d625e4c697c35333db`。
- 完整日志：2525 行，58,904 字节；SHA-256 `9350fdb4715901fd87b1a94514586d0bec96170f61a2e0b63b4e2d81e4147d86`。
- 实测后端：Z3 5.4.2。
- 程序通过语法编译检查。
- 单个源码文件复制到另一目录后从头执行，完整 116 项结果逐字节一致。
- 第四轮开工时的 25 份既有文件保持逐字节不变；正式目录不含缓存或临时编译文件。

### 9. 第四轮正式裁决与边界

本轮授予

\[
\boxed{\texttt{UBD\_DEPTH\_SCOPED\_L3\_PASS}}
\]

其五项绑定为：

| 项目 | 裁决 |
|---|---|
| 对象 | 每个固定 \(\Pi\in\mathfrak U\) 的胜负—深度完整一阶理论及纯深度理论 |
| 范围 | 与第二轮完全相同的正规玩法 LIA 无偏博弈承诺类；语言增加 \(\mathsf{Depth}\) |
| 级别 | 局部 L3 逻辑闭合，不是 L4 |
| 依据 | UBD-D1、UBD-D2、UBD-Delta、UBD-RD、UBD-T2 及经典 Presburger 判定 |
| 核查日 | 2026-12-05 |

这是一项真实的语言扩张闭合，但仍不覆盖：无一致上界博弈的一般完整深度理论、逐点有限深度全体、非终止博弈、misère、有偏博弈、Grundy 值、策略量化、传递闭包、一般承诺识别或复杂度分类。

本轮没有把定义性扩张宣传为三区以上论文成果。其奇偶刻画和有限层归约较直接，`PAPER_ORIGINALITY_NOT_ESTABLISHED` 继续有效。第三轮及此前文档没有被回写来制造“早已包含深度”的历史假象。

## English Version

### 0. Status, Objectives, and Decision Summary

- **Direction**: the full first-order win/loss theory of LIA-definable impartial games with uniformly bounded depth.
- **Round and verification date**: Round 4 of the new direction, 5 December 2026.
- **New mathematical objective**: extend Round 2's outcome language with the full depth-value relation \(\mathsf{Depth}(\bar x,d)\).
- **Proof status**: `UBD_D1_PROVED`, `UBD_D2_PROVED`, and `UBD_T2_PROVED`.
- **Implementation status**: `R4_DEPTH_IMPLEMENTATION_PASS`.
- **Regression status**: `R4_REGRESSION_116_OF_116_PASS`.
- **Reproduction status**: `R4_STANDALONE_REPRODUCTION_PASS`.
- **Additional rating**: `UBD_DEPTH_SCOPED_L3_PASS`, confined to the depth-relation language expansion over the same promise class.
- **Existing rating**: `UBD_SCOPED_L3_PASS` remains unchanged.
- **Paper status**: `PAPER_ORIGINALITY_NOT_ESTABLISHED` remains unchanged.

Round 3 strengthened only the reproducible evidence for the outcome theorem. Round 4 adds distinct mathematics: exact-depth layers, the equivalence between depth parity and outcomes, a finite-layer definition of the depth relation, and correctness/decidability for arbitrary first-order sentences containing depth atoms. Finite tests still do not carry the general proof.

### 1. The Expanded Object and Depth Semantics

#### 1.1 Depth Is Not Longest-Play Rank

Fix a game \(\Pi\) satisfying S1—S5 from Round 2 and retain the partial win/loss depth function \(d_\Pi\). Define the semantic relation

\[
\mathcal D_\Pi:=
\{(\bar x,n)\in\mathbb Z^{r+1}:
\bar x\in[C],\ d_\Pi(\bar x)=n\}.
\]

Here \(d_\Pi(\bar x)=n\) includes definedness. Illegal states, nonterminating states, and A9's losing root with undefined depth therefore lie outside the relation. Under an assignment \(\alpha\), the object atom

\[
\mathsf{Depth}_\Pi(\bar t,u)
\]

is true exactly when

\[
([\![\bar t]\!]_\alpha,[\![u]\!]_\alpha)\in\mathcal D_\Pi.
\]

Both the state terms \(\bar t\) and depth-value term \(u\) may be arbitrary legal LIA terms, not merely variables or constants.

This depth remains the optimal win/loss recursion depth, not longest-play length. Every positive state of the A2 shortcut chain has depth \(1\), even though following the unit-decrement edges permits arbitrarily long plays.

#### 1.2 The Expanded Structures

Keeping the pure Presburger signature of \(\mathfrak Z\), define

\[
\mathfrak A_\Pi^{\mathrm{D}}=
(\mathbb Z,0,1,+,-,\le,(\equiv_q)_{q\ge2},\mathcal D_\Pi),
\]

and the structure containing outcomes as well as depth,

\[
\mathfrak A_\Pi^{\mathrm{WLD}}=
(\mathbb Z,0,1,+,-,\le,(\equiv_q)_{q\ge2},
\mathcal W_\Pi,\mathcal L_\Pi,\mathcal D_\Pi).
\]

Round 2's original language did not quantify over depth. This round is an explicit language expansion; it neither rewrites history nor pretends that Round 2 already covered depth.

### 2. UBD-D1: Exact-Depth Layers

#### 2.1 Covered Layers and Differences of Consecutive Layers

For every \(i\in\mathbb N\), define the pure LIA formula

\[
H_i(\bar x):=W_i(\bar x)\lor L_i(\bar x).
\]

By UBD-P0 and UBD-L1, for every \(\Pi\) satisfying S1—S5, even without a uniform bound,

\[
\boxed{
\bar x\models H_i
\iff
\bar x\in[C],\ d_\Pi(\bar x)\text{ is defined and }d_\Pi(\bar x)\le i.}
\tag{D-H}
\]

Define exact-depth formulas by

\[
D_0:=H_0,
\qquad
D_i:=H_i\land\neg H_{i-1}\quad(i\ge1).
\tag{D-layer}
\]

Here \(D_i\) is a formula; its notation must not be confused with the semantic relation \(\mathcal D_\Pi\).

#### 2.2 Theorem and Proof

**Theorem UBD-D1.** For every \(\Pi\) satisfying S1—S5, every \(i\in\mathbb N\), and every integer state \(\bar x\),

\[
\boxed{
\bar x\models D_i
\iff
\bar x\in[C]\text{ and }d_\Pi(\bar x)=i.}
\]

**Proof.** For \(i=0\), (D-H) says that depth is defined and at most \(0\); being a natural number, it is exactly \(0\). For \(i\ge1\), the first conjunct is equivalent by (D-H) to legality, definedness, and depth at most \(i\), while the second says that depth is not at most \(i-1\). Together they are exactly \(d_\Pi(\bar x)=i\). The converse follows from the same equivalences. ∎

The proof does not require successful \(\operatorname{Cov}_i\). Even though A3's unit chain is outside \(\mathfrak U\), \(D_i(n)\) holds when \(n=i\). A local exact-layer formula must not be confused with a complete definition of the global depth relation.

#### 2.3 Immediate Consequences

Monotonicity in (D-H) and uniqueness of natural-number depth imply that:

1. the \(D_i\) are pairwise disjoint;
2. every \(D_i\) implies \(C\);
3. if \(\Pi\in\mathfrak U_K\), every legal state satisfies exactly one of \(D_0,\ldots,D_K\); and
4. if \(j>K\), the uniform bound makes \(D_j\) unsatisfiable for that game, although the formula remains constructible.

### 3. UBD-D2: Depth Parity Exactly Characterises Outcomes

#### 3.1 The General Parity Theorem

**Theorem UBD-D2.** For every \(\Pi\) satisfying S1—S5, whenever \(d_\Pi(\bar x)\) is defined,

\[
\boxed{
\bar x\in\mathcal L_\Pi\iff d_\Pi(\bar x)\equiv0\pmod2,}
\]

\[
\boxed{
\bar x\in\mathcal W_\Pi\iff d_\Pi(\bar x)\equiv1\pmod2.}
\]

**Proof.** Use strong induction on \(n=d_\Pi(\bar x)\).

*Base case \(n=0\).* A depth-zero state is a legal terminal and hence losing under normal play; no winning state has depth zero. Zero is even, so both equivalences hold.

*Inductive step: winning state.* Suppose \(\bar x\) is winning of depth \(n\ge1\). Its depth is attained through a losing successor \(\bar y\) of minimum depth:

\[
n=1+d_\Pi(\bar y).
\]

Since \(d_\Pi(\bar y)=n-1<n\), the induction hypothesis makes \(n-1\) even, so \(n\) is odd.

*Inductive step: losing state.* Suppose \(\bar x\) is losing of depth \(n\ge1\). It is nonterminal, all successors are winning, and some successor \(\bar y\) attains the maximum depth \(n-1\). The induction hypothesis makes \(n-1\) odd, so \(n\) is even.

Every state of defined depth belongs uniquely to one outcome class, so the two directions combine into both biconditionals. The argument uses only strict descent of depth values and assumes neither finiteness, finite branching, nor a uniform bound. ∎

#### 3.2 Finite Disjunctions on the Promise Class

If \(\Pi\in\mathfrak U_K\), UBD-D1 and UBD-D2 yield

\[
\boxed{
W_K(\bar x)\iff
\bigvee_{\substack{0\le j\le K\\j\equiv1\pmod2}}D_j(\bar x),}
\tag{D-Win}
\]

\[
\boxed{
L_K(\bar x)\iff
\bigvee_{\substack{0\le j\le K\\j\equiv0\pmod2}}D_j(\bar x).}
\tag{D-Lose}
\]

The right-hand sides contain no semantic outcome predicate, only exact-depth formulas. Conversely, the object language directly expresses

\[
\mathsf{Win}(\bar x)\leftrightarrow
\exists d\,(\mathsf{Depth}(\bar x,d)\land d\equiv_2 1),
\tag{Parity-Win}
\]

\[
\mathsf{Lose}(\bar x)\leftrightarrow
\exists d\,(\mathsf{Depth}(\bar x,d)\land d\equiv_2 0).
\tag{Parity-Lose}
\]

On illegal states or states of undefined depth, the existential \(\mathsf{Depth}\) formulas are false. They therefore do not assign an even depth to A9's undefined-depth losing root.

### 4. UBD-T2: Translation and Decidability of the Full Depth Relation

#### 4.1 The Finite Disjunction

Let \(\Pi\in\mathfrak U_K\). Define

\[
\boxed{
\Delta_K(\bar x,u):=
\bigvee_{j=0}^{K}
\left(u=j\land D_j(\bar x)\right).}
\tag{Delta}
\]

**Lemma UBD-Delta.** Over all \(\bar x\in\mathbb Z^r\) and \(u\in\mathbb Z\),

\[
\bar x,u\models\Delta_K
\iff
(\bar x,u)\in\mathcal D_\Pi.
\]

**Proof.** If the right-hand side holds, the uniform bound gives \(0\le d_\Pi(\bar x)\le K\). Put \(j=d_\Pi(\bar x)=u\); UBD-D1 gives \(D_j(\bar x)\), so the corresponding disjunct holds. Conversely, if a disjunct holds, then \(u=j\) and UBD-D1 gives \(d_\Pi(\bar x)=j\), establishing the right-hand side. Simultaneous truth of distinct disjuncts would not affect this equivalence; in fact, exact-depth uniqueness makes that impossible. ∎

#### 4.2 Translating Arbitrary Depth Object Formulas

Extend Round 2's translation \(\mathcal R_K\) to \(\mathcal R_K^{\mathrm D}\): preserve pure arithmetic atoms, still replace outcome atoms by \(W_K,L_K\), recurse homomorphically through connectives and quantifiers, and add

\[
\boxed{
\mathcal R_K^{\mathrm D}
(\mathsf{Depth}(\bar t,u))
=\Delta_K(\bar t,u).}
\tag{R-Depth}
\]

For each \(j\), the right-hand side capture-avoidingly and simultaneously substitutes \(\bar t\) for the state variables of \(D_j\), and forms \(u=j\). The term \(u\) need not be a fresh variable; arbitrary composite terms are handled as terms. Every substitution uses the bound-variable renaming rule implemented in Round 3.

**Lemma UBD-RD.** If \(\Pi\in\mathfrak U_K\), then for every formula \(\Phi\) in the expanded language and every integer assignment \(\alpha\),

\[
\boxed{
\mathfrak A_\Pi^{\mathrm{WLD}},\alpha\models\Phi
\iff
\mathfrak Z,\alpha\models\mathcal R_K^{\mathrm D}(\Phi).}
\]

**Proof.** Use structural induction on \(\Phi\). The new depth-atom case follows from UBD-Delta and the standard substitution lemma: evaluate \(\bar t,u\) under \(\alpha\), then apply the global semantics of \(\Delta_K\). Existing outcome, arithmetic, and definitional-expansion atoms are handled by UBD-R. Boolean connectives preserve truth, and quantifier cases use the induction hypothesis for assignments over the same integer domain, allowing arbitrary alternation. ∎

#### 4.3 Main Theorem and the Two Algorithms

**Theorem UBD-T2.** The following hold:

1. **Global definability**: if \(\Pi\in\mathfrak U_K\), then \(\Delta_K\) defines \(\mathcal D_\Pi\) over all integer states and integer values;
2. **Full theories**: for every fixed \(\Pi\in\mathfrak U\), both \(\operatorname{Th}(\mathfrak A_\Pi^{\mathrm{WLD}})\) and \(\operatorname{Th}(\mathfrak A_\Pi^{\mathrm D})\) are decidable;
3. **Uniform meta-algorithms**: both known-bound and unknown-bound existential-promise modes can find a valid coverage layer as in Round 2, then translate and decide any object sentence containing depth atoms; the latter halts on the promise class; and
4. **Mutual definitional expansion**: outcomes are definable from depth by parity, while depth is definable from cumulative outcome layers by (Delta), so \(\mathfrak A_\Pi^{\mathrm{WLD}}\) is a common definitional expansion of both.

**Proof.** Item 1 is UBD-Delta. Item 2 for WLD follows from UBD-RD and Presburger decidability. Item 3 leaves coverage and output discipline unchanged, replacing only the final translation by \(\mathcal R_K^{\mathrm D}\). One half of item 4 is given by (Parity-Win) and (Parity-Lose), the other by (Delta). The pure depth theory can therefore define outcomes and use the same reduction, so it is decidable as well. ∎

#### 4.4 No Halting Guess or Complexity Overreach

Round 4 still decides neither termination nor \(\Pi\in\mathfrak U\) on arbitrary inputs. Coverage failure returns `INVALID_BOUND`, exhausting a test cap returns `SEARCH_LIMIT`, and backend `unknown` or exceptions remain non-Boolean. The local truth of a particular \(\mathsf{Depth}(\bar a,n)\) cannot replace a global coverage certificate.

Only finite construction and decidability are proved. No asymptotic complexity bound in \(K\), formula size, or solving time is claimed.

### 5. Adversarial Review

| Identifier | Attack | Review conclusion |
|---|---|---|
| B0 | Are illegal states assigned depth zero? | No. Every \(D_j\) inherits a legality constraint through \(H_j\) |
| B1 | Does the consecutive-layer difference omit previously uncovered states? | No. (D-H) holds for every S1—S5 input, and the difference is exactly depth \(i\) |
| B2 | Does the parity proof smuggle in a uniform bound? | No. Strong induction only follows strictly decreasing depths and applies wherever depth is defined |
| B3 | Does parity assign a value to A9's undefined-depth losing root? | No. The root is outside \(\mathcal D_\Pi\), and both existential depth formulas are false |
| B4 | Is depth replaced by longest-play rank? | No. Every positive A2 state has depth \(1\), while arbitrarily long plays exist |
| B5 | Is finite branching silently assumed? | No. A4's infinite-branch losing root is still handled by a finite set of successor depth values |
| B6 | Without a uniform bound, is a finite disjunction passed off as the global relation? | No. Failed A3 coverage prevents the full algorithm from returning a Boolean answer |
| B7 | Must the depth-value term be a variable or constant? | No. UBD-RD covers arbitrary LIA terms, and composite terms are actually tested |
| B8 | Can identically named binders capture state or depth-value terms? | No. Capture-avoiding substitution and independent backend binding remain in force, with new renaming certificates |
| B9 | Can backend indecision become a truth value for a depth sentence? | No. An injected final-stage `unknown` returns `UNKNOWN` with null truth |

One subtle case is deliberately retained: in A3, the local mathematical semantics of \(\mathsf{Depth}(3,3)\) is true, but \(\operatorname{Cov}_3\) is false for input \(K=3\). The full algorithm must return `INVALID_BOUND`, because this round decides the first-order theory of the entire depth relation rather than bypassing the promise to answer one local atom.

### 6. The Round 4 Reference Implementation

The new program is `Verification/Bilingual Bounded-Depth Relation Decider`, stored under the formal bilingual verification directory, with version `R4.0`. It retains every Round 3 syntax feature, algorithm, and test, and adds:

1. an immutable `Depth(terms, value)` syntax node;
2. state-arity, depth-value term-type, and free-variable checks;
3. cached construction of \(H_i\) and \(D_i\);
4. finite-disjunction construction of \(\Delta_K\);
5. translation of depth atoms throughout arbitrary object syntax trees;
6. end-to-end known-/unknown-bound decision for depth sentences; and
7. probes for depth arity, local exact layers, variable capture, and final-stage `unknown`.

After translation, the implementation still verifies that no object atom remains and that the free-variable set is unchanged. The Round 4 program extends the Round 3 implementation; it is not external independent code or a new mathematical proof.

### 7. Regression Results

#### 7.1 Twenty-Seven Full First-Order Depth Sentences

The manual semantics for A2 is

\[
\mathcal D(0,0),\qquad
\mathcal D(n,1)\quad(n\ge1),
\]

with no other depth pairs. In A4, the root, infinitely many intermediate states, and terminal have depths \(2,1,0\), respectively. Every nonnegative integer in A1 has depth \(0\), and A0's depth relation is empty. All expected values were fixed from these analytic semantics before execution.

| Probe | Content checked | Expected/observed |
|---|---|---|
| `D2_terminal_depth_zero` | A2's terminal has depth zero | true/true |
| `D2_positive_depth_one` | every positive A2 state has depth one | true/true |
| `D2_exact_depth_zero` | depth zero exactly at state zero | true/true |
| `D2_exact_depth_one` | depth one exactly at positive states | true/true |
| `D2_depth_functional` | two depth values of one state are equal | true/true |
| `D2_legal_depth_exists` | every legal state has a depth value | true/true |
| `D2_depth_implies_legal` | having depth implies legality | true/true |
| `D2_depth_range` | depth values lie between zero and one | true/true |
| `D2_no_depth_two` | no state has depth two | true/true |
| `D2_not_total_on_all_integers` | illegal integers are not required to have depth | false/false |
| `D2_all_winning_depth_zero` | the false assertion that every winning state has depth zero | false/false |
| `D2_winning_parity` | winning exactly when an odd depth exists | true/true |
| `D2_losing_parity` | losing exactly when an even depth exists | true/true |
| `D2_depth_determines_outcomes` | every depth value determines both outcome memberships | true/true |
| `D2_self_depth_capture` | \(\mathsf{Depth}(y,y)\) with an identically named outer quantifier | true/true |
| `D2_nested_state_term` | the state term \(y+x\) and quantifier alternation | true/true |
| `D2_successor_value_not_depth` | the depth-value term \(d+1\) and functionality | true/true |
| `D2_shadowed_depth_quantifier` | correct shadowing by an identically named inner quantifier | true/true |
| `D4_root_depth_two` | A4's infinite-branch losing root has depth two | true/true |
| `D4_root_not_depth_one` | the false assertion that the root has depth one | false/false |
| `D4_all_middle_depth_one` | all infinitely many intermediate states have depth one | true/true |
| `D4_terminal_depth_zero` | A4's unique terminal has depth zero | true/true |
| `D4_no_depth_three` | A4 has no depth-three state | true/true |
| `D4_root_even_losing` | the root's even depth agrees with its losing status | true/true |
| `D1_all_terminal_exact_zero` | A1's legal states are exactly the depth-zero states | true/true |
| `D1_no_positive_depth` | A1 has no positive depth | true/true |
| `D0_empty_has_no_depth` | A0's depth relation is empty | true/true |

Both depth-capture probes contain actual fresh-variable markers, and no translated output contains a residual `Depth` atom.

#### 7.2 Nine Depth-Algorithm Probes

| Probe | Status | Truth | Layer |
|---|---|---|---|
| A2 known \(K=0\), with a locally true atom | `INVALID_BOUND` | `null` | 0 |
| A2 known \(K=1\) | `TRUE` | `true` | 1 |
| A2 unknown bound, \(\mathsf{Depth}(5,1)\) | `TRUE` | `true` | 1 |
| A2 unknown bound, existence of depth two | `FALSE` | `false` | 1 |
| A4 known \(K=1\) | `INVALID_BOUND` | `null` | 1 |
| A4 unknown bound, root depth two | `TRUE` | `true` | 2 |
| A3 known \(K=3\), with local \(\mathsf{Depth}(3,3)\) true | `INVALID_BOUND` | `null` | 3 |
| A3 capped search | `SEARCH_LIMIT` | `null` | layers 0—3 checked |
| A9 capped search | `SEARCH_LIMIT` | `null` | layers 0—3 checked |

Two additional A3 local exact-layer checks confirm that state three satisfies \(D_3\) but not \(D_2\). These check only UBD-D1's local semantics and are not presented as global algorithm outputs.

#### 7.3 Totals and Truth Discipline

| Category | Checks |
|---|---:|
| Complete Round 3 regression | 73 |
| Full first-order depth sentences | 27 |
| End-to-end depth algorithms | 9 |
| Local exact layers without a uniform bound | 2 |
| Depth-syntax rejection | 2 |
| Final-stage depth-failure propagation | 1 |
| Depth-capture renaming certificates | 2 |
| **Total** | **116** |

The result is **116 of 116 passed, 0 failed**. There were 153 real Z3 queries: 94 `unsat` and 59 `sat`, with no real `unknown` or exception. A scripted backend injected `unknown` at the final decision stage; the program returned `UNKNOWN`, null truth, and stage `FINAL`, rather than a Boolean answer. Artificial fault probes are excluded from real-query counts.

### 8. Files, Reproduction, and Historical Integrity

- Reference program: 1468 lines and 55,582 bytes; SHA-256 `ad6f61daa7115c708dbf55a7ddf62b3fdc98ba3ee67128d625e4c697c35333db`.
- Full log: 2525 lines and 58,904 bytes; SHA-256 `9350fdb4715901fd87b1a94514586d0bec96170f61a2e0b63b4e2d81e4147d86`.
- Tested backend: Z3 5.4.2.
- The program passed syntax compilation.
- After copying the single source file to another directory and executing it from scratch, all 116 results were byte-for-byte identical.
- All 25 files present at the start of Round 4 remain byte-for-byte unchanged. The formal directory contains no cache or temporary compilation files.

### 9. Formal Round 4 Decision and Boundaries

This round grants

\[
\boxed{\texttt{UBD\_DEPTH\_SCOPED\_L3\_PASS}}
\]

with the following five bindings:

| Item | Decision |
|---|---|
| Object | the full outcome–depth first-order theory and the pure depth theory of every fixed \(\Pi\in\mathfrak U\) |
| Scope | exactly the same normal-play LIA impartial-game promise class as Round 2, with \(\mathsf{Depth}\) added to the language |
| Level | scoped L3 logical closure, not L4 |
| Basis | UBD-D1, UBD-D2, UBD-Delta, UBD-RD, UBD-T2, and classical Presburger decision |
| Verification date | 2026-12-05 |

This is a substantive language-expansion closure, but it still does not cover the general full depth theory without a uniform bound, the class of all pointwise-finite-depth games, nonterminating games, misère play, partisan games, Grundy values, strategy quantification, transitive closure, general promise recognition, or complexity classification.

The definitional expansion is not presented as a third-quartile-or-better paper result. Its parity characterisation and finite-layer reduction are relatively direct, so `PAPER_ORIGINALITY_NOT_ESTABLISHED` remains in force. No Round 3 or earlier document was rewritten to manufacture a history in which depth had already been included.
