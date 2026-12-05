# 候选片段与定理

## 中文版

- **片段编号**：L3-A-S
- **名称**：固定有限减法集游戏的 Grundy 层级一阶理论
- **轮次**：R1
- **规格状态**：`R1_SCOPE_FROZEN`
- **主定理状态**：`CANDIDATE_PROOF_PENDING`
- **L3 状态**：`NOT_AWARDED`
- **重要限制**：本文给出判定目标与证明义务，不把证明计划当成已经完成的证明

### 1. 十项最小形式规格

#### 1.1 片段编号与名称

**L3-A-S：固定有限减法集游戏的 Grundy 层级一阶理论。** 字母 S 表示 subtraction；它是 L3-A 的特殊可判定候选岛屿，不是与 L3-A—L3-D 并列的第五条总路线。

#### 1.2 对象语法

合法规则为非空有限集
\[
S\subseteq\mathbb Z_{>0},\qquad m=|S|,\qquad M=\max S.
\]
位置为 \(n\in\mathbb N\)，其中 \(\mathbb N=\{0,1,2,\ldots\}\)。合法移动为
\[
n\longrightarrow n-s,\qquad s\in S,\quad s\le n.
\]
双方合法移动相同，采用正规玩法，无法移动者负。定义
\[
g_S(0)=0,\qquad
 g_S(n)=\operatorname{mex}\{g_S(n-s):s\in S,\ s\le n\}\quad(n>0).
\]
对象语法不包含无限规则集、多维位置、动态规则、有偏移动、misère 或循环图。

#### 1.3 结构类与语义

对每个固定 \(S\)，定义 Grundy 层级
\[
A_{S,k}=\{n\in\mathbb N:g_S(n)=k\},\qquad 0\le k\le m,
\]
及单结构
\[
\mathfrak M_S=
(\mathbb N,0,1,+,<,(A_{S,k})_{0\le k\le m}).
\]
所有量词都在 \(\mathbb N\) 上解释，\(+\) 与 \(<\) 取标准语义。这里没有“量化所有结构”的对象语言句子；统一输入 \(S\) 只属于元层算法。结构不是有限结构，但每个谓词由同一固定游戏的递推确定。

#### 1.4 逻辑语言

使用带相等的经典一阶逻辑：

- 项由变量、\(0\)、\(1\) 与 \(+\) 构成；
- 原子公式为项的相等、\(t_1<t_2\) 及 \(A_{S,k}(t)\)；
- 允许布尔联结词与 \(\forall x\)、\(\exists x\)，变量只遍历自然数；
- 不允许乘法、集合变量、规则集变量、二阶量化、传递闭包算子、不动点或任意策略函数；
- 基础签名不含函数符号 \(g_S\)。这叫范围选择，不声称加入该函数符号就必然不可判定。

#### 1.5 相等与等价

语言内的 \(=\) 只表示自然数相等。\(A_{S,k}(t)\) 表示一个位置的 Grundy 值等于 \(k\)。本片段不定义亦不判定形式相同、图同构、结果等价、SG 等价或 Conway 等价；固定析取和扩展中的 XOR 等式只是自然数 Grundy 值之间的有限关系。

#### 1.6 理论 \(T\)

语义理论定义为
\[
T_S:=\operatorname{Th}(\mathfrak M_S)
 =\{\varphi:\varphi\text{ 为该签名下的句子且 }\mathfrak M_S\models\varphi\}.
\]
推理背景为经典一阶逻辑。本轮选择“理论可判定”路线，不把 \(T_S\) 中全部真句子直接当成一个有效公理集，也不声称已经给出完备公理化。若后续改走公理化路线，必须另列可生成公理与推理规则。

#### 1.7 有效编码

- 固定结构问题：输入为句子的有限抽象语法树或有限字符串；输出为 `TRUE`／`FALSE`，表示 \(\mathfrak M_S\models\varphi\) 与否。
- 统一元层问题：输入为 \((S,\varphi)\)，其中 \(S\) 以严格递增的非零正整数列表编码；输出同上。
- 不合法编码属于拒绝输入，不属于定理承诺范围。
- 所有合法输入都必须停机；本轮不给出多项式时间、实际运行时间或最优复杂度结论。

#### 1.8 目标类型

主目标是：每个固定 \(S\) 的完整一阶理论 \(T_S\) 可判定，并且存在一个统一元层判定算法 \(D(S,\varphi)\)。这不是只判定 WinState、单个位置、无数量词句子或有限实例。一个可选推论只覆盖固定有限规则族与固定堆数的析取和关系，见第 6 节。

#### 1.9 证明与出处

| 义务 | 责任来源 | 当前状态 |
|---|---|---|
| 有界性与递推合法性 | 本项目从 mex 定义自包含证明；周期性历史先例见 Golomb／Eppstein | 待第二轮展开 |
| 窗口搜索终止 | 有限状态鸽巢论证，本项目展开 | 待第二轮展开 |
| 重复窗口保持性 | 本项目按位置强归纳证明 | 待第二轮展开 |
| 层级谓词消去保持真值 | 本项目证明有限前缀与模周期分解，并对公式结构归纳 | 待第二轮展开 |
| Presburger 判定终止且正确 | 调用经典外部定理；参考 Presburger／Haase | 外部依赖，不冒充新证 |
| 统一算法 soundness、completeness、termination | 组合上述步骤，本项目证明 | 待第二轮展开 |
| 固定析取和 XOR 翻译 | 有限真值表展开与既有 SG 和定理 | 可选推论，待证 |

#### 1.10 不可推出项

即使主候选全部获证，也不能推出：一般 LIA 可定义无偏博弈的完整理论可判定；一般 octal games 或 Grundy’s game 最终周期；任意堆数或耦合分量游戏可判定；有偏、loopy、无限、misère 理论可判定；包含乘法的扩张仍可判定；规则集可在对象语言中量化；或算法具有任何未另行证明的效率性质。

### 2. 主候选定理

**候选定理 L3-AS-T。** 对每个非空有限 \(S\subseteq\mathbb Z_{>0}\)，第 1 节定义的理论 \(\operatorname{Th}(\mathfrak M_S)\) 可判定。此外，存在统一的总可计算函数
\[
D(S,\varphi)\in\{\mathrm{TRUE},\mathrm{FALSE}\}
\]
使得对每个合法 \(S\) 和该签名下的句子 \(\varphi\)，
\[
D(S,\varphi)=\mathrm{TRUE}
\quad\Longleftrightarrow\quad
\mathfrak M_S\models\varphi.
\]
这里“统一”只描述元层算法；它没有把规则集量化加入对象语言。

### 3. 候选引理 L1：值域有界

由于位置 \(n\) 至多有 \(m=|S|\) 个后继，mex 的输入集合至多含 \(m\) 个值，故
\[
0\le g_S(n)\le m.
\]
特别地，每个窗口都属于有限字母表 \(\{0,\ldots,m\}\)。空层级允许存在，不能预设每个 \(A_{S,k}\) 非空。

### 4. 候选引理 L2：重复窗口证书

定义长度 \(M\) 的窗口
\[
W_S(n)=(g_S(n-M+1),\ldots,g_S(n)),\qquad n\ge M-1.
\]
窗口总数至多为 \((m+1)^M\)。从 \(n=M-1\) 起登记窗口；在 \((m+1)^M+1\) 个窗口内必出现重复。特别地，\(M=1\) 时必须把 \(n=0\) 的初始窗口计入。

设 \(M-1\le a<b\) 且 \(W_S(a)=W_S(b)\)。令
\[
p=b-a>0,\qquad N=a-M+1\ge0.
\]
待证结论为
\[
g_S(j+p)=g_S(j)\qquad(j\ge N).
\]

**归纳规格的精确边界：**

1. 基例为 \(N\le j\le a\)。此时 \(g_S(j)\) 由 \(W_S(a)\) 给出，而 \(g_S(j+p)\) 由 \(W_S(b)\) 的对应坐标给出。
2. 归纳步取 \(j>a\)。因为 \(j\ge a+1\ge M\)，所有 \(s\in S\) 都满足 \(s\le M\le j\)，所以位置 \(j\) 的全部规则移动合法，\(j+p\) 亦然。
3. 对每个 \(s\in S\)，有 \(N\le j-s<j\)。因此 \(g_S(j-s)=g_S(j+p-s)\) 由基例或归纳假设成立；两边的 mex 输入集合相同，故输出相同。
4. 不声称 \(N\) 或 \(p\) 最小，也不要求 \(a,b\) 是第一次重复；任何合法重复窗口都给出有效证书。
5. 构造翻译所需的值均已算得：前缀下标 \(n<N\) 不超过 \(a\)，周期表最大下标为 \(N+p-1=b-M<b\)，因此不需要再计算任何未知后缀。

### 5. 候选引理 L3：Presburger 消去

给定满足 L2 的证书 \((N,p)\)，定义一元公式
\[
\tau_{S,k}(x):=
\bigvee_{\substack{n<N\\g_S(n)=k}}x=\bar n
\ \lor\
\bigvee_{\substack{0\le r<p\\g_S(N+r)=k}}
\exists q\,(x=\bar N+\bar r+\underbrace{q+\cdots+q}_{p\text{ 次}}).
\]
这里上划线常数与固定次数的重复加法都只是 Presburger 语法缩写，\(q\) 遍历 \(\mathbb N\)。若两个析取都为空，定义 \(\tau_{S,k}(x):=x\ne x\)。

待证逐点等价：
\[
\mathfrak M_S\models A_{S,k}(x)
\quad\Longleftrightarrow\quad
(\mathbb N,0,1,+,<)\models\tau_{S,k}(x).
\]
证明分两种互斥情形：\(x<N\) 时由有限前缀析取覆盖；\(x\ge N\) 时作唯一带余分解 \(x-N=qp+r\)，再由 L2 覆盖。该分解同时证明没有遗漏和多重语义冲突。

对任意项 \(t\)，以避免变量捕获的方式把 \(A_{S,k}(t)\) 替换为 \(\tau_{S,k}(t)\)，其中 \(q\) 必须选新变量。对公式结构作归纳，得到纯 Presburger 句子 \(\tau_S(\varphi)\)，并保持真值：
\[
\mathfrak M_S\models\varphi
\quad\Longleftrightarrow\quad
(\mathbb N,0,1,+,<)\models\tau_S(\varphi).
\]
因此，主证明的直接依赖是 L2、L3 与 Presburger 判定，不需要先调用更强的一维可定义性等价定理。

### 6. 固定有限析取和的可选推论

固定 \(r\ge1\)、固定规则集 \(S_1,\ldots,S_r\)，并令 \(m_i=|S_i|\)。当 \(k\) 为固定目标常数时，关系
\[
g_{S_1}(n_1)\oplus\cdots\oplus g_{S_r}(n_r)=k
\]
可写成
\[
\bigvee_{\substack{0\le j_i\le m_i\\j_1\oplus\cdots\oplus j_r=k}}
\ \bigwedge_{i=1}^{r}A_{S_i,j_i}(n_i).
\]
若 \(k\) 是变量，则外层还须枚举有限个可能的 XOR 值 \(c\)，在每个分支中加入 \(k=\bar c\)，再枚举满足 \(j_1\oplus\cdots\oplus j_r=c\) 的值向量。

这是有限真值表展开；由于每个位置向量恰有一个 Grundy 值向量，合取分支覆盖全部位置且语义明确。把有限个谓词族同时加入同一自然数结构后，L3 仍可逐谓词消去，因此该关系可判定。

此推论不包含：对象语言中的可变 \(r\)、堆列表量化、分量之间的任意耦合移动，或任意游戏组合算子。它也不自动提供最优策略。

### 7. 统一判定算法的输入—输出规格

```text
输入：非空有限正整数集 S，以及 L_S 中的一阶句子 φ
输出：TRUE / FALSE

1. 从 g_S(0)=0 起按 mex 递推按需计算有限前缀，不预先计算整个无限序列。
2. 从 n=M-1 起登记长度 M 的窗口，直到找到重复 W_S(a)=W_S(b)。
3. 输出证书 N=a-M+1、p=b-a 及已经算得的所需有限值表。
4. 对 φ 中每个 A_{S,k}(t) 原子作捕获避免替换，得到 τ_S(φ)。
5. 调用经典 Presburger 判定算法。
6. 返回该算法对 τ_S(φ) 的答案。
```

终止性来自有限窗口、有限公式替换与 Presburger 判定；soundness 与 completeness 来自窗口保持性、逐原子真值保持和外部判定器的可靠性。该流程是候选证明的结构化陈述，不表示本轮已经实现或验证完整软件。

### 8. 第二轮验收清单

只有全部满足下列条件，才可申请对 L3-A-S 作闭合复核：

- [ ] 证明 L1，并处理空层级；
- [ ] 从 \(n=M-1\) 起定义窗口搜索，给出有限终止界；
- [ ] 完整写出 L2 的基例、归纳步和所有下标范围；
- [ ] 证明 L3 对任意项、任意一阶公式保持真值，并处理变量捕获与空析取；
- [ ] 明确所调用的 Presburger 结构、句子编码和判定定理；
- [ ] 合并为固定 \(S\) 的可判定性及统一 \(D(S,\varphi)\) 的终止性、soundness、completeness；
- [ ] 若保留第 6 节，证明固定有限析取和的覆盖与 XOR 语义；否则将其删除而不影响主定理；
- [ ] 由独立敌对复核检查范围、文献归属和禁止推论；
- [ ] 即使通过，也只登记限定片段的闭合复核，不登记完整 L3-A 或未查新的学术原创。

# Candidate Fragments and Theorems

## English Version

- **Fragment ID**: L3-A-S
- **Name**: the first-order theory of Grundy strata for games with a fixed finite subtraction set
- **Round**: R1
- **Specification status**: `R1_SCOPE_FROZEN`
- **Main theorem status**: `CANDIDATE_PROOF_PENDING`
- **L3 status**: `NOT_AWARDED`
- **Essential limitation**: this document specifies the decision target and proof obligations; it does not present a proof plan as a completed proof

### 1. Ten-item minimum formal specification

#### 1.1 Fragment ID and name

**L3-A-S: the first-order theory of Grundy strata for games with a fixed finite subtraction set.** S stands for subtraction. It is a special candidate decidable island within L3-A, not a fifth top-level route alongside L3-A—L3-D.

#### 1.2 Object syntax

A legal ruleset is a nonempty finite set
\[
S\subseteq\mathbb Z_{>0},\qquad m=|S|,\qquad M=\max S.
\]
Positions are \(n\in\mathbb N\), where \(\mathbb N=\{0,1,2,\ldots\}\). Legal moves are
\[
n\longrightarrow n-s,\qquad s\in S,\quad s\le n.
\]
Both players have the same legal moves; play is normal, and the player unable to move loses. Define
\[
g_S(0)=0,\qquad
 g_S(n)=\operatorname{mex}\{g_S(n-s):s\in S,\ s\le n\}\quad(n>0).
\]
The object syntax excludes infinite rulesets, multidimensional positions, dynamic rules, partizan moves, misère play, and cyclic graphs.

#### 1.3 Structure class and semantics

For each fixed \(S\), define the Grundy strata
\[
A_{S,k}=\{n\in\mathbb N:g_S(n)=k\},\qquad 0\le k\le m,
\]
and the single structure
\[
\mathfrak M_S=
(\mathbb N,0,1,+,<,(A_{S,k})_{0\le k\le m}).
\]
Every quantifier ranges over \(\mathbb N\), and \(+\) and \(<\) have their standard interpretations. There is no object-language sentence quantifying over all structures; uniform input \(S\) belongs only to the meta-level algorithm. The structure is infinite, but every predicate is determined by the recurrence of one fixed game.

#### 1.4 Logical language

We use classical first-order logic with equality:

- terms are built from variables, \(0\), \(1\), and \(+\);
- atomic formulas are term equalities, \(t_1<t_2\), and \(A_{S,k}(t)\);
- Boolean connectives and \(\forall x\), \(\exists x\) are allowed, with variables ranging only over naturals;
- multiplication, set variables, ruleset variables, second-order quantification, transitive-closure operators, fixed points, and arbitrary strategy functions are excluded;
- the base signature has no function symbol \(g_S\). This is a scope choice, not a claim that adding that function symbol would necessarily cause undecidability.

#### 1.5 Equality and equivalence

Within the language, \(=\) means only equality of naturals. The atom \(A_{S,k}(t)\) says that the Grundy value of a position equals \(k\). This fragment neither defines nor decides syntactic identity, graph isomorphism, outcome equivalence, SG equivalence, or Conway equivalence. The XOR equation in the fixed disjunctive-sum extension is only a finite relation among numerical Grundy values.

#### 1.6 Theory \(T\)

The semantic theory is
\[
T_S:=\operatorname{Th}(\mathfrak M_S)
 =\{\varphi:\varphi\text{ is a sentence in this signature and }\mathfrak M_S\models\varphi\}.
\]
The background logic is classical first-order logic. This round takes the decidability route. It does not turn all true sentences in \(T_S\) into an effective axiom set and does not claim a complete axiomatization. Any later axiomatic route must separately specify generable axioms and inference rules.

#### 1.7 Effective encoding

- Fixed-structure problem: the input is a finite abstract syntax tree or finite string for a sentence; the output is `TRUE`/`FALSE`, according to whether \(\mathfrak M_S\models\varphi\).
- Uniform meta-level problem: the input is \((S,\varphi)\), with \(S\) encoded as a strictly increasing list of nonzero positive integers; the output is as above.
- Malformed encodings are rejected inputs and lie outside the theorem promise.
- The algorithm must halt on every legal input. No polynomial-time, practical-runtime, or optimal-complexity claim is made in this round.

#### 1.8 Target type

The main target is decidability of the complete first-order theory \(T_S\) for every fixed \(S\), together with a uniform meta-level decision algorithm \(D(S,\varphi)\). It is not merely WinState, a single-position query, quantifier-free sentences, or finite instances. An optional corollary covers only disjunctive-sum relations for a fixed finite ruleset family and a fixed number of heaps; see Section 6.

#### 1.9 Proofs and sources

| Obligation | Responsible source | Current status |
|---|---|---|
| Boundedness and legality of the recurrence | Self-contained project proof from mex; historical periodicity precedent in Golomb/Eppstein | To be expanded in Round 2 |
| Termination of window search | Finite-state pigeonhole argument, expanded in the project | To be expanded in Round 2 |
| Persistence from a repeated window | Project proof by strong induction on positions | To be expanded in Round 2 |
| Truth preservation of stratum elimination | Project proof by finite-prefix/modular-period decomposition and structural induction | To be expanded in Round 2 |
| Termination and correctness of Presburger decision | Classical external theorem; Presburger/Haase | External dependency, not a new proof |
| Soundness, completeness, and termination of the uniform algorithm | Project proof combining the preceding steps | To be expanded in Round 2 |
| XOR translation for fixed disjunctive sums | Finite truth-table expansion and the established SG sum theorem | Optional corollary, pending |

#### 1.10 Non-consequences

Even a full proof of the main candidate would not imply decidability of complete theories for general LIA-definable impartial games; eventual periodicity of general octal games or Grundy's game; decidability for arbitrarily many heaps or coupled components; decidability of partizan, loopy, infinite, or misère theories; preservation under a multiplication expansion; object-language ruleset quantification; or any efficiency property not separately proved.

### 2. Main candidate theorem

**Candidate Theorem L3-AS-T.** For every nonempty finite \(S\subseteq\mathbb Z_{>0}\), the theory \(\operatorname{Th}(\mathfrak M_S)\) defined in Section 1 is decidable. Moreover, there is a uniform total computable function
\[
D(S,\varphi)\in\{\mathrm{TRUE},\mathrm{FALSE}\}
\]
such that, for every legal \(S\) and sentence \(\varphi\) in the corresponding signature,
\[
D(S,\varphi)=\mathrm{TRUE}
\quad\Longleftrightarrow\quad
\mathfrak M_S\models\varphi.
\]
“Uniform” describes only the meta-level algorithm; it does not add ruleset quantification to the object language.

### 3. Candidate Lemma L1: bounded values

A position \(n\) has at most \(m=|S|\) successors, so the input set to mex contains at most \(m\) values. Hence
\[
0\le g_S(n)\le m.
\]
In particular, every window lies in the finite alphabet \(\{0,\ldots,m\}\). Empty strata are allowed; one must not assume that every \(A_{S,k}\) is nonempty.

### 4. Candidate Lemma L2: repeated-window certificate

Define the length-\(M\) window
\[
W_S(n)=(g_S(n-M+1),\ldots,g_S(n)),\qquad n\ge M-1.
\]
There are at most \((m+1)^M\) windows. Register windows starting at \(n=M-1\); a repetition must occur among \((m+1)^M+1\) windows. In particular, when \(M=1\), the initial window at \(n=0\) must be included.

Suppose \(M-1\le a<b\) and \(W_S(a)=W_S(b)\). Put
\[
p=b-a>0,\qquad N=a-M+1\ge0.
\]
The conclusion to be proved is
\[
g_S(j+p)=g_S(j)\qquad(j\ge N).
\]

**Exact boundaries of the induction specification:**

1. The base cases are \(N\le j\le a\). Here \(g_S(j)\) is given by \(W_S(a)\), while \(g_S(j+p)\) occurs at the corresponding coordinate of \(W_S(b)\).
2. For the induction step, let \(j>a\). Since \(j\ge a+1\ge M\), every \(s\in S\) satisfies \(s\le M\le j\); hence every rule move is legal at both \(j\) and \(j+p\).
3. For every \(s\in S\), \(N\le j-s<j\). Thus \(g_S(j-s)=g_S(j+p-s)\) follows from the base cases or the induction hypothesis. The two mex input sets coincide, so their outputs coincide.
4. Neither \(N\) nor \(p\) is claimed minimal, and \(a,b\) need not be the first repetition; any legal repeated window yields a valid certificate.
5. Every value needed for the translation has already been computed: prefix indices \(n<N\) are at most \(a\), and the largest periodic-table index is \(N+p-1=b-M<b\). No unknown suffix must be computed.

### 5. Candidate Lemma L3: Presburger elimination

Given a certificate \((N,p)\) satisfying L2, define the unary formula
\[
\tau_{S,k}(x):=
\bigvee_{\substack{n<N\\g_S(n)=k}}x=\bar n
\ \lor\
\bigvee_{\substack{0\le r<p\\g_S(N+r)=k}}
\exists q\,(x=\bar N+\bar r+\underbrace{q+\cdots+q}_{p\text{ times}}).
\]
Overlined constants and fixed-fold repeated addition are Presburger syntactic abbreviations, and \(q\) ranges over \(\mathbb N\). If both disjunctions are empty, set \(\tau_{S,k}(x):=x\ne x\).

The pointwise equivalence to be proved is
\[
\mathfrak M_S\models A_{S,k}(x)
\quad\Longleftrightarrow\quad
(\mathbb N,0,1,+,<)\models\tau_{S,k}(x).
\]
The proof splits into two disjoint cases: \(x<N\) is covered by the finite-prefix disjunction; for \(x\ge N\), unique division gives \(x-N=qp+r\), and L2 applies. This decomposition proves both exhaustiveness and semantic consistency.

For an arbitrary term \(t\), replace \(A_{S,k}(t)\) by \(\tau_{S,k}(t)\) with capture avoidance, using a fresh \(q\). Structural induction on formulas yields a pure Presburger sentence \(\tau_S(\varphi)\) such that
\[
\mathfrak M_S\models\varphi
\quad\Longleftrightarrow\quad
(\mathbb N,0,1,+,<)\models\tau_S(\varphi).
\]
The direct proof dependencies are therefore L2, L3, and Presburger decidability; the stronger unary-definability equivalence theorem is not needed first.

### 6. Optional corollary for fixed finite disjunctive sums

Fix \(r\ge1\), fixed rulesets \(S_1,\ldots,S_r\), and let \(m_i=|S_i|\). When \(k\) is a fixed target constant, the relation
\[
g_{S_1}(n_1)\oplus\cdots\oplus g_{S_r}(n_r)=k
\]
can be written as
\[
\bigvee_{\substack{0\le j_i\le m_i\\j_1\oplus\cdots\oplus j_r=k}}
\ \bigwedge_{i=1}^{r}A_{S_i,j_i}(n_i).
\]
If \(k\) is a variable, an outer disjunction must also enumerate the finitely many possible XOR values \(c\); each branch then contains \(k=\bar c\) and enumerates the value vectors satisfying \(j_1\oplus\cdots\oplus j_r=c\).

This is a finite truth-table expansion. Since each position tuple has exactly one Grundy-value vector, the branches cover all positions with unambiguous semantics. After adjoining finitely many predicate families to the same natural-number structure, L3 still eliminates every predicate, so this relation is decidable.

The corollary excludes variable \(r\) in the object language, quantification over heap lists, arbitrary coupled moves between components, and arbitrary game-composition operators. It does not automatically supply an optimal strategy.

### 7. Input–output specification of the uniform decision algorithm

```text
Input: a nonempty finite set S of positive integers and a first-order sentence φ in L_S
Output: TRUE / FALSE

1. Starting from g_S(0)=0, compute a finite prefix by the mex recurrence only as needed; never precompute the whole infinite sequence.
2. Register length-M windows from n=M-1 until W_S(a)=W_S(b) is found.
3. Produce the certificate N=a-M+1, p=b-a, and the required finite value table already computed.
4. Replace every atom A_{S,k}(t) in φ with capture avoidance to obtain τ_S(φ).
5. Invoke a classical Presburger decision procedure.
6. Return its answer for τ_S(φ).
```

Termination follows from finite windows, finite formula replacement, and Presburger decidability. Soundness and completeness follow from window persistence, pointwise atomic replacement, and reliability of the external decision procedure. This workflow structures the candidate proof; it does not assert that complete software has been implemented or verified in this round.

### 8. Round 2 acceptance checklist

A closure audit of L3-A-S may be requested only after all of the following hold:

- [ ] Prove L1 and handle empty strata.
- [ ] Define window search from \(n=M-1\) and give a finite termination bound.
- [ ] Write L2's base cases, induction step, and every index range in full.
- [ ] Prove L3 for arbitrary terms and arbitrary first-order formulas, including capture avoidance and empty disjunctions.
- [ ] Specify the Presburger structure, sentence encoding, and decision theorem being invoked.
- [ ] Combine them into fixed-\(S\) decidability and termination, soundness, and completeness of uniform \(D(S,\varphi)\).
- [ ] If Section 6 is retained, prove coverage and XOR semantics for fixed finite disjunctive sums; otherwise remove it without affecting the main theorem.
- [ ] Obtain independent adversarial review of scope, attribution, and forbidden consequences.
- [ ] Even if accepted, register only a closure audit of the restricted fragment, not completion of L3-A or unexamined academic originality.

