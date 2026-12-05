# 全书复核与边界固化·Whole-Book Review and Boundary Freeze

## 中文版

### 0. 复核授权与最终裁决

本文件对应 B2《迭代与递推·Iteration and Recurrence》第 9 轮，复核与开放状态核查日期均为 2026-12-05。工作顺序为“全书复核→必要修复→边界固化→完整包验收”。施工前基线含 16 份 Markdown 与 7 个独立验算程序，共 23 份文件；本轮实质修复《迭代谱系与分类》的 I12 参数接口，另对两份旧验证日志作不改变数学含义的公式镜像同步，并新增本复核记录。

**最终裁决：在章程与本分支明示冻结的范围内，B2 的指定谱系与问题登记达到 L1，公理—定理—方法—习题教程链达到 L2，九轮施工闭合。** L1 的对象是 I01—I26 的八坐标、A—E 区属、理论路由、既有结果回指、证据状态与失效路径，连同第 8 轮 P01—P12 的七字段问题登记；I24、I25 的历史待核行分别由 P04—P05、P11—P12 承接。L2 的对象是第 1 轮校准、D2—D8 正文、83 道双语习题及同步解答、共享文献和七套独立验算共同组成的教程闭环。

这项裁决不表示整个迭代与递推学科已经封闭，不表示所有映射、递推或函数方程均已分类或求解，也不表示开放问题被消除。第 7、8 轮不授予级别的文字仍是各轮当时的历史事实；本轮评级来自模型、证明、习题、来源、程序和交付链的完整复核，而不是由文件数量或轮次自动推出。L3、L4 均未授予。

### 1. 全章实质复核

| 对象 | 依赖、模型与证明检查 | 第 9 轮结论 |
|---|---|---|
| 第 1 轮 C1—C3 与 B2-E01—B2-E17 | 区分定义校准、较弱误差命题和后续章节接口 | 通过；C2 允许 \(0\le q<1\)，但只证明给定不动点时的单侧有限误差界，不含 D6-P6 的停止指标，故不随 I12 改动 |
| D2 公理与定义 | 总体／部分轨道、高阶状态化、重复与共轭、相异有理根、形式生成函数、Newton 前向公式和 Josephus 闭式分别核读 | 通过；形式系数不与解析收敛混同，固定步长 2 不推广为任意 Josephus 步长 |
| D3 有限状态与函数图 | 首次重复正典参数、弱分量唯一环、Floyd 三阶段、Brent 倍增块和求值计数逐项核对 | 通过；统一例题的 Floyd 18 次、Brent 15 次求值与证明公式一致 |
| D4 整数、模与精确递推 | 模投影中 \(\bar\mu\le\mu\)、\(\bar\lambda\mid\lambda\) 的方向，仿射纯周期判据、伴随矩阵方向、Fibonacci 倍增及模 6 最小周期分别复核 | 通过；模周期不推出未约化整数递推的周期性、有界性或终止性 |
| D5 方法目录 | 不变量与可达性、有限整数单调稳定、自然数与字典序下降、Euclid 双轨证明、加权伸缩、仿射归一化和非双射半共轭分别复核 | 通过；保持谓词、可达不变量、弱下降和严格下降没有互换 |
| D6 接轨边界与精确区间迭代 | 有理旋转、条件压缩误差与残差、有理压缩无不动点反例、充分停止界、Banach 完备性接口、Sharkovskii 定理和 Cauchy／Hamel 分层分别复核 | D6-P4、D6-P6 本身通过；其假设均为 \(0<q<1\)，D7 的 I12 回指按第 2 节限缩后通过 |
| D7 迭代谱系与分类 | 26 个登记单元、八坐标、A—E 区属、路由、回指、证据状态和 13 条失效路径三向对账 | I12 修复后通过；I24、I25 不被默认填充，而由第 8 轮明示承接，旧行保持历史冻结 |
| D8 问题图谱与研究边界 | P01—P12 七字段、D8-P1—D8-P9、M8-1—M8-4、失效矩阵和解答逐项核读 | 通过；复杂度成员资格、不可判定性、PA 不可证性、开放状态、预印本与有限计算没有互相升级 |
| 共享文献 v0.8 | 书目版本、核读级别、原页／重印页、外部定理输入和带日期状态分别对账 | 通过；本轮只新增带日期的复核记录，不改写第 8 轮历史检索文字 |

固定有限实例没有由该实例自身产生的渐近复杂度；D8 的复杂度陈述均绑定参数族、输出谓词、输入编码和成本模型。紧凑函数图可达性只证明 PSPACE 成员资格，没有困难性归约，因此不写成 PSPACE 困难或完备。精确递推的环运算次数也不等于多项式比特总时间：\(F_n\) 有 \(\Theta(n)\) 个二进制位，而二进制输入 \(n\) 只有 \(\Theta(\log n)\) 位。

一般证明与计算证书的分工保持不变。显式有限函数图的首次重复可以封闭无限后缀；截断轨道、浮点轨迹、图示和局部程序输出则不能单独封闭任意无限轨道。对原始 Collatz 到 1 集，逐项模拟提供半判定和有限到 1 证书，却不提供含非成员时保证停机的通用否定算法。

### 2. 第 9 轮修订与勘误

#### 2.1 B2-R9-C01：I12 的参数端点与定理回指不一致

[《迭代谱系与分类》](专著·Treatise/迭代谱系与分类·Iteration%20Taxonomy%20and%20Classification.md)原先把 I12 写成 \(0\le q<1\)，同时直接回指 D6-P4、D6-P6；后两者实际要求 \(0<q<1\)。这不是排版差异，而是把含端点 \(q=0\) 的模型接到了不包含该端点的定理接口上。

D6-P6 的充分停止指标为

\[
N=\max\left\{0,\left\lceil\frac{q}{1-q}\left(\frac{E_0}{\varepsilon}-1\right)\right\rceil\right\}.
\]

若把原回指形式代入 \(q=0\)，并取 \(E_0>\varepsilon\)，该公式给出 \(N=0\)；但按 \(0^0=1\)，在 \(n=0\) 仍有

\[
q^nE_0=E_0>\varepsilon,
\]

与所回指的停止结论冲突。因此中英文 I12 均已最小限缩为 \(0<q<1\)，保留 D6-P4、D6-P6 回指。D6 的定理假设没有扩大，第 1 轮 C2 的较弱命题也不需要修改。既有第 7 轮程序的 66 条精确轨道只复核闭式、误差和残差实例，并未机器判定这次跨章端点修复；修复依据是上述一般证明与反例。

#### 2.2 B2-R9-C02／C03：旧验证日志的公式镜像同步

- **B2-R9-C02**：第 5 轮验证记录英文表格把中文的 \(100\) 写成普通文本 `100`；现只补为 \(100\)。数值、范围和结论均未改变。
- **B2-R9-C03**：第 3 轮验证记录英文范围句省略了中文已有的 \(m^m\)；现补为“all \(m^m\) self-maps”。映射总数和结论均未改变。

这两项只消除全部 Markdown 严格公式对账中的语言侧差异，不冒充新的数学勘误，也不改写相应历史程序输出。

#### 2.3 修订轨迹与保护基线

| 编号 | 文件 | 修订前 SHA256 | 修订后 SHA256 |
|---|---|---|---|
| B2-R9-C01 | 《迭代谱系与分类》 | `224571133a44b32eae132194ac66d0fd455635cffd100224fce6364d580cd4e7` | `344b220e79bfaee5df2a6a7ca0056c9476c09b93f0479d3d8ff733fe6e37f3c2` |
| B2-R9-C02 | 《方法目录验证记录》 | `d6054692b6b9e1b0ca7561f49049be169b42c9d8de6b469422cedb5685142ee2` | `872369b93e0d08c0aefe3e058e20f8853161c6c7161f85f684d160497d4cb07c` |
| B2-R9-C03 | 《有限状态与函数图验证记录》 | `c9987bcf728d7bcce1bee734901b632d2cd87f473dac979527f28373238e66d5` | `98dc58ec11d7d777eec2024b9227e4b68f2c3aeaca047dfe34ee26ed314c145c` |

施工前 23 份文件清单的 SHA256 为 `50e009ce45fc15080a964833831b835d405175213a924c0e84b2294ff984810d`；B2 外部 72 个保护路径清单的 SHA256 为 `2bf62a8c47248354db06307c66c7a1a1dee9e2d31c4fc0eb9f969fc0f35fd6ed`。最终对照中，三份文件为上述有意修订，其余 20 份基线文件逐字节不变，新增文件只有本复核记录；72 个外部保护路径均无哈希变化或缺失。

### 3. 习题、程序与有限证据复核

| 单元 | 习题数 | 双语解答与独立验算复核结果 |
|---|---:|---|
| D2 | 11 | R2-1—R2-11 逐号同步；1,114 个有限映射—起点实例、Josephus 递推与闭式、独立逐步模拟和截断形式系数均通过 |
| D3 | 12 | R3-1—R3-12 逐号同步；3,413 个映射、16,739 个映射—起点实例及 5,483 个弱分量／唯一环通过 |
| D4 | 12 | D4-E1—D4-E12 逐号同步；336,350 个同余实例、模投影、矩阵幂、Fibonacci 倍增和模 6 最小周期检查通过 |
| D5 | 12 | R5-1—R5-12 逐号同步；水壶图、整数稳定、字典序、5,050 组 Euclid 输入、有限伸缩和半共轭实例通过 |
| D6 | 12 | R6-1—R6-12 逐号同步；256 个有限映射、1,024 个起点、精确有理网格、压缩界及停止证书通过；外部分析定理不由程序代证 |
| D7 | 12 | R7-1—R7-12 逐号同步；26 个登记单元及 A2／B13／C6／D1／E4 区属计数、路由反探针和明示有限实例通过；I12 程序不覆盖本次端点语义裁决 |
| D8 | 12 | R8-1—R8-12 逐号同步；显式／紧凑图、精确递推、FRACTRAN、Goodstein 前缀和本地 Collatz 双实现均通过 |

合计 83 道习题，每种语言均有 83 份对应解答，没有留待后续轮次的空解答。七个程序均先通过 AST 语法解析，再从当前源目录从头实际运行；末行依次实际出现 `ALL ROUND-2 CHECKS PASSED` 至 `ALL ROUND-8 CHECKS PASSED`。第 8 轮程序另保留 `NO L1/L2/L3/L4 RATING AWARDED`，这是第 8 轮程序自身的历史边界，不覆盖本文件的第 9 轮裁决。

第 8 轮本地 Collatz 复跑仍覆盖所有 \(1\le n<100000\) 的 99,999 个起点；原始转移总计 10,753,712，合并转移总计 7,188,863，最大步数记录为 \((350,77031)\)，全局峰值记录为 \((1570824736,77671)\)。这些数值只对应本地明确范围。Goodstein 前缀仍只是有限数值与序数下降演示；FRACTRAN 七步同步模拟只验证所构造实例，均不替代外部一般定理。

历史日志的详略也被保留：第 2 轮日志用实例表和末两条通过标记登记，第 3—8 轮日志保存完整程序输出。本轮核对其实际记录与 fresh run 的数值和通过标记，不把第 2 轮旧格式伪称为完整逐字输出，也不因此回写历史日志。所有有限枚举继续登记为 `FINITE_COMPUTED local`；浮点结果、外部计算机辅助证明和预印本主张均不由此升级。

### 4. 文献与研究状态边界

[《专著与原始文献》](专著与原始文献·Monographs%20and%20Primary%20Sources.md)保持 v0.8，SHA256 为 `c04838e425a246dcf048614f7d20605bd84d50c42bcaf75d8e1197d326d7703f`。Conway 的 `PASSAGES` 只属于实际核读的 2010 完整重印页 219—222；FRACTRAN 1987 原章页码保持 4—26，且不声称核读其完整通用性证明。二计数器通用性和无界停机不可判定性仍是明示的外部标准定理输入，本章自行承担的是逐步模拟构造。

Goodstein 终止的序数下降与 Kirby–Paris 1982 的 PA 不可证性分账；P08 先固定初始底数 2，从任意 \(n>1\) 开始的推广另列。Gödel 1931 的历史假设、Rosser 的一致性版本和 Paris–Harrington 1977 的独立账户没有合并。不可判定、不可证与带日期开放状态仍是三类不同否定。

按共享文献 v0.8 的第 9 轮规则，本轮重新核查了带日期的原始 Collatz 状态，但不回改[《问题图谱与研究边界》](专著·Treatise/问题图谱与研究边界·Problem%20Map%20and%20Research%20Boundaries.md)的第 8 轮历史措辞：

| 对象 | 2026-12-05 复核记录 | 证据边界 |
|---|---|---|
| 原始 Collatz 全称命题 | [Erdős Problems #1135](https://www.erdosproblems.com/1135) 仍提供开放问题条目；本轮未找到经可靠渠道确认的完整证明或反例，故继续登记 `OPEN_AS_OF 2026-12-05` | 这不等于不可判定、永不可解或 PA 不可证 |
| Bařina 2025 | [正式出版页](https://doi.org/10.1007/s11227-025-07337-0)报告所有 \(n<2^{71}\) 的收敛验证，端点不含在内 | 属 `FINITE_COMPUTED external`；本项目没有重现其超级计算，也不是全称证明 |
| Angeltveit 2026 | [arXiv:2602.10466](https://arxiv.org/html/2602.10466)把 \(2^{77}\) 写为相近资源下应当可能，把 \(2^{75}\) 写为较稳妥目标，并希望将来报告某个 \(N\ge72\)；文中实际报告的自身运行只到 \(2^{60}\) | 保留 `PREPRINT_CLAIM` 和未来计划；不得登记为已经完成的 \(2^{75}\)、\(2^{77}\) 或新世界纪录 |
| 2026 年 Lean“反驳”声称 | Leonardo de Moura 的[内核事后分析](https://leodemoura.github.io/blog/2026-8-1-postmortem-for-kernel-soundness-bug-14576/)明确说明该证明利用嵌套归纳类型处理中的内核可靠性漏洞，因而不是有效证明 | 不构成 Collatz 反例；证明检查器接受也不自动等于数学证明有效 |
| Tao 的部分结果 | 继续使用 \(\operatorname{Col}_{\min}(N)\le f(N)\) 和对数密度的精确口径 | “几乎所有”不推出“所有”，轨道最小值的部分下降不推出最终到 1 |

本轮检索片段本身不作为数学证据；上表结论落到正式出版页、预印本原文、开放问题条目或内核作者事后分析。后续维护若更新状态，必须同时更新来源、精确范围和核查日期。

### 5. 全树技术验收与完整性

加入本记录后，完整 B2 树实测含 17 份 Markdown 与 7 个 Python 程序，共 24 份文件。源树最终验收覆盖：七个程序的 AST 解析和实际运行、第 2—8 轮通过标记、全部 Markdown 的 Pandoc `markdown+tex_math_single_backslash → json` 解析、中英文编号标题的相对层级、显示与行内公式多重集合、表格形状、习题与解答编号序列、实际本地文件链接、NUL／替换字符和缓存产物。

公式比较只规范化空白、`\text{...}` 内的语言说明、显示公式行末标点和布尔值译名；变量、指标、运算、常数和端点不作豁免。旧正文两处 `[z^n](A+B)` 是生成函数系数记法，不是文件链接；采用数学感知解析后，实际本地文件链接单独提取并逐一按百分号解码解析。全部 17 份 Markdown 和全部实际本地文件链接均须通过，且树内不得出现 `__pycache__` 或 `.pyc`。

完整性对照以开工时 23 份文件为准：20 份逐字节不变，三份为第 2 节所列有意修订，新增只有本记录；B2 外部 72 个保护路径保持不变。旧日志中的文件总数和“旧文件不变”只描述各自历史轮次，不作为第 9 轮最新清单。README、章程、封闭分支登记册和其他分支不在本轮授权写入范围内。

完整交付包必须保留从 B2 根目录开始的相对路径、中文文件名和全部 24 份文件。实际封装后另验 ZIP 成员集合、UTF-8 路径、CRC、逐字节一致性、从空目录解压、17 份 Markdown 再解析和七个程序再运行；源树通过不能替代正式 ZIP 验收。本地交付也不等于 GitHub 已同步。

### 6. L1／L2 裁决与不可闭合项

| 裁决对象 | 状态 | 依据 | 明确不代表 |
|---|---|---|---|
| B2 冻结谱系与指定问题登记 | **L1 通过** | I01—I26 的八坐标、A—E 区属、路由、回指、证据状态、失效路径，与 P01—P12 七字段及 I24／I25 的跨章承接共同闭合 | 所有迭代与递推对象已穷尽，或所有参数族已解决 |
| B2 公理—定理—方法—习题教程链 | **L2 通过** | 定义、模型、定理证明、方法与失效、83 道双语习题解答、文献回指、研究边界和有限证书形成闭环 | 整个动力系统、差分方程、算法复杂性或逻辑分支已经完成 |
| 整个迭代与递推学科 | **不评级** | 超出本工程冻结对象与教程范围 | 不存在未知的未知 |
| L3 逻辑闭合 | **不授予** | 本书没有为一个明确界定的完整形式理论证明可判定性或完备公理化 | 局部有限可判定性可升级为整支逻辑闭合 |
| L4 问题闭合 | **不授予** | 原始 Collatz 等问题仍按带日期开放状态登记 | 教程成熟等于全部公开问题获解 |
| 各项证据状态 | **保持原层级** | 一般证明、有限计算、浮点实验、外部定理、外部有限计算、预印本与开放状态分别保存 | 评级替代数学研究、外部复现或同行评审 |

因此，B2 可以登记为“限定范围 L1／L2 通过，九轮施工闭合”。不可闭合项不是被隐藏的文档缺陷，而是已经显式登记的研究边界。实分析完备性、连续区间映射、选择工具、完整动力系统、Conway／FRACTRAN 的外部一般理论和原始 Collatz 全称命题均不得由本次评级吞并。真正禁止的是删去这些边界、把有限验证冒充全称证明，或把局部评级扩张为整个学科的完成宣言。

### 7. 第 9 轮修订记录

- 完成八轮正文、83 道习题及解答、七份程序、七份历史验证日志、共享文献和交付链的实质复核。
- 修复 I12 的 \(q=0\) 端点错接，中英文同步；另同步两份旧验证日志中的 \(100\)、\(m^m\) 公式镜像，并分别保留前后 SHA256。
- 重查原始 Collatz 的开放状态、Bařina 的正式有限纪录、Angeltveit 的预印本目标和 2026 年无效 Lean“反驳”声称；不改写第 8 轮历史记录。
- 建立本复核记录，授予明示对象的限定范围 L1／L2，不授予 L3／L4；完整 ZIP 只有在独立解压与复跑验收通过后方可交付。

## English Version

### 0. Review Mandate and Final Verdict

This document records Round 9 of B2, *Iteration and Recurrence*. Both the review and the open-status check are dated 2026-12-05. The order of work was “whole-book review, necessary repairs, boundary freeze, and complete-package acceptance.” The preconstruction baseline contained 16 Markdown documents and 7 independent-check programs, for 23 files in total. This round substantively repaired the I12 parameter interface in *Iteration Taxonomy and Classification*, synchronized formula mirrors in two old verification logs without changing their mathematical meaning, and added this review record.

**Final verdict: within the scope expressly frozen by the charter and this branch, B2's designated taxonomy and problem registrations achieve L1, its axiom–theorem–method–exercise treatise chain achieves L2, and the nine construction rounds are closed.** The objects of L1 are the eight coordinates, A–E zones, theoretical routes, back-references to existing results, evidence statuses, and failure paths of I01–I26, together with the seven-field problem registrations P01–P12 from Round 8. The historical pending rows I24 and I25 are continued respectively by P04–P05 and P11–P12. The object of L2 is the tutorial closed chain formed by the Round-1 calibration, treatises D2–D8, 83 bilingual exercises with synchronous solutions, the shared bibliography, and seven independent-check suites.

This verdict does not mean that iteration and recurrence as a whole are closed, that every map, recurrence, or functional equation has been classified or solved, or that open problems have disappeared. The refusal to award levels in Rounds 7 and 8 remains the historical fact for those stages. The present rating follows a complete review of models, proofs, exercises, sources, programs, and the delivery chain; it does not follow automatically from file counts or round numbers. Neither L3 nor L4 is awarded.

### 1. Substantive Chapter-by-Chapter Review

| Object | Dependency, model, and proof check | Round 9 verdict |
|---|---|---|
| Round-1 C1–C3 and B2-E01–B2-E17 | Distinguishes calibration definitions, the weaker error proposition, and later chapter interfaces | Pass; C2 allows \(0\le q<1\) but proves only a one-sided finite error bound with a fixed point already given, and contains no D6-P6 stopping index, so it does not change with I12 |
| D2 Axioms and Definitions | Separately rereads total/partial orbits, higher-order state conversion, repetition and conjugacy, distinct rational roots, formal generating functions, Newton's forward formula, and the Josephus closed form | Pass; formal coefficients are not conflated with analytic convergence, and fixed step 2 is not generalized to every Josephus step |
| D3 Finite States and Functional Graphs | Checks canonical first-repetition parameters, the unique cycle in each weak component, Floyd's three phases, Brent's doubling blocks, and evaluation counts item by item | Pass; the running example's 18 Floyd evaluations and 15 Brent evaluations agree with the proof formulas |
| D4 Integers, Residues, and Exact Recurrences | Separately reviews the directions \(\bar\mu\le\mu\) and \(\bar\lambda\mid\lambda\) in modular projection, the affine pure-periodicity criterion, companion-matrix orientation, Fibonacci doubling, and least period 24 modulo 6 | Pass; modular periodicity implies no periodicity, boundedness, or termination for the unreduced integer recurrence |
| D5 Method Catalog | Separately reviews invariants and reachability, monotone stabilization of finite integers, natural-number and lexicographic descent, the two-track Euclid proof, weighted telescoping, affine normalization, and nonbijective semiconjugacy | Pass; inductive predicates, reachable invariants, weak descent, and strict descent are not interchanged |
| D6 Junction Boundaries and Exact Interval Iteration | Separately reviews rational rotations, conditional contraction errors and residuals, the rational contraction without a rational fixed point, the sufficient stopping bound, Banach's completeness interface, Sharkovskii's theorem, and the Cauchy/Hamel stratification | D6-P4 and D6-P6 themselves pass; both assume \(0<q<1\), and D7's I12 back-reference passes after the narrowing in Section 2 |
| D7 Iteration Taxonomy and Classification | Reconciles 26 registry units, eight coordinates, A–E zones, routes, back-references, evidence statuses, and thirteen failure paths in three directions | Pass after the I12 repair; I24 and I25 are not filled by defaults but are expressly continued in Round 8, while their old rows remain historically frozen |
| D8 Problem Map and Research Boundaries | Rereads the seven fields of P01–P12, D8-P1–D8-P9, M8-1–M8-4, the failure matrix, and the solutions item by item | Pass; complexity membership, undecidability, PA-unprovability, open status, preprints, and finite computation are not promoted into one another |
| Shared bibliography v0.8 | Reconciles bibliographic versions, checking levels, original/reprint pages, external theorem inputs, and dated statuses separately | Pass; this round adds only a dated review record and does not rewrite Round 8's historical search wording |

A fixed finite instance has no asymptotic complexity generated by that instance itself. Every complexity statement in D8 is bound to a parameterized family, an output predicate, an input encoding, and a cost model. Reachability in succinct functional graphs receives only a PSPACE-membership proof; with no hardness reduction, it is not called PSPACE-hard or complete. Ring-operation counts for exact recurrences likewise do not equal polynomial total bit time: \(F_n\) has \(\Theta(n)\) binary digits, whereas the binary input \(n\) has only \(\Theta(\log n)\) digits.

The division of labor between general proofs and computational certificates remains intact. In an explicit finite functional graph, first repetition closes the infinite suffix. A truncated orbit, floating-point trajectory, picture, or local program output cannot by itself close an arbitrary infinite orbit. For the original Collatz arrival-at-1 set, termwise simulation supplies semidecision and finite arrival certificates, but no universal negative algorithm guaranteed to halt when nonmembers are present.

### 2. Round 9 Revisions and Corrections

#### 2.1 B2-R9-C01: I12's Parameter Endpoint Disagreed with Its Theorem Back-References

[*Iteration Taxonomy and Classification*](专著·Treatise/迭代谱系与分类·Iteration%20Taxonomy%20and%20Classification.md) formerly stated I12 with \(0\le q<1\) while directly citing D6-P4 and D6-P6, both of which actually require \(0<q<1\). This was not a typographical difference: it attached a model class containing the endpoint \(q=0\) to a theorem interface that excludes that endpoint.

D6-P6's sufficient stopping index is

\[
N=\max\left\{0,\left\lceil\frac{q}{1-q}\left(\frac{E_0}{\varepsilon}-1\right)\right\rceil\right\}.
\]

If the old back-reference is formally substituted with \(q=0\) and \(E_0>\varepsilon\), this formula gives \(N=0\). Yet at \(n=0\), using \(0^0=1\), one still has

\[
q^nE_0=E_0>\varepsilon,
\]

contrary to the stopping conclusion being cited. The Chinese and English I12 rows have therefore both been minimally narrowed to \(0<q<1\), retaining the D6-P4 and D6-P6 back-references. D6's theorem hypotheses have not been broadened, and Round 1's weaker proposition C2 needs no change. The existing Round-7 program's 66 exact orbits check only closed-form, error, and residual instances; they did not mechanically adjudicate this cross-chapter endpoint repair. The repair rests on the general proof and counterexample above.

#### 2.2 B2-R9-C02/C03: Formula-Mirror Synchronization in Old Verification Logs

- **B2-R9-C02**: The English table in the Round-5 verification log rendered the Chinese \(100\) as plain text `100`; it now reads \(100\). The value, range, and conclusion are unchanged.
- **B2-R9-C03**: The English range sentence in the Round-3 verification log omitted the Chinese \(m^m\); it now reads “all \(m^m\) self-maps.” The map total and conclusion are unchanged.

These two items only remove language-side discrepancies under strict formula reconciliation across all Markdown documents. They are not presented as new mathematical corrections and do not rewrite the corresponding historical program outputs.

#### 2.3 Revision Trail and Protected Baselines

| ID | File | Pre-revision SHA256 | Post-revision SHA256 |
|---|---|---|---|
| B2-R9-C01 | *Iteration Taxonomy and Classification* | `224571133a44b32eae132194ac66d0fd455635cffd100224fce6364d580cd4e7` | `344b220e79bfaee5df2a6a7ca0056c9476c09b93f0479d3d8ff733fe6e37f3c2` |
| B2-R9-C02 | *Method Catalog Verification Log* | `d6054692b6b9e1b0ca7561f49049be169b42c9d8de6b469422cedb5685142ee2` | `872369b93e0d08c0aefe3e058e20f8853161c6c7161f85f684d160497d4cb07c` |
| B2-R9-C03 | *Finite States and Functional Graphs Verification Log* | `c9987bcf728d7bcce1bee734901b632d2cd87f473dac979527f28373238e66d5` | `98dc58ec11d7d777eec2024b9227e4b68f2c3aeaca047dfe34ee26ed314c145c` |

The preconstruction 23-file manifest has SHA256 `50e009ce45fc15080a964833831b835d405175213a924c0e84b2294ff984810d`; the manifest of 72 protected paths outside B2 has SHA256 `2bf62a8c47248354db06307c66c7a1a1dee9e2d31c4fc0eb9f969fc0f35fd6ed`. In the final comparison, three files carry the intentional revisions above, the other 20 baseline files remain byte-for-byte unchanged, and this review record is the only added file. None of the 72 external protected paths has changed its hash or gone missing.

### 3. Review of Exercises, Programs, and Finite Evidence

| Unit | Exercises | Review of bilingual solutions and independent checks |
|---|---:|---|
| D2 | 11 | R2-1–R2-11 are synchronized number by number; 1,114 finite map–initial-state instances, the Josephus recurrence and closed form, independent stepwise simulation, and truncated formal coefficients all pass |
| D3 | 12 | R3-1–R3-12 are synchronized number by number; 3,413 maps, 16,739 map–initial-state instances, and 5,483 weak components/unique cycles pass |
| D4 | 12 | D4-E1–D4-E12 are synchronized number by number; 336,350 congruence instances, modular projection, matrix powers, Fibonacci doubling, and the least-period check modulo 6 pass |
| D5 | 12 | R5-1–R5-12 are synchronized number by number; the jug graph, integer stabilization, lexicographic order, 5,050 Euclid inputs, finite telescoping, and semiconjugacy instances pass |
| D6 | 12 | R6-1–R6-12 are synchronized number by number; 256 finite maps, 1,024 initial states, exact rational grids, contraction bounds, and stopping certificates pass; external analytic theorems are not proved by the program |
| D7 | 12 | R7-1–R7-12 are synchronized number by number; 26 registry units, zone counts A2/B13/C6/D1/E4, negative route probes, and expressly listed finite instances pass; the I12 program does not cover this round's endpoint-semantics verdict |
| D8 | 12 | R8-1–R8-12 are synchronized number by number; explicit/succinct graphs, exact recurrences, FRACTRAN, the Goodstein prefix, and both local Collatz implementations all pass |

There are 83 exercises in total, with 83 corresponding solutions in each language and no empty solution deferred to a later round. All seven programs first passed AST syntax parsing and then ran from scratch in the current source directory. Their final lines actually displayed `ALL ROUND-2 CHECKS PASSED` through `ALL ROUND-8 CHECKS PASSED` in sequence. The Round-8 program also retains `NO L1/L2/L3/L4 RATING AWARDED`; this is that program's own historical Round-8 boundary and does not override this document's Round-9 verdict.

The Round-8 local Collatz rerun still covers all 99,999 initial values with \(1\le n<100000\). Direct transitions total 10,753,712 and combined transitions total 7,188,863; the maximum-step record is \((350,77031)\), and the global-peak record is \((1570824736,77671)\). These numbers concern only the stated local range. The Goodstein prefix remains a finite numerical and ordinal-descent demonstration, and the seven-step synchronous FRACTRAN simulation verifies only the constructed instance; neither replaces an external general theorem.

Historical differences in log detail are preserved. The Round-2 log uses an instance table and the final two pass markers, whereas the Round-3–8 logs contain complete program outputs. This round reconciles their actual entries with the fresh run's values and pass markers; it neither misrepresents the old Round-2 format as a complete verbatim dump nor rewrites that historical log on this account. Every finite enumeration remains `FINITE_COMPUTED local`; no floating-point result, external computer-assisted proof, or preprint claim is promoted by these passes.

### 4. Bibliographic and Research-Status Boundaries

[*Monographs and Primary Sources*](专著与原始文献·Monographs%20and%20Primary%20Sources.md) remains v0.8, with SHA256 `c04838e425a246dcf048614f7d20605bd84d50c42bcaf75d8e1197d326d7703f`. Conway's `PASSAGES` label belongs only to the actually inspected complete 2010 reprint, pp. 219–222. The original 1987 FRACTRAN chapter remains at pp. 4–26, with no claim that its full universality proof was read. Two-counter universality and undecidability of unbounded halting remain expressly identified external standard theorem inputs; the chapter itself supplies the stepwise simulation construction.

Goodstein termination by ordinal descent and Kirby–Paris 1982's PA-unprovability result remain separate accounts. P08 first fixes initial base 2, and the generalization starting from arbitrary \(n>1\) is listed separately. Gödel 1931's historical hypotheses, Rosser's consistency version, and Paris–Harrington 1977's independent account are not merged. Undecidability, unprovability, and dated open status remain three different kinds of negative statement.

As required by the Round-9 rule in shared bibliography v0.8, this round rechecked the dated status of the original Collatz problem without retroactively changing the historical Round-8 wording of [*Problem Map and Research Boundaries*](专著·Treatise/问题图谱与研究边界·Problem%20Map%20and%20Research%20Boundaries.md):

| Object | Review record dated 2026-12-05 | Evidentiary boundary |
|---|---|---|
| The original universal Collatz proposition | [Erdős Problems #1135](https://www.erdosproblems.com/1135) continues to provide an open-problem entry; this round found no complete proof or counterexample confirmed through a reliable channel, so the registration remains `OPEN_AS_OF 2026-12-05` | This means neither undecidability, permanent unsolvability, nor PA-unprovability |
| Bařina 2025 | The [official publication page](https://doi.org/10.1007/s11227-025-07337-0) reports convergence verification for all \(n<2^{71}\), excluding the endpoint | This is `FINITE_COMPUTED external`; the project has not reproduced its supercomputing work, and it is not a universal proof |
| Angeltveit 2026 | [arXiv:2602.10466](https://arxiv.org/html/2602.10466) calls \(2^{77}\) something that should be possible with similar resources and \(2^{75}\) a more modest goal, and hopes to report some \(N\ge72\) in future work; its own reported runs reach only \(2^{60}\) | Retain `PREPRINT_CLAIM` and future-plan status; do not register \(2^{75}\), \(2^{77}\), or a new world record as completed |
| The 2026 Lean “disproof” claim | Leonardo de Moura's [kernel postmortem](https://leodemoura.github.io/blog/2026-8-1-postmortem-for-kernel-soundness-bug-14576/) expressly states that the proof exploited a kernel soundness bug in nested-inductive-type handling and is therefore not valid | It supplies no Collatz counterexample; acceptance by a proof checker does not automatically make a mathematical proof valid |
| Tao's partial result | Retain the precise formulation using \(\operatorname{Col}_{\min}(N)\le f(N)\) and logarithmic density | “Almost all” does not imply “all,” and partial descent of an orbit minimum does not imply eventual arrival at 1 |

Search snippets themselves are not mathematical evidence in this round. The table's conclusions rest on official publication pages, the preprint text, the open-problem entry, or the kernel author's postmortem. Any later maintenance updating these statuses must update the source, exact range, and checking date together.

### 5. Whole-Tree Technical Acceptance and Integrity

With this record added, the complete B2 tree measurably contains 17 Markdown documents and 7 Python programs, for 24 files in total. Final source-tree acceptance covers AST parsing and actual execution of all seven programs, the Round-2–8 pass markers, Pandoc `markdown+tex_math_single_backslash → json` parsing of every Markdown document, relative hierarchies of numbered Chinese and English headings, multisets of display and inline formulas, table shapes, exercise and solution number sequences, actual local-file links, NUL/replacement characters, and cache artifacts.

Formula comparison normalizes only whitespace, language-specific explanations inside `\text{...}`, terminal punctuation in displayed formulas, and translated Boolean values. Variables, indices, operations, constants, and endpoints receive no exemption. The two old occurrences of `[z^n](A+B)` are generating-function coefficient notation, not file links; math-aware parsing extracts actual local-file links separately, and each is resolved after percent-decoding. All 17 Markdown documents and every actual local-file link must pass, and neither `__pycache__` nor `.pyc` may occur in the tree.

The integrity comparison uses the 23 files present at the start of the round: 20 remain byte-for-byte unchanged, three carry the intentional revisions listed in Section 2, and this record is the only addition. The 72 protected paths outside B2 remain unchanged. File totals and statements that “old files are unchanged” in earlier logs describe only their respective historical rounds, not the current Round-9 inventory. The README, charter, registry of closed branches, and other branches lie outside this round's authorized write scope.

The complete delivery package must preserve relative paths from the B2 root, Chinese filenames, and all 24 files. After actual packaging, separately verify the ZIP member set, UTF-8 paths, CRC, byte-for-byte identity, extraction into an empty directory, renewed parsing of all 17 Markdown documents, and renewed execution of all seven programs. Source-tree passage is no substitute for formal ZIP acceptance. Local delivery likewise does not mean that GitHub has been synchronized.

### 6. L1/L2 Verdicts and Nonclosed Items

| Object of verdict | Status | Basis | Explicitly does not mean |
|---|---|---|---|
| B2's frozen taxonomy and designated problem registrations | **L1 pass** | I01–I26's eight coordinates, A–E zones, routes, back-references, evidence statuses, and failure paths close together with P01–P12's seven fields and the cross-chapter continuations of I24/I25 | Every object of iteration or recurrence is exhausted, or every parameterized family is solved |
| B2's axiom–theorem–method–exercise treatise chain | **L2 pass** | Definitions, models, theorem proofs, methods and failures, 83 bilingual exercise solutions, bibliographic back-references, research boundaries, and finite certificates form a closed chain | Completion of all dynamical systems, difference equations, algorithmic complexity, or logic branches |
| The discipline of iteration and recurrence as a whole | **Not rated** | It lies outside this project's frozen objects and tutorial scope | There are no unknown unknowns |
| L3 logical closure | **Not awarded** | The book proves neither decidability nor complete axiomatization for one expressly delimited complete formal theory | Local finite decidability can be promoted to branch-wide logical closure |
| L4 problem closure | **Not awarded** | Problems including the original Collatz conjecture remain registered with dated open status | Tutorial maturity means that every public problem has been solved |
| Individual evidence statuses | **Retain their levels** | General proofs, finite computations, floating-point experiments, external theorems, external finite computations, preprints, and open statuses remain separate | A rating substitutes for mathematical research, external reproduction, or peer review |

B2 may therefore be registered as “L1/L2 passed within the designated scope; nine construction rounds closed.” Nonclosed items are expressly registered research boundaries, not concealed documentation defects. Real-analytic completeness, continuous interval maps, choice machinery, full dynamical systems, the external general theories of Conway/FRACTRAN, and the original universal Collatz proposition must not be absorbed by this rating. What remains prohibited is deleting these boundaries, presenting finite verification as a universal proof, or expanding a local rating into a declaration that the whole discipline is complete.

### 7. Round 9 Revision Record

- Completed a substantive review of eight rounds of treatises, 83 exercises and solutions, seven programs, seven historical verification logs, the shared bibliography, and the delivery chain.
- Repaired I12's misconnected \(q=0\) endpoint with Chinese–English synchronization; separately synchronized the \(100\) and \(m^m\) formula mirrors in two old verification logs, preserving pre/post SHA256 values for each.
- Rechecked the original Collatz open status, Bařina's formal finite record, Angeltveit's preprint goals, and the invalid 2026 Lean “disproof” claim, without rewriting Round 8's historical record.
- Established this review record, awarded scoped L1/L2 to the expressly identified objects, and withheld L3/L4; the complete ZIP may be delivered only after independent extraction and rerun acceptance passes.
