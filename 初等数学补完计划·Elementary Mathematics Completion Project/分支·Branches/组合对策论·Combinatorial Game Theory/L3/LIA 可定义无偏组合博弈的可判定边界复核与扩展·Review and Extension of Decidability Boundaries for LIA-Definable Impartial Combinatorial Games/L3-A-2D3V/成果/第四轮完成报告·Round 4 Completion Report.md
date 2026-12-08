# L3-A-2D3V 第四轮完成报告

## 1. 轮次裁决

```text
ROUND_4_COMPLETE
HORIZONTAL_STEP_GENERALIZATION_PROVED_ON_EXACT_PARAMETER_REGION
SLOPED_BLOCK_TEMPLATE_EXACT_VALIDITY_SCOPE_PROVED
UNIFORM_OBSTRUCTION_WITNESS_PROVED_FOR_ALL_REMAINING_PARAMETERS
EXPLICIT_SEMILINEAR_CERTIFICATES_PROVED
COMPLETE_FIRST_ORDER_THEORIES_ON_PROVED_FAMILIES_DECIDABLE
ALL_INPUT_REDUCTION_INTERFACE_INSTANTIATED
ROUND_4_GENERAL_FRAMEWORK_GATE_SATISFIED
FINITE_AND_GLOBAL_CERTIFICATE_VALIDATION_PASS
EIGHT_OBSTRUCTED_INSTANCES_GLOBALLY_CONFIRMED
FOUR_MUTANTS_REJECTED
INDEPENDENT_RERUN_BYTE_IDENTICAL
INPUT_FILES_UNCHANGED_241
GENERAL_H_A_PARAMETERS_UNPROVED
GENERAL_SEMILINEARITY_UNPROVED
FULL_CLASS_LOCAL_L3_NOT_AWARDED
COMPLETED_LOCAL_L3_COUNT_UNCHANGED_AT_8
PAPER_NOT_CLAIMED_READY
ROUND_5_NOT_STARTED
```

本轮满足第 4 轮止损闸门。理由不是重复引用第二轮旧结论，而是：

1. 第二轮的全输入边界归约继续适用于任意三移动输入；
2. 本轮为其内部接口实际提供了新的一无穷族斜向块证书；
3. 给出了证书生成、全平面 A／B 验证和坐标交换实现；
4. 对该内部模板未覆盖的全部参数，给出统一真实 P 反例，明确下一次研究必须改变窗口结构。

但全类闭包仍未取得，不能登记新的局部 L3。

## 2. 主要数学成果

研究规则

\[
H_a(c,d)=\{(a,0),(c,d),(c+a,d)\},\qquad a,c,d\ge1.
\]

第三轮是 \(a=1\)。本轮允许一般水平步长，耦合行动因此会改变 \(x\bmod a\) 剩余类。

写

\[
\mathcal E_a=\{x\ge0:\lfloor x/a\rfloor\text{ 为偶数}\},\qquad B_0=\mathcal E_a\cap[0,c),
\]

并令

\[
h=\max B_0+a+1,\qquad R=c+h.
\]

在规范化坐标 \(y=dn+\rho\) 中，双行候选为：

- 第零行：\(\mathcal E_a\)；
- 第 \(2m+1\) 行：\(\bigcup_{j=0}^{m}(jR+B_0)\)；
- 第 \(2m\) 行，\(m\ge1\)：
  \[
  \left(\bigcup_{j=0}^{m-1}(jR+B_0)\right)\cup(mR+\mathcal E_a).
  \]

令 \(c=ka+r\)，\(0\le r<a\)。定理 R4-BLOCK 证明该候选等于真实 P 集，当且仅当：

1. \(k\) 为奇数；
2. \(k>0\) 为偶数且 \(r=0\)；
3. \(k=0\) 且 \(2c\ge a\)。

条件 A 对上述全部 \(a,c\) 统一成立。条件 B 在奇商和正偶商整除情形由连续区间的无缝链接证明，在小跨度半覆盖情形由显式并集

\[
\mathcal H\cup(c+\mathcal H)=[0,R-1]
\]

证明，其中 \(\mathcal H=B_0\cup(B_0+a)\)。奇数行最后一个耦合覆盖带来自前一偶数行无限尾部，偶数行尾部 N 则由水平行动处理；证明已分别核对，没有混用两种覆盖。

## 3. 精确的模板失败边界

其余参数恰为

\[
k=0,\ 2c<a
\]

或

\[
k\ge2\text{ 为偶数},\ r>0.
\]

在所有这些情形，规范化位置

\[
(x,n)=(2c,2)
\]

都是候选 N、真实 P。因此模板失败不是“尚未找到合适 \(R\)”，而是统一候选形状的确漏点。

- 小跨度情形中，只有行动 \((c,1)\) 可用，其后继位于第一行有限 P 集之外。
- 正偶商非整除情形中，两个耦合后继均为 N；水平后继又可经 \((c+a,1)\) 到达 \((c-2a,1)\in B_0\)，故水平后继也是 N。

原坐标中的统一见证为 \((2c,2d)\)。该反例不表示真实 P 集非半线性，只排除当前双行模板。

## 4. 半线性证书与完整一阶理论

对全部有效参数，原坐标 P 集由以下四组线性集生成：

\[
L((u,\rho);(2a,0)),
\]

\[
L((b,d+\rho);(0,d)),
\]

\[
L((R+b,3d+\rho);(R,2d),(0,d)),
\]

\[
L((R+u,2d+\rho);(R,2d),(2a,0)),
\]

其中 \(0\le u<a\)、\(b\in B_0\)、\(0\le\rho<d\)。线性集总数为

\[
2d(|B_0|+a).
\]

因此 P 集具有统一有效半线性证书和可计算 Presburger 成员公式。合法迁移与制胜迁移也可写成 LIA 公式，故在已证参数区域上，胜负及制胜迁移的完整一阶理论可判定。坐标交换后的规则通过交换全部基点和周期得到同样结论。

不包含未证参数、Grundy 值或一般三移动规则的全类结论。

## 5. 与全输入归约的结合

对 \(V=H_a(c,d)\)，第二轮边界参数为

\[
A=c+a,\qquad B=d.
\]

有限竖直带 \(x<c+a\) 与水平带 \(y<d\) 可由全输入边界算法处理；内部区域由本轮斜向块公式处理，二者拼回第 4 节的全平面证书。

更重要的是，本轮给出了可复用的内部证书模式：有限初始块、斜向保留块、无限尾部以及对应的局部覆盖恒等式。后续若能以真实高窗口递推替换当前双行块序列，就仍可沿用第二轮的全输入接口。该接口目前已实例化，但高窗口替换尚未证明。

## 6. 机器验证与复跑

| 项目 | 数量 |
|---|---:|
| 有效固定实例 | 38 |
| 原坐标／坐标交换 | 33／5 |
| 全平面有效证书查询 | 76 |
| `unsat` | 76 |
| 每种表示的固定实例位置比较 | 76,456 |
| 线性集总数 | 836 |
| 模板外全局实例 | 8 |
| 模板外 A 为 `unsat`、B 为 `sat` | 8 |
| 人为变异证书全部被拒绝 | 4 |
| `unknown` | 0 |

另有 \(1\le a\le15\)、\(1\le c\le25\) 的规范化网格：263 个有效参数对完成 442,910 次位置比较，无不一致；112 个受阻参数对全部核验统一见证。

主日志与独立复跑日志逐字节一致：

```text
911820dc1f89d26610c0b584c36ee82caf153bcbaad04ad265db67915b95271d
```

第四轮开工前封存的 241 份历史输入无任何变化：

```text
ROOT_SHA256=7376e99720f993a1a3d3b9a79963f5f3a8ad06b02c45b11b0ebacd9e69ee2d7b
```

有限计算只承担实现互检和反例核验，不承担一般定理证明。

## 7. 成果分量评估

### 实质性进展

1. 把第三轮单位水平步公式推进到一般 \(a\)，确实处理了剩余类耦合，而不是坐标缩放后的重述。
2. 同时给出正面定理的精确参数范围和全部剩余参数的统一反例，避免无限试错同一模板。
3. 新公式仍具有显式有限半线性证书和完整一阶理论，不只是结果图描述。
4. 条件 A 的全参数统一证明与条件 B 的精确失效分离，为后续高窗口构造提供了清晰障碍面。

### 仍有的不足

1. 只解决 \(H_a(c,d)\) 的一个参数区域，未解决全部 \(a,c\)。
2. 证明核心仍是有限块与区间覆盖，理论深度不能等同于全类猜想。
3. 受阻区域已显示需要更高窗口，但本轮没有形成欧几里得型递归定理。
4. 尚无外部独立审稿或足以支持期刊分区的完整查新、论文组织与专家评价。

综合判断：本轮是有明确新定理和负面边界的实质性扩类，强于单纯增加样例；它可以成为后续论文的一部分核心方法，但还不足以宣布达到预期论文目标或补足全类局部 L3。

## 8. 后续建议与本轮终点

若获得新的轮次授权，优先研究受阻区域的真正高窗口更新，而不是继续调整 \(R\)：

- 先处理 \(k=0,2c<a\)，其统一见证最简单；
- 再处理 \(k\ge2\) 偶数、\(r>0\)，寻找商奇偶与余数驱动的窗口递归；
- 任何新窗口公式都必须重新证明 A／B，并与第二轮全输入接口拼接；
- 若高窗口尝试只有有限图案而没有一般证明，应登记障碍，不得把平移样例升级为定理。

本轮在第 4 轮停止，未启动第 5 轮。既有八个独立局部 L3 的计数保持为：

```text
4A、1B、2C、1D，共 8 个
```
