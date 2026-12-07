# 第六轮交付说明·Round 6 Delivery Guide

## 中文版

### 1. 成果与范围

**正式名称**：一致有界最长对局秩的 LIA 可定义无偏博弈之秩与 Grundy 值完整一阶理论  
**英文名称**：Full First-Order Theory of Rank and Grundy Values for LIA-Definable Impartial Games with Uniformly Bounded Longest-Play Rank  
**内部代号**：`L3-A-RG`

本包是该方向的最终研究交付，不是整个“初等数学补完计划”或 B1 分支的总压缩包。研究结论是：在固定对象语言和一致有界最长对局秩承诺类上，累积秩层、精确秩层和 Grundy 值层均可由有限 LIA 公式定义；覆盖成功后，全局秩与 Grundy 关系、胜负关系及任意对象一阶句均可翻译到纯 Presburger 算术。已知上界模式给出判定程序；未知上界模式只在承诺类存在性保证下停机。

最终数学与证据状态：

- `UBR_RG_SCOPED_L3_PASS`：严格限定范围的局部 L3；
- `R4_REFERENCE_IMPLEMENTATION_PASS`；
- `R4_REAL_BACKEND_REGRESSION_PASS`；
- `R5_THEOREM_AUDIT_PASS`；
- `R5_IMPLEMENTATION_AUDIT_PASS`；
- `R5_TARGETED_ADVERSARIAL_PASS`；
- `R5_CLEAN_REPRODUCTION_PASS`；
- `PAPER_ORIGINALITY_NOT_ESTABLISHED`；
- `PAPER_Q3_PLUS_STANDALONE_NOT_SUPPORTED`。

第五轮留下的是“数学闭合成立，但独立三区以上论文定位未获支持”的分离裁决。本交付不把它改写为外部同行评审、学界优先权、完备承诺识别、复杂度保证或 L3-A 整体闭合。

### 2. 阅读顺序

包内路径全部为短 ASCII 路径：

1. `START_HERE.md`：本说明；
2. `docs/D00.md`：形式规格与候选定理；
3. `docs/D01.md`：第一轮文献与形式化审计；
4. `docs/D02.md`：第二轮完整证明与敌对复核；
5. `docs/D03.md`：第三轮独立复核与局部 L3 闭合裁决；
6. `docs/D04.md`：第四轮参考实现与可复现验证；
7. `docs/D05.md`：第五轮终审计与论文定位；
8. `verify/`：判定器、独立终审器、回归日志、清洁复现摘要及历史完整性证据；
9. `MANIFEST.json`：每个短路径与完整原始相对路径的一一映射，以及字节数和 SHA-256；
10. `RESTORE.py`：可选的完整原名恢复器。

建议先读 `D03` 的主定理与范围，再读 `D04` 的实现证据和 `D05` 的终审、查新及论文定位；需要逐项证明时回到 `D00—D02`。

### 3. 短路径与原名恢复

直接阅读时不需要恢复，短路径文件的内容与原始文件逐字节相同。若要运行依赖原始文件名的第四、第五轮程序，请在解压后的 `UBR_RG` 目录执行：

```bash
python3 RESTORE.py --output restored
```

Windows 也可使用：

```bat
py RESTORE.py --output restored
```

恢复器只使用 Python 标准库。它在写入前检查包内文件的字节数和 SHA-256，在写入后再次核验；若目标位置已有不同内容，会停止而不是覆盖。建议选择 `D:\RG`、`\tmp\RG` 之类的短输出根目录，避免恢复完整中文名后再次触及系统的路径长度限制。

`MANIFEST.json` 不自列散列，以避免清单自指；压缩包、清单及实际解压核验的最终结果由包外《第六轮交付核验与交接回执》登记。

### 4. 复现入口

恢复原名的目录结构后，进入本方向的 `验证·Verification` 子目录。第四轮与第五轮程序的实测环境均为 Python 3.12.12、Z3 5.5.0；其他版本不自动继承该实测结论。

```bash
python3 -m pip install z3-solver
python3 "一致有界秩与Grundy值完整理论判定器·Bounded-Rank Grundy Full-Theory Decider.txt" --quick-test
python3 "一致有界秩与Grundy值完整理论判定器·Bounded-Rank Grundy Full-Theory Decider.txt" --self-test
python3 "第五轮独立终审计器·Round 5 Independent Final Auditor.txt" --output "第五轮独立终审计记录·Round 5 Independent Final Audit Log.json"
```

第五轮终审器在载入第四轮源码前核验冻结散列。若重新生成同名日志，建议先另存既有日志，以保留交付时的原始证据文件。

### 5. 证据边界与停止条件

第四轮 1,594 项完整回归、第五轮 35 项定点终审、有限图语义预言机和清洁复现增强的是实现可靠性，不替代第二、第三轮的一般数学证明。后端未决、超时、异常和搜索截断均不是布尔答案。

本方向在第六轮交付核验通过后停止，不自动开始第七轮。若未来追求独立论文，需要另立任务并增加实质性新结果，而不是重命名或重新包装本成果。

## English Version

### 1. Result and Scope

This is the final research package for **Full First-Order Theory of Rank and Grundy Values for LIA-Definable Impartial Games with Uniformly Bounded Longest-Play Rank** (`L3-A-RG`). It is not a package of the entire Elementary Mathematics Completion Project or the whole B1 branch.

Within the fixed object language and the uniformly bounded longest-play-rank promise class, finite LIA formulas define the cumulative rank layers, exact rank layers and Grundy layers. After coverage succeeds, the global rank and Grundy relations, the outcome relations and arbitrary object first-order sentences are translated into pure Presburger arithmetic. Known-bound mode is a decision procedure; unknown-bound mode terminates under the existence promise, not as a general promise recogniser.

The final status remains `UBR_RG_SCOPED_L3_PASS`, together with the implementation, reproducibility and Round 5 audit passes listed above. Paper originality is not established, and the present form does not support a strong standalone Q3-or-better publication claim. No external refereeing, priority, complexity guarantee, or closure of L3-A as a whole is implied.

### 2. Package Layout and Restoration

All archive entry paths are short ASCII paths. Read `START_HERE.md` first, followed by `docs/D00.md` through `docs/D05.md`; executable sources and evidence are under `verify/`. `MANIFEST.json` maps every short entry to its full original relative path and records its byte length and SHA-256.

Direct reading needs no restoration. To run programs that depend on the original filenames, execute from the extracted `UBR_RG` directory:

```bash
python3 RESTORE.py --output restored
```

The standard-library-only restorer verifies every payload before and after writing, and refuses to overwrite different existing content. Use a short output root to avoid recreating excessive full-path lengths. The manifest excludes its own hash to avoid self-reference; the external delivery receipt records the package hash, manifest hash and actual extraction results.

### 3. Reproduction and Stop Condition

After restoration, enter the direction's original `验证·Verification` directory and use the commands listed in the Chinese section. The measured environment was Python 3.12.12 with Z3 5.5.0. Regression and finite-oracle evidence do not replace the general proofs in Rounds 2 and 3, and backend unknowns or failures never become Boolean guesses.

Once the Round 6 delivery checks recorded in the external receipt pass, this direction stops. No seventh round or paper project starts automatically.
