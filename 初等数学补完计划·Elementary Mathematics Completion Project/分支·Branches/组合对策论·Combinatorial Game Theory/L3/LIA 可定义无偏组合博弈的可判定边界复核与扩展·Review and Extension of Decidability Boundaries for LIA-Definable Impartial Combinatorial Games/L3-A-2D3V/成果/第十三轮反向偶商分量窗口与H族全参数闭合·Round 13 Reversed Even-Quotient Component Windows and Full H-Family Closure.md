# 第十三轮反向偶商分量窗口与 H 族全参数闭合

## 0. 主要成果与边界

本轮解决第十二轮留下的唯一反向区域。固定

\[
a\ge2,\qquad c=Ka+r,\qquad K\ge2\text{ 为偶数},\qquad0<r<a,
\]

研究二维游戏

\[
H_a(c,d)=\{(a,0),(c,d),(a+c,d)\},\qquad d\ge1.
\]

这里水平减量 \(a\) 小于两个耦合减量 \(c,a+c\)。静态一维游戏 \(\{a,c,a+c\}\) 与参数次序无关，故可直接使用第十一轮以“小参数 \(a\)、大参数 \(c\)”写出的静态分量定理；但二维行递推不能与第十二轮静默交换。

本轮主要定理为：

### 定理 R13-REVERSED-EVEN-WINDOW

对上述任意 \(a,c\) 和任意 \(d\ge1\)，\(H_a(c,d)\) 的 P 位置集具有可有效生成的显式半线性证书。规范化窗口高度为

\[
H=2\lambda,
\]

水平周期为第十一轮反向静态周期 \(R\)。基础奇数行每次揭示一个完整欧几里得分量，基础正偶数行由前一分量前缀和模 \(2a\) 选择器尾部组成。固定 \(a,c,d\) 后，P 集成员、合法迁移与制胜迁移都可写成无量词 Presburger 公式，因此完整一阶胜负与制胜迁移理论可判定。坐标交换族同样成立。

结合第十二轮的 \(c\le a\) 全覆盖和第四轮在 \(c>a\) 时已覆盖的奇商、整除情形，本轮得到：

\[
\boxed{\text{全部正整数参数 }a,c,d\text{ 的 }H_a(c,d)\text{ 均有统一有效半线性证书。}}
\]

这仍不是任意二维三移动非负向量集的主猜想 T1：一般向量集不必具有 \((a,0),(c,d),(a+c,d)\) 的特殊和结构。一般 T1、一般半线性猜想、外部查新和外部独立审稿均不在本轮结论内。

## 1. 反向静态分量与计数前缀

对静态游戏使用第十一轮公式，但把其中的小参数记为 \(a\)、大参数记为 \(c\)。令

\[
g=\gcd(a,r),\qquad \lambda=a/g,\qquad r'=r/g,
\]

\[
N=\frac{K\lambda}{2}+r',\qquad R=\lambda(2c+r),\qquad M=\frac{aK}{2}+r.
\]

对 \(0\le j\le\lambda\)，定义

\[
q_j=\left\lfloor\frac{jr}{a}\right\rfloor,\qquad p_j=jr\bmod a,
\]

并对 \(0\le j<\lambda\) 定义

\[
b_j=2cj+aq_j,
\]

\[
\ell_j=c+a(q_{j+1}-q_j)\quad(j<\lambda-1),\qquad
\ell_{\lambda-1}=c.
\]

第十一轮给出分量

\[
F_j=b_j+\{0\le u<\ell_j:(u+p_j)\bmod2a\in\{0,\ldots,a-1\}\},
\]

静态块 \(F=\bigcup_{j=0}^{\lambda-1}F_j\)，以及静态真实 P 集

\[
\mathcal P=F+R\mathbb N.
\]

每个分量恰有 \(M\) 点，故 \(|F|=aN\)。把前 \(m\) 个分量的并记为

\[
C_m=\bigcup_{j=0}^{m-1}F_j,\qquad0\le m\le\lambda.
\]

特别地 \(C_0=\varnothing\)、\(C_\lambda=F\)，且 \(|C_m|=mM\)。

对 \(1\le m<\lambda\)，写

\[
D_m=F_m,\qquad s_m=b_m,\qquad L_m=s_m+\ell_m-1,
\qquad B_m=s_m+a+c.
\]

由分量相位截断，\(D_m\) 的最后一点就是 \(L_m\)，并且 \(C_m\) 恰为静态 P 集在 \(s_m\) 之前的全部点。

### 引理 R13-COMPONENT-BAND-GEOMETRY

对上述 \(m\)：

1. 内部分量间满足
   \[
   b_{m+1}=b_m+\ell_m+c,
   \]
   因而 \([s_m-c,s_m)\) 是没有静态 P 点的长度 \(c\) 间隙；
2. \(\ell_m\le c+a<2c\)，且 \(L_m\ge s_m+c-1\)；
3. 区间 \((L_m,B_m)\) 内没有静态 P 点。若存在下一分量，则其首点 \(b_{m+1}>B_m\)。

**证明。** 第一项是第十一轮分量基点恒等式在参数交换后的直接重写。第二项由 \(\ell_m\le c+a\) 和本轮 \(a<c\) 得到。若 \(m<\lambda-1\)，则

\[
b_{m+1}=s_m+\ell_m+c\ge s_m+2c>s_m+a+c=B_m.
\]

当前分量在 \(L_m\) 后没有静态 P 点，下一分量又在 \(B_m\) 之后；最后分量更没有后续分量，故第三项成立。证毕。

## 2. 第一奇数行

令

\[
\mathcal E_a=\{x\ge0:\lfloor x/a\rfloor\text{ 为偶数}\}.
\]

对前一规范行集合 \(Q\)，下一行算子 \(\mathcal T(Q)\) 的真实成员 \(P(x)\) 为

\[
P(x)=\neg Q(x-c)\wedge\neg Q(x-a-c)
\wedge(x<a\vee\neg P(x-a)).
\]

负坐标集合成员恒为假。

### 引理 R13-FIRST-ODD-ROW

\[
\mathcal T(\mathcal E_a)=C_1=F_0=\mathcal E_a\cap[0,c).
\]

**证明。** 因 \(r<a\)，有 \(q_1=0\)、\(p_0=0\)、\(\ell_0=c\)，所以 \(F_0=\mathcal E_a\cap[0,c)\)。

当 \(0\le x<c\) 时，两个耦合前驱均为负，行递推只剩水平减法 \(a\)，对 \(x\) 强归纳即得当前行为 \(\mathcal E_a(x)\)。

当 \(c\le x<a+c\) 时，\(0\le x-c<a\)，故第零行前驱 \(x-c\) 属于 \(\mathcal E_a\)，当前点为 N。当 \(x\ge a+c\) 时，令 \(y=x-a-c\ge0\)，两个第零行耦合前驱为 \(y\) 与 \(y+a\)。由

\[
\mathcal E_a(y+a)=\neg\mathcal E_a(y)
\]

可知至少一个为 P，当前点仍为 N。故第一奇数行恰为 \(F_0\)。证毕。

## 3. 正偶数行的选择器尾部

固定 \(1\le m<\lambda\)，缩写

\[
C=C_m,\qquad C^+=C_{m+1},\qquad D=D_m,
\qquad s=s_m,\qquad L=L_m,\qquad B=B_m.
\]

对 \(0\le u<a\)，定义有限可计算的布尔值

\[
\boxed{
\varepsilon_m(u)=
\neg C(s+u-a-c)\wedge
\bigl(s+u<a\vee\neg C(s+u-a)\bigr).
}
\]

定义模 \(2a\) 的相对剩余类

\[
\boxed{
U_m=\{u:0\le u<a,\ \varepsilon_m(u)=1\}
\cup\{u+a:0\le u<a,\ \varepsilon_m(u)=0\},
}
\]

显然 \(|U_m|=a\)。再定义

\[
T_m=\{x\ge s:(x-s)\bmod2a\in U_m\},
\qquad E=C\cup T_m.
\]

### 引理 R13-REVERSED-SELECTOR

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
   E(z)=A_z,\qquad
   \mathcal P(z)=A_z\wedge\neg\mathcal P(z-c).
   \]
   因而 \(\mathcal P(z)\Rightarrow E(z)\)；若二者不同，只可能是
   \[
   \mathcal P(z-c)=1,\qquad\mathcal P(z)=0,\qquad E(z)=1.
   \]

**证明。** 在 \(x<s\) 上，\(C\) 与静态 P 集完全一致，对 \(x\) 强归纳即得真实行递推等于静态递推。

由 R13-COMPONENT-BAND-GEOMETRY，\([s-c,s)\) 没有静态 P 点。若 \(z\ge s\)，则 \(C(z-c)\) 恒假：当 \(z-c<s\) 时它位于上述 N 间隙；当 \(z-c\ge s\) 时它超过有限前缀 \(C\)。所以真实偶数行递推在 \(z\ge s\) 化为

\[
E(z)=\neg C(z-a-c)\wedge(z<a\vee\neg E(z-a)).
\]

把同一式用于 \(z+a\)，其有限前驱为 \(C(z-c)\)，仍为假，故

\[
E(z+a)=\neg E(z).
\]

这给出从 \(s\) 起的前后半周期互补。对 \(s\le z<s+a\)，有 \(z-a<s\)、\(z-a-c<s\)，所以相应的 \(C,E,\mathcal P\) 成员一致，得到 \(E(z)=A_z\)。静态递推则恰为 \(\mathcal P(z)=A_z\wedge\neg\mathcal P(z-c)\)。两式比较即得第三项，并与 \(U_m,T_m\) 的定义一致。证毕。

该引理与第十二轮选择器具有相同形式，但这里的 \(C\) 是完整分量前缀，\(s\) 是下一分量基点；不能把两种窗口高度或计数包混用。

## 4. 奇数行的整分量归纳

### 定理 R13-COMPONENT-ROW-INDUCTION

对上述 \(E=C\cup T_m\)，有

\[
\boxed{\mathcal T(E)=C^+=C\cup D.}
\]

**证明。** 令 \(O=\mathcal T(E)\)，对 \(x\) 作强归纳。

#### 4.1 区域 \(0\le x<s\)

由 R13-REVERSED-SELECTOR，\(E\) 与静态 P 集在全部相关前驱上相同；对水平前驱使用归纳假设，得到

\[
O(x)=\mathcal P(x)=C^+(x).
\]

#### 4.2 区域 \(s\le x<B\) 的基本比较

写

\[
z=x-c,\qquad y=x-a-c,\qquad w=x-a.
\]

则 \(y<s\)、\(z<s+a\)。由 \(L\ge s+c-1\)，合法的 \(w\) 必满足 \(w\le L\)，故可对 \(w\) 使用强归纳假设。又 \(E(y)=\mathcal P(y)\)，而当 \(z\ge s\) 时有 \(\mathcal P(z)\Rightarrow E(z)\)，当 \(z<s\) 时二者相同。比较真实奇数行递推与静态递推可得

\[
\boxed{O(x)\Rightarrow\mathcal P(x)\qquad(s\le x<B).}
\]

若 \(\mathcal P(x)=1\) 而 \(O(x)=0\)，唯一可能是

\[
z\ge s,\qquad\mathcal P(z)=0,\qquad E(z)=1.
\]

由选择器比较进一步得到

\[
h:=z-c=x-2c\in\mathcal P.
\]

又因 \([s-c,s)\) 无静态 P 点，必有 \(h\ge s\)。

#### 4.3 当前完整分量

设 \(s\le x\le L\)。此时 \(C^+(x)=\mathcal P(x)\)。若 \(\mathcal P(x)=0\)，基本比较已经给出 \(O(x)=0\)。若 \(\mathcal P(x)=1\) 而 \(O(x)=0\)，则上述 \(h\ge s\)。但由 R13-COMPONENT-BAND-GEOMETRY，

\[
x\le L<s+\ell_m<s+2c,
\]

故 \(h=x-2c<s\)，矛盾。因此当前分量及其间所有点均有 \(O(x)=C^+(x)\)。

这里不需要第十二轮的带内 \(2c\)-链分析：本轮 \(a<c\) 使整个分量长度严格小于 \(2c\)。

#### 4.4 带内分量之后与 \(x\ge B\)

设 \(L<x<B\)。R13-COMPONENT-BAND-GEOMETRY 给出 \(\mathcal P(x)=0\)，而基本比较给出 \(O(x)\Rightarrow\mathcal P(x)\)，故 \(O(x)=0=C^+(x)\)。

最后设 \(x\ge B\)。令 \(y=x-a-c\ge s\)，两个耦合前驱为 \(y\) 与 \(y+a\)。由

\[
E(y+a)=\neg E(y)
\]

可知至少一个为 P，所以当前点必为 N；而 \(C^+\) 在这里同样没有点。

四个区域覆盖全部非负整数，故 \(O=C^+\)。证毕。

## 5. 基础窗口与二维闭合

### 定理 R13-BASE-WINDOW

定义基础行

\[
S_0=\mathcal E_a,
\]

\[
S_{2m+1}=C_{m+1}\qquad(0\le m<\lambda),
\]

以及

\[
S_{2m}=C_m\cup T_m\qquad(1\le m<\lambda).
\]

则这些行满足全部真实递推，且

\[
S_{2\lambda-1}=C_\lambda=F.
\]

**证明。** R13-FIRST-ODD-ROW 给出 \(\mathcal T(S_0)=S_1\)。对 \(1\le m<\lambda\)，依次使用 R13-REVERSED-SELECTOR 和 R13-COMPONENT-ROW-INDUCTION，得到

\[
\mathcal T(C_m)=S_{2m},\qquad
\mathcal T(S_{2m})=C_{m+1}.
\]

最后由 \(C_\lambda=F\) 结束。证毕。

### 定理 R13-REVERSED-WINDOW-PROOF

在 \(d=1\) 下，写

\[
O_q=\bigcup_{j=0}^{q-1}(jR+F).
\]

当 \(n=qH+r\)、\(0\le r<H=2\lambda\) 时，真实行 P 集为

\[
\boxed{Q_n=O_q\cup(qR+S_r).}
\]

**证明。** 应用 R6-WINDOW-CLOSURE：

- W1：R13-BASE-WINDOW；
- W2：第十一轮以参数 \((a,c)\) 给出的静态定理；
- W3：同一静态定理的末间隙 \([R-a-c,R)\)。若 \(0\le z<s\le a+c\)，则
  \[
  R-a-c\le R+z-s<R,
  \]
  故 \(R+z-s\notin F\)。

三项全部成立，得到规范化全部真实行。恢复 \(y=dn+\rho\)、\(0\le\rho<d\)，不同 \(\rho\) 层互不耦合，即得任意 \(d\ge1\)。同步交换坐标与行动即得坐标交换族。证毕。

## 6. 显式证书与一阶理论

第零行尾部使用 \(a\) 个模 \(2a\) 基点。每个正偶数行使用 \(U_m\) 的 \(a\) 个相对基点

\[
s_m+u\qquad(u\in U_m),
\]

并赋予水平周期 \(2a\)。奇数行只有有限前缀 \(C_{m+1}\)，正偶数行有限部分为 \(C_m\)。永久旧块仍使用 \(F\) 和斜移周期 \((R,dH)\)。

线性集总数为

\[
\boxed{d\lambda\left(2aN+M\lambda+a\right).}
\]

计数如下：

- 永久旧块：\(dH\cdot aN=2da\lambda N\)；
- 当前奇数行有限点总数为
  \[
  d\sum_{m=0}^{\lambda-1}(m+1)M=dM\frac{\lambda(\lambda+1)}2;
  \]
- 当前正偶数行有限点总数为
  \[
  d\sum_{m=1}^{\lambda-1}mM=dM\frac{\lambda(\lambda-1)}2;
  \]
  两项合计 \(dM\lambda^2\)；
- 第零行与 \(\lambda-1\) 个正偶数行尾部合计 \(ad\lambda\)。

固定 \(a,c,d\) 后，\(F,C_m,U_m\) 都是可有效计算的有限集，模 \(R,2a,dH\) 的常数均已确定。有限析取、模常数同余、常数系数线性项及坐标和均可翻译为无量词 Presburger 公式。合法制胜迁移仍写为

\[
O(x,y;v)\iff M(x,y;v)\wedge\neg P(x,y)\wedge P(x-a_v,y-b_v).
\]

因此固定实例的完整一阶胜负与制胜迁移理论可判定；把参数作为算法输入时，也可先生成相应有限公式再判定。坐标交换只交换基点、周期和行动。

## 7. H 族全参数拼接

### 定理 R13-H-FAMILY-ALL-PARAMETERS

所有正整数 \(a,c,d\) 的

\[
H_a(c,d)=\{(a,0),(c,d),(a+c,d)\}
\]

均具有统一有效半线性 P 集证书，以及固定参数后的完整一阶胜负、制胜迁移判定；坐标交换族同样成立。

**证明。** 若 \(c\le a\)，由第十二轮 R12-HORIZONTAL-MAJOR-HEMISPHERE 全覆盖。

若 \(c>a\)，写 \(c=Ka+r\)，其中 \(K\ge1\)、\(0\le r<a\)：

1. \(r=0\) 时，奇数商情形由第四轮覆盖，正偶商整除情形也由第四轮覆盖；
2. \(r>0\) 且 \(K\) 为奇数时，由第四轮奇商情形覆盖；
3. \(r>0\) 且 \(K\) 为偶数时，必有 \(K\ge2\)，由本轮 R13-REVERSED-WINDOW-PROOF 覆盖。

以上无遗漏，故结论成立。证毕。

## 8. 最终证据边界

当前精确状态为：

```text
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

形式规格 T3 第 3 项明确把“一个明确的无限耦合规则族具有有效半线性证书，并给出全部合法输入的一般证明”列为可接受的替代核心成果。R13-H-FAMILY-ALL-PARAMETERS 已满足该项：论域是全部正整数参数及其坐标交换，证书构造有效，参数拼接无遗漏，一阶胜负与制胜迁移闭包成立。因此授予 **L3-A-2D3V-H：和结构耦合族 \(H_a(c,d)\) 的有效半线性 P 证书与完整一阶胜负理论**这一限定范围局部 L3。正式计数改为 **5A、1B、2C、1D，共 9 个**。

该授级只针对 H 族，不是把研究对象事后缩小后冒充全类完成，也不是定义性扩张、短路径修复或重新打包。任意三元素向量集 \(V\) 的全类局部 L3 仍不授予。

本轮完成的不是定义 1 中任意三元素向量集 \(V\) 的统一证书算法。它也不自动给出 Grundy 函数、最长对局秩、任意移动数、任意维数、含负坐标差向量、外部原创性或论文分区结论。

一般性来自 R13-FIRST-ODD-ROW、R13-REVERSED-SELECTOR、R13-COMPONENT-ROW-INDUCTION 与 R6-WINDOW-CLOSURE 的任意参数证明。有限实例、参数网格、全局 SMT 查询和对抗变异只用于实现复核，不参与授级，也不参与把任意三向量集主猜想写成定理。
