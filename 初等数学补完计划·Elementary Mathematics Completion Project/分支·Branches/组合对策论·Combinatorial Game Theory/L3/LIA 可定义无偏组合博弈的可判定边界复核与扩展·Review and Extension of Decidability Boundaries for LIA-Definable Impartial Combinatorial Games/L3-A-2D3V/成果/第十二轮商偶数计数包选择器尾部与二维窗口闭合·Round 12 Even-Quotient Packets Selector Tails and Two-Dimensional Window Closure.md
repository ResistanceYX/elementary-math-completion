# 第十二轮商偶数计数包、选择器尾部与二维窗口闭合

## 0. 主要成果与边界

本轮解决第十一轮唯一剩余的商偶数 W1。固定

\[
c\ge2,\qquad a=kc+r,\qquad k\ge2\text{ 为偶数},\qquad 0<r<c.
\]

沿用第十一轮的 \(g,\lambda,r',q_j,p_j,b_j,\ell_j,F,R,N\)，以及静态真实 P 集

\[
\mathcal P=F+R\mathbb N.
\]

本轮主要定理是：

### 定理 R12-EVEN-QUOTIENT-WINDOW

对上述任意 \(c,a\) 和任意 \(d\ge1\)，二维游戏

\[
H_a(c,d)=\{(a,0),(c,d),(a+c,d)\}
\]

的 P 位置集具有可有效生成的显式半线性证书。规范化窗口高度为

\[
H=2N,
\]

水平周期仍为第十一轮的 \(R\)，基础奇数行依次揭示静态块的前缀 \(C_m\)，基础偶数行具有从下一前缀点开始的模 \(2a\) 选择器尾部。固定 \(c,a,d\) 后，P 集成员、合法迁移和制胜迁移都可写成无量词 Presburger 公式，因此完整一阶胜负与制胜迁移理论可判定。坐标交换族同样成立。

结合第四至六轮和第十轮，本轮进一步覆盖 **\(c\le a\) 的全部参数**。一般 \(H_a(c,d)\) 尚未全部解决：剩余区域恰为

\[
c=Ka+r,\qquad K\ge2\text{ 为偶数},\qquad 0<r<a.
\]

该区域不能通过交换坐标并入本轮公式。任意二维三移动非负向量集的半线性猜想也仍未解决，因此不授予新的全类局部 L3。

## 1. 计数前缀与行算子

把 \(F\) 的递增点列写成

\[
f_0<f_1<\cdots<f_{cN-1},
\]

并定义

\[
C_m=\{f_0,\ldots,f_{c(m+1)-1}\},\qquad 0\le m<N.
\]

由 R11-TOTAL-COUNT，\(|C_m|=c(m+1)\)，且 \(C_{N-1}=F\)。对 \(1\le m<N\)，令

\[
D_m=C_m\setminus C_{m-1},\qquad s_m=\min D_m=f_{cm},
\qquad L_m=\max D_m.
\]

称 \(D_m\) 为第 \(m\) 个计数包；它恰含 \(c\) 个静态 P 点。

对前一规范行集合 \(Q\)，下一行算子 \(\mathcal T(Q)\) 的真实成员 \(P(x)\) 为

\[
P(x)=\neg Q(x-c)\wedge\neg Q(x-a-c)
\wedge(x<a\vee\neg P(x-a)).
\]

负坐标处的集合成员恒为假。静态 P 集则满足同一坐标强归纳意义下的

\[
\mathcal P(x)=\neg\mathcal P(x-c)\wedge
\neg\mathcal P(x-a)\wedge\neg\mathcal P(x-a-c).
\]

以下把集合成员也用作布尔值。

## 2. 分量 run 与计数包的二分类

### 引理 R12-COMPONENT-RUNS

在第 \(j\) 个欧几里得分量中，首个 maximal P-run 的长度为

\[
\alpha_j=c-p_j.
\]

随后是长度 \(c\) 的 N-run；中间的全部 P-run 和 N-run 长度均为 \(c\)。最后一个 P-run 的长度为

\[
\beta_j=
\begin{cases}
p_{j+1},&j<\lambda-1,\\
c,&j=\lambda-1.
\end{cases}
\]

并且

\[
t_j:=\frac{K-\alpha_j-\beta_j}{c}
\]

是非负整数，给出首、末 P-run 之间完整长度 \(c\) 的 P-run 数。

**证明。** 分量局部相位从 \(p_j\) 开始，所以

\[
u=0,1,\ldots,c-p_j-1
\]

为 P，随后 \(c\) 个局部坐标为 N。之后相位回到模 \(2c\) 的起点，因此内部 run 长度均为 \(c\)。由 R11-COMPONENT-COUNT，分量总 P 点数为 \(K=ck/2+r\)。

若 \(j<\lambda-1\)，互素性给出 \(0<p_{j+1}<c\)，并由

\[
p_{j+1}=p_j+r-c\delta_j
\]

得到

\[
K-\alpha_j-p_{j+1}
=c\left(\frac k2-1+\delta_j\right),
\]

右端非负。最后分量满足 \(p_{\lambda-1}=c-r\)、\(\beta_{\lambda-1}=c\)，于是

\[
K-\alpha_{\lambda-1}-c=c\left(\frac k2-1\right).
\]

所以首、末 run 及中间完整 run 的长度与数量完全如上。证毕。

### 引理 R12-PACKET-DECOMPOSITION

每个 \(D_m\) 都恰好是以下两类之一：

1. **I 类：完整内部块**
   \[
   D_m=[s_m,s_m+c);
   \]
2. **II 类：跨分量互补短块**。存在 \(1\le\beta<c\)，使
   \[
   D_m=[s_m,s_m+\beta)
   \cup[s_m+\beta+a,s_m+a+c).
   \]
   两段长度分别为 \(\beta\) 和 \(c-\beta\)，中间 N 间隙长度恰为 \(a\)。

特别地，\(C_m\) 总在 maximal P-run 边界结束，且 \(D_m\) 前的 N 间隙长度至少为 \(c\)。

**证明。** 第 \(j\) 个分量之前的静态 P 点总数为

\[
jK=j\left(\frac{ck}{2}+r\right)
=c\left(\frac{jk}{2}+q_j\right)+p_j.
\]

首个 P-run 的长度 \(\alpha_j=c-p_j\)，故该 run 结束时累计 P 点数恰为 \(c\) 的倍数。其后每个完整内部 P-run 都再贡献 \(c\) 点，所以它们分别构成完整计数包。

第零分量的首 run 给出 \(C_0=[0,c)\)。其余首 run 都与前一分量的末 run 配对：内部分量末 run 长 \(\beta_j=p_{j+1}\)，下一分量首 run 长

\[
\alpha_{j+1}=c-p_{j+1},
\]

两者合计 \(c\) 点。R11 已证明内部分量间的 N 间隙长度为 \(a\)，故得到 II 类。最后分量的末 run 长 \(c\)，自身构成 I 类。每个计数包都在 run 边界结束，且其起点之前的 N-run 长度为 \(c\) 或更长。证毕。

### 引理 R12-PACKET-GEOMETRY

记 \(B_m=s_m+a+c\)。两类计数包还满足：

1. **I 类。** 对任意
   \[
   x\in\mathcal P\cap(L_m,B_m),
   \]
   都有 \(x-2c\ge s_m\) 且 \(x-2c\in\mathcal P\)。也就是说，带内后续 P 点全落在由 \(D_m\) 开始的 \(2c\)-链上。
2. **II 类。** \(L_m=B_m-1\)，带内没有 \(D_m\) 之后的其他 P 点。并且若 \(x\in D_m\) 且 \(x\ge s_m+c\)，则 \(x-2c\) 不在 \(D_m\) 中；事实上它位于两段之间的 N 间隙。

**证明。** I 类是分量内部完整 P-run。局部相位的 P／N 图案以 \(2c\) 为周期，所以同一分量内的后续 P-run 都是前一同相位 run 的平移或前缀。若还有下一分量，当前完整 run 后至少有长度 \(c\) 的 N-run 和一个非空末 P-run，因此下一分量首 P 点位于 \(B_m\) 之外。带内后续 P 点不可能跨分量，逐个回退 \(2c\) 仍得静态 P 点，且不小于 \(s_m\)。

II 类的第二段终点为

\[
s_m+\beta+a+(c-\beta)-1=s_m+a+c-1=B_m-1.
\]

若 \(x\) 位于第二段，写 \(x=s_m+\beta+a+v\)、\(0\le v<c-\beta\)，则

\[
x-2c=s_m+\beta+(a-2c)+v.
\]

由 \(a=kc+r\)、\(k\ge2\) 得 \(a-2c\ge r>0\)，所以该点晚于第一段末端；又因 \(v<c-\beta<c\)，它早于第二段起点减去 \(c\)，不可能属于第二段。故它落在两段之间的 N 区域。第一段所有点均小于 \(s_m+c\)，不需要本项。证毕。

## 3. 偶数行的统一选择器尾部

固定 \(1\le m<N\)，缩写

\[
C=C_{m-1},\qquad C^+=C_m,\qquad D=D_m,
\qquad s=s_m,\qquad L=L_m,\qquad B=s+a+c.
\]

对 \(0\le u<a\)，定义有限可计算的布尔值

\[
\boxed{
\varepsilon_m(u)=
\neg C(s+u-a-c)\wedge
\bigl(s+u<a\vee\neg C(s+u-a)\bigr).
}
\]

再定义模 \(2a\) 的相对剩余类

\[
\boxed{
U_m=\{u:0\le u<a,\ \varepsilon_m(u)=1\}
\cup
\{u+a:0\le u<a,\ \varepsilon_m(u)=0\}.
}
\]

显然 \(|U_m|=a\)。定义尾部

\[
T_m=\{x\ge s:(x-s)\bmod2a\in U_m\}
\]

和候选偶数行

\[
E=C\cup T_m.
\]

这里不要求 \(U_m\) 是连续区间，也不要求不同 \(m\) 使用同一选择器。每个 \(U_m\) 都只由有限前缀 \(C\) 经上式计算，因此是有效数据。

### 引理 R12-EVEN-ROW-SELECTOR

真实行递推给出

\[
\boxed{\mathcal T(C)=E=C\cup T_m.}
\]

并且：

1. 在 \(0\le x<s\) 上，\(E(x)=\mathcal P(x)\)；
2. 对任意 \(z\ge s\)，
   \[
   E(z+a)=\neg E(z);
   \]
3. 对 \(s\le z<s+a\)，令
   \[
   A_z=\neg\mathcal P(z-a-c)\wedge
   (z<a\vee\neg\mathcal P(z-a)),
   \]
   则
   \[
   E(z)=A_z,\qquad \mathcal P(z)=A_z\wedge\neg\mathcal P(z-c).
   \]
   因而 \(\mathcal P(z)\Rightarrow E(z)\)；若两者不同，只可能是
   \[
   \mathcal P(z-c)=1,\qquad \mathcal P(z)=0,\qquad E(z)=1.
   \]

**证明。** 在 \(x<s\) 上，对 \(x\) 作强归纳。两个耦合前驱和水平前驱都小于 \(s\)，而 \(C\) 与 \(\mathcal P\) 在该前缀完全一致，所以真实递推化为静态递推，得到 \(E(x)=C(x)=\mathcal P(x)\)。

由 R12-PACKET-DECOMPOSITION，\([s-c,s)\) 中没有静态 P 点。若 \(z\ge s\)，则 \(C(z-c)\) 恒假：当 \(z-c<s\) 时它位于上述 N 间隙；当 \(z-c\ge s\) 时它超过有限前缀 \(C\)。所以真实偶数行递推在 \(z\ge s\) 简化为

\[
E(z)=\neg C(z-a-c)\wedge(z<a\vee\neg E(z-a)).
\]

对 \(z\ge s\)，把此式用于 \(z+a\)，右端的有限前驱为 \(C(z-c)\)，仍为假，故

\[
E(z+a)=\neg E(z).
\]

这证明从 \(s\) 起后半周期恰为前半周期的布尔补，并给出模 \(2a\) 尾部。

最后，若 \(s\le z<s+a\)，则 \(z-a<s\)，所以 \(E(z-a)=C(z-a)=\mathcal P(z-a)\)；同理 \(C(z-a-c)=\mathcal P(z-a-c)\)。于是 \(E(z)=A_z\)。静态递推则恰为 \(\mathcal P(z)=A_z\wedge\neg\mathcal P(z-c)\)。两式比较即得第三项。把 \(0\le u<a\) 的前半周期与后半周期合并，正是 \(U_m\) 和 \(T_m\) 的定义。证毕。

该引理给出全部基础偶数行的有限部分、尾部起点和模周期成员公式，但没有预设尾部为连续半周期。

## 4. 奇数行的有限带归纳

### 引理 R12-ODD-ROW-BAND-INDUCTION

对上述 \(E\)，有

\[
\boxed{\mathcal T(E)=C^+.}
\]

**证明。** 令 \(O=\mathcal T(E)\)，对 \(x\) 作强归纳，并分四个区域。

#### 4.1 区域 \(0\le x<s\)

由 R12-EVEN-ROW-SELECTOR，\(E\) 与 \(\mathcal P\) 在小于 \(s\) 的全部相关前驱上相同；对水平前驱使用归纳假设，故

\[
O(x)=\mathcal P(x)=C^+(x).
\]

#### 4.2 区域 \(s\le x<B\) 的基本比较

写

\[
z=x-c,\qquad y=x-a-c,\qquad w=x-a.
\]

则 \(y<s\)、\(z<s+a\)。又因 \(D\) 含 \(c\) 个不同点，\(L\ge s+c-1\)，所以合法的 \(w\) 必满足 \(w\le L\)。由归纳假设，\(O(w)=\mathcal P(w)\)；负坐标约定自动处理行动不合法的情形。

同时 \(E(y)=\mathcal P(y)\)。若 \(z<s\)，则 \(E(z)=\mathcal P(z)\)；若 \(z\ge s\)，由上一引理有 \(\mathcal P(z)\Rightarrow E(z)\)。比较真实奇数行递推与静态递推可得

\[
\boxed{O(x)\Rightarrow\mathcal P(x)\qquad(s\le x<B).}
\]

若较强关系在 \(\mathcal P(x)=1\) 时失败，唯一可能是 \(z\ge s\)、\(\mathcal P(z)=0\) 而 \(E(z)=1\)。上一引理进一步给出

\[
h:=z-c=x-2c\in\mathcal P.
\]

由 \([s-c,s)\) 无静态 P 点可知 \(h\ge s\)。

#### 4.3 当前包及带内后续点

先设 \(s\le x\le L\)。此时 \(C^+(x)=\mathcal P(x)\)。若 \(\mathcal P(x)=0\)，基本比较已经给出 \(O(x)=0\)。若 \(\mathcal P(x)=1\) 而 \(O(x)=0\)，上式给出 \(h,x\in D\) 且 \(x=h+2c\)。

- I 类中 \(x<s+c\)，故 \(z<s\)，不可能进入该差异情形；
- II 类中，R12-PACKET-GEOMETRY 证明第一段也不需要该情形，而第二段的 \(x-2c\) 位于两段之间的 N 间隙。

矛盾，故当前包及其间所有点均有 \(O(x)=C^+(x)\)。

再设 \(L<x<B\)，此时 \(C^+(x)=0\)。反设 \(O(x)=1\)，基本比较要求 \(\mathcal P(x)=1\)。由 \(x>L\ge s+c-1\) 得 \(z\ge s\)。I 类的带内后续 P 点满足

\[
h=x-2c\ge s,\qquad h\in\mathcal P;
\]

II 类根本没有这种后续 P 点。

现在由 \(h\in\mathcal P\) 得 \(\mathcal P(h-a)=0\)，由 \(x\in\mathcal P\) 得

\[
\mathcal P(x-a-c)=\mathcal P(h+c-a)=0.
\]

注意

\[
z-a-c=h-a,\qquad z-a=h+c-a.
\]

所以上一引理中的 \(A_z=1\)，而 \(\mathcal P(z-c)=\mathcal P(h)=1\)。比较两式得 \(E(z)=1\)。于是当前点经减 \(c\) 到达偶数行 P 点，必有 \(O(x)=0\)，矛盾。因此带内 \(L\) 之后也全为 N。

#### 4.4 区域 \(x\ge B\)

令 \(y=x-a-c\ge s\)，则两个耦合前驱为 \(y\) 和 \(y+a\)。由

\[
E(y+a)=\neg E(y)
\]

可知二者至少一个为 P，所以当前点必为 N。而 \(C^+\) 在这里同样没有点。

四个区域完整覆盖所有非负整数，故 \(O=C^+\)。证毕。

该证明明确保留了偶数行中不属于静态 P 集的暂态 P 点：它们正是消去带内后续 \(2c\)-链所必需的机制，不能被误删或误称为证书错误。

## 5. 基础窗口与二维全参数闭合

### 定理 R12-BASE-WINDOW

定义基础行

\[
S_0=\mathcal E_a,\qquad S_{2m+1}=C_m\qquad(0\le m<N),
\]

以及对 \(1\le m<N\)，

\[
S_{2m}=C_{m-1}\cup T_m.
\]

则这些行满足全部真实递推，且 \(S_{2N-1}=F\)。

**证明。** R10-FIRST-ODD-ROW 给出

\[
\mathcal T(\mathcal E_a)=C_0=[0,c).
\]

对 \(1\le m<N\)，依次使用 R12-EVEN-ROW-SELECTOR 和 R12-ODD-ROW-BAND-INDUCTION，得到

\[
\mathcal T(C_{m-1})=S_{2m},
\qquad
\mathcal T(S_{2m})=C_m.
\]

最后由 \(C_{N-1}=F\) 结束。证毕。

### 定理 R12-EVEN-WINDOW-PROOF

在 \(d=1\) 下，写

\[
O_q=\bigcup_{j=0}^{q-1}(jR+F).
\]

当 \(n=qH+r\)、\(0\le r<H=2N\) 时，真实行 P 集为

\[
\boxed{Q_n=O_q\cup(qR+S_r).}
\]

**证明。** 应用 R6-WINDOW-CLOSURE：

- W1：R12-BASE-WINDOW；
- W2：R11-EVEN-STATIC；
- W3：R11-EVEN-W3。

三项全部成立，故得到规范化全部真实行。恢复 \(y=dn+\rho\)、\(0\le\rho<d\)，不同 \(\rho\) 层互不耦合，即得任意 \(d\ge1\)。交换全部坐标和行动即得坐标交换族。证毕。

## 6. 显式证书与一阶理论

第零行尾部使用 \(a\) 个模 \(2a\) 基点。每个正偶数行使用 \(U_m\) 的 \(a\) 个相对基点

\[
s_m+u\qquad(u\in U_m),
\]

并赋予水平周期 \(2a\)。奇数行只有有限前缀 \(C_m\)，正偶数行的有限部分为 \(C_{m-1}\)。永久旧块仍使用 \(F\) 和斜移周期 \((R,dH)\)。

线性集总数为

\[
\boxed{dN(3cN+a).}
\]

计数如下：

- 永久旧块：\(2dcN^2\)；
- 当前奇数行有限点总数为
  \[
  d\sum_{m=0}^{N-1}c(m+1)=dc\frac{N(N+1)}2;
  \]
- 当前正偶数行有限点总数为
  \[
  d\sum_{m=1}^{N-1}cm=dc\frac{N(N-1)}2;
  \]
  两项合计 \(dcN^2\)；
- 第零行与 \(N-1\) 个正偶数行的尾部合计 \(adN\)。

固定 \(c,a,d\) 后，\(F,C_m,U_m\) 都是可有效计算的有限集，模 \(R,2a,dH\) 的常数均已确定。有限析取、模常数同余、常数系数线性项及坐标和均可翻译为无量词 Presburger 公式。合法制胜迁移仍写为

\[
O(x,y;v)\iff M(x,y;v)\wedge\neg P(x,y)\wedge P(x-a_v,y-b_v).
\]

因此固定实例的完整一阶胜负与制胜迁移理论可判定；把参数作为算法输入时，也可先生成相应有限公式再判定。坐标交换只交换基点、周期和行动。

## 7. 水平主区全部参数与剩余反向区域

### 定理 R12-HORIZONTAL-MAJOR-HEMISPHERE

所有满足 \(c\le a\) 的 \(H_a(c,d)\) 均具有有效半线性 P 集和固定参数后的完整一阶胜负、制胜迁移判定。

**证明。** \(c=1\) 由第五轮覆盖。以下取 \(c\ge2\)：

1. \(a=c\) 时由最大公约数缩放或第四轮整除情形处理；
2. \(c<a\le2c\) 时，第四轮 R4-BLOCK 的小水平跨度半覆盖情形成立；
3. \(a>2c\) 且 \(c\mid a\) 时，由 R6-GCD-SCALE 化归第五轮；
4. \(a>2c\) 且不整除时，写 \(a=kc+r\)、\(0<r<c\)。若 \(k\) 为奇数，由第十轮处理；若 \(k\) 为偶数，由本轮 R12-EVEN-WINDOW 处理。

以上无遗漏，故结论成立。证毕。

若 \(c>a\)，第四轮仍覆盖 \(c/a\) 的奇商情形和正偶商整除情形。唯一剩余的是

\[
\boxed{c=Ka+r,\qquad K\ge2\text{ 为偶数},\qquad0<r<a.}
\]

这是与本轮方向相反的偶商非整除区域。坐标交换会得到转置规则，而不会把 \(H_a(c,d)\) 变成同一朝向的 \(H_c(a,d)\)，所以不能据此静默交换 \(a,c\)。

当前精确边界为：

```text
EVEN_W1_GENERAL_PROOF=PROVED
EVEN_W2_GENERAL_PROOF=PROVED
EVEN_W3_GENERAL_PROOF=PROVED
EVEN_QUOTIENT_2D_ALL_PARAMETERS=PROVED
HORIZONTAL_MAJOR_C_LE_A_ALL_PARAMETERS=PROVED
REVERSED_EVEN_NONDIVIDING_REGION=OPEN
GENERAL_H_A_C_D_PARAMETERS=NOT_PROVED
GENERAL_SEMILINEARITY=NOT_PROVED
FULL_CLASS_LOCAL_L3_AWARDED=false
COMPLETED_LOCAL_L3_COUNT=8
ROUND_13_STARTED=false
```

本轮完成商偶数 W1 和相应二维全参数定理，达到第十二轮核心一般证明要求；但不把水平主区拼接扩大解释为一般 \(H_a(c,d)\) 已完成，也不宣称任意二维三移动向量集的半线性、外部系统查新、外部独立审稿或论文投稿完备。
