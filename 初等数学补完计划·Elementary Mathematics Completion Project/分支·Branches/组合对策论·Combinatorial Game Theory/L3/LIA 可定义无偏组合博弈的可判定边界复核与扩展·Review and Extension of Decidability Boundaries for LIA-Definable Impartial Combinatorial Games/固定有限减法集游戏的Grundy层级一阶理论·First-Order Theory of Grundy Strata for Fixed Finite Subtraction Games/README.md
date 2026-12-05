# 固定有限减法集游戏的Grundy层级一阶理论短路径修复版清单

## 中文版

- **正式中文名称**：固定有限减法集游戏的Grundy层级一阶理论
- **正式英文名称**：First-Order Theory of Grundy Strata for Fixed Finite Subtraction Games
- **扩张形式正式名称**：含一元 Grundy 函数符号的固定有限减法集游戏的 Grundy 层级一阶理论
- **归档日期**：2026-12-05
- **内容范围**：第一轮至第十轮的限定逻辑闭合研究文档与验证程序
- **文件数量**：13 份研究 Markdown、6 份原始程序源码、1 份短路径启动器，以及本清单，共 21 份文件


### 短路径修复说明

- **修复状态**：`SHORT_PATH_REPAIR_PASS`。
- **原包 SHA-256**：`d75675eceabecb183bf3efb2d29fb99a971d5639968a3f9b470c19be93878680`；原包保留，不覆盖。
- **路径预算**：包内路径全部使用 ASCII；含短根目录的最长路径不超过 43 字节，单组件亦远低于常见限制。
- **内容边界**：13 份研究 Markdown 和 6 份原始程序源码逐字节保留；仅本清单更新，另新增 `run.py`。启动器的运行时文件名映射不等于修改数学证明或后端状态。

### 1. 命名与历史正文边界

上述正式名称不变；短路径修复版的包内根目录改为 `Grundy_Strata`。`L3-A-S`、`L3-A-S-G` 仅是项目内部的局部路线标识；历史正文中的这些标识及既有裁决代码原样保留，不回写为新的理论名称，也不修改既有数学内容。

六份验证程序改用短文件名，但其归档内容逐字节不变。R7—R10 原源码按历史长文件名加载依赖，因此新增根目录 `run.py`：它只在 Python 读取源码时把六个历史程序文件名字面量映射为短文件名，不改动归档源码，也不改动翻译、求解或真值判定表达式。R7—R10 应通过该启动器运行；程序文件名属于技术兼容标识，不作为理论的正式命名。

### 2. 数学状态

基础对象与含一元 Grundy 函数符号的扩张均已获得项目内限定闭合裁决：`L3_A_S_RESTRICTED_CLOSURE_PASS` 与 `L3_A_S_G_RESTRICTED_CLOSURE_PASS`。这不表示 L3-A 整体或 B1 整体已经闭合，不表示完成 Lean 形式化，也不构成三区以上独立论文成果。第十轮保留一个真实首次 `unknown` 及其声明后备，未将其隐去。

### 3. 复现入口

解压后进入本根目录。第十轮完整复核和示例查询命令为：

```bash
python3 run.py --self-test
python3 run.py --ruleset 1,3
```

依赖为 Python 3.12、`code/` 中短文件名 R7／R8／R9 原始程序、`z3-solver 5.4.2.0` 与 `cvc5 1.4.2`。启动器也支持 `python3 run.py --round 8 --self-test` 等 R7—R9 入口。有限回归不是全称证明，求解器状态不得被改写为布尔猜测。

### 4. 原始文件、归档路径与 SHA-256

下表“原始相对路径”对应原长路径包根目录下的路径，“包内相对路径”对应本修复版短根目录下的路径。19 份研究文档与原始程序的摘要均针对逐字节保留的内容；本清单仅更新交付路径和复现说明。

| 原始相对路径 | 包内相对路径 | SHA-256 |
|---|---|---|
| `L3-A-S完整证明·Complete Proofs.md` | `docs/complete_proofs.md` | `e8fb6533b950f980efdc8c58f1acd679576d83eed97fb7bc9f9a83beec6078a0` |
| `候选片段与定理·Candidate Fragments and Theorems.md` | `docs/candidate_theorems.md` | `cee24ad36213be3126a92a7f7a8754895f692c2ccc74f888eccb936fc97e6453` |
| `敌对复核·Adversarial Review.md` | `docs/adversarial_review.md` | `22c9013d858bf8e2232b69894eccf9d2c7b31388791dbfa4164019c1747500f4` |
| `文献与形式化审计·Literature and Formalization Audit.md` | `docs/literature_audit.md` | `92b9bf391c38f9da029616ec072613171389f75779c876db1fc5bf35677021a0` |
| `第七轮一阶公式翻译器·Round 7 First-Order Formula Translator.md` | `docs/R07_translator.md` | `49e4969943856e212a6d6cd77a7fe8f5da72fd53df2d78f067510c7f0b357544` |
| `第三轮验证与最终登记·Round 3 Verification and Final Registration.md` | `docs/R03_verification.md` | `338604a8636bb222088346541691b2114945ab52a5b3e3f2476ce5e4fe715b89` |
| `第九轮双后端交叉验证·Round 9 Dual-Backend Cross-Validation.md` | `docs/R09_cross_validation.md` | `e72ff803f3f848d7512b8b3f83c29076477f339b00ce7068df8c213b4203d550` |
| `第二轮敌对复核与闭合裁决·Round 2 Adversarial Review and Closure Decision.md` | `docs/R02_review.md` | `7150b2fe39d3521ab97ba4c71c2aebce7bc6b63d19d929d9e14b2908014535c1` |
| `第五轮全链路复核与交接·Round 5 End-to-End Audit and Handoff.md` | `docs/R05_handoff.md` | `79c41198d250c224baa611f1de6b42b4743cd0d56a2dc79ad9a6abe2f2e34666` |
| `第八轮求解器接入与真值判定·Round 8 Solver Integration and Truth Decision.md` | `docs/R08_solver.md` | `0c7c8892dfb4f55846fea8089d21303b21c8b63f77fdb0408b80462bbaf9f830` |
| `第六轮嵌套项复现补档·Round 6 Nested-Term Reproduction Supplement.md` | `docs/R06_nested_terms.md` | `f294f48035fa670b1b880a9228c05cf748fe09c5ab8eef4985f1ecd546a36609` |
| `第十轮独立翻译复核·Round 10 Independent Translation Audit.md` | `docs/R10_independent_audit.md` | `142ac199e106bcc3e47018bcb25fdedc51c1f27fe9385a70add31512d67ff7a0` |
| `第四轮Grundy函数符号扩张·Round 4 Grundy Function-Symbol Extension.md` | `docs/R04_Grundy_extension.md` | `9e3c99c6154b51407100e21d9d33c2b2dd2141a27b908eee06ada5a0d6c2a6e2` |
| `验证·Verification/L3-A-S-G一阶翻译器·First-Order Translator.txt` | `code/R7_translator.txt` | `f45b66ead01d35fce12d0172e7c7f4a894df7dff65c4a661a3394dc0cc749194` |
| `验证·Verification/L3-A-S-G双后端交叉验证器·Dual-Backend Cross-Validator.txt` | `code/R9_cross_validator.txt` | `56803b4665de9f68db7e2e87c624cf221bc10d1e4207d84414ff7a0befaa7a92` |
| `验证·Verification/L3-A-S-G嵌套项验证器·Nested-Term Verifier.txt` | `code/nested_verifier.txt` | `6f34bf7c94830f5a49289e87db1a896984f4d0069502cc4c94b71c18e7c99c22` |
| `验证·Verification/L3-A-S-G求解器判定器·Solver-Backed Decider.txt` | `code/R8_decider.txt` | `a7994412901d06021e83a0a8c8e3b88eaac3bed0292c04a6bc93fd25b121b432` |
| `验证·Verification/L3-A-S-G独立翻译复核器·Independent-Translation Auditor.txt` | `code/R10_auditor.txt` | `212a411e10a1b62cfd20586d454cbf6479ff18ff5ea8cf5c5f6a5c22e1993ae7` |
| `验证·Verification/L3-A-S有限验证器·Finite Verifier.txt` | `code/finite_verifier.txt` | `c49fd62b0a7fe0ea3ed9438cd8b4909aba3bc787729462aceb9611558f830f5d` |

# Short-Path Repair Manifest for the First-Order Theory of Grundy Strata for Fixed Finite Subtraction Games

## English Version

- **Formal Chinese name**: 固定有限减法集游戏的Grundy层级一阶理论
- **Formal English name**: First-Order Theory of Grundy Strata for Fixed Finite Subtraction Games
- **Formal name of the extension**: first-order theory of Grundy strata for fixed finite subtraction games with a unary Grundy function symbol
- **Archive date**: 2026-12-05
- **Scope**: restricted logical-closure research documents and verification programs from Rounds 1–10
- **File count**: thirteen research Markdown files, six original program sources, one short-path launcher, and this manifest, twenty-one files in total


### Short-path repair note

- **Repair status**: `SHORT_PATH_REPAIR_PASS`.
- **Original archive SHA-256**: `d75675eceabecb183bf3efb2d29fb99a971d5639968a3f9b470c19be93878680`; the original archive is retained and not overwritten.
- **Path budget**: every archive path is ASCII; including the short root, the longest path is at most 43 bytes, and every component is far below common limits.
- **Content boundary**: the thirteen research Markdown files and six original program sources are byte-preserved. Only this manifest is updated, and `run.py` is added. Runtime filename mapping changes neither the mathematical proofs nor backend statuses.

### 1. Naming and historical-text boundary

The formal names above are unchanged; the archive root in this short-path repair is `Grundy_Strata`. `L3-A-S` and `L3-A-S-G` are only project-internal route identifiers. Their occurrences in historical bodies and existing verdict codes remain unchanged; no historical mathematical content is retroactively rewritten.

The six verification programs now use short filenames, while their archived bytes remain unchanged. Because the original R7–R10 sources load dependencies by historical long filenames, the root `run.py` launcher maps only the six historical program filename literals to short names as Python reads each source. It edits neither the archived sources nor translation, solver, or truth-decision expressions. Run R7–R10 through this launcher. Program filenames are technical compatibility identifiers, not formal names of the theory.

### 2. Mathematical status

Both the base object and its extension by a unary Grundy function symbol have project-internal restricted-closure verdicts: `L3_A_S_RESTRICTED_CLOSURE_PASS` and `L3_A_S_G_RESTRICTED_CLOSURE_PASS`. This closes neither L3-A as a whole nor B1 as a whole, supplies no Lean formalization, and does not constitute a standalone Q3-or-better paper. Round 10 retains one genuine initial `unknown` and its declared fallback without concealment.

### 3. Reproduction entry point

After extraction, enter this root directory. The complete Round 10 review and example query are run with:

```bash
python3 run.py --self-test
python3 run.py --ruleset 1,3
```

Dependencies are Python 3.12, the original short-named R7/R8/R9 programs in `code/`, `z3-solver 5.4.2.0`, and `cvc5 1.4.2`. The launcher also accepts earlier entry points such as `python3 run.py --round 8 --self-test`. Finite regression is not a universal proof, and solver statuses must never be converted into Boolean guesses.

### 4. Original files, archive paths, and SHA-256

In the tables, “Original relative path” is relative to the original long-path archive root, and “Archive-relative path” is relative to this repair's short root. Every digest for the 19 research documents and original programs concerns byte-preserved content; this manifest updates only delivery paths and reproduction instructions.

| Original relative path | Archive-relative path | SHA-256 |
|---|---|---|
| `L3-A-S完整证明·Complete Proofs.md` | `docs/complete_proofs.md` | `e8fb6533b950f980efdc8c58f1acd679576d83eed97fb7bc9f9a83beec6078a0` |
| `候选片段与定理·Candidate Fragments and Theorems.md` | `docs/candidate_theorems.md` | `cee24ad36213be3126a92a7f7a8754895f692c2ccc74f888eccb936fc97e6453` |
| `敌对复核·Adversarial Review.md` | `docs/adversarial_review.md` | `22c9013d858bf8e2232b69894eccf9d2c7b31388791dbfa4164019c1747500f4` |
| `文献与形式化审计·Literature and Formalization Audit.md` | `docs/literature_audit.md` | `92b9bf391c38f9da029616ec072613171389f75779c876db1fc5bf35677021a0` |
| `第七轮一阶公式翻译器·Round 7 First-Order Formula Translator.md` | `docs/R07_translator.md` | `49e4969943856e212a6d6cd77a7fe8f5da72fd53df2d78f067510c7f0b357544` |
| `第三轮验证与最终登记·Round 3 Verification and Final Registration.md` | `docs/R03_verification.md` | `338604a8636bb222088346541691b2114945ab52a5b3e3f2476ce5e4fe715b89` |
| `第九轮双后端交叉验证·Round 9 Dual-Backend Cross-Validation.md` | `docs/R09_cross_validation.md` | `e72ff803f3f848d7512b8b3f83c29076477f339b00ce7068df8c213b4203d550` |
| `第二轮敌对复核与闭合裁决·Round 2 Adversarial Review and Closure Decision.md` | `docs/R02_review.md` | `7150b2fe39d3521ab97ba4c71c2aebce7bc6b63d19d929d9e14b2908014535c1` |
| `第五轮全链路复核与交接·Round 5 End-to-End Audit and Handoff.md` | `docs/R05_handoff.md` | `79c41198d250c224baa611f1de6b42b4743cd0d56a2dc79ad9a6abe2f2e34666` |
| `第八轮求解器接入与真值判定·Round 8 Solver Integration and Truth Decision.md` | `docs/R08_solver.md` | `0c7c8892dfb4f55846fea8089d21303b21c8b63f77fdb0408b80462bbaf9f830` |
| `第六轮嵌套项复现补档·Round 6 Nested-Term Reproduction Supplement.md` | `docs/R06_nested_terms.md` | `f294f48035fa670b1b880a9228c05cf748fe09c5ab8eef4985f1ecd546a36609` |
| `第十轮独立翻译复核·Round 10 Independent Translation Audit.md` | `docs/R10_independent_audit.md` | `142ac199e106bcc3e47018bcb25fdedc51c1f27fe9385a70add31512d67ff7a0` |
| `第四轮Grundy函数符号扩张·Round 4 Grundy Function-Symbol Extension.md` | `docs/R04_Grundy_extension.md` | `9e3c99c6154b51407100e21d9d33c2b2dd2141a27b908eee06ada5a0d6c2a6e2` |
| `验证·Verification/L3-A-S-G一阶翻译器·First-Order Translator.txt` | `code/R7_translator.txt` | `f45b66ead01d35fce12d0172e7c7f4a894df7dff65c4a661a3394dc0cc749194` |
| `验证·Verification/L3-A-S-G双后端交叉验证器·Dual-Backend Cross-Validator.txt` | `code/R9_cross_validator.txt` | `56803b4665de9f68db7e2e87c624cf221bc10d1e4207d84414ff7a0befaa7a92` |
| `验证·Verification/L3-A-S-G嵌套项验证器·Nested-Term Verifier.txt` | `code/nested_verifier.txt` | `6f34bf7c94830f5a49289e87db1a896984f4d0069502cc4c94b71c18e7c99c22` |
| `验证·Verification/L3-A-S-G求解器判定器·Solver-Backed Decider.txt` | `code/R8_decider.txt` | `a7994412901d06021e83a0a8c8e3b88eaac3bed0292c04a6bc93fd25b121b432` |
| `验证·Verification/L3-A-S-G独立翻译复核器·Independent-Translation Auditor.txt` | `code/R10_auditor.txt` | `212a411e10a1b62cfd20586d454cbf6479ff18ff5ea8cf5c5f6a5c22e1993ae7` |
| `验证·Verification/L3-A-S有限验证器·Finite Verifier.txt` | `code/finite_verifier.txt` | `c49fd62b0a7fe0ea3ed9438cd8b4909aba3bc787729462aceb9611558f830f5d` |


## 原 ZIP 路径完整映射与新增入口 / Complete Original-ZIP Path Mapping and Added Entry Point

原包根目录为 `固定有限减法集游戏的Grundy层级一阶理论·First-Order Theory of Grundy Strata for Fixed Finite Subtraction Games`，本修复版根目录为 `Grundy_Strata`。为消除原工作路径与原 ZIP 归档路径在个别文档上的差异，下表统一按**原 ZIP 根目录下相对路径**列出全部 20 项。前 19 项内容逐字节不变；最后一项是原清单，其摘要仅用于识别原包，本修复版 `README.md` 因路径和复现说明更新而改变。

The original archive root is `固定有限减法集游戏的Grundy层级一阶理论·First-Order Theory of Grundy Strata for Fixed Finite Subtraction Games`; this repair uses `Grundy_Strata`. To remove any ambiguity between original working paths and original ZIP paths, the table lists all twenty entries by their **original ZIP root-relative paths**. The first nineteen payloads are byte-identical. The last row is the original manifest; its digest identifies the original package, while this repair's `README.md` differs because of the path and reproduction updates.

| 原 ZIP 相对路径 / Original ZIP relative path | 短路径 / Short path | 原字节数 / Original bytes | 原内容 SHA-256 / Original-content SHA-256 |
|---|---|---:|---|
| `固定有限减法集游戏的Grundy层级一阶理论完整证明·Complete Proofs for the First-Order Theory of Grundy Strata.md` | `docs/complete_proofs.md` | 34,179 | `e8fb6533b950f980efdc8c58f1acd679576d83eed97fb7bc9f9a83beec6078a0` |
| `候选片段与定理·Candidate Fragments and Theorems.md` | `docs/candidate_theorems.md` | 24,190 | `cee24ad36213be3126a92a7f7a8754895f692c2ccc74f888eccb936fc97e6453` |
| `敌对复核·Adversarial Review.md` | `docs/adversarial_review.md` | 18,548 | `22c9013d858bf8e2232b69894eccf9d2c7b31388791dbfa4164019c1747500f4` |
| `文献与形式化审计·Literature and Formalization Audit.md` | `docs/literature_audit.md` | 24,651 | `92b9bf391c38f9da029616ec072613171389f75779c876db1fc5bf35677021a0` |
| `第二轮敌对复核与闭合裁决·Round 2 Adversarial Review and Closure Decision.md` | `docs/R02_review.md` | 18,981 | `7150b2fe39d3521ab97ba4c71c2aebce7bc6b63d19d929d9e14b2908014535c1` |
| `第三轮验证与最终登记·Round 3 Verification and Final Registration.md` | `docs/R03_verification.md` | 14,590 | `338604a8636bb222088346541691b2114945ab52a5b3e3f2476ce5e4fe715b89` |
| `第四轮Grundy函数符号扩张·Round 4 Grundy Function-Symbol Extension.md` | `docs/R04_Grundy_extension.md` | 23,549 | `9e3c99c6154b51407100e21d9d33c2b2dd2141a27b908eee06ada5a0d6c2a6e2` |
| `第五轮全链路复核与交接·Round 5 End-to-End Audit and Handoff.md` | `docs/R05_handoff.md` | 33,959 | `79c41198d250c224baa611f1de6b42b4743cd0d56a2dc79ad9a6abe2f2e34666` |
| `第六轮嵌套项复现补档·Round 6 Nested-Term Reproduction Supplement.md` | `docs/R06_nested_terms.md` | 23,523 | `f294f48035fa670b1b880a9228c05cf748fe09c5ab8eef4985f1ecd546a36609` |
| `第七轮一阶公式翻译器·Round 7 First-Order Formula Translator.md` | `docs/R07_translator.md` | 25,695 | `49e4969943856e212a6d6cd77a7fe8f5da72fd53df2d78f067510c7f0b357544` |
| `第八轮求解器接入与真值判定·Round 8 Solver Integration and Truth Decision.md` | `docs/R08_solver.md` | 31,585 | `0c7c8892dfb4f55846fea8089d21303b21c8b63f77fdb0408b80462bbaf9f830` |
| `第九轮双后端交叉验证·Round 9 Dual-Backend Cross-Validation.md` | `docs/R09_cross_validation.md` | 29,784 | `e72ff803f3f848d7512b8b3f83c29076477f339b00ce7068df8c213b4203d550` |
| `第十轮独立翻译复核·Round 10 Independent Translation Audit.md` | `docs/R10_independent_audit.md` | 44,386 | `142ac199e106bcc3e47018bcb25fdedc51c1f27fe9385a70add31512d67ff7a0` |
| `验证·Verification/L3-A-S-G一阶翻译器·First-Order Translator.txt` | `code/R7_translator.txt` | 34,833 | `f45b66ead01d35fce12d0172e7c7f4a894df7dff65c4a661a3394dc0cc749194` |
| `验证·Verification/L3-A-S-G求解器判定器·Solver-Backed Decider.txt` | `code/R8_decider.txt` | 25,476 | `a7994412901d06021e83a0a8c8e3b88eaac3bed0292c04a6bc93fd25b121b432` |
| `验证·Verification/L3-A-S-G双后端交叉验证器·Dual-Backend Cross-Validator.txt` | `code/R9_cross_validator.txt` | 24,518 | `56803b4665de9f68db7e2e87c624cf221bc10d1e4207d84414ff7a0befaa7a92` |
| `验证·Verification/L3-A-S-G独立翻译复核器·Independent-Translation Auditor.txt` | `code/R10_auditor.txt` | 35,093 | `212a411e10a1b62cfd20586d454cbf6479ff18ff5ea8cf5c5f6a5c22e1993ae7` |
| `验证·Verification/L3-A-S-G嵌套项验证器·Nested-Term Verifier.txt` | `code/nested_verifier.txt` | 17,686 | `6f34bf7c94830f5a49289e87db1a896984f4d0069502cc4c94b71c18e7c99c22` |
| `验证·Verification/L3-A-S有限验证器·Finite Verifier.txt` | `code/finite_verifier.txt` | 13,884 | `c49fd62b0a7fe0ea3ed9438cd8b4909aba3bc787729462aceb9611558f830f5d` |
| `固定有限减法集游戏的Grundy层级一阶理论打包清单·Formal Package Manifest.md` | `README.md` | 13,779 | `54f58e7b8ed751eedbc03006f8b774614aa7937bf57b6c9bf223231e9350de0c` |

新增启动器 / Added launcher: `run.py`; SHA-256: `0824deca74e3a4ac73a4aaace4fc0ea8119686d4913db6d1d329398da4235e78`。最终复现命令为 `python3 run.py --self-test`。
