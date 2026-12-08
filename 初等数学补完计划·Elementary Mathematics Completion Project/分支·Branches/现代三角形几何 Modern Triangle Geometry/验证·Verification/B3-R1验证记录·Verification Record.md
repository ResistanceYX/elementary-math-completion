# B3-R1 验证记录·Verification Record

> 记录版本：v0.1；验证日期：2026-12-07。  
> 范围：**有限精确校准、双语结构与文献边界验收；不是一般数学证明审查，不是外部独立复核，不授予 L1／L2／L3／L4。**  
> Record v0.1; verified 7 December 2026. **Scope: finite exact calibration and bilingual-structural/bibliographic acceptance; not general mathematical proof review, not external independent review, and no L1/L2/L3/L4 rating.**

## 中文版

### 0. 验证结论与分账

本轮坐标与退化矩阵 13／13 项通过，标记为 `FINITE_COMPUTED local`。程序语法解析和从头实际运行分别执行；解析通过不计入运行通过，运行通过也不升级为一般证明。

两份 R1 正文通过 Pandoc AST、编号标题、表格形状、公式多重集合、代码块、证据标记、编号多重集合和本地链接检查。三份历史 B3 文件与规划包原字节一致。本文后续章节分别记录这些结果，不把不同证据合并成一张“全通过”评级证书。

本地环境为 Python 3.12.12、SymPy 1.14.0、Pandoc 2.17.1.1。版本信息用于复现，不表示其他版本必然失败，也不表示软件输出替代证明责任。

### 1. 验算程序与独立路径

`B3-R1坐标与退化校准·Coordinate Calibration.py` 只使用精确符号算术，不调用网络或动态数据库。其两条主要路径为：

1. 齐次坐标路径：检查非零三元组、坐标和、仿射规范化、三线到重心换算、行列式和预期拒绝；
2. Cartesian 路径：通过线性方程反解重心坐标，并独立构造角平分线、垂直平分线、高线和中点三角形外心，再与齐次路径比较。

两条路径位于同一项目、同一程序内，因此“独立”只指计算构造不同，不指外部独立审稿。`B3-R1交付验收·Delivery Acceptance.py` 负责文档结构与文件保护，不执行数学定理证明。

### 2. 坐标与退化测试结果

| 测试 ID | 结果 | 实际核对内容 | 证据边界 |
|---|---|---|---|
| B3-DM-01 | `PASS` | 一般三角形中规范化与 Cartesian 反解完全一致 | 一个精确实例，不是一般规范化定理 |
| B3-DM-02 | `PASS` | 非零负缩放保持点不变，零缩放触发 `DomainRejection` | 只验证所列缩放与拒绝分支 |
| B3-DM-03 | `PASS` | 等腰三角形的两条角平分线构造与边长加权重心坐标一致，横坐标为零 | 不推出所有等腰公式的一般证明 |
| B3-DM-04 | `PASS` | 内心、重心、外心、垂心、九点中心分别构造后重合，反解均为 \(1:1:1\) | 只登记等边实例中的条件重合 |
| B3-DM-05 | `PASS` | \(S_A=0\)，垂心和外心与独立构造一致，直角处的 \(\tan A\) 表示被拒绝 | 不声称其他三角函数公式均失效 |
| B3-DM-06 | `PASS` | \(0:1:2\) 的规范化点为 \((B+2C)/3\)，并满足 Cartesian 直线 \(BC\) 方程 | 一个有限边上点实例 |
| B3-DM-07 | `PASS` | \(0:-1:1\) 的仿射规范化被拒绝，加权方向为 \(C-B\)，坐标和为零 | 不替代无穷远对象的 R2 一般定义证明 |
| B3-DM-08 | `PASS` | 对 \(0:1:1\) 取逐分量倒数时触发零分母拒绝 | 不自动赋予任何无穷远共轭解释 |
| B3-DM-09 | `PASS` | 原式在 \(t=1\) 产生零三元组并被拒绝；约因子后的表达式单独求值 | 未证明几何连续延拓 |
| B3-DM-10 | `PASS` | 三个有限边上点的行列式为零且 Cartesian 共线；顶点行列式为 \(1\) | 行列式模板的有肯定位与否定 smoke test |
| B3-DM-11 | `PASS` | 含 \(Q=-1:1:0\) 的行列式实例为零 | 只记录与无穷远方向的一个相容实例 |
| B3-DM-12 | `PASS` | X(1) 与 X(2) 的三线到重心换算分别为 \(a:b:c\) 和 \(1:1:1\) | 来源断言与换算接口一致，不是 ETC 全库检查 |
| B3-DM-13 | `PASS` | \(u=-3\) 时 \(\sqrt{u^2}=3=|u|\)，距离不取 \(-3\) | 一个实平方根分支实例 |

程序最终输出为 `ALL B3-R1 COORDINATE CHECKS PASSED (13/13)`，并另输出 `SCOPE: FINITE_COMPUTED local; no general theorem or external review is claimed`。所有预期拒绝均通过显式 `DomainRejection` 检查，而不是依赖崩溃或无限值。

### 3. 双语与链接验收

Pandoc 解析格式为 `markdown+tex_math_dollars+tex_math_single_backslash`。公式比较先去除空白，再按多重集合比较，避免只比较总数而漏掉内容差异。

| 文件 | 每种语言编号标题 | 每种语言表格 | 每种语言公式实例 | 代码块 | 每种语言本地链接 | 结果 |
|---|---:|---:|---:|---:|---:|---|
| 《施工校准与勘误》 | 8 | 4 | 23 | 0 | 4 | `PASS` |
| 《语料冻结与卡片规范》 | 9 | 5 | 46 | 1 | 2 | `PASS` |

首轮验收曾发现校准文件中文比英文多一个 \(a,b,c\) 公式实例，已补齐英文后重跑通过。矩阵自查还曾把 B3-DM-10 的第三个点由无穷远方向改为有限边上点 \(0:2:1\)，使 Cartesian 共线比较与 B3-DM-11 的无穷远测试分账。两项均发生在本轮草稿验收过程中，不回写任何历史冻结文件。

两个 Python 文件均先经 `ast.parse` 检查，再分别从头执行。文档验收程序输出 `ALL B3-R1 TREATISE-LAYER CHECKS PASSED`，并明确其范围只是结构和书目验证。

### 4. 历史文件保护与来源限制

| 历史文件 | SHA256 | 与规划包比较 |
|---|---|---|
| `测绘·Survey.md` | `f284709ab9c27e6598ae1f7210eed340df274215a1630b9d2bea07ac41a8e1eb` | 逐字节一致 |
| `专著与原始文献·Monographs and Primary Sources.md` | `f2ab15b1af4c8d7f68dcc5c049bbc6a35cf636e59ab373d4826dce61c39f810f` | 逐字节一致 |
| `施工规划·Construction Plan.md` | `fc9fbc7581540d9e328f9078e3526a4277ee1e0ae8abd38e58a48d06509611ca` | 逐字节一致 |

Yiu 核读文件的 SHA256、版本和页序见《施工校准与勘误》§1。ETC 只直接核读 Part 1 的坐标说明和 X(1)—X(18) 明示范围；主入口超时没有被记为空结果，也没有被写成全库不可访问。Altshiller-Court、Johnson、Kimberling 1998 和 Honsberger 均未虚构新的章节、页码或正文核读等级。

本轮没有修改 README、章程、封闭分支登记册或交接文档，没有新增正式四类卡片，没有启动 R2、B4、B5、B6，也没有申请任何闭合级别。

### 5. 打包与实际解压验收

正文层 `B3-R1-T/` 含 5 份正典 Markdown 和 1 份双语还原说明，共 6 个文件；验证层 `B3-R1-V/` 含 2 个程序、本记录、文件清单和 1 份双语还原说明，共 5 个文件。最长内部路径为正文层的 59 个 Unicode 字符。两个包都只承担 R1 增量，不包含完整仓库。

验收分别执行 ZIP CRC、路径穿越检查、非 ASCII 条目的 UTF-8 标志检查、缓存产物排除、实际解压和正典文件逐字节比较。正文层 5 份正典文件与验证层 4 份正典文件均一致；随后直接运行解压出的文档验收程序和坐标校准程序，分别再次得到正文层通过和 13／13 通过。

预检时，验收辅助脚本曾把短根目录重复拼入解压目标，造成首次文件定位失败；修正为从包含短根目录的共同父目录解压后，所有检查从头重跑。该事件是验收路径错误，不被记作 ZIP 已通过，也没有通过跳过文件比较来消除。

两包内的还原本体说明均要求保留既有历史文件。包外最终 SHA256 随交付答复给出，不写入验证层自身，以避免自指哈希；文件清单记录包内正典负载的 SHA256 和还原本体位置。

### 6. 不可推出项与停止线

13 项精确测试、双语结构检查和 ZIP 完整性共同支持“R1 交付按冻结规格完成”，但不支持以下结论：

- 齐次重心坐标、行列式或无穷远扩张的全部一般定理已经在 R2 证明；
- B3 的对象覆盖已经完备，或未来 R7 不需要执行去重；
- ETC 条目已经过人工证明审查，或动态数据库已经穷尽；
- 本项目获得外部独立审稿、原创性认证、局部 L3 或任何 L4；
- 本地文件已经同步到 GitHub。

R1 在正文层与验证层实际解压复验后停止。任何 R2 工作都需要用户另行明确授权。

## English Version

### 0. Verification Decision and Evidence Separation

All 13 coordinate-and-degeneracy tests passed and are marked `FINITE_COMPUTED local`. Syntax parsing and fresh execution were performed separately: parsing is not counted as execution, and successful execution is not promoted to a general proof.

The two R1 treatise documents passed Pandoc AST parsing and checks of numbered headings, table shapes, formula multisets, code blocks, evidence markers, identifier multisets, and local links. The three historical B3 files are byte-identical to their copies in the planning package. The sections below record these outcomes separately rather than merging them into one “all approved” rating certificate.

The local environment was Python 3.12.12, SymPy 1.14.0, and Pandoc 2.17.1.1. These versions support reproducibility; they neither imply failure on other versions nor transfer proof responsibility to software.

### 1. Calibration Programs and Independent Routes

`B3-R1坐标与退化校准·Coordinate Calibration.py` uses exact symbolic arithmetic and accesses neither the network nor a dynamic database. Its two principal routes are:

1. the homogeneous-coordinate route, checking nonzero triples, coordinate sums, affine normalization, trilinear-to-barycentric conversion, determinants, and expected rejections;
2. the Cartesian route, independently solving linear systems for barycentrics and constructing angle bisectors, perpendicular bisectors, altitudes, and the circumcenter of the medial triangle before comparison with the homogeneous route.

Both routes reside in the same project and program, so “independent” describes distinct computations, not external independent review. `B3-R1交付验收·Delivery Acceptance.py` checks document structure and file protection; it proves no mathematical theorem.

### 2. Coordinate-and-Degeneracy Results

| Test ID | Result | Actual check | Evidence boundary |
|---|---|---|---|
| B3-DM-01 | `PASS` | normalization and Cartesian inversion agree exactly in a general triangle | one exact instance, not a general normalization theorem |
| B3-DM-02 | `PASS` | nonzero negative scaling preserves the point, and zero scaling raises `DomainRejection` | only the listed scaling and rejection branches |
| B3-DM-03 | `PASS` | angle-bisector and side-weighted barycentric incenters agree in the isosceles instance, with zero first Cartesian coordinate | no general proof for all isosceles formulas |
| B3-DM-04 | `PASS` | independently constructed incenter, centroid, circumcenter, orthocenter, and nine-point center coincide, all with inverted barycentrics \(1:1:1\) | conditional coincidence in the equilateral instance only |
| B3-DM-05 | `PASS` | \(S_A=0\); orthocenter and circumcenter agree with independent constructions, and the \(\tan A\) representation is rejected at the right angle | no claim that every trigonometric formula fails |
| B3-DM-06 | `PASS` | \(0:1:2\) normalizes to \((B+2C)/3\) and satisfies the Cartesian equation of line \(BC\) | one finite sideline-point instance |
| B3-DM-07 | `PASS` | affine normalization of \(0:-1:1\) is rejected; its weighted direction is \(C-B\) and its coordinate sum is zero | no replacement for R2's general definitions at infinity |
| B3-DM-08 | `PASS` | componentwise reciprocals of \(0:1:1\) trigger zero-denominator rejection | no automatic conjugate interpretation at infinity |
| B3-DM-09 | `PASS` | the original expression produces the zero triple at \(t=1\) and is rejected; the cancelled expression is evaluated separately | no geometric continuous-extension theorem |
| B3-DM-10 | `PASS` | three finite sideline points have determinant zero and are Cartesian-collinear; the vertex determinant is \(1\) | positive and negative smoke tests for the determinant template |
| B3-DM-11 | `PASS` | the determinant instance containing \(Q=-1:1:0\) is zero | one compatibility instance involving a direction at infinity |
| B3-DM-12 | `PASS` | X(1) and X(2) convert respectively to barycentrics \(a:b:c\) and \(1:1:1\) | source assertions agree with the conversion interface; no whole-ETC check |
| B3-DM-13 | `PASS` | for \(u=-3\), \(\sqrt{u^2}=3=|u|\), and distance is not \(-3\) | one real square-root-branch instance |

The program's final output is `ALL B3-R1 COORDINATE CHECKS PASSED (13/13)`, followed by `SCOPE: FINITE_COMPUTED local; no general theorem or external review is claimed`. Every expected rejection is checked through an explicit `DomainRejection`, rather than relying on a crash or an infinite value.

### 3. Bilingual and Link Acceptance

The Pandoc input format was `markdown+tex_math_dollars+tex_math_single_backslash`. Formula comparison removes whitespace and then compares multisets, preventing equal totals from concealing different contents.

| File | Numbered headings per language | Tables per language | Formula instances per language | Code blocks | Local links per language | Result |
|---|---:|---:|---:|---:|---:|---|
| *Construction Calibration and Corrections* | 8 | 4 | 23 | 0 | 4 | `PASS` |
| *Corpus Freeze and Card Schemas* | 9 | 5 | 46 | 1 | 2 | `PASS` |

The first acceptance run found one additional \(a,b,c\) formula instance in the Chinese calibration text. The English formula was supplied and the full check passed on rerun. During matrix self-review, the third point in B3-DM-10 was also changed from a direction at infinity to the finite sideline point \(0:2:1\), separating its Cartesian collinearity comparison from the infinity test in B3-DM-11. Both changes occurred during this round's draft acceptance; no historical frozen file was rewritten.

Both Python files were checked with `ast.parse` and then executed separately from scratch. The document-acceptance program printed `ALL B3-R1 TREATISE-LAYER CHECKS PASSED`, expressly limiting its scope to structural and bibliographic validation.

### 4. Historical-File Protection and Source Limits

| Historical file | SHA256 | Comparison with planning package |
|---|---|---|
| `测绘·Survey.md` | `f284709ab9c27e6598ae1f7210eed340df274215a1630b9d2bea07ac41a8e1eb` | byte-identical |
| `专著与原始文献·Monographs and Primary Sources.md` | `f2ab15b1af4c8d7f68dcc5c049bbc6a35cf636e59ab373d4826dce61c39f810f` | byte-identical |
| `施工规划·Construction Plan.md` | `fc9fbc7581540d9e328f9078e3526a4277ee1e0ae8abd38e58a48d06509611ca` | byte-identical |

The SHA256, version, and page coordinates of the Yiu reading file appear in §1 of *Construction Calibration and Corrections*. Direct ETC reading was limited to Part 1's coordinate note and the identified X(1)—X(18) scope. The main-page timeout was recorded neither as an empty result nor as total database inaccessibility. No new chapters, pages, or body-reading levels were fabricated for Altshiller-Court, Johnson, Kimberling 1998, or Honsberger.

This round did not alter README, the Charter, the Registry of Closed Branches, or the Handover Document; did not create formal cards of the four types; did not start R2, B4, B5, or B6; and applied for no closure rating.

### 5. Packaging and Actual-Extraction Acceptance

The treatise layer `B3-R1-T/` contains 5 canonical Markdown files and 1 bilingual restoration note, 6 files in total. The verification layer `B3-R1-V/` contains 2 programs, this record, a file manifest, and 1 bilingual restoration note, 5 files in total. The longest internal path is 59 Unicode characters in the treatise layer. Both packages are R1 increments only, not complete repositories.

Acceptance separately performs ZIP CRC, path-traversal checks, UTF-8 flag checks for non-ASCII entries, cache-artifact exclusion, actual extraction, and byte-for-byte comparison with canonical files. All 5 canonical treatise files and 4 canonical verification files match. The extracted document-acceptance and coordinate-calibration programs are then run directly, again producing treatise-layer acceptance and 13/13 calibration passes respectively.

During preflight, an auxiliary acceptance script duplicated the short root in the extraction destination, causing the first file-location attempt to fail. After correction to extraction from the common parent containing the short roots, every check was rerun from scratch. This was an acceptance-path error, is not recorded as a ZIP pass, and was not hidden by skipping byte comparisons.

The restoration notes in both packages require existing historical files to be preserved. Final external SHA256 values accompany the delivery response rather than being embedded in the verification layer itself, avoiding a self-referential hash. The file manifest records SHA256 values and canonical restoration locations for the archived canonical payloads.

### 6. Non-Entailments and Stop Line

The 13 exact tests, bilingual-structural checks, and ZIP integrity checks together support completion of the R1 delivery to its frozen specification. They do not establish any of the following:

- all general theorems on homogeneous barycentrics, determinants, or projective completion have already been proved in R2;
- B3 object coverage is complete or R7 need not perform deduplication;
- ETC entries have undergone human proof review or the dynamic database is exhaustive;
- the project has external independent review, originality certification, scoped L3, or any L4;
- local files have been synchronized to GitHub.

R1 stops after actual-extraction acceptance of the treatise and verification layers. Any R2 work requires separate express user authorization.
