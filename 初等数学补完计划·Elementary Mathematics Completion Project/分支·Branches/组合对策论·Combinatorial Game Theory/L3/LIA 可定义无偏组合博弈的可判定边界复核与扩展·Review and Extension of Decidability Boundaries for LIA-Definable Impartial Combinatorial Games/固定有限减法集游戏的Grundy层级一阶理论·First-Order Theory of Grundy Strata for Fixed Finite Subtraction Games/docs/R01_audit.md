# 第一轮文献与形式化审计·Round 1 Literature and Formalization Audit

## 中文版

### 0. 文档状态与裁决边界

- **项目**：初等数学补完计划，B1《组合对策论》的后续研究。
- **方向**：一致有界深度的 LIA 可定义无偏博弈之完整胜负一阶理论。
- **轮次与核查日**：新方向第 1 轮，2026-12-05。
- **本轮交付**：项目约束复核、主要文献复核、决策问题分层、深度概念校准和查新边界。
- **轮次状态**：`R1_LITERATURE_AND_FORMALIZATION_AUDIT_COMPLETE`。
- **数学状态**：`CANDIDATE_PROOF_PENDING`；完整证明尚未登记。
- **评级状态**：`L3_NOT_AWARDED`。本轮不授予局部 L3，更不把任何结论扩张到 L3-A、B1 整支或具体公开问题。

本文使用四种证据标签：**外部预印本主张**、**标准已发表或经典结果**、**本地一般推导**、**待证候选**。有限搜索和有限例子只承担说明或反驳作用，不冒充全称证明。既有固定有限减法集研究方向保持原状，本文不回写其历史状态。

### 1. 项目约束复核

#### 1.1 L3 的对象必须固定

项目章程 v0.3 第 1 节要求，L3 必须绑定明确界定的形式理论，并附可判定性或完备公理化的证明出处；不得扩张到未指定的语言或全部高阶陈述。因此，本方向不能只写“某类游戏可求解”，而必须依次固定：

1. 博弈描述及其合法输入；
2. 状态论的语义结构；
3. 允许出现的一阶语言；
4. 是全理论可判定、单个状态可判定，还是仅能验证候选公式；
5. 算法对哪些语义承诺成立，以及承诺本身是否被判定。

本轮据此把目标限定为**含整数线性算术及固定胜负状态谓词的完整一阶理论**。它不是博弈描述语言自身的全部元理论，也不含量化博弈、动作、规则集、策略或深度的二阶语句。

#### 1.2 与 B1 冻结定义的衔接

B1《公理与定义》区分位置、对局状态、有限可达性、终止性和正规玩法。本方向沿用“无法行动者负”的正规玩法，但有意研究由 LIA 描述的**可能无限状态、可能无限分支**博弈，因此不继承 B1 教程的有限可达性公设。

B1《问题图谱与研究边界》要求复杂度与输入编码绑定。本轮只研究可判定性，不宣称多项式时间、实际高效或任何渐近复杂度。公式、整数常量和动作表均采用有限语法编码；在没有另行复杂度分析前，编码长度只用于保证输入是有限对象。

#### 1.3 不追溯修改

本方向另设正式名称目录。既有 B1 九轮施工文档、固定有限减法集游戏的 Grundy 层级一阶理论及其十轮验证材料均作为历史工件保留。本轮的新定义和候选算法不反向改变那些文档的结论或证据等级。

### 2. 主文献 F1 的精确内容

#### 2.1 书目信息与证据等级

**[F1]** Shiguang Feng, Liangda Fang, Jiahao Luo, Quanlong Guan, “Decidability and Undecidability Results for LIA-Definable Impartial Combinatorial Games,” arXiv:2606.25276v1，提交于 2026-06-24。原文入口：[摘要页](https://arxiv.org/abs/2606.25276)，[HTML 全文](https://arxiv.org/html/2606.25276v1)。

本轮实际核对的是 v1 的摘要、定义 1—4、定理 1—15、定义 11、算法 1、引理 4—6 及附录 A 的相关证明。它是**预印本**，本文不把其结论写成已经由本项目独立复证，也不把 arXiv 注册日期误写成同行评审发表日期。

#### 2.2 LIA 与博弈描述

F1 的 LIA 以整数为论域，项由整数常量、变量、加法和减法组成；原子包含等式、不等式及固定模数的同余。公式允许布尔连接词和任意全称、存在量词。F1 援引 Presburger（1929）、Cooper（1972）和 Monniaux（2010）作为量词消去背景。

F1 定义 2 把 LIA 可定义无偏组合博弈写成

\[
\Pi=\langle\mathcal V,\mathcal A,\mathcal C,\mathcal E\rangle,
\]

其中 \(\mathcal V\) 是有限状态变量集，\(\mathcal A\) 是有限动作集，\(\mathcal C\) 是合法状态公式，\(\mathcal E\) 是终端状态公式。每个动作由前态变量 \(\mathcal V\) 与后态变量 \(\mathcal V'\) 上的 LIA 迁移公式给出，全局面迁移是有限析取

\[
\mathcal T(\mathcal A)=\bigvee_{a\in\mathcal A}\mathcal T(a).
\]

F1 定义 2 明文要求：若合法状态存在后继，则该状态不满足 \(\mathcal E\)。这是一项“有后继则非终端”的条件。为排除非终端死状态并固定空后继语义，本方向的新规格将另行要求

\[
\text{终端}\quad\Longleftrightarrow\quad\text{不存在合法后继},
\]

并强制迁移两端都是合法状态。该加强是本项目的形式化选择，不倒填为 F1 的原定义。

#### 2.3 胜负、平局和胜负公式

F1 定义 3 在正规玩法下把终端状态列为失败状态；有失败后继的状态为获胜状态；所有后继均获胜的状态为失败状态。平局状态是合法状态中不属于获胜或失败的部分。终止博弈没有平局状态。

F1 定义 4 所说“获胜公式”是一个 LIA 公式 \(\phi\)，使得对每一状态 \(s\)，

\[
s\models\mathcal C\land\phi
\quad\Longleftrightarrow\quad
s\text{ 是合法获胜状态}.
\]

失败公式和平局公式同理。这里的 **WinForm** 是验证给定 \(\phi\) 是否精确，不是自动合成 \(\phi\)，更不是判定任意含胜负原子的一阶句子。

#### 2.4 F1 的胜负深度不是最长对局长度

F1 定义 11 对获胜或失败状态 \(s\) 定义深度 \(d(s)\)：终端深度为 0；获胜状态取失败后继深度的最小值加 1；失败状态取全部后继深度的最大值加 1。即

\[
d(s)=
\begin{cases}
0,&s\text{ 为终端},\\[2pt]
1+\min\{d(t):t\in\mathcal L\cap\sigma(s)\},&s\text{ 获胜},\\[2pt]
1+\max\{d(t):t\in\sigma(s)\},&s\text{ 失败}.
\end{cases}
\]

最小值或最大值不存在时，深度无定义。F1 的 `finite-depth` 是：**每个获胜或失败状态的上述深度都有定义**。它不是“所有合法对局长度存在统一上界”，也没有明文要求这些逐点深度形成统一上界。

本方向使用同一递归意义下的**胜负深度**，并新增一致上界承诺。为避免歧义，正文中优先使用“胜负深度”；“最长对局秩”另记为 \(\rho\)，两者不得互换。

#### 2.5 算法 1 的实际输出层级

F1 算法 1 从

\[
\varphi_0=\bot,\qquad \psi_0=\mathcal C\land\mathcal E
\]

开始，迭代构造

\[
\varphi_i=\operatorname{QE}\!\left(
 \exists\mathcal V'\,[\mathcal T(\mathcal A)\land
 (\mathcal C\land\psi_{i-1})[\mathcal V/\mathcal V']]
\right),
\]

\[
\psi_i=\operatorname{QE}\!\left(
 \forall\mathcal V'\,[\mathcal T(\mathcal A)\to
 (\mathcal C\land\varphi_{i-1})[\mathcal V/\mathcal V']]
\right),
\]

其中 \(\operatorname{QE}\) 表示等价的 LIA 量词消去。算法对一个事先给定的合法状态 \(s\) 逐层测试隶属，命中 \(\varphi_i\) 时返回获胜，命中 \(\psi_i\) 时返回失败。

F1 引理 4、定理 7 和定理 11 据此主张：终止且逐点 `finite-depth` 时，WinState 与 LoseState 可判定。该论证依赖**给定状态最终会在某一层被命中**。它没有给出一个对全部合法状态统一停机的覆盖检查，也没有单独推出完整胜负一阶理论的判定算法。本方向需要补的正是这个全局覆盖与语言提升环节，而不是把状态查询改一个名字。

### 3. 决策问题—假设—结论矩阵

下表转录 F1 摘要、表 1 及定理 1—15 的分层。`U` 表示该文证明不可判定，`D` 表示该文给出可判定结论；在把“终止”作为输入承诺的列中，Term／Cyclic 的可判定性是承诺下的平凡常值回答，不能误读为一般终止性检验器。

| 决策问题 | 任意 LIA 可定义无偏博弈 | 终止 | 终止且逐点 finite-depth | F1 依据 |
|---|---|---|---|---|
| Term | U | D（承诺下平凡） | D（承诺下平凡） | 定理 1、3 |
| Cyclic | U | D（承诺下平凡） | D（承诺下平凡） | 定理 2、3 |
| WinForm | U | D | D | 定理 4、5 |
| LoseForm | U | D | D | 定理 8、9 |
| DrawForm | U | D | D | 定理 12、13 |
| WinState | U | U | D | 定理 6、7 |
| LoseState | U | U | D | 定理 10、11 |
| DrawState | U | D | D | 定理 14、15 |

**与本目标的差距。** WinState／LoseState 的输入含一个具体状态；WinForm／LoseForm 的输入含一个待验证公式；本目标的输入含任意一阶句子，句中可出现多次胜负原子及任意量词交错。三种输入和输出均不同。

**直接继承的负边界（本地一般推导）。** 若把完整理论判定看成以 \((\Pi,\Phi)\) 为输入的统一问题，则任意具体状态查询 \((\Pi,s)\) 都可写成闭句 \(\mathsf{Win}_\Pi(s)\)。因此，任意博弈及仅终止博弈上的完整理论统一判定分别继承 F1 定理 6 的不可判定下界。这只是编码归约，不声称每个固定博弈的理论都不可判定，也不作为本方向的新定理。

逐点 finite-depth 的状态可判定性同样不自动覆盖全理论：对单个状态可以等到其个人深度出现，而对全部状态合成一对统一公式需要一个额外的全局停机依据。

### 4. 三个必须区分的深度情形

#### 4.1 逐点有限但不一致有界：单步链

定义单变量博弈

\[
C(n):=n\ge0,\qquad E(n):=n=0,
\]

\[
M(n,n'):=n>0\land n'=n-1.
\]

每个 \(n>0\) 只有后继 \(n-1\)，0 是唯一终端。所有对局终止，并由直接归纳得到

\[
d(n)=n,\qquad \rho(n)=n.
\]

所以每个状态的胜负深度都有限，但不存在统一 \(K\) 能对所有 \(n\) 给出 \(d(n)\le K\)。该例属于 F1 的逐点 finite-depth 类，**不属于**本方向的一致有界承诺类。未知上界的覆盖枚举若应用于此例，不应被描述为保证停机。

#### 4.2 一致有界胜负深度但最长对局秩无界：捷径链

定义

\[
C(n):=n\ge0,\qquad E(n):=n=0,
\]

\[
M(n,n'):=n>0\land(n'=0\lor n'=n-1).
\]

每个 \(n\ge1\) 都可直接走到失败终端 0，故均为获胜状态且 \(d(n)=1\)；同时沿逐一减 1 的边可走出长度 \(n\) 的对局，故 \(\rho(n)=n\)。于是：

- 全部状态有一致胜负深度上界 \(K=1\)；
- 博弈终止；
- 最长对局秩没有统一有限上界。

因此“一致有界胜负深度”严格弱于“一致有界最长对局秩”。后者若成立，可由对局树归纳推出前者；反向不成立。本方向选择较宽的前者，不能把结论改写成对所有合法对局长度的界。

#### 4.3 非终端死状态为何必须排除

若只写

\[
C(x):=0\le x\le1,\qquad E(x):=x=0,\qquad M(x,x'):=\bot,
\]

则状态 1 被声明为非终端，却没有合法后继。全称迁移公式会因空前继而 vacuously 成立，但“失败深度的最大后继深度”又作用于空集。不同定义文本可能据此给出不同处理。

本方向直接以正常形式条件排除这种描述：合法状态满足 \(E\) 当且仅当它没有 \(M\)-后继。这样终端基例、空后继和全称量词的含义被一次性钉住，而不是在证明中临时选择有利解释。

### 5. 从状态查询到完整一阶理论的候选接口

在一致有界胜负深度承诺下，候选路线是：

1. 构造表示“深度至多 \(i\)”的累积胜负 LIA 公式 \(W_i,L_i\)；
2. 判定覆盖句
   \[
   \forall\bar x\,\bigl(C(\bar x)\to W_i(\bar x)\lor L_i(\bar x)\bigr);
   \]
3. 一致上界若存在，保证某个 \(i\) 通过覆盖；
4. 用通过覆盖的 \(W_i,L_i\) 替换对象句中的全部胜负原子；
5. 对所得纯 LIA 句子调用 Presburger 判定。

第 2 步是本方向相对单状态等待所新增的全局抓手，第 4—5 步是语言提升。上述路线在本轮仍是**待证候选**：必须证明逐层公式的精确语义、无限分支下失败深度的处理、覆盖停机、捕捉规避替换和完整句子归纳，不能仅凭 F1 的算法名称宣布完成。

若只知道承诺存在某个 \(K\) 而不知道其数值，枚举 \(i=0,1,2,\ldots\) 是承诺类上的算法；它不是“判定任意博弈是否有一致上界”的算法。对不满足承诺的输入，允许不停机，且不得把超时或 `unknown` 改写成“不是该类”。

### 6. 本轮查新记录与边界

2026-12-05 使用的主要英文检索式包括：

1. `"LIA-definable" impartial games finite-depth WinState LoseState`；
2. `"full first-order theory" "impartial games" Presburger`；
3. `"first-order theory" "LIA-definable" games`；
4. `"bounded depth" "LIA-definable" games`。

直接相关命中为 F1；另核到 Cooper（1972）和 Presburger（1929）的书目信息。当前检索未发现与“在一致有界胜负深度承诺下，通过全局覆盖合成胜负公式并判定完整一阶理论”完全相同的公开陈述。

**边界。** 检索未直接命中不等于完成查新，更不等于原创性证明。该构造可能被视作 F1 逐层算法与经典 Presburger 归约的直接组合；本轮不声称其足以独立形成三区以上论文。后续若完成证明，仍须分别评估数学正确性、相对 F1 的增量和可发表性。

### 7. 参考文献与本地回指

- **[F1]** Feng, Fang, Luo, Guan（2026），见第 2.1 节；本文所有 F1 决策问题和深度定义均回指 v1 的具体定义、定理或算法。
- **[P]** Mojżesz Presburger（1929），“Über die Vollständigkeit eines gewissen Systems der Arithmetik ganzer Zahlen, in welchem die Addition als einzige Operation hervortritt,” *Comptes Rendus du I Congrès des Mathématiciens des Pays Slaves*，92–101。
- **[C]** D. C. Cooper（1972），“Theorem Proving in Arithmetic without Multiplication,” *Machine Intelligence* 7，91–99。
- **[B1-D2]** 本项目 B1《公理与定义·Axioms and Definitions》，模型公设、P／N 位与有限秩。
- **[B1-D8]** 本项目 B1《问题图谱与研究边界·Problem Map and Research Boundaries》，证据词表、输入编码与复杂度边界。
- **[CHARTER]** 本项目《章程·Charter》v0.3，第 1 节 L3 定义及第 4 节双语规范。

# English Version

## 0. Document Status and Boundary of Verdict

- **Project**: follow-up research in B1, *Combinatorial Game Theory*, within the Elementary Mathematics Completion Project.
- **Direction**: the full first-order win/loss theory of LIA-definable impartial games with uniformly bounded depth.
- **Round and verification date**: Round 1 of the new direction, 5 December 2026.
- **Delivered here**: review of project constraints and primary literature, separation of decision problems, calibration of depth notions, and the boundary of the novelty search.
- **Round status**: `R1_LITERATURE_AND_FORMALIZATION_AUDIT_COMPLETE`.
- **Mathematical status**: `CANDIDATE_PROOF_PENDING`; no complete proof is registered.
- **Rating status**: `L3_NOT_AWARDED`. This round awards neither a local L3 verdict nor any extension to L3-A, the whole of B1, or a named open problem.

Four evidence labels are used: **external preprint claim**, **standard published or classical result**, **local general derivation**, and **unproved candidate**. Finite searches and examples explain or refute; they never substitute for universal proofs. The completed fixed finite subtraction-game direction remains unchanged, and this document does not retroactively rewrite its status.

## 1. Review of Project Constraints

### 1.1 L3 Requires a Fixed Object

Section 1 of Charter v0.3 requires every L3 verdict to identify a delimited formal theory and support decidability or complete axiomatization by a proof reference. It must not extend to an unspecified language or to all higher-order statements. Consequently, saying that a class of games is “solvable” is insufficient. One must fix, in order:

1. the game description and its valid inputs;
2. the semantic structure on states;
3. the admitted first-order language;
4. whether the result concerns a complete theory, a single state, or verification of a proposed formula; and
5. the semantic promises under which the algorithm works, including whether the promise itself is decided.

The target is therefore the **complete first-order theory of integer linear arithmetic expanded by fixed winning and losing state predicates**. It is not the entire metatheory of game descriptions and contains no second-order quantification over games, actions, rule sets, strategies, or depths.

### 1.2 Connection with B1's Frozen Definitions

B1's *Axioms and Definitions* distinguishes positions, play states, finite reachability, termination, and normal play. This direction retains normal play—the player unable to move loses—but deliberately studies LIA-described games that may have infinitely many states and infinite branching. It therefore does not inherit the treatise's finite-reachability postulate.

B1's *Problem Map and Research Boundaries* binds complexity claims to input encodings. Only decidability is studied here; no polynomial-time, practical-efficiency, or asymptotic-complexity claim is made. Formulas, integer constants, and action tables have finite syntactic encodings. Until a separate complexity analysis is supplied, encoding length serves only to make the input a finite object.

### 1.3 No Retroactive Revision

This direction has a separate formally named directory. B1's nine construction rounds, the first-order theory of Grundy strata for fixed finite subtraction games, and its ten rounds of verification remain historical artifacts. The new definitions and candidate algorithm do not alter their conclusions or evidential levels retroactively.

## 2. Exact Content of Primary Source F1

### 2.1 Bibliographic Information and Evidential Status

**[F1]** Shiguang Feng, Liangda Fang, Jiahao Luo, and Quanlong Guan, “Decidability and Undecidability Results for LIA-Definable Impartial Combinatorial Games,” arXiv:2606.25276v1, submitted 24 June 2026. Primary entry points: [abstract page](https://arxiv.org/abs/2606.25276) and [HTML full text](https://arxiv.org/html/2606.25276v1).

This review consulted v1's abstract, Definitions 1—4, Theorems 1—15, Definition 11, Algorithm 1, Lemmas 4—6, and the relevant parts of Appendix A. F1 is a **preprint**. Its claims are not represented as independently reproved by this project, and its arXiv submission date is not confused with peer-reviewed publication.

### 2.2 LIA and Game Descriptions

F1's LIA is interpreted over the integers. Terms contain integer constants, variables, addition, and subtraction; atoms include equalities, inequalities, and congruences with fixed moduli. Formulas permit Boolean connectives and arbitrary universal and existential quantifiers. F1 cites Presburger (1929), Cooper (1972), and Monniaux (2010) for the quantifier-elimination background.

Definition 2 of F1 presents an LIA-definable impartial combinatorial game as

\[
\Pi=\langle\mathcal V,\mathcal A,\mathcal C,\mathcal E\rangle,
\]

where \(\mathcal V\) is a finite set of state variables, \(\mathcal A\) a finite action set, \(\mathcal C\) a legal-state formula, and \(\mathcal E\) a terminal-state formula. Each action has an LIA transition formula over predecessor variables \(\mathcal V\) and successor variables \(\mathcal V'\). The global transition is the finite disjunction

\[
\mathcal T(\mathcal A)=\bigvee_{a\in\mathcal A}\mathcal T(a).
\]

Definition 2 of F1 expressly requires that a legal state with a successor fail to satisfy \(\mathcal E\). This is the implication “a successor entails nonterminality.” To exclude nonterminal dead states and fix empty-successor semantics, the new specification separately requires

\[
\text{terminal}\quad\Longleftrightarrow\quad\text{no legal successor},
\]

and requires both endpoints of every transition to be legal. This strengthening is a formalization choice of the present project, not a clause retroactively attributed to F1.

### 2.3 Outcomes, Draws, and Outcome Formulas

Under normal play, Definition 3 of F1 classifies terminal states as losing, states with a losing successor as winning, and states all of whose successors are winning as losing. Draw states are the legal states outside the winning and losing sets. A terminating game has no draw states.

In Definition 4 of F1, a “winning formula” is an LIA formula \(\phi\) such that, for every state \(s\),

\[
s\models\mathcal C\land\phi
\quad\Longleftrightarrow\quad
s\text{ is a legal winning state}.
\]

Losing and draw formulas are analogous. **WinForm** verifies whether a proposed \(\phi\) is exact. It neither synthesizes \(\phi\) automatically nor decides arbitrary first-order sentences containing outcome atoms.

### 2.4 F1's Outcome Depth Is Not Longest-Play Length

Definition 11 of F1 defines the depth \(d(s)\) of a winning or losing state \(s\): a terminal has depth zero; a winning state takes one plus the minimum depth of its losing successors; and a losing state takes one plus the maximum depth of all its successors. Thus

\[
d(s)=
\begin{cases}
0,&s\text{ is terminal},\\[2pt]
1+\min\{d(t):t\in\mathcal L\cap\sigma(s)\},&s\text{ is winning},\\[2pt]
1+\max\{d(t):t\in\sigma(s)\},&s\text{ is losing}.
\end{cases}
\]

The depth is undefined when the required minimum or maximum does not exist. F1's `finite-depth` condition says that **this depth is defined for every winning or losing state**. It neither says that all legal plays have a common length bound nor expressly says that these pointwise depths have a common bound.

This direction uses the same recursive notion of **outcome depth** and adds a uniform-bound promise. To prevent ambiguity, the text prefers “outcome depth”; the longest-play rank is denoted separately by \(\rho\), and the two are never interchanged.

### 2.5 The Actual Output Level of Algorithm 1

Algorithm 1 of F1 starts with

\[
\varphi_0=\bot,\qquad \psi_0=\mathcal C\land\mathcal E
\]

and iteratively constructs

\[
\varphi_i=\operatorname{QE}\!\left(
 \exists\mathcal V'\,[\mathcal T(\mathcal A)\land
 (\mathcal C\land\psi_{i-1})[\mathcal V/\mathcal V']]
\right),
\]

\[
\psi_i=\operatorname{QE}\!\left(
 \forall\mathcal V'\,[\mathcal T(\mathcal A)\to
 (\mathcal C\land\varphi_{i-1})[\mathcal V/\mathcal V']]
\right),
\]

where \(\operatorname{QE}\) denotes equivalent LIA quantifier elimination. For one previously supplied legal state \(s\), the algorithm tests membership layer by layer. It returns winning upon membership in \(\varphi_i\), and losing upon membership in \(\psi_i\).

Lemma 4 and Theorems 7 and 11 of F1 use this construction to claim decidability of WinState and LoseState for terminating, pointwise `finite-depth` games. The argument depends on **the supplied state eventually occurring in some layer**. It supplies neither a uniform coverage check over all legal states nor a separate decision procedure for the full first-order win/loss theory. The missing step for this direction is precisely global coverage and the lift in language, not a renaming of state queries.

## 3. Decision Problem–Assumption–Conclusion Matrix

The following table records the stratification in F1's abstract, Table 1, and Theorems 1—15. `U` means that F1 proves undecidability, and `D` that it states decidability. In columns where termination is an input promise, decidability of Term/Cyclic is the trivial constant answer under that promise; it must not be read as a general termination checker.

| Decision problem | Arbitrary LIA-definable impartial games | Terminating | Terminating and pointwise finite-depth | F1 basis |
|---|---|---|---|---|
| Term | U | D (trivial under promise) | D (trivial under promise) | Theorems 1, 3 |
| Cyclic | U | D (trivial under promise) | D (trivial under promise) | Theorems 2, 3 |
| WinForm | U | D | D | Theorems 4, 5 |
| LoseForm | U | D | D | Theorems 8, 9 |
| DrawForm | U | D | D | Theorems 12, 13 |
| WinState | U | U | D | Theorems 6, 7 |
| LoseState | U | U | D | Theorems 10, 11 |
| DrawState | U | D | D | Theorems 14, 15 |

**Distance from the present target.** WinState/LoseState takes a particular state as part of its input; WinForm/LoseForm takes a formula to be verified; the present target takes an arbitrary first-order sentence, possibly containing many outcome atoms and arbitrary quantifier alternation. The three inputs and outputs differ.

**A directly inherited negative boundary (local general derivation).** If full-theory decision is formulated as a uniform problem on pairs \((\Pi,\Phi)\), every concrete state query \((\Pi,s)\) becomes the sentence \(\mathsf{Win}_\Pi(s)\). Consequently, uniform full-theory decision over arbitrary games and over merely terminating games inherits the respective undecidability boundary of F1's Theorem 6. This is only an encoding reduction. It does not assert that every fixed game has an undecidable theory and is not presented as a new theorem of this direction.

Nor does pointwise finite-depth state decidability automatically cover the full theory. A single state may wait until its own depth appears, whereas synthesizing one uniform pair of formulas for all states requires an additional global termination principle.

## 4. Three Depth Situations That Must Be Distinguished

### 4.1 Pointwise Finite but Not Uniformly Bounded: The Unit Chain

Define the one-variable game

\[
C(n):=n\ge0,\qquad E(n):=n=0,
\]

\[
M(n,n'):=n>0\land n'=n-1.
\]

Every \(n>0\) has the unique successor \(n-1\), and zero is the only terminal. Every play terminates, and direct induction gives

\[
d(n)=n,\qquad \rho(n)=n.
\]

Thus every state has finite outcome depth, but no single \(K\) satisfies \(d(n)\le K\) for all \(n\). This example belongs to F1's pointwise finite-depth class and **does not belong** to this direction's uniformly bounded promise class. If the unknown-bound coverage enumeration were applied to it, that application could not be described as guaranteed to halt.

### 4.2 Uniform Outcome Depth but Unbounded Longest-Play Rank: The Shortcut Chain

Define

\[
C(n):=n\ge0,\qquad E(n):=n=0,
\]

\[
M(n,n'):=n>0\land(n'=0\lor n'=n-1).
\]

Every \(n\ge1\) can move directly to the losing terminal zero, so it is winning with \(d(n)=1\). Meanwhile, following the decrement-by-one edges yields a play of length \(n\), so \(\rho(n)=n\). Consequently:

- all states have uniform outcome-depth bound \(K=1\);
- the game terminates; and
- longest-play rank has no uniform finite bound.

Hence “uniformly bounded outcome depth” is strictly weaker than “uniformly bounded longest-play rank.” The latter implies the former by induction on the game tree; the converse fails. This direction chooses the broader former condition, and its conclusion must not be rewritten as a bound on all legal play lengths.

### 4.3 Why Nonterminal Dead States Must Be Excluded

Consider

\[
C(x):=0\le x\le1,\qquad E(x):=x=0,\qquad M(x,x'):=\bot.
\]

State 1 is declared nonterminal but has no legal successor. A universal transition formula holds vacuously over the empty successor set, while “the maximum successor depth in a losing state” is then applied to an empty set. Different texts may resolve this situation differently.

The new specification excludes such descriptions by a normal-form condition: a legal state satisfies \(E\) exactly when it has no \(M\)-successor. The terminal base case, empty successors, and the meaning of the universal quantifier are thereby fixed once, rather than opportunistically reinterpreted during a proof.

## 5. Candidate Interface from State Queries to a Full First-Order Theory

Under a uniform outcome-depth bound, the proposed route is:

1. construct cumulative LIA formulas \(W_i,L_i\) representing winning and losing states of depth at most \(i\);
2. decide the coverage sentence
   \[
   \forall\bar x\,\bigl(C(\bar x)\to W_i(\bar x)\lor L_i(\bar x)\bigr);
   \]
3. use the uniform bound to guarantee that some \(i\) passes coverage;
4. replace every outcome atom in the object sentence by the covering \(W_i,L_i\); and
5. decide the resulting pure LIA sentence by Presburger's procedure.

Step 2 adds the global handle absent from waiting for one state, and Steps 4—5 provide the language lift. This route remains an **unproved candidate** in Round 1. Exact layer semantics, losing depth under infinite branching, coverage termination, capture-avoiding substitution, and induction over arbitrary sentences all require proof. The name of F1's algorithm alone establishes none of them.

If only the existence of some \(K\) is promised but its value is unknown, enumerating \(i=0,1,2,\ldots\) is an algorithm on the promise class. It is not an algorithm deciding whether an arbitrary game has a uniform bound. On inputs outside the promise it may run forever, and neither timeout nor `unknown` may be rewritten as “not in the class.”

## 6. Novelty Search and Its Boundary

The main English queries used on 5 December 2026 were:

1. `"LIA-definable" impartial games finite-depth WinState LoseState`;
2. `"full first-order theory" "impartial games" Presburger`;
3. `"first-order theory" "LIA-definable" games`; and
4. `"bounded depth" "LIA-definable" games`.

The directly relevant hit was F1. Bibliographic information for Cooper (1972) and Presburger (1929) was also checked. The present search did not find a public statement identical to “synthesize global outcome formulas by coverage under a uniform outcome-depth promise and decide the full first-order theory.”

**Boundary.** Failure of these queries to hit such a statement is neither a completed novelty search nor a proof of originality. The construction may ultimately be judged a direct combination of F1's layer iteration with classical Presburger reduction. Round 1 does not claim that it independently suffices for a paper at the level of CAS Q3 or above. Even after a proof, mathematical correctness, increment over F1, and publishability must be assessed separately.

## 7. References and Local Back-References

- **[F1]** Feng, Fang, Luo, and Guan (2026), as in Section 2.1. Every decision problem and depth definition attributed to F1 refers to a specific definition, theorem, or algorithm in v1.
- **[P]** Mojżesz Presburger (1929), “Über die Vollständigkeit eines gewissen Systems der Arithmetik ganzer Zahlen, in welchem die Addition als einzige Operation hervortritt,” *Comptes Rendus du I Congrès des Mathématiciens des Pays Slaves*, 92–101.
- **[C]** D. C. Cooper (1972), “Theorem Proving in Arithmetic without Multiplication,” *Machine Intelligence* 7, 91–99.
- **[B1-D2]** B1's *Axioms and Definitions* in this project: model postulates, P/N positions, and finite rank.
- **[B1-D8]** B1's *Problem Map and Research Boundaries*: evidence vocabulary, input encodings, and complexity boundaries.
- **[CHARTER]** The project *Charter*, v0.3: the definition of L3 in Section 1 and the bilingual conventions in Section 4.
