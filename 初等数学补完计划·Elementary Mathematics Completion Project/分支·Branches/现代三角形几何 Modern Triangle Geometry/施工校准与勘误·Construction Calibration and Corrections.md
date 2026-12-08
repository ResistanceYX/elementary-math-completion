# B3 施工校准与勘误·Construction Calibration and Corrections

> 版本：v0.1；核读与校准日期：2026-12-07。  
> 状态：**R1 施工校准文件；不授予 L1／L2／L3／L4。** 本文件追加校准记录，不回写历史《测绘》v0.1、《专著与原始文献》v0.1 或《施工规划》v0.1。  
> Version v0.1; sources checked and conventions calibrated on 7 December 2026. **This is an R1 construction-calibration document; no L1/L2/L3/L4 rating is awarded.** It appends calibration records without rewriting the historical *Survey* v0.1, *Monographs and Primary Sources* v0.1, or *Construction Plan* v0.1.

## 中文版

### 0. 本轮裁决与停止线

本轮把[《施工规划》](施工规划·Construction%20Plan.md)第 4 节转换为可执行的校准、语料和验证规则。数学正文仍从 R2 开始；本轮出现的公式只固定记法、限定测试输入或登记外部来源，不构成核心定理卡，也不预先证明行列式判据的全部适用范围。

本轮完成后停止，不自动进入 R2。没有新增凭据、秘密文件、敏感数据操作或其他安全授权；本地生成与验收不等于 GitHub 已同步。

### 1. 实际核读台账

#### 1.1 来源与证据边界

| 来源标识 | 精确来源与本轮范围 | 核读等级 | 本轮允许支持的用途 |
|---|---|---|---|
| B3-S01 | Paul Yiu，*Introduction to the Geometry of the Triangle*，Version 13.0411，April 2013；[公开 PDF](https://users.math.uoc.gr/~pamfilos/Yiu.pdf) | `META`＋`ABSTRACT／CONTENTS`＋`PASSAGES` | 仅支持下表逐段列出的定义、记法和公式；其他章节仍是后续阅读范围 |
| B3-S02 | Clark Kimberling，[*Encyclopedia of Triangle Centers—Part 1*](https://faculty.evansville.edu/ck6/encyclopedia/part1.html)，`NOTATION AND COORDINATES` 及 X(1)—X(18)；访问日期 2026-12-07 | `PASSAGES`，限所读网页段落 | 坐标换算、有限早期条目的名称和坐标；不支持全库状态、证明审查或史学优先权 |
| B3-S03 | Nathan Altshiller-Court，*College Geometry*，2nd ed.，1952；Dover 2007 重印 | `META` | 保留综合证明的书目入口；本轮没有新增章节或页码核读 |
| B3-S04 | Roger A. Johnson，*Modern Geometry*，1929；既有书目所列 Dover 重印 | `META` | 保留经典书目入口；本轮没有新增正文核读，不补写页码 |
| B3-S05 | Clark Kimberling，“Triangle Centers and Central Triangles”，*Congressus Numerantium* 129 (1998)，1–295 | `META` | 只作专门文献入口；不把页段 1–295 写成全文已读 |
| B3-S06 | Ross Honsberger，*Episodes in Nineteenth and Twentieth Century Euclidean Geometry*，1995 | `META` | 只作专题书目入口；网页提到的章节线索不升级为直接核读 |

B3-S01 的本地核读文件为 160 个 PDF 页序，SHA256 为 `3fd970c3a7cabb180fd187df466f7463164e7a1746aae28e646eaaaaa20215fa`。该数值只标识本轮实际读取的文件字节，不替代讲义版本号，也不要求其他镜像具有相同哈希。

B3-S02 的 Part 1 页面自身显示 `Last update: 08/22/2002 22:34:30`。这只是该静态分页的页面标记，不是整个动态 ETC 在 2026-12-07 的更新日期。本轮对 ETC 主入口的直接打开发生超时，故不宣称核读主入口当前全页；检索索引和直接打开的 Part 1 不混作同一核读事件。

#### 1.2 Yiu 逐段定位

下表的“印刷页”是页眉页脚中的书页码，“PDF 页序”从文件首页起按 1 计数。正文范围内两者相差 8 个页序；引用时必须同时保留两种定位，避免把页序差误判为版本差异。

| 章节 | 印刷页 | PDF 页序 | 本轮实际核读内容 |
|---|---:|---:|---|
| 题名页与完整目录 | 前置页 | 1–7 | 题名、Summer 2001、Version 13.0411、April 2013 及章节边界 |
| §3.1.1–§3.1.2 | 25–26 | 33–34 | 有向面积表示、齐次与绝对重心坐标、坐标和非零条件、边线坐标 |
| §3.4.1 | 33 | 41 | 二倍有向面积与 Conway 记法 |
| §4.1.1 | 41 | 49 | 两点式直线方程及坐标行列式记法 |
| §4.2.1–§4.2.2 | 44 | 52 | 无穷远点、坐标和为零、无穷远线及平行线接口 |
| §4.3 | 46 | 54 | 两线交点、无穷远交点解释及三线共点行列式模板 |

这些段落足以校准本轮记法，但不等于 Yiu 全书已核读，也不等于其中每个证明已经按本项目工具判据重审。R2—R6 使用新段落时，必须继续登记精确章节、印刷页和 PDF 页序。

### 2. 追加校准与勘误

| 校准编号 | 位置与类型 | 裁决 | 后续执行 |
|---|---|---|---|
| B3-CAL-01 | [《测绘》](测绘·Survey.md)中文 §3 的 T04；**实质双语不一致** | 中文“外心”与英文 `circumcevian` 不对应。后续统一采用“外接塞瓦三角形／circumcevian triangle”；“外心／circumcenter”属于另一类对象 | 历史文件不改字；R5、R7 的新正文和对象卡必须带 `B3-CAL-01` 回指 |
| B3-CAL-02 | [《专著与原始文献》](专著与原始文献·Monographs%20and%20Primary%20Sources.md)§1；**页码口径澄清，非错误** | “未声称读完全部 153 页”指印刷正文页数；本轮文件为 160 个 PDF 页序，两者可以并存 | 新引用同时记录印刷页和 PDF 页序，不把 153 擅自改成 160 |
| B3-CAL-03 | 同文件 §2；**核读事件补充** | 2026-12-05 的官方页检索索引记录保持为历史；2026-12-07 新增的直接核读只覆盖 Part 1 的明示段落 | 后续条目必须分别记录访问日期、分页、条目号和证据类型 |
| B3-CAL-04 | B3-S02 与 B3-S04 的 Johnson 题名；**版本纪律** | 网页所列 *Advanced Euclidean Geometry* 与既有书目 *Modern Geometry* 不得仅凭主题相同就静默合并或互换出版年 | 在具体重印版权页核读前，各引用保留其自身题名、年份和版本 |

除 B3-CAL-01 外，本轮没有发现需要改写旧数学公式的实质错误。此句只覆盖本轮实际核读范围，不是对旧稿全部内容的永久无误保证。

### 3. 默认模型与坐标记法

#### 3.1 参照三角形与有向量

默认模型是非退化实欧氏三角形 \(ABC\)，其仿射平面只在需要齐次坐标和无穷远对象时扩张为实射影平面。边长固定为

\[
a=|BC|,\qquad b=|CA|,\qquad c=|AB|,
\]

并固定循环次序 \(A\to B\to C\to A\)。有向面积记为 \([XYZ]\)，二倍有向面积记为 \(S=2[ABC]\)。交换两个顶点会改变有向面积符号；若只使用普通面积，必须另写“无向”且不得套用有向量定理。

有向长度必须依附一条已指定方向的直线。跨不同直线比较时只能使用普通长度，或先明确共同的向量／复数模型。边上点、边线上的点和边所在直线的点是三个不同定义域，不得缩写混用。

#### 3.2 齐次重心坐标

齐次重心坐标记为 \(P=x:y:z\)，其中坐标不全为零，且对任意 \(\lambda\ne0\) 有

\[
x:y:z=\lambda x:\lambda y:\lambda z.
\]

当且仅当 \(x+y+z\ne0\) 时，本轮允许使用仿射规范化

\[
P=\frac{xA+yB+zC}{x+y+z}.
\]

当 \(x+y+z=0\) 时，该三元组按无穷远方向处理；不得除以零，也不得把它强行解释为普通平面点。无穷远线的记法冻结为

\[
L_\infty:x+y+z=0.
\]

有向面积接口采用

\[
x:y:z=[PBC]:[PCA]:[PAB].
\]

此式与缩放、规范化及无穷远扩张的完整相容性属于 R2 的证明任务；本轮只冻结记法并运行有限校准实例。

#### 3.3 三线坐标、Conway 记法与循环置换

齐次三线坐标 \(x:y:z\) 按到边线 \(BC,CA,AB\) 的有向距离成比例解释，正值侧与所选有向面积约定一致。转换接口固定为

\[
(x:y:z)_{\mathrm{tri}}\longmapsto(ax:by:cz)_{\mathrm{bary}}.
\]

边长为正，因此该换算不会因乘以 \(a,b,c\) 而把非零三元组变成零三元组；但原公式中的其他分母仍须逐项检查。

Conway 记法固定为

\[
S_A=\frac{b^2+c^2-a^2}{2},\qquad
S_B=\frac{c^2+a^2-b^2}{2},\qquad
S_C=\frac{a^2+b^2-c^2}{2},
\]

以及 \(S_{AB}=S_AS_B\) 等缩写。直角三角形中某个 \(S_A,S_B,S_C\) 可以为零，这不等同于参照三角形退化。

循环和与循环坐标分别写为

\[
\sum_{\mathrm{cyc}}f(a,b,c)=f(a,b,c)+f(b,c,a)+f(c,a,b),
\]

\[
f(a,b,c):f(b,c,a):f(c,a,b).
\]

“对称”与“循环”不得互换。只验证一个坐标分量时，必须证明或精确检查其余两个分量确实由同一循环规则产生。

#### 3.4 分母、零三元组与平方根分支

任何有理坐标公式在进入卡片前必须列出分母零点、坐标和零点及零三元组情形。约去公因子前后是两个需要分别检查定义域的表达式；可约去奇点不自动等于几何对象存在，也不自动证明连续延拓。

边长和距离所用平方根取非负实分支：

\[
\sqrt{u^2}=|u|.
\]

半角、内外构造或复数表示若出现多个分支，必须另设分支参数并给出允许区间。未经审查的“取极限”不能替代退化分案。

### 4. 工具判据与接轨区

1. **核心初等层**：有限实算术、欧氏综合推理、相似与圆、向量和复数的有限计算、齐次坐标及其可审计代数化简。
2. **明示接口层**：射影闭合、圆锥曲线矩阵、反演、符号代数和有限实代数证书；使用时必须列出定义、输入、定义域和证书。
3. **接轨区**：一般射影几何、任意代数曲线、抽象域论、复分析、拓扑、通用实闭域量词消去和非初等数值分析。接轨材料可以登记，但不因被引用就变成核心层已证内容。
4. **机器辅助层**：数值实验只用于猜想与反例搜索；精确符号计算只有在表达式、化简步骤和定义域均可复核时，才可登记 `SYMBOLIC_CERTIFICATE`。项目内复跑不是外部独立审稿。

局部可判定或可计算片段不能自动扩张为 B3 整支 L3；数据库规模、计算机发现数量和教程文件数量均不能推出 L4。

### 5. 证据状态与使用范围

| 状态 | 本轮冻结的含义 | 不能单独推出 |
|---|---|---|
| `PROVED_HERE` | 项目正文给出覆盖其全部合法假设的一般证明 | 外部独立审稿、原创性或更大定义域 |
| `STANDARD_EXTERNAL` | 精确外部版本和段落支持指定陈述 | 本项目已重写证明或全部文献已核 |
| `FINITE_COMPUTED local` | 本地对明示有限实例作精确计算 | 对一般三角形或一般参数的定理 |
| `FINITE_COMPUTED external` | 外部来源给出可定位的有限计算结果 | 本项目独立复算或一般证明 |
| `SYMBOLIC_CERTIFICATE` | 精确输入、定义域、化简规则和证书均可审计 | 未覆盖分母、分支或退化情形 |
| `NUMERIC_EXPERIMENT` | 浮点或动态几何实验记录 | 共线、相切、恒等式或存在性的一般证明 |
| `DATABASE_ASSERTION` | 数据库在指定日期和条目中的断言 | 人工证明、独立复核或数据库完备性 |
| `PREPRINT_CLAIM` | 指定预印本版本中的主张 | 同行评议通过或本项目认可其证明 |
| `OPEN_AS_OF YYYY-MM-DD` | 在明示来源和核查日期内未登记已解决证据 | 数学上永远未解或其他未知来源也无解 |

一个条目可有多个状态，但每个状态必须绑定到具体子陈述、来源和范围。`OPEN_AS_OF YYYY-MM-DD` 是检索边界，不是真假值；有限计算发现反例时，只有反例本身经精确验证后，才能否定相应的原命题。

### 6. 退化与停止规则

坐标和退化测试矩阵及其精确验算见[《语料冻结与卡片规范》](语料冻结与卡片规范·Corpus%20Freeze%20and%20Card%20Schemas.md)和验证层记录。测试至少覆盖一般、等腰、等边、直角三角形、边上点、坐标和为零、分母为零、零三元组、齐次缩放、直角三角函数表示失效及平方根分支。

出现以下任一情况，后续相应卡片必须停止而不是带着警告通过：

1. 一般证明与精确反例冲突；
2. 公式在特殊三角形中产生未登记的零分母或零三元组；
3. 把无穷远方向强制仿射规范化；
4. 把特殊三角形中的对象重合当成一般定义相同；
5. 关键结论只有 `META`、目录、搜索摘要或不可定位来源支撑；
6. 为维持覆盖目标而临时增加未冻结来源或偷偷扩大对象范围。

### 7. 文件保护与 R1 交付边界

R1 新增本文件、《语料冻结与卡片规范》及验证层文件。三份历史 B3 文件保持逐字节不变；README、章程、封闭分支登记册和交接文档不在本轮回写。所有新增卡片编号只冻结格式，不预先占用为已经写成的对象、定理、方法或问题卡。

本轮交付正文层 `B3-R1-T/` 与验证层 `B3-R1-V/` 两个短路径增量包。包内文件保持正文字节不变，并附还原本体位置说明。完成实际解压、逐字节比对、双语结构、公式、链接和程序复验后，本轮停止，等待是否执行 R2 的另行授权。

## English Version

### 0. Round Decision and Stop Line

This round turns Section 4 of the [*Construction Plan*](施工规划·Construction%20Plan.md) into executable calibration, corpus, and verification rules. The mathematical treatise still begins in R2. Formulas in this round only fix notation, delimit test inputs, or register external sources; they are not core theorem cards and do not prove the full domain of the determinant criteria in advance.

The project stops after this round and does not enter R2 automatically. No new credentials, secret files, sensitive-data operations, or other security authorization has been added. Local generation and verification do not imply GitHub synchronization.

### 1. Actual Reading Ledger

#### 1.1 Sources and Evidence Boundaries

| Source ID | Exact source and scope for this round | Checking level | Permitted use in this round |
|---|---|---|---|
| B3-S01 | Paul Yiu, *Introduction to the Geometry of the Triangle*, Version 13.0411, April 2013; [public PDF](https://users.math.uoc.gr/~pamfilos/Yiu.pdf) | `META` + `ABSTRACT／CONTENTS` + `PASSAGES` | only the definitions, notation, and formulas in the passages itemized below; other chapters remain later reading scope |
| B3-S02 | Clark Kimberling, [*Encyclopedia of Triangle Centers—Part 1*](https://faculty.evansville.edu/ck6/encyclopedia/part1.html), `NOTATION AND COORDINATES` and X(1)—X(18); accessed 7 December 2026 | `PASSAGES`, restricted to the web passages read | coordinate conversion and the names and coordinates of finitely many early entries; not whole-database status, proof review, or historical priority |
| B3-S03 | Nathan Altshiller-Court, *College Geometry*, 2nd ed., 1952; Dover reprint, 2007 | `META` | retained as a bibliographic entry to synthetic proofs; no new chapter or page reading in this round |
| B3-S04 | Roger A. Johnson, *Modern Geometry*, 1929, with the Dover reprint listed in the existing bibliography | `META` | retained as a classical bibliographic entry; no new body reading and no reconstructed page references |
| B3-S05 | Clark Kimberling, “Triangle Centers and Central Triangles,” *Congressus Numerantium* 129 (1998), 1–295 | `META` | specialized bibliographic entry only; the range 1–295 is not a claim of full-text reading |
| B3-S06 | Ross Honsberger, *Episodes in Nineteenth and Twentieth Century Euclidean Geometry*, 1995 | `META` | topical bibliographic entry only; chapter leads mentioned on web pages are not promoted to direct reading |

The local B3-S01 reading file has 160 PDF page positions and SHA256 `3fd970c3a7cabb180fd187df466f7463164e7a1746aae28e646eaaaaa20215fa`. This value identifies only the bytes actually read in this round. It does not replace the notes' version identifier and does not require another mirror to have the same hash.

The B3-S02 Part 1 page itself displays `Last update: 08/22/2002 22:34:30`. This is a marker on that static part page, not the update date of the entire dynamic ETC on 7 December 2026. Direct opening of the ETC main entry page timed out in this round, so no reading of its current full page is claimed. Search-index material and the directly opened Part 1 are not conflated as one reading event.

#### 1.2 Passage Locations in Yiu

“Printed page” below means the page number printed in the header or footer; “PDF position” counts from the first file page as 1. Within the main text, the two differ by 8 positions. Citations must preserve both locations so that this offset is not mistaken for an edition difference.

| Section | Printed page | PDF position | Material actually read in this round |
|---|---:|---:|---|
| title page and complete contents | front matter | 1–7 | title, Summer 2001, Version 13.0411, April 2013, and chapter boundaries |
| §3.1.1–§3.1.2 | 25–26 | 33–34 | signed-area representation, homogeneous and absolute barycentrics, nonzero coordinate-sum condition, and sideline coordinates |
| §3.4.1 | 33 | 41 | twice signed area and Conway notation |
| §4.1.1 | 41 | 49 | two-point line equation and coordinate-determinant notation |
| §4.2.1–§4.2.2 | 44 | 52 | infinite points, zero coordinate sum, line at infinity, and the parallel-line interface |
| §4.3 | 46 | 54 | intersection of two lines, interpretation at infinity, and the three-line concurrence determinant template |

These passages suffice to calibrate notation for this round. They do not amount to reading Yiu's entire book or reviewing every proof under this project's tool criterion. Whenever R2—R6 uses another passage, it must add the exact section, printed page, and PDF position.

### 2. Appended Calibrations and Corrections

| Calibration ID | Location and type | Decision | Required implementation |
|---|---|---|---|
| B3-CAL-01 | Chinese §3, T04 of the [*Survey*](测绘·Survey.md); **substantive bilingual mismatch** | The Chinese “外心” does not correspond to English `circumcevian`. Later writing uses “外接塞瓦三角形／circumcevian triangle”; “外心／circumcenter” is a different kind of object | leave the historical bytes unchanged; new R5/R7 prose and object cards must back-reference `B3-CAL-01` |
| B3-CAL-02 | §1 of [*Monographs and Primary Sources*](专著与原始文献·Monographs%20and%20Primary%20Sources.md); **page-coordinate clarification, not an error** | “No reading of all 153 pages is claimed” concerns printed body pages; the current file has 160 PDF positions, and both statements can coexist | new citations record both printed page and PDF position; 153 is not silently changed to 160 |
| B3-CAL-03 | §2 of the same file; **reading-event supplement** | the official-page search-index record of 5 December 2026 remains historical; the new direct reading of 7 December 2026 covers only the identified Part 1 passages | later entries separately record access date, part page, entry number, and evidence type |
| B3-CAL-04 | Johnson titles in B3-S02 and B3-S04; **edition discipline** | *Advanced Euclidean Geometry* on the web page and *Modern Geometry* in the existing bibliography must not be silently merged or assigned each other's years merely because their subjects coincide | until a particular reprint's copyright page is read, each citation retains its own title, year, and edition |

Apart from B3-CAL-01, this round found no substantive error requiring alteration of an old mathematical formula. That sentence covers only the material actually checked in this round; it is not a permanent guarantee that every old statement is error-free.

### 3. Default Model and Coordinate Notation

#### 3.1 Reference Triangle and Signed Quantities

The default model is a nondegenerate real Euclidean triangle \(ABC\). Its affine plane is extended to the real projective plane only when homogeneous coordinates and objects at infinity are required. Side lengths are fixed by

\[
a=|BC|,\qquad b=|CA|,\qquad c=|AB|,
\]

with cyclic order \(A\to B\to C\to A\). Signed area is written \([XYZ]\), and twice signed area is \(S=2[ABC]\). Interchanging two vertices reverses the sign of signed area. If ordinary area is intended, “unsigned” must be stated expressly and signed-quantity theorems must not be applied unchanged.

A signed length requires a line with a specified direction. Comparisons across different lines use ordinary lengths unless a common vector or complex-number model has first been fixed. A point of a side segment, a point of a sideline, and a point of the line carrying a side are three different domains and must not be conflated.

#### 3.2 Homogeneous Barycentric Coordinates

Homogeneous barycentric coordinates are written \(P=x:y:z\), where the coordinates are not all zero and, for every \(\lambda\ne0\),

\[
x:y:z=\lambda x:\lambda y:\lambda z.
\]

Affine normalization is permitted exactly when \(x+y+z\ne0\):

\[
P=\frac{xA+yB+zC}{x+y+z}.
\]

When \(x+y+z=0\), the triple is treated as a direction at infinity. It must not be divided by zero or forced into an ordinary affine point. The line at infinity is written

\[
L_\infty:x+y+z=0.
\]

The signed-area interface is

\[
x:y:z=[PBC]:[PCA]:[PAB].
\]

Proving its full compatibility with scaling, normalization, and the extension to infinity belongs to R2. This round only freezes the notation and runs finite calibration instances.

#### 3.3 Trilinears, Conway Notation, and Cyclic Substitution

Homogeneous trilinears \(x:y:z\) are proportional to directed distances from the sidelines \(BC,CA,AB\), with the positive side consistent with the chosen signed-area convention. The conversion interface is

\[
(x:y:z)_{\mathrm{tri}}\longmapsto(ax:by:cz)_{\mathrm{bary}}.
\]

Since \(a,b,c\) are positive, this multiplication cannot turn a nonzero triple into the zero triple. Every other denominator in the original formula still requires a separate check.

Conway notation is fixed by

\[
S_A=\frac{b^2+c^2-a^2}{2},\qquad
S_B=\frac{c^2+a^2-b^2}{2},\qquad
S_C=\frac{a^2+b^2-c^2}{2},
\]

together with abbreviations such as \(S_{AB}=S_AS_B\). In a right triangle, one of \(S_A,S_B,S_C\) may vanish; this is not degeneration of the reference triangle.

Cyclic sums and cyclic coordinates are written respectively as

\[
\sum_{\mathrm{cyc}}f(a,b,c)=f(a,b,c)+f(b,c,a)+f(c,a,b),
\]

\[
f(a,b,c):f(b,c,a):f(c,a,b).
\]

“Symmetric” and “cyclic” are not interchangeable. If only one coordinate component is checked, the other two must be proved or exactly verified to follow the same cyclic rule.

#### 3.4 Denominators, the Zero Triple, and Square-Root Branches

Before a rational coordinate formula enters a card, its zero denominators, zero coordinate sums, and zero-triple cases must be listed. Expressions before and after cancellation have domains that must be checked separately. A removable algebraic singularity does not by itself prove that the geometric object exists or that a continuous extension is legitimate.

Square roots used for side lengths and distances take the nonnegative real branch:

\[
\sqrt{u^2}=|u|.
\]

If half-angles, inward/outward constructions, or complex representations admit multiple branches, a branch parameter and its permitted interval must be specified. An unexamined appeal to “taking a limit” does not replace a degeneracy case split.

### 4. Tool Criterion and Junction Zones

1. **Elementary core**: finite real arithmetic, synthetic Euclidean reasoning, similarity and circles, finite vector and complex-number calculations, homogeneous coordinates, and auditable algebraic simplification.
2. **Express interfaces**: projective completion, conic matrices, inversion, symbolic algebra, and finite real-algebraic certificates. Their definitions, inputs, domains, and certificates must be supplied when used.
3. **Junction zones**: general projective geometry, arbitrary algebraic curves, abstract field theory, complex analysis, topology, general real-closed-field quantifier elimination, and non-elementary numerical analysis. Junction material may be registered, but citation alone does not make it proved core material.
4. **Machine assistance**: numerical experiments support conjecture and counterexample search. Exact symbolic computation earns `SYMBOLIC_CERTIFICATE` only when expressions, simplification steps, and domains are auditable. Re-running a program inside the project is not external independent review.

A scoped decidable or computable fragment does not automatically yield branch-wide B3 L3. Database size, counts of computer discoveries, and treatise file counts do not imply L4.

### 5. Evidence States and Their Reach

| State | Meaning frozen in this round | What it cannot establish alone |
|---|---|---|
| `PROVED_HERE` | the project text gives a general proof covering all legal hypotheses | external independent review, originality, or a larger domain |
| `STANDARD_EXTERNAL` | an exact external edition and passage supports the specified statement | a proof rewritten in this project or complete literature review |
| `FINITE_COMPUTED local` | exact local computation over expressly listed finite instances | a theorem about general triangles or general parameters |
| `FINITE_COMPUTED external` | an external source supplies a locatable finite computation | independent recomputation by this project or a general proof |
| `SYMBOLIC_CERTIFICATE` | exact input, domain, simplification rules, and certificate are auditable | unchecked denominators, branches, or degenerate cases |
| `NUMERIC_EXPERIMENT` | floating-point or dynamic-geometry experiment | a general proof of collinearity, tangency, identity, or existence |
| `DATABASE_ASSERTION` | an assertion in a specified database entry on a stated date | human proof, independent review, or database completeness |
| `PREPRINT_CLAIM` | a claim in an identified preprint version | peer-review acceptance or this project's endorsement of its proof |
| `OPEN_AS_OF YYYY-MM-DD` | no solved evidence is registered within the stated sources and checking date | perpetual unresolved status or absence of a solution in unsearched sources |

An entry may carry several states, but each state must be attached to a particular substatement, source, and scope. `OPEN_AS_OF YYYY-MM-DD` is a search boundary, not a truth value. If finite computation finds a counterexample, the original proposition is rejected only after that counterexample itself has been exactly verified.

### 6. Degeneracy and Stop Rules

The coordinate-and-degeneracy test matrix and its exact computations appear in [*Corpus Freeze and Card Schemas*](语料冻结与卡片规范·Corpus%20Freeze%20and%20Card%20Schemas.md) and the verification-layer record. Tests cover at least general, isosceles, equilateral, and right triangles; points on sidelines; zero coordinate sums; zero denominators; the zero triple; homogeneous scaling; failure of trigonometric representations at a right angle; and square-root branches.

Any of the following stops the affected later card rather than allowing it to pass with a warning:

1. a general proof conflicts with an exact counterexample;
2. a formula produces an unregistered zero denominator or zero triple in a special triangle;
3. a direction at infinity is forced into affine normalization;
4. coincidence of objects in a special triangle is treated as identity of their general definitions;
5. a key conclusion rests only on `META`, contents, a search snippet, or an unlocatable source;
6. an unfrozen source is added, or the object scope is silently enlarged, merely to preserve a coverage target.

### 7. File Protection and the R1 Delivery Boundary

R1 adds this document, *Corpus Freeze and Card Schemas*, and verification-layer files. The three historical B3 files remain byte-for-byte unchanged. README, the Charter, the Registry of Closed Branches, and the Handover Document are not rewritten in this round. New card identifiers have only their formats frozen; none is preallocated as an already written object, theorem, method, or problem card.

This round supplies two short-path incremental packages, `B3-R1-T/` for treatise material and `B3-R1-V/` for verification. Archived files preserve the treatise bytes and include restoration instructions. After actual extraction, byte-for-byte comparison, bilingual-structure, formula, link, and program checks, this round stops and awaits separate authorization on whether to execute R2.
