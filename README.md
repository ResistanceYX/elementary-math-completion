# 初等数学补完计划 · Elementary Mathematics Completion Project

> 母项目“数学补完计划”的第一个子项目。母项目未立项期间，本项目独立运行。  
> First sub-project of the parent “Mathematics Completion Project”; it runs independently until the parent is chartered.  
> 总账快照：2026-12-05。B1 九轮施工已闭合，限定范围 L1／L2 通过；这不表示整个组合对策论学科或其中全部公开问题已经闭合。  
> Ledger snapshot: 5 December 2026. B1 has completed nine construction rounds and passed scoped L1/L2 review; this is not a declaration that the whole discipline or all its open problems are closed.

## 纲领 · Charter

**补完可补者，标注不可补者。**  
**Complete what can be completed; annotate what cannot.**

对初等数学版图中“散落、未成体系、可初等化”的板块进行体系化，并为每个明确界定的对象给出闭合性分级与边界标注。  
We systematize scattered, non-canonical, elementary-accessible territories of mathematics, assigning closure levels and boundary annotations to explicitly delimited objects.

## 什么是初等数学 · What Counts as Elementary

**工具判据（v0.2 定稿）**：陈述与证明（或其初等化重写）不依赖以下四种工具的任何数学内容——

1. 极限过程与无穷小分析；
2. 连续性、紧致性等拓扑与分析公理；
3. 超出数学归纳法的无穷构造；
4. 抽象代数结构作为推理依据。

凡符合判据者，无论是否已进入当代课程体系，均属初等数学。初等／高等边界随时代漂移，本计划以“**可初等化重写**”为归化标准。

**Tool criterion (v0.2, final)**: content whose statement and proof (or elementary rewriting) do not rely on (1) limits and infinitesimal analysis, (2) topological or analytic axioms, (3) infinite constructions beyond induction, or (4) abstract algebraic structures as grounds of inference. The elementary/higher boundary drifts with time; **elementary rewritability** is the rule of naturalization.

## 闭合分级 · Closure Levels

每项评级必须绑定**对象、范围、依据与核查日期**。同一分支的不同对象可以分别取得不同级别；局部评级不得扩张为整支评级，L1—L3 也都不自动推出 L4。  
Every verdict must bind its **object, scope, evidence, and verification date**. Different objects within one branch may receive different levels; no scoped verdict may be expanded to the whole branch, and L1—L3 do not imply L4.

| 级别 Level | 含义 Meaning | 已例 Examples |
|---|---|---|
| **L1** 分类闭合 taxonomic | 指定对象与问题类型已有完整登记，已知、未知和失效路径明确 | B1 冻结的 G01—G16 谱系与 Q01—Q12 问题登记 |
| **L2** 教程闭合 pedagogical | 指定教程或既有正典形成公理—定理—方法—习题闭环，或已无需重写 | B1 四模块教程；C4 平面解析几何、C5 初等计数的既有基础正典 |
| **L3** 逻辑闭合 logical | 明确界定的理论可判定或完备公理化，附证明出处 | C1 的一阶初等几何理论、C2 的实闭域有序域一阶理论、C3 的有限单位圆代数片段 |
| **L4** 问题闭合 problem | 指定范围内的全部公开问题获解 | — |
| **∞** 不可闭合 unclosable | 对明确界定的系统或问题类附不可闭合性定理出处 | C0 中满足相应条件的算术形式系统；完整实正弦理论的不可判定边界另在 C3 登记 |

## 分支台账 · Branch Ledger

### C 系列封闭分支：只维护档案，不重写基础正典 · Series C: Archive Maintenance Only

| 编号 ID | 分支 Branch | 级别与适用范围 Level and Scope | 当前档案 Current Archive |
|---|---|---|---|
| C0 | 初等算术 Elementary Arithmetic | ∞；不可闭合性只针对满足明确条件的算术形式系统，不表示所有算术命题不可证 | 测绘、简要说明、专著与原始文献已补档；旧 Goodstein 归属已校正 |
| C1 | 欧氏几何 Euclidean Geometry | L3 仅指塔斯基意义的一阶初等几何理论，不覆盖所有高阶几何陈述 | 三份前辈工作档案已补档；吴文俊方法与 Gröbner 基路线分开登记 |
| C2 | 初等代数 Elementary Algebra | L3 仅指实闭域有序域一阶理论；根式可解性另属 Abel–Ruffini–Galois 链条 | 三份前辈工作档案已补档；L3 不推出 L4 |
| C3 | 三角学 Trigonometry | L3 仅保留给明确界定的有限单位圆代数片段；完整实正弦理论不可判定 | 三份前辈工作档案已补档；旧“一切三角恒等式均可由万能代换判定”表述废止 |
| C4 | 平面解析几何 Plane Analytic Geometry | L2 指基础教材正典无需重写，不表示全部坐标几何可判定或开放问题清零 | 三份前辈工作档案已补档 |
| C5 | 初等计数 Elementary Enumeration | L2 指基础计数正典已经成熟，不扩张为整个组合数学闭合 | 三份前辈工作档案已补档；形式生成函数基础与解析渐近方法分界已澄清 |

### B 系列施工台账与候选池 · Series B Construction and Candidates

| 编号 ID | 分支 Branch | 状态 Status | 评级或目标 Rating or Goal |
|---|---|---|---|
| B1 | 组合对策论 Combinatorial Game Theory | **九轮施工闭合；完整包验收通过** | 冻结谱系与指定问题类型 L1 通过；四模块教程 L2 通过；不是 L4 |
| B2 | 迭代与递推 Iteration and Recurrence | 已测绘；本阶段只测绘画边界 | B 区 L2 ＋边界图；不因 B1 完成而自动开工 |
| B3+ | 候选池 Candidate Pool | 未测绘 | 现代三角形几何／组合几何／初等概率基础／数学游戏与谜题谱系 |

B1 的九轮正式交付含 18 份 Markdown 与 8 个独立验算程序，共 26 份文件；46 道习题均附中英文解答。另有一份 2026-12-05 的《未来工作与新对话任务书》，它只是后续研究规格，不属于九轮正式包，不授予 L3／L4，也不表示相关研究已经开工。Q04、Q09、Q11 保持 `OPEN_AS_OF`，Q07 保持 `PREPRINT_CLAIM`，Q10 与 Q12 分别保持外部和本地有限计算状态。  
The formal nine-round B1 delivery contains 18 Markdown documents and 8 independent-check programs, for 26 files in total, with bilingual solutions to 46 exercises. A separate *Future Work and New-Session Brief*, dated 5 December 2026, is a research specification only: it is outside the nine-round package, grants no L3/L4 rating, and does not show that the research has started. Q04, Q09, and Q11 remain `OPEN_AS_OF`; Q07 remains `PREPRINT_CLAIM`; Q10 and Q12 retain their respective external and local finite-computation statuses.

## 仓库结构 · Repository Layout

```text
├── README.md
├── LICENSE.md
└── 初等数学补完计划·Elementary Mathematics Completion Project/
    ├── 章程·Charter.md                    ← 当前为 v0.3
    ├── 交接文档·Handover Document.md      ← 当前为 v3
    ├── 封闭分支登记册·Registry of Closed Branches.md
    └── 分支·Branches/
        ├── 初等算术·Elementary Arithmetic/             ← C0：三份补档
        ├── 欧氏几何·Euclidean Geometry/               ← C1：三份补档
        ├── 初等代数·Elementary Algebra/               ← C2：三份补档
        ├── 三角学·Trigonometry/                       ← C3：三份补档
        ├── 平面解析几何·Plane Analytic Geometry/       ← C4：三份补档
        ├── 初等计数·Elementary Enumeration/           ← C5：三份补档
        ├── 组合对策论·Combinatorial Game Theory/
        │   ├── 测绘·Survey.md                         ← 2026-12-03 历史底稿
        │   ├── 专著与原始文献·Monographs and Primary Sources.md
        │   ├── 施工校准与勘误·Construction Calibration and Corrections.md
        │   ├── 全书复核与边界固化·Whole-Book Review and Boundary Freeze.md
        │   ├── 未来工作与新对话任务书·Future Work and New-Session Brief.md ← 后续研究规格，非成果证书
        │   ├── 专著·Treatise/                         ← 七份正文
        │   └── 验证·Verification/                     ← 八个程序与八份日志
        └── 迭代与递推·Iteration and Recurrence/
            └── 测绘·Survey.md
```

## 工作规范 · Working Rules

1. 文件夹与文件采用“中文·English”双语命名；每个文档含中文、英文两个完整版本，中文在前；
2. 小分支文档置于所属大分支文件夹内；C 系列可以各有一个档案文件夹，只放测绘、简要说明与书目，不再细分小分支或重写基础教程；
3. 引用纪律：定理标明作者、年份、模型与假设；边界声明必须附出处；
4. 证据分层：一般证明、本地有限计算、外部有限求解、预印本主张和开放状态不得互相替代；
5. 术语以章程附录中英对照为准；章程修订须记录版本号与理由；
6. 历史测绘与轮次日志保留其快照日期；当前状态以章程、登记册和最终复核记录为准。

## 相关链接 · Links

- [章程·Charter](./初等数学补完计划·Elementary%20Mathematics%20Completion%20Project/章程·Charter.md)
- [封闭分支登记册·Registry of Closed Branches](./初等数学补完计划·Elementary%20Mathematics%20Completion%20Project/封闭分支登记册·Registry%20of%20Closed%20Branches.md)
- [交接文档·Handover Document](./初等数学补完计划·Elementary%20Mathematics%20Completion%20Project/交接文档·Handover%20Document.md)
- [B1 全书复核与边界固化·Whole-Book Review and Boundary Freeze](./初等数学补完计划·Elementary%20Mathematics%20Completion%20Project/分支·Branches/组合对策论·Combinatorial%20Game%20Theory/全书复核与边界固化·Whole-Book%20Review%20and%20Boundary%20Freeze.md)
- [B1 未来工作与新对话任务书·Future Work and New-Session Brief](./初等数学补完计划·Elementary%20Mathematics%20Completion%20Project/分支·Branches/组合对策论·Combinatorial%20Game%20Theory/未来工作与新对话任务书·Future%20Work%20and%20New-Session%20Brief.md)
- [B1 历史测绘·Historical Survey](./初等数学补完计划·Elementary%20Mathematics%20Completion%20Project/分支·Branches/组合对策论·Combinatorial%20Game%20Theory/测绘·Survey.md)
- [B2 测绘·Survey](./初等数学补完计划·Elementary%20Mathematics%20Completion%20Project/分支·Branches/迭代与递推·Iteration%20and%20Recurrence/测绘·Survey.md)
