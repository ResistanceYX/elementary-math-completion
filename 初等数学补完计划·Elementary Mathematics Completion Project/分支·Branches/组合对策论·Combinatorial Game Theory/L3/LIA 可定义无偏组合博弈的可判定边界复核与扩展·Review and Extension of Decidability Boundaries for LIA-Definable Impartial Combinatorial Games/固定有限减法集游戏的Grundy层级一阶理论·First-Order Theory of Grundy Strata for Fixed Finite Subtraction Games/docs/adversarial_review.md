# 敌对复核

## 中文版

- **对象**：L3-A-S 第 1 轮规格与候选证明路线
- **复核日期**：2026-12-05
- **类型**：敌对自复核，不冒充独立外部审稿
- **结论**：`REVISE_AND_CONTINUE`
- **主候选状态**：本轮未发现核心数学反例，但仍为 `CANDIDATE_PROOF_PENDING`
- **L3 状态**：`NOT_AWARDED`

### 1. 总体判断

候选路线经受住了第一轮的语法与下标攻击，但这只说明它值得进入第二轮完整证明，不说明定理已经成立。复核同时发现一项文献边界误读和若干需要硬化的表述：F1 的 `finite-depth` 定义已纠正；谓词替换必须覆盖任意项；空层级必须翻译为假；\(M=1\) 的初始窗口必须纳入搜索；XOR 关系中的目标值必须明确为常数或另行有限枚举。

### 2. 反例与攻击记录

| 编号 | 攻击 | 结果 | 必须保留的防线 |
|---|---|---|---|
| A01 | 单个 Grundy 值重复是否足以宣布周期 | **找到反例** | 必须使用长度 \(M=\max S\) 的完整窗口 |
| A02 | \(N=a-M+1\) 是否覆盖归纳起点 | **通过规格攻击，尚待完整证明** | 基例为 \(N\le j\le a\)，归纳从 \(j>a\) 开始 |
| A03 | 搜索是否漏掉 \(M=1\) 的 \(n=0\) 窗口 | **发现实现陷阱并修正试算器** | 从 \(n=M-1\) 起登记，含初始端点 |
| A04 | 只替换 \(A_{S,k}(x)\) 是否足够 | **不足** | 必须替换任意项上的 \(A_{S,k}(t)\)，并使用新变量避免捕获 |
| A05 | 所有层级是否都非空 | **找到反例** | 空前缀与空周期析取必须定义为 `FALSE` |
| A06 | 统一输入 \(S\) 是否等于对象语言量化规则集 | **否** | 定理须分别陈述固定结构与元层统一算法 |
| A07 | 加入乘法后是否仍可沿用证明 | **不在范围内** | 最终翻译不再是纯 Presburger；不得沿用可判定结论 |
| A08 | 固定析取和是否覆盖可变堆数 | **否** | 只覆盖固定 \(r\) 与固定规则族；堆列表量化未定义 |
| A09 | 暂不含 \(g_S\) 函数符号是否因为必然不可判定 | **不能这样声称** | 有界值函数可能经图形公式消去；本轮只是尚未纳入 |
| A10 | F1 的 finite-depth 是否为全局统一上界 | **此前理解有误，已纠正** | 固定有限减法游戏可满足它，但 F1 只给出状态级胜负结论 |
| A11 | 有限窗口界是否意味着高效算法 | **否** | 不声明多项式时间或实用性 |
| A12 | 局部理论若获证是否等于 B1／L3-A 闭合 | **否** | 评级只绑定 \(\mathfrak M_S\) 的明确签名与范围 |
| A13 | 算法第 1 步是否先计算完整无限序列 | **表述风险已修正** | 只按需计算有限前缀，直到重复窗口出现 |

### 3. A01：重复单值不足的手算反例

取 \(S=\{2\}\)。由递推直接得到
\[
g_S(0),g_S(1),g_S(2),\ldots=0,0,1,1,0,0,1,1,\ldots.
\]
虽然 \(g_S(0)=g_S(1)=0\)，若以这两个单值重复宣布周期 \(1\)，会推出所有后续值均为 0，但 \(g_S(2)=1\)。因此长度 \(M-1=1\) 的窗口不足；本例需要长度 \(M=2\) 的窗口。

合法证书为
\[
W_S(1)=(0,0)=W_S(5),\qquad a=1,\quad b=5,\quad N=0,\quad p=4.
\]
这说明“有重复”还不够，重复内容必须足以确定整个下一步递推。

### 4. A02：窗口下标的逐步攻击

设 \(W_S(a)=W_S(b)\)，\(a<b\)，\(p=b-a\)，\(N=a-M+1\)。

1. 对 \(N\le j\le a\)，下标 \(j+p\) 落在 \(b-M+1\) 到 \(b\) 之间，所以两个窗口确实给出基例，没有负下标。
2. 对 \(j>a\)，有 \(j\ge M\)。任意 \(s\in S\) 均满足 \(s\le j\)，因此不存在“某个规则在左边位置尚未开放”的遗漏。
3. 对每个 \(s\in S\)，有 \(j-M\le j-s<j\)，且 \(j-M\ge N\)。所以所有递推前驱都落在已证周期范围内。
4. 两个 mex 输入集合相同后，才可推出 \(g_S(j+p)=g_S(j)\)；不能只比较某一个后继。

该攻击没有发现偏移错误，但第二轮必须把这些范围逐行写成证明，不能只写“由递推显然周期”。

### 5. A03：初始窗口与试算器修正

窗口序列定义为 \(n=M-1,M,M+1,\ldots\)。当 \(M=1\) 时，第一项就是 \(W_S(0)=(g_S(0))\)。内部排错试算的初版从递推循环 \(n=1\) 开始登记窗口，漏掉了这个初始状态；虽然对 \(S=\{1\}\) 仍能在之后找到有效重复，却会改变“第一次重复”和所选证书。试算器已修正为从 \(n=M-1\) 登记并重跑。

修正后：
\[
S=\{1\}:\quad W_S(0)=W_S(2)=(0),\qquad N=0,\quad p=2,
\]
对应 \(g_S(n)=n\bmod2\)。该事件不是主定理反例，但说明“初始状态是否进入状态表”必须写进算法规格。

### 6. A05：空层级反例

取 \(S=\{1,3}\)，则 \(m=2\)，但
\[
g_S(n)=0,1,0,1,\ldots,\qquad N=0,\quad p=2.
\]
所以 \(A_{S,2}=\varnothing\)。若程序或公式把空析取误写成真、跳过该谓词或假定所有 \(0\le k\le m\) 都出现，就会产生错误。本片段统一采用
\[
\tau_{S,2}(x)\equiv x\ne x.
\]
同时，前缀为空、周期残差为空或两者都为空，都必须有明确语法解释。

### 7. 任意项与变量捕获攻击

原公式中的谓词可以出现在 \(A_{S,k}(x+y+1)\) 等任意合法项上，不能只处理变量 \(x\)。此外，若原公式已经量化 \(q\)，直接引入 \(\exists q\) 会改变绑定关系。正确做法是：

1. 对每个原子出现分别进行替换；
2. 为新引入的除法变量选择全公式未使用的新鲜名字；
3. 对连接词和量词作结构归纳；
4. 证明所有原子逐点等价后，再推出整个句子的真值保持。

本轮只冻结此要求，未把它标为已完成的形式化证明。

### 8. 规则集量化、乘法与可变堆数

- **规则集**：元算法读取不同 \(S\)，与对象语言中的 \(\forall S\) 完全不同。后者需要集合编码与跨结构语义，当前没有定义。
- **乘法**：主证明最后依赖 Presburger 判定；加入任意乘法项后，翻译结果不再属于该理论。Mathlib 的 `mul_not_definable` 只能直接支持“乘法图不可在 Presburger 中定义”，本轮不额外伪造一个新的不可判定证明。
- **可变堆数**：固定 \(r\) 的有限析取展开不包含对象语言量化 \(r\) 或堆列表。若 \(k\) 是固定目标常数，可直接枚举值向量；若 \(k\) 是变量，还须外层枚举有限个可能的 XOR 值 \(c\)，并加入 \(k=\bar c\)。

### 9. 有限排错试算：证据边界

为寻找规格错误，对所有非空 \(S\subseteq\{1,\ldots,7\}\) 共 127 个不同规则集做了内部试算：

1. 按修正后的顺序寻找第一次重复的长度 \(M\) 窗口；
2. 额外计算至 \(N+8p+M+5\)；
3. 检查所有可检验的 \(j\ge N\) 是否满足 \(g(j+p)=g(j)\)；
4. 对每个 \(0\le k\le |S|\)，检查“有限前缀＋模 \(p\) 残差”的翻译是否与计算值一致；
5. 修正初始窗口问题后，全部通过；该批样本中观察到的最大证书参数为 \(N=8\)、\(p=22\)。

这些是 `FINITE_ERROR_SEEKING_ONLY`，不是正式验证工件，不证明无限序列命题，不覆盖 \(\max S>7\)，也不构成 L3 证据。第二轮若需要可复现程序，应另行提交代码、测试向量和输出摘要。

### 10. 三个手算回归样例

| \(S\) | 序列与证书 | 层级解释 |
|---|---|---|
| \(\{1\}\) | \(0,1,0,1,\ldots\)，\(N=0,p=2\) | \(A_0\) 为偶数，\(A_1\) 为奇数 |
| \(\{2\}\) | \(0,0,1,1,\ldots\)，\(N=0,p=4\) | \(A_0\) 的残差为 \(0,1\)，\(A_1\) 的残差为 \(2,3\) |
| \(\{1,3\}\) | \(0,1,0,1,\ldots\)，\(N=0,p=2\) | \(A_0\) 为偶数，\(A_1\) 为奇数，\(A_2=\varnothing\) |

样例只用于检查翻译形状和空层级处理，不替代一般证明。

### 11. 复核结论与下一最小行动

**结论**：继续 L3-A-S；不扩大对象语言，不启动新游戏族，不把目标升级为论文。当前没有证据支持宣布 L3 通过，也没有理由因公开查新零命中而提高原创性评价。

第二轮只做以下最小工作包：

1. 完整证明有界性、重复窗口引理和 Presburger 消去引理；
2. 将三个手算样例与空层级、任意项、变量捕获作为证明后的回归检查；
3. 明确引用 Presburger 判定定理的签名与语义；
4. 复核固定析取和推论，尤其处理变量 \(k\)；若分散主线，则删除该可选推论；
5. 完成后再进行一次敌对复核，决定是登记“限定片段闭合复核”，还是因证明缺口继续保持候选状态。

# Adversarial Review

## English Version

- **Object**: L3-A-S Round 1 specification and candidate proof route
- **Review date**: 2026-12-05
- **Type**: adversarial self-review, not represented as independent external refereeing
- **Verdict**: `REVISE_AND_CONTINUE`
- **Main candidate status**: no counterexample to the core mathematics was found this round, but the status remains `CANDIDATE_PROOF_PENDING`
- **L3 status**: `NOT_AWARDED`

### 1. Overall assessment

The candidate route survived the first round of syntactic and index attacks. This only justifies a complete proof attempt in Round 2; it does not establish the theorem. The review also identified one misread literature boundary and several formulations requiring hardening: F1's `finite-depth` definition has been corrected; predicate replacement must cover arbitrary terms; empty strata must translate to falsehood; the initial window for \(M=1\) must be included; and the target value in the XOR relation must be fixed or separately enumerated over a finite range.

### 2. Counterexample and attack log

| ID | Attack | Outcome | Required safeguard |
|---|---|---|---|
| A01 | Does repetition of one Grundy value certify periodicity? | **Counterexample found** | Use a full window of length \(M=\max S\) |
| A02 | Does \(N=a-M+1\) cover the induction start? | **Specification attack passed; full proof pending** | Base cases are \(N\le j\le a\); induction starts at \(j>a\) |
| A03 | Does search omit the \(n=0\) window when \(M=1\)? | **Implementation trap found and the test harness corrected** | Register from \(n=M-1\), including the initial endpoint |
| A04 | Is replacing only \(A_{S,k}(x)\) sufficient? | **No** | Replace \(A_{S,k}(t)\) on arbitrary terms and use fresh variables to avoid capture |
| A05 | Are all strata nonempty? | **Counterexample found** | Empty prefix and empty periodic disjunctions must denote `FALSE` |
| A06 | Is uniform input \(S\) the same as object-language ruleset quantification? | **No** | State fixed-structure and uniform meta-level theorems separately |
| A07 | Does the proof survive addition of multiplication? | **Out of scope** | The translation is no longer pure Presburger; decidability may not be reused |
| A08 | Does fixed disjunctive sum cover a variable number of heaps? | **No** | Only fixed \(r\) and a fixed ruleset family are covered; heap-list quantification is undefined |
| A09 | Is omitting the function symbol \(g_S\) necessary because it would cause undecidability? | **That claim is unwarranted** | A bounded-value function may be eliminated through its graph; it is simply not included in this round |
| A10 | Is F1 finite-depth a global uniform bound? | **Earlier reading was wrong and has been corrected** | Fixed finite subtraction games can satisfy it, but F1 yields state-level winning/losing conclusions only |
| A11 | Does the finite-window bound imply an efficient algorithm? | **No** | No polynomial-time or practical-performance claim |
| A12 | Would a local theory result close B1/L3-A? | **No** | The rating is tied only to the explicit signature and scope of \(\mathfrak M_S\) |
| A13 | Does Step 1 first compute the entire infinite sequence? | **Wording hazard corrected** | Compute a finite prefix only as needed until a repeated window appears |

### 3. A01: a hand-checkable counterexample to single-value repetition

Take \(S=\{2\}\). The recurrence gives
\[
g_S(0),g_S(1),g_S(2),\ldots=0,0,1,1,0,0,1,1,\ldots.
\]
Although \(g_S(0)=g_S(1)=0\), declaring period 1 from those two values would imply that every later value is 0, whereas \(g_S(2)=1\). Thus a window of length \(M-1=1\) is insufficient; this example requires length \(M=2\).

A valid certificate is
\[
W_S(1)=(0,0)=W_S(5),\qquad a=1,\quad b=5,\quad N=0,\quad p=4.
\]
Repetition alone is therefore insufficient: the repeated content must determine the entire next recurrence step.

### 4. A02: step-by-step attack on window indices

Let \(W_S(a)=W_S(b)\), \(a<b\), \(p=b-a\), and \(N=a-M+1\).

1. For \(N\le j\le a\), \(j+p\) lies between \(b-M+1\) and \(b\), so the two windows really do provide the base cases without negative indices.
2. For \(j>a\), \(j\ge M\). Every \(s\in S\) satisfies \(s\le j\), so no rule that is still unavailable at the left-hand position has been overlooked.
3. For every \(s\in S\), \(j-M\le j-s<j\) and \(j-M\ge N\). Every recursive predecessor therefore lies in the range already known to be periodic.
4. Only after the two mex input sets are shown equal may one conclude \(g_S(j+p)=g_S(j)\); comparing one successor is insufficient.

This attack exposed no offset error, but Round 2 must write these ranges line by line rather than merely saying “periodicity follows obviously from the recurrence.”

### 5. A03: initial window and test-harness correction

The window sequence is indexed by \(n=M-1,M,M+1,\ldots\). When \(M=1\), its first term is \(W_S(0)=(g_S(0))\). The first internal error-seeking harness registered windows only inside the recurrence loop beginning at \(n=1\), omitting this initial state. Although it could still find a later valid repetition for \(S=\{1\}\), this changed the “first repetition” and selected certificate. The harness was corrected to register from \(n=M-1\), and all tests were rerun.

After correction,
\[
S=\{1\}:\quad W_S(0)=W_S(2)=(0),\qquad N=0,\quad p=2,
\]
corresponding to \(g_S(n)=n\bmod2\). This was not a counterexample to the main theorem, but it shows why the initial state must be explicit in the algorithm specification.

### 6. A05: empty-stratum counterexample

Take \(S=\{1,3\}\). Then \(m=2\), but
\[
g_S(n)=0,1,0,1,\ldots,\qquad N=0,\quad p=2.
\]
Hence \(A_{S,2}=\varnothing\). A program or formula would be wrong if it treated an empty disjunction as true, skipped this predicate, or assumed that every \(0\le k\le m\) occurs. The fragment uniformly uses
\[
\tau_{S,2}(x)\equiv x\ne x.
\]
Empty prefixes, empty periodic residues, and simultaneous emptiness must all have explicit syntax.

### 7. Arbitrary-term and variable-capture attacks

A predicate may occur on any legal term, such as \(A_{S,k}(x+y+1)\), not only on a variable \(x\). Moreover, if the original formula already quantifies over \(q\), introducing \(\exists q\) directly would alter binding. The correct procedure is:

1. replace every atomic occurrence separately;
2. choose a fresh name for each new division variable;
3. proceed by structural induction through connectives and quantifiers;
4. derive truth preservation for the entire sentence only after pointwise equivalence of all atoms.

This round freezes the requirement but does not mark its formal proof complete.

### 8. Ruleset quantification, multiplication, and variable heap counts

- **Rulesets**: a meta-algorithm reading different \(S\) is entirely different from \(\forall S\) in the object language. The latter would require set encodings and cross-structure semantics, neither of which is defined here.
- **Multiplication**: the main proof ultimately relies on Presburger decidability. After arbitrary multiplication terms are added, the translation no longer lies in that theory. Mathlib's `mul_not_definable` directly supports only nondefinability of the multiplication graph in Presburger arithmetic; this round does not fabricate an additional undecidability proof.
- **Variable heap counts**: finite disjunctive expansion at fixed \(r\) does not quantify over \(r\) or heap lists in the object language. If \(k\) is a fixed target constant, one may enumerate value vectors directly. If \(k\) is a variable, an outer enumeration of the finitely many possible XOR values \(c\) is also required, together with \(k=\bar c\).

### 9. Finite error-seeking experiments: evidentiary boundary

To seek specification errors, internal experiments covered all 127 distinct nonempty \(S\subseteq\{1,\ldots,7\}\):

1. find the first repeated length-\(M\) window in the corrected order;
2. compute additional values through \(N+8p+M+5\);
3. check \(g(j+p)=g(j)\) for every testable \(j\ge N\);
4. for every \(0\le k\le |S|\), compare the “finite prefix + residue modulo \(p\)” translation with the computed values;
5. after the initial-window correction, all checks passed. The largest certificate parameters observed in this sample were \(N=8\) and \(p=22\).

These are `FINITE_ERROR_SEEKING_ONLY`. They are not formal verification artifacts, do not prove an infinite-sequence statement, do not cover \(\max S>7\), and provide no L3 evidence. If Round 2 needs reproducible software, it must separately supply code, test vectors, and an output digest.

### 10. Three hand-checkable regression examples

| \(S\) | Sequence and certificate | Stratum interpretation |
|---|---|---|
| \(\{1\}\) | \(0,1,0,1,\ldots\), \(N=0,p=2\) | \(A_0\) is even; \(A_1\) is odd |
| \(\{2\}\) | \(0,0,1,1,\ldots\), \(N=0,p=4\) | \(A_0\) has residues \(0,1\); \(A_1\) has residues \(2,3\) |
| \(\{1,3\}\) | \(0,1,0,1,\ldots\), \(N=0,p=2\) | \(A_0\) is even, \(A_1\) is odd, and \(A_2=\varnothing\) |

The examples check translation shape and empty-stratum handling only; they do not replace the general proof.

### 11. Review verdict and next minimum action

**Verdict**: continue L3-A-S without enlarging the object language, starting another game family, or upgrading the target to a paper. No evidence currently supports an L3 pass, and zero public-project matches do not raise the originality assessment.

Round 2 is limited to the following work package:

1. prove boundedness, the repeated-window lemma, and the Presburger-elimination lemma in full;
2. use the three hand examples, empty strata, arbitrary terms, and variable capture as post-proof regression checks;
3. specify the signature and semantics of the cited Presburger decision theorem;
4. review the fixed disjunctive-sum corollary, especially variable \(k\); remove the optional corollary if it distracts from the main line;
5. conduct another adversarial review and then decide between registering a “restricted-fragment closure audit” and retaining candidate status because of proof gaps.

