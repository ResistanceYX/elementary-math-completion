# 第十三轮实现与对抗验证

## 1. 验证对象与证据分层

本轮验证器实现反向偶商非整除区域的二维高窗口证书。参数域为

\[
a\ge2,\qquad c=Ka+r,\qquad K\ge2\text{ 为偶数},\qquad0<r<a,
\]

并覆盖任意 \(d\ge1\) 的显式证书构造及坐标交换族。实现对象包括：

- 第十一轮以小参数 \(a\)、大参数 \(c\) 生成的静态块 \(F\)；
- 完整欧几里得分量前缀 \(C_m\) 和整分量包 \(D_m=F_m\)；
- 分量带几何 \(s_m,L_m,B_m\)、长度 \(c\) 的前置 N 间隙和严格小于 \(2c\) 的分量长度；
- 由 \(C_m\) 计算的选择器剩余类 \(U_m\)；
- 基础行 \(S_0=\mathcal E_a\)、\(S_{2m+1}=C_{m+1}\) 与 \(S_{2m}=C_m\cup T_m\)；
- 永久旧块、当前有限点和模 \(2a\) 尾部组成的显式半线性证书。

证据严格分层：

1. **人工一般证明**：R13-FIRST-ODD-ROW、R13-REVERSED-SELECTOR、R13-COMPONENT-ROW-INDUCTION 与 R6-WINDOW-CLOSURE 覆盖全部合法参数；
2. **固定实例全平面 A／B**：在非负整数无限域排除候选 P→P 和候选 N 无 P 后继的反例；
3. **有限三方比较**：显式线性集展开、直接成员公式和精确二维动态规划互检；
4. **有限参数网格**：复核首行、选择器、整分量包和二维编译器，不从有限样本推出一般定理；
5. **对抗变异**：故意错改斜率、删除永久块、删除选择器剩余类或加入伪 P 点，检查全局查询确实能够拒绝错误证书。

下文 `PASS` 只裁决上述实现检查已经通过。数学一般性来自理论正文，不来自实例数、网格大小或求解器输出。

## 2. 证书编译与内部一致性断言

对每个合法 \((a,c)\)，验证器从头计算欧几里得分量、静态块和全部完整分量前缀。对 \(1\le m<\lambda\)，`packet_data` 断言：

- \(D_m\) 恰为第 \(m\) 个完整欧几里得分量，且 \(C_{m+1}=C_m\cup D_m\)；
- \(D_m\) 首点为 \(s_m=b_m\)，末点为 \(L_m=s_m+\ell_m-1\)；
- \(\ell_m\le c+a<2c\)，且 \(L_m\ge s_m+c-1\)；
- \([s_m-c,s_m)\) 和 \((L_m,B_m)\) 都没有静态 P 点，其中 \(B_m=s_m+a+c\)；
- 若存在下一分量，则 \(b_{m+1}=s_m+\ell_m+c>B_m\)。

选择器由

\[
\varepsilon_m(u)=
\neg C_m(s_m+u-a-c)\wedge
\bigl(s_m+u<a\vee\neg C_m(s_m+u-a)\bigr)
\]

直接计算。前半周期取 \(\varepsilon_m(u)=1\) 的剩余类，后半周期取其布尔补；实现断言 \(|U_m|=a\)。这里使用 \(C_m\)，不能与第十二轮的 \(C_{m-1}\) 包前缀混用。

显式证书逐项生成永久旧块、当前有限点和尾部线性集，并断言线性集总数为

\[
\boxed{d\lambda(2aN+M\lambda+a).}
\]

有限比较同时检查证书展开和直接公式与精确动态规划相同，避免只验证其中一种表示。

## 3. SMT 编码与预检事件

### 3.1 正式编码

最终实现沿用第十二轮已经修正的查询极性分离，并按本轮的 \(H=2\lambda\) 和整分量前缀重新生成公式：

- **A 查询**：候选只以肯定形式出现，使用非负商变量的线性集表达。窗口相位写为
  \[
  y=d(Hq+row)+\rho,
  \]
  永久块写为 \(x=jR+b\)、\(j<q\)，当前有限点写为 \(x=qR+b\)，尾部写为
  \[
  x=qR+s_m+2at+u.
  \]
  所有辅助变量只处于整个 SAT 查询的顶层存在语义中，不放入否定式。
- **B 查询**：使用不含辅助自由变量的成员公式。令 \(W=dH\)，以
  \[
  q=\left\lfloor y/W\right\rfloor,\qquad y\bmod W=d\,row+\rho
  \]
  合并垂直相位。对全部 \(W\) 个源相位分别求解；源相位固定后，每个合法后继的相位由移动量唯一确定。只有全部相位查询均为 `unsat`，顶层 B 才记为 `unsat`。转置族的垂直步长取实际移动的 \(x\) 分量，不与 \(y\) 分量混用。

每个相位查询使用 120,000 ms 超时上限。日志分别记录顶层 A／B 状态和 B 的相位查询总数，不把相位拆分冒充实例数或一般证明。

### 3.2 保留的运行诊断

第一次固定实例预检在导入阶段发现 `ModuleNotFoundError: No module named 'z3'`。当时没有执行任何求解查询，也没有生成通过日志。恢复 `z3-solver` 依赖后，从头重跑预检并通过；该环境事件不被解释为数学结果。

正式主验证的第一次启动又在 Python 导入阶段遇到一次 `BlockingIOError: [Errno 11] Resource temporarily unavailable`，发生在读取验证目录时，同样没有执行查询或写出正式日志。原命令随后从头重试并成功。该 I/O 中断不被记为文件变化、求解器 `unknown` 或数学失败。

本轮正式主运行和完整复跑没有 SMT 超时，`unknown=0`。没有通过删除反例、放宽断言或改写求解状态获得通过。

## 4. 固定实例与全平面验证

正式固定二维实例共 28 个：

- 原坐标实例 24 个、坐标交换实例 4 个；
- \(d=1\) 实例 21 个、\(d=2\) 实例 7 个；
- 商值 \(K=2,4,6\) 分别出现 20、7、1 次；
- 8 个实例具有 \(\lambda<a\) 的 gcd 缩约；
- 固定实例中的基础窗口合计包含 107 个欧几里得分量。

每个实例均在包含多个完整窗口周期和边界余量的有限盒中作三种表示的精确比较，并执行全平面 A／B。结果为：

| 项目 | 数量 |
|---|---:|
| 二维固定实例 | 28 |
| 顶层全平面 A／B 查询 | 56 |
| 顶层 `unsat` | 56 |
| B 相位查询 | 260 |
| B 相位 `unsat` | 260 |
| 位置比较／每种表示 | 638,620 |
| 显式线性集总数 | 17,989 |
| 静态固定实例 | 12 |
| 静态全平面 A／B `unsat` | 24 |
| 正式主运行与复跑 `unknown` | 0 |

每个二维实例均满足：

```text
FINITE_LINEAR_SET_EXPANSION_EQUALS_EXACT_2D_DP
FINITE_DIRECT_FORMULA_EQUALS_EXACT_2D_DP
LINEAR_SET_COUNT_EQUALS_d_LAMBDA_TIMES_2aN_PLUS_M_LAMBDA_PLUS_a
GLOBAL_A_P_TO_P_COUNTEREXAMPLE_UNSAT
GLOBAL_B_N_WITHOUT_P_COUNTEREXAMPLE_UNSAT
EVERY_B_PHASE_SUBQUERY_UNSAT
```

这些全局查询是对固定参数无限非负整数域的有限排除证书；任意参数的一般定理仍由人工窗口归纳证明。

## 5. 参数网格与对抗变异

### 5.1 首行、整分量包与选择器网格

网格覆盖 \(a=2,\ldots,12\)、\(K=2,4,6\) 以及每个 \(a\) 的全部 \(r=1,\ldots,a-1\)，共

\[
3\sum_{a=2}^{12}(a-1)=198
\]

个参数值。每个商值各出现 66 次，其中 63 个参数值发生 gcd 缩约。结果为：

| 项目 | 数量 |
|---|---:|
| 参数值 | 198 |
| 第一奇数行检查 | 198 |
| 正偶数行检查 | 1,152 |
| 完整分量包检查 | 1,152 |
| 行位置比较 | 1,184,868 |
| 选择器大小断言 | 1,152 |
| 不一致 | 0 |

每个参数值先从 \(\mathcal E_a\) 独立执行一次真实行递推并比较 \(C_1\)。随后对每一正偶数行，从 \(C_m\) 独立执行两次真实行递推，分别比较偶数行选择器公式和下一奇数行 \(C_{m+1}\)。这与理论正文的 W1 使用同一递推，但网格本身仍只是有限实现证据。

### 5.2 二维网格

二维网格覆盖 \(a=2,\ldots,7\)、\(K=2,4\)、全部合法 \(r\)，并固定规范化 \(d=1\)。共 42 个参数值、723,408 个位置比较，涉及 41,088 个显式线性集计数；直接二维候选与精确动态规划的不一致数为 0。任意 \(d\) 的层间独立性和坐标交换由一般构造处理，不靠扩大网格推断。

### 5.3 对抗变异

四个有意错误证书均被至少一个全局反例查询拒绝：

| 变异 | 有限差异数 | 全局拒绝见证 |
|---|---:|---|
| 错改窗口水平斜率 \(R\mapsto R+1\) | 1,939 | B `sat`，\((x,y)=(392,3851)\) |
| 删除第零相位的永久旧块 | 90 | B `sat`，\((x,y)=(2,6)\) |
| 删除一个反向选择器剩余类 | 72 | B `sat`，\((x,y)=(31,3)\) |
| 加入有 P 后继的伪 P 点 \((a,0)\) | 1 | A `sat`，起点 \((5,0)\)，后继 \((0,0)\) |

第三个变异专门针对本轮反向整分量选择器尾部。所有 `sat` 模型均保留在日志中；它们是对抗测试中的预期反例，不是正式真实实例失败。

## 6. 独立复跑与历史输入保护

另一进程从头执行同一完整验证器，包含全部固定实例、静态实例、四个变异和两组网格。主日志与复跑日志逐字节一致：

```text
MAIN_AND_RERUN_LOG_SHA256=d1459d345073405248655413bc1a5e4844b0c4a48b248100e3394bda193a46f6
RERUN_BYTE_IDENTICAL=true
TRUE_2D_GLOBAL_UNSAT=56/56
TRUE_2D_B_PHASE_UNSAT=260/260
STATIC_FIXED_GLOBAL_UNSAT=24/24
BASE_GRID_PARAMETER_VALUES=198
BASE_GRID_FIRST_ODD_ROWS=198
BASE_GRID_POSITIVE_EVEN_ROWS=1152
TWO_D_GRID_PARAMETER_VALUES=42
MUTANTS_REJECTED=4
UNKNOWN_COUNT=0
STATUS=PASS
```

第十三轮开始前在组合对策论分支根目录冻结 321 份既有持久文件，排除 `__pycache__` 与 `.pyc` 易失缓存。复跑后按基线的相对路径、字节数和 SHA-256 逐项复核，并重算数据行拼接散列：

```text
INPUT_FILES_EXPECTED=321
INPUT_FILES_FOUND=321
INPUT_FILES_MISSING=0
INPUT_FILES_CHANGED=0
INPUT_ROOT_SHA256=740f1c4574dc7f8d47c4d0712fc47951a85bf76c85e34204d4f882f433abed43
ROUND_12_FORMAL_ARTIFACTS_EXPECTED=8
ROUND_12_FORMAL_ARTIFACTS_UNCHANGED=8
ROUND_12_ARTIFACT_SET_SHA256=a656f5eb9295e0f7e68ccf53008f4d0f2ebdeae227e05b820261a73bae57a6af
STATUS=PASS
```

第十三轮新增文件没有回写历史基线。“独立复跑”仅指另一进程从头执行同一验证器并比较完整日志，不冒充外部独立审稿、第三方证明助手形式化或独立数学复证。

## 7. 范围审计

主日志、复跑日志和完成报告保持：

```text
REVERSED_W1_GENERAL_PROOF=PROVED
REVERSED_W2_GENERAL_PROOF=PROVED
REVERSED_W3_GENERAL_PROOF=PROVED
REVERSED_EVEN_NONDIVIDING_REGION=PROVED
GENERAL_H_A_C_D_PARAMETERS=PROVED
H_FAMILY_COORDINATE_TRANSPOSES=PROVED
GENERAL_TWO_DIMENSIONAL_THREE_VECTOR_SEMILINEARITY=NOT_PROVED
GENERAL_T1_UNIFORM_ALL_THREE_VECTOR_INPUTS=NOT_PROVED
H_FAMILY_SCOPED_LOCAL_L3_AWARDED=true
H_FAMILY_SCOPED_L3_CODE=L3-A-2D3V-H
FULL_CLASS_LOCAL_L3_AWARDED=false
COMPLETED_LOCAL_L3_COUNT=9
ROUND_14_STARTED=false
```

本轮实现结论是：反向偶商非整除区域的 W1 与二维窗口证书的全参数数学证明和实现检查相互一致；结合第四轮与第十二轮，特殊和结构族 \(H_a(c,d)\) 已覆盖全部正整数参数及坐标交换。形式规格 T3 第 3 项明确接受这种具有全输入一般证明的无限耦合族成果，因此授予 L3-A-2D3V-H 限定范围局部 L3，正式计数为 **5A、1B、2C、1D，共 9 个**。授级依据是一般定理，不是上述有限验证数量。

任意二维三移动向量集的主猜想 T1 仍未解决，全类局部 L3 不授予。没有修改历史轮次结论，没有宣称外部独立审稿、系统查新、原创性优先权或论文投稿完备，也没有自动启动第十四轮。
