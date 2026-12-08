# 第十四轮实现与对抗验证

## 1. 验证对象与证据分层

本轮验证器实现等对角族

\[
G(m,m)=\{(1,0),(0,1),(m,m)\},\qquad m\ge1
\]

的最小坐标剩余证书。\(m=1\) 直接编译第三轮 R3-O 的偶／偶坐标公式；\(m\ge2\) 编译

\[
L=2m+2,\qquad R_0=[0,m-1],\qquad R_1=[m+1,2m]
\]

以及候选条件

\[
\min(x,y)\bmod L\in R_{\delta(x,y)},
\]

其中 \(\delta=0\) 表示两坐标同奇偶，\(\delta=1\) 表示异奇偶。

证据严格分层：

1. **人工一般证明**：R14-RESIDUE-ARITHMETIC、R14-A、R14-B 覆盖全部 \(m\ge2\)，R3-O 覆盖 \(m=1\)；
2. **固定实例全平面 A／B**：在无限非负整数域排除候选 P→P 和候选 N 无 P 后继；
3. **有限三方比较**：线性集展开、直接剩余公式和精确二维动态规划互检；
4. **有限参数网格**：检查 \(m=1,\ldots,40\) 的编译结果及剩余算术断言，不从样本推出一般定理；
5. **对抗变异**：错改模数、删除剩余类、错误扩张剩余区间、加入伪 P 点，确认全局查询能拒绝错误证书。

`PASS` 只表示实现检查通过。定理域来自一般证明，不来自实例数量或求解器输出。

## 2. 证书编译与内部一致性断言

对每个 \(m\ge2\)，验证器构造 \(R_0,R_1\)，并以模 \(L\) 集合作独立断言：

\[
R_1=R_0+(m+1),
\]

\[
(R_0+m)\cap R_0=(R_1+m)\cap R_1=\varnothing,
\]

\[
(R_0-1)\cap R_1=(R_1-1)\cap R_0=\varnothing.
\]

这些断言对应人工证明中的对角 A 与轴 A 不相交条件；B 的一般覆盖仍在理论正文中按小／大最小坐标和剩余端点完整论证。

显式证书按 \(x\le y\) 与 \(y\le x\) 两锥生成。对 \(r\in R_0\)，分别使用基点 \((r,r)\) 和周期 \((L,L),(0,2)\) 或 \((2,0)\)；对 \(r\in R_1\)，使用基点 \((r,r+1)\) 或 \((r+1,r)\)。实现断言未变异证书恰含 \(4m\) 个线性集，\(m=1\) 则含一个线性集。

直接 SMT 公式不使用辅助自由变量。它按两锥和两种 \(\delta\) 析取坐标比较、模 \(2\) 差条件及最小坐标模 \(L\) 剩余，因此可以安全置于 A 的肯定位置和 B 的否定位置。每个查询使用 120,000 ms 超时上限，`sat`、`unsat`、`unknown` 分账保存。

## 3. 运行诊断与修正记录

第十四轮基线辅助脚本第一次调用在写入新基线之前以 `TypeError` 中止；分阶段诊断重跑后，第十三轮八项清单成果和 321 份历史输入均通过复核，随后成功冻结 330 份输入。该事件没有改动历史文件，也没有产生验证日志。

固定实例预检第一次启动在导入阶段发现 `ModuleNotFoundError: No module named 'z3'`。恢复 `z3-solver` 依赖后从头执行预检并通过。此前没有执行任何 SMT 查询，故不把该环境事件写成求解状态或数学结论。

代码审查还在正式预检前修正了两个诊断字段／断言：一处差集误写为 `actual-actual`，另一处坐标交换断言改为直接比较两侧候选成员。它们不影响数学公式，也未被用来删除任何反例。

正式主运行与独立复跑均无 SMT 超时，`unknown=0`。

## 4. 固定实例与全平面验证

正式固定参数为

\[
m=1,\ldots,16,20,24,31,32,48,63,64,100,
\]

共 24 个，覆盖 \(m=1\) 特例、连续小参数、奇偶参数和不缩约的大参数。每个实例均在包含多个模周期、坐标锥和对角边界的矩形中作三种表示的精确比较，并执行全平面 A／B。

| 项目 | 数量 |
|---|---:|
| 固定参数实例 | 24 |
| 顶层全平面 A／B 查询 | 48 |
| 顶层 `unsat` | 48 |
| 位置比较／每种表示 | 2,161,360 |
| 显式线性集总数 | 2,069 |
| 正式主运行与复跑 `unknown` | 0 |

每个实例均满足：

```text
FINITE_LINEAR_SET_EXPANSION_EQUALS_EXACT_2D_DP
FINITE_DIRECT_RESIDUE_FORMULA_EQUALS_EXACT_2D_DP
LINEAR_SET_COUNT_EQUALS_1_IF_M_1_ELSE_4M
COORDINATE_SWAP_INVARIANT
GLOBAL_A_P_TO_P_COUNTEREXAMPLE_UNSAT
GLOBAL_B_N_WITHOUT_P_COUNTEREXAMPLE_UNSAT
RESIDUE_ARITHMETIC_AUDIT_PASS
```

这些全局查询只认证固定 \(m\) 的候选；任意 \(m\) 的一般结论由 R14-A、R14-B 给出。

## 5. 参数网格与对抗变异

### 5.1 参数网格

网格覆盖 \(m=1,\ldots,40\)，其中一个 R3-O 特例和 39 个一般剩余公式参数。结果为：

| 项目 | 数量 |
|---|---:|
| 参数值 | 40 |
| 位置比较 | 2,049,512 |
| 线性集计数合计 | 3,277 |
| 剩余算术审计 | 40 |
| 不一致 | 0 |

网格只用于发现编译错误和边界遗漏，不参与把有限样本升级为全参数定理。

### 5.2 对抗变异

四个有意错误证书均被至少一个全局反例查询拒绝：

| 变异 | 有限差异数 | 全局拒绝见证 |
|---|---:|---|
| 模数由 \(L\) 错改为 \(L+2\) | 731 | B `sat`，\((x,y)=(9,13)\) |
| 删除同奇偶类型的一个剩余类 | 155 | B `sat`，\((x,y)=(26,2)\) |
| 错误把剩余 \(m\) 加入 \(R_0\) | 145 | A `sat`，起点 \((294,302)\)，后继 \((290,298)\) |
| 加入伪 P 点 \((m,m)\) | 1 | A `sat`，起点 \((4,4)\)，后继 \((0,0)\) |

所有 `sat` 模型均保留在日志中；它们是对抗测试的预期反例，不是正式真实实例失败。

## 6. 独立复跑与历史输入保护

另一进程从头执行同一完整验证器，包含全部固定实例、四个变异和参数网格。主日志与复跑日志逐字节一致：

```text
MAIN_AND_RERUN_LOG_SHA256=bd459f17e4ffe1a91590cdbefe620b05e6f76b8776b10fc41160dbc76178430d
RERUN_BYTE_IDENTICAL=true
TRUE_GLOBAL_UNSAT=48/48
GRID_PARAMETER_VALUES=40
GRID_POSITION_COMPARISONS=2049512
MUTANTS_REJECTED=4
UNKNOWN_COUNT=0
STATUS=PASS
```

第十四轮开始前冻结 330 份既有持久文件，排除 `__pycache__` 与 `.pyc`。复跑后按相对路径、字节数和 SHA-256 逐项复核：

```text
INPUT_FILES_EXPECTED=330
INPUT_FILES_FOUND=330
INPUT_FILES_MISSING=0
INPUT_FILES_CHANGED=0
INPUT_ROOT_SHA256=dcaf04b9611fc6e9948753a90f31fd6470e94c83caf3eca384dd6dd0c4695c19
ROUND_13_FORMAL_ARTIFACTS_EXPECTED=8
ROUND_13_FORMAL_ARTIFACTS_UNCHANGED=8
ROUND_13_ARTIFACT_SET_SHA256=7315b472087cc52f00fd3d107e7588b0a3260b8c89d9ecaea34314a23ebef4f5
STATUS=PASS
```

独立复跑仅指另一进程执行同一验证器，不冒充外部独立审稿、第三方形式化或独立数学复证。

## 7. 范围审计

```text
EQUAL_DIAGONAL_G_M_M_ALL_POSITIVE_M=PROVED
EQUAL_DIAGONAL_EVEN_SUM_SEMILINEAR_CERTIFICATE=PROVED
EQUAL_DIAGONAL_COMPLETE_FIRST_ORDER_OUTCOME_THEORY=PROVED
GENERAL_EVEN_SUM_G_K_L_WITH_K_NE_L=NOT_PROVED
GENERAL_TWO_DIMENSIONAL_THREE_VECTOR_SEMILINEARITY=NOT_PROVED
GENERAL_T1_UNIFORM_ALL_THREE_VECTOR_INPUTS=NOT_PROVED
NEW_LOCAL_L3_AWARDED=false
COMPLETED_LOCAL_L3_COUNT=9
ROUND_15_STARTED=false
```

本轮完成的是等对角一参数无限族，不是非等对角偶和族或任意三向量集通解。没有把新增对称子族自动升格为独立局部 L3，没有宣称外部查新、原创性优先权、外部独立审稿或论文投稿完备，也没有启动第十五轮。
