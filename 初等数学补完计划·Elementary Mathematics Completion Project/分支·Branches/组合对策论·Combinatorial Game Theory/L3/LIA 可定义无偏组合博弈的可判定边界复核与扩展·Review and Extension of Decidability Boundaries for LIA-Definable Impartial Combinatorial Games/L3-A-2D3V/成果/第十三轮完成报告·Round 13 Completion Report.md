# 第十三轮完成报告

## 1. 完成裁决

L3-A-2D3V 第十三轮已完成。第十二轮唯一剩余的反向偶商非整除区域已获得覆盖全部合法参数的一般证明：

\[
\boxed{
a\ge2,\qquad c=Ka+r,\qquad K\ge2\text{ 为偶数},\qquad0<r<a.
}
\]

对该区域及任意 \(d\ge1\)、坐标交换族，P 位置集具有可有效生成的显式半线性证书，固定参数后的完整一阶胜负与制胜迁移理论可判定。结合第四轮和第十二轮，进一步得到：

\[
\boxed{\text{全部正整数参数 }a,c,d\text{ 的 }H_a(c,d)\text{ 及其坐标交换族均已闭合。}}
\]

形式规格 T3 第 3 项明确接受“明确的无限耦合规则族＋有效半线性证书＋全部合法输入的一般证明”作为替代核心成果。因此本轮正式授予：

> **L3-A-2D3V-H：和结构耦合族 \(H_a(c,d)\) 的有效半线性 P 证书与完整一阶胜负理论。**

这是一项限定范围局部 L3，不是任意三向量集全类成果。正式计数改为 **5A、1B、2C、1D，共 9 个**。

任意二维三移动非负向量集的主猜想 T1 仍未证明，全类局部 L3 不授予。正式状态为：

```text
ROUND_13_COMPLETE=true
REVERSED_W1_GENERAL_PROOF=PROVED
REVERSED_W2_GENERAL_PROOF=PROVED
REVERSED_W3_GENERAL_PROOF=PROVED
REVERSED_EVEN_NONDIVIDING_REGION=PROVED
GENERAL_H_A_C_D_PARAMETERS=PROVED
H_FAMILY_COORDINATE_TRANSPOSES=PROVED
H_FAMILY_SCOPED_LOCAL_L3_AWARDED=true
H_FAMILY_SCOPED_L3_CODE=L3-A-2D3V-H
GENERAL_TWO_DIMENSIONAL_THREE_VECTOR_SEMILINEARITY=NOT_PROVED
GENERAL_T1_UNIFORM_ALL_THREE_VECTOR_INPUTS=NOT_PROVED
FULL_CLASS_LOCAL_L3_AWARDED=false
COMPLETED_LOCAL_L3_COUNT=9
ROUND_14_STARTED=false
```

## 2. 本轮核心数学成果

### 2.1 反向静态参数化与整分量计数包

原始二维游戏为

\[
H_a(c,d)=\{(a,0),(c,d),(a+c,d)\}.
\]

静态减法集关于两个参数对称，所以第十一轮静态公式可以直接以小参数 \(a\)、大参数 \(c\) 使用：

\[
g=\gcd(a,r),\qquad\lambda=a/g,\qquad r'=r/g,
\]

\[
N=K\lambda/2+r',\qquad R=\lambda(2c+r),\qquad M=aK/2+r.
\]

静态块分成 \(\lambda\) 个欧几里得分量 \(F_0,\ldots,F_{\lambda-1}\)，每个恰有 \(M\) 点，\(|F|=aN\)，且真实静态 P 集为 \(F+R\mathbb N\)。但二维递推不能据此静默交换参数。

本轮不再按固定点数切包，而定义完整分量前缀

\[
C_m=\bigcup_{j=0}^{m-1}F_j,\qquad0\le m\le\lambda.
\]

对 \(1\le m<\lambda\)，令

\[
D_m=F_m,\qquad s_m=b_m,\qquad L_m=s_m+\ell_m-1,
\qquad B_m=s_m+a+c.
\]

R13-COMPONENT-BAND-GEOMETRY 证明：

1. 当前分量前有长度 \(c\) 的静态 N 间隙；
2. \(\ell_m\le c+a<2c\)，且 \(L_m\ge s_m+c-1\)；
3. \((L_m,B_m)\) 无静态 P 点，下一分量若存在，其首点严格大于 \(B_m\)。

其中 \(\ell_m<2c\) 是本轮简化证明的关键：它直接排除了第十二轮最困难的当前包内 \(2c\)-链。

### 2.2 第一奇数行

令 \(\mathcal E_a\) 为长度为 \(a\) 的交替 P／N 行。R13-FIRST-ODD-ROW 证明

\[
\mathcal T(\mathcal E_a)=C_1=F_0=\mathcal E_a\cap[0,c).
\]

当 \(x<c\) 时，两个耦合前驱非法，递推化归为水平静态递推。当 \(c\le x<a+c\) 时，第零行前驱 \(x-c\) 已为 P。当 \(x\ge a+c\) 时，两个第零行耦合前驱可写成 \(y,y+a\)，由

\[
\mathcal E_a(y+a)=\neg\mathcal E_a(y)
\]

知至少一个为 P，所以当前点为 N。

### 2.3 反向选择器

固定 \(1\le m<\lambda\)，令 \(C=C_m\)、\(s=s_m\)。对 \(0\le u<a\)，定义

\[
\varepsilon_m(u)=
\neg C(s+u-a-c)\wedge
\bigl(s+u<a\vee\neg C(s+u-a)\bigr),
\]

\[
U_m=\{u:0\le u<a,\ \varepsilon_m(u)=1\}
\cup\{u+a:0\le u<a,\ \varepsilon_m(u)=0\},
\]

以及

\[
T_m=\{x\ge s:(x-s)\bmod2a\in U_m\},\qquad E=C\cup T_m.
\]

R13-REVERSED-SELECTOR 证明

\[
\mathcal T(C)=E,
\]

且在 \(x<s\) 上 \(E\) 与静态 P 集一致；对任意 \(z\ge s\)，

\[
E(z+a)=\neg E(z).
\]

对 \(s\le z<s+a\)，真实偶数行与静态递推的唯一可能差异被精确识别为

\[
\mathcal P(z-c)=1,\qquad\mathcal P(z)=0,\qquad E(z)=1.
\]

选择器由有限前缀直接计算，后半周期是前半周期的布尔补，不假设尾部连续。

### 2.4 奇数行整分量归纳

R13-COMPONENT-ROW-INDUCTION 证明

\[
\mathcal T(C_m\cup T_m)=C_{m+1}.
\]

证明对坐标作强归纳：

1. \(0\le x<s_m\)：化归静态递推；
2. \(s_m\le x<B_m\)：比较真实奇数行、静态 P 集和选择器，得到 \(O(x)\Rightarrow\mathcal P(x)\)，并识别唯一可能的差异；
3. 当前完整分量：若出现差异，则 \(x-2c\ge s_m\)，但 \(x\le L_m<s_m+2c\)，矛盾；
4. \(L_m<x<B_m\)：带内没有静态 P 点，由基本比较知当前点也为 N；
5. \(x\ge B_m\)：两个耦合前驱写成 \(y,y+a\)，由尾部互补性知至少一个为 P。

因此每两行恰揭示一个完整欧几里得分量，而不是任意切断静态点列。

### 2.5 基础窗口与显式证书

基础行取为

\[
S_0=\mathcal E_a,
\]

\[
S_{2m+1}=C_{m+1}\quad(0\le m<\lambda),
\qquad
S_{2m}=C_m\cup T_m\quad(1\le m<\lambda).
\]

于是

\[
S_{2\lambda-1}=C_\lambda=F,
\]

窗口高度为 \(H=2\lambda\)。结合第十一轮静态 W2 与末间隙 W3，应用 R6-WINDOW-CLOSURE，得到规范化全部真实行

\[
Q_n=O_q\cup(qR+S_r),\qquad n=qH+r,\quad0\le r<H.
\]

恢复 \(y=dn+\rho\) 后，不同 \(\rho\) 层互不耦合，故任意 \(d\ge1\) 成立；同步交换坐标、基点、周期和行动即得坐标交换族。

显式线性集总数为

\[
\boxed{d\lambda(2aN+M\lambda+a).}
\]

固定参数后，所有有限集与模常数均可有效生成，P 集成员、合法迁移和制胜迁移都可写为无量词 Presburger 公式。

### 2.6 H 族全参数拼接

全部 \(H_a(c,d)\) 的覆盖无遗漏：

1. \(c\le a\)：第十二轮 R12-HORIZONTAL-MAJOR-HEMISPHERE；
2. \(c>a\) 且奇商：第四轮；
3. \(c>a\) 且整除：第四轮按商奇偶分别覆盖；
4. \(c=Ka+r\)、\(K\ge2\) 为偶数、\(0<r<a\)：本轮。

坐标交换只产生转置规则，没有被用来静默交换同一朝向的 \(a,c\)。

## 3. 实现、对抗验证与独立复跑

正式结果如下：

| 项目 | 结果 |
|---|---:|
| 二维固定实例 | 28 |
| 顶层全平面 A／B `unsat` | 56／56 |
| B 相位查询 `unsat` | 260／260 |
| 固定实例位置比较／每种表示 | 638,620 |
| 显式线性集总数 | 17,989 |
| 静态固定实例全平面 A／B `unsat` | 24／24 |
| 基础网格参数值 | 198 |
| 第一奇数行检查 | 198 |
| 正偶数行检查 | 1,152 |
| 完整分量包检查 | 1,152 |
| 基础网格行位置比较 | 1,184,868 |
| 二维网格参数值 | 42 |
| 二维网格位置比较 | 723,408 |
| 对抗变异拒绝 | 4／4 |
| 正式主运行与复跑 `unknown` | 0 |

固定实例覆盖原坐标与转置、\(d=1,2\)、gcd 缩约与不缩约、\(K=2,4,6\)。四个变异分别错改窗口斜率、删除永久旧块、删除反向选择器剩余类和加入伪 P 点，均被全局反例拒绝，模型保留在正式日志中。

第一次预检在导入阶段发现 Z3 依赖缺失，尚未执行查询；恢复依赖后从头预检通过。正式主验证第一次启动还遇到一次目录读取 `BlockingIOError`，同样未执行查询或写出通过日志，随后从头重试成功。两次事件均未被改写为数学结果或求解器状态。正式主运行与复跑没有 SMT 超时。

另一进程从头完整复跑后，主日志与复跑日志逐字节一致：

```text
MAIN_AND_RERUN_LOG_SHA256=d1459d345073405248655413bc1a5e4844b0c4a48b248100e3394bda193a46f6
RERUN_BYTE_IDENTICAL=true
STATUS=PASS
```

历史输入保护结果：

```text
ROUND_13_INPUT_FILES_EXPECTED=321
ROUND_13_INPUT_FILES_FOUND=321
ROUND_13_INPUT_FILES_MISSING=0
ROUND_13_INPUT_FILES_CHANGED=0
ROUND_13_INPUT_ROOT_SHA256=740f1c4574dc7f8d47c4d0712fc47951a85bf76c85e34204d4f882f433abed43
ROUND_12_FORMAL_ARTIFACTS_UNCHANGED=8/8
ROUND_12_ARTIFACT_SET_SHA256=a656f5eb9295e0f7e68ccf53008f4d0f2ebdeae227e05b820261a73bae57a6af
```

这里的独立复跑不冒充外部独立审稿、第三方形式化或独立数学复证；有限网格也不升级为一般证明。

## 4. 限定范围局部 L3 授级理由

本轮授级不是根据实例数量、文件数量或求解器输出，而是根据以下已经闭合的形式对象与一般证明：

1. **明确论域**：全部正整数 \(a,c,d\) 的和结构耦合族
   \[
   H_a(c,d)=\{(a,0),(c,d),(a+c,d)\}
   \]
   及其坐标交换；
2. **有效证书**：存在按参数生成有限线性集并集的统一构造，本轮给出反向偶商区域的显式计数公式；
3. **全输入一般证明**：第四轮、第十二轮和本轮的参数拼接覆盖上述整个论域；
4. **一阶闭包**：固定参数后的胜负、合法迁移和制胜迁移均为 Presburger 可定义，完整一阶理论可判定；
5. **事先存在的替代成果标准**：形式规格 T3 第 3 项在本轮之前已经明确接受上述无限耦合族成果。

这与定义性扩张、短路径修复版或重新打包版不同：H 族是持续多轮研究的实质无限耦合对象，本轮解决的是其最后一个未被覆盖的无限参数区域。

据此，新增限定范围局部 L3 的代码为 **L3-A-2D3V-H**，正式总数为 **9**。但以下边界保持不变：

- 不授予任意二维三移动向量集的全类局部 L3；
- 不宣称一般 T1 或一般半线性猜想已解决；
- 不宣称 Grundy 函数、最长对局秩、任意移动数或任意维数闭合；
- 不宣称外部系统查新、原创性优先权、外部独立审稿或论文已达到三区投稿完备；
- 不把 H 族授级另算为一个新的独立研究方向。

## 5. 后续边界

第十四轮未授权、未启动。本轮已经形成 T3 允许的替代核心成果，因此不需要以增加实例、扩大网格或重复打包制造后续工作。

若以后另获授权继续原全类主猜想，研究对象必须是超出 \(H_a(c,d)\) 的合法三向量族，或对其严格障碍、反例和统一证书算法开展新工作；不得把本轮 H 族结论改写为任意三向量集结论。第 16 轮硬上限和逐轮明确授权要求继续有效。

## 6. 本轮正式成果

本轮新增九份持久文件，其中散列清单列出其余八项并排除自身：

1. 第十三轮输入文件散列基线；
2. 第十三轮反向偶商分量窗口与 H 族全参数闭合；
3. 第十三轮反向偶商窗口证书生成与一般证明验证器；
4. 第十三轮反向偶商窗口证书验证日志；
5. 第十三轮反向偶商窗口证书验证复跑日志；
6. 第十三轮实现与对抗验证；
7. 第十三轮复跑与输入不变性核验；
8. 第十三轮完成报告；
9. 第十三轮文件散列清单。

最终裁决：**第十三轮反向偶商非整除区域完成；全部 \(H_a(c,d)\) 及坐标交换族完成；新增 L3-A-2D3V-H 限定范围局部 L3，计数为 9；任意三向量集 T1 和全类局部 L3 仍未完成；第十四轮未启动。**
