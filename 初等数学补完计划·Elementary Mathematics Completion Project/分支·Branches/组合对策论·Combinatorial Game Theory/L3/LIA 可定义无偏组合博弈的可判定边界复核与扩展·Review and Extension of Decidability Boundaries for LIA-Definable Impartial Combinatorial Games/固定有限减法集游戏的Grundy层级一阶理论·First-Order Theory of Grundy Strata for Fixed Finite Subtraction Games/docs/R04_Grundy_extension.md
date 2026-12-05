# 第四轮 Grundy 函数符号扩张

## 中文版

- **新片段**：L3-A-S-G；G 表示一元 Grundy 函数符号
- **轮次**：R4
- **日期**：2026-12-05
- **范围**：固定同一非空有限减法集 \(S\)，只加入 \(g_S\) 及其任意有限嵌套项
- **主定理状态**：`PROVED`
- **限定片段裁决**：`L3_A_S_G_RESTRICTED_CLOSURE_PASS`
- **归属**：定义性扩张的精确证明，复核型、非原创
- **外部依赖**：第二轮 L3-A-S 可判定性证明及经典 Presburger 判定定理
- **不属于**：新游戏族、乘法、规则集量化、函数量化、可变堆数、Lean 形式化或复杂度结果

### 1. 扩张语言与结构

固定非空有限 \(S\subseteq\mathbb Z_{>0}\)，沿用 \(m=|S|\)、\(M=\max S\)、\(g_S\)、\(A_{S,k}\) 和
\[
\mathfrak M_S=(\mathbb N,0,1,+,<,(A_{S,k})_{0\le k\le m}).
\]
定义扩张结构
\[
\mathfrak M_S^g=
(\mathbb N,0,1,+,<,g_S,(A_{S,k})_{0\le k\le m}),
\]
其中 \(g_S\) 被解释为由 mex 递推给出的实际一元函数，而不是任意未约束函数符号。

扩张语言的项由以下语法生成：
\[
t::=x\mid0\mid1\mid t_1+t_2\mid g_S(t_1).
\]
原子公式仍为 \(t_1=t_2\)、\(t_1<t_2\) 和 \(A_{S,k}(t)\)，公式允许经典一阶量词与布尔联结词。项的语法树必须有限，但 \(g_S\) 的嵌套深度没有预先固定上界。

对象语言没有函数变量，不能量化 \(g_S\)，也不能把不同规则集的函数符号混在同一个未说明的结构中。

### 2. 引理 1：函数图形由 Grundy 层级定义

**命题。** 对每个 \(x,k\in\mathbb N\)，
\[
g_S(x)=k
\quad\Longleftrightarrow\quad
\bigl(0\le k\le m\ \land\ x\in A_{S,k}\bigr).
\]
因此，一元函数 \(g_S\) 的图形在原结构中有以下定义：
\[
g_S(x)=y
\quad\Longleftrightarrow\quad
\bigvee_{k=0}^{m}(y=\bar k\land A_{S,k}(x)).
\]

**证明。** 若 \(g_S(x)=k\)，第二轮有界性引理给出 \(0\le k\le m\)，而 \(A_{S,k}\) 的定义直接给出 \(x\in A_{S,k}\)。反之，若 \(0\le k\le m\) 且 \(x\in A_{S,k}\)，则由层级定义得 \(g_S(x)=k\)。

图形公式的两个方向随即成立：从左到右取实际值 \(k=g_S(x)\)；从右到左，任何成立的分支都同时给出 \(y=k\) 与 \(g_S(x)=k\)。由于每个位置恰有一个 Grundy 值，析取覆盖全部 \(x\)，并且对给定 \(x\) 所得 \(y\) 唯一。∎

空层级不妨碍覆盖性：空层级对应的分支只是不使用，实际 Grundy 值所在层级仍然出现。

### 3. 定义：任意嵌套项的扁平化公式

对每个扩张项 \(t\) 和一个新鲜变量 \(v\)，在原语言（不含 \(g_S\) 函数符号）中递归定义 \(\operatorname{Fl}_t(v)\)：

\[
\operatorname{Fl}_x(v):=v=x,
\]
\[
\operatorname{Fl}_0(v):=v=0,\qquad
\operatorname{Fl}_1(v):=v=1,
\]
\[
\operatorname{Fl}_{t_1+t_2}(v):=
\exists u_1\exists u_2\bigl(
 \operatorname{Fl}_{t_1}(u_1)\land
 \operatorname{Fl}_{t_2}(u_2)\land v=u_1+u_2
\bigr),
\]
\[
\operatorname{Fl}_{g_S(t)}(v):=
\exists u\left(
 \operatorname{Fl}_t(u)\land
 \bigvee_{k=0}^{m}(v=\bar k\land A_{S,k}(u))
\right).
\]
每次递归都选择未在原公式、当前项及已经生成的公式中出现的新鲜变量。输出变量 \(v\) 保持自由，所有辅助变量均被量词约束。

有限语法树上的递归必定终止。虽然嵌套深度任意，但每一个有限输入只产生有限公式。

### 4. 引理 2：扁平化恰好表达项的值

**命题。** 对每个扩张项 \(t\)、每个自然数赋值 \(\sigma\) 和每个自然数 \(a\)，
\[
\mathfrak M_S^g\models\operatorname{Fl}_t(v)[\sigma(v\mapsto a)]
\quad\Longleftrightarrow\quad
a=t^{\mathfrak M_S^g,\sigma}.
\]
等价地，\(\operatorname{Fl}_t(v)\) 在赋值 \(\sigma\) 下恰好定义单值关系 \(v=t^\sigma\)。

**证明。** 对项 \(t\) 的语法结构归纳。

1. **变量、0、1。** 三种情形的公式分别直接表示 \(v=x\)、\(v=0\)、\(v=1\)，与项求值定义一致。
2. **加法项 \(t=t_1+t_2\)。** 若扁平化公式成立，则存在 \(u_1,u_2\) 使两个子公式及 \(v=u_1+u_2\) 成立。由归纳假设，\(u_1=t_1^\sigma\)、\(u_2=t_2^\sigma\)，故 \(v=t_1^\sigma+t_2^\sigma=t^\sigma\)。反之，若 \(v=t^\sigma\)，选取 \(u_1=t_1^\sigma\)、\(u_2=t_2^\sigma\)，由归纳假设即可满足整个存在公式。
3. **函数项 \(t=g_S(t_0)\)。** 若公式成立，则存在 \(u\) 使 \(\operatorname{Fl}_{t_0}(u)\) 成立，并有某个 \(0\le k\le m\) 满足 \(v=k\) 与 \(A_{S,k}(u)\)。归纳假设给出 \(u=t_0^\sigma\)，层级定义给出 \(g_S(u)=k\)，所以 \(v=k=g_S(t_0^\sigma)=t^\sigma\)。反之，若 \(v=t^\sigma\)，选取 \(u=t_0^\sigma\) 和实际值 \(k=g_S(u)\)。第二轮有界性给出 \(0\le k\le m\)，所以相应析取分支成立，归纳假设给出内层扁平化公式。

因此两个方向均成立。新鲜变量保证上述代入不会捕获原公式的自由变量或改变既有量词绑定。∎

**推论。** 扁平化关系具有完全性与单值性：对每个赋值，恰有一个自然数 \(v\) 满足它，即原扩张项的实际值。

### 5. 引理 3：所有原子及所有一阶公式均可消去 \(g_S\)

对原子公式定义以下原语言翻译：

\[
(t_1=t_2)^\flat:=
\exists v_1\exists v_2\bigl(
 \operatorname{Fl}_{t_1}(v_1)\land
 \operatorname{Fl}_{t_2}(v_2)\land v_1=v_2
\bigr),
\]
\[
(t_1<t_2)^\flat:=
\exists v_1\exists v_2\bigl(
 \operatorname{Fl}_{t_1}(v_1)\land
 \operatorname{Fl}_{t_2}(v_2)\land v_1<v_2
\bigr),
\]
\[
A_{S,k}(t)^\flat:=
\exists v\bigl(\operatorname{Fl}_t(v)\land A_{S,k}(v)\bigr).
\]
随后让 \((\cdot)^\flat\) 对布尔联结词和量词同态递归。

**命题。** 对扩张语言的每个公式 \(\psi\) 和每个赋值 \(\sigma\)，
\[
\mathfrak M_S^g\models\psi[\sigma]
\quad\Longleftrightarrow\quad
\mathfrak M_S^g\models\psi^\flat[\sigma],
\]
且 \(\psi^\flat\) 不含 \(g_S\) 函数符号。由于 \(\mathfrak M_S^g\) 是 \(\mathfrak M_S\) 的扩张，右侧也可只在原结构 \(\mathfrak M_S\) 中解释，真值不变。

**证明。** 先看三种原子：

- 对 \(t_1=t_2\)，若翻译成立，引理 2 给出 \(v_1=t_1^\sigma\)、\(v_2=t_2^\sigma\)，再由 \(v_1=v_2\) 得原子成立。反之，若原子成立，选取两个实际项值作为 \(v_1,v_2\) 即可。
- 对 \(t_1<t_2\)，把上述最后一步的相等换成小于关系，论证相同。
- 对 \(A_{S,k}(t)\)，若翻译成立，则 \(v=t^\sigma\) 且 \(v\in A_{S,k}\)，故 \(t^\sigma\in A_{S,k}\)。反之，选取 \(v=t^\sigma\) 即可。

布尔联结词情形直接由子公式的归纳假设得到。量词情形与第二轮引理 6 相同：对 \(\exists x\,\eta\) 枚举所有修改赋值 \(\sigma(x\mapsto a)\)，逐赋值应用归纳假设；对 \(\forall x\,\eta\) 则对所有 \(a\in\mathbb N\) 应用归纳假设。新鲜变量规则保证翻译前后绑定关系一致。

每个有限语法节点只引入有限公式，故翻译终止；引理 2 的递归已经消去所有函数项，所以输出不含 \(g_S\)。∎

### 6. 主定理：函数符号扩张仍可统一判定

**定理 L3-AS-G。** 对每个非空有限 \(S\subseteq\mathbb Z_{>0}\)，扩张结构 \(\mathfrak M_S^g\) 的完整一阶理论可判定。并且存在统一算法 \(D_g\)，对每个合法编码的 \(S\) 和扩张语言句子 \(\varphi\)，
\[
D_g(S,\varphi)=\mathrm{TRUE}
\quad\Longleftrightarrow\quad
\mathfrak M_S^g\models\varphi,
\]
且 \(D_g\) 在所有合法输入上停机。

**算法与证明。** 定义
\[
D_g(S,\varphi):=D(S,\varphi^\flat),
\]
其中 \(D\) 是第二轮的统一判定算法。

1. **有限编码与停机。** 解析有限的扩张公式语法树；第 3—5 节的扁平化在有限树上终止；所得 \(\varphi^\flat\) 是第二轮签名下的合法句子；第二轮算法 \(D\) 停机。因此 \(D_g\) 停机。
2. **正确性。** 对句子 \(\varphi\)，由引理 3 和第二轮主定理，
   \[
   \mathfrak M_S^g\models\varphi
   \iff \mathfrak M_S\models\varphi^\flat
   \iff D(S,\varphi^\flat)=\mathrm{TRUE}.
   \]
   由 \(D_g\) 的定义即得所需等价。
3. **固定结构与统一输入。** 固定 \(S\) 即得 \(\operatorname{Th}(\mathfrak M_S^g)\) 的判定器；允许 \(S\) 作为元层输入并不引入对象语言的规则集量化。

∎

**签名说明。** 在扩张语言中，\(A_{S,k}(x)\) 也可由 \(g_S(x)=\bar k\) 定义。因此保留或删除扩张签名中的 \(A_{S,k}\) 不改变定义性表达能力；为了直接复用第二轮算法，本文保留它们。

### 7. 有限回归与敌对攻击

使用独立的项关系求值器，对 \(S=\{1\},\{2\},\{1,3\}\)、\(x,y\in\{0,\ldots,5\}\) 和六种项形状进行了 648 项检查。项形状包括
\[
g(x),\quad g(g(x)+1),\quad g(g(g(x))),
\]
以及含 \(x+y\) 和多个嵌套子项的混合加法项。每一项都把“扁平化关系得到的值集合”与直接递推求值比较，均恰好得到同一个单值。

这些检查仅为 `FINITE_ERROR_SEEKING_ONLY`，不是主定理依据。

| 攻击 | 结论 |
|---|---|
| 只处理一层 \(g(x)\) 是否足够 | 不足；第 3—4 节按任意有限项树递归，覆盖任意嵌套深度 |
| 图形析取是否覆盖所有位置 | 有界性保证实际值属于 \(0,\ldots,m\)，故覆盖；单值性由 Grundy 值唯一得到 |
| 空层级是否破坏图形公式 | 不破坏；空分支为假，其余实际层级仍覆盖所有位置 |
| 存在辅助变量是否捕获原变量 | 所有 \(u,v\) 均取全公式新鲜名字，并在第 4—5 节的赋值归纳中保持绑定 |
| 加法项是否可能丢失组合 | 两个子项分别由归纳假设取实际值，正向与逆向均明确选择证人 |
| 函数符号是否引入函数量化 | 没有；它只是固定解释的一元符号，语言中没有函数变量 |
| 扩张是否变成真算术或引入乘法 | 没有；项语法仍无乘法，最后仍翻译为纯 Presburger 句子 |
| 是否因此得到新学术定理 | 不这样归属；这是显式定义性扩张与既有可判定性的组合 |

### 8. 闭合裁决与边界

**裁决：** `L3_A_S_G_RESTRICTED_CLOSURE_PASS`。

准确含义是：固定有限减法集游戏的 Grundy 层级一阶语言，即使加入实际解释的一元函数符号 \(g_S\) 及其任意有限嵌套项，完整一阶理论仍可判定，统一元算法仍存在。

本项目内的新增工作是把第一轮未纳入的函数符号问题完整关闭；它仍属于经典可定义性、定义性扩张与 Presburger 可判定性的直接组合，**不登记原创学术成果**。

该裁决不改变 L3-A-S 的既有结论，不升级 L3-A 整体或 B1，不覆盖任意策略函数、多函数量化、不同游戏的动态混合、可变堆数、乘法、loopy、misère 或有偏游戏，也不构成 Lean 证书或效率结论。

第四轮预定目标已完成，登记为 `R4_EXTENSION_COMPLETE_STOP`；不自动开始第五轮。

# Round 4 Grundy Function-Symbol Extension

## English Version

- **New fragment**: L3-A-S-G, where G denotes a unary Grundy function symbol
- **Round**: R4
- **Date**: 2026-12-05
- **Scope**: keep the same nonempty finite subtraction set \(S\) fixed and add only \(g_S\) and its arbitrary finite nested terms
- **Main theorem status**: `PROVED`
- **Restricted-fragment verdict**: `L3_A_S_G_RESTRICTED_CLOSURE_PASS`
- **Attribution**: an exact proof of a definitional expansion; review-type and non-original
- **External dependencies**: the Round 2 decidability proof for L3-A-S and the classical Presburger decision theorem
- **Excluded**: new game families, multiplication, ruleset quantification, function quantification, variable heap counts, Lean formalization, and complexity claims

### 1. Expanded language and structure

Fix a nonempty finite \(S\subseteq\mathbb Z_{>0}\) and retain \(m=|S|\), \(M=\max S\), \(g_S\), \(A_{S,k}\), and
\[
\mathfrak M_S=(\mathbb N,0,1,+,<,(A_{S,k})_{0\le k\le m}).
\]
Define the expanded structure
\[
\mathfrak M_S^g=
(\mathbb N,0,1,+,<,g_S,(A_{S,k})_{0\le k\le m}),
\]
where \(g_S\) is interpreted as the actual unary function given by the mex recurrence, not as an arbitrary unconstrained function symbol.

Terms of the expanded language are generated by
\[
t::=x\mid0\mid1\mid t_1+t_2\mid g_S(t_1).
\]
Atomic formulas remain \(t_1=t_2\), \(t_1<t_2\), and \(A_{S,k}(t)\); formulas allow classical first-order quantifiers and Boolean connectives. Every term syntax tree is finite, but there is no preassigned bound on the nesting depth of \(g_S\).

The object language has no function variables, cannot quantify over \(g_S\), and cannot mix function symbols for different rulesets in one unspecified structure.

### 2. Lemma 1: the function graph is defined by the Grundy strata

**Statement.** For every \(x,k\in\mathbb N\),
\[
g_S(x)=k
\quad\Longleftrightarrow\quad
\bigl(0\le k\le m\ \land\ x\in A_{S,k}\bigr).
\]
Thus the graph of the unary function \(g_S\) is defined in the original structure by
\[
g_S(x)=y
\quad\Longleftrightarrow\quad
\bigvee_{k=0}^{m}(y=\bar k\land A_{S,k}(x)).
\]

**Proof.** If \(g_S(x)=k\), the Round 2 boundedness lemma gives \(0\le k\le m\), and the definition of \(A_{S,k}\) directly gives \(x\in A_{S,k}\). Conversely, if \(0\le k\le m\) and \(x\in A_{S,k}\), then the stratum definition gives \(g_S(x)=k\).

Both directions of the graph formula follow immediately. Left to right, take the actual value \(k=g_S(x)\). Right to left, any true disjunct gives both \(y=k\) and \(g_S(x)=k\). Since every position has exactly one Grundy value, the disjunction covers every \(x\) and yields a unique \(y\) for each \(x\). ∎

Empty strata do not impair coverage: their disjuncts simply remain unused, while the stratum containing the actual Grundy value still occurs.

### 3. Definition: flattening formulas for arbitrarily nested terms

For every expanded term \(t\) and fresh variable \(v\), recursively define \(\operatorname{Fl}_t(v)\) in the original language without the function symbol \(g_S\):

\[
\operatorname{Fl}_x(v):=v=x,
\]
\[
\operatorname{Fl}_0(v):=v=0,\qquad
\operatorname{Fl}_1(v):=v=1,
\]
\[
\operatorname{Fl}_{t_1+t_2}(v):=
\exists u_1\exists u_2\bigl(
 \operatorname{Fl}_{t_1}(u_1)\land
 \operatorname{Fl}_{t_2}(u_2)\land v=u_1+u_2
\bigr),
\]
\[
\operatorname{Fl}_{g_S(t)}(v):=
\exists u\left(
 \operatorname{Fl}_t(u)\land
 \bigvee_{k=0}^{m}(v=\bar k\land A_{S,k}(u))
\right).
\]
Every recursive step chooses variables fresh for the original formula, current term, and formulas already generated. The output variable \(v\) remains free, and all auxiliary variables are quantifier-bound.

Recursion on a finite syntax tree must terminate. Although nesting depth is arbitrary, each finite input produces only a finite formula.

### 4. Lemma 2: flattening defines exactly the term value

**Statement.** For every expanded term \(t\), every natural assignment \(\sigma\), and every natural \(a\),
\[
\mathfrak M_S^g\models\operatorname{Fl}_t(v)[\sigma(v\mapsto a)]
\quad\Longleftrightarrow\quad
a=t^{\mathfrak M_S^g,\sigma}.
\]
Equivalently, under assignment \(\sigma\), \(\operatorname{Fl}_t(v)\) defines the single-valued relation \(v=t^\sigma\).

**Proof.** Use structural induction on \(t\).

1. **Variables, 0, and 1.** The formulas directly express \(v=x\), \(v=0\), and \(v=1\), exactly matching term evaluation.
2. **Addition \(t=t_1+t_2\).** If the flattening formula holds, there are \(u_1,u_2\) satisfying both subformulas and \(v=u_1+u_2\). The induction hypotheses give \(u_1=t_1^\sigma\) and \(u_2=t_2^\sigma\), so \(v=t_1^\sigma+t_2^\sigma=t^\sigma\). Conversely, if \(v=t^\sigma\), choose \(u_1=t_1^\sigma\) and \(u_2=t_2^\sigma\); the induction hypotheses satisfy the entire existential formula.
3. **Function term \(t=g_S(t_0)\).** If the formula holds, there is \(u\) satisfying \(\operatorname{Fl}_{t_0}(u)\), together with some \(0\le k\le m\) satisfying \(v=k\) and \(A_{S,k}(u)\). The induction hypothesis gives \(u=t_0^\sigma\), and the stratum definition gives \(g_S(u)=k\). Hence \(v=k=g_S(t_0^\sigma)=t^\sigma\). Conversely, if \(v=t^\sigma\), choose \(u=t_0^\sigma\) and the actual value \(k=g_S(u)\). Round 2 boundedness gives \(0\le k\le m\), so the corresponding disjunct holds, while the induction hypothesis supplies the inner flattening formula.

Both directions therefore hold. Fresh variables ensure that these substitutions capture no original free variables and alter no existing quantifier bindings. ∎

**Corollary.** The flattening relation is total and single-valued: for each assignment, exactly one natural \(v\) satisfies it, namely the actual value of the original expanded term.

### 5. Lemma 3: every atom and every first-order formula admits elimination of \(g_S\)

Define the following original-language translations of atoms:

\[
(t_1=t_2)^\flat:=
\exists v_1\exists v_2\bigl(
 \operatorname{Fl}_{t_1}(v_1)\land
 \operatorname{Fl}_{t_2}(v_2)\land v_1=v_2
\bigr),
\]
\[
(t_1<t_2)^\flat:=
\exists v_1\exists v_2\bigl(
 \operatorname{Fl}_{t_1}(v_1)\land
 \operatorname{Fl}_{t_2}(v_2)\land v_1<v_2
\bigr),
\]
\[
A_{S,k}(t)^\flat:=
\exists v\bigl(\operatorname{Fl}_t(v)\land A_{S,k}(v)\bigr).
\]
Then let \((\cdot)^\flat\) recurse homomorphically through Boolean connectives and quantifiers.

**Statement.** For every formula \(\psi\) of the expanded language and every assignment \(\sigma\),
\[
\mathfrak M_S^g\models\psi[\sigma]
\quad\Longleftrightarrow\quad
\mathfrak M_S^g\models\psi^\flat[\sigma],
\]
and \(\psi^\flat\) contains no function symbol \(g_S\). Since \(\mathfrak M_S^g\) expands \(\mathfrak M_S\), the right side may equivalently be interpreted in the original structure \(\mathfrak M_S\), with unchanged truth.

**Proof.** Consider the three atom types first:

- For \(t_1=t_2\), if the translation holds, Lemma 2 gives \(v_1=t_1^\sigma\) and \(v_2=t_2^\sigma\), and \(v_1=v_2\) makes the original atom true. Conversely, if the atom holds, choose the two actual term values as \(v_1,v_2\).
- For \(t_1<t_2\), use the same argument with order instead of equality in the last step.
- For \(A_{S,k}(t)\), if the translation holds, then \(v=t^\sigma\) and \(v\in A_{S,k}\), so \(t^\sigma\in A_{S,k}\). Conversely, choose \(v=t^\sigma\).

Boolean cases follow directly from the induction hypotheses for subformulas. Quantifier cases proceed as in Round 2 Lemma 6: for \(\exists x\,\eta\), enumerate every modified assignment \(\sigma(x\mapsto a)\) and apply the induction hypothesis assignment by assignment; for \(\forall x\,\eta\), do so for every \(a\in\mathbb N\). The fresh-variable convention preserves bindings before and after translation.

Every finite syntax node introduces only a finite formula, so translation terminates. The recursion in Lemma 2 has eliminated every function term, and the output contains no \(g_S\). ∎

### 6. Main theorem: the function-symbol expansion remains uniformly decidable

**Theorem L3-AS-G.** For every nonempty finite \(S\subseteq\mathbb Z_{>0}\), the complete first-order theory of the expanded structure \(\mathfrak M_S^g\) is decidable. Moreover, there is a uniform algorithm \(D_g\) such that, for every legally encoded \(S\) and expanded-language sentence \(\varphi\),
\[
D_g(S,\varphi)=\mathrm{TRUE}
\quad\Longleftrightarrow\quad
\mathfrak M_S^g\models\varphi,
\]
and \(D_g\) halts on every legal input.

**Algorithm and proof.** Define
\[
D_g(S,\varphi):=D(S,\varphi^\flat),
\]
where \(D\) is the uniform decision algorithm from Round 2.

1. **Finite encoding and halting.** Parse the finite expanded-formula syntax tree. Flattening in Sections 3–5 terminates on finite trees; the resulting \(\varphi^\flat\) is a legal sentence in the Round 2 signature; and the Round 2 algorithm \(D\) halts. Hence \(D_g\) halts.
2. **Correctness.** For a sentence \(\varphi\), Lemma 3 and the Round 2 main theorem give
   \[
   \mathfrak M_S^g\models\varphi
   \iff \mathfrak M_S\models\varphi^\flat
   \iff D(S,\varphi^\flat)=\mathrm{TRUE}.
   \]
   The required equivalence follows from the definition of \(D_g\).
3. **Fixed structure and uniform input.** Fixing \(S\) gives a decision procedure for \(\operatorname{Th}(\mathfrak M_S^g)\). Accepting \(S\) as meta-level input does not introduce ruleset quantification into the object language.

∎

**Signature remark.** In the expanded language, \(A_{S,k}(x)\) is also definable by \(g_S(x)=\bar k\). Keeping or deleting \(A_{S,k}\) from the expanded signature therefore does not change definitional expressive power; they are retained here to reuse the Round 2 algorithm directly.

### 7. Finite regressions and adversarial attacks

Using an independent term-relation evaluator, 648 checks covered \(S=\{1\},\{2\},\{1,3\}\), \(x,y\in\{0,\ldots,5\}\), and six term shapes, including
\[
g(x),\quad g(g(x)+1),\quad g(g(g(x))),
\]
together with mixed addition terms containing \(x+y\) and several nested subterms. For each term, the value set obtained from the flattening relation was compared with direct recurrence evaluation and was always exactly the same singleton.

These checks are `FINITE_ERROR_SEEKING_ONLY` and are not the basis of the main theorem.

| Attack | Conclusion |
|---|---|
| Is handling only one layer \(g(x)\) enough? | No; Sections 3–4 recurse over arbitrary finite term trees, covering every nesting depth |
| Does the graph disjunction cover every position? | Boundedness puts the actual value in \(0,\ldots,m\), giving coverage; uniqueness of Grundy values gives single-valuedness |
| Do empty strata break the graph formula? | No; empty disjuncts are false, while the remaining actual strata still cover every position |
| Can existential auxiliary variables capture original variables? | Every \(u,v\) is fresh for the whole formula, preserving bindings throughout the assignment induction in Sections 4–5 |
| Can an addition term lose a combination? | Both subterms take their actual values by the induction hypotheses, and witnesses are chosen explicitly in both directions |
| Does the function symbol introduce function quantification? | No; it is one unary symbol with a fixed interpretation, and the language has no function variables |
| Does the expansion become full arithmetic or introduce multiplication? | No; the term grammar still has no multiplication, and the final output remains a pure Presburger sentence |
| Does this yield a new academic theorem? | No such attribution is made; it combines explicit definability, definitional expansion, and existing decidability |

### 8. Closure decision and boundaries

**Verdict:** `L3_A_S_G_RESTRICTED_CLOSURE_PASS`.

Precisely, the complete first-order theory of the Grundy-stratum language for a fixed finite subtraction game remains decidable even after adding the actually interpreted unary function symbol \(g_S\) and its arbitrary finite nested terms; a uniform meta-algorithm continues to exist.

The project-internal addition is the complete closure of the function-symbol issue left outside Round 1. It remains a direct combination of classical definability, definitional expansion, and Presburger decidability, and **is not registered as an original academic result**.

The verdict neither changes the existing L3-A-S result nor upgrades L3-A as a whole or B1. It excludes arbitrary strategy functions, multiple-function quantification, dynamic mixtures of different games, variable heap counts, multiplication, loopy, misère, and partizan games, and supplies neither a Lean certificate nor an efficiency result.

The scheduled Round 4 target is complete and registered as `R4_EXTENSION_COMPLETE_STOP`; Round 5 does not start automatically.

