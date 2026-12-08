# 第十一轮实现与对抗验证

## 1. 验证对象与证据分层

本轮验证器只实现商偶数**静态层**证书。参数域为

\[
c\ge2,\qquad a=kc+r,\qquad k\ge2\text{ 为偶数},\qquad 0<r<c.
\]

实现对象为欧几里得分量几何、静态块

\[
F=\bigcup_{j=0}^{\lambda-1}F_j,
\]

周期 \(R=\lambda(2a+r)\)，以及由 \(cN\) 个单点基点线性集

\[
b+R\mathbb N\qquad(b\in F)
\]

组成的显式半线性证书。证据严格分为四层：

1. **人工一般证明**：R11-COMPONENT-COUNT、R11-PREVIOUS-COMPONENT-PHASE、静态 A／B 和末间隙 W3 覆盖全部合法参数；
2. **固定实例全平面 A／B**：在非负整数无限域查询候选 P→P 反例和候选 N 无 P 后继反例；
3. **有限三方比较**：显式线性集展开、直接模周期成员公式与精确一维动态规划互检；
4. **对抗变异**：故意错改周期、删除分量、删除零点或加入伪 P 点，确认全局查询确实能拒绝错误证书。

本轮没有生成或验证商偶数二维高窗口证书，因为 W1 尚未获得一般证明。下述 `PASS` 仅裁决静态证书实现、固定实例全局查询、有限网格和对抗测试，不授予二维全参数结论。

## 2. 证书编译与一致性断言

对每个合法 \((c,a)\)，验证器从头计算

\[
q_j=\left\lfloor\frac{jr}{c}\right\rfloor,\qquad
p_j=jr\bmod c,\qquad
b_j=2aj+cq_j,
\]

以及分量长度、相位截断和末间隙。每个分量分别生成，不把若干分量预先合并成难以审计的黑盒公式。

实现中逐项断言：

- \(q_\lambda=r'\)、\(p_\lambda=0\)，且 \(p_{\lambda-1}=c-r\)；
- 内部分量终点等于下一分量基点减 \(a\)；
- 最后分量终点为 \(R-a-c\)；
- 每个分量恰有 \(K=ck/2+r\) 个 P 点；
- 全部点排序后互不重复，且 \(|F|=cN\)；
- 最初 \(c\) 个 P 点恰为 \(0,1,\ldots,c-1\)。

固定实例与参数网格均从头执行这些断言。一般性不来自断言数量，而来自理论正文对同一恒等式的任意参数证明。

## 3. 固定实例全平面验证

正式静态固定实例共 32 个，覆盖：

- \(c=2,\ldots,12\)；
- 商值 \(k=2,4,6\)；
- 互素与非互素的 \((c,r)\)；
- 分量数 \(\lambda=2\) 的 gcd 缩约例，以及不缩约的多分量和多进位例。

结果如下：

| 项目 | 数量 |
|---|---:|
| 静态固定实例 | 32 |
| 全平面 A／B 查询 | 64 |
| `unsat` | 64 |
| 位置比较／每种表示 | 30,397 |
| 显式线性集总数 | 1,975 |
| `unknown` | 0 |

每个实例均满足：

```text
FINITE_LINEAR_SET_EXPANSION_EQUALS_EXACT_DP
FINITE_DIRECT_MODULAR_FORMULA_EQUALS_EXACT_DP
EVERY_COMPONENT_HAS_K_POINTS
STATIC_BLOCK_HAS_cN_POINTS
LINEAR_SET_COUNT_EQUALS_cN
GLOBAL_A_P_TO_P_COUNTEREXAMPLE_UNSAT
GLOBAL_B_N_WITHOUT_P_COUNTEREXAMPLE_UNSAT
```

单次 SMT 查询超时设置为 120,000 ms。主运行和复跑均未出现 `unknown`；没有把超时、异常或有限比较改写为 `unsat`。

## 4. 参数网格

网格覆盖：

- \(c=2,\ldots,12\)；
- \(k=2,4,6\)；
- 每个 \(c\) 的全部 \(r=1,\ldots,c-1\)。

参数值总数为

\[
3\sum_{c=2}^{12}(c-1)=198,
\]

每个商值各出现 66 次。网格结果如下：

| 项目 | 数量 |
|---|---:|
| 参数值 | 198 |
| 位置比较 | 369,015 |
| 分量等数断言 | 1,350 |
| \(\lambda<c\) 的 gcd 缩约参数值 | 63 |
| 不一致 | 0 |

每个参数值比较至少三个静态周期并附加边界余量，同时复核分量计数和 \(|F|=cN\)。这些检查能发现相位、进位、末间隙、周期和模成员公式的实现错误，但仍是有限证据，不能代替任意 \(c,k,r\) 的人工证明，更不能补足 W1。

## 5. 对抗变异

四个变异均被至少一个全局反例查询拒绝：

| 变异 | 有限差异数 | 全局拒绝见证 |
|---|---:|---|
| 错改静态周期 \(R\) | 128 | B `sat`，\(x=1178\) |
| 删除第二个欧几里得分量 | 28 | B `sat`，\(x=289\) |
| 删除零 P 点 | 5 | B `sat`，\(x=0\) |
| 加入有 P 后继的伪 P 点 \(x=a\) | 1 | A `sat`，起点 \(x=12\)，后继偏移 \(u=0\) |

变异日志保留有限差异、全部查询状态及 `sat` 模型。它们是对抗性测试中的有意反例，不是正式真实实例失败，也没有被删除或改写成布尔答案。

## 6. 独立复跑与历史输入保护

另一进程从头执行同一验证器，主日志与复跑日志逐字节一致：

```text
MAIN_AND_RERUN_LOG_SHA256=6d85e3ade5cece20f31d0eccaebb558ef17a8deaea4be240ba4ab7b7aea00822
RERUN_BYTE_IDENTICAL=true
STATIC_FIXED_GLOBAL_UNSAT=64/64
GRID_PARAMETER_VALUES=198
MUTANTS_REJECTED=4
UNKNOWN_COUNT=0
STATUS=PASS
```

第十一轮开始前在组合对策论分支根目录冻结 303 份既有持久文件，排除 `__pycache__` 与 `.pyc` 易失缓存。复跑后按基线的相对路径、字节数和 SHA-256 逐项复核，并重算数据行拼接散列：

```text
INPUT_FILES_EXPECTED=303
INPUT_FILES_FOUND=303
INPUT_FILES_MISSING=0
INPUT_FILES_CHANGED=0
INPUT_ROOT_SHA256=814391b04d26e5fb3621477735a0ae263b024ccb38566c05178c0d46e1d9bc67
ROUND_10_FORMAL_ARTIFACTS_EXPECTED=8
ROUND_10_FORMAL_ARTIFACTS_UNCHANGED=8
STATUS=PASS
```

第十一轮新增文件没有回写历史基线。这里的“独立复跑”仅指另一进程从头执行同一验证器并比较完整日志，不冒充外部独立审稿、第三方证明助手形式化或独立数学复证。

## 7. 范围审计

主日志、复跑日志和完成报告保持：

```text
EVEN_QUOTIENT_STATIC_ALL_C_PROVED_BY_MANUAL_INDUCTION=true
STATIC_LAYER_ALL_PARAMETERS_PROVED_WITH_PRIOR_RESULTS=true
EVEN_W1_GENERAL_PROOF=false
EVEN_W2_GENERAL_PROOF=true
EVEN_W3_GENERAL_PROOF=true
EVEN_QUOTIENT_2D_ALL_PARAMETERS_PROVED=false
GENERAL_H_A_C_D_PARAMETERS_PROVED=false
GENERAL_SEMILINEARITY_PROVED=false
FULL_CLASS_LOCAL_L3_AWARDED=false
COMPLETED_LOCAL_L3_COUNT=8
ROUND_12_STARTED=false
```

本轮实现结论是：商偶数静态证书的全参数数学证明与实现检查相互一致；商偶数二维高窗口仍只有 W2、W3 和第零行、第一奇数行，W1 仍未解决。没有修改历史轮次结论，没有宣称外部独立审稿、系统查新、原创性优先权或论文投稿完备。
