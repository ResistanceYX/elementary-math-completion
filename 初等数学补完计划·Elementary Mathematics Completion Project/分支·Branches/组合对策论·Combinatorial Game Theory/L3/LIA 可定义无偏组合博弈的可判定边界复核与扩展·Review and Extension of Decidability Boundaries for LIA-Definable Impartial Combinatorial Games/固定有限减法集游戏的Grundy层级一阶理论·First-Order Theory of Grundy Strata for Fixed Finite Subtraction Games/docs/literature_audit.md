# 文献与形式化审计

## 中文版

- **项目**：初等数学补完计划／B1 组合对策论
- **轮次**：L3-A-S 第 1 轮（R1）
- **审计日期**：2026-12-05
- **对象**：固定有限减法集游戏的 Grundy 层级一阶理论
- **范围状态**：`R1_SCOPE_FROZEN`
- **定理状态**：`CANDIDATE_PROOF_PENDING`
- **L3 状态**：`NOT_AWARDED`
- **成果归属**：预计为经典结果的精确化、有效化与项目内复核；不得登记为已确认的学术原创

### 1. 审计结论

1. 有限减法集的 Grundy 序列最终周期是已知事实；一维 Presburger 可定义集合与最终周期集合的关系也属于经典理论。因此，本片段的主候选即使完整证明，也不能仅凭“公开项目未检出同题”而声称学术原创。
2. 主证明不必调用“自动序列的一阶理论可判定”这一更强定理。较短路线是：有限值域与重复窗口给出最终周期证书；把每个 Grundy 层级谓词替换为 Presburger 公式；调用 Presburger 判定算法。
3. 若第二轮完成全部证明义务，可以讨论 **L3-A-S 这一限定语义理论的闭合复核**。这不等于 L3-A 全部完成，不等于 B1 达到 L3，也不自动构成任务书意义上的“原创 L3 新成果”。
4. F1 的 `finite-depth` 不是全局统一深度上界，而是每个胜负状态的深度均有定义。固定有限减法游戏可由位置数的强归纳满足这一定义；但 F1 的相应结论只针对 WinState／LoseState，不能直接替代本项目的完整一阶理论判定。
5. 本路线不支持独立高水平 AI for Math 论文的默认预期。其价值主要是低风险地完成一个严格界定、可复核的局部闭合，而不是制造新定理的表象。

### 2. 证据标签

- `PRIMARY_READ`：已直接阅读论文正文或预印本全文的相关部分。
- `METADATA_ABSTRACT`：已核对出版元数据、摘要或可访问页面，但未独立通读全文。
- `FORMAL_LIBRARY`：已核对形式化库中的精确命题；可作为先例和边界证据，不替代本项目证明。
- `REPOSITORY_SEARCH`：只覆盖指定公开文件或元数据，不是全网或全仓库穷尽证明。
- `PROJECT_DERIVATION`：本项目形成的定义、归约或证明计划，尚需独立复核。

### 3. 文献实际支持的命题

| 来源 | 核验状态 | 实际支持的内容 | 不支持或不能据此推出的内容 |
|---|---|---|---|
| S. W. Golomb，*A mathematical investigation of games of “take-away”*，1966，DOI `10.1016/S0021-9800(66)80016-9` | 元数据经 Eppstein 参考文献核对；本轮未独立重读原证 | 有限一维 take-away／subtraction 游戏周期性的历史源头 | 不把未重读的原始证明细节写成本轮已复核内容 |
| David Eppstein，*Faster Evaluation of Subtraction Games*，FUN 2018，arXiv:1804.06515 | `PRIMARY_READ` | 正文明确陈述有限减法集产生周期 nim-values；论文主要贡献是求值算法、复杂度与 subtract-a-square 等实例 | 没有据此得到本文签名下完整一阶理论可判定的声明；也不支持本项目的复杂度结论 |
| M. Presburger，1929；Christoph Haase，*A survival guide to Presburger arithmetic*，ACM SIGLOG News 5(3)，67–82，2018，DOI `10.1145/3242953.3242964` | 经典定理；Haase 元数据与综述入口已核对 | 加法与序的算术理论可判定，作为最终外部判定器来源 | 不替代“Grundy 层级可被 Presburger 定义”的中间证明；不给出本项目算法的效率保证 |
| Mathlib，`presburger.definable₁_iff_ultimately_periodic` | `FORMAL_LIBRARY` | 一维自然数集合可 Presburger 定义，当且仅当它最终周期；同页还记录乘法图不可 Presburger 定义 | 该库定理不是本项目主证明的必要依赖，也不自动计算某个游戏的周期证书 |
| Mignoty、Renard、Rigo、Whiteland，*Automatic proofs in combinatorial game theory*，IJGT 54，35，2025，DOI `10.1007/s00182-025-00953-3` | `METADATA_ABSTRACT`；出版商摘要、参考文献与补充材料入口已核对；ORBi 全文下载失败 | Büchi–Bruyère 型一阶自动证明方法与 Walnut 在 Wythoff 及其变体上的系统应用；说明“自动序列＋一阶逻辑＋博弈”已有强先例 | 未获得全文前，不声称该文逐字包含或排除 L3-A-S；更不能把工具使用本身当作原创性 |
| Duchêne、Parreau、Rigo，*Deciding game invariance*，Information and Computation 253，127–142，2017，DOI `10.1016/j.ic.2017.01.010` | 摘要与出版元数据已核对 | 对一类由无限字表达的序列，判定是否存在以该序列为 P 位集合的 invariant game | 这是游戏不变性逆问题，不是固定 Grundy 层级结构的一阶理论判定 |
| Feng、Fang、Luo、Guan，arXiv:2606.25276v1，2026 | `PRIMARY_READ`；仍为预印本 | 一般 LIA 可定义无偏博弈存在多项不可判定结果；已知终止时 WinState／LoseState 仍不可判定；terminating finite-depth 类中二者可判定 | 不得把“终止”误当作所有状态问题的可判定保证；也不得把 WinState 的可判定扩张为完整理论的可判定 |
| Kai Liang，*A Finite Automaton Approach to Combinatorial Games*，arXiv:2608.13273v2，2026 | `PRIMARY_READ`；预印本 | 候选自动机构造与严格验证的两阶段路线；覆盖更广的有偏、misère、octal 与 Kotzig’s nim 等问题 | 其更广或更新结果不能反向贬低成本项目的正确性证明，但也不能被本项目声称为已复现 |

### 4. F1 的定理—输入—结论矩阵

| 输入承诺 | WinForm／LoseForm | WinState／LoseState | 对 L3-A-S 的影响 |
|---|---|---|---|
| 任意 LIA 可定义无偏博弈 | 存在不可判定结果 | 存在不可判定结果 | 禁止向一般 LIA 游戏扩张 |
| 已知 terminating | 相应公式验证问题可判定 | 仍不可判定 | “每个位置会终止”本身不足以推出本项目结论 |
| terminating 且 finite-depth | 相应公式验证问题可判定 | 可判定 | 固定有限减法游戏可落入该状态级片段，但完整含量词理论仍需另证 |

**本轮纠正**：此前工作笔记把 `finite-depth` 误读为全局统一下降界。按 F1 定义，终止点深度为 0，胜态与负态分别通过有限后继的适当最小值／最大值递归定义。固定有限减法游戏中每个位置只有有限个严格更小的后继，因此可对位置数作强归纳，得到所有状态的深度均有定义。这个纠正只改变文献路由，不改变本候选的证明需求。

### 5. 已知结果、项目可复现量与可能新增量

| 分类 | 内容 |
|---|---|
| 已有结果 | 有限减法集 Grundy 序列最终周期；Presburger 可判定性；一维 Presburger 可定义性与最终周期性的经典联系；自动序列方法可判定更广的一阶问题 |
| 本项目可复现 | 从 mex 递推重建有限窗口证书；给出准确的 \(N,p\) 偏移；逐谓词构造 Presburger 翻译；用统一元算法组织固定结构的理论判定 |
| 可能新增量（仅项目内） | 一份明确区分固定结构、统一输入和对象语言的规格；可审计的终止性／正确性义务表；针对空层级、任意项、变量捕获和固定析取和的敌对测试 |
| 禁止声明 | “首次发现有限减法游戏周期”“首次把逻辑用于组合博弈”“完整 L3-A 已解决”“B1 已达到 L3”“算法多项式时间”“公开未检出所以学术原创” |

### 6. 范围没有偷换的自我审计

| 审计项 | 冻结口径 | 是否越界 |
|---|---|---|
| 游戏族 | 一维、单堆、无偏、正规玩法、非空有限减法集 | 不含一般 octal、Grundy’s game、Wythoff、多维或有偏游戏 |
| 位置语义 | \(n\in\mathbb N\)，合法移动 \(n\mapsto n-s\)，其中 \(s\in S\) 且 \(s\le n\) | 不含 sink、cumulative、word subtraction 等变体 |
| 对象语言 | 自然数一阶量词，\(0,1,+,<\) 与有限个层级谓词 | 不含量化规则集、集合变量、乘法或不动点 |
| 元层输入 | 算法可接受有限编码的 \(S\) 与句子 \(\varphi\) | 不表示对象语言内存在 \(\forall S\) |
| 目标 | 每个固定 \(\mathfrak M_S\) 的完整一阶理论可判定，并给出统一元算法 | 不是只判定若干实例，也不是任意 LIA 游戏理论 |
| 证据 | 一般证明与外部判定定理；有限试算仅用于找错 | 不用有限测试替代全称证明 |
| 评级 | 当前 `NOT_AWARDED` | 不因文件数量、程序运行或证明计划授予 L3 |

### 7. 公开 AI 项目查新证据及其限度

截至本轮检索：

- OpenAI `openai/math` 的 `CONTENTS.md` 与概览 TeX 中，对 `Presburger`、`Grundy`、`Sprague`、`nim-value`、`nim value`、`combinatorial game`、`subtraction game` 均无命中。递归树曾被截断，故这不是全部 PDF／Lean 文件的逐行排查。
- Anthropic 当前公开 README 所列六个项目 `zeta23`、`3sum-apsp`、`eth`、`vp-vnp`、`lattices`、`isp-hilbert-spaces` 不涉及本命题。
- Left to Solve 的 34,554 条公开提交元数据中，`Presburger`、`combinatorial game`、`nim-value`／`nim value` 均为 0 命中；`subtraction` 的 4 条记录分别是周期长度上界、additive sink subtraction、三移动减法游戏的一个步骤与 cumulative subtraction 的 tie-breaking，均非本命题。
- 以上只是 `REPOSITORY_SEARCH`。它们既没有检查所有关联代码全文，也不能证明“从未有人研究”。本路线的归属判断主要由经典数学文献决定，而不是由这些零命中决定。

### 8. 尚余证据缺口

1. Golomb 原始论文的历史证明未在本轮逐行重读；后续若写历史综述，应单独补读。
2. Mignoty 等人的付费正文未完整取得；本轮只使用出版商摘要能够支持的内容，不作“全文没有某命题”的断言。
3. F1 与 Liang 均为预印本，引用时必须保留版本号，不能写成已经同行评审的定论。
4. 本轮没有实现完整 Presburger 判定器，也没有 Lean 形式化；候选算法中的外部判定步骤仍是已引用定理，不是本项目新工程。
5. 第二轮仍须给出窗口引理、消去引理与统一算法的完整证明；本审计本身不授予任何闭合等级。

### 9. 参考文献入口

1. Eppstein, D. (2018). [Faster Evaluation of Subtraction Games](https://arxiv.org/abs/1804.06515).
2. Golomb, S. W. (1966). *A mathematical investigation of games of “take-away”*. DOI: `10.1016/S0021-9800(66)80016-9`.
3. Haase, C. (2018). [A survival guide to Presburger arithmetic](https://doi.org/10.1145/3242953.3242964).
4. Mathlib. [Presburger definability and semilinear sets](https://leanprover-community.github.io/mathlib4_docs/Mathlib/ModelTheory/Arithmetic/Presburger/Definability.html).
5. Mignoty, B., Renard, A., Rigo, M., & Whiteland, M. A. (2025). [Automatic proofs in combinatorial game theory](https://doi.org/10.1007/s00182-025-00953-3).
6. Duchêne, E., Parreau, A., & Rigo, M. (2017). [Deciding game invariance](https://arxiv.org/abs/1408.5274).
7. Feng, S., Fang, L., Luo, J., & Guan, Q. (2026). [Decidability and Undecidability Results for LIA-Definable Impartial Combinatorial Games](https://arxiv.org/abs/2606.25276v1), v1.
8. Liang, K. (2026). [A Finite Automaton Approach to Combinatorial Games](https://arxiv.org/abs/2608.13273), v2.

# Literature and Formalization Audit

## English Version

- **Project**: Elementary Mathematics Completion Project / B1 Combinatorial Game Theory
- **Round**: L3-A-S, Round 1 (R1)
- **Audit date**: 2026-12-05
- **Object**: the first-order theory of Grundy strata for games with a fixed finite subtraction set
- **Scope status**: `R1_SCOPE_FROZEN`
- **Theorem status**: `CANDIDATE_PROOF_PENDING`
- **L3 status**: `NOT_AWARDED`
- **Attribution**: expected to be a precise, effective, project-internal reconstruction of classical results; it must not be registered as established academic originality

### 1. Audit conclusions

1. Eventual periodicity of the Grundy sequence of a finite subtraction set is known. The relationship between unary Presburger-definable sets and ultimately periodic sets is also classical. Consequently, even a complete proof of the main candidate would not establish academic originality merely because public AI-project searches returned no exact match.
2. The main proof need not invoke the stronger theorem that first-order theories of automatic sequences are decidable. A shorter route is available: bounded values and a repeated window yield an eventual-period certificate; every Grundy-stratum predicate is replaced by a Presburger formula; a Presburger decision procedure is then invoked.
3. If Round 2 discharges every proof obligation, one may discuss a **closure audit of the restricted semantic theory L3-A-S**. This would not complete all of L3-A, would not make B1 reach L3, and would not automatically constitute an “original new L3 result” under the project brief.
4. F1's `finite-depth` condition is not a global uniform depth bound; it requires the depth of every winning or losing state to be defined. A fixed finite subtraction game satisfies this definition by strong induction on the position. F1's corresponding conclusion, however, concerns WinState/LoseState only and does not replace a decision procedure for the complete first-order theory studied here.
5. This route does not support a default expectation of an independent high-level AI for Math paper. Its value is a low-risk, rigorously delimited, auditable local closure rather than the appearance of a new theorem.

### 2. Evidence labels

- `PRIMARY_READ`: the relevant parts of the article or preprint have been read directly.
- `METADATA_ABSTRACT`: publication metadata, the abstract, or accessible pages have been checked, but the full text has not been independently read.
- `FORMAL_LIBRARY`: an exact statement in a formal library has been checked; this is evidence of precedent and boundaries, not a substitute for the project proof.
- `REPOSITORY_SEARCH`: only specified public files or metadata were searched; this is not an exhaustive web-wide or repository-wide proof.
- `PROJECT_DERIVATION`: a definition, reduction, or proof plan produced within this project and still requiring independent review.

### 3. What the literature actually supports

| Source | Verification status | What it supports | What it does not support |
|---|---|---|---|
| S. W. Golomb, *A mathematical investigation of games of “take-away”*, 1966, DOI `10.1016/S0021-9800(66)80016-9` | Metadata checked through Eppstein's bibliography; the original proof was not independently reread in this round | Historical source for periodicity in finite one-dimensional take-away/subtraction games | No unread detail of the original proof is registered as independently checked |
| David Eppstein, *Faster Evaluation of Subtraction Games*, FUN 2018, arXiv:1804.06515 | `PRIMARY_READ` | The text explicitly states that every finite subtraction set yields periodic nim-values; its main contributions concern evaluation algorithms, complexity, and examples including subtract-a-square | It does not thereby state decidability of the complete first-order theory in our signature, nor does it support any complexity claim for our algorithm |
| M. Presburger, 1929; Christoph Haase, *A survival guide to Presburger arithmetic*, ACM SIGLOG News 5(3), 67–82, 2018, DOI `10.1145/3242953.3242964` | Classical theorem; Haase metadata and survey entry checked | Decidability of arithmetic with addition and order, as the source of the final external decision procedure | It does not replace the intermediate proof that Grundy strata are Presburger-definable and gives no efficiency guarantee for our algorithm |
| Mathlib, `presburger.definable₁_iff_ultimately_periodic` | `FORMAL_LIBRARY` | A unary set of naturals is Presburger-definable iff it is ultimately periodic; the same page records that the graph of multiplication is not Presburger-definable | This library theorem is not a necessary dependency of the main proof and does not compute a period certificate for a game |
| Mignoty, Renard, Rigo, and Whiteland, *Automatic proofs in combinatorial game theory*, IJGT 54, 35, 2025, DOI `10.1007/s00182-025-00953-3` | `METADATA_ABSTRACT`; publisher abstract, references, and supplementary-material entry checked; ORBi full-text download failed | Büchi–Bruyère-type first-order automatic proof methods and systematic Walnut applications to Wythoff's game and variants; a strong precedent for “automatic sequences + first-order logic + games” | Without the full text, we do not assert that it either contains or excludes L3-A-S verbatim; using a tool is not itself originality |
| Duchêne, Parreau, and Rigo, *Deciding game invariance*, Information and Computation 253, 127–142, 2017, DOI `10.1016/j.ic.2017.01.010` | Abstract and publication metadata checked | For a class of sequences expressed by infinite words, decidability of whether an invariant game has the given sequence as its P-position set | This is an inverse game-invariance problem, not first-order model theory of fixed Grundy strata |
| Feng, Fang, Luo, and Guan, arXiv:2606.25276v1, 2026 | `PRIMARY_READ`; still a preprint | Several undecidability results for general LIA-definable impartial games; WinState/LoseState remain undecidable even under known termination; both are decidable for terminating finite-depth games | Termination alone must not be treated as a general decidability guarantee, and WinState decidability must not be extended to a complete theory |
| Kai Liang, *A Finite Automaton Approach to Combinatorial Games*, arXiv:2608.13273v2, 2026 | `PRIMARY_READ`; preprint | A two-stage candidate-automaton and rigorous-verification route covering broader partizan, misère, octal, and Kotzig's nim problems | Broader or newer results neither replace our correctness proof nor become results reproduced by this project |

### 4. F1 theorem–input–conclusion matrix

| Input promise | WinForm/LoseForm | WinState/LoseState | Consequence for L3-A-S |
|---|---|---|---|
| Arbitrary LIA-definable impartial games | Undecidability results | Undecidability results | No extension to general LIA games is licensed |
| Known terminating | Corresponding formula-verification problems decidable | Still undecidable | Termination of every position does not itself yield our conclusion |
| Terminating and finite-depth | Corresponding formula-verification problems decidable | Decidable | Fixed finite subtraction games fit this state-level fragment, but the full quantified theory still requires a separate proof |

**Correction made in this round**: an earlier working note misread `finite-depth` as a global uniform bound. Under F1's definition, terminal states have depth 0, while winning and losing states use appropriate finite-successor minima/maxima recursively. Every position in a fixed finite subtraction game has finitely many strictly smaller successors, so strong induction on the position shows that every state has defined depth. This correction changes the literature routing, not the proof obligations of our candidate.

### 5. Known results, reproducible content, and possible additions

| Category | Content |
|---|---|
| Known results | Eventual periodicity of finite-subtraction Grundy sequences; decidability of Presburger arithmetic; the classical unary definability/ultimate-periodicity connection; stronger first-order methods for automatic sequences |
| Reproducible in this project | Reconstructing a finite-window certificate from the mex recurrence; exact \(N,p\) offsets; predicate-by-predicate Presburger translation; a uniform meta-algorithm organizing theory decision for fixed structures |
| Possible additions, project-internal only | A specification separating fixed structures, uniform inputs, and object language; auditable termination/correctness obligations; adversarial tests for empty strata, arbitrary terms, variable capture, and fixed disjunctive sums |
| Forbidden claims | “First discovery of periodicity,” “first use of logic in combinatorial games,” “all of L3-A solved,” “B1 has reached L3,” “polynomial-time algorithm,” or “original because no public-project match was found” |

### 6. Scope-substitution self-audit

| Audit item | Frozen convention | Boundary |
|---|---|---|
| Game family | One-dimensional, single-heap, impartial, normal-play, nonempty finite subtraction set | Excludes general octal games, Grundy's game, Wythoff, multidimensional games, and partizan games |
| Position semantics | \(n\in\mathbb N\), legal moves \(n\mapsto n-s\) with \(s\in S\) and \(s\le n\) | Excludes sink, cumulative, word-subtraction, and other variants |
| Object language | First-order quantification over naturals, \(0,1,+,<\), and finitely many stratum predicates | No ruleset quantification, set variables, multiplication, or fixed points |
| Meta-level input | An algorithm may accept finite encodings of \(S\) and a sentence \(\varphi\) | This does not put \(\forall S\) inside the object language |
| Target | Decidability of the complete first-order theory of each fixed \(\mathfrak M_S\), with a uniform meta-algorithm | Neither instance evaluation nor the theory of arbitrary LIA games |
| Evidence | General proofs and an external decision theorem; finite experiments only seek errors | Finite tests never replace universal proofs |
| Rating | Currently `NOT_AWARDED` | File counts, program runs, and proof plans do not confer L3 |

### 7. Public AI-project novelty searches and their limits

As of this round:

- In `CONTENTS.md` and the overview TeX of OpenAI's `openai/math`, searches for `Presburger`, `Grundy`, `Sprague`, `nim-value`, `nim value`, `combinatorial game`, and `subtraction game` returned no matches. The recursive tree was truncated, so this was not a line-by-line inspection of every PDF/Lean file.
- The six projects listed in Anthropic's current public README—`zeta23`, `3sum-apsp`, `eth`, `vp-vnp`, `lattices`, and `isp-hilbert-spaces`—do not concern this proposition.
- Among 34,554 public submission-metadata records from Left to Solve, `Presburger`, `combinatorial game`, and `nim-value`/`nim value` had zero matches. The four `subtraction` records concern a period-length bound, additive sink subtraction, one step of a three-move subtraction-game project, and tie-breaking in cumulative subtraction; none states our proposition.
- These are `REPOSITORY_SEARCH` results only. They neither inspect all linked source text nor prove that nobody has studied the question. Attribution is determined primarily by the classical mathematical literature, not by these zero matches.

### 8. Remaining evidence gaps

1. Golomb's original proof was not reread line by line in this round; a historical survey would require a separate reading.
2. The paywalled full text of Mignoty et al. was not obtained. Only claims supported by the publisher abstract are used; no assertion is made about absence from the full article.
3. F1 and Liang are preprints. Version numbers must remain attached, and neither may be described as a peer-reviewed established result.
4. No complete Presburger decision procedure or Lean formalization was implemented in this round. The external decision step is a cited theorem, not new project engineering.
5. Round 2 must still supply complete proofs of the window lemma, elimination lemma, and uniform algorithm. This audit itself confers no closure rating.

### 9. Reference entry points

1. Eppstein, D. (2018). [Faster Evaluation of Subtraction Games](https://arxiv.org/abs/1804.06515).
2. Golomb, S. W. (1966). *A mathematical investigation of games of “take-away”*. DOI: `10.1016/S0021-9800(66)80016-9`.
3. Haase, C. (2018). [A survival guide to Presburger arithmetic](https://doi.org/10.1145/3242953.3242964).
4. Mathlib. [Presburger definability and semilinear sets](https://leanprover-community.github.io/mathlib4_docs/Mathlib/ModelTheory/Arithmetic/Presburger/Definability.html).
5. Mignoty, B., Renard, A., Rigo, M., & Whiteland, M. A. (2025). [Automatic proofs in combinatorial game theory](https://doi.org/10.1007/s00182-025-00953-3).
6. Duchêne, E., Parreau, A., & Rigo, M. (2017). [Deciding game invariance](https://arxiv.org/abs/1408.5274).
7. Feng, S., Fang, L., Luo, J., & Guan, Q. (2026). [Decidability and Undecidability Results for LIA-Definable Impartial Combinatorial Games](https://arxiv.org/abs/2606.25276v1), v1.
8. Liang, K. (2026). [A Finite Automaton Approach to Combinatorial Games](https://arxiv.org/abs/2608.13273), v2.
