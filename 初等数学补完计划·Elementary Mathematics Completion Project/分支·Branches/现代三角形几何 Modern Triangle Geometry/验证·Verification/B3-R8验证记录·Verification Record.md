# B3-R8 验证记录·Verification Record

> 日期：2026-12-08；范围：R8 本地正文层与验证层。  
> 状态：**B3-DM-76—85 已从头执行；四十个逐卡单元均为 EXECUTED；不授予 L1／L2／L3／L4，不进入 R9。**  
> Date: 8 December 2026; scope: local R8 text and verification layers. **B3-DM-76—85 were executed from scratch; all forty card-level cells are EXECUTED; no L1/L2/L3/L4 is awarded and R9 is not entered.**

## 中文版

### 0. 验证对象与结论

本记录对应[《问题图谱与研究边界》](../问题图谱与研究边界·Problem%20Map%20and%20Research%20Boundaries.md)与[机器台账](B3-R8问题与边界台账.json)。验证由两组程序承担：`B3-DM-76—84` 重放八卡核心路径并审计总账，`B3-DM-85` 独立执行八卡五维矩阵。最终存储矩阵与重新计算矩阵逐字段一致。

结论仅限本轮冻结范围：一张 `OPEN_AS_OF` 卡保留来源缺口；动态数据库与数值证据分账；三个曲线限定命题有精确证书；两个 RCF 条目只有未来规格。有限实例不推出全称命题，数值近零不推出精确零，本地通过不等于 GitHub 已同步。

### 1. 独立计数与范围闸门

| 项目 | 独立重算结果 | 验收含义 |
|---|---|---|
| 候选裁决 | 19：NEW_PROBLEM 8、OUT_OF_SCOPE 8、其余三类各 1 | 不以预设总数反向删增候选 |
| 正式问题卡 | 8；十七个公共字段加 problem | 精确命题、参数、日期、来源与已试路径齐全 |
| 开放状态 | 仅 B3-Q-01 为 OPEN_AS_OF 2026-12-08 | 只限冻结语料与项目记录的来源缺口 |
| 项目内解决／证明 | RESOLVED_HERE 单独或与 DATABASE_ASSERTION 组合共 2 卡；PROVED_HERE 3 卡 | 不推广为外部完备性 |
| 未来规格 | FUTURE_L3_CANDIDATE_SPEC 2 卡 | 不是算法、覆盖证明或可判定性定理 |
| 依赖 | 28 条；B3-Q 到 B3-Q 边为 0 | 只回指 R1—R7 既有接口 |
| 逐卡矩阵 | EXECUTED 40、PLANNED 0、TOTAL 40 | 每卡五维均实际运行 |

计数由候选、卡片、依赖和矩阵实际内容重算，不读取正文数字作为唯一依据。`B3-R7-C119` 继续阻止限定范围 L1；未核读现代论文、预印本和计算机主张保持 `NOT_REGISTERED`，通用 RCF 量词消去保持 `JUNCTION_ONLY`。

### 2. 核心证书实际执行

| 验证 | 对象 | 实际重放与通过条件 |
|---|---|---|
| B3-DM-76 | B3-Q-01 | C119 来源缺口与阻止项保留；P=O 有限精确构造比较通过 |
| B3-DM-77 | B3-Q-02 | 十四条带日期别名加四条排除覆盖 X(1)—X(18) |
| B3-DM-78 | B3-Q-03 | 浮点近零与精确 1/10000000000000000 非零分账；数值元数据齐全 |
| B3-DM-79 | B3-Q-04 | Steiner 主域正反向、对合、顶点拒绝与边线分案通过 |
| B3-DM-80 | B3-Q-05 | Kiepert 一般代入、独立等腰分解、参数分支与等边零参数拒绝通过 |
| B3-DM-81 | B3-Q-06 | 一般外接圆锥曲线恒等式、混合符号有限例、顶点与零系数拒绝通过 |
| B3-DM-82 | B3-Q-07 | 完整签名字段、缺字段拒绝、a² 正例和 a+b 反例通过 |
| B3-DM-83 | B3-Q-08 | 固定半代数例的真、假、退化拒绝及验证器／判定器区别通过 |
| B3-DM-84 | 八卡与总账 | 八卡、十九候选、十一项边界、二十八条依赖、日期与四十单元结构通过 |

九项核心证书全部从头通过。证书既检查正例，也检查预期拒绝：顶点零输出、零参数代表元、零系数三元组、不完整中心函数签名、退化半代数输入均不得静默通过。`PROVED_HERE` 只用于三个限定曲线命题，`RESOLVED_HERE` 只用于项目内对账或协议。

### 3. 精确见证与不可升级项

| 卡片 | 精确见证 | 禁止升级 |
|---|---|---|
| B3-Q-01 | R7 REL-003 的 P=O 参数等价与有限重放 | 不推出经典外部命名的一般等价 |
| B3-Q-02 | 访问日期 2026-12-07；核查日期 2026-12-08；未刷新网页 | 不推出 X(19) 起或永久中心总数 |
| B3-Q-03 | 浮点 -2.220446049250313e-16；精确残差 1/10000000000000000 | NUMERIC_EXPERIMENT 不推出精确零 |
| B3-Q-04 | 有限点 1:2:-2/3 在 E_S 上，其像在无穷远线；对合成立 | 顶点代数延伸不推出原变换有定义 |
| B3-Q-05 | 等腰有限式 H=x(y-z)；K(0,1)=4:2:2 与 0:1:1 区分 | 零集不推出参数像；等边零式不推出全平面轨迹 |
| B3-Q-06 | 混合符号例 L=109/144，圆锥式 218/3=96L | 有限接口不推出所有曲线分类 |
| B3-Q-07 | a² 输出 4:9:16；缩放后 16:36:64；a+b 给出 5≠6 | 有限例不推出签名全集可判定性 |
| B3-Q-08 | cross=12；两个垂直平分线点积为 0；三个平方距离均为 5 | 单一有理验证不推出通用 RCF 算法 |

Q03 的浮点环境与绝对容差已写入卡面，精确残差和浮点残差分别保存。Q04—Q06 的符号恒等式是一般证明的一部分，表中的有限点只是独立见证，不能反向替代一般证明。Q07—Q08 的有限例只校准规格输入与拒绝行为。

### 4. 八卡五维矩阵

| 问题卡 | 精确陈述 | 来源日期 | 已试路径 | 部分结果 | 不可推出 |
|---|---|---|---|---|---|
| B3-Q-01 | EXECUTED | EXECUTED | EXECUTED | EXECUTED | EXECUTED |
| B3-Q-02 | EXECUTED | EXECUTED | EXECUTED | EXECUTED | EXECUTED |
| B3-Q-03 | EXECUTED | EXECUTED | EXECUTED | EXECUTED | EXECUTED |
| B3-Q-04 | EXECUTED | EXECUTED | EXECUTED | EXECUTED | EXECUTED |
| B3-Q-05 | EXECUTED | EXECUTED | EXECUTED | EXECUTED | EXECUTED |
| B3-Q-06 | EXECUTED | EXECUTED | EXECUTED | EXECUTED | EXECUTED |
| B3-Q-07 | EXECUTED | EXECUTED | EXECUTED | EXECUTED | EXECUTED |
| B3-Q-08 | EXECUTED | EXECUTED | EXECUTED | EXECUTED | EXECUTED |
| 合计 | 8 | 8 | 8 | 8 | 8 |

每个单元都有独立处理器、实际测试列表和双语理由； 四十个单元中没有 `NOT_APPLICABLE`，也没有以 R7 组证书链接冒充 R8 执行。

| 维度 | 实际处理器 | 通过判据 |
|---|---|---|
| exact_statement | 逐卡关键命题词、参数与退化边界、双语字段 | 八卡均通过，参数词可位于 definition 或 domain |
| source_date | checked_at、revision、来源与动态快照 | Q02 另核十四条 2026-12-07 访问日期 |
| attempted_path_replay | 分别调用 B3-DM-76—83 | 八项核心路径真实执行，不能只给旧链接 |
| partial_result_replay | 每卡独立有限或台账见证 | REL-003、14+4、精确曲线与构造例均重放 |
| non_entailment_guard | 卡级禁止推论＋全局不授级／不进入 R9 停止线 | 边界裁决、未来规格与 C119 阻止项均保持 |

`B3-DM-85` 在台账已为最终状态时，要求存储矩阵与当场重算矩阵完全一致，包括每单元的测试列表与理由。因此，手工把 `PLANNED` 改成 `EXECUTED` 而不运行处理器不能通过最终回归。

### 5. 终审修正与失败运行处置

| 终审问题 | 修正 | 为何属于实质修正 |
|---|---|---|
| 证据列表被当作精确字符串成员匹配 | 改为对双语证据项连接后检查 NUMERIC_EXPERIMENT | 修正读取器，不改变数值结论 |
| 矩阵把全局不授级停止线误要求为每卡逐字字段 | 全局停止线由总账检查，卡级只查自身不可推出项 | 避免为迎合测试机械复制警告 |
| e≠0 位于 domain 而测试只查 definition | 精确陈述维度联合检查命题与参数范围 | 符合 R1 将命题和参数分字段的规范 |
| Q08 完备性守卫只查中文而卡面用 completeness | 守卫改为检查实际双语标记 | 消除语言假阴性，不放宽数学条件 |
| Q03 未在卡面完整保存数值元数据 | 补入原式、输入、mant_dig=53、容差、环境、两种残差与分类 | 使 RESOLVED_HERE 的协议与自身登记一致 |
| Q06 错回指齐次三线坐标 T03-O03 | 改为实际使用的齐次重心坐标 T03-O01，并细化定理来源 | 修复证明链而非改动公式 |
| Q01 检索措辞可能被误读为本轮重新打开外部材料 | 明示只回查冻结记录，未重新打开外部 PDF 或网页 | 防止虚构新的外部检索覆盖 |
| 一般圆锥曲线有限检查曾有自减恒真风险 | 改为代入独立恒等式并要求 L=109/144 非零 | 排除 0=0 或 A-A 式伪测试 |
| 导入模块产生 __pycache__ | 最终执行使用 -B，交付验收排除缓存 | 缓存不进入正典与分层包 |

中间失败运行不作为最终通过记录；每次修正后均从头重跑相关程序，最后再次运行九项核心证书与完整四十单元矩阵。终审没有为保持旧措辞而删除反例，也没有把测试器的错误当作数学反例。

### 6. 最终输出

以下为九项核心证书的完整最终输出，以及 `B3-DM-85` 的汇总输出。四十行逐卡输出由程序实际产生；每个单元的明细同时保存在机器台账的 `test_matrix.by_card` 中。

```text
B3-DM-76 PASS | C119 dated SOURCE_GAP preserved; exact finite P=O replay passed; no general naming equivalence claimed
B3-DM-77 PASS | 14 dated DATABASE_ASSERTION aliases + 4 exclusions = X(1)—X(18); X(19)+ unchanged
B3-DM-78 PASS | floating residual -2.220446049250313e-16 is only a candidate; exact residual at e=1/10^8 is 1/10000000000000000
B3-DM-79 PASS | Steiner two-way correspondence and involution on xyz!=0; vertices and ordinary sideline case separated
B3-DM-80 PASS | Kiepert substitution, independent isosceles split, parameter branch and equilateral zero-parameter rejection passed
B3-DM-81 PASS | general circumconic identity with arbitrary nonzero (p,q,r), vertex boundary and zero-form rejection passed
B3-DM-82 PASS | Q07 complete signature and rejection audited; a^2 positive example and a+b counterexample replayed; no algorithm claimed
B3-DM-83 PASS | Q08 fixed rational example: true, false and domain-reject replayed exactly; no quantifier elimination invoked
B3-DM-84 PASS | 8 cards, 19 candidates, 11 boundaries, 28 traceable dependencies, dated statuses and 40 matrix cells audited
ALL B3-R8 PROBLEM AND BOUNDARY CERTIFICATES PASSED 9/9
CANDIDATES 19 | PROBLEM_CARDS 8 | BOUNDARIES 11 | OPEN_AS_OF 1 | FUTURE_L3_SPECS 2
FINITE CASES ARE NOT GENERAL PROOFS | NO DECIDABILITY THEOREM | NO L1/L2/L3/L4 | NO R9
B3-DM-85 PASS | EXECUTED 40 | PLANNED 0 | TOTAL 40
Every cell was individually evaluated; no R7 link or group certificate was counted as an R8 cell.
FINITE CASES ARE NOT GENERAL PROOFS | NO DECIDABILITY THEOREM | NO RATING | NO R9
```

### 7. 交付验收与 R9 接口

正式交付验收另行检查双语结构、YAML／JSON 一致、递归链接、历史哈希、程序从头执行、清单、缓存和四十八份完整还原范围，见[《R8 交付验收》](B3-R8交付验收·Delivery%20Acceptance.py)与[《R8 文件清单》](B3-R8文件清单.json)。验收程序与证书程序分开，AST 解析不等于实际运行。

R9 仍须裁决教程链、漏项、重名、动态状态、未来规格误读风险及 `B3-R7-C119`。R8 不自行解决经典反垂足外部命名缺口，不宣布任何 RCF 可判定性定理，不授予任何闭合级别；完成分层打包与实际还原复验后停止。

## English Version

### 0. Objects Verified and Conclusion

This record accompanies the [*Problem Map and Research Boundaries*](../问题图谱与研究边界·Problem%20Map%20and%20Research%20Boundaries.md) and the [machine ledger](B3-R8问题与边界台账.json). Two programs perform verification: `B3-DM-76—84` replay the eight core paths and audit the ledger, while `B3-DM-85` independently executes the eight-card, five-dimension matrix. The final stored matrix agrees field by field with a freshly recomputed matrix.

The conclusion is limited to this round's freeze: one `OPEN_AS_OF` card retains a source gap; dynamic-database and numerical evidence remain separate; three restricted curve propositions have exact certificates; and two RCF entries contain only future specifications. Finite instances do not imply universal propositions, numerical near-zero does not imply exact zero, and local acceptance does not mean GitHub synchronization.

### 1. Independent Counts and Scope Gates

| Item | Independent recomputation | Acceptance meaning |
|---|---|---|
| Candidate decisions | 19: NEW_PROBLEM 8, OUT_OF_SCOPE 8, and one in each other class | No candidate is added or removed to fit a preset total |
| Formal problem cards | 8; seventeen common fields plus problem | Exact proposition, parameters, date, sources and attempted paths present |
| Open status | Only B3-Q-01 is OPEN_AS_OF 2026-12-08 | Only a source gap within frozen corpus and project records |
| Project resolution/proof | Two cards use RESOLVED_HERE alone or with DATABASE_ASSERTION; three use PROVED_HERE | No external completeness follows |
| Future specifications | Two FUTURE_L3_CANDIDATE_SPEC cards | Not an algorithm, coverage proof or decidability theorem |
| Dependencies | 28 edges; zero B3-Q-to-B3-Q edges | Only existing R1—R7 interfaces |
| Card matrix | EXECUTED 40, PLANNED 0, TOTAL 40 | Five dimensions actually run for every card |

Counts are recomputed from actual candidates, cards, dependencies and matrix content; prose totals are not the sole evidence. `B3-R7-C119` continues to block scoped L1. Unread modern papers, preprints and computer claims remain `NOT_REGISTERED`, and general RCF quantifier elimination remains `JUNCTION_ONLY`.

### 2. Actual Execution of Core Certificates

| Verification | Object | Actual replay and passing condition |
|---|---|---|
| B3-DM-76 | B3-Q-01 | C119 source gap and blocker preserved; exact finite P=O construction comparison passed |
| B3-DM-77 | B3-Q-02 | Fourteen dated aliases plus four exclusions cover X(1)—X(18) |
| B3-DM-78 | B3-Q-03 | Floating near-zero separated from exact nonzero 1/10000000000000000; numeric metadata complete |
| B3-DM-79 | B3-Q-04 | Steiner forward/backward correspondence, involution, vertex rejection and sideline cases passed |
| B3-DM-80 | B3-Q-05 | Kiepert general substitution, independent isosceles split, parameter branch and equilateral zero-parameter rejection passed |
| B3-DM-81 | B3-Q-06 | General circumconic identity, mixed-sign finite example, vertex and zero-coefficient rejection passed |
| B3-DM-82 | B3-Q-07 | Complete signature fields, missing-field rejection, a² positive example and a+b counterexample passed |
| B3-DM-83 | B3-Q-08 | True, false and degenerate rejection in the fixed semi-algebraic example; verifier/decider distinction passed |
| B3-DM-84 | Eight cards and ledger | Eight cards, nineteen candidates, eleven boundaries, twenty-eight dependencies, dates and forty-cell structure passed |

All nine core certificates pass from scratch. They check positive examples and expected rejections alike: zero output at vertices, zero parameter representatives, a zero coefficient triple, incomplete center-function signatures and degenerate semi-algebraic inputs cannot pass silently. `PROVED_HERE` applies only to three restricted curve propositions, and `RESOLVED_HERE` only to project-internal reconciliation or protocol.

### 3. Exact Witnesses and Forbidden Upgrades

| Card | Exact witness | Forbidden upgrade |
|---|---|---|
| B3-Q-01 | P=O parameter equivalence in R7 REL-003 and its finite replay | No general equivalence with the classical external name follows |
| B3-Q-02 | Access date 2026-12-07; checking date 2026-12-08; no web refresh | Nothing follows about X(19) onward or a permanent center total |
| B3-Q-03 | Floating -2.220446049250313e-16; exact residual 1/10000000000000000 | NUMERIC_EXPERIMENT does not imply exact zero |
| B3-Q-04 | Finite point 1:2:-2/3 lies on E_S, its image on the line at infinity; involution holds | Algebraic extension at vertices does not define the original transform |
| B3-Q-05 | Finite isosceles H=x(y-z); K(0,1)=4:2:2 distinguished from 0:1:1 | Zero set is not the parameter image; equilateral zero form is not a whole-plane locus |
| B3-Q-06 | Mixed-sign example L=109/144 and conic value 218/3=96L | The finite interface does not classify all curves |
| B3-Q-07 | a² gives 4:9:16, scaled 16:36:64; a+b gives 5≠6 | Finite examples do not decide the full signature universe |
| B3-Q-08 | cross=12; both perpendicular-bisector dot products zero; all squared distances five | One rational verification is not a general RCF algorithm |

Q03 stores its floating environment and absolute tolerance on the card, with exact and floating residuals retained separately. The symbolic identities in Q04—Q06 are part of general proofs; finite points in the table are independent witnesses and cannot replace those proofs. Finite examples in Q07—Q08 calibrate only specification inputs and rejection behavior.

### 4. Eight-card, Five-dimension Matrix

| Problem card | Exact statement | Source date | Attempted path | Partial result | Non-entailment |
|---|---|---|---|---|---|
| B3-Q-01 | EXECUTED | EXECUTED | EXECUTED | EXECUTED | EXECUTED |
| B3-Q-02 | EXECUTED | EXECUTED | EXECUTED | EXECUTED | EXECUTED |
| B3-Q-03 | EXECUTED | EXECUTED | EXECUTED | EXECUTED | EXECUTED |
| B3-Q-04 | EXECUTED | EXECUTED | EXECUTED | EXECUTED | EXECUTED |
| B3-Q-05 | EXECUTED | EXECUTED | EXECUTED | EXECUTED | EXECUTED |
| B3-Q-06 | EXECUTED | EXECUTED | EXECUTED | EXECUTED | EXECUTED |
| B3-Q-07 | EXECUTED | EXECUTED | EXECUTED | EXECUTED | EXECUTED |
| B3-Q-08 | EXECUTED | EXECUTED | EXECUTED | EXECUTED | EXECUTED |
| TOTAL | 8 | 8 | 8 | 8 | 8 |

Every cell has its own handler, actual test list and bilingual reason. None of the forty cells is `NOT_APPLICABLE`, and no R7 group-certificate link is counted as R8 execution.

| Dimension | Actual handler | Passing criterion |
|---|---|---|
| exact_statement | Card-specific proposition tokens, parameter and degeneracy boundaries, bilingual fields | All eight cards pass; a parameter token may occur in definition or domain |
| source_date | checked_at, revision, sources and dynamic snapshot dates | Q02 additionally checks fourteen access dates of 2026-12-07 |
| attempted_path_replay | Calls B3-DM-76—83 separately | Eight core paths actually execute; old links alone are insufficient |
| partial_result_replay | Independent finite or ledger witness for each card | REL-003, 14+4, exact curve and construction examples replayed |
| non_entailment_guard | Card-specific forbidden inferences plus the global no-rating/no-R9 stop line | Boundary decisions, future specifications and the C119 blocker remain intact |

Once the ledger is in its final state, `B3-DM-85` requires the stored matrix to equal the immediately recomputed matrix, including every cell's test list and reason. Manually changing `PLANNED` to `EXECUTED` without running the handlers therefore cannot pass final regression.

### 5. Review Corrections and Treatment of Failed Runs

| Review issue | Correction | Why the correction is substantive |
|---|---|---|
| Evidence list was tested as exact string membership | Joined bilingual evidence items before checking NUMERIC_EXPERIMENT | Fixes the reader without changing the numerical result |
| The matrix required the global no-rating stop line verbatim on every card | The ledger checks the global stop line; each card checks its own non-entailments | Avoids mechanically duplicated warnings merely to satisfy a test |
| e≠0 occurs in domain while the test inspected only definition | The exact-statement dimension checks both proposition and parameter range | Matches R1 separation of proposition and parameters |
| Q08 completeness guard searched only Chinese while the card uses completeness | The guard now checks the actual bilingual marker | Removes a language false negative without relaxing mathematics |
| Q03 lacked complete numeric metadata on the card | Added original expression, input, mant_dig=53, tolerance, environment, both residuals and classification | Makes RESOLVED_HERE consistent with its own protocol |
| Q06 incorrectly referenced homogeneous trilinear coordinates T03-O03 | Changed to the actually used homogeneous barycentric coordinates T03-O01 and refined theorem sources | Repairs the proof chain rather than altering the formula |
| Q01 search wording could be misread as reopening external material in R8 | States that only frozen records were rechecked and no external PDF or web page was reopened | Prevents invented new external search coverage |
| A finite general-conic check risked a self-subtraction tautology | Uses the independent identity and requires the nonzero witness L=109/144 | Excludes pseudo-tests of the form 0=0 or A-A |
| Module imports produced __pycache__ | Final execution uses -B and delivery acceptance rejects caches | Caches enter neither the canonical tree nor layered packages |

Intermediate failed runs are not presented as final passes. After every correction, the relevant programs were rerun from scratch, followed by another full run of the nine core certificates and all forty matrix cells. No counterexample was deleted to preserve old wording, and no test-harness error was treated as a mathematical counterexample.

### 6. Final Output

The following is the complete final output of the nine core certificates and the summary output of `B3-DM-85`. The forty card-level output lines were actually produced; every cell's details are also stored in `test_matrix.by_card` in the machine ledger.

```text
B3-DM-76 PASS | C119 dated SOURCE_GAP preserved; exact finite P=O replay passed; no general naming equivalence claimed
B3-DM-77 PASS | 14 dated DATABASE_ASSERTION aliases + 4 exclusions = X(1)—X(18); X(19)+ unchanged
B3-DM-78 PASS | floating residual -2.220446049250313e-16 is only a candidate; exact residual at e=1/10^8 is 1/10000000000000000
B3-DM-79 PASS | Steiner two-way correspondence and involution on xyz!=0; vertices and ordinary sideline case separated
B3-DM-80 PASS | Kiepert substitution, independent isosceles split, parameter branch and equilateral zero-parameter rejection passed
B3-DM-81 PASS | general circumconic identity with arbitrary nonzero (p,q,r), vertex boundary and zero-form rejection passed
B3-DM-82 PASS | Q07 complete signature and rejection audited; a^2 positive example and a+b counterexample replayed; no algorithm claimed
B3-DM-83 PASS | Q08 fixed rational example: true, false and domain-reject replayed exactly; no quantifier elimination invoked
B3-DM-84 PASS | 8 cards, 19 candidates, 11 boundaries, 28 traceable dependencies, dated statuses and 40 matrix cells audited
ALL B3-R8 PROBLEM AND BOUNDARY CERTIFICATES PASSED 9/9
CANDIDATES 19 | PROBLEM_CARDS 8 | BOUNDARIES 11 | OPEN_AS_OF 1 | FUTURE_L3_SPECS 2
FINITE CASES ARE NOT GENERAL PROOFS | NO DECIDABILITY THEOREM | NO L1/L2/L3/L4 | NO R9
B3-DM-85 PASS | EXECUTED 40 | PLANNED 0 | TOTAL 40
Every cell was individually evaluated; no R7 link or group certificate was counted as an R8 cell.
FINITE CASES ARE NOT GENERAL PROOFS | NO DECIDABILITY THEOREM | NO RATING | NO R9
```

### 7. Delivery Acceptance and the R9 Interface

Separate delivery acceptance checks bilingual structure, YAML/JSON equality, recursive links, historical hashes, fresh program execution, manifest, caches and the forty-eight-file complete restoration scope; see [*R8 Delivery Acceptance*](B3-R8交付验收·Delivery%20Acceptance.py) and the [*R8 File Manifest*](B3-R8文件清单.json). Acceptance is separate from the certificates, and AST parsing is not actual execution.

R9 must still adjudicate the tutorial chain, omissions, duplicate names, dynamic statuses, the risk of misreading future specifications, and `B3-R7-C119`. R8 neither resolves the classical external antipedal naming gap nor announces an RCF decidability theorem, and it awards no closure level. It stops after layered packaging and actual restoration reverification.
