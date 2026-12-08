# 第二轮有效边界归约与候选定理

## 0. 地位与文献边界

本论给出 `L3-A-2D3V` 的全输入边界归约：两条有限宽坐标轴边界带具有可有效生成的精确半线性证书；整个游戏因而可归约为具有已知半线性边界的内部平移不变递推。

Larsson–Saha–Yokoo 的 Theorem 7 已证明二维有限减法游戏逐行、逐列最终周期。本论不声称首次发现周期。新增内容是：

1. 在有限宽边界带上使用整块行窗口，而非逐列分别调用周期定理；
2. 给出显式有限状态转移、周期发现停止界和机器可读的线性集编译格式；
3. 证明内部候选与已知边界拼接成全论域证书的充要条件；
4. 将该归约实现并对全部 56 个小规则执行全局反例验证。

边界归约不是内部通解，不证明三移动 P 位置整体半线性。

## 1. 边界带与内部

令

\[
V=\{v_1,\ldots,v_k\}\subseteq\mathbb N^2\setminus\{(0,0)\}
\]

为任意有限规则，主项目固定 \(k=3\)。定义

\[
A=\max_{(a,b)\in V}a,\qquad B=\max_{(a,b)\in V}b.
\]

定义竖直边界带、水平边界带和内部：

\[
\mathcal L_V=\{(x,y)\in\mathbb N^2:x<A\},
\]

\[
\mathcal D_V=\{(x,y)\in\mathbb N^2:y<B\},
\]

\[
\mathcal I_V=\{(x,y)\in\mathbb N^2:x\ge A,\ y\ge B\}.
\]

令 \(\mathcal B_V=\mathcal L_V\cup\mathcal D_V\)。显然

\[
\mathbb N^2=\mathcal B_V\;\dot\cup\;\mathcal I_V.
\]

若 \(A=0\) 或 \(B=0\)，相应边界带为空，结论仍然成立。此时所有移动实际上只改变一个坐标，属于已经较简单的一维退化情形。

### 引理 1：边界带自封闭与内部全行动可用

1. 从 \(\mathcal L_V\) 出发的任意合法后继仍在 \(\mathcal L_V\)；从 \(\mathcal D_V\) 出发的任意合法后继仍在 \(\mathcal D_V\)。
2. 若 \(p\in\mathcal I_V\)，则每个 \(v\in V\) 都是合法行动。
3. 若 \(p\in\mathcal I_V\)，则每个后继 \(p-v\) 要么属于 \(\mathcal I_V\)，要么属于 \(\mathcal B_V\)。

**证明。** 行动只减少坐标，故 \(x<A\) 或 \(y<B\) 在后继中保持。若 \(x\ge A\) 且 \(y\ge B\)，由 \(A,B\) 的定义，任意 \(v=(a,b)\in V\) 都满足 \(x\ge a,y\ge b\)。若后继不在内部，则其第一坐标小于 \(A\) 或第二坐标小于 \(B\)，恰属于边界带。证毕。

## 2. 竖直边界带的有限状态定理

固定 \(W\ge1\)，考虑更一般的有限宽竖直带

\[
\mathcal L(W)=\{0,\ldots,W-1\}\times\mathbb N.
\]

令 \(R=B=\max b\)。对 \(y\ge0\)，把第 \(y\) 行的真实结果写为布尔字

\[
\rho_y=(o(0,y),o(1,y),\ldots,o(W-1,y))\in\{P,N\}^W.
\]

由于所有后继的第一坐标不增加，整个带内的结果可自包含计算，不需要带外位置。

### 引理 2：行的可计算顺序

每个 \(\rho_y\) 可按 \(x=0,1,\ldots,W-1\) 的顺序计算：

- 若 \(b=0\)，则非零向量必有 \(a>0\)，后继 \((x-a,y)\) 位于同一行且第一坐标严格更小；
- 若 \(b>0\)，后继 \((x-a,y-b)\) 位于已经计算的前 \(R\) 行之一；
- 若没有合法后继，则该位置为 P。

因此在每个位置使用“所有后继均为 N 当且仅当当前位置为 P”即可得到唯一正确行字。

**证明。** 由合法行动定义和 \(b\le R\) 直接得到。按上述偏序作归纳即得正确性。证毕。

### 定义 3：行窗口状态

对 \(y\ge R\)，定义

\[
\Omega_y=(\rho_{y-R},\rho_{y-R+1},\ldots,\rho_{y-1}).
\]

当 \(R=0\) 时，\(\Omega_y\) 是空字。状态至多有

\[
2^{WR}
\]

种。

### 引理 4：有限状态转移

存在仅由 \(V,W,R\) 决定的确定性函数 \(F_{V,W}\)，使得对全部 \(y\ge R\)，

\[
\rho_y=F_{V,W}(\Omega_y).
\]

**证明。** 当 \(y\ge R\) 时，对所有 \(v=(a,b)\in V\) 都有 \(y\ge b\)，故第二坐标的合法性不再随 \(y\) 改变。第一坐标合法性只取决于固定的 \(x,a\)。同一行后继按引理 2 从左到右计算，前行后继完全由 \(\Omega_y\) 给出。因此整行计算是窗口的确定性函数。\(R=0\) 时所有行动都有 \(b=0\)，每行由同一个无状态计算得到。证毕。

## 3. 定理 R2-A：有效竖直带半线性证书

对任意有限非负二维规则 \(V\) 和任意 \(W\ge1\)，算法从初始行 \(\rho_0,\ldots,\rho_{R-1}\) 出发，依次计算行字并记录 \(\Omega_y\)。第一次出现

\[
\Omega_{S+T}=\Omega_S,\qquad R\le S<S+T
\]

时停止。则：

1. 停止必然发生，至多检查 \(2^{WR}+1\) 个状态；
2. 可取 \(S\le R+2^{WR}\)、\(1\le T\le2^{WR}\)；
3. 对所有 \(y\ge S\)，\(\rho_{y+T}=\rho_y\)；
4. 带内 P 位置集是有限个线性集的并，并可由停止时的表格有效输出。

**证明。** 状态空间有限，确定性状态序列必在所述步数内重复。设第一次重复为 \(\Omega_{S+T}=\Omega_S\)。由引理 4，下一行满足

\[
\rho_{S+T}=F(\Omega_S)=\rho_S.
\]

同时两个窗口逐行平移后仍相同。对 \(n\) 作归纳，得到所有 \(n\ge S\) 的行周期关系。停止界由最多 \(2^{WR}\) 个不同状态直接得到。

编译为线性集时，先列出所有 \(y<S\) 的有限 P 位置。对每个周期余数 \(r\in\{0,\ldots,T-1\}\)，若周期行 \(\rho_{S+r}\) 在第 \(x\) 位为 P，则加入线性集

\[
(x,S+r)+\mathbb N(0,T).
\]

这些集合恰好覆盖全部 \(y\ge S\) 且模 \(T\) 余数为 \(r\) 的位置。故输出为显式半线性证书。由行计算的正确性和周期关系，它等于真实 P 位置集在带内的限制。证毕。

### 推论 R2-A1：主项目竖直边界证书

取 \(W=A\)（若 \(A>0\)），得到有效算法输出

\[
P_V\cap\mathcal L_V
=
F_L\cup\bigcup_{(x,r)\in\Lambda_L}
\left((x,S_L+r)+\mathbb N(0,T_L)\right),
\]

其中 \(F_L\) 为有限集，\(\Lambda_L\) 为有限指标集。

这不是仅对每一条固定列分别宣称周期，而是对整个有限宽带给出同一个 \(S_L,T_L\) 和有限周期行表。

## 4. 定理 R2-B：水平边界带证书

定义坐标交换 \(\tau(x,y)=(y,x)\) 及 \(\tau V=\{(b,a):(a,b)\in V\}\)。则

\[
(x,y)\in P_V\Longleftrightarrow(y,x)\in P_{\tau V}.
\]

对 \(\tau V\) 应用定理 R2-A，取宽度 \(B\)，再经 \(\tau\) 映射回来，得到有效半线性证书

\[
P_V\cap\mathcal D_V
=
F_D\cup\bigcup_{(r,y)\in\Lambda_D}
\left((S_D+r,y)+\mathbb N(T_D,0)\right).
\]

坐标交换是半线性集之间的有效仿射变换，故输出仍为有限线性集之并。证毕。

## 5. 定理 R2-C：已知半线性边界与内部相对证书

由 R2-A、R2-B，可以有效构造

\[
\beta_V=P_V\cap\mathcal B_V
\]

的半线性证书。这里两个边界带在重叠处计算的是同一个真实结果，因此可以取并而不产生冲突。

令 \(Q\subseteq\mathcal I_V\) 为任意内部候选，并定义全平面候选

\[
\widehat Q=\beta_V\cup Q.
\]

则 \(\widehat Q=P_V\) 当且仅当以下两个内部条件成立：

### 内部条件 A

若 \(p\in Q\)，则对每个 \(v\in V\)：

- 若 \(p-v\in\mathcal I_V\)，则 \(p-v\notin Q\)；
- 若 \(p-v\in\mathcal B_V\)，则 \(p-v\notin\beta_V\)。

### 内部条件 B

若 \(p\in\mathcal I_V\setminus Q\)，则存在 \(v\in V\) 使得：

- \(p-v\in Q\)，或
- \(p-v\in\beta_V\)。

**证明。** 若 \(\widehat Q=P_V\)，两个条件立即由真实 P-to-N、N-to-P 性质得到。

反过来，边界带上的候选已经是真实结果，且引理 1 表明从边界带出发的后继仍在相应带内，所以全局 A／B 查询不可能首先在边界位置产生反例。内部位置的全部行动均合法，而其非内部后继必在边界带，故上述两个条件恰好是全局 A／B 条件在内部位置的剩余部分。由第一轮定理 A 得 \(\widehat Q=P_V\)。也可直接对 \(x+y\) 强归纳得到同一结论。证毕。

### 推论 R2-C1：主猜想的内部化

若对全部合法 \(V\) 均能有效构造满足内部 A／B 的半线性 \(Q_V\subseteq\mathcal I_V\)，则 \(\beta_V\cup Q_V\) 给出全部合法输入的有效半线性证书，从而解决本方向主猜想。

反之，若主猜想成立，则内部限制当然半线性，且内部 A／B 对真实集成立。因此该内部化不是额外加强的主猜想，而是对同一目标的精确分解。

## 6. 内部递推的显式形式

对 \(p\in\mathcal I_V\)，所有行动合法。定义边界结果谓词 \(\beta_V\)。内部真实 P 集 \(P_V^{\mathrm{int}}\) 满足：

\[
p\in P_V^{\mathrm{int}}
\Longleftrightarrow
\forall v\in V
\begin{cases}
p-v\notin P_V^{\mathrm{int}},&p-v\in\mathcal I_V,\\
p-v\notin\beta_V,&p-v\in\mathcal B_V.
\end{cases}
\]

等价地，内部 N 位置必须有一个进入内部 P 或边界 P 的后继。这样，全部合法性判断集中在内部平移不变部分，全部非平移边界信息已经压入可计算的 Presburger 谓词 \(\beta_V\)。

这消除了逐位置行动可用性的变化，却没有消除多个二维平移模式之间可能发生的非周期相互作用。后一困难正是主猜想尚未解决的部分。

## 7. 机器证书格式

第二轮实现采用以下竖直带证书字段：

```text
orientation = vertical
width = W
history_depth = R
period_start = S
period = T
prefix_rows = rho_0,...,rho_(S-1)
period_rows = rho_S,...,rho_(S+T-1)
row_alphabet = bit 1 for P, bit 0 for N
bit_order = x = 0,...,W-1
```

水平带由交换坐标生成，再交换回来。每个证书同时输出：

- 有限前缀线性集；
- 每个周期行中每个 P 位对应的单项线性集；
- 可直接交给求解器的模周期公式；
- 理论状态数与重复检测界。

该格式只声称带内精确结果。任何将其单独写成全平面证书的用法均为范围错误。

## 8. 变异与未知状态纪律

实现必须执行以下检查：

1. 与独立矩形胜负递推逐位置对照，覆盖全部前缀和至少一个完整周期；
2. 对带内全局 A／B 反例公式分别求解；
3. 修改一个周期行位后，至少一个反例查询必须返回 `sat`；
4. 对任何 `unknown` 保存原因并判该证书未通过，不得改写为布尔结论；
5. 空边界带单独标为 `EMPTY_STRIP`，不得算作非平凡求解器认证。

## 9. 结果边界与下一步

本轮可以证明并验证：

```text
EFFECTIVE_AXIS_STRIP_CERTIFICATES
EXACT_SEMILINEAR_BOUNDARY_REDUCTION
RELATIVE_INTERIOR_CERTIFICATE_EQUIVALENCE
```

本轮不能据此写：

```text
GENERAL_THREE_MOVE_SEMILINEARITY_PROVED
GENERAL_COMPLETE_FIRST_ORDER_THEORY_DECIDABLE
LOCAL_L3_AWARDED
```

下一轮应攻击内部 \(\mathcal I_V\)：优先寻找适用于非对称无限族的平移或分段证书，并把边界谓词真正纳入全局 A／B 证明。若只继续增加边界样例，不视为核心进展。
