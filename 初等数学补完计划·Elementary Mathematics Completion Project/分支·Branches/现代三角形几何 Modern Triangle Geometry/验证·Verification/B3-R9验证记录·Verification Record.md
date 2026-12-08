# B3-R9 验证记录·Verification Record

> 日期：2026-12-08；范围：R9 全书、完整历史、三层交付与五十六份文件的实际还原本体。  
> 状态：**原 R7 申请口径的限定范围 L1 拒绝；指定 R2—R8 教程链的限定范围 L2 在全部最终门通过后生效；L3、L4 不予裁决。**  
> Date: 8 December 2026; scope: the R9 whole book, complete history, three-layer delivery and actual restoration of fifty-six files. **The original R7 request for scoped L1 is refused; scoped L2 for the designated R2—R8 tutorial chain becomes active only after every final gate passes; L3 and L4 are not adjudicated.**

## 中文版

### 0. 验证对象与最终结论

本记录对应[《全书复核与边界固化》](../全书复核与边界固化·Whole-Book%20Review%20and%20Boundary%20Consolidation.md)、[机器台账](B3-R9全书复核台账.json)和[《R9 交付验收》](B3-R9交付验收·Delivery%20Acceptance.py)。验证分为实际数学证书、独立习题重放、全书结构／来源／评级复核、历史与清单保护、ZIP 实际还原五层。任何一层失败都不能用其余层的通过抵消。

| 对象 | 独立重算与实际结果 | 结论边界 |
|---|---|---|
| 正文 | 13 份；R1—R8 十二份每语 1662 个公式节点、44 张表格 | 公式多重集、表格形状、代码块和标识符双语一致 |
| 正式卡 | 110；OBJECT 77、THEOREM 17、METHOD 8、PROBLEM 8 | 110 个唯一 `dedup_key`；对象卡无重复标题 |
| 依赖 | 411 条记录；217 条正式卡边；103 条对象边 | 无循环、无自环；局部引理按文档解析 |
| 习题 | 25 组中文题、英文题、中文解答、英文解答 | `B3-DM-86` 独立精确重放 25／25 |
| 程序 | `B3-DM-01—87` 连续覆盖；21 个 Python 文件 AST 解析 | 解析与实际执行分开；旧交付验收不越权在新范围运行 |
| 历史 | R1—R8 48 份正典负载；96 条历史清单记录 | 全部哈希与字节数通过；兼容 `path` 和 `canonical_path` |
| 完整交付 | 13＋42＋1＝56 份；三个短路径 ZIP | CRC、UTF-8 路径、逐字节比较和还原树验收通过 |

限定 L2 只覆盖指定教程链。`B3-R7-C119` 继续阻止限定 L1；两个 RCF 条目仍只是未来规格；动态数据库与未冻结文献没有被宣告闭合。

### 1. 全书结构、链接和历史清单

十三份正文均分别解析中文和英文 Pandoc AST。R9 正文本身有八个编号章节、每语八张表格且没有公式或代码块；其机器台账保存每份正文的独立统计和 SHA256。全部 Markdown 本地链接均解码后定位到正典树内的实际文件，没有以目录外部文件补足链接。

| 复核项 | 实际判据 | 结果 |
|---|---|---|
| 公式 | 比较双语规范化 Math 节点多重集，不搜索 `$$` 代替 | 十二份历史正文每语合计 1662，镜像一致 |
| 表格 | 比较列数与逐行单元格形状 | 十二份历史正文每语合计 44，镜像一致 |
| 卡片 | 六份卡片正文的双语 YAML 与 R7／R8 JSON 对照 | 110 张卡及公共字段一致 |
| 依赖 | 正式卡全局图、对象子图、十个公理接口和文档局部引理分别解析 | 411 条全部有去向；217／103 条边无循环 |
| 历史清单 | R1—R8 八份清单逐项重算路径、SHA256 和字节数 | 96／96；R1 的 `canonical_path` 不再漏检 |
| 历史字节 | R9 验收内嵌 R1—R8 48 份文件的预期 SHA256 | 48／48 未变，Q06 旧表没有被静默改写 |

`Euler line` 的跨类型同名经人工与机器双重核对：它分别属于 `B3-THM-05` 和 `T02-O27`，不是两个对象主卡。全书唯一 `dedup_key` 计数仍为 110。

### 2. `B3-DM-01—85` 历史程序从头回归

以下程序均用 `python3 -B` 在独立进程中从头执行，工作目录为被验收的 B3 根目录。旧交付验收脚本含各自历史文件数停止线，因此 R9 对它们进行 AST 与字节保护，不在 56 份新范围中强行运行；数学证书本身则全部实际重跑。

| 轮次 | 程序范围 | 最终输出闸门 |
|---|---|---|
| R1 | `B3-DM-01—13` | `ALL B3-R1 COORDINATE CHECKS PASSED (13/13)` |
| R2 | `B3-DM-14—28` | `ALL B3-R2 SYMBOLIC AND CONSTRUCTION CHECKS PASSED (15/15)` |
| R3 | `B3-DM-29—36` | `ALL B3-R3 THEOREM AND SPECIAL-CASE CHECKS PASSED (8/8)` |
| R4 | `B3-DM-37—44` | `ALL B3-R4 CENTER AND TANGENCY CHECKS PASSED (8/8)` |
| R5 | `B3-DM-45—52` | `ALL B3-R5 DERIVED CONJUGACY AND PARAMETER CHECKS PASSED (8/8)` |
| R6 | `B3-DM-53—60` | `ALL B3-R6 METHOD AND FAILURE CHECKS PASSED (8/8)` |
| R7 | `B3-DM-61—75` | 十四项组证书及 `EXECUTED 382／NOT_APPLICABLE 157／TOTAL 539` |
| R8 | `B3-DM-76—85` | 九项核心证书及 `EXECUTED 40／PLANNED 0／TOTAL 40` |

输出解析同时接受 `PASS B3-DM-nn` 与 `B3-DM-nn PASS` 两种既有格式。最终集合恰好覆盖 01—87，不以“进程返回零”代替逐编号输出检查。

### 3. `B3-DM-86`：二十五道习题独立重放

[《R9 习题独立重放》](B3-R9习题独立重放·Independent%20Exercise%20Replay.py)先从四个章节核对双语题目和解答的存在性，再用有理数、精确根式和符号恒等式重算。预期值来自独立计算，不是从解答文本提取。

| 习题 | 独立精确见证或协议 |
|---|---|
| B3-EX-01 | `G=1:1:1`，坐标和 3，仿射点等于三顶点平均 |
| B3-EX-02 | `X=0:1:1`、`Y=2:0:1`、`Z=2:-1:0`，`1+rst=0` |
| B3-EX-03 | 圆幂 12；有向距离 -6、-2；切线长 `2*sqrt(3)` |
| B3-EX-04 | 等幂差 `8*x-19`，根轴 `x=19/8` |
| B3-EX-05 | `O=(2,3/2)`、`G=(4/3,1)`、`H=(0,0)`，`OH=3OG` |
| B3-EX-06 | `N=(1,3/4)`，三个边中点的平方距离均为 `25/16` |
| B3-EX-07 | `D=(64/25,27/25)`，三个垂足共线于 BC |
| B3-EX-08 | `Ge=6:2:3`，Cartesian `(8/11,9/11)` |
| B3-EX-09 | `Na=1:3:2`，Cartesian `(2,1)` |
| B3-EX-10 | `G=K` 等价于三边平方相等；等边垂足三点重心有独立精确见证 |
| B3-EX-11 | `IN=1/4`，`F=1:3:8=(1,2)`，`IF=1`、`NF=5/4` |
| B3-EX-12 | 仅 `A'=-25:9:16` 坐标和为零，行列式非零 |
| B3-EX-13 | `P*=150:27:32`，坐标和 209；顶点回代产生零三元组并拒绝 |
| B3-EX-14 | 等截积 `6:18:12=Na`；坐标和 11、6；输出和判据 36 |
| B3-EX-15 | 两个 Brocard 代表元及等角共轭一致，`cot(omega)=25/12` |
| B3-EX-16 | `-(7/25)x-y+z=0`，O、K 均满足且两点不同 |
| B3-EX-17 | 合法代表元为 G；零参数与两个构造退化参数分别计算 |
| B3-EX-18 | 等幂差 `8*x-21`，根轴 `x=21/8` |
| B3-EX-19 | `P=6:4:3`；改动后的 Z 与既有比例不兼容 |
| B3-EX-20 | 恒等式与坐标均给 `OH^2=25/4` |
| B3-EX-21 | 不动点恰为 `OX=k`；圆心明确拒绝 |
| B3-EX-22 | `N=(1,3/4)`、`D=O`，九点圆方程精确代入通过 |
| B3-EX-23 | 零集分为 `x=0` 与 `y=z`；参数像第二、第三坐标相同 |
| B3-EX-24 | 浮点、零三元组、零坐标和和零分母均在规范化前拒绝 |
| B3-EX-25 | 精确非零残差 `1e-16` 也小于 `1e-9`，数值近零不升级为精确零 |

这些重放是题解的独立见证，不把有限例升级为一般证明。EX10 的充要性还回指既有 Lemoine 定理链；EX17、EX23 的参数像与代数零集继续分开。

### 4. `B3-DM-87`：来源、勘误和评级复核

[《R9 全书复核证书》](B3-R9全书复核证书·Whole-Book%20Review%20Certificates.py)重新计算章节统计、卡片、依赖、来源定位、历史清单和有效阅读接口。[《C119 来源审计》](B3-R9-C119来源审计.json)在同一冻结 PDF 上再次执行，而非联网寻找新来源。

| 项目 | 实际执行结果 | 不可升级项 |
|---|---|---|
| C119 冻结文件 | SHA256 完全一致；160 页；默认 `pdftotext` 提取 187927 字符 | 四种 antipedal 写法均为 0，pedal 为 60；只支持冻结来源缺口 |
| T04-O03 | 项目暂用名称、定义域、退化条件和 `PENDING_EQUIVALENCE` 均在卡面保留 | `P=O` 特例不解决任意 P 的外部命名等价 |
| Q06 四方对照 | 中英文汇总表均为旧 `T03-O03`；YAML 与 JSON 均为 `T03-O01` | 只有 `B3-CAL-05` 指定有效覆盖；旧文件不改字节 |
| 其余问题卡 | 七张卡的中英文汇总依赖与机器卡逐项一致 | 不借一处勘误扩大为全书普遍错误 |
| 来源边界 | 六个冻结来源；S02 日期 2026-12-07；旧 `PENDING` 保留 | 无第七来源、无 X(19) 起覆盖、无新 `PASSAGES` |
| 评级 | L1 拒绝；限定 L2 仅指定教程链；L3／L4 不裁决 | 不推出经典命名等价、通用 RCF 算法或全领域闭合 |

若在其他环境未提供同一冻结 PDF，证书只能报告嵌入审计记录通过，并明确“不声称新提取”。本次源树与最终还原树均使用 `--require-frozen-pdf` 实际重放，未以记录核验代替文件复核。

### 5. 终审修正与失败运行处置

中间失败运行不作为最终通过记录。下表区分测试器缺陷、台账生成缺陷和正文问题；每次修正后都从头重跑相关证书，最终再运行全量验收。

| 中间问题 | 修正 | 本质与数学影响 |
|---|---|---|
| 预检输出解析漏掉 DM01—60 | 同时识别 `PASS B3-DM-nn` 与 `B3-DM-nn PASS` | 旧程序实际均返回成功；是覆盖统计器格式假设错误 |
| EX10 比较矩阵与列表且叉积符号写反 | 转为列表并使用实际叉积方向 | 测试器错误；G＝K 的边长条件不变 |
| EX14 把两点点积当作输出和判据 | 改为同一点三坐标两两乘积之和 36 | 测试器公式错误；题解原判据正确 |
| EX17 用结构相等比较多项规定式，并误设 t 非零 | 改为展开差为零，允许 t＝0 后对根集去重 | 恢复构造退化参数 0；不是数学反例 |
| EX23 用结构相等比较因式分解 | 改为展开差为零 | 测试器表示问题；两个代数分支不变 |
| 台账生成把对象边算成 154 | 目标集合限为对象卡 ID，重算为 103 | 此前把对象到定理等正式卡边也计入；不改变 217 条总正式卡边 |
| DM87 定理卡与方法卡注册表把 `(path, card)` 二元组当字典 | 统一用 `for _, c in cards` 解包后读取卡片 | 验收脚本类型错误；110 张卡及其字段不变 |
| DM87 局部引理检查只接受一种英文分隔符和固定空格 | 接受历史英文的 `|`／`｜` 及可选空格，中文仍按原标记 | 兼容既有双语排版，不把格式差异误判为缺失引理 |
| DM87 来源复核函数遗漏 `root` 参数 | 在函数签名和调用处显式传入同一 B3 根目录 | 运行时接口错误；来源判据与冻结文件不变 |
| Q06 汇总表与机器卡回指不同 | 追加 `B3-CAL-05` 和四方一致性检查 | 正文阅读接口错误；公式与机器卡无需改写 |
| C119 不能由常识或 P＝O 解决 | 重放冻结 PDF 并保留来源缺口 | 按原指令拒绝限定 L1，而非缩窄论域绕开 |
| 探索性导入曾产生缓存 | 删除缓存，所有最终运行使用 `-B` 并排除 `.pyc` | 缓存不属于正典；不改变数学结论 |

### 6. 最终程序输出摘要

以下保留关键最终标记。二十五行习题重放、八十五项历史证书和四十个 R8 单元均由程序实际产生；完整机器矩阵保存在既有台账中，本记录不把摘要文本当作执行本身。

```text
B3-DM-86 PASS | 25/25 independent exact exercise replays; expected rejections included
C119 SOURCE REPLAY PASS | same SHA256, 160 pages, 187927 characters, four zero counts and pedal=60
B3-DM-87 PASS | 13 documents, 110 cards, 411 dependencies and all source/correction/rating gates
FRESH PASS B3-DM-01—13 | R1 coordinate and degeneracy certificates
FRESH PASS B3-DM-14—28 | R2 symbolic and construction certificates
FRESH PASS B3-DM-29—36 | R3 theorem and special-case certificates
FRESH PASS B3-DM-37—44 | R4 center and tangency certificates
FRESH PASS B3-DM-45—52 | R5 derived conjugacy and parameter certificates
FRESH PASS B3-DM-53—60 | R6 method and failure certificates
FRESH PASS B3-DM-61—74 | R7 genealogy and degeneracy certificates
FRESH PASS B3-DM-75 | R7 card-by-card certificates
FRESH PASS B3-DM-76—84 | R8 problem and boundary certificates
FRESH PASS B3-DM-85 | R8 card-by-card problem certificates
FRESH PASS B3-DM-86 | R9 independent exercise replay
FRESH PASS B3-DM-87 | R9 whole-book review certificates
PROGRAM PASS | AST parsing of 21 files is separate from fresh DM01--87 execution
MANIFEST PASS | 55 listed entries plus the manifest complete the 56-file, three-layer delivery
SCOPE PASS | exactly 56 canonical payloads; no cache or undeclared material
ALL B3-R9 DELIVERY ACCEPTANCE CHECKS PASSED
RATING: original scoped-L1 request REFUSED; designated R2--R8 tutorial chain scoped L2 ACTIVE; L3/L4 not adjudicated
```

### 7. 三层实际还原与停止线

[《R9 文件清单》](B3-R9文件清单.json)列出除自身外的 55 份负载，清单自身补足 56 份完整范围。三层包使用不同的短根目录，包内路径与正典路径一一对应。

| 分层 | 包内数量 | 实际还原与复验 |
|---|---:|---|
| 正文层 `B3-R9-T/` | 13 | 十三份正文写入还原本体根目录，SHA256 与源树一致 |
| 验证层 `B3-R9-V/` | 42 | 非总账验证负载写入 `验证·Verification/`，SHA256 与源树一致 |
| 总账层 `B3-R9-L/` | 1 | R9 清单写入 `验证·Verification/`，三层合并恰为 56 份 |

三个 ZIP 均通过完整读取与 CRC 检查；所有成员使用 UTF-8 标志、相对短路径且无父目录逃逸。实际解压后，56／56 文件与源树逐字节一致，没有缓存或额外正典文件；随后在同一还原树再次通过本记录所列全部验收。本地生成与验收不等于 GitHub 已同步。

R9 到此停止，不自动进入 B6、其他分支或新增研究。持续安全约束为：“没有新增凭据、秘密文件、敏感数据操作或其他安全授权。”

## English Version

### 0. Objects Verified and Final Conclusion

This record accompanies the [*Whole-Book Review and Boundary Consolidation*](../全书复核与边界固化·Whole-Book%20Review%20and%20Boundary%20Consolidation.md), the [machine ledger](B3-R9全书复核台账.json) and the [*R9 Delivery Acceptance*](B3-R9交付验收·Delivery%20Acceptance.py). Verification has five layers: actual mathematical certificates, independent exercise replay, whole-book structure/source/rating review, historical and manifest protection, and actual ZIP restoration. Success in one layer cannot cancel failure in another.

| Object | Independent recomputation and actual result | Boundary of conclusion |
|---|---|---|
| Treatises | 13; the twelve R1—R8 documents have 1662 formula nodes and 44 tables per language | Formula multisets, table shapes, code blocks and identifiers agree bilingually |
| Formal cards | 110: OBJECT 77, THEOREM 17, METHOD 8, PROBLEM 8 | 110 unique `dedup_key` values; no duplicate object-card titles |
| Dependencies | 411 records, 217 formal-card edges and 103 object edges | No cycle or self-loop; local lemmas resolve by document |
| Exercises | 25 Chinese statements, English statements, Chinese solutions and English solutions | `B3-DM-86`: 25/25 independent exact replays |
| Programs | Contiguous `B3-DM-01—87` coverage; AST parsing of 21 Python files | Parsing and execution are separate; old delivery acceptance does not overrun its historical scope |
| History | 48 R1—R8 canonical payloads and 96 historical manifest entries | Every hash and byte count passes; both `path` and `canonical_path` are supported |
| Complete delivery | 13 + 42 + 1 = 56 files in three short-path ZIPs | CRC, UTF-8 paths, byte-for-byte comparison and restored-tree acceptance pass |

Scoped L2 covers only the designated tutorial chain. `B3-R7-C119` continues to block scoped L1; the two RCF entries remain future specifications; neither dynamic databases nor unfrozen literature is declared closed.

### 1. Whole-book Structure, Links and Historical Manifests

Chinese and English Pandoc ASTs are parsed separately for all thirteen treatises. The R9 treatise itself has eight numbered sections and eight tables per language, with no formulas or code blocks; its machine ledger stores independent statistics and a SHA256 for every treatise. Every local Markdown link is decoded and resolved to an actual file inside the canonical tree, without using files outside that tree.

| Review item | Actual criterion | Result |
|---|---|---|
| Formulas | Compare bilingual normalized Math-node multisets rather than searching for `$$` | The twelve historical treatises total 1662 per language, mirrored exactly |
| Tables | Compare column counts and row-by-row cell shapes | The twelve historical treatises total 44 per language, mirrored exactly |
| Cards | Compare bilingual YAML in six card documents with R7/R8 JSON | 110 cards and their common fields agree |
| Dependencies | Resolve the global formal-card graph, object subgraph, ten axiom interfaces and document-local lemmas separately | All 411 records resolve; neither the 217-edge nor the 103-edge graph has a cycle |
| Historical manifests | Recompute every path, SHA256 and byte count in the eight R1—R8 manifests | 96/96; R1 `canonical_path` entries are no longer omitted |
| Historical bytes | R9 acceptance embeds expected SHA256 values for 48 R1—R8 files | 48/48 unchanged; the old Q06 table was not silently rewritten |

The cross-kind title `Euler line` was checked manually and mechanically: it belongs to `B3-THM-05` and `T02-O27`, not to two principal object cards. The whole-book unique `dedup_key` count remains 110.

### 2. Fresh Historical Regression of `B3-DM-01—85`

Every program below was executed from scratch in an independent `python3 -B` process with the tested B3 root as working directory. Old delivery-acceptance scripts contain their own historical file-count stop lines, so R9 audits their AST and bytes without forcing them to run on the new 56-file scope; every mathematical certificate itself is actually rerun.

| Round | Program scope | Final output gate |
|---|---|---|
| R1 | `B3-DM-01—13` | `ALL B3-R1 COORDINATE CHECKS PASSED (13/13)` |
| R2 | `B3-DM-14—28` | `ALL B3-R2 SYMBOLIC AND CONSTRUCTION CHECKS PASSED (15/15)` |
| R3 | `B3-DM-29—36` | `ALL B3-R3 THEOREM AND SPECIAL-CASE CHECKS PASSED (8/8)` |
| R4 | `B3-DM-37—44` | `ALL B3-R4 CENTER AND TANGENCY CHECKS PASSED (8/8)` |
| R5 | `B3-DM-45—52` | `ALL B3-R5 DERIVED CONJUGACY AND PARAMETER CHECKS PASSED (8/8)` |
| R6 | `B3-DM-53—60` | `ALL B3-R6 METHOD AND FAILURE CHECKS PASSED (8/8)` |
| R7 | `B3-DM-61—75` | Fourteen family certificates and `EXECUTED 382／NOT_APPLICABLE 157／TOTAL 539` |
| R8 | `B3-DM-76—85` | Nine core certificates and `EXECUTED 40／PLANNED 0／TOTAL 40` |

Output parsing accepts both existing forms, `PASS B3-DM-nn` and `B3-DM-nn PASS`. The final set covers exactly 01—87; a zero process return code is not accepted as a substitute for identifier-by-identifier output checks.

### 3. `B3-DM-86`: Twenty-five Independent Exercise Replays

The [*R9 Independent Exercise Replay*](B3-R9习题独立重放·Independent%20Exercise%20Replay.py) first checks bilingual statement and solution presence in four chapters, then recomputes with rational numbers, exact radicals and symbolic identities. Expected values come from independent computation rather than extraction from solution text.

| Exercise | Independent exact witness or protocol |
|---|---|
| B3-EX-01 | `G=1:1:1`, coordinate sum 3, affine point equal to the vertex average |
| B3-EX-02 | `X=0:1:1`, `Y=2:0:1`, `Z=2:-1:0`, `1+rst=0` |
| B3-EX-03 | Power 12; signed distances -6 and -2; tangent length `2*sqrt(3)` |
| B3-EX-04 | Equal-power difference `8*x-19`; radical axis `x=19/8` |
| B3-EX-05 | `O=(2,3/2)`, `G=(4/3,1)`, `H=(0,0)`, `OH=3OG` |
| B3-EX-06 | `N=(1,3/4)`; all three squared midpoint distances are `25/16` |
| B3-EX-07 | `D=(64/25,27/25)`; the three feet are collinear on BC |
| B3-EX-08 | `Ge=6:2:3`; Cartesian `(8/11,9/11)` |
| B3-EX-09 | `Na=1:3:2`; Cartesian `(2,1)` |
| B3-EX-10 | `G=K` iff the three squared sides agree; an independent exact equilateral pedal witness |
| B3-EX-11 | `IN=1/4`, `F=1:3:8=(1,2)`, `IF=1`, `NF=5/4` |
| B3-EX-12 | Only `A'=-25:9:16` has zero coordinate sum; determinant nonzero |
| B3-EX-13 | `P*=150:27:32`, sum 209; vertex reinsertion produces and rejects a zero triple |
| B3-EX-14 | Isotomic product `6:18:12=Na`; sums 11 and 6; output-sum criterion 36 |
| B3-EX-15 | Both Brocard representatives agree under isogonal conjugacy; `cot(omega)=25/12` |
| B3-EX-16 | `-(7/25)x-y+z=0`; O and K satisfy it and are distinct |
| B3-EX-17 | Legal representatives are G; the zero parameter and two construction-degeneracy parameters are computed separately |
| B3-EX-18 | Equal-power difference `8*x-21`; radical axis `x=21/8` |
| B3-EX-19 | `P=6:4:3`; the altered Z is incompatible with the established ratios |
| B3-EX-20 | Both the identity and coordinates give `OH^2=25/4` |
| B3-EX-21 | Fixed points are exactly `OX=k`; the center is expressly rejected |
| B3-EX-22 | `N=(1,3/4)`, `D=O`; exact substitution into the nine-point circle passes |
| B3-EX-23 | The zero set splits into `x=0` and `y=z`; the parameter image has equal second and third coordinates |
| B3-EX-24 | Floats, zero triples, zero coordinate sums and zero denominators are rejected before normalization |
| B3-EX-25 | Exact nonzero residual `1e-16` is also below `1e-9`; numerical near-zero is not promoted to exact zero |

These replays independently witness the solutions but do not promote finite examples into general proofs. EX10 also refers to the existing Lemoine-theorem chain for its equivalence; EX17 and EX23 continue to distinguish parameter images from algebraic zero sets.

### 4. `B3-DM-87`: Source, Correction and Rating Review

The [*R9 Whole-Book Review Certificates*](B3-R9全书复核证书·Whole-Book%20Review%20Certificates.py) recompute chapter statistics, cards, dependencies, source locators, historical manifests and effective reading interfaces. The [*C119 Source Audit*](B3-R9-C119来源审计.json) is executed again on the same frozen PDF rather than searching online for a new source.

| Item | Actual execution result | Forbidden upgrade |
|---|---|---|
| C119 frozen file | SHA256 agrees exactly; 160 pages; 187927 characters from default `pdftotext` | Four antipedal spellings occur zero times and pedal 60 times; only the frozen-source gap follows |
| T04-O03 | Provisional project name, domain, degeneracy condition and `PENDING_EQUIVALENCE` remain on the card | The `P=O` special case does not settle external naming equivalence for arbitrary P |
| Q06 four-way comparison | Both summary languages retain old `T03-O03`; both YAML and JSON use `T03-O01` | Only `B3-CAL-05` supplies the effective override; old bytes are unchanged |
| Other problem cards | Chinese and English summary dependencies of seven cards agree item by item with machine cards | One correction is not generalized into a claim of ubiquitous error |
| Source boundary | Six frozen sources; S02 dated 2026-12-07; old `PENDING` retained | No seventh source, X(19)-onward coverage or new `PASSAGES` |
| Rating | L1 refused; scoped L2 limited to the designated tutorial chain; L3/L4 not adjudicated | No classical naming equivalence, general RCF algorithm or field-wide closure follows |

If another environment does not supply the same frozen PDF, the certificate can report only that the embedded audit record passes and expressly makes no fresh-extraction claim. Both the source tree and final restored tree in this delivery use `--require-frozen-pdf` for actual replay; record checking is not substituted for file review.

### 5. Review Corrections and Treatment of Failed Runs

Intermediate failed runs are not presented as final passes. The table distinguishes harness defects, ledger-generation defects and treatise issues. Relevant certificates were rerun from scratch after every correction, followed by the complete acceptance.

| Intermediate issue | Correction | Nature and mathematical effect |
|---|---|---|
| Preflight output parsing omitted DM01—60 | Recognize both `PASS B3-DM-nn` and `B3-DM-nn PASS` | Every old program had actually succeeded; the coverage counter made a false format assumption |
| EX10 compared a matrix with a list and reversed the cross-product sign | Convert to a list and use the actual cross-product direction | Harness error; the side-length condition for G=K is unchanged |
| EX14 treated a two-point dot product as the output-sum criterion | Use the sum of pairwise products of the first point's coordinates, equal to 36 | Harness formula error; the printed solution's criterion was correct |
| EX17 used structural polynomial equality and wrongly assumed t nonzero | Compare expanded differences and allow t=0 before deduplicating roots | Restores construction-degeneracy parameter 0; not a mathematical counterexample |
| EX23 used structural equality for factorization | Compare the expanded difference with zero | Representation issue in the harness; both algebraic branches are unchanged |
| Ledger generation counted 154 object edges | Restrict targets to object-card IDs and recompute 103 | Object-to-theorem and other formal edges had been included; the 217 total formal-card edges are unchanged |
| DM87 theorem/method registries treated a `(path, card)` tuple as a dictionary | Unpack uniformly with `for _, c in cards` before reading each card | Harness type error; all 110 cards and their fields are unchanged |
| DM87 local-lemma review accepted only one English separator and fixed spacing | Accept the historical English `|`／`｜` with optional whitespace; retain the original Chinese marker | Accommodates existing bilingual typography instead of misreporting a missing lemma |
| DM87 source review omitted the `root` argument | Pass the same B3 root explicitly in both the signature and call | Runtime interface error; source criteria and frozen files are unchanged |
| Q06 summary and machine card referenced different coordinates | Append `B3-CAL-05` and a four-way consistency check | Human reading-interface error; formulas and machine card need no rewrite |
| C119 could not be settled by common knowledge or P=O | Replay the frozen PDF and retain the source gap | Refuse scoped L1 under the original instruction rather than narrowing the universe to evade it |
| Exploratory imports once produced caches | Remove caches, use `-B` for every final run and reject `.pyc` | Caches are not canonical; no mathematical conclusion changes |

### 6. Final Program-output Summary

Key final markers are preserved below. The twenty-five exercise lines, eighty-five historical certificates and forty R8 cells were actually produced by the programs; complete machine matrices remain in the existing ledgers. This summary text is not treated as execution itself.

```text
B3-DM-86 PASS | 25/25 independent exact exercise replays; expected rejections included
C119 SOURCE REPLAY PASS | same SHA256, 160 pages, 187927 characters, four zero counts and pedal=60
B3-DM-87 PASS | 13 documents, 110 cards, 411 dependencies and all source/correction/rating gates
FRESH PASS B3-DM-01—13 | R1 coordinate and degeneracy certificates
FRESH PASS B3-DM-14—28 | R2 symbolic and construction certificates
FRESH PASS B3-DM-29—36 | R3 theorem and special-case certificates
FRESH PASS B3-DM-37—44 | R4 center and tangency certificates
FRESH PASS B3-DM-45—52 | R5 derived conjugacy and parameter certificates
FRESH PASS B3-DM-53—60 | R6 method and failure certificates
FRESH PASS B3-DM-61—74 | R7 genealogy and degeneracy certificates
FRESH PASS B3-DM-75 | R7 card-by-card certificates
FRESH PASS B3-DM-76—84 | R8 problem and boundary certificates
FRESH PASS B3-DM-85 | R8 card-by-card problem certificates
FRESH PASS B3-DM-86 | R9 independent exercise replay
FRESH PASS B3-DM-87 | R9 whole-book review certificates
PROGRAM PASS | AST parsing of 21 files is separate from fresh DM01--87 execution
MANIFEST PASS | 55 listed entries plus the manifest complete the 56-file, three-layer delivery
SCOPE PASS | exactly 56 canonical payloads; no cache or undeclared material
ALL B3-R9 DELIVERY ACCEPTANCE CHECKS PASSED
RATING: original scoped-L1 request REFUSED; designated R2--R8 tutorial chain scoped L2 ACTIVE; L3/L4 not adjudicated
```

### 7. Actual Three-layer Restoration and Stop Line

The [*R9 File Manifest*](B3-R9文件清单.json) lists the 55 payloads other than itself; the manifest completes the 56-file scope. The three packages use distinct short roots, and archive paths biject to canonical paths.

| Layer | Files in package | Actual restoration and reverification |
|---|---:|---|
| Text `B3-R9-T/` | 13 | Thirteen treatises are restored to the root; every SHA256 agrees with the source tree |
| Verification `B3-R9-V/` | 42 | Non-ledger verification payloads are restored to `验证·Verification/`; every SHA256 agrees |
| Ledger `B3-R9-L/` | 1 | The R9 manifest is restored to `验证·Verification/`; the merged layers contain exactly 56 files |

All three ZIPs pass complete reading and CRC checks; every member has a UTF-8 flag, a relative short path and no parent-directory escape. After actual extraction, 56/56 files are byte-for-byte identical to the source tree, with no cache or extra canonical file. The complete acceptance above then passes again on that same restored tree. Local generation and acceptance do not mean GitHub synchronization.

R9 stops here and does not automatically enter B6, another branch or new research. The continuing security constraint is: “没有新增凭据、秘密文件、敏感数据操作或其他安全授权。”
