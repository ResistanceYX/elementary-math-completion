# L3-A-S 完整证明

## 中文版

- **项目**：初等数学补完计划／B1 组合对策论
- **轮次**：R2
- **日期**：2026-12-05
- **对象**：固定有限减法集游戏的 Grundy 层级一阶理论
- **证明状态**：`PROOF_COMPLETE_PENDING_ROUND_2_REVIEW`
- **外部依赖**：经典 Presburger 判定定理；不冒充本项目新证
- **原创性**：`NON_ORIGINALITY_CONSERVATIVE`；有限减法集周期性与 Presburger 方法均有经典先例
- **评级**：本文本身不提前授级；由第二轮敌对复核与闭合裁决另行决定

### 1. 冻结对象与记号

设 \(S\subseteq\mathbb Z_{>0}\) 非空有限，记
\[
m=|S|,\qquad M=\max S,\qquad \mathbb N=\{0,1,2,\ldots\}.
\]
位置为自然数 \(n\)，合法移动为 \(n\mapsto n-s\)，其中 \(s\in S\) 且 \(s\le n\)。定义
\[
g_S(0)=0,\qquad
 g_S(n)=\operatorname{mex}\{g_S(n-s):s\in S,\ s\le n\}\quad(n>0).
\]
对 \(0\le k\le m\)，令
\[
A_{S,k}=\{n\in\mathbb N:g_S(n)=k\},
\]
并研究结构
\[
\mathfrak M_S=(\mathbb N,0,1,+,<,(A_{S,k})_{0\le k\le m}).
\]
语言带相等，项仅由变量、\(0\)、\(1\)、\(+\) 构成；原子公式为算术相等、\(<\) 和 \(A_{S,k}(t)\)；允许经典一阶量词与布尔联结词。所有量词遍历 \(\mathbb N\)。

记标准 Presburger 结构为
\[
\mathfrak P=(\mathbb N,0,1,+,<).
\]
自然数常数 \(\bar n\) 是 \(0,1,+\) 的有限语法缩写；固定正整数 \(p\) 乘以变量 \(q\) 写成
\[
p\cdot q:=\underbrace{q+\cdots+q}_{p\text{ 次}},
\]
也只是重复加法的缩写，而非加入乘法原语。

### 2. 引理 1：递推良定义与值域有界

**命题。** 对每个 \(n\in\mathbb N\)，\(g_S(n)\) 良定义，且 \(0\le g_S(n)\le m\)。

**证明。** 对 \(n\) 作强归纳。\(n=0\) 时，\(g_S(0)=0\)。设所有 \(j<n\) 的 \(g_S(j)\) 已定义且位于 \(\{0,\ldots,m\}\)。因为每个 \(s\in S\) 为正整数，满足 \(s\le n\) 的移动前驱 \(n-s\) 都小于 \(n\)，故递推右侧完全由归纳假设确定。

满足 \(s\le n\) 的规则至多 \(m\) 条，所以
\[
B_n:=\{g_S(n-s):s\in S,\ s\le n\}
\]
至多含 \(m\) 个不同自然数。mex 是有限自然数集合的最小非负排除值，因而存在且非负。若 \(\operatorname{mex}B_n\ge m+1\)，则 \(0,1,\ldots,m\) 这 \(m+1\) 个值全属于 \(B_n\)，与 \(|B_n|\le m\) 矛盾。因此 \(g_S(n)=\operatorname{mex}B_n\le m\)。归纳完成。∎

**推论。** 任意连续 \(M\) 个 Grundy 值组成的窗口只属于有限集合 \(\{0,\ldots,m\}^M\)。某些 \(A_{S,k}\) 可以为空，证明不得假设所有层级均出现。

### 3. 引理 2：窗口搜索必定终止

定义
\[
W_S(n)=(g_S(n-M+1),\ldots,g_S(n)),\qquad n\ge M-1.
\]
令 \(B=(m+1)^M\)。

**命题。** 从 \(n=M-1\) 起依次登记 \(W_S(n)\)，在至多 \(B+1\) 个窗口内必出现重复。若当前端点 \(b\) 是首次发现重复时的端点，则
\[
b\le M-1+B.
\]

**证明。** 由引理 1，至多存在 \(B\) 个不同窗口。依次考察
\[
n=M-1,M,\ldots,M-1+B,
\]
共 \(B+1\) 个窗口。由鸽巢原理，至少两个相等。算法在每步只计算一个有限递推值及一个有限窗口，因而必在有限步内停止。上界由最后一个端点直接得到。特别地，\(M=1\) 时序列从 \(n=0\) 开始，初始窗口 \(W_S(0)=(0)\) 必须登记。∎

### 4. 引理 3：重复窗口产生最终周期

**命题。** 若 \(M-1\le a<b\) 且 \(W_S(a)=W_S(b)\)，令
\[
p=b-a>0,\qquad N=a-M+1\ge0,
\]
则
\[
g_S(j+p)=g_S(j)\qquad\text{对所有 }j\ge N.
\]

**证明。** 对 \(j\ge N\) 作强归纳。

**基例：\(N\le j\le a\)。** 写 \(j=N+i\)，其中 \(0\le i\le M-1\)。由 \(N=a-M+1\) 得
\[
j=a-M+1+i,\qquad j+p=b-M+1+i.
\]
因此 \(g_S(j)\) 与 \(g_S(j+p)\) 分别是 \(W_S(a)\) 与 \(W_S(b)\) 的第 \(i\) 个坐标。两窗口相等，故 \(g_S(j+p)=g_S(j)\)。基例共有 \(M\) 个，无负下标。

**归纳步：\(j>a\)。** 假设对所有满足 \(N\le u<j\) 的 \(u\)，已有 \(g_S(u+p)=g_S(u)\)。因为
\[
j\ge a+1\ge M,
\]
对每个 \(s\in S\) 都有 \(s\le M\le j\)，当然也有 \(s\le j+p\)。所以位置 \(j\) 与 \(j+p\) 的全部规则移动均合法，递推可写为
\[
g_S(j)=\operatorname{mex}\{g_S(j-s):s\in S\},
\]
\[
g_S(j+p)=\operatorname{mex}\{g_S(j+p-s):s\in S\}.
\]
对每个 \(s\in S\)，由 \(1\le s\le M\) 得
\[
N\le j-M\le j-s<j.
\]
故 \(u=j-s\) 满足归纳假设，即
\[
g_S(j+p-s)=g_S((j-s)+p)=g_S(j-s).
\]
逐条规则相等推出两个 mex 的输入集合相等；对同一有限集合取 mex 的结果唯一，所以 \(g_S(j+p)=g_S(j)\)。归纳完成。∎

**注记 1。** 不需要 \(a,b\) 是第一次重复，也不需要 \(N,p\) 最小。任意满足条件的重复窗口都给出有效证书。

**注记 2。** 发现重复时，翻译所需的全部值已经算得：前缀下标 \(n<N\) 满足 \(n<a<b\)；周期表最大下标为
\[
N+p-1=(a-M+1)+(b-a)-1=b-M<b.
\]
故无需计算任何未知后缀。

### 5. 引理 4：周期可按任意自然数次迭代

**命题。** 在引理 3 的结论下，对每个 \(q\in\mathbb N\) 与每个 \(y\ge N\)，
\[
g_S(y+qp)=g_S(y).
\]

**证明。** 对 \(q\) 归纳。\(q=0\) 显然。若 \(g_S(y+qp)=g_S(y)\)，令 \(u=y+qp\ge N\)，由引理 3 得
\[
g_S(y+(q+1)p)=g_S(u+p)=g_S(u)=g_S(y+qp)=g_S(y).
\]
归纳完成。∎

### 6. 引理 5：每个 Grundy 层级都有显式 Presburger 定义

固定由引理 2、3 得到的证书 \((N,p)\)。定义有限集合
\[
P_{S,k}=\{n:0\le n<N,\ g_S(n)=k\},
\]
\[
R_{S,k}=\{r:0\le r<p,\ g_S(N+r)=k\}.
\]
构造公式
\[
\tau_{S,k}(x):=
\bigvee_{n\in P_{S,k}}x=\bar n
\ \lor\
\bigvee_{r\in R_{S,k}}\exists q\,
 \bigl(x=\bar N+\bar r+p\cdot q\bigr).
\]
若某一析取为空，将它解释为假；若两者都为空，整个公式即 \(x\ne x\)。每个新引入的 \(q\) 均为约束变量，且公式只使用 \(\mathfrak P\) 的语言。

**命题。** 对每个 \(x\in\mathbb N\)，
\[
x\in A_{S,k}
\quad\Longleftrightarrow\quad
\mathfrak P\models\tau_{S,k}(x).
\]

**证明。先证从左到右。** 设 \(g_S(x)=k\)。

- 若 \(x<N\)，则 \(x\in P_{S,k}\)，第一个析取由分支 \(x=\bar x\) 成立。
- 若 \(x\ge N\)，由自然数带余除法，唯一存在 \(q\in\mathbb N\) 与 \(0\le r<p\)，使
  \[
  x-N=qp+r,\qquad x=N+r+qp.
  \]
  取 \(y=N+r\ge N\)，由引理 4 得
  \[
  g_S(x)=g_S(N+r+qp)=g_S(N+r).
  \]
  左边等于 \(k\)，故 \(r\in R_{S,k}\)，第二个析取的相应分支成立。

**再证从右到左。** 若第一个析取成立，则某个 \(n\in P_{S,k}\) 满足 \(x=n\)，由定义直接有 \(g_S(x)=k\)。若第二个析取成立，则存在 \(r\in R_{S,k}\) 与 \(q\in\mathbb N\)，使 \(x=N+r+qp\)。由 \(r\in R_{S,k}\) 知 \(g_S(N+r)=k\)，再由引理 4 得
\[
g_S(x)=g_S(N+r+qp)=g_S(N+r)=k.
\]
两个方向均完成。∎

**覆盖性补充。** 前缀分支只处理 \(x<N\)，周期分支只产生 \(x\ge N\)。两者合起来覆盖所有自然数，且不会把前缀位置误交给周期公式。

### 7. 引理 6：全部一阶公式可作真值保持消去

对每个谓词原子 \(A_{S,k}(t)\)，将引理 5 中 \(\tau_{S,k}(x)\) 的自由变量 \(x\) 替换为项 \(t\)。为每次出现选择未在原公式、该项及其他已生成公式中出现的新鲜变量 \(q\)，避免变量捕获。算术原子保持不变；翻译对否定、合取、析取、蕴含及量词逐层同态递归。

**命题。** 对该语言中的每个公式 \(\psi\)，上述翻译产生纯 Presburger 公式 \(\tau_S(\psi)\)，并且对自然数变量的每个赋值 \(\sigma\)，
\[
\mathfrak M_S\models\psi[\sigma]
\quad\Longleftrightarrow\quad
\mathfrak P\models\tau_S(\psi)[\sigma].
\]

**证明。** 先注意 \(\mathfrak M_S\) 与 \(\mathfrak P\) 的算术部分完全相同，所以任意原始项 \(t\) 在两结构中的值相同，记为 \(t^\sigma\)。随后对 \(\psi\) 的语法结构作归纳。

1. **算术原子。** 翻译不变，而两结构对等号、\(0,1,+,<\) 的解释相同，故结论显然。
2. **谓词原子 \(A_{S,k}(t)\)。** 有
   \[
   \mathfrak M_S\models A_{S,k}(t)[\sigma]
   \iff t^\sigma\in A_{S,k}.
   \]
   由引理 5，这等价于 \(\mathfrak P\models\tau_{S,k}(x)\) 在 \(x=t^\sigma\) 时成立。项代入与赋值求值的语义定理给出
   \[
   \mathfrak P\models\tau_{S,k}(t)[\sigma].
   \]
   新鲜 \(q\) 保证代入不改变原有自由变量或量词绑定。
3. **布尔联结词。** 各直接子公式满足归纳假设；对否定、合取、析取等逐分支应用语义定义即可。
4. **存在量词。** 若 \(\psi=\exists v\,\eta\)，则
   \[
   \mathfrak M_S\models\psi[\sigma]
   \iff\exists a\in\mathbb N:\ \mathfrak M_S\models\eta[\sigma(v\mapsto a)].
   \]
   对每个修改后的赋值应用归纳假设，右侧等价于
   \[
   \exists a\in\mathbb N:\ \mathfrak P\models\tau_S(\eta)[\sigma(v\mapsto a)],
   \]
   即 \(\mathfrak P\models\exists v\,\tau_S(\eta)[\sigma]\)。
5. **全称量词。** 与存在量词相同，把“存在 \(a\)”换为“对所有 \(a\)”，并逐赋值使用归纳假设。

翻译在有限语法树的每个节点只进行有限构造，故会终止；引理 5 后的公式不再含任何 \(A_{S,k}\)，故结果确为纯 Presburger 公式。∎

**句子推论。** 若 \(\varphi\) 是句子，则无需赋值，得到
\[
\mathfrak M_S\models\varphi
\quad\Longleftrightarrow\quad
\mathfrak P\models\tau_S(\varphi).
\]

### 8. 外部定理：Presburger 判定

采用以下经典外部定理，不在本项目重新证明：

> **Presburger 判定定理。** 存在算法 \(\mathrm{PRES}\)，对 \((\mathbb N,0,1,+,<)\) 的一阶语言中的任意句子 \(\chi\)，在有限步内返回 \(\mathrm{PRES}(\chi)\in\{\mathrm{TRUE},\mathrm{FALSE}\}\)，且
> \[
> \mathrm{PRES}(\chi)=\mathrm{TRUE}
> \quad\Longleftrightarrow\quad
> \mathfrak P\models\chi.
> \]

文献来源为 Presburger 1929 的原始结果及 Christoph Haase，*A survival guide to Presburger arithmetic*，ACM SIGLOG News 5(3)，67–82，2018，DOI `10.1145/3242953.3242964`。这里使用自然数语义；若某个实现采用整数语义，可用 \(x\ge0\) 限制自然数变量，不影响可判定性。本项目不声称实现该算法，也不继承任何未证明的效率结论。

### 9. 主定理：固定理论与统一元算法均可判定

**定理 L3-AS-T。** 对每个非空有限 \(S\subseteq\mathbb Z_{>0}\)，理论
\[
\operatorname{Th}(\mathfrak M_S)
\]
可判定。此外，存在统一算法 \(D(S,\varphi)\)，对每个合法编码的非空有限 \(S\) 和相应语言中的句子 \(\varphi\)，均停机并返回
\[
D(S,\varphi)=\mathrm{TRUE}
\quad\Longleftrightarrow\quad
\mathfrak M_S\models\varphi.
\]

**算法。** \(S\) 以严格递增正整数列表编码，\(\varphi\) 以有限抽象语法树编码；谓词 \(A_{S,k}\) 只须存储其索引 \(k\)，并检查 \(0\le k\le |S|\)。不合法编码由外层解析器拒绝。

```text
D(S, φ):
1. 校验 S 非空、元素严格递增且均为正整数；校验 φ 的语法与谓词索引。
2. 令 m=|S|、M=max S、B=(m+1)^M；从 g_S(0)=0 起按需计算有限前缀。
3. 从 n=M-1 起登记 W_S(n)，直到首次发现 W_S(a)=W_S(b)，a<b。
4. 令 p=b-a、N=a-M+1；由已算值表构造全部 P_{S,k}、R_{S,k}。
5. 以捕获避免方式把 φ 翻译为纯 Presburger 句子 τ_S(φ)。
6. 返回 PRES(τ_S(φ))。
```

**终止性证明。** 第 1 步只扫描有限输入。第 2—3 步由引理 1、2 在 \(b\le M-1+B\) 前停止，且每步只进行有限计算。第 4 步构造有限前缀集与有限残差集；注记 2 保证所有值已经存在。第 5 步由引理 6 在有限语法树上终止。第 6 步由外部 Presburger 判定定理终止。因此 \(D\) 在所有合法输入上停机。∎

**正确性证明。** 对任意合法输入，依次有
\[
D(S,\varphi)=\mathrm{TRUE}
\iff \mathrm{PRES}(\tau_S(\varphi))=\mathrm{TRUE}
\iff \mathfrak P\models\tau_S(\varphi)
\iff \mathfrak M_S\models\varphi.
\]
三个等价分别来自算法第 6 步、外部 Presburger 判定定理和引理 6 的句子推论。由于算法总返回布尔值，这也同时给出 soundness 与 completeness：返回 `TRUE` 的句子必真，真句子必返回 `TRUE`。固定任一 \(S\) 后，把 \(D(S,\cdot)\) 作为 \(\operatorname{Th}(\mathfrak M_S)\) 的判定器，即得第一结论。∎

**语义边界。** “统一”只表示同一个元算法接受不同有限 \(S\)。对象语言仍只量化自然数，没有规则集量化、集合量化或跨结构量化。

### 10. 推论：固定有限析取和的 XOR 关系可判定

固定 \(r\ge1\) 及非空有限规则集 \(S_1,\ldots,S_r\)，令 \(m_i=|S_i|\)，\(V_i=\{0,\ldots,m_i}\)。考虑扩展结构
\[
\mathfrak M_{S_1,\ldots,S_r}=
(\mathbb N,0,1,+,<,(A_{S_i,j})_{1\le i\le r,\ 0\le j\le m_i}).
\]
每个谓词族分别使用自己的周期证书，重复引理 5、6 即可消去全部谓词，所以该扩展结构的完整一阶理论同样可判定。

**固定目标常数 \(k\)。** 关系
\[
g_{S_1}(n_1)\oplus\cdots\oplus g_{S_r}(n_r)=k
\]
由以下公式定义：
\[
\Phi_k(n_1,\ldots,n_r):=
\bigvee_{\substack{(j_1,\ldots,j_r)\in V_1\times\cdots\times V_r\\j_1\oplus\cdots\oplus j_r=k}}
\ \bigwedge_{i=1}^{r}A_{S_i,j_i}(n_i).
\]

**证明。** 若位置向量 \((n_1,\ldots,n_r)\) 的 XOR 关系成立，取实际值 \(j_i=g_{S_i}(n_i)\)。由引理 1，\(j_i\in V_i\)，且其 XOR 为 \(k\)，所以对应析取分支的每个合取项均成立。反之，若某分支成立，则每个 \(A_{S_i,j_i}(n_i)\) 给出 \(g_{S_i}(n_i)=j_i\)，而该分支已检查 \(j_1\oplus\cdots\oplus j_r=k\)，故原关系成立。∎

**目标 \(k\) 为变量。** 定义有限集合
\[
C=\{j_1\oplus\cdots\oplus j_r:(j_1,\ldots,j_r)\in V_1\times\cdots\times V_r\}.
\]
所需公式为
\[
\Phi(n_1,\ldots,n_r,k):=
\bigvee_{c\in C}\left(k=\bar c\ \land\
 \bigvee_{\substack{(j_1,\ldots,j_r)\in V_1\times\cdots\times V_r\\j_1\oplus\cdots\oplus j_r=c}}
 \ \bigwedge_{i=1}^{r}A_{S_i,j_i}(n_i)\right).
\]
从左到右时，实际 XOR 值 \(c\) 属于 \(C\)，故相应外层分支成立；从右到左时，外层分支同时固定 \(k=c\) 与值向量，内层分支给出 XOR 为 \(c\)。两个方向与常数情形相同。∎

若再调用项目已冻结的 SG 析取和定理，上述数值关系可解释为相应固定有限析取和游戏的 Grundy 值关系；本推论本身不重新证明 SG 定理。它不覆盖对象语言中的可变 \(r\)、堆列表量化、耦合移动、任意组合算子或最优策略综合。

### 11. 三个回归样例

| 规则集 | Grundy 序列与证书 | Presburger 解释 |
|---|---|---|
| \(S=\{1\}\) | \(0,1,0,1,\ldots\)；\(N=0,p=2\) | \(A_{S,0}(x)\iff2\mid x\)，\(A_{S,1}(x)\iff2\mid x+1\) |
| \(S=\{2\}\) | \(0,0,1,1,\ldots\)；\(N=0,p=4\) | \(A_{S,0}\) 的模 4 残差为 \(0,1\)，\(A_{S,1}\) 为 \(2,3\) |
| \(S=\{1,3\}\) | \(0,1,0,1,\ldots\)；\(N=0,p=2\) | \(A_{S,0}\) 为偶数，\(A_{S,1}\) 为奇数，\(A_{S,2}=\varnothing\)，故 \(\tau_{S,2}(x)\equiv x\ne x\) |

这里 \(2\mid x\) 与模残差均可由存在量词和重复加法写出。样例只作回归检查，不参与无限序列证明。

### 12. 结论归属与禁止推论

本证明在数学上由经典的有限状态周期性、带余除法和 Presburger 可判定性组成。项目内可审计的新增内容是精确规格、统一算法组织、完整下标与量词证明及敌对复核，不据此主张学界原创。

即使闭合复核通过，也不得推出：

1. L3-A 整体或 B1 组合对策论已达到 L3；
2. 一般 LIA 可定义无偏博弈的完整理论可判定；
3. Grundy’s game、一般 octal games 或无限减法集具有最终周期性；
4. 可变堆数、任意耦合、多维、有偏、loopy、misère 或含乘法扩张可判定；
5. 本算法具有多项式时间、实用性或最优复杂度；
6. 已完成 Lean 形式化、外部同行评审或高水平 AI for Math 论文成果。

# Complete Proofs for L3-A-S

## English Version

- **Project**: Elementary Mathematics Completion Project / B1 Combinatorial Game Theory
- **Round**: R2
- **Date**: 2026-12-05
- **Object**: the first-order theory of Grundy strata for games with a fixed finite subtraction set
- **Proof status**: `PROOF_COMPLETE_PENDING_ROUND_2_REVIEW`
- **External dependency**: the classical Presburger decision theorem, not represented as a new project proof
- **Originality**: `NON_ORIGINALITY_CONSERVATIVE`; both finite-subtraction periodicity and Presburger methods have classical precedents
- **Rating**: this document confers no rating in advance; the Round 2 adversarial review and closure decision address it separately

### 1. Frozen objects and notation

Let \(S\subseteq\mathbb Z_{>0}\) be nonempty and finite, and write
\[
m=|S|,\qquad M=\max S,\qquad \mathbb N=\{0,1,2,\ldots\}.
\]
Positions are naturals \(n\), and legal moves are \(n\mapsto n-s\), where \(s\in S\) and \(s\le n\). Define
\[
g_S(0)=0,\qquad
 g_S(n)=\operatorname{mex}\{g_S(n-s):s\in S,\ s\le n\}\quad(n>0).
\]
For \(0\le k\le m\), let
\[
A_{S,k}=\{n\in\mathbb N:g_S(n)=k\},
\]
and study the structure
\[
\mathfrak M_S=(\mathbb N,0,1,+,<,(A_{S,k})_{0\le k\le m}).
\]
The language has equality. Terms are built only from variables, \(0\), \(1\), and \(+\); atomic formulas are arithmetic equalities, \(<\), and \(A_{S,k}(t)\); classical first-order quantifiers and Boolean connectives are allowed. Every quantifier ranges over \(\mathbb N\).

Write the standard Presburger structure as
\[
\mathfrak P=(\mathbb N,0,1,+,<).
\]
A natural constant \(\bar n\) is a finite syntactic abbreviation using \(0,1,+\). Multiplication of a variable \(q\) by a fixed positive integer \(p\) is written
\[
p\cdot q:=\underbrace{q+\cdots+q}_{p\text{ times}},
\]
which is also only repeated-addition notation, not a new multiplication primitive.

### 2. Lemma 1: the recurrence is well-defined and bounded

**Statement.** For every \(n\in\mathbb N\), \(g_S(n)\) is well-defined and \(0\le g_S(n)\le m\).

**Proof.** Use strong induction on \(n\). For \(n=0\), \(g_S(0)=0\). Assume that \(g_S(j)\) is defined and lies in \(\{0,\ldots,m\}\) for every \(j<n\). Since every \(s\in S\) is positive, every predecessor \(n-s\) with \(s\le n\) is smaller than \(n\); hence the right-hand side of the recurrence is fully determined by the induction hypothesis.

At most \(m\) rules satisfy \(s\le n\), so
\[
B_n:=\{g_S(n-s):s\in S,\ s\le n\}
\]
contains at most \(m\) distinct naturals. The mex of a finite set of naturals is its least nonnegative excluded value, so it exists and is nonnegative. If \(\operatorname{mex}B_n\ge m+1\), then all \(m+1\) values \(0,1,\ldots,m\) belong to \(B_n\), contradicting \(|B_n|\le m\). Thus \(g_S(n)=\operatorname{mex}B_n\le m\), completing the induction. ∎

**Corollary.** Every window of \(M\) consecutive Grundy values belongs to the finite set \(\{0,\ldots,m\}^M\). Some \(A_{S,k}\) may be empty; the proof must not assume that every stratum occurs.

### 3. Lemma 2: window search terminates

Define
\[
W_S(n)=(g_S(n-M+1),\ldots,g_S(n)),\qquad n\ge M-1.
\]
Let \(B=(m+1)^M\).

**Statement.** Registering \(W_S(n)\) successively from \(n=M-1\) must encounter a repetition among at most \(B+1\) windows. If \(b\) is the current endpoint when the first repetition is detected, then
\[
b\le M-1+B.
\]

**Proof.** By Lemma 1, there are at most \(B\) distinct windows. Consider successively
\[
n=M-1,M,\ldots,M-1+B,
\]
which gives \(B+1\) windows. The pigeonhole principle forces two to be equal. Each algorithmic step computes only one finite recurrence value and one finite window, so the search stops after finitely many steps. The displayed bound follows directly from the last endpoint. In particular, when \(M=1\), the sequence begins at \(n=0\), and the initial window \(W_S(0)=(0)\) must be registered. ∎

### 4. Lemma 3: a repeated window yields eventual periodicity

**Statement.** If \(M-1\le a<b\) and \(W_S(a)=W_S(b)\), put
\[
p=b-a>0,\qquad N=a-M+1\ge0.
\]
Then
\[
g_S(j+p)=g_S(j)\qquad\text{for every }j\ge N.
\]

**Proof.** Use strong induction on \(j\ge N\).

**Base cases: \(N\le j\le a\).** Write \(j=N+i\), where \(0\le i\le M-1\). Since \(N=a-M+1\),
\[
j=a-M+1+i,\qquad j+p=b-M+1+i.
\]
Thus \(g_S(j)\) and \(g_S(j+p)\) are respectively coordinate \(i\) of \(W_S(a)\) and \(W_S(b)\). The windows are equal, so \(g_S(j+p)=g_S(j)\). There are exactly \(M\) base cases, with no negative index.

**Induction step: \(j>a\).** Assume \(g_S(u+p)=g_S(u)\) for every \(N\le u<j\). Since
\[
j\ge a+1\ge M,
\]
every \(s\in S\) satisfies \(s\le M\le j\), and hence also \(s\le j+p\). All rule moves are therefore legal at both \(j\) and \(j+p\), and the recurrences become
\[
g_S(j)=\operatorname{mex}\{g_S(j-s):s\in S\},
\]
\[
g_S(j+p)=\operatorname{mex}\{g_S(j+p-s):s\in S\}.
\]
For every \(s\in S\), \(1\le s\le M\) gives
\[
N\le j-M\le j-s<j.
\]
Thus \(u=j-s\) satisfies the induction hypothesis:
\[
g_S(j+p-s)=g_S((j-s)+p)=g_S(j-s).
\]
Equality rule by rule shows that the two mex input sets are equal. Taking the mex of the same finite set gives a unique result, so \(g_S(j+p)=g_S(j)\). This completes the induction. ∎

**Remark 1.** Neither the first repetition nor minimality of \(N,p\) is needed. Any repeated window satisfying the hypotheses gives a valid certificate.

**Remark 2.** When the repetition is found, every value needed for the translation has already been computed. Prefix indices \(n<N\) satisfy \(n<a<b\), and the largest periodic-table index is
\[
N+p-1=(a-M+1)+(b-a)-1=b-M<b.
\]
No unknown suffix must be computed.

### 5. Lemma 4: the period iterates any natural number of times

**Statement.** Under the conclusion of Lemma 3, for every \(q\in\mathbb N\) and every \(y\ge N\),
\[
g_S(y+qp)=g_S(y).
\]

**Proof.** Induct on \(q\). The case \(q=0\) is immediate. If \(g_S(y+qp)=g_S(y)\), put \(u=y+qp\ge N\). Lemma 3 gives
\[
g_S(y+(q+1)p)=g_S(u+p)=g_S(u)=g_S(y+qp)=g_S(y),
\]
completing the induction. ∎

### 6. Lemma 5: every Grundy stratum has an explicit Presburger definition

Fix a certificate \((N,p)\) obtained from Lemmas 2 and 3. Define the finite sets
\[
P_{S,k}=\{n:0\le n<N,\ g_S(n)=k\},
\]
\[
R_{S,k}=\{r:0\le r<p,\ g_S(N+r)=k\}.
\]
Construct the formula
\[
\tau_{S,k}(x):=
\bigvee_{n\in P_{S,k}}x=\bar n
\ \lor\
\bigvee_{r\in R_{S,k}}\exists q\,
 \bigl(x=\bar N+\bar r+p\cdot q\bigr).
\]
An empty disjunction is interpreted as false; if both are empty, the whole formula is \(x\ne x\). Every newly introduced \(q\) is bound, and the formula uses only the language of \(\mathfrak P\).

**Statement.** For every \(x\in\mathbb N\),
\[
x\in A_{S,k}
\quad\Longleftrightarrow\quad
\mathfrak P\models\tau_{S,k}(x).
\]

**Proof. Left to right.** Assume \(g_S(x)=k\).

- If \(x<N\), then \(x\in P_{S,k}\), and the first disjunction holds through the branch \(x=\bar x\).
- If \(x\ge N\), natural-number division with remainder uniquely gives \(q\in\mathbb N\) and \(0\le r<p\) such that
  \[
  x-N=qp+r,\qquad x=N+r+qp.
  \]
  Taking \(y=N+r\ge N\), Lemma 4 yields
  \[
  g_S(x)=g_S(N+r+qp)=g_S(N+r).
  \]
  The left side equals \(k\), so \(r\in R_{S,k}\), and the corresponding branch of the second disjunction holds.

**Right to left.** If the first disjunction holds, then \(x=n\) for some \(n\in P_{S,k}\), and \(g_S(x)=k\) follows directly from its definition. If the second disjunction holds, there are \(r\in R_{S,k}\) and \(q\in\mathbb N\) with \(x=N+r+qp\). Since \(r\in R_{S,k}\), \(g_S(N+r)=k\); Lemma 4 then gives
\[
g_S(x)=g_S(N+r+qp)=g_S(N+r)=k.
\]
Both directions are proved. ∎

**Coverage supplement.** Prefix branches handle only \(x<N\), while periodic branches produce only \(x\ge N\). Together they cover every natural, and no prefix position is incorrectly assigned to the periodic formula.

### 7. Lemma 6: truth-preserving elimination for every first-order formula

For each predicate atom \(A_{S,k}(t)\), substitute the term \(t\) for the free variable \(x\) in \(\tau_{S,k}(x)\) from Lemma 5. Choose a fresh variable \(q\) for each occurrence, unused in the original formula, that term, and previously generated formulas, so that no variable capture occurs. Leave arithmetic atoms unchanged, and recurse homomorphically through negation, conjunction, disjunction, implication, and quantifiers.

**Statement.** For every formula \(\psi\) in the language, this translation produces a pure Presburger formula \(\tau_S(\psi)\), and for every assignment \(\sigma\) of naturals to variables,
\[
\mathfrak M_S\models\psi[\sigma]
\quad\Longleftrightarrow\quad
\mathfrak P\models\tau_S(\psi)[\sigma].
\]

**Proof.** First observe that the arithmetic parts of \(\mathfrak M_S\) and \(\mathfrak P\) are identical. Thus every original term \(t\) has the same value in both structures; call this value \(t^\sigma\). Now use structural induction on \(\psi\).

1. **Arithmetic atoms.** They are unchanged, and equality, \(0,1,+,<\) have the same interpretations in both structures, so the conclusion is immediate.
2. **Predicate atoms \(A_{S,k}(t)\).** We have
   \[
   \mathfrak M_S\models A_{S,k}(t)[\sigma]
   \iff t^\sigma\in A_{S,k}.
   \]
   By Lemma 5, this is equivalent to \(\mathfrak P\models\tau_{S,k}(x)\) when \(x=t^\sigma\). The semantic theorem for term substitution and assignments gives
   \[
   \mathfrak P\models\tau_{S,k}(t)[\sigma].
   \]
   Freshness of \(q\) ensures that substitution changes neither original free variables nor quantifier bindings.
3. **Boolean connectives.** Every immediate subformula satisfies the induction hypothesis; apply the semantic definitions for negation, conjunction, disjunction, and the other connectives directly.
4. **Existential quantifiers.** If \(\psi=\exists v\,\eta\), then
   \[
   \mathfrak M_S\models\psi[\sigma]
   \iff\exists a\in\mathbb N:\ \mathfrak M_S\models\eta[\sigma(v\mapsto a)].
   \]
   Apply the induction hypothesis to every modified assignment. The right side is equivalent to
   \[
   \exists a\in\mathbb N:\ \mathfrak P\models\tau_S(\eta)[\sigma(v\mapsto a)],
   \]
   namely \(\mathfrak P\models\exists v\,\tau_S(\eta)[\sigma]\).
5. **Universal quantifiers.** Proceed exactly as in the existential case, replacing “there exists \(a\)” by “for every \(a\)” and using the induction hypothesis for each assignment.

Each node of the finite syntax tree requires only a finite construction, so translation terminates. After Lemma 5, no \(A_{S,k}\) remains, and the output is therefore a pure Presburger formula. ∎

**Sentence corollary.** If \(\varphi\) is a sentence, no assignment is needed, and
\[
\mathfrak M_S\models\varphi
\quad\Longleftrightarrow\quad
\mathfrak P\models\tau_S(\varphi).
\]

### 8. External theorem: Presburger decision

We use the following classical external theorem without reproving it in this project:

> **Presburger decision theorem.** There is an algorithm \(\mathrm{PRES}\) which, given any sentence \(\chi\) in the first-order language of \((\mathbb N,0,1,+,<)\), returns in finitely many steps a value \(\mathrm{PRES}(\chi)\in\{\mathrm{TRUE},\mathrm{FALSE}\}\), with
> \[
> \mathrm{PRES}(\chi)=\mathrm{TRUE}
> \quad\Longleftrightarrow\quad
> \mathfrak P\models\chi.
> \]

Sources are Presburger's original 1929 result and Christoph Haase, *A survival guide to Presburger arithmetic*, ACM SIGLOG News 5(3), 67–82, 2018, DOI `10.1145/3242953.3242964`. Natural-number semantics is used here. If an implementation instead uses integer semantics, natural variables may be restricted by \(x\ge0\), without affecting decidability. This project does not claim to implement the algorithm and inherits no unproved efficiency assertion.

### 9. Main theorem: both fixed theories and the uniform meta-algorithm are decidable

**Theorem L3-AS-T.** For every nonempty finite \(S\subseteq\mathbb Z_{>0}\), the theory
\[
\operatorname{Th}(\mathfrak M_S)
\]
is decidable. Moreover, there is a uniform algorithm \(D(S,\varphi)\) which, for every legally encoded nonempty finite \(S\) and sentence \(\varphi\) in its language, halts and returns
\[
D(S,\varphi)=\mathrm{TRUE}
\quad\Longleftrightarrow\quad
\mathfrak M_S\models\varphi.
\]

**Algorithm.** Encode \(S\) as a strictly increasing list of positive integers and \(\varphi\) as a finite abstract syntax tree. A predicate \(A_{S,k}\) need only store its index \(k\), subject to the check \(0\le k\le|S|\). An outer parser rejects malformed encodings.

```text
D(S, φ):
1. Check that S is nonempty, strictly increasing, and positive; check the syntax and predicate indices of φ.
2. Put m=|S|, M=max S, and B=(m+1)^M; compute a finite prefix from g_S(0)=0 only as needed.
3. Register W_S(n) from n=M-1 until the first W_S(a)=W_S(b), a<b, is found.
4. Put p=b-a and N=a-M+1; construct every P_{S,k} and R_{S,k} from the computed table.
5. Translate φ to a pure Presburger sentence τ_S(φ) with capture avoidance.
6. Return PRES(τ_S(φ)).
```

**Termination proof.** Step 1 scans only finite inputs. Steps 2–3 stop by Lemmas 1 and 2 before \(b>M-1+B\), with finite computation at each step. Step 4 constructs finite prefix sets and finite residue sets, and Remark 2 ensures that every required value exists. Step 5 terminates on a finite syntax tree by Lemma 6. Step 6 terminates by the external Presburger decision theorem. Hence \(D\) halts on every legal input. ∎

**Correctness proof.** For every legal input,
\[
D(S,\varphi)=\mathrm{TRUE}
\iff \mathrm{PRES}(\tau_S(\varphi))=\mathrm{TRUE}
\iff \mathfrak P\models\tau_S(\varphi)
\iff \mathfrak M_S\models\varphi.
\]
The three equivalences respectively use Step 6, the external Presburger decision theorem, and the sentence corollary of Lemma 6. Since the algorithm always returns a Boolean value, this gives both soundness and completeness: every sentence returned `TRUE` is true, and every true sentence is returned `TRUE`. For any fixed \(S\), restricting to \(D(S,\cdot)\) decides \(\operatorname{Th}(\mathfrak M_S)\), proving the first conclusion. ∎

**Semantic boundary.** “Uniform” means only that one meta-algorithm accepts different finite \(S\). The object language still quantifies only over naturals, with no ruleset, set, or cross-structure quantification.

### 10. Corollary: XOR relations for fixed finite disjunctive sums are decidable

Fix \(r\ge1\) and nonempty finite rulesets \(S_1,\ldots,S_r\). Put \(m_i=|S_i|\) and \(V_i=\{0,\ldots,m_i}\). Consider the expanded structure
\[
\mathfrak M_{S_1,\ldots,S_r}=
(\mathbb N,0,1,+,<,(A_{S_i,j})_{1\le i\le r,\ 0\le j\le m_i}).
\]
Each predicate family uses its own period certificate. Repeating Lemmas 5 and 6 eliminates every predicate, so the complete first-order theory of this expanded structure is also decidable.

**Fixed target constant \(k\).** The relation
\[
g_{S_1}(n_1)\oplus\cdots\oplus g_{S_r}(n_r)=k
\]
is defined by
\[
\Phi_k(n_1,\ldots,n_r):=
\bigvee_{\substack{(j_1,\ldots,j_r)\in V_1\times\cdots\times V_r\\j_1\oplus\cdots\oplus j_r=k}}
\ \bigwedge_{i=1}^{r}A_{S_i,j_i}(n_i).
\]

**Proof.** If the XOR relation holds for a position tuple \((n_1,\ldots,n_r)\), take the actual values \(j_i=g_{S_i}(n_i)\). Lemma 1 gives \(j_i\in V_i\), and their XOR is \(k\), so every conjunct in the corresponding disjunct holds. Conversely, if a disjunct holds, then each \(A_{S_i,j_i}(n_i)\) gives \(g_{S_i}(n_i)=j_i\), while that disjunct has already checked \(j_1\oplus\cdots\oplus j_r=k\). Thus the original relation holds. ∎

**Variable target \(k\).** Define the finite set
\[
C=\{j_1\oplus\cdots\oplus j_r:(j_1,\ldots,j_r)\in V_1\times\cdots\times V_r\}.
\]
The required formula is
\[
\Phi(n_1,\ldots,n_r,k):=
\bigvee_{c\in C}\left(k=\bar c\ \land\
 \bigvee_{\substack{(j_1,\ldots,j_r)\in V_1\times\cdots\times V_r\\j_1\oplus\cdots\oplus j_r=c}}
 \ \bigwedge_{i=1}^{r}A_{S_i,j_i}(n_i)\right).
\]
Left to right, the actual XOR value \(c\) belongs to \(C\), so the corresponding outer branch holds. Right to left, an outer branch fixes both \(k=c\) and a value vector, and an inner branch gives XOR equal to \(c\). Both directions otherwise follow the constant case. ∎

If the project's frozen SG disjunctive-sum theorem is additionally invoked, this numerical relation may be interpreted as the Grundy-value relation of the corresponding fixed finite disjunctive sum. The present corollary does not reprove that SG theorem. It excludes variable \(r\) in the object language, heap-list quantification, coupled moves, arbitrary composition operators, and optimal-strategy synthesis.

### 11. Three regression examples

| Ruleset | Grundy sequence and certificate | Presburger interpretation |
|---|---|---|
| \(S=\{1\}\) | \(0,1,0,1,\ldots\); \(N=0,p=2\) | \(A_{S,0}(x)\iff2\mid x\), \(A_{S,1}(x)\iff2\mid x+1\) |
| \(S=\{2\}\) | \(0,0,1,1,\ldots\); \(N=0,p=4\) | \(A_{S,0}\) has residues \(0,1\) modulo 4; \(A_{S,1}\) has residues \(2,3\) |
| \(S=\{1,3\}\) | \(0,1,0,1,\ldots\); \(N=0,p=2\) | \(A_{S,0}\) is even, \(A_{S,1}\) is odd, and \(A_{S,2}=\varnothing\), so \(\tau_{S,2}(x)\equiv x\ne x\) |

Divisibility by 2 and residue statements can be written with existential quantifiers and repeated addition. These examples are regression checks only and play no role in the infinite-sequence proof.

### 12. Attribution and forbidden consequences

Mathematically, this proof combines classical finite-state periodicity, division with remainder, and Presburger decidability. The auditable project-internal additions are the exact specification, uniform algorithmic organization, complete index and quantifier proofs, and adversarial review; none is presented as academic originality.

Even if the closure audit passes, the result does not imply:

1. that L3-A as a whole or B1 Combinatorial Game Theory has reached L3;
2. that complete theories of general LIA-definable impartial games are decidable;
3. eventual periodicity for Grundy's game, general octal games, or infinite subtraction sets;
4. decidability for variable heap counts, arbitrary coupling, multidimensional, partizan, loopy, misère, or multiplication-expanded settings;
5. polynomial time, practicality, or optimal complexity of this algorithm;
6. completion of Lean formalization, external peer review, or a high-level AI for Math paper.

