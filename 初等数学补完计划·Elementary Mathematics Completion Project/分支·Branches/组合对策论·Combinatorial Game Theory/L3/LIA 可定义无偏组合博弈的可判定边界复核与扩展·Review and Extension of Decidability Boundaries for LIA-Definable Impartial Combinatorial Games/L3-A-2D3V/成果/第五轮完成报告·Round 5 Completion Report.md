# L3-A-2D3V 第五轮完成报告

## 1. 轮次裁决

```text
ROUND_5_COMPLETE
UNIT_COUPLING_SPAN_ALL_PARAMETERS_PROVED
ARBITRARILY_HIGH_WINDOW_FORMULA_PROVED
STATIC_ONE_DIMENSIONAL_BLOCK_THEOREM_PROVED
ROUND_4_OBSTRUCTION_INFINITE_SLICE_RESOLVED
EXPLICIT_SEMILINEAR_CERTIFICATES_PROVED
COMPLETE_FIRST_ORDER_THEORIES_ON_PROVED_FAMILY_DECIDABLE
ALL_INPUT_REDUCTION_INTERFACE_EXTENDED_TO_HIGH_WINDOWS
FINITE_AND_GLOBAL_CERTIFICATE_VALIDATION_PASS
FOUR_LEGACY_OBSTRUCTIONS_REPAIRED
FOUR_MUTANTS_REJECTED
INDEPENDENT_RERUN_BYTE_IDENTICAL
INPUT_FILES_UNCHANGED_250
GENERAL_H_A_PARAMETERS_UNPROVED
GENERAL_SEMILINEARITY_UNPROVED
FULL_CLASS_LOCAL_L3_NOT_AWARDED
COMPLETED_LOCAL_L3_COUNT_UNCHANGED_AT_8
PAPER_NOT_CLAIMED_READY
ROUND_6_NOT_STARTED
```

本轮取得的是第四轮失败区域内的新全参数定理，而不是旧双行公式的重新打包。它证明：为处理剩余类耦合，确实可以使用随参数无界增长的窗口，并仍保持完全显式的半线性证书。

## 2. 主要定理：\(c=1\) 的全部参数

对

\[
H_a(1,d)=\{(a,0),(1,d),(a+1,d)\},\qquad a,d\ge1,
\]

令

\[
K=\left\lceil\frac a2\right\rceil,\qquad H=2K,\qquad R=2a+(a\bmod2),
\]

\[
F_s=\{0,2,\ldots,2s-2\},\qquad F=F_K,
\]

\[
G_m=F_m\cup[2m,a-1],\qquad
\mathcal E_a=\{x:\lfloor x/a\rfloor\text{ 为偶数}\}.
\]

基础窗口为

\[
S_{2m}=G_m\cup(2a+\mathcal E_a)\quad(0\le m<K),
\]

\[
S_{2m+1}=F_{m+1}\quad(0\le m<K).
\]

写 \(n=qH+r\)，\(0\le r<H\)，并令

\[
O_q=\bigcup_{j=0}^{q-1}(jR+F).
\]

真实规范化行 P 集为

\[
\boxed{Q_n=O_q\cup(qR+S_r)}.
\]

对 \(a\ge3\)，有 \(2c=2<a\)，所以这条无限切片全部位于第四轮双行模板的失败区。\(a=1,2\) 则分别与第三、四轮旧公式一致。

## 3. 证明的三个核心组件

### 3.1 一维静态块定理

一维减法游戏 \(\{1,a,a+1\}\) 的 P 集为

\[
\mathcal P_a=\bigcup_{j\ge0}(jR+F).
\]

证明使用两个恒等式：N 偏移在 \(a\) 以下由 \(1+F\) 覆盖，而在 \(a\) 以上有

\[
(a+F)\cup(a+1+F)=[a,R-1].
\]

三个减量行动的跨界后继均不属于 \(F\)。该定理使高窗口的旧区域可以直接按一维静态游戏封闭。

### 3.2 基础窗口递推

奇数行从 \(G_m\cup(2a+\mathcal E_a)\) 变为 \(F_{m+1}\)；偶数行从 \(F_l\) 变为 \(G_l\cup(2a+\mathcal E_a)\)。证明分别划分

\[
[0,a],\quad[a+1,2a],\quad[2a+1,\infty)
\]

或相应的有限块、空隙与无限尾部，逐步验证水平及两个耦合行动的 A／B。

### 3.3 跨界分离

从当前块 \(qR+z\) 跨界减量 \(1,a,a+1\) 后，偏移分别为

\[
R-1,\qquad a+\varepsilon+z,\qquad a+\varepsilon-1+z.
\]

它们均不可能是旧块中的偶数偏移 \(F\)。因此当前块的 P 不会通过行动进入永久旧块，基础窗口递推可以安全地平移到任意窗口编号。

这三部分合起来给出全部行、全部坐标的一般证明，而非平移图案的有限外推。

## 4. 半线性证书与一阶理论

原坐标证书由三类线性集组成：

1. 永久旧块
   \[
   L((b,d(H+r)+\rho);(R,dH),(0,dH));
   \]
2. 当前窗口有限点
   \[
   L((b,dr+\rho);(R,dH));
   \]
3. 当前窗口尾部
   \[
   L((s_r+u,dr+\rho);(R,dH),(2a,0)).
   \]

其中 \(b\) 分别取 \(F\) 或基础行有限集，\(0\le u<a\)，\(0\le\rho<d\)。

线性集总数为

\[
\boxed{d\bigl(2K^2+K+(2K-1)a\bigr)}.
\]

因此本族具有统一有效的 Presburger P 集公式、合法迁移和制胜迁移公式，其完整一阶胜负理论可判定。坐标交换族同样成立。

第二轮全输入边界归约在本族上取 \(A=a+1,B=d\)；本轮把其内部证书接口扩展到任意高度窗口与永久旧块。

## 5. 机器验证与复跑

| 项目 | 数量 |
|---|---:|
| 二维有效固定实例 | 24 |
| 原坐标／坐标交换 | 19／5 |
| 二维全平面查询 | 48 |
| 二维 `unsat` | 48 |
| 一维静态实例 | 15 |
| 一维全平面查询 | 30 |
| 一维 `unsat` | 30 |
| 旧模板漏点专项修复 | 4 |
| 变异证书全部被拒绝 | 4 |
| `unknown` | 0 |
| 每种二维表示的固定实例位置比较 | 91,154 |
| 二维线性集总数 | 2,338 |

规范化网格覆盖 \(a=1,\ldots,40\)，完成 1,038,080 次位置比较，无不一致。对 \(a=3,5,8,12\)，均确认第四轮候选漏掉 \((2,2)\)，而第五轮候选与精确递推把该点识别为 P。

主日志与独立复跑日志逐字节一致：

```text
04f542509b0eaad617e393a7374166986e668e73dd5a44698bb90f96fd6392b9
```

第五轮开工前封存的 250 份历史输入无任何变化：

```text
ROOT_SHA256=68a8a4b9304837c8c7320aaca1ea04b84616864f800e2e2a35fed9c60453ac63
```

## 6. 成果分量与不足

### 实质性进展

1. 解决了第四轮受阻区域中的一整条无限参数切片，而非增加有限样例。
2. 窗口高度 \(2\lceil a/2\rceil\) 无界，证明方法明显超出第三轮和第四轮的固定双行结构。
3. 找到了永久旧块与一维减法游戏之间的精确等价，为后续商—余数递归提供了可复用机制。
4. 仍保持有限显式证书和完整一阶理论，没有以“存在周期”替代可计算构造。

### 仍有的不足

1. 只解决 \(c=1\)，不能推出 \(c>1\) 的统一公式。
2. 正偶商非整除区域和小 \(c>1\) 区域仍未解决。
3. 一维静态公式可能是已知类型的简单结果，未取得系统查新前不能宣称优先权。
4. 尚无外部独立审稿；不能据此直接宣称已达到三区论文完整要求。

综合判断：本轮是实质性方法推进。任意高窗口、永久旧块和一维静态封闭三者的结合，比单纯扩大参数范围更有后续研究价值，但全类目标仍未完成。

## 7. 后续建议与本轮终点

若获得下一轮授权，优先考虑 \(c=2\) 的全参数公式，检验本轮机制能否扩展为真正的商—余数递归。必须重新识别静态一维游戏和窗口递推，不能直接把 \(F\) 替换为另一个有限集后沿用结论。

若后续只能得到有限高窗口图案，应保存具体窗口与反例，不得宣称一般欧几里得递归已经成立。

本轮在第 5 轮停止，未启动第 6 轮。既有独立局部 L3 计数仍为：

```text
4A、1B、2C、1D，共 8 个
```
