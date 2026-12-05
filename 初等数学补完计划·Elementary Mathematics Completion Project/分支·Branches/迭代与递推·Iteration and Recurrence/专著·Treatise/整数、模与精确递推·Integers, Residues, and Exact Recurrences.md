# 整数、模与精确递推·Integers, Residues, and Exact Recurrences

## 中文版

### 0. 文档状态与适用范围

本文件是 B2《迭代与递推·Iteration and Recurrence》专著的第 4 轮单元。研究对象是整数、固定模 \(m\ge2\) 的有限剩余类，以及系数和初值均可精确编码的递推。本章建立带余除法与同余、模逆元、整数轨道的模投影、仿射模迭代、二进制快速幂、有限模线性递推、伴随矩阵求幂和 Fibonacci 倍增恒等式。

带余除法、同余、Bézout 关系、扩展 Euclid、模幂、矩阵运算与线性生成序列的文献底座为 Shoup《A Computational Introduction to Number Theory and Algebra》Version 2.0 作者电子版；实际核读范围和版本边界见[《专著与原始文献》](../专著与原始文献·Monographs%20and%20Primary%20Sources.md) §1.10。轨道语言承接[《公理与定义》](公理与定义·Axioms%20and%20Definitions.md) D2-P1—D2-P3，正典参数与有限双射判据承接[《有限状态与函数图》](有限状态与函数图·Finite%20States%20and%20Functional%20Graphs.md) D3-P1—D3-P5。所有命题均在本文模型中重新证明，不把标准教学归属写成历史首创权。

本章把 \(\mathbb Z_m\) 实现为最小非负剩余集 \(\{0,1,\ldots,m-1\}\)，每次加减乘后取模 \(m\) 剩余。记号
\[
\rho_m(a)=a\bmod m
\]
总指区间 \([0,m-1]\) 中的唯一剩余；\(a\equiv b\pmod m\) 是整数之间的同余关系，不与这个剩余运算符混为一谈。向量默认写成列向量。

证据分为**一般证明**与**精确有限计算**。后者标记为 `FINITE_COMPUTED local`，只证明明确列出的有限实例，不升级为任意模、任意阶或任意初值的全称定理。复杂度默认以一次模乘法、一次模加法或一个剩余存储单元计价；若考虑整数位长，必须另作位复杂度分析。本章不展开一般重根理论、非有理根扩张、完整线性递推通解、解析生成函数、渐近方法、实轨道、Pollard 因子分解或随机平均性能定理。

### 1. 带余除法、同余与模逆元

#### 1.1 带余除法与同余运算

**命题 D4-P1（带余除法、剩余表示与加乘兼容性；文献出处为 Shoup Version 2.0，定理 1.4、2.2—2.4）。**

**模型与假设**：\(a,b,a',b'\in\mathbb Z\)，固定模 \(m\ge2\)。

**结论**：

1. 存在唯一整数 \(q,r\)，使
   \[
   a=mq+r,\qquad 0\le r<m.
   \]
   因而 \(\rho_m(a)=r\) 唯一确定。
2. \(a\equiv b\pmod m\) 当且仅当 \(\rho_m(a)=\rho_m(b)\)。
3. 若 \(a\equiv a'\pmod m\) 且 \(b\equiv b'\pmod m\)，则
   \[
   a+b\equiv a'+b'\pmod m,\qquad ab\equiv a'b'\pmod m.
   \]
   减法与乘以固定整数也保持同余。

**证明**：令 \(S=\{a-mq:q\in\mathbb Z,\ a-mq\ge0\}\)。取充分负的 \(q\) 可知 \(S\ne\varnothing\)，故由非负整数的最小性取最小元 \(r=a-mq\)。若 \(r\ge m\)，则 \(r-m=a-m(q+1)\) 仍是 \(S\) 中更小元素，矛盾；故 \(0\le r<m\)。若另有 \(a=mq'+r'\) 且 \(0\le r'<m\)，则 \(r-r'=m(q'-q)\) 是 \(m\) 的倍数，同时 \(|r-r'|<m\)，只能有 \(r=r'\)，继而 \(q=q'\)。这证明第 1 条。

若两个数有同一剩余，则它们之差为 \(m(q-q')\)，故同余。反之，若 \(a=b+mt\)，分别带余除法后得到两个位于 \([0,m-1]\) 且模 \(m\) 同余的剩余，其差既是 \(m\) 的倍数又绝对值小于 \(m\)，故剩余相同。这证明第 2 条。

对第 3 条，写 \(a=a'+mu\)、\(b=b'+mv\)，则
\[
a+b=a'+b'+m(u+v),\qquad
ab=a'b'+m(a'v+b'u+muv).
\]
两式直接给出所需同余。由 \(a\equiv a'\) 得 \(-a\equiv-a'\)，再结合加法即得减法兼容性；乘以固定整数是乘法兼容性的特例。证毕。

**不可推出项**：同余一般不能任意相除。例如 \(2\cdot1\equiv2\cdot3\pmod4\)，却不能约去 2 得到 \(1\equiv3\pmod4\)。可约去的条件由下一命题的模逆元给出。

#### 1.2 模逆元与可消去性

**命题 D4-P2（模逆元的存在、唯一与消去；文献出处为 Shoup Version 2.0，定理 1.8 与 §4.3）。**

**模型与假设**：固定 \(m\ge2\) 与整数 \(a\)。若存在整数 \(u\) 使 \(au\equiv1\pmod m\)，称 \(u\) 为 \(a\) 的模 \(m\) 逆元。

**结论**：模逆元存在，当且仅当
\[
\gcd(a,m)=1.
\]
此时逆元在模 \(m\) 意义下唯一，记为 \(a^{-1}\bmod m\)。并且
\[
ax\equiv ay\pmod m\quad\Longrightarrow\quad x\equiv y\pmod m.
\]

**证明**：若 \(\gcd(a,m)=1\)，Bézout 关系给出整数 \(s,t\) 使 \(as+mt=1\)，故 \(as\equiv1\pmod m\)，逆元存在。反之，若 \(au=1+mq\)，则 \(a\) 与 \(m\) 的任一公因数都整除 \(au-mq=1\)，故 \(\gcd(a,m)=1\)。

若 \(au\equiv av\equiv1\pmod m\)，则
\[
u\equiv u(av)=(au)v\equiv v\pmod m,
\]
故逆元唯一。最后，在 \(ax\equiv ay\) 两边乘以任一逆元 \(u\)，由 D4-P1 的乘法兼容性得到 \(x\equiv y\pmod m\)。证毕。

**不可推出项**：\(a\) 没有模逆元，不表示每个方程 \(ax\equiv b\pmod m\) 都无解；例如 \(6x\equiv3\pmod9\) 的解为 \(x\equiv2,5,8\pmod9\)，但 \(\gcd(6,9)=3\)。逆元存在性与线性同余方程的可解性是两个不同问题。

#### 1.3 方法 M4-1：用扩展 Euclid 求模逆元

**方法陈述**：先把 \(a\) 换成 \(a_0=\rho_m(a)\)，对 \((a_0,m)\) 运行扩展 Euclid。下面伪代码始终维持
\[
R=S a_0+T m,\qquad r=s a_0+t m.
\]

```text
(R, r) ← (ρ_m(a), m)
(S, s) ← (1, 0)
(T, t) ← (0, 1)
当 r ≠ 0 时反复执行：
    q ← ⌊R/r⌋
    (R, r) ← (r, R - qr)
    (S, s) ← (s, S - qs)
    (T, t) ← (t, T - qt)
返回 (g, S, T) = (R, S, T)
若 g = 1，则 a^{-1} ≡ S (mod m)；否则模逆元不存在
```

初始化显然满足两个不变量；每轮更新相当于从旧的第一式减去 \(q\) 倍第二式，再交换两行，故不变量保持。余数严格下降，算法停止时 \(R=\gcd(a_0,m)\)。若 \(R=1\)，不变量给出 \(S a_0+Tm=1\)，所以 \(S\) 就是所求逆元；若 \(R>1\)，D4-P2 排除逆元。

**经典例题**：求 \(11^{-1}\bmod26\)。带余除法给出
\[
26=2\cdot11+4,\qquad 11=2\cdot4+3,\qquad4=1\cdot3+1.
\]
回代得
\[
1=4-3=3\cdot4-11=3\cdot26-7\cdot11.
\]
因此 \(11^{-1}\equiv-7\equiv19\pmod{26}\)。相应地，\(11x\equiv7\pmod{26}\) 的唯一剩余解为
\[
x\equiv19\cdot7\equiv3\pmod{26}.
\]

**何时失效**：若 \(\gcd(a,m)>1\)，算法仍正确返回最大公因数，但不能据此制造逆元。若只需判断某个方程是否有解，也不能把“无逆元”直接当成“无解”。位复杂度还取决于带余除法和系数的位长，不能只用除法步数代替完整成本。

### 2. 整数轨道的模投影与仿射模迭代

#### 2.1 模投影保持确定性，但可缩小正典参数

**命题 D4-P3（模投影与周期比较；本文为 D2-P3、D3-P1—D3-P3 的直接推论）。**

**模型与假设**：\(f:\mathbb Z\to\mathbb Z\) 总体有定义，\(x_{n+1}=f(x_n)\)，并且对固定 \(m\ge2\) 满足同余兼容性
\[
u\equiv v\pmod m\quad\Longrightarrow\quad f(u)\equiv f(v)\pmod m.
\]
令 \(y_n=\rho_m(x_n)\)。

**结论**：

1. 存在唯一的有限映射 \(\bar f:\mathbb Z_m\to\mathbb Z_m\)，使 \(\bar f(\rho_m(u))=\rho_m(f(u))\)，并且 \(y_{n+1}=\bar f(y_n)\)。
2. 投影轨道必最终周期，其正典参数 \((\bar\mu,\bar\lambda)\) 满足 \(\bar\mu+\bar\lambda\le m\)。
3. 若原整数轨道具有正典参数 \((\mu,\lambda)\)，则
   \[
   \boxed{\bar\mu\le\mu,\qquad\bar\lambda\mid\lambda.}
   \]

**证明**：同余兼容性恰好说明 \(f(u)\) 的剩余只依赖 \(u\) 的剩余，所以 \(\bar f\) 定义无歧义；定义域中每个剩余都可由整数代表。由 \(x_{n+1}=f(x_n)\) 逐坐标取剩余即得 \(y_{n+1}=\bar f(y_n)\)。有限集合 \(\mathbb Z_m\) 上应用 D3-P1、D3-P2，得到第 2 条。

若原轨道有正典参数 \((\mu,\lambda)\)，则 \(x_{\mu+\lambda}=x_\mu\)，所以 \(y_{\mu+\lambda}=y_\mu\)。对投影轨道使用 D3-P3，等式 \(y_\mu=y_{\mu+\lambda}\) 要求 \(\mu\ge\bar\mu\) 且 \(\bar\lambda\mid\lambda\)。证毕。

**三个区分例**：

1. **周期缩小**：\(f(x)=-x\)、\(x_0=1\) 的整数轨道为 \(1,-1,1,-1,\ldots\)，故 \((\mu,\lambda)=(0,2)\)；模 2 后恒为 1，故 \((\bar\mu,\bar\lambda)=(0,1)\)。
2. **尾长缩小**：\(f(x)=x^2\)、\(x_0=-1\) 的整数轨道为 \(-1,1,1,\ldots\)，故 \((\mu,\lambda)=(1,1)\)；模 2 后从起点起恒为 1，故 \(\bar\mu=0\)。
3. **无重复原轨道也可有有限投影循环**：\(f(x)=2x\)、\(x_0=1\) 给出互不相同的整数 \(2^n\)；模 8 后轨道为
   \[
   1,2,4,0,0,\ldots,
   \]
   其投影正典参数为 \((3,1)\)。

**何时失效**：若 \(f\) 不满足同余兼容性，就不能只在 \(\mathbb Z_m\) 上定义单值后继。例如 \(f(x)=\lfloor x/2\rfloor\) 在模 2 下不满足该条件：\(0\equiv2\pmod2\)，但 \(f(0)=0\) 与 \(f(2)=1\) 不同余。任意输出标签的重复也不能冒充完整状态重复。

#### 2.2 仿射模迭代的统一闭式

**命题 D4-P4（无需除以 \(a-1\) 的闭式；标准有限和，本文归纳证明）。**

**模型与假设**：\(a,b,x_0\in\mathbb Z\)，固定 \(m\ge2\)，且
\[
x_{n+1}\equiv ax_n+b\pmod m,\qquad n\ge0.
\]

**结论**：对所有 \(n\ge0\)，
\[
\boxed{x_n\equiv a^n x_0+b\sum_{j=0}^{n-1}a^j\pmod m,}
\]
其中 \(n=0\) 时空和为 0。特别地，若 \(a\equiv1\pmod m\)，则
\[
x_n\equiv x_0+nb\pmod m.
\]

**证明**：\(n=0\) 时两边均为 \(x_0\)。若公式对 \(n\) 成立，则
\[
\begin{aligned}
x_{n+1}
&\equiv a\left(a^n x_0+b\sum_{j=0}^{n-1}a^j\right)+b\\
&\equiv a^{n+1}x_0+b\sum_{j=0}^{n-1}a^{j+1}+b\\
&\equiv a^{n+1}x_0+b\sum_{j=0}^{n}a^j\pmod m.
\end{aligned}
\]
归纳完成。若 \(a\equiv1\)，和中每项均为 1，得到第二个公式。证毕。

**补充**：仅当 \(\gcd(a-1,m)=1\) 时，才可把几何和改写成
\[
\sum_{j=0}^{n-1}a^j\equiv(a^n-1)(a-1)^{-1}\pmod m.
\]
条件 \(a\not\equiv1\pmod m\) 本身不足以保证 \(a-1\) 可逆。

**方法 M4-2 陈述**：优先使用上述幂与有限和的统一形式；它同时覆盖可逆、不可逆以及 \(a\equiv1\) 的仿射系数。

**经典例题**：若 \(x_{n+1}\equiv x_n+5\pmod{12}\)、\(x_0=2\)，则
\[
x_7\equiv2+7\cdot5=37\equiv1\pmod{12}.
\]
此时 \(a-1=0\)，任何“除以 \(a-1\)”的公式都失效，而统一有限和没有问题。

**何时失效**：把实数或整数中的除法公式未经可逆性审查直接搬进模运算，会丢失 \(a\equiv1\) 的情形，也会在 \(a-1\) 为零因数时给出无意义表达式。闭式也不自动给出最小周期；最小性仍需另行证明。

#### 2.3 仿射映射的全局纯周期判据

**命题 D4-P5（仿射模映射全局纯周期当且仅当 \(a\) 可逆；本文为 D3-P5 的应用）。**

**模型与假设**：在 \(\mathbb Z_m\) 上定义
\[
T(x)=ax+b\pmod m
\]

**结论**：以下三条件等价：
\[
\gcd(a,m)=1;
\]
\(T\) 是 \(\mathbb Z_m\) 上的双射；从**每个**初值出发的轨道都纯周期。

**证明**：若 \(\gcd(a,m)=1\)，D4-P2 给出 \(a^{-1}\bmod m\)，故
\[
T^{-1}(y)=a^{-1}(y-b)\pmod m
\]
是 \(T\) 的逆映射。若 \(d=\gcd(a,m)>1\)，则 \(m/d\) 是非零剩余，并且
\[
T(0)=b,\qquad T(m/d)=a(m/d)+b=(a/d)m+b\equiv b\pmod m.
\]
所以 \(T\) 不是单射。有限集合上的双射与“所有状态都是循环状态”等价由 D3-P5 给出，故三条件等价。证毕。

**统一例题 A**：\(T(x)=5x+3\pmod8\) 满足 \(\gcd(5,8)=1\)，故所有轨道纯周期。从 0 出发得到
\[
0,3,2,5,4,7,6,1,0,\ldots,
\]
八个状态互异，故该起点的正典参数为 \((\mu,\lambda)=(0,8)\)。

**统一例题 B**：\(T(x)=2x+1\pmod4\) 满足 \(\gcd(2,4)=2\)，不是全局双射；事实上 \(T(1)=T(3)=3\)。从 0 出发得到
\[
0,1,3,3,\ldots,
\]
故正典参数为 \((2,1)\)。但固定点 3 自身仍纯周期，说明“某个起点纯周期”不能反推整个映射可逆。

**何时失效**：即使 \(a\) 可逆，也不能据此断言所有起点都有相同的最小周期。例如 \(T(x)=-x\pmod5\) 是双射，但 0 的周期为 1，非零起点的周期为 2。

### 3. 二进制快速幂

#### 3.1 从左到右扫描指数位

**命题 D4-P6（二进制模幂的正确性与乘法计数；文献出处为 Shoup Version 2.0 §3.4）。**

**模型与假设**：固定 \(a\in\mathbb Z\)、\(m\ge2\) 和非负整数 \(n\)。令 \(r\) 始终表示 \(\mathbb Z_m\) 中的剩余，并维护一个整数指数累加器 \(e\)。

```text
若 n = 0，直接返回 1 mod m
否则把 n 写成二进制，并从最高位到最低位扫描：
    (r, e) ← (1 mod m, 0)
    对当前位 bit：
        r ← r² mod m
        e ← 2e
        若 bit = 1：
            r ← ar mod m
            e ← e + 1
    返回 r
```

**结论**：算法返回 \(a^n\bmod m\)。若 \(n>0\)，二进制位长度为
\[
L=\lfloor\log_2 n\rfloor+1,
\]
且 1 的个数为 \(h\)，上述实现恰执行 \(L\) 次模平方和 \(h\) 次额外模乘法，共 \(L+h\le2L\) 次模乘法。因此按模乘法计价，时间为 \(O(\log n)\)（\(n\ge2\)），剩余状态存储为 \(O(1)\)，不计输入本身的存储。

**证明**：初始化时 \(r\equiv a^0\) 且 \(e=0\)。处理一位之前若有 \(r\equiv a^e\)，平方并令 \(e\leftarrow2e\) 后得到 \(r\equiv a^{2e}\)；若当前位为 1，再乘以 \(a\) 并令 \(e\leftarrow2e+1\)，仍有 \(r\equiv a^e\)。扫描完所有位后，\(e=n\)，故返回值正确。每一位恰平方一次，只有位为 1 时增加一次乘法，所以计数为 \(L+h\)。除输入外只保存固定数量的剩余和指数累加器。证毕。

**不可推出项**：\(O(\log n)\) 次模乘法不等于对任意精度都花费同样多的机器时间；每次乘法的位成本依赖 \(m\) 的位长及所用乘法算法。本章也不讨论负指数，因为负指数要求先另行定义并证明底数可逆。

#### 3.2 方法 M4-3：用指数不变量组织计算

**方法陈述**：不要只写“不断平方”；同时维护当前已扫描位所表示的指数 \(e\)，就能把正确性归结为一个循环不变量。若底数已经很小，可在每一步取最小非负剩余，控制中间整数规模。

**经典例题**：计算 \(3^{101}\bmod7\)。因为
\[
101=(1100101)_2,
\]
位长 \(L=7\)、\(h=4\)。逐位结果为
\[
\begin{array}{c|c|c|c}
\text{已扫描位}&e&r&\text{本步运算}\\ \hline
1&1&3&1^2\cdot3\\
11&3&6&3^2\cdot3\\
110&6&1&6^2\\
1100&12&1&1^2\\
11001&25&3&1^2\cdot3\\
110010&50&2&3^2\\
1100101&101&5&2^2\cdot3
\end{array}
\]
故
\[
\boxed{3^{101}\equiv5\pmod7,}
\]
共用 \(7+4=11\) 次模乘法，而逐次乘以 3 需要 101 次乘法；这里的比较只针对乘法次数。

**何时失效**：把指数本身当作需要迭代的步数会退回线性算法；漏掉位为 0 时的平方会破坏不变量；用浮点幂再取整可能因舍入得到错误剩余。若改用从低位到高位的版本，必须同步保存 \(a^{2^i}\)，不能混用两套不变量。

### 4. 有限模线性递推与伴随矩阵

#### 4.1 状态数上界与全局可逆性

固定阶数 \(k\ge1\)、模 \(m\ge2\) 和系数 \(c_0,\ldots,c_{k-1}\in\mathbb Z_m\)。本章所称 \(k\) 阶模线性递推为
\[
a_{n+k}\equiv\sum_{j=0}^{k-1}c_j a_{n+j}\pmod m,
\qquad n\ge0,
\]
初值 \(a_0,\ldots,a_{k-1}\in\mathbb Z_m\)。按 D2-P2 取完整窗口状态
\[
s_n=(a_n,a_{n+1},\ldots,a_{n+k-1})^T\in\mathbb Z_m^k.
\]
其转移为
\[
T(u_0,\ldots,u_{k-1})=
\left(u_1,\ldots,u_{k-1},\sum_{j=0}^{k-1}c_j u_j\right)\pmod m.
\]

**命题 D4-P7（有限状态上界与全局纯周期判据；有限周期背景见 Shoup Version 2.0 §18.1 Example 18.1，证明在本文完成）。**

**结论**：

1. 任一初值的状态轨道都有正典参数 \((\mu,\lambda)\)，且
   \[
   \boxed{\mu+\lambda\le m^k.}
   \]
2. 从**每个**初值出发的状态轨道都纯周期，当且仅当
   \[
   \gcd(c_0,m)=1.
   \]

**证明**：状态空间 \(\mathbb Z_m^k\) 恰有 \(m^k\) 个状态，故第 1 条直接来自 D3-P1、D3-P2。

若 \(c_0\) 可逆，当 \(k\ge2\) 时，可由下一状态的前 \(k-1\) 个坐标读出 \(u_1,\ldots,u_{k-1}\)，再由最后一坐标 \(v\) 恢复
\[
u_0\equiv c_0^{-1}\left(v-\sum_{j=1}^{k-1}c_j u_j\right)\pmod m.
\]
当 \(k=1\) 时，前驱就是 \(c_0^{-1}v\)。因此 \(T\) 有逆映射，D3-P5 给出所有轨道纯周期。

反之，若 \(d=\gcd(c_0,m)>1\)，令 \(w=m/d\)。零状态与状态 \((w,0,\ldots,0)^T\) 不同，但二者都映射到零状态，因为 \(c_0w=(c_0/d)m\equiv0\pmod m\)。故 \(T\) 不是双射，再由 D3-P5，不可能所有状态都纯周期。证毕。

**不可推出项**：\(m^k\) 只是首次重复的最坏上界，不是实际周期公式。\(c_0\) 可逆保证所有状态纯周期，却不保证所有状态属于同一个环或具有相同最小周期。\(c_0\) 不可逆也只排除“全局纯周期”，并不排除某些初值纯周期。

#### 4.2 列向量伴随矩阵与二进制矩阵求幂

**命题 D4-P8（伴随矩阵求幂；矩阵运算背景见 Shoup Version 2.0 §14.1，成本口径见 §14.6）。**

**模型与假设**：沿用上述递推，定义
\[
A=
\begin{pmatrix}
0&1&0&\cdots&0\\
0&0&1&\cdots&0\\
\vdots&\vdots&\vdots&\ddots&\vdots\\
0&0&0&\cdots&1\\
c_0&c_1&c_2&\cdots&c_{k-1}
\end{pmatrix}
\pmod m.
\]
前 \(k-1\) 行为移位行，最后一行为 \((c_0,\ldots,c_{k-1})\)。

**结论**：对所有 \(n\ge0\)，
\[
\boxed{s_{n+1}=As_n\pmod m,\qquad s_n=A^ns_0\pmod m,}
\]
其中 \(A^0=I\)。采用二进制矩阵求幂和朴素矩阵乘法，可在
\[
O(k^3\log(n+2))
\]
次模乘法与 \(O(k^2)\) 个矩阵剩余存储内计算 \(s_n\)；最后乘以 \(s_0\) 另需 \(O(k^2)\) 次模乘法。

**证明**：直接计算 \(As_n\)：前 \(k-1\) 个坐标依次为 \(a_{n+1},\ldots,a_{n+k-1}\)，最后坐标为 \(\sum_jc_j a_{n+j}\equiv a_{n+k}\)，故恰为 \(s_{n+1}\)。对 \(n\) 归纳并使用矩阵乘法结合律得到 \(s_n=A^ns_0\)。

二进制求幂把 \(n\) 分解为至多 \(O(\log(n+2))\) 个二进制位，每一位进行常数次矩阵平方或条件乘法。朴素地计算两个 \(k\times k\) 矩阵的每个元素需要 \(k\) 次乘法，共 \(O(k^3)\) 次模乘法。保存当前结果矩阵和底数矩阵需要 \(O(k^2)\) 个剩余；指数位和固定数量的工作变量不改变这一阶。证毕。

**统一例题 C**：考察
\[
a_{n+2}=5a_{n+1}-6a_n,\qquad a_0=2,\qquad a_1=5.
\]
在模 7 下有 \(c_0=-6\equiv1\)、\(c_1=5\)。其前 12 项为
\[
2,5,6,0,6,2,2,5,6,0,6,2.
\]
因此初态 \(s_0=(2,5)^T\) 在 \(n=6\) 首次返回，\((\mu,\lambda)=(0,6)\)，远小于上界 \(7^2=49\)。这里
\[
A=\begin{pmatrix}0&1\\1&5\end{pmatrix}\pmod7,
\qquad A^6=I,
\]
并且
\[
A^{10}=\begin{pmatrix}5&2\\2&1\end{pmatrix}\pmod7,
\qquad
A^{10}s_0=\begin{pmatrix}6\\2\end{pmatrix}\pmod7.
\]
所以 \(a_{10}\equiv6\)、\(a_{11}\equiv2\pmod7\)。这些固定矩阵等式属于 `FINITE_COMPUTED local`；递推状态的一般上界和可逆性结论则由 D4-P7 的一般证明给出。

#### 4.3 方法 M4-4：先固定窗口，再固定矩阵方向

**方法陈述**：使用四步接口：写出完整窗口；写出下一窗口；按列向量约定放置系数；最后用 \(A^n\) 或快速幂定位目标项。这样可以把“递推项下标”“状态下标”和“矩阵指数”逐项对齐。

**经典例题**：统一例题 C 的目标 \(a_{10}\) 是 \(s_{10}\) 的第一坐标，不是 \(A^{11}s_0\) 的第一坐标。由 \(A^{10}s_0=(6,2)^T\) 同时得到 \(a_{10}=6\) 和 \(a_{11}=2\)，可直接用原递推再核算后续项。

**何时失效**：若把状态写成行向量却仍右乘同一个 \(A\)，矩阵方向通常错误；若只记录一个输出值而遗漏窗口其余坐标，就不能直接应用上述一阶状态转移；若把 \(s_n=A^ns_0\) 中的 \(n\) 与目标项 \(a_{n+k-1}\) 混淆，会产生整体错位。快速矩阵算法改变常数或渐近指数时，也必须重新说明成本模型。

### 5. Fibonacci 矩阵与倍增

#### 5.1 从矩阵幂到两个恒等式

本节固定
\[
F_0=0,\qquad F_1=1,\qquad F_{n+2}=F_{n+1}+F_n\quad(n\ge0).
\]

**命题 D4-P9（Fibonacci 矩阵公式与倍增恒等式；递推背景见 Graham–Knuth–Patashnik 1994，矩阵工具见 Shoup Version 2.0 §14.1，以下为本文证明）。**

**结论**：令
\[
Q=\begin{pmatrix}1&1\\1&0\end{pmatrix}.
\]
对所有 \(n\ge1\)，
\[
\boxed{Q^n=
\begin{pmatrix}
F_{n+1}&F_n\\
F_n&F_{n-1}
\end{pmatrix}.}
\]
并且对所有 \(r\ge0\)，
\[
\boxed{F_{2r}=F_r(2F_{r+1}-F_r),\qquad
F_{2r+1}=F_r^2+F_{r+1}^2.}
\]

**证明**：当 \(n=1\) 时，矩阵公式右端就是 \(Q\)。若公式对 \(n\) 成立，则
\[
Q^{n+1}=Q^nQ=
\begin{pmatrix}
F_{n+1}+F_n&F_{n+1}\\
F_n+F_{n-1}&F_n
\end{pmatrix}
=
\begin{pmatrix}
F_{n+2}&F_{n+1}\\
F_{n+1}&F_n
\end{pmatrix},
\]
归纳完成。

对 \(r\ge1\)，比较 \(Q^{2r}=(Q^r)^2\) 的对应元素。左上角给出
\[
F_{2r+1}=F_{r+1}^2+F_r^2.
\]
右上角给出
\[
F_{2r}=F_{r+1}F_r+F_rF_{r-1}
=F_r(F_{r+1}+F_{r-1})
=F_r(2F_{r+1}-F_r),
\]
最后一步使用 \(F_{r-1}=F_{r+1}-F_r\)。当 \(r=0\) 时，两个倍增公式分别化为 \(F_0=0\) 与 \(F_1=1\)，故对所有 \(r\ge0\) 成立。证毕。

**不可推出项**：矩阵公式本身不说明 Fibonacci 数模 \(m\) 的最小周期；也不把标准恒等式的矩阵证明写成其唯一可能证明或历史首次证明。

#### 5.2 方法 M4-5：保持相邻项对的倍增算法

**命题 D4-P10（Fibonacci 倍增算法；正确性与计数为本文证明）。**

**模型与假设**：给定 \(n\ge0\) 和模 \(m\ge2\)，维护
\[
(u,v)\equiv(F_e,F_{e+1})\pmod m.
\]
从 \((u,v)=(0,1)\)、\(e=0\) 开始，从左到右扫描 \(n\) 的二进制位；\(n=0\) 时直接返回 0。

```text
对每一位 bit：
    p ← u(2v - u) mod m
    q ← (u² + v²) mod m
    若 bit = 0：
        (u, v) ← (p, q)
        e ← 2e
    否则：
        (u, v) ← (q, p + q mod m)
        e ← 2e + 1
返回 u
```

**结论**：算法返回 \(F_n\bmod m\)。若 \(n>0\) 的位长为 \(L\)，每位至多三次模乘法，故总计至多 \(3L\) 次模乘法、\(O(L)\) 次模加减法，剩余状态存储为 \(O(1)\)。

**证明**：由 D4-P9，\(p\equiv F_{2e}\)、\(q\equiv F_{2e+1}\)。若当前位为 0，新指数为 \(2e\)，相邻项对正是 \((p,q)\)；若当前位为 1，新指数为 \(2e+1\)，相邻项对为
\[
(F_{2e+1},F_{2e+2})=(q,p+q)\pmod m.
\]
故循环不变量保持，结束时 \(e=n\) 且 \(u\equiv F_n\)。每位用一次乘法求 \(p\)、两次平方求 \(q\)，位为 1 时只做额外加法，得到所述计数。证毕。

**经典例题**：计算 \(F_{20}\) 与 \(F_{21}\)。从 \(F_{10}=55\)、\(F_{11}=89\) 做一次倍增：
\[
F_{20}=55(2\cdot89-55)=55\cdot123=6765,
\]
\[
F_{21}=55^2+89^2=10946.
\]
因此
\[
\boxed{F_{20}\equiv765\pmod{1000},\qquad F_{21}\equiv946\pmod{1000}.}
\]
从 \((0,1)\) 扫描 \(20=(10100)_2\) 时，各步保持的项对依次为
\[
(1,1),\ (1,2),\ (5,8),\ (55,89),\ (6765,10946).
\]
若全程模 1000，最后一对写成 \((765,946)\)。

**何时失效**：该常数状态算法依赖 Fibonacci 的特定倍增恒等式，不能直接套到任意线性递推；一般递推仍可使用 D4-P8 的伴随矩阵。若目标是所有整数位而不只是模 \(m\) 剩余，必须另计大整数位长；若下标为负，需先另行定义负指标，不在本算法范围内。

### 6. 统一核对表与证据边界

#### 6.1 固定实例

下表汇总本章使用的固定实例。每一行都可由本章独立验算程序复核；表内结果只对应所列参数。

| 实例 | 精确结果 | 正典参数或目标 | 证据类型 |
|---|---|---|---|
| \(T(x)=5x+3\pmod8\)，\(x_0=0\) | \(0,3,2,5,4,7,6,1,0\) | \((\mu,\lambda)=(0,8)\) | `FINITE_COMPUTED local`；全局纯周期另有 D4-P5 一般证明 |
| \(T(x)=2x+1\pmod4\)，\(x_0=0\) | \(0,1,3,3,\ldots\) | \((\mu,\lambda)=(2,1)\) | `FINITE_COMPUTED local`；非双射另有 D4-P5 一般证明 |
| \(3^{101}\bmod7\) | \(101=(1100101)_2\)，11 次模乘法 | 结果为 5 | `FINITE_COMPUTED local`；算法正确性另有 D4-P6 一般证明 |
| 统一例题 C 的模 7 递推 | \(A^6=I\)，\(A^{10}s_0=(6,2)^T\) | \((\mu,\lambda)=(0,6)\)，\(a_{10}=6\) | `FINITE_COMPUTED local`；\(49\) 只是一般上界 |
| Fibonacci 模 6 | 状态 \((0,1)\) 在 \(n=24\) 首次返回 | \((\mu,\lambda)=(0,24)<36\) | `FINITE_COMPUTED local` |
| Fibonacci 第 20、21 项 | \((6765,10946)\) | 模 1000 为 \((765,946)\) | `FINITE_COMPUTED local`；恒等式另有 D4-P9 一般证明 |

Fibonacci 模 6 的完整首次周期前缀为
\[
0,1,1,2,3,5,2,1,3,4,1,5,0,5,5,4,3,1,4,5,3,2,5,1,0,1,
\]
其中依次列出 \(F_0,\ldots,F_{25}\bmod6\)。在 \(n=0,12,24\) 出现 0，其下一项分别为 1、5、1；只有 \(n=24\) 再次形成状态 \((0,1)\)。由于这 24 个相邻状态互不相同，固定实例的最小状态周期确为 24。这一有限列举不推出其他模的 Pisano 周期公式。

#### 6.2 证据分层

1. **一般证明**：D4-P1—D4-P10 的量词、模型和假设均在命题中给出，证明不使用程序输出代替逻辑步骤。
2. **精确有限计算**：只使用整数余数、有限轨道、固定矩阵和精确整数平方；所有数值均可复跑，但效力限于所列实例。
3. **本轮未使用的证据**：没有浮点实验、外部计算机辅助证明、预印本主张或开放状态断言。
4. **不可升级**：从模 6 的周期 24 不能推出任意模周期；从模 7 的固定矩阵返回不能推出所有二阶递推周期为 6；从有限快速幂样本不能推出位复杂度的实验定律。

### 7. 习题

**习题 D4-E1（负整数剩余）**。对 \(a=-101\)、\(m=12\)，求带余除法中的 \(q,r\)，并计算 \(\rho_{12}(a+25)\) 与 \(\rho_{12}(7a)\)。

**习题 D4-E2（扩展 Euclid）**。求 \(17^{-1}\bmod43\)，并解 \(17x\equiv5\pmod{43}\)。

**习题 D4-E3（投影条件）**。分别验证：\(f(x)=-x\) 与 \(f(x)=x^2\) 对任意 \(m\ge2\) 满足 D4-P3 的同余兼容性；\(f(x)=\lfloor x/2\rfloor\) 在模 2 下不满足。写出前两个函数在正文所给初值下的原参数和模 2 投影参数。

**习题 D4-E4（零分母陷阱）**。设 \(x_{n+1}\equiv x_n+7\pmod{15}\)、\(x_0=4\)。求 \(x_{100}\)，并说明为何不能直接使用除以 \(a-1\) 的几何和公式。

**习题 D4-E5（仿射全局与局部）**。分别考察
\[
T_1(x)=5x+1\pmod{12},\qquad T_2(x)=3x+1\pmod{12}.
\]
判断二者是否使所有初值纯周期；求从 0 出发的轨道正典参数，并为非双射者找出一对碰撞状态。

**习题 D4-E6（快速幂计数）**。用二进制快速幂计算 \(7^{127}\bmod{20}\)，给出位长、1 的个数和正文从左到右实现的模乘法总数；再用一个小周期独立核算结果。

**习题 D4-E7（上界不是周期）**。考察模 5 递推
\[
a_{n+3}\equiv a_{n+2}+2a_{n+1}+3a_n\pmod5.
\]
写出状态空间大小、首次重复的通用上界，并判断所有初值是否纯周期。不得在没有进一步计算时声称实际周期就是该上界。

**习题 D4-E8（伴随矩阵方向）**。对 D4-E7 的递推和初态 \(s_0=(1,0,2)^T\)，写出列向量伴随矩阵 \(A\)，计算 \(s_1,s_2\)，并用原递推逐项核对。

**习题 D4-E9（不可逆仍有纯周期点）**。考察
\[
a_{n+2}\equiv2a_{n+1}+2a_n\pmod4.
\]
找出两个不同的窗口状态，它们映射到同一状态；再举出一个纯周期初态。由此解释全局判据与局部轨道的区别。

**习题 D4-E10（倍增代入）**。已知 \(F_{12}=144\)、\(F_{13}=233\)，用 D4-P9 计算 \(F_{24},F_{25}\)，并给出二者模 1000 的剩余。

**习题 D4-E11（固定模的完整周期检查）**。利用第 6.1 节列出的 Fibonacci 模 6 前缀，证明从 \((0,1)\) 出发的状态周期为 24，而不是仅仅证明“24 是一个周期”。说明为什么不能把上界 36 当成答案。

**习题 D4-E12（两种算法的计数口径）**。对 \(k=2\)、指数位长 \(L\)，若通用二进制矩阵求幂至多进行 \(2L\) 次矩阵乘法，朴素 \(2\times2\) 矩阵乘法每次使用 8 次模乘法，则其矩阵阶段至多使用多少次模乘法？与 Fibonacci 倍增的至多 \(3L\) 次比较，并说明这一比较不能单独证明实际运行时间必然更快。

### 8. 习题解答

**D4-E1 解答**：带余除法为
\[
-101=12\cdot(-9)+7,
\]
故 \(q=-9\)、\(r=7\)。由同余兼容性，
\[
a+25\equiv7+1\equiv8\pmod{12},\qquad7a\equiv49\equiv1\pmod{12}.
\]
所以两个所求剩余依次为 8、1。

**D4-E2 解答**：Euclid 过程为
\[
43=2\cdot17+9,\qquad17=1\cdot9+8,\qquad9=1\cdot8+1.
\]
回代得
\[
1=9-8=2\cdot9-17=2\cdot43-5\cdot17.
\]
故 \(17^{-1}\equiv-5\equiv38\pmod{43}\)。于是
\[
x\equiv38\cdot5=190\equiv18\pmod{43}.
\]
检验：\(17\cdot18=306=7\cdot43+5\)。

**D4-E3 解答**：若 \(u\equiv v\pmod m\)，则 \(-u\equiv-v\pmod m\)，且由乘法兼容性 \(u^2\equiv v^2\pmod m\)，所以前两个函数均可投影。对取整函数，\(0\equiv2\pmod2\)，但 \(\lfloor0/2\rfloor=0\) 与 \(\lfloor2/2\rfloor=1\) 不同余，故不可按模 2 剩余定义后继。参数分别为：
\[
-x:\ (\mu,\lambda)=(0,2),\quad(\bar\mu,\bar\lambda)=(0,1);
\]
\[
x^2:\ (\mu,\lambda)=(1,1),\quad(\bar\mu,\bar\lambda)=(0,1).
\]

**D4-E4 解答**：这里 \(a=1\)，统一闭式给出
\[
x_{100}\equiv4+100\cdot7=704\equiv14\pmod{15}.
\]
因为 \(a-1=0\)，在模 15 中没有逆元；即使形式写出 \((a^{100}-1)/(a-1)\)，也会成为 \(0/0\)。有限和 \(\sum_{j=0}^{99}1=100\) 则始终有效。

**D4-E5 解答**：对 \(T_1\)，\(\gcd(5,12)=1\)，故所有初值纯周期。从 0 出发为
\[
0,1,6,7,0,\ldots,
\]
四个状态互异，正典参数为 \((0,4)\)。对 \(T_2\)，\(\gcd(3,12)=3\)，并非所有初值纯周期。从 0 出发为
\[
0,1,4,1,4,\ldots,
\]
正典参数为 \((1,2)\)。碰撞可取 \(T_2(0)=T_2(4)=1\)。其中 1、4 所在环上的起点纯周期，而 0 位于尾部。

**D4-E6 解答**：\(127=(1111111)_2\)，所以 \(L=7\)、\(h=7\)，正文实现执行 \(L+h=14\) 次模乘法，返回 3。独立核算如下：
\[
7^2\equiv9\pmod{20},\qquad7^4\equiv81\equiv1\pmod{20},
\]
而 \(127=4\cdot31+3\)，故
\[
7^{127}\equiv(7^4)^{31}7^3\equiv343\equiv3\pmod{20}.
\]
两种计算一致；小周期核算只服务这个固定底数与模，不代替通用算法证明。

**D4-E7 解答**：状态是 \(\mathbb Z_5^3\) 中的三元组，共有 \(5^3=125\) 个，所以任一初值的正典参数满足 \(\mu+\lambda\le125\)。这里 \(c_0=3\) 且 \(\gcd(3,5)=1\)，故由 D4-P7，所有初值的状态轨道都纯周期，即 \(\mu=0\)、\(\lambda\le125\)。但实际最小周期需另算，不能写成 125。

**D4-E8 解答**：系数顺序为 \((c_0,c_1,c_2)=(3,2,1)\)，故
\[
A=\begin{pmatrix}
0&1&0\\
0&0&1\\
3&2&1
\end{pmatrix}\pmod5.
\]
由 \(a_0=1,a_1=0,a_2=2\)，得
\[
a_3\equiv3\cdot1+2\cdot0+1\cdot2\equiv0\pmod5,
\]
所以 \(s_1=(0,2,0)^T\)。再算
\[
a_4\equiv3\cdot0+2\cdot2+1\cdot0\equiv4\pmod5,
\]
所以 \(s_2=(2,0,4)^T\)。这与 \(As_0\)、\(As_1\) 的直接矩阵乘法一致。

**D4-E9 解答**：状态转移为 \(T(u,v)=(v,2v+2u)\pmod4\)。零状态 \((0,0)^T\) 与非零状态 \((2,0)^T\) 都映射到 \((0,0)^T\)，故 \(T\) 不可逆。零初态本身产生常数零轨道，是纯周期的，最小周期为 1。因此 \(c_0=2\) 不可逆排除的是“所有状态纯周期”，不是“任何状态都不纯周期”。

**D4-E10 解答**：由倍增公式，
\[
F_{24}=144(2\cdot233-144)=144\cdot322=46368,
\]
\[
F_{25}=144^2+233^2=20736+54289=75025.
\]
所以模 1000 的剩余分别为 368、25。

**D4-E11 解答**：前缀显示 \((F_{24},F_{25})\equiv(0,1)\pmod6\)，所以 24 是从初态出发的一个周期。为证明最小性，检查 \(n=0,\ldots,23\) 的相邻状态；它们互不相同。更直接地，0 只在 \(n=0,12\) 出现于该前缀内，而下一项分别为 1、5，所以在 \(n=24\) 之前没有第二个 \((0,1)\)。确定性转移随后重复同一环，故最小周期恰为 24。上界 36 只来自状态总数，未利用这个具体转移的结构。

**D4-E12 解答**：矩阵阶段至多使用
\[
(2L)\cdot8=16L
\]
次模乘法；Fibonacci 倍增至多使用 \(3L\) 次。这个计数说明特定恒等式消除了通用矩阵乘法中的大量工作，但还没有计入模加法、循环控制、内存访问、底数位长和具体实现，也没有比较两种算法在不同库中的常数。因此它支持“模乘法计数更少”，不单独支持“实际运行时间必然更快”的全称断言。

### 9. 章末接口与修订记录

#### 9.1 已建立的可复用接口

| 接口 | 内容 | 后续使用时的限制 |
|---|---|---|
| D4-P1—P2 | 剩余、同余运算、模逆元与消去 | 不把不可逆系数随意约去；区分无逆元与方程无解 |
| D4-P3 | 同余兼容系统的轨道投影及 \(\bar\mu\le\mu\)、\(\bar\lambda\mid\lambda\) | 投影不是同构，尾长和周期均可缩小 |
| D4-P4—P5 | 仿射模迭代统一闭式与全局纯周期判据 | 不强行除以 \(a-1\)；不把所有起点的最小周期混同 |
| D4-P6 | 二进制模幂及 \(O(\log n)\) 次模乘法 | 位复杂度另算，负指数另需可逆性 |
| D4-P7—P8 | \(m^k\) 状态上界、\(c_0\) 可逆性、伴随矩阵求幂 | 上界不是周期；列向量与矩阵方向必须一致 |
| D4-P9—P10 | Fibonacci 矩阵公式、倍增恒等式与常数剩余状态算法 | 不推广为任意递推的同常数算法，不推出任意模周期 |

#### 9.2 留出的边界

第 5 轮的方法目录或其他后续工作不能倒写为本章已经完成的内容。一般特征根重根、非有理根扩张、完整线性递推通解、解析生成函数、收敛半径、渐近估计、实轨道、连续区间映射、Pollard 因子分解、随机启发式和平均性能仍不在本轮闭合范围内。本章只完成局部单元，不预授 B2 整支 L1／L2／L3／L4。

#### 9.3 修订记录

- **2026-12-05，B2 第 4 轮，v0.1**：新建中英文《整数、模与精确递推》；建立 D4-P1—D4-P10、方法 M4-1—M4-5、三组统一主线例题、固定实例核对表、12 道习题与同步解答；新增 Shoup Version 2.0 指定段落的文献接口。轨道投影、仿射纯周期、状态可逆性、伴随矩阵和 Fibonacci 倍增均在本文模型中自证；固定数值只登记为 `FINITE_COMPUTED local`。

## English Version

### 0. Document Status and Scope

This file is the Round-4 unit of the B2 treatise *Iteration and Recurrence*. Its objects are the integers, the finite residue classes for a fixed modulus \(m\ge2\), and recurrences whose coefficients and initial values admit exact encodings. It develops division with remainder and congruences, modular inverses, modular projection of integer orbits, affine modular iteration, binary exponentiation, finite modular linear recurrences, companion-matrix powering, and the Fibonacci doubling identities.

The source base for division with remainder, congruences, Bézout relations, extended Euclid, modular exponentiation, matrix operations, and linearly generated sequences is Victor Shoup's *A Computational Introduction to Number Theory and Algebra*, author-public electronic Version 2.0. The passages actually checked and the edition boundary are recorded in [*Monographs and Primary Sources*](../专著与原始文献·Monographs%20and%20Primary%20Sources.md), §1.10. The orbit language continues D2-P1–D2-P3 of [*Axioms and Definitions*](公理与定义·Axioms%20and%20Definitions.md), while canonical parameters and the finite-bijection criterion continue D3-P1–D3-P5 of [*Finite States and Functional Graphs*](有限状态与函数图·Finite%20States%20and%20Functional%20Graphs.md). Every proposition is proved again within the models stated here; standard textbook attribution is not presented as historical priority.

Throughout this chapter, \(\mathbb Z_m\) is implemented as the set \(\{0,1,\ldots,m-1\}\) of least nonnegative residues, with a reduction modulo \(m\) after each addition, subtraction, or multiplication. The notation
\[
\rho_m(a)=a\bmod m
\]
always denotes the unique residue in \([0,m-1]\). The congruence \(a\equiv b\pmod m\) is a relation between integers and is not conflated with this residue operator. Vectors are column vectors by default.

Evidence is separated into **general proofs** and **exact finite computations**. The latter are labeled `FINITE_COMPUTED local`: they establish only the explicitly listed finite instances and are not promoted to universal statements about arbitrary moduli, orders, or initial values. By default, complexity is measured by modular multiplications, modular additions, or residue storage units. A separate bit-complexity analysis is required whenever integer word length matters. This chapter does not develop general repeated-root theory, non-rational-root extensions, complete closed-form theory for linear recurrences, analytic generating functions, asymptotic methods, real orbits, Pollard factorization, or randomized average-case performance theorems.

### 1. Division with Remainder, Congruences, and Modular Inverses

#### 1.1 Division with Remainder and Congruence Arithmetic

**Proposition D4-P1 (Division with remainder, residue representatives, and compatibility with addition and multiplication; source: Shoup, Version 2.0, Theorems 1.4 and 2.2–2.4).**

**Model and hypotheses**: \(a,b,a',b'\in\mathbb Z\), with a fixed modulus \(m\ge2\).

**Conclusions**:

1. There are unique integers \(q,r\) such that
   \[
   a=mq+r,\qquad 0\le r<m.
   \]
   Consequently, \(\rho_m(a)=r\) is uniquely determined.
2. \(a\equiv b\pmod m\) if and only if \(\rho_m(a)=\rho_m(b)\).
3. If \(a\equiv a'\pmod m\) and \(b\equiv b'\pmod m\), then
   \[
   a+b\equiv a'+b'\pmod m,\qquad ab\equiv a'b'\pmod m.
   \]
   Congruence is likewise preserved by subtraction and by multiplication by a fixed integer.

**Proof**: Let \(S=\{a-mq:q\in\mathbb Z,\ a-mq\ge0\}\). Taking \(q\) sufficiently negative shows that \(S\ne\varnothing\). Let \(r=a-mq\) be its least element, using well-ordering of the nonnegative integers. If \(r\ge m\), then \(r-m=a-m(q+1)\) is a smaller element of \(S\), a contradiction; hence \(0\le r<m\). If also \(a=mq'+r'\) with \(0\le r'<m\), then \(r-r'=m(q'-q)\) is a multiple of \(m\), while \(|r-r'|<m\). Thus \(r=r'\), and then \(q=q'\). This proves the first assertion.

If two integers have the same residue, their difference is \(m(q-q')\), so they are congruent. Conversely, if \(a=b+mt\), division with remainder gives two residues in \([0,m-1]\) that are congruent modulo \(m\). Their difference is both a multiple of \(m\) and less than \(m\) in absolute value, so the residues coincide. This proves the second assertion.

For the third, write \(a=a'+mu\) and \(b=b'+mv\). Then
\[
a+b=a'+b'+m(u+v),\qquad
ab=a'b'+m(a'v+b'u+muv).
\]
These identities give the required congruences. From \(a\equiv a'\) we obtain \(-a\equiv-a'\), and addition then yields compatibility with subtraction; multiplication by a fixed integer is a special case of multiplicative compatibility. ∎

**What does not follow**: Arbitrary cancellation is invalid in congruences. For example, \(2\cdot1\equiv2\cdot3\pmod4\), but canceling 2 would falsely give \(1\equiv3\pmod4\). The next proposition supplies the invertibility condition that legitimizes cancellation.

#### 1.2 Modular Inverses and Cancellation

**Proposition D4-P2 (Existence, uniqueness, and cancellation for modular inverses; source: Shoup, Version 2.0, Theorem 1.8 and §4.3).**

**Model and hypotheses**: Fix \(m\ge2\) and an integer \(a\). If an integer \(u\) satisfies \(au\equiv1\pmod m\), call \(u\) a modular inverse of \(a\) modulo \(m\).

**Conclusion**: A modular inverse exists if and only if
\[
\gcd(a,m)=1.
\]
When it exists, it is unique modulo \(m\) and is denoted by \(a^{-1}\bmod m\). Moreover,
\[
ax\equiv ay\pmod m\quad\Longrightarrow\quad x\equiv y\pmod m.
\]

**Proof**: If \(\gcd(a,m)=1\), a Bézout relation gives integers \(s,t\) such that \(as+mt=1\). Hence \(as\equiv1\pmod m\), and an inverse exists. Conversely, if \(au=1+mq\), every common divisor of \(a\) and \(m\) divides \(au-mq=1\), so \(\gcd(a,m)=1\).

If \(au\equiv av\equiv1\pmod m\), then
\[
u\equiv u(av)=(au)v\equiv v\pmod m,
\]
which proves uniqueness. Finally, multiplying \(ax\equiv ay\) by any inverse \(u\) gives \(x\equiv y\pmod m\) by D4-P1. ∎

**What does not follow**: Failure of \(a\) to have an inverse does not imply that every equation \(ax\equiv b\pmod m\) has no solution. For example, \(6x\equiv3\pmod9\) has solutions \(x\equiv2,5,8\pmod9\), although \(\gcd(6,9)=3\). Existence of an inverse and solvability of a linear congruence are distinct questions.

#### 1.3 Method M4-1: Computing a Modular Inverse by Extended Euclid

**Method statement**: First replace \(a\) by \(a_0=\rho_m(a)\), and run extended Euclid on \((a_0,m)\). The following pseudocode maintains
\[
R=S a_0+T m,\qquad r=s a_0+t m.
\]

```text
(R, r) ← (ρ_m(a), m)
(S, s) ← (1, 0)
(T, t) ← (0, 1)
while r ≠ 0:
    q ← ⌊R/r⌋
    (R, r) ← (r, R - qr)
    (S, s) ← (s, S - qs)
    (T, t) ← (t, T - qt)
return (g, S, T) = (R, S, T)
if g = 1, then a^{-1} ≡ S (mod m); otherwise no modular inverse exists
```

Initialization clearly satisfies both invariants. Each update subtracts \(q\) times the second old equation from the first and then swaps the two rows, so the invariants persist. The remainders strictly decrease. At termination, \(R=\gcd(a_0,m)\). If \(R=1\), the invariant gives \(S a_0+Tm=1\), so \(S\) is the required inverse; if \(R>1\), D4-P2 rules out an inverse.

**Classical example**: To compute \(11^{-1}\bmod26\), division with remainder gives
\[
26=2\cdot11+4,\qquad 11=2\cdot4+3,\qquad4=1\cdot3+1.
\]
Back-substitution yields
\[
1=4-3=3\cdot4-11=3\cdot26-7\cdot11.
\]
Therefore \(11^{-1}\equiv-7\equiv19\pmod{26}\). Accordingly, the unique residue solution of \(11x\equiv7\pmod{26}\) is
\[
x\equiv19\cdot7\equiv3\pmod{26}.
\]

**When it fails**: If \(\gcd(a,m)>1\), the algorithm still returns the correct greatest common divisor, but this cannot be turned into an inverse. If one only needs to decide whether a particular equation is solvable, “no inverse” must not be read as “no solution.” Bit complexity also depends on the cost of division and the lengths of the coefficients; division-step count alone is not the complete cost.

### 2. Modular Projection of Integer Orbits and Affine Modular Iteration

#### 2.1 Projection Preserves Determinism but May Shrink Canonical Parameters

**Proposition D4-P3 (Modular projection and period comparison; a direct consequence of D2-P3 and D3-P1–D3-P3, proved here).**

**Model and hypotheses**: Let \(f:\mathbb Z\to\mathbb Z\) be total, let \(x_{n+1}=f(x_n)\), and assume compatibility with a fixed modulus \(m\ge2\):
\[
u\equiv v\pmod m\quad\Longrightarrow\quad f(u)\equiv f(v)\pmod m.
\]
Set \(y_n=\rho_m(x_n)\).

**Conclusions**:

1. There is a unique finite map \(\bar f:\mathbb Z_m\to\mathbb Z_m\) such that \(\bar f(\rho_m(u))=\rho_m(f(u))\), and \(y_{n+1}=\bar f(y_n)\).
2. The projected orbit is eventually periodic, and its canonical parameters \((\bar\mu,\bar\lambda)\) satisfy \(\bar\mu+\bar\lambda\le m\).
3. If the original integer orbit has canonical parameters \((\mu,\lambda)\), then
   \[
   \boxed{\bar\mu\le\mu,\qquad\bar\lambda\mid\lambda.}
   \]

**Proof**: Congruence compatibility says precisely that the residue of \(f(u)\) depends only on the residue of \(u\). Thus \(\bar f\) is well-defined; every residue in its domain has an integer representative. Taking residues in \(x_{n+1}=f(x_n)\) gives \(y_{n+1}=\bar f(y_n)\). Applying D3-P1 and D3-P2 on the finite set \(\mathbb Z_m\) proves the second assertion.

If the original orbit has canonical parameters \((\mu,\lambda)\), then \(x_{\mu+\lambda}=x_\mu\), and hence \(y_{\mu+\lambda}=y_\mu\). Applying D3-P3 to the projected orbit, the equality \(y_\mu=y_{\mu+\lambda}\) requires \(\mu\ge\bar\mu\) and \(\bar\lambda\mid\lambda\). ∎

**Three distinguishing examples**:

1. **Period shrinkage**: For \(f(x)=-x\) and \(x_0=1\), the integer orbit is \(1,-1,1,-1,\ldots\), so \((\mu,\lambda)=(0,2)\). Modulo 2 it is constantly 1, so \((\bar\mu,\bar\lambda)=(0,1)\).
2. **Tail shrinkage**: For \(f(x)=x^2\) and \(x_0=-1\), the integer orbit is \(-1,1,1,\ldots\), so \((\mu,\lambda)=(1,1)\). Modulo 2 it is constantly 1 from the start, so \(\bar\mu=0\).
3. **A nonrepeating original orbit may still have a cyclic finite projection**: For \(f(x)=2x\) and \(x_0=1\), the integers \(2^n\) are pairwise distinct. Modulo 8, the orbit is
   \[
   1,2,4,0,0,\ldots,
   \]
   whose projected canonical parameters are \((3,1)\).

**When it fails**: If \(f\) is not congruence-compatible, a single-valued successor cannot be defined solely on \(\mathbb Z_m\). For example, \(f(x)=\lfloor x/2\rfloor\) is not compatible modulo 2: \(0\equiv2\pmod2\), but \(f(0)=0\) and \(f(2)=1\) are not congruent. Nor may repetition of an arbitrary output label replace repetition of a complete state.

#### 2.2 A Unified Closed Form for Affine Modular Iteration

**Proposition D4-P4 (A closed form that never divides by \(a-1\); a standard finite sum, proved here by induction).**

**Model and hypotheses**: Let \(a,b,x_0\in\mathbb Z\), fix \(m\ge2\), and suppose
\[
x_{n+1}\equiv ax_n+b\pmod m,\qquad n\ge0.
\]

**Conclusion**: For every \(n\ge0\),
\[
\boxed{x_n\equiv a^n x_0+b\sum_{j=0}^{n-1}a^j\pmod m,}
\]
where the empty sum at \(n=0\) is zero. In particular, if \(a\equiv1\pmod m\), then
\[
x_n\equiv x_0+nb\pmod m.
\]

**Proof**: At \(n=0\), both sides equal \(x_0\). If the formula holds at \(n\), then
\[
\begin{aligned}
x_{n+1}
&\equiv a\left(a^n x_0+b\sum_{j=0}^{n-1}a^j\right)+b\\
&\equiv a^{n+1}x_0+b\sum_{j=0}^{n-1}a^{j+1}+b\\
&\equiv a^{n+1}x_0+b\sum_{j=0}^{n}a^j\pmod m.
\end{aligned}
\]
This completes the induction. If \(a\equiv1\), every summand is 1, giving the second formula. ∎

**Addendum**: Only when \(\gcd(a-1,m)=1\) may the geometric sum be rewritten as
\[
\sum_{j=0}^{n-1}a^j\equiv(a^n-1)(a-1)^{-1}\pmod m.
\]
The condition \(a\not\equiv1\pmod m\) alone does not make \(a-1\) invertible.

**Method M4-2 statement**: Prefer the unified power-and-finite-sum form above. It covers invertible and noninvertible multipliers as well as the case \(a\equiv1\).

**Classical example**: If \(x_{n+1}\equiv x_n+5\pmod{12}\) and \(x_0=2\), then
\[
x_7\equiv2+7\cdot5=37\equiv1\pmod{12}.
\]
Here \(a-1=0\), so every formula that “divides by \(a-1\)” fails, while the unified finite sum remains valid.

**When it fails**: Importing a real- or integer-arithmetic division formula without checking invertibility loses the case \(a\equiv1\) and produces meaningless expressions when \(a-1\) is a zero divisor. Nor does the closed form automatically give the least period; minimality requires a separate argument.

#### 2.3 The Global Pure-Periodicity Criterion for an Affine Map

**Proposition D4-P5 (An affine modular map is globally purely periodic if and only if \(a\) is invertible; an application of D3-P5).**

**Model and hypotheses**: Define
\[
T(x)=ax+b\pmod m
\]
on \(\mathbb Z_m\).

**Conclusion**: The following three conditions are equivalent:
\[
\gcd(a,m)=1;
\]
\(T\) is a bijection on \(\mathbb Z_m\); and the orbit from **every** initial value is purely periodic.

**Proof**: If \(\gcd(a,m)=1\), D4-P2 supplies \(a^{-1}\bmod m\), so
\[
T^{-1}(y)=a^{-1}(y-b)\pmod m
\]
is the inverse of \(T\). If \(d=\gcd(a,m)>1\), then \(m/d\) is a nonzero residue and
\[
T(0)=b,\qquad T(m/d)=a(m/d)+b=(a/d)m+b\equiv b\pmod m.
\]
Thus \(T\) is not injective. D3-P5 gives the equivalence between bijectivity of a finite self-map and the property that every state is cyclic, so all three conditions are equivalent. ∎

**Running example A**: \(T(x)=5x+3\pmod8\) satisfies \(\gcd(5,8)=1\), so every orbit is purely periodic. From 0 it gives
\[
0,3,2,5,4,7,6,1,0,\ldots,
\]
and the eight states are distinct. Thus this initial value has canonical parameters \((\mu,\lambda)=(0,8)\).

**Running example B**: \(T(x)=2x+1\pmod4\) satisfies \(\gcd(2,4)=2\) and is not globally bijective; indeed, \(T(1)=T(3)=3\). From 0 it gives
\[
0,1,3,3,\ldots,
\]
so its canonical parameters are \((2,1)\). Nevertheless, the fixed point 3 is itself purely periodic, showing that pure periodicity of one initial value does not imply invertibility of the whole map.

**When it fails**: Even when \(a\) is invertible, one cannot infer that all initial values have the same least period. For example, \(T(x)=-x\pmod5\) is a bijection, but 0 has period 1 and every nonzero initial value has period 2.

### 3. Binary Fast Exponentiation

#### 3.1 Scanning Exponent Bits from Left to Right

**Proposition D4-P6 (Correctness and multiplication count for binary modular exponentiation; source: Shoup, Version 2.0, §3.4).**

**Model and hypotheses**: Fix \(a\in\mathbb Z\), \(m\ge2\), and a nonnegative integer \(n\). The variable \(r\) always denotes a residue in \(\mathbb Z_m\), and an integer accumulator \(e\) records the exponent scanned so far.

```text
if n = 0, return 1 mod m immediately
otherwise write n in binary and scan from the most significant bit to the least:
    (r, e) ← (1 mod m, 0)
    for the current bit:
        r ← r² mod m
        e ← 2e
        if bit = 1:
            r ← ar mod m
            e ← e + 1
    return r
```

**Conclusion**: The algorithm returns \(a^n\bmod m\). If \(n>0\), its binary length is
\[
L=\lfloor\log_2 n\rfloor+1,
\]
and its number of 1-bits is \(h\). The displayed implementation performs exactly \(L\) modular squarings and \(h\) additional modular multiplications, for a total of \(L+h\le2L\) modular multiplications. Thus, counted in modular multiplications, its running time is \(O(\log n)\) for \(n\ge2\), and its residue-state storage is \(O(1)\), excluding storage of the input itself.

**Proof**: Initially, \(r\equiv a^0\) and \(e=0\). Suppose \(r\equiv a^e\) before a bit is processed. Squaring and updating \(e\leftarrow2e\) give \(r\equiv a^{2e}\). If the current bit is 1, multiplication by \(a\) and the update \(e\leftarrow2e+1\) again give \(r\equiv a^e\). After all bits are scanned, \(e=n\), so the returned residue is correct. Each bit causes exactly one squaring, and only a 1-bit causes one additional multiplication; hence the count is \(L+h\). Apart from the input, only a fixed number of residues and the exponent accumulator are stored. ∎

**What does not follow**: Performing \(O(\log n)\) modular multiplications does not mean that every multiplication takes the same machine time at arbitrary precision. The bit cost of each multiplication depends on the bit length of \(m\) and on the multiplication algorithm. Negative exponents are also outside this proposition, because they require a separate invertibility hypothesis and definition.

#### 3.2 Method M4-3: Organize the Computation by an Exponent Invariant

**Method statement**: Do not merely write “square repeatedly.” Maintaining the exponent \(e\) represented by the bits scanned so far reduces correctness to a loop invariant. If the base is already small, taking the least nonnegative residue at every step also controls the sizes of intermediate integers.

**Classical example**: Compute \(3^{101}\bmod7\). Since
\[
101=(1100101)_2,
\]
we have \(L=7\) and \(h=4\). The bit-by-bit results are
\[
\begin{array}{c|c|c|c}
\text{scanned bits}&e&r&\text{operations in this step}\\ \hline
1&1&3&1^2\cdot3\\
11&3&6&3^2\cdot3\\
110&6&1&6^2\\
1100&12&1&1^2\\
11001&25&3&1^2\cdot3\\
110010&50&2&3^2\\
1100101&101&5&2^2\cdot3
\end{array}
\]
Therefore
\[
\boxed{3^{101}\equiv5\pmod7,}
\]
using \(7+4=11\) modular multiplications, whereas repeatedly multiplying by 3 uses 101 multiplications. This comparison concerns multiplication counts only.

**When it fails**: Treating the exponent itself as the number of iterative steps returns to a linear-time algorithm. Omitting the squaring on a 0-bit breaks the invariant. Evaluating a floating-point power and then rounding can produce an incorrect residue. A right-to-left version must instead retain \(a^{2^i}\); the two invariants must not be mixed.

### 4. Finite Modular Linear Recurrences and Companion Matrices

#### 4.1 The State-Count Bound and Global Invertibility

Fix an order \(k\ge1\), a modulus \(m\ge2\), and coefficients \(c_0,\ldots,c_{k-1}\in\mathbb Z_m\). A \(k\)-th-order modular linear recurrence in this chapter means
\[
a_{n+k}\equiv\sum_{j=0}^{k-1}c_j a_{n+j}\pmod m,
\qquad n\ge0,
\]
with initial values \(a_0,\ldots,a_{k-1}\in\mathbb Z_m\). Following D2-P2, take the complete window state
\[
s_n=(a_n,a_{n+1},\ldots,a_{n+k-1})^T\in\mathbb Z_m^k.
\]
Its transition is
\[
T(u_0,\ldots,u_{k-1})=
\left(u_1,\ldots,u_{k-1},\sum_{j=0}^{k-1}c_j u_j\right)\pmod m.
\]

**Proposition D4-P7 (The finite-state bound and global pure-periodicity criterion; finite-periodicity background: Shoup, Version 2.0, §18.1, Example 18.1; proof supplied here).**

**Conclusions**:

1. The state orbit from any initial value has canonical parameters \((\mu,\lambda)\) satisfying
   \[
   \boxed{\mu+\lambda\le m^k.}
   \]
2. The state orbit from **every** initial value is purely periodic if and only if
   \[
   \gcd(c_0,m)=1.
   \]

**Proof**: The state space \(\mathbb Z_m^k\) has exactly \(m^k\) states, so the first assertion follows directly from D3-P1 and D3-P2.

If \(c_0\) is invertible and \(k\ge2\), the first \(k-1\) coordinates of the next state recover \(u_1,\ldots,u_{k-1}\). From its last coordinate \(v\), one then recovers
\[
u_0\equiv c_0^{-1}\left(v-\sum_{j=1}^{k-1}c_j u_j\right)\pmod m.
\]
When \(k=1\), the predecessor is simply \(c_0^{-1}v\). Thus \(T\) has an inverse, and D3-P5 shows that every orbit is purely periodic.

Conversely, if \(d=\gcd(c_0,m)>1\), put \(w=m/d\). The zero state and the distinct state \((w,0,\ldots,0)^T\) both map to the zero state, because \(c_0w=(c_0/d)m\equiv0\pmod m\). Hence \(T\) is not a bijection, and D3-P5 rules out pure periodicity for every state. ∎

**What does not follow**: The number \(m^k\) is only a worst-case bound for the first repetition, not an actual period formula. Invertibility of \(c_0\) makes every state purely periodic, but does not put every state on one cycle or give every state the same least period. Noninvertibility of \(c_0\) rules out only global pure periodicity; selected initial values may still be purely periodic.

#### 4.2 Column-Vector Companion Matrices and Binary Matrix Powering

**Proposition D4-P8 (Companion-matrix powering; matrix background: Shoup, Version 2.0, §14.1; cost convention: §14.6).**

**Model and hypotheses**: For the recurrence above, define
\[
A=
\begin{pmatrix}
0&1&0&\cdots&0\\
0&0&1&\cdots&0\\
\vdots&\vdots&\vdots&\ddots&\vdots\\
0&0&0&\cdots&1\\
c_0&c_1&c_2&\cdots&c_{k-1}
\end{pmatrix}
\pmod m.
\]
The first \(k-1\) rows are shift rows, and the last row is \((c_0,\ldots,c_{k-1})\).

**Conclusion**: For every \(n\ge0\),
\[
\boxed{s_{n+1}=As_n\pmod m,\qquad s_n=A^ns_0\pmod m,}
\]
where \(A^0=I\). Binary matrix powering with naive matrix multiplication computes \(s_n\) using
\[
O(k^3\log(n+2))
\]
modular multiplications and \(O(k^2)\) matrix-residue storage units; the final multiplication by \(s_0\) uses another \(O(k^2)\) modular multiplications.

**Proof**: Compute \(As_n\) directly. Its first \(k-1\) coordinates are \(a_{n+1},\ldots,a_{n+k-1}\), and its last coordinate is \(\sum_jc_j a_{n+j}\equiv a_{n+k}\). It therefore equals \(s_{n+1}\). Induction on \(n\), using associativity of matrix multiplication, gives \(s_n=A^ns_0\).

Binary powering decomposes \(n\) into at most \(O(\log(n+2))\) binary digits, with a constant number of matrix squarings or conditional multiplications per digit. Naively forming every entry of a product of two \(k\times k\) matrices uses \(k\) multiplications per entry, hence \(O(k^3)\) modular multiplications in total. Storing the current result matrix and the base matrix takes \(O(k^2)\) residues; exponent digits and a fixed number of work variables do not change that order. ∎

**Running example C**: Consider
\[
a_{n+2}=5a_{n+1}-6a_n,\qquad a_0=2,\qquad a_1=5.
\]
Modulo 7, \(c_0=-6\equiv1\) and \(c_1=5\). Its first 12 terms are
\[
2,5,6,0,6,2,2,5,6,0,6,2.
\]
Thus the initial state \(s_0=(2,5)^T\) first returns at \(n=6\), giving \((\mu,\lambda)=(0,6)\), far below the bound \(7^2=49\). Here
\[
A=\begin{pmatrix}0&1\\1&5\end{pmatrix}\pmod7,
\qquad A^6=I,
\]
and
\[
A^{10}=\begin{pmatrix}5&2\\2&1\end{pmatrix}\pmod7,
\qquad
A^{10}s_0=\begin{pmatrix}6\\2\end{pmatrix}\pmod7.
\]
Consequently, \(a_{10}\equiv6\) and \(a_{11}\equiv2\pmod7\). These fixed matrix identities are `FINITE_COMPUTED local`; the general state bound and invertibility assertion are proved by D4-P7.

#### 4.3 Method M4-4: Fix the Window Before Fixing the Matrix Direction

**Method statement**: Use a four-step interface: write the complete window; write the next window; place the coefficients according to the column-vector convention; and only then use \(A^n\) or fast exponentiation to locate the target term. This aligns the recurrence index, the state index, and the matrix exponent.

**Classical example**: In running example C, the target \(a_{10}\) is the first coordinate of \(s_{10}\), not the first coordinate of \(A^{11}s_0\). From \(A^{10}s_0=(6,2)^T\), one obtains both \(a_{10}=6\) and \(a_{11}=2\), and the original recurrence can then check subsequent terms directly.

**When it fails**: Writing the state as a row vector while still right-multiplying by the same \(A\) usually gives the wrong orientation. Recording only one output value while omitting the other window coordinates does not supply the first-order state transition above. Confusing \(n\) in \(s_n=A^ns_0\) with the target term \(a_{n+k-1}\) shifts the answer. Faster matrix algorithms also require their cost model to be stated afresh when their constants or asymptotic exponents change.

### 5. Fibonacci Matrices and Doubling

#### 5.1 From Matrix Powers to Two Identities

Throughout this section,
\[
F_0=0,\qquad F_1=1,\qquad F_{n+2}=F_{n+1}+F_n\quad(n\ge0).
\]

**Proposition D4-P9 (The Fibonacci matrix formula and doubling identities; recurrence background: Graham–Knuth–Patashnik 1994; matrix tools: Shoup, Version 2.0, §14.1; proof supplied here).**

**Conclusion**: Let
\[
Q=\begin{pmatrix}1&1\\1&0\end{pmatrix}.
\]
For every \(n\ge1\),
\[
\boxed{Q^n=
\begin{pmatrix}
F_{n+1}&F_n\\
F_n&F_{n-1}
\end{pmatrix}.}
\]
Moreover, for every \(r\ge0\),
\[
\boxed{F_{2r}=F_r(2F_{r+1}-F_r),\qquad
F_{2r+1}=F_r^2+F_{r+1}^2.}
\]

**Proof**: At \(n=1\), the right-hand side of the matrix formula is exactly \(Q\). If it holds at \(n\), then
\[
Q^{n+1}=Q^nQ=
\begin{pmatrix}
F_{n+1}+F_n&F_{n+1}\\
F_n+F_{n-1}&F_n
\end{pmatrix}
=
\begin{pmatrix}
F_{n+2}&F_{n+1}\\
F_{n+1}&F_n
\end{pmatrix},
\]
which completes the induction.

For \(r\ge1\), compare corresponding entries in \(Q^{2r}=(Q^r)^2\). The upper-left entry gives
\[
F_{2r+1}=F_{r+1}^2+F_r^2.
\]
The upper-right entry gives
\[
F_{2r}=F_{r+1}F_r+F_rF_{r-1}
=F_r(F_{r+1}+F_{r-1})
=F_r(2F_{r+1}-F_r),
\]
where the last step uses \(F_{r-1}=F_{r+1}-F_r\). At \(r=0\), the two doubling formulas reduce to \(F_0=0\) and \(F_1=1\), so they hold for every \(r\ge0\). ∎

**What does not follow**: The matrix formula itself gives no least period for Fibonacci numbers modulo \(m\). Nor is the standard matrix proof represented as the only possible proof or as the historically first proof of these identities.

#### 5.2 Method M4-5: A Doubling Algorithm That Keeps an Adjacent Pair

**Proposition D4-P10 (The Fibonacci doubling algorithm; correctness and operation count proved here).**

**Model and hypotheses**: Given \(n\ge0\) and a modulus \(m\ge2\), maintain
\[
(u,v)\equiv(F_e,F_{e+1})\pmod m.
\]
Start with \((u,v)=(0,1)\) and \(e=0\), and scan the binary digits of \(n\) from left to right; if \(n=0\), return 0 immediately.

```text
for each bit:
    p ← u(2v - u) mod m
    q ← (u² + v²) mod m
    if bit = 0:
        (u, v) ← (p, q)
        e ← 2e
    otherwise:
        (u, v) ← (q, p + q mod m)
        e ← 2e + 1
return u
```

**Conclusion**: The algorithm returns \(F_n\bmod m\). If \(n>0\) has bit length \(L\), each bit requires at most three modular multiplications. Thus the algorithm uses at most \(3L\) modular multiplications, \(O(L)\) modular additions or subtractions, and \(O(1)\) residue-state storage.

**Proof**: D4-P9 gives \(p\equiv F_{2e}\) and \(q\equiv F_{2e+1}\). If the current bit is 0, the new exponent is \(2e\), and the adjacent pair is exactly \((p,q)\). If the current bit is 1, the new exponent is \(2e+1\), and the adjacent pair is
\[
(F_{2e+1},F_{2e+2})=(q,p+q)\pmod m.
\]
The loop invariant therefore persists, and at termination \(e=n\) and \(u\equiv F_n\). Each bit uses one multiplication for \(p\) and two squarings for \(q\); a 1-bit adds only one further addition. The stated counts follow. ∎

**Classical example**: Compute \(F_{20}\) and \(F_{21}\). One doubling from \(F_{10}=55\) and \(F_{11}=89\) gives
\[
F_{20}=55(2\cdot89-55)=55\cdot123=6765,
\]
\[
F_{21}=55^2+89^2=10946.
\]
Therefore
\[
\boxed{F_{20}\equiv765\pmod{1000},\qquad F_{21}\equiv946\pmod{1000}.}
\]
Starting from \((0,1)\) and scanning \(20=(10100)_2\), the successive retained pairs are
\[
(1,1),\ (1,2),\ (5,8),\ (55,89),\ (6765,10946).
\]
If all arithmetic is performed modulo 1000, the last pair is written \((765,946)\).

**When it fails**: This constant-state algorithm depends on the particular Fibonacci doubling identities and does not transfer directly to an arbitrary linear recurrence; D4-P8 remains available in the general case. If the goal is the full integer rather than a residue modulo \(m\), large-integer bit lengths must be counted separately. Negative indices require a separate definition and are outside this algorithm.

### 6. Unified Check Table and Evidence Boundaries

#### 6.1 Fixed Instances

The following table collects the fixed instances used in this chapter. Every row can be rechecked by the chapter's independent verification program; each result applies only to the displayed parameters.

| Instance | Exact result | Canonical parameters or target | Evidence type |
|---|---|---|---|
| \(T(x)=5x+3\pmod8\), \(x_0=0\) | \(0,3,2,5,4,7,6,1,0\) | \((\mu,\lambda)=(0,8)\) | `FINITE_COMPUTED local`; global pure periodicity also has the general proof in D4-P5 |
| \(T(x)=2x+1\pmod4\), \(x_0=0\) | \(0,1,3,3,\ldots\) | \((\mu,\lambda)=(2,1)\) | `FINITE_COMPUTED local`; non-bijectivity also has the general proof in D4-P5 |
| \(3^{101}\bmod7\) | \(101=(1100101)_2\), 11 modular multiplications | result 5 | `FINITE_COMPUTED local`; algorithmic correctness also has the general proof in D4-P6 |
| The modulo-7 recurrence in running example C | \(A^6=I\), \(A^{10}s_0=(6,2)^T\) | \((\mu,\lambda)=(0,6)\), \(a_{10}=6\) | `FINITE_COMPUTED local`; \(49\) is only a general bound |
| Fibonacci modulo 6 | The state \((0,1)\) first returns at \(n=24\) | \((\mu,\lambda)=(0,24)<36\) | `FINITE_COMPUTED local` |
| Fibonacci terms 20 and 21 | \((6765,10946)\) | modulo 1000, \((765,946)\) | `FINITE_COMPUTED local`; the identities also have the general proof in D4-P9 |

The complete first-period prefix of Fibonacci modulo 6 is
\[
0,1,1,2,3,5,2,1,3,4,1,5,0,5,5,4,3,1,4,5,3,2,5,1,0,1,
\]
listing \(F_0,\ldots,F_{25}\bmod6\) in order. Zero occurs at \(n=0,12,24\), with following terms 1, 5, and 1 respectively; only \(n=24\) recreates the state \((0,1)\). Since these 24 adjacent states are pairwise distinct, the least state period of this fixed instance is exactly 24. This finite list implies no Pisano-period formula for other moduli.

#### 6.2 Evidence Layers

1. **General proofs**: The quantifiers, models, and hypotheses of D4-P1–D4-P10 appear in their statements, and no program output replaces a logical step in their proofs.
2. **Exact finite computations**: These use only integer remainders, finite orbits, fixed matrices, and exact integer squaring. Every value is reproducible, but its force is limited to the listed instance.
3. **Evidence not used in this round**: There are no floating-point experiments, external computer-assisted proofs, preprint claims, or open-status assertions.
4. **No unauthorized upgrades**: Period 24 modulo 6 implies nothing about arbitrary moduli; return of one fixed matrix modulo 7 does not give every second-order recurrence period 6; and finitely many fast-exponentiation samples establish no empirical law of bit complexity.

### 7. Exercises

**Exercise D4-E1 (Residues of negative integers)**. For \(a=-101\) and \(m=12\), find \(q,r\) in division with remainder, and compute \(\rho_{12}(a+25)\) and \(\rho_{12}(7a)\).

**Exercise D4-E2 (Extended Euclid)**. Compute \(17^{-1}\bmod43\), and solve \(17x\equiv5\pmod{43}\).

**Exercise D4-E3 (The projection condition)**. Verify separately that \(f(x)=-x\) and \(f(x)=x^2\) satisfy the congruence-compatibility condition in D4-P3 for every \(m\ge2\), whereas \(f(x)=\lfloor x/2\rfloor\) does not satisfy it modulo 2. For the first two functions, give the original parameters and the modulo-2 projected parameters at the initial values used in the chapter.

**Exercise D4-E4 (The zero-denominator trap)**. Let \(x_{n+1}\equiv x_n+7\pmod{15}\) and \(x_0=4\). Find \(x_{100}\), and explain why the geometric-sum formula that divides by \(a-1\) cannot be used directly.

**Exercise D4-E5 (Global and local affine behavior)**. Consider
\[
T_1(x)=5x+1\pmod{12},\qquad T_2(x)=3x+1\pmod{12}.
\]
Determine whether each map makes every initial value purely periodic. Find the canonical parameters of the orbit from 0, and for the non-bijective map find a pair of colliding states.

**Exercise D4-E6 (Fast-exponentiation count)**. Compute \(7^{127}\bmod{20}\) by binary fast exponentiation. Give the bit length, the number of 1-bits, and the total modular-multiplication count of the chapter's left-to-right implementation. Independently check the result with a short cycle.

**Exercise D4-E7 (A bound is not a period)**. Consider the modulo-5 recurrence
\[
a_{n+3}\equiv a_{n+2}+2a_{n+1}+3a_n\pmod5.
\]
Give the size of the state space, the general bound for the first repetition, and decide whether every initial value is purely periodic. Without further computation, do not claim that the actual period equals that bound.

**Exercise D4-E8 (Companion-matrix orientation)**. For the recurrence in D4-E7 and the initial state \(s_0=(1,0,2)^T\), write the column-vector companion matrix \(A\), compute \(s_1,s_2\), and check them term by term with the original recurrence.

**Exercise D4-E9 (Noninvertibility still permits purely periodic points)**. Consider
\[
a_{n+2}\equiv2a_{n+1}+2a_n\pmod4.
\]
Find two distinct window states with the same image, and then exhibit a purely periodic initial state. Use these to explain the distinction between the global criterion and a local orbit.

**Exercise D4-E10 (Substitution into doubling)**. Given \(F_{12}=144\) and \(F_{13}=233\), use D4-P9 to compute \(F_{24},F_{25}\), and give their residues modulo 1000.

**Exercise D4-E11 (A complete cycle check at a fixed modulus)**. Using the Fibonacci modulo-6 prefix listed in §6.1, prove that the state period from \((0,1)\) is 24, rather than merely proving that “24 is a period.” Explain why the bound 36 is not an answer.

**Exercise D4-E12 (Two algorithmic counting conventions)**. For \(k=2\) and exponent bit length \(L\), suppose generic binary matrix powering performs at most \(2L\) matrix multiplications, and one naive multiplication of \(2\times2\) matrices uses 8 modular multiplications. At most how many modular multiplications does the matrix stage use? Compare this with the at-most-\(3L\) count for Fibonacci doubling, and explain why this comparison alone does not prove that the observed running time is necessarily faster.

### 8. Solutions

**Solution to D4-E1**: Division with remainder gives
\[
-101=12\cdot(-9)+7,
\]
so \(q=-9\) and \(r=7\). By congruence compatibility,
\[
a+25\equiv7+1\equiv8\pmod{12},\qquad7a\equiv49\equiv1\pmod{12}.
\]
The requested residues are therefore 8 and 1.

**Solution to D4-E2**: Euclid's algorithm gives
\[
43=2\cdot17+9,\qquad17=1\cdot9+8,\qquad9=1\cdot8+1.
\]
Back-substitution yields
\[
1=9-8=2\cdot9-17=2\cdot43-5\cdot17.
\]
Thus \(17^{-1}\equiv-5\equiv38\pmod{43}\). Consequently,
\[
x\equiv38\cdot5=190\equiv18\pmod{43}.
\]
Check: \(17\cdot18=306=7\cdot43+5\).

**Solution to D4-E3**: If \(u\equiv v\pmod m\), then \(-u\equiv-v\pmod m\), and multiplicative compatibility gives \(u^2\equiv v^2\pmod m\). Thus the first two functions can be projected. For the floor function, \(0\equiv2\pmod2\), but \(\lfloor0/2\rfloor=0\) and \(\lfloor2/2\rfloor=1\) are not congruent, so no successor can be defined from the modulo-2 residue alone. The respective parameters are
\[
-x:\ (\mu,\lambda)=(0,2),\quad(\bar\mu,\bar\lambda)=(0,1);
\]
\[
x^2:\ (\mu,\lambda)=(1,1),\quad(\bar\mu,\bar\lambda)=(0,1).
\]

**Solution to D4-E4**: Here \(a=1\), and the unified closed form gives
\[
x_{100}\equiv4+100\cdot7=704\equiv14\pmod{15}.
\]
Since \(a-1=0\), it has no inverse modulo 15. Even a formal expression \((a^{100}-1)/(a-1)\) would become \(0/0\). The finite sum \(\sum_{j=0}^{99}1=100\) remains valid throughout.

**Solution to D4-E5**: For \(T_1\), \(\gcd(5,12)=1\), so every initial value is purely periodic. From 0, the orbit is
\[
0,1,6,7,0,\ldots,
\]
and the four states are distinct, giving canonical parameters \((0,4)\). For \(T_2\), \(\gcd(3,12)=3\), so not every initial value is purely periodic. From 0, the orbit is
\[
0,1,4,1,4,\ldots,
\]
with canonical parameters \((1,2)\). One collision is \(T_2(0)=T_2(4)=1\). The initial values on the cycle containing 1 and 4 are purely periodic, whereas 0 lies on the tail.

**Solution to D4-E6**: Since \(127=(1111111)_2\), we have \(L=7\) and \(h=7\). The chapter's implementation performs \(L+h=14\) modular multiplications and returns 3. For an independent check,
\[
7^2\equiv9\pmod{20},\qquad7^4\equiv81\equiv1\pmod{20},
\]
and \(127=4\cdot31+3\). Hence
\[
7^{127}\equiv(7^4)^{31}7^3\equiv343\equiv3\pmod{20}.
\]
The two computations agree; the short-cycle check serves only this fixed base and modulus and does not replace the general algorithm proof.

**Solution to D4-E7**: A state is a triple in \(\mathbb Z_5^3\), so there are \(5^3=125\) states. Every initial value therefore has canonical parameters satisfying \(\mu+\lambda\le125\). Here \(c_0=3\) and \(\gcd(3,5)=1\), so D4-P7 shows that every initial state is purely periodic: \(\mu=0\) and \(\lambda\le125\). The actual least period must still be computed separately and may not be asserted to equal 125.

**Solution to D4-E8**: The coefficient order is \((c_0,c_1,c_2)=(3,2,1)\), so
\[
A=\begin{pmatrix}
0&1&0\\
0&0&1\\
3&2&1
\end{pmatrix}\pmod5.
\]
From \(a_0=1,a_1=0,a_2=2\), we obtain
\[
a_3\equiv3\cdot1+2\cdot0+1\cdot2\equiv0\pmod5,
\]
and hence \(s_1=(0,2,0)^T\). Next,
\[
a_4\equiv3\cdot0+2\cdot2+1\cdot0\equiv4\pmod5,
\]
so \(s_2=(2,0,4)^T\). These agree with direct matrix multiplication by \(As_0\) and \(As_1\).

**Solution to D4-E9**: The state transition is \(T(u,v)=(v,2v+2u)\pmod4\). The zero state \((0,0)^T\) and the nonzero state \((2,0)^T\) both map to \((0,0)^T\), so \(T\) is not invertible. The zero initial state itself generates the constant zero orbit, which is purely periodic with least period 1. Thus noninvertibility of \(c_0=2\) rules out “every state is purely periodic,” not “no state is purely periodic.”

**Solution to D4-E10**: The doubling formulas give
\[
F_{24}=144(2\cdot233-144)=144\cdot322=46368,
\]
\[
F_{25}=144^2+233^2=20736+54289=75025.
\]
Their residues modulo 1000 are therefore 368 and 25.

**Solution to D4-E11**: The prefix shows \((F_{24},F_{25})\equiv(0,1)\pmod6\), so 24 is a period from the initial state. To prove minimality, inspect the adjacent states at \(n=0,\ldots,23\); they are pairwise distinct. More directly, within this prefix zero occurs only at \(n=0,12\), with next terms 1 and 5 respectively, so no second \((0,1)\) occurs before \(n=24\). The deterministic transition then repeats the same cycle, and the least period is exactly 24. The bound 36 uses only the total state count and none of the structure of this particular transition.

**Solution to D4-E12**: The matrix stage uses at most
\[
(2L)\cdot8=16L
\]
modular multiplications, while Fibonacci doubling uses at most \(3L\). This count shows that the particular identities eliminate much of the work in generic matrix multiplication. It does not yet include modular additions, loop control, memory access, operand bit lengths, or implementation details, and it does not compare constants in different libraries. It therefore supports “fewer counted modular multiplications,” not a universal assertion that “observed running time is necessarily faster.”

### 9. End-of-Chapter Interfaces and Revision History

#### 9.1 Reusable Interfaces Established Here

| Interface | Content | Restriction on later use |
|---|---|---|
| D4-P1–P2 | Residues, congruence arithmetic, modular inverses, and cancellation | Do not cancel a noninvertible coefficient; distinguish lack of an inverse from unsolvability of an equation |
| D4-P3 | Orbit projection for congruence-compatible systems, with \(\bar\mu\le\mu\) and \(\bar\lambda\mid\lambda\) | Projection is not an isomorphism; both tail length and period may shrink |
| D4-P4–P5 | Unified closed form for affine modular iteration and the global pure-periodicity criterion | Never force division by \(a-1\); do not conflate the least periods of different initial values |
| D4-P6 | Binary modular exponentiation in \(O(\log n)\) modular multiplications | Bit complexity is separate; negative exponents additionally require invertibility |
| D4-P7–P8 | The \(m^k\) state bound, invertibility of \(c_0\), and companion-matrix powering | The bound is not a period; column vectors and matrix orientation must agree |
| D4-P9–P10 | Fibonacci matrix formula, doubling identities, and constant-residue-state algorithm | Do not generalize to the same constant-state algorithm for arbitrary recurrences or to arbitrary-modulus periods |

#### 9.2 Boundaries Left Open

A Round-5 method catalog or other later work must not be retroactively described as already completed here. General repeated characteristic roots, non-rational-root extensions, the complete closed-form theory of linear recurrences, analytic generating functions, radii of convergence, asymptotic estimates, real orbits, continuous interval maps, Pollard factorization, randomized heuristics, and average-case performance remain outside this round's closed scope. This chapter completes a local unit only and pre-awards no branch-wide L1/L2/L3/L4 rating for B2.

#### 9.3 Revision History

- **5 December 2026, B2 Round 4, v0.1**: Created the bilingual chapter *Integers, Residues, and Exact Recurrences*. Established D4-P1–D4-P10, Methods M4-1–M4-5, three running-example threads, a fixed-instance check table, and 12 exercises with synchronous solutions. Added the specified-passage interface to Shoup's author-public Version 2.0. Orbit projection, affine pure periodicity, state invertibility, companion matrices, and Fibonacci doubling are proved within this chapter's models; every fixed numerical result is registered only as `FINITE_COMPUTED local`.
