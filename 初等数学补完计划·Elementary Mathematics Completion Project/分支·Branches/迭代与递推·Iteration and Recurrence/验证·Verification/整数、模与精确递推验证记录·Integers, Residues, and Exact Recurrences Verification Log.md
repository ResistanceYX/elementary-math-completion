# 整数、模与精确递推验证记录·Integers, Residues, and Exact Recurrences Verification Log

## 中文版

### 0. 验证对象与结论

- **轮次**：B2《迭代与递推》第 4 轮。
- **正文**：[《整数、模与精确递推》](../专著·Treatise/整数、模与精确递推·Integers,%20Residues,%20and%20Exact%20Recurrences.md)。
- **程序**：[《整数、模与精确递推独立验算》](整数、模与精确递推独立验算·Integers,%20Residues,%20and%20Exact%20Recurrences%20Independent%20Checks.py)。
- **共享文献**：[《专著与原始文献》](../专著与原始文献·Monographs%20and%20Primary%20Sources.md) v0.4，§1.10。
- **实际结论**：下列有限范围内的全部断言通过；双语结构、公式多重集合、本地链接和 Pandoc 解析通过。所有计算结果均为 `FINITE_COMPUTED local`，不替代 D4-P1—D4-P10 的一般证明。

### 1. 独立性与覆盖范围

| 对象 | 被测实现 | 独立参照或交叉检查 | 实际范围 |
|---|---|---|---|
| 带余除法与同余 | 按整除关系搜索最小非负剩余 | Python 精确 `divmod`、直接同余等式和加乘运算 | \(2\le m\le30\)，\(-200\le a\le200\)；另检查 336,350 个同余运算实例 |
| 模逆元 | 正文扩展 Euclid 不变量 | 扫描全部剩余；逐对检查可逆元素的消去律 | \(2\le m\le50\)，\(-60\le a\le60\)，共 5,929 例，其中 3,572 例可逆 |
| 轨道投影 | 整数轨道与模轨道分别用首次重复求参数 | 比较 \(\bar\mu\le\mu\) 与 \(\bar\lambda\mid\lambda\)；独立列举三个区分例 | 1,542 条原轨道已周期的投影实例；另核对 \(2^n\) 模 8 与取整反例 |
| 仿射闭式 | 逐步计算 \(ax+b\pmod m\) | 用内置精确模幂和独立有限和计算统一闭式 | 155,841 个参数—下标组合 |
| 仿射全局纯周期 | 枚举所有像和所有起点 | 分别检查双射、所有轨道纯周期及 \(\gcd(a,m)=1\) | \(2\le m\le14\)，1,014 个映射、11,024 条轨道 |
| 二进制快速幂 | 从左到右扫描并逐次计数 | 内置三参数精确 `pow`；核对位长与 1 位计数 | \(2\le m\le25\)，\(-20\le a\le20\)，\(0\le n\le130\)，共 128,904 例 |
| 模线性递推 | 直接移位窗口转移 | 首次重复求参数；枚举像集判定双射；对照 \(\gcd(c_0,m)=1\) | 188 个递推规则、6,070 条完整状态轨道 |
| 伴随矩阵 | 二进制矩阵求幂 | 逐步递推直接求 \(s_n\)；另逐步检查 \(As=T(s)\) | 6,070 个单步检查、5,058 个矩阵幂—直接递推对照 |
| Fibonacci 倍增 | 相邻项对倍增算法 | 朴素相邻项迭代；矩阵公式另对照精确整数 Fibonacci 前缀 | \(2\le m\le30\)，\(0\le n\le250\)，共 7,279 例；另核对 200 个 \(Q^n\) 实例和 \(0\le r\le100\) 的整数恒等式 |

独立性要点：快速幂参照不调用被测快速幂；矩阵求幂参照不调用矩阵程序；Fibonacci 倍增参照不调用倍增公式；模逆元参照使用有限扫描。程序可以反驳错误公式或错误下标，但有限通过本身不构成任意参数的全称证明。

### 2. 实际程序输出

以下为本次运行原样输出：

```text
division_cases_checked: 11629
congruence_instances_checked: 336350
modular_inverse_cases_checked: 5929; invertible: 3572
periodic_projection_cases_checked: 1542
affine_closed_form_checks: 155841
affine_maps_checked: 1014; affine_orbits_checked: 11024
fast_power_cases_checked: 128904; max_multiplications_observed: 14
recurrence_instances_checked: 188; state_orbits_checked: 6070
companion_one_step_checks: 6070
matrix_power_vs_direct_recurrence_checks: 5058
running_example_C_first_12_terms: [2, 5, 6, 0, 6, 2, 2, 5, 6, 0, 6, 2]
running_example_C_A6: [[1, 0], [0, 1]]; A10: [[5, 2], [2, 1]]; A10_times_s0: (6, 2)
fibonacci_adjacent_pair_cases_checked: 7279; max_multiplications_observed: 24
fibonacci_Q_matrix_cases_checked: 200
fibonacci_mod6_state_parameters: mu=0, lambda=24, first_repeat=24
fixed_values: 3^101 mod 7 = 5; 7^127 mod 20 = 3; F20/F21 = 6765/10946; F24/F25 = 46368/75025
FINITE_COMPUTED local only; finite enumeration does not prove universal statements.
ALL ASSERTIONS PASSED / 全部断言通过
ALL ROUND-4 CHECKS PASSED / 第4轮全部检查通过
```

正文统一例题 C 的周期 6、\(A^6=I\)、\(A^{10}s_0=(6,2)^T\)，Fibonacci 模 6 的周期 24，以及 \(F_{20},F_{21},F_{24},F_{25}\) 均在这份输出中有直接对应。最大快速幂乘法数 14 只反映本次有限范围，不是通用最坏上界；通用上界由位数证明给出。

### 3. 双语、格式与解析检查

1. 中文和英文各有 28 个三级／四级标题，其中三级标题 10 个、四级标题 18 个；标题层级序列一致。
2. 两种语言各有 78 组显示公式和 411 组行内公式。只规范化空白，并把公式内 `\text{...}` 的语言说明视为翻译位后，两侧公式多重集合完全一致。
3. D4-P1—D4-P10、D4-E1—D4-E12、M4-1—M4-5 的出现次数在两侧分别一致；习题与解答同步存在。
4. 两种语言各有 6 个代码围栏标记，即 3 个 fenced code block；所有本地 Markdown 链接解码后均指向现存文件。
5. Pandoc 对正文和共享文献的 `markdown → native` 解析成功，输出分别为 347,564 和 314,153 字节。
6. 运行时设置 `PYTHONDONTWRITEBYTECODE=1`；B2 当前树未产生 `__pycache__` 或 `.pyc`。
7. 核对过程中修正了两处显示公式末尾标点和三处行内变量的镜像差异；修正后再次得到上述一致结果。没有改动数学结论。

### 4. 文献与证据记录

本轮实际核读 Shoup 作者公开 Version 2.0 PDF。文件为 3,443,110 字节，SHA256 为：

```text
99807d99e254940268e3e5cf32f517420e260783734156902bfab871111e2233
```

PDF 元数据和版本历史确认题名为 *A Computational Introduction to Number Theory and Algebra (Version 2.0)*，版本日期 2007-12-18，共 616 页。核读范围为共享文献 §1.10 所列定理与段落；Version 1.0 对应 2005 年第一印刷版的说明，不与本轮 Version 2.0 的页码混用。Graham–Knuth–Patashnik 1994 第 2 版继续只按作者官方页和既有目录核查等级使用；本轮没有把未完成的出版社样本下载升级为 `PASSAGES`。

一般证明、精确有限计算和文献背景分别登记。本轮没有浮点实验、外部计算机辅助证明、预印本主张、开放状态判断或随机平均性能结论。有限输出不证明任意模周期、任意递推的通解或任意精度下的运行时间。

### 5. 复跑命令

从 B2 根目录执行：

```bash
PYTHONDONTWRITEBYTECODE=1 python3 "验证·Verification/整数、模与精确递推独立验算·Integers, Residues, and Exact Recurrences Independent Checks.py"

pandoc -f markdown -t native \
  "专著·Treatise/整数、模与精确递推·Integers, Residues, and Exact Recurrences.md" \
  -o /tmp/emcp-b2-r4-treatise.native

pandoc -f markdown -t native \
  "专著与原始文献·Monographs and Primary Sources.md" \
  -o /tmp/emcp-b2-r4-sources.native
```

分层重构验收已实际执行：从新的空目录开始，用 `unzip -oq` 按第 1、2、3、4 轮顺序非交互覆盖解压，B2 恰好重构出 11 份文件，且全部与当前源文件逐字节一致。第 2、3、4 轮程序均从这个实际解压目录复跑通过，末行分别为 `ALL ROUND-2 CHECKS PASSED`、`ALL ROUND-3 CHECKS PASSED` 和 `ALL ROUND-4 CHECKS PASSED`；第 4 轮完整输出与第 2 节一致。重构目录未产生 `__pycache__` 或 `.pyc`。因此本记录区分并同时完成了源目录运行与分层重构运行。

### 6. 修订记录

- **2026-12-05，B2 第 4 轮，v0.1**：建立本验证记录；登记独立参照、真实有限输出、双语公式与结构检查、Pandoc 解析、Shoup Version 2.0 文件哈希和证据边界。正文 SHA256 为 `f57689093e237424c6f0cd18c8e12d21eb24ca652345fd4d38b865bab69c3a43`，程序 SHA256 为 `09b43bd34145a70a177011794adbc544c246498e165071e8ce9927536087299d`，共享文献 v0.4 SHA256 为 `0ece79de7440bfd7703dc24b5b190a32368ab0811c50d2b4d327fb99d24daaf3`。

## English Version

### 0. Objects Verified and Outcome

- **Round**: B2, *Iteration and Recurrence*, Round 4.
- **Treatise**: [*Integers, Residues, and Exact Recurrences*](../专著·Treatise/整数、模与精确递推·Integers,%20Residues,%20and%20Exact%20Recurrences.md).
- **Program**: [*Integers, Residues, and Exact Recurrences Independent Checks*](整数、模与精确递推独立验算·Integers,%20Residues,%20and%20Exact%20Recurrences%20Independent%20Checks.py).
- **Shared bibliography**: [*Monographs and Primary Sources*](../专著与原始文献·Monographs%20and%20Primary%20Sources.md), v0.4, §1.10.
- **Actual outcome**: Every assertion in the finite ranges below passed. Bilingual structure, formula multisets, local links, and Pandoc parsing also passed. Every computational result is `FINITE_COMPUTED local` and replaces none of the general proofs of D4-P1–D4-P10.

### 1. Independence and Coverage

| Object | Tested implementation | Independent reference or cross-check | Actual range |
|---|---|---|---|
| Division and congruence | Search for the least nonnegative residue by divisibility | Python's exact `divmod`, direct congruence identities, and arithmetic operations | \(2\le m\le30\), \(-200\le a\le200\); a further 336,350 congruence-arithmetic instances |
| Modular inverses | The chapter's extended-Euclid invariants | Scan every residue; check cancellation pairwise for invertible elements | \(2\le m\le50\), \(-60\le a\le60\): 5,929 cases, of which 3,572 are invertible |
| Orbit projection | Obtain parameters separately for integer and modular orbits by first repetition | Check \(\bar\mu\le\mu\) and \(\bar\lambda\mid\lambda\); enumerate the three distinguishing examples independently | 1,542 projections whose original orbit is periodic; separate checks for \(2^n\) modulo 8 and the floor counterexample |
| The affine closed form | Iterate \(ax+b\pmod m\) step by step | Evaluate the unified closed form with built-in exact modular powers and an independent finite sum | 155,841 parameter–index combinations |
| Global pure periodicity of affine maps | Enumerate all images and all initial states | Check bijectivity, pure periodicity of every orbit, and \(\gcd(a,m)=1\) separately | \(2\le m\le14\): 1,014 maps and 11,024 orbits |
| Binary fast exponentiation | Scan from left to right and count every multiplication | Built-in exact three-argument `pow`; check bit length and 1-bit count | \(2\le m\le25\), \(-20\le a\le20\), \(0\le n\le130\): 128,904 cases |
| Modular linear recurrences | Direct shift-window transition | First-repetition parameters; bijectivity by image enumeration; comparison with \(\gcd(c_0,m)=1\) | 188 recurrence rules and 6,070 complete state orbits |
| Companion matrices | Binary matrix powering | Direct stepwise recurrence for \(s_n\); separate step-by-step checks of \(As=T(s)\) | 6,070 one-step checks and 5,058 matrix-power versus direct-recurrence comparisons |
| Fibonacci doubling | The adjacent-pair doubling algorithm | Naive adjacent-pair iteration; the matrix formula is additionally checked against an exact integer Fibonacci prefix | \(2\le m\le30\), \(0\le n\le250\): 7,279 cases; a further 200 \(Q^n\) instances and the integer identities for \(0\le r\le100\) |

The independence conditions are deliberate: the fast-exponentiation reference does not call the tested fast-power routine; the matrix-power reference does not call matrix code; the Fibonacci reference does not call doubling; and the modular-inverse reference is a finite scan. A program can refute an incorrect formula or index, but finite passage alone is not a universal proof for arbitrary parameters.

### 2. Actual Program Output

The verbatim output of this run is:

```text
division_cases_checked: 11629
congruence_instances_checked: 336350
modular_inverse_cases_checked: 5929; invertible: 3572
periodic_projection_cases_checked: 1542
affine_closed_form_checks: 155841
affine_maps_checked: 1014; affine_orbits_checked: 11024
fast_power_cases_checked: 128904; max_multiplications_observed: 14
recurrence_instances_checked: 188; state_orbits_checked: 6070
companion_one_step_checks: 6070
matrix_power_vs_direct_recurrence_checks: 5058
running_example_C_first_12_terms: [2, 5, 6, 0, 6, 2, 2, 5, 6, 0, 6, 2]
running_example_C_A6: [[1, 0], [0, 1]]; A10: [[5, 2], [2, 1]]; A10_times_s0: (6, 2)
fibonacci_adjacent_pair_cases_checked: 7279; max_multiplications_observed: 24
fibonacci_Q_matrix_cases_checked: 200
fibonacci_mod6_state_parameters: mu=0, lambda=24, first_repeat=24
fixed_values: 3^101 mod 7 = 5; 7^127 mod 20 = 3; F20/F21 = 6765/10946; F24/F25 = 46368/75025
FINITE_COMPUTED local only; finite enumeration does not prove universal statements.
ALL ASSERTIONS PASSED / 全部断言通过
ALL ROUND-4 CHECKS PASSED / 第4轮全部检查通过
```

The output directly records running example C's period 6, \(A^6=I\), and \(A^{10}s_0=(6,2)^T\), the Fibonacci period 24 modulo 6, and \(F_{20},F_{21},F_{24},F_{25}\). The observed maximum of 14 fast-power multiplications describes only this finite range; it is not a universal worst-case bound. The general bound comes from the bit-length proof.

### 3. Bilingual, Formatting, and Parsing Checks

1. Chinese and English each have 28 third-/fourth-level headings: 10 third-level and 18 fourth-level. Their heading-level sequences coincide.
2. Each language has 78 display formulas and 411 inline formulas. After normalizing whitespace only and treating the language inside `\text{...}` as a translation slot, the two formula multisets coincide exactly.
3. Occurrence counts for D4-P1–D4-P10, D4-E1–D4-E12, and M4-1–M4-5 agree respectively between the two languages; exercises and solutions occur synchronously.
4. Each language has six code-fence markers, hence three fenced code blocks. Every local Markdown link, after percent-decoding, points to an existing file.
5. Pandoc successfully parsed both the treatise and the shared bibliography from `markdown` to `native`, producing 347,564 and 314,153 bytes respectively.
6. The run used `PYTHONDONTWRITEBYTECODE=1`; neither `__pycache__` nor `.pyc` appears in the current B2 tree.
7. Structural checking exposed two display-formula terminal-punctuation differences and three inline-variable mirror differences. These were corrected, after which the agreement above was obtained again. No mathematical conclusion changed.

### 4. Source and Evidence Record

The file actually checked in this round was Shoup's author-public Version 2.0 PDF. Its size is 3,443,110 bytes, and its SHA256 is:

```text
99807d99e254940268e3e5cf32f517420e260783734156902bfab871111e2233
```

The PDF metadata and version history confirm the title *A Computational Introduction to Number Theory and Algebra (Version 2.0)*, version date 18 December 2007, and length of 616 pages. The passages read are exactly those listed in §1.10 of the shared bibliography. Its statement that Version 1.0 corresponds to the first print edition of 2005 is not mixed with the pagination of the Version 2.0 file used here. Graham–Knuth–Patashnik, second edition, 1994, continues to be used only at the checking level supported by the official author page and the existing contents review; an incomplete publisher-sample download was not promoted to `PASSAGES` in this round.

General proofs, exact finite computations, and bibliographic background are registered separately. This round contains no floating-point experiment, external computer-assisted proof, preprint claim, open-status judgment, or randomized average-case performance conclusion. Finite output proves neither arbitrary-modulus periods, a general solution for arbitrary recurrences, nor running-time behavior at arbitrary precision.

### 5. Reproduction Commands

Run from the B2 root directory:

```bash
PYTHONDONTWRITEBYTECODE=1 python3 "验证·Verification/整数、模与精确递推独立验算·Integers, Residues, and Exact Recurrences Independent Checks.py"

pandoc -f markdown -t native \
  "专著·Treatise/整数、模与精确递推·Integers, Residues, and Exact Recurrences.md" \
  -o /tmp/emcp-b2-r4-treatise.native

pandoc -f markdown -t native \
  "专著与原始文献·Monographs and Primary Sources.md" \
  -o /tmp/emcp-b2-r4-sources.native
```

The layered-reconstruction check was actually performed. Starting from a new empty directory, Rounds 1, 2, 3, and 4 were extracted in order with noninteractive overwriting by `unzip -oq`. The reconstructed B2 tree contained exactly 11 files, every one byte-identical to the current source file. The Round-2, Round-3, and Round-4 programs were rerun from that actual extracted directory and passed; their final lines were respectively `ALL ROUND-2 CHECKS PASSED`, `ALL ROUND-3 CHECKS PASSED`, and `ALL ROUND-4 CHECKS PASSED`. The complete Round-4 output agreed with §2. Neither `__pycache__` nor `.pyc` appeared in the reconstructed directory. This log therefore distinguishes and completes both the source-directory run and the layered-reconstruction run.

### 6. Revision History

- **5 December 2026, B2 Round 4, v0.1**: Created this verification log. Registered independent references, actual finite output, bilingual formula and structure checks, Pandoc parsing, the SHA256 of Shoup's Version 2.0 file, and the evidence boundaries. The treatise SHA256 is `f57689093e237424c6f0cd18c8e12d21eb24ca652345fd4d38b865bab69c3a43`; the program SHA256 is `09b43bd34145a70a177011794adbc544c246498e165071e8ce9927536087299d`; and shared bibliography v0.4 has SHA256 `0ece79de7440bfd7703dc24b5b190a32368ab0811c50d2b4d327fb99d24daaf3`.
