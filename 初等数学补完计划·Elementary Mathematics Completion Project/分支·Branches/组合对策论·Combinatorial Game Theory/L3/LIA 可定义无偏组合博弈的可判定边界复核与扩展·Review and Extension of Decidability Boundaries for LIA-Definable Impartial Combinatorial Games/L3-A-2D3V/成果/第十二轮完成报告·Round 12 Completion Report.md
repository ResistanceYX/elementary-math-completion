# 第十二轮完成报告

## 1. 完成裁决

L3-A-2D3V 第十二轮已完成。第十一轮唯一剩余的商偶数 W1 已获得覆盖全部合法参数的一般证明，并与既有 W2、W3 合并为二维高窗口定理：

\[
\boxed{
\text{商偶数 W1、W2、W3 全部闭合；商偶数二维全参数及任意 }d\text{、坐标交换族闭合。}
}
\]

结合第四至六轮和第十轮，本轮进一步得到：

\[
\boxed{\text{所有 }c\le a\text{ 的 }H_a(c,d)\text{ 均有有效半线性 P 集和固定参数后的完整一阶胜负、制胜迁移理论。}}
\]

但一般 \(H_a(c,d)\) 尚未全部解决，任意二维三移动非负向量集的半线性猜想也未解决。因此不授予新的全类局部 L3，正式计数保持 **4A、1B、2C、1D，共 8 个**。

正式状态为：

```text
ROUND_12_COMPLETE=true
EVEN_W1_GENERAL_PROOF=PROVED
EVEN_W2_GENERAL_PROOF=PROVED
EVEN_W3_GENERAL_PROOF=PROVED
EVEN_QUOTIENT_2D_ALL_PARAMETERS=PROVED
HORIZONTAL_MAJOR_C_LE_A_ALL_PARAMETERS=PROVED_WITH_PRIOR_RESULTS
REVERSED_EVEN_NONDIVIDING_REGION=OPEN
GENERAL_H_A_C_D_PARAMETERS=NOT_PROVED
GENERAL_SEMILINEARITY=NOT_PROVED
FULL_CLASS_LOCAL_L3_AWARDED=false
COMPLETED_LOCAL_L3_COUNT=8
ROUND_13_STARTED=false
```

## 2. 本轮核心数学成果

### 2.1 计数包的二分类

固定

\[
c\ge2,\qquad a=kc+r,\qquad k\ge2\text{ 为偶数},\qquad0<r<c.
\]

沿用第十一轮的 \(F,R,N\)，把 \(F\) 的递增点列写成 \(f_0<\cdots<f_{cN-1}\)，定义

\[
C_m=\{f_0,\ldots,f_{c(m+1)-1}\},\qquad
D_m=C_m\setminus C_{m-1},\qquad
s_m=\min D_m.
\]

R12-COMPONENT-RUNS 证明：第 \(j\) 个欧几里得分量的首 P-run 长为 \(c-p_j\)，内部 run 长度均为 \(c\)，末 P-run 长为 \(p_{j+1}\)，最后分量的末 run 长为 \(c\)。分量之前的 P 点总数为

\[
jK=c\left(\frac{jk}{2}+q_j\right)+p_j.
\]

因此首 run 结束时累计点数恰为 \(c\) 的倍数，前一分量末 run 与下一分量首 run 也互补拼接。R12-PACKET-DECOMPOSITION 推出每个 \(D_m\) 恰为：

1. **I 类完整内部块**
   \[
   D_m=[s_m,s_m+c);
   \]
2. **II 类跨分量互补短块**
   \[
   D_m=[s_m,s_m+\beta)\cup[s_m+\beta+a,s_m+a+c),
   \qquad1\le\beta<c.
   \]

这解决了“每行截取 \(c\) 点可能任意切断 P 块”的障碍。证明没有使用此前被否决的一般三移动减法集秩猜想。

### 2.2 包带几何

记 \(B_m=s_m+a+c\)。R12-PACKET-GEOMETRY 证明：

- I 类带内后续 P 点都在由当前包开始的 \(2c\)-链上；若还有下一分量，当前完整 run 后至少还有长度 \(c\) 的 N-run 和非空末 P-run，所以下一分量不会提前进入带内；
- II 类满足 \(L_m=B_m-1\)，带内没有当前包以外的 P 点；第二段点的 \(2c\) 回退位于两段之间的 N 间隙。

这些性质是后续消去暂态偶数行 P 点的关键，而非单纯的有限计算观察。

### 2.3 非连续选择器尾部

固定 \(1\le m<N\)，令 \(C=C_{m-1}\)、\(s=s_m\)。对 \(0\le u<a\)，定义

\[
\varepsilon_m(u)=
\neg C(s+u-a-c)\wedge
\bigl(s+u<a\vee\neg C(s+u-a)\bigr).
\]

再定义

\[
U_m=\{u:0\le u<a,\ \varepsilon_m(u)=1\}
\cup\{u+a:0\le u<a,\ \varepsilon_m(u)=0\},
\]

以及

\[
T_m=\{x\ge s:(x-s)\bmod2a\in U_m\},\qquad
S_{2m}=C\cup T_m.
\]

R12-EVEN-ROW-SELECTOR 证明

\[
\mathcal T(C_{m-1})=S_{2m}.
\]

证明先利用包前至少长度 \(c\) 的 N 间隙，把 \(z\ge s\) 的递推化简，再对 \(z+a\) 使用同一递推得到

\[
E(z+a)=\neg E(z).
\]

所以后半周期是前半周期的布尔补。不同 \(m\) 可以有不同的非连续 \(U_m\)，不能硬套第十轮奇商单尾部公式。

### 2.4 奇数行有限带归纳

R12-ODD-ROW-BAND-INDUCTION 证明

\[
\mathcal T(S_{2m})=C_m.
\]

证明分四区完成：

1. \(0\le x<s_m\)：由强归纳化归静态递推；
2. \(s_m\le x<B_m\)：比较真实奇数行、静态 P 集和偶数行选择器，得到 \(O(x)\Rightarrow\mathcal P(x)\)，并识别唯一可能的差异；
3. 当前包及其后有限带：I 类排除差异进入当前包，II 类利用中间 N 间隙；带内后续点再由 \(2c\)-链和静态递推消去；
4. \(x\ge B_m\)：两个耦合前驱写成 \(y,y+a\)，由尾部互补性知至少一个为 P，故当前点必为 N。

证明明确保留偶数行中不属于静态 P 集的暂态 P 点；它们正是消去带内后续链所必需的机制。

### 2.5 基础窗口与显式证书

基础行取为

\[
S_0=\mathcal E_a,\qquad S_{2m+1}=C_m\quad(0\le m<N),
\]
\[
S_{2m}=C_{m-1}\cup T_m\quad(1\le m<N).
\]

于是

\[
\mathcal T(S_{2m})=S_{2m+1},\qquad
\mathcal T(S_{2m+1})=S_{2m+2},\qquad
S_{2N-1}=F.
\]

结合 R11-EVEN-STATIC 的 W2 和 R11-EVEN-W3，应用 R6-WINDOW-CLOSURE，得到规范化任意真实行

\[
Q_n=O_q\cup(qR+S_r),\qquad n=qH+r,\quad0\le r<H=2N.
\]

恢复 \(y=dn+\rho\) 后，不同 \(\rho\) 层互不耦合，故任意 \(d\ge1\) 成立；坐标交换族由同步交换基点、周期和行动得到。

显式线性集总数为

\[
\boxed{dN(3cN+a).}
\]

其中永久旧块为 \(2dcN^2\)，当前奇数行和正偶数行有限点合计 \(dcN^2\)，第零行和正偶数行尾部合计 \(adN\)。固定 \(c,a,d\) 后，所有有限集与模常数均可有效生成，因此 P 集成员、合法迁移和制胜迁移均为无量词 Presburger 可定义。

## 3. 水平主区拼接与精确开放边界

所有 \(c\le a\) 的拼接无遗漏：

1. \(c=1\)：第五轮；
2. \(a=c\)：最大公约数缩放或第四轮整除情形；
3. \(c<a\le2c\)：第四轮 R4-BLOCK 小水平跨度半覆盖；
4. \(a>2c\) 且 \(c\mid a\)：R6-GCD-SCALE；
5. \(a>2c\) 且不整除：奇数商由第十轮处理，偶数商由本轮处理。

若 \(c>a\)，既有结果仍覆盖奇商和正偶商整除情形。唯一剩余区域为

\[
\boxed{c=Ka+r,\qquad K\ge2\text{ 为偶数},\qquad0<r<a.}
\]

这是反向偶商非整除区域。坐标交换只会得到转置规则，不会把同一朝向的 \(H_a(c,d)\) 变成 \(H_c(a,d)\)，故不能据此静默交换 \(a,c\) 并宣称该区域已经覆盖。

本轮达到第十二轮核心一般证明要求，但不把水平主区拼接扩大解释为一般 \(H_a(c,d)\) 已完成。第十三轮未授权、未启动。

## 4. 实现、对抗验证与独立复跑

正式结果如下：

| 项目 | 结果 |
|---|---:|
| 二维固定实例 | 28 |
| 顶层全平面 A／B `unsat` | 56／56 |
| B 相位查询 `unsat` | 452／452 |
| 固定实例位置比较／每种表示 | 1,117,140 |
| 显式线性集总数 | 35,293 |
| 静态固定实例全平面 A／B `unsat` | 24／24 |
| 基础包网格参数值 | 198 |
| 正偶数行检查 | 3,177 |
| 基础包行位置比较 | 4,322,842 |
| 二维网格参数值 | 42 |
| 二维网格位置比较 | 1,490,224 |
| 对抗变异拒绝 | 4／4 |
| 正式主运行与复跑 `unknown` | 0 |

固定实例覆盖原坐标与转置、\(d=1,2\)、gcd 缩约与不缩约、I／II 两类计数包。四个变异分别错改窗口斜率、删除永久旧块、删除偶数行选择器剩余类和加入伪 P 点，均被全局反例拒绝。

预检曾在 \((c,a,d)=(4,19,1)\) 出现 A 查询超时；该事件没有被记为通过或布尔答案。最终实现改用极性正确的线性集表达和 B 的精确相位拆分后，从头完成正式主验证。一次自由变量未存在封闭的诊断编码产生过 \((2,58)\) 的 B `sat`，它被确认为编码错误而非数学反例，并未进入正式证书。

另一进程从头完整复跑后，主日志与复跑日志逐字节一致：

```text
MAIN_AND_RERUN_LOG_SHA256=21b61fb7995a61345d57de956d5f2a7c61d4efa4f5765a0568ab4d31cdb29e41
RERUN_BYTE_IDENTICAL=true
STATUS=PASS
```

历史输入保护结果：

```text
ROUND_12_INPUT_FILES_EXPECTED=312
ROUND_12_INPUT_FILES_FOUND=312
ROUND_12_INPUT_FILES_MISSING=0
ROUND_12_INPUT_FILES_CHANGED=0
ROUND_12_INPUT_ROOT_SHA256=d666371429191100631d25156d24be9043d60e05197f5ab75cb063f44b074df9
ROUND_11_FORMAL_ARTIFACTS_UNCHANGED=8/8
```

这里的独立复跑不冒充外部独立审稿、第三方形式化或独立数学复证；有限网格也不升级为一般证明。

## 5. 局部 L3 与论文边界

本轮是 L3-A-2D3V 内部商偶数障碍的实质闭合，并把二维覆盖推进到整个水平主区 \(c\le a\)。但：

- 不新增独立局部 L3；
- 正式计数保持 **4A、1B、2C、1D，共 8 个**；
- 不把计数包定义、选择器定义或重新打包另算独立方向；
- 不宣称反向偶商非整除区域已解决；
- 不宣称任意 \(c,a,d\) 的完整一阶胜负理论；
- 不宣称任意二维三移动向量集的半线性；
- 不宣称外部系统查新、原创性优先权、外部独立审稿或论文已达到三区投稿完备。

后续若获授权，应直接研究上述反向区域，或登记其不可逾越障碍；不得以增加实例、扩大网格或重复验证替代核心证明。

## 6. 本轮正式成果

本轮新增九份持久文件，其中散列清单列出其余八项并排除自身：

1. 第十二轮输入文件散列基线；
2. 第十二轮商偶数计数包选择器尾部与二维窗口闭合；
3. 第十二轮商偶数窗口证书生成与一般证明验证器；
4. 第十二轮商偶数窗口证书验证日志；
5. 第十二轮商偶数窗口证书验证复跑日志；
6. 第十二轮实现与对抗验证；
7. 第十二轮复跑与输入不变性核验；
8. 第十二轮完成报告；
9. 第十二轮文件散列清单。

最终裁决：**第十二轮商偶数 W1 与二维窗口目标完成；\(c\le a\) 全参数覆盖完成；一般 \(H_a(c,d)\) 尚未完成；局部 L3 计数仍为 8；第十三轮未启动。**
