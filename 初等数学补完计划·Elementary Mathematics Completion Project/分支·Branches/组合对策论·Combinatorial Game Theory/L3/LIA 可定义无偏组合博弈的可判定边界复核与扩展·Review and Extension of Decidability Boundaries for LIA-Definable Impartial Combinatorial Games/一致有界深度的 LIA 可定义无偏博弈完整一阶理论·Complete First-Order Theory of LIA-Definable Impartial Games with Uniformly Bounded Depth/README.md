# 短路径修复版交付清单与闭合登记·Short-Path Repair Delivery Manifest and Closure Register

## 中文版

### 0. 完成裁决

- **正式方向**：一致有界深度的 LIA 可定义无偏博弈完整一阶理论。
- **打包日**：2026-12-05。
- **完成状态**：`UBD_DIRECTION_SCOPED_COMPLETE`。
- **完成理由**：最初“形成一定高度论文，或补上可补足的局部 L3”的二选一目标，已经由局部 L3 及其后续语言扩张完成。
- **论文状态**：`PAPER_ORIGINALITY_NOT_ESTABLISHED`，不作为已完成目标冒充登记。
- **后续动作**：打包并停止，不自动开始第六轮。

这里的完成只针对本方向明确绑定的对象、语言、承诺类和证据，不表示 L3-A 整体、B1 整支或组合对策论整体完成。


### 短路径修复说明

- **修复状态**：`SHORT_PATH_REPAIR_PASS`。
- **原包 SHA-256**：`0c72605101b422c22205030f70a5612dddf05632aa6c3aa199dc8018ef2a1cb0`；原包保留，不覆盖。
- **短根目录**：`Bounded_Depth_Games`；包内路径全部使用 ASCII，含根目录的最长路径不超过 45 字节。
- **内容边界**：12 份研究文档、程序和既有日志逐字节保留；仅本清单更新路径、复现命令并追加原名映射。数学状态、证明范围和论文状态均未改变。
- **最终复现**：在短根目录执行 `python3 "code/R5_optimal_move.txt" --self-test`，与 `logs/R5.txt` 比较。

### 1. 正式内容

| 部分 | 正式内容 | 状态 |
|---|---|---|
| 第一轮 | 文献与形式化审计；固定正常形式、终止性和一致有界胜负深度边界 | 完成 |
| 第二轮 | 胜负逐层刻画、覆盖充要条件、任意一阶句翻译、两种上界算法 | `UBD_SCOPED_L3_PASS` |
| 第三轮 | 一般 AST 参考判定器、A0—A9、后端纪律和独立复跑 | 73／73 通过 |
| 第四轮 | 精确深度层、奇偶胜负刻画、完整深度关系翻译 | `UBD_DEPTH_SCOPED_L3_PASS` |
| 第五轮 | 最优迁移、最快取胜、最长拖延、最优路径及完整一阶理论 | `UBD_OPTIMAL_MOVE_SCOPED_L3_PASS` |

最终语言覆盖任意 LIA 项、任意量词交错、胜负原子、深度原子、最优迁移原子，以及指定的 \(C,E,M\) 定义性扩张原子。最优路径定理属于元数学结论；对象语言只支持固定有限路径的逐边展开，不包含任意策略量化或传递闭包。

### 2. 证据等级与不变边界

1. 第二、四、五轮的一般定理由数学证明支持，有限回归不替代证明；
2. 第三至五轮程序是同一参考实现的逐轮扩张，不冒充外部独立审稿或第二个数学证明；
3. 最终累计回归为 160／160，通过 223 次真实 Z3 查询，其中 133 次 `unsat`、90 次 `sat`；
4. 人工后端故障验证 `unknown`、异常和搜索上限均不会泄漏为布尔答案；
5. A3、A6、A9 等困难样例始终保留，没有删除或改写；
6. 包内不授予一般终止性、承诺识别、复杂度分类、无一致上界完整理论、misère、有偏博弈、Grundy 值或 L4；
7. 既有固定有限减法集游戏方向不包含在本 ZIP 内，其正式包和历史文件不被修改。

### 3. 复现入口

最终参考程序为：

`code/R5_optimal_move.txt`

在包含该目录的方向根目录执行：

```sh
python3 "code/R5_optimal_move.txt" --self-test
```

依赖为 Python 3.10+ 和 `z3-solver`；实测 Z3 版本为 5.4.2。输出是第三至五轮累计完整回归。对应保存日志为：

`logs/R5.txt`

程序不需要原工作目录中的其他源码文件。打包验收还会从实际解压目录重新执行该入口，并与包内日志逐字节比较。

### 4. 文件清单与 SHA-256

下表列出 12 份研究内容文件；加上本清单，ZIP 共含 13 份文件。

| 相对路径 | 字节数 | SHA-256 |
|---|---:|---|
| `docs/specification.md` | 38,712 | `dabfc0e9af4dfeb77c18be14d6da09f98c308671a744d4939b3587d970cb4c83` |
| `docs/R01_audit.md` | 31,013 | `9c327b4e9af1bed7718e92271cdff58d70db5041cbfb91c5f5a44ad7bc6eed9c` |
| `docs/R02_proofs.md` | 60,344 | `1cb76d65f1655d63652830fbcb2dbccaed293225ef06a663e73cc99b3eabd1f4` |
| `docs/R03_verification.md` | 26,501 | `983c069e7df04e10c59c585248c3b7066e26c43a00c23c0b6851cc6420769ec3` |
| `docs/R04_depth.md` | 39,118 | `4554e298b616b6edba64c5d3a87538fb0b1eda424156225f98b7bfd3143e5219` |
| `docs/R05_optimal_moves.md` | 37,074 | `441606e931b7286210722b45defb350ec26160438e1c80b8b9a8a7c7a42f388a` |
| `code/R3_full_theory.txt` | 43,773 | `9b3b630dfd5e585d47fa07a0db9775fe8b544cf516dbe0faaa6b3ce0b654abff` |
| `code/R4_depth.txt` | 55,582 | `ad6f61daa7115c708dbf55a7ddf62b3fdc98ba3ee67128d625e4c697c35333db` |
| `code/R5_optimal_move.txt` | 65,407 | `4f7951d753a11064f4e8bfe4c0c9e88111458d3ccd186f9398514626a36c019b` |
| `logs/R3.txt` | 33,230 | `8d38219645c8fbb76b8bc7d310ff340ed8bc82d6348eb09f9eb1827dc53ffb66` |
| `logs/R4.txt` | 58,904 | `9350fdb4715901fd87b1a94514586d0bec96170f61a2e0b63b4e2d81e4147d86` |
| `logs/R5.txt` | 84,602 | `365eb926c34e61b0081ce04776e7b3ddfd3284415ab9c5e9a8e3f8221fdbda08` |

### 5. 最终登记

本方向以**严格限定的局部 L3 完成**收束：胜负理论、深度关系和最优迁移关系均可在同一承诺类上归约到纯 Presburger 算术。打包不再添加新定理，不改变历史状态，也不继续无目标地增加轮数。

## English Version

### 0. Completion Decision

- **Formal direction**: the complete first-order theory of LIA-definable impartial games with uniformly bounded depth.
- **Packaging date**: 5 December 2026.
- **Completion status**: `UBD_DIRECTION_SCOPED_COMPLETE`.
- **Reason for completion**: the original alternative goal—either a substantial paper or a completable local L3 component—has been met through local L3 and its subsequent language expansions.
- **Paper status**: `PAPER_ORIGINALITY_NOT_ESTABLISHED`; this is not misrepresented as an achieved objective.
- **Next action**: package and stop, without automatically starting Round 6.

Completion applies only to this direction's explicitly bound object, language, promise class, and evidence. It does not mean that all of L3-A, branch B1, or combinatorial game theory as a whole is complete.


### Short-Path Repair Note

- **Repair status**: `SHORT_PATH_REPAIR_PASS`.
- **Original archive SHA-256**: `0c72605101b422c22205030f70a5612dddf05632aa6c3aa199dc8018ef2a1cb0`; the original archive is retained and not overwritten.
- **Short root**: `Bounded_Depth_Games`; every archive path is ASCII, and the longest root-inclusive path is at most 45 bytes.
- **Content boundary**: all twelve research documents, programs, and existing logs are byte-preserved. Only this manifest updates paths and reproduction commands and appends the original-name mapping. Mathematical status, proof scope, and paper status are unchanged.
- **Final reproduction**: from the short root, run `python3 "code/R5_optimal_move.txt" --self-test` and compare with `logs/R5.txt`.

### 1. Formal Contents

| Component | Formal content | Status |
|---|---|---|
| Round 1 | literature and formalization audit; normal form, termination, and uniformly bounded win/loss depth boundaries | complete |
| Round 2 | layer-wise outcome characterisation, coverage criterion, arbitrary first-order translation, and two bound modes | `UBD_SCOPED_L3_PASS` |
| Round 3 | general-AST reference decider, A0—A9, backend discipline, and standalone reproduction | 73 of 73 passed |
| Round 4 | exact-depth layers, parity characterisation of outcomes, and full depth-relation translation | `UBD_DEPTH_SCOPED_L3_PASS` |
| Round 5 | optimal moves, fastest wins, slowest losses, optimal paths, and the full first-order theory | `UBD_OPTIMAL_MOVE_SCOPED_L3_PASS` |

The final language covers arbitrary LIA terms, arbitrary quantifier alternation, outcome atoms, depth atoms, optimal-move atoms, and the specified \(C,E,M\) definitional-expansion atoms. The optimal-path theorem is metamathematical; the object language supports edge-by-edge unrolling of fixed finite paths, not arbitrary strategy quantification or transitive closure.

### 2. Evidence Levels and Invariant Boundaries

1. the general theorems in Rounds 2, 4, and 5 are supported by mathematical proofs, not finite regressions;
2. the Round 3—5 programs are successive extensions of one reference implementation, not external independent review or a second mathematical proof;
3. the final cumulative regression is 160 of 160, with 223 real Z3 queries: 133 `unsat` and 90 `sat`;
4. artificial backend failures verify that `unknown`, exceptions, and search caps never leak into Boolean answers;
5. difficult examples A3, A6, and A9 remain present without deletion or rewriting;
6. the package grants neither general termination, promise recognition, complexity classification, a full theory without uniform bounds, misère, partisan games, Grundy values, nor L4; and
7. the earlier fixed finite subtraction-game direction is not included in this ZIP, and its formal package and historical files are not modified.

### 3. Reproduction Entry Point

The final reference program is:

`code/R5_optimal_move.txt`

From the direction root containing that directory, run:

```sh
python3 "code/R5_optimal_move.txt" --self-test
```

Dependencies are Python 3.10+ and `z3-solver`; the tested Z3 version is 5.4.2. The output is the complete cumulative Round 3—5 regression. The corresponding saved log is:

`logs/R5.txt`

The program needs no other source file from the original working directory. Package acceptance executes this entry point from the actual extracted directory and compares its output byte-for-byte with the packaged log.

### 4. File Inventory and SHA-256

The table lists the 12 research-content files; including this manifest, the ZIP contains 13 files.

| Relative path | Bytes | SHA-256 |
|---|---:|---|
| `docs/specification.md` | 38,712 | `dabfc0e9af4dfeb77c18be14d6da09f98c308671a744d4939b3587d970cb4c83` |
| `docs/R01_audit.md` | 31,013 | `9c327b4e9af1bed7718e92271cdff58d70db5041cbfb91c5f5a44ad7bc6eed9c` |
| `docs/R02_proofs.md` | 60,344 | `1cb76d65f1655d63652830fbcb2dbccaed293225ef06a663e73cc99b3eabd1f4` |
| `docs/R03_verification.md` | 26,501 | `983c069e7df04e10c59c585248c3b7066e26c43a00c23c0b6851cc6420769ec3` |
| `docs/R04_depth.md` | 39,118 | `4554e298b616b6edba64c5d3a87538fb0b1eda424156225f98b7bfd3143e5219` |
| `docs/R05_optimal_moves.md` | 37,074 | `441606e931b7286210722b45defb350ec26160438e1c80b8b9a8a7c7a42f388a` |
| `code/R3_full_theory.txt` | 43,773 | `9b3b630dfd5e585d47fa07a0db9775fe8b544cf516dbe0faaa6b3ce0b654abff` |
| `code/R4_depth.txt` | 55,582 | `ad6f61daa7115c708dbf55a7ddf62b3fdc98ba3ee67128d625e4c697c35333db` |
| `code/R5_optimal_move.txt` | 65,407 | `4f7951d753a11064f4e8bfe4c0c9e88111458d3ccd186f9398514626a36c019b` |
| `logs/R3.txt` | 33,230 | `8d38219645c8fbb76b8bc7d310ff340ed8bc82d6348eb09f9eb1827dc53ffb66` |
| `logs/R4.txt` | 58,904 | `9350fdb4715901fd87b1a94514586d0bec96170f61a2e0b63b4e2d81e4147d86` |
| `logs/R5.txt` | 84,602 | `365eb926c34e61b0081ce04776e7b3ddfd3284415ab9c5e9a8e3f8221fdbda08` |

### 5. Final Registration

This direction closes as **strictly scoped local L3 complete**: outcome theory, the depth relation, and the optimal-move relation all reduce to pure Presburger arithmetic over the same promise class. Packaging adds no new theorem, rewrites no historical status, and does not continue increasing the round count without a new objective.


## 原路径到短路径完整映射 / Complete Original-to-Short Path Mapping

原包根目录为 `一致有界深度的LIA可定义无偏博弈完整一阶理论·Complete First-Order Theory of LIA-Definable Impartial Games with Uniformly Bounded Depth`，本修复版根目录为 `Bounded_Depth_Games`。下表路径均相对于相应根目录。前 12 项内容逐字节不变；最后一项是原清单，其摘要仅用于识别原包，本修复版 `README.md` 因本说明和路径更新而改变。

The original root is `一致有界深度的LIA可定义无偏博弈完整一阶理论·Complete First-Order Theory of LIA-Definable Impartial Games with Uniformly Bounded Depth`; this repair uses `Bounded_Depth_Games`. Paths below are relative to their respective roots. The first twelve payloads are byte-identical. The last row is the original manifest; its digest identifies the original package, while this repair's `README.md` differs because of this note and the path updates.

| 原包相对路径 / Original relative path | 短路径 / Short path | 原字节数 / Original bytes | 原内容 SHA-256 / Original-content SHA-256 |
|---|---|---:|---|
| `形式规格与候选定理·Formal Specification and Candidate Theorems.md` | `docs/specification.md` | 38,712 | `dabfc0e9af4dfeb77c18be14d6da09f98c308671a744d4939b3587d970cb4c83` |
| `第一轮文献与形式化审计·Round 1 Literature and Formalization Audit.md` | `docs/R01_audit.md` | 31,013 | `9c327b4e9af1bed7718e92271cdff58d70db5041cbfb91c5f5a44ad7bc6eed9c` |
| `第二轮完整证明、敌对复核与闭合裁决·Round 2 Complete Proofs, Adversarial Review, and Closure Decision.md` | `docs/R02_proofs.md` | 60,344 | `1cb76d65f1655d63652830fbcb2dbccaed293225ef06a663e73cc99b3eabd1f4` |
| `第三轮可复现验证与闭合后审计·Round 3 Reproducible Verification and Post-Closure Audit.md` | `docs/R03_verification.md` | 26,501 | `983c069e7df04e10c59c585248c3b7066e26c43a00c23c0b6851cc6420769ec3` |
| `第四轮深度关系扩张、完整证明与可复现验证·Round 4 Depth-Relation Extension, Complete Proofs, and Reproducible Verification.md` | `docs/R04_depth.md` | 39,118 | `4554e298b616b6edba64c5d3a87538fb0b1eda424156225f98b7bfd3143e5219` |
| `第五轮最优迁移关系、完整证明与可复现验证·Round 5 Optimal-Move Relation, Complete Proofs, and Reproducible Verification.md` | `docs/R05_optimal_moves.md` | 37,074 | `441606e931b7286210722b45defb350ec26160438e1c80b8b9a8a7c7a42f388a` |
| `验证·Verification/一致有界深度博弈完整理论判定器·Bounded-Depth Full-Theory Decider.txt` | `code/R3_full_theory.txt` | 43,773 | `9b3b630dfd5e585d47fa07a0db9775fe8b544cf516dbe0faaa6b3ce0b654abff` |
| `验证·Verification/一致有界深度博弈深度关系判定器·Bounded-Depth Relation Decider.txt` | `code/R4_depth.txt` | 55,582 | `ad6f61daa7115c708dbf55a7ddf62b3fdc98ba3ee67128d625e4c697c35333db` |
| `验证·Verification/一致有界深度博弈最优迁移判定器·Bounded-Depth Optimal-Move Decider.txt` | `code/R5_optimal_move.txt` | 65,407 | `4f7951d753a11064f4e8bfe4c0c9e88111458d3ccd186f9398514626a36c019b` |
| `验证·Verification/第三轮回归记录·Round 3 Regression Log.txt` | `logs/R3.txt` | 33,230 | `8d38219645c8fbb76b8bc7d310ff340ed8bc82d6348eb09f9eb1827dc53ffb66` |
| `验证·Verification/第四轮深度关系回归记录·Round 4 Depth Relation Regression Log.txt` | `logs/R4.txt` | 58,904 | `9350fdb4715901fd87b1a94514586d0bec96170f61a2e0b63b4e2d81e4147d86` |
| `验证·Verification/第五轮最优迁移回归记录·Round 5 Optimal-Move Regression Log.txt` | `logs/R5.txt` | 84,602 | `365eb926c34e61b0081ce04776e7b3ddfd3284415ab9c5e9a8e3f8221fdbda08` |
| `交付清单与闭合登记·Delivery Manifest and Closure Register.md` | `README.md` | 12,567 | `b0266f4306c7f9897d2d3f7517f5c328c1b69d628eb278af3fb0672de93c6326` |
