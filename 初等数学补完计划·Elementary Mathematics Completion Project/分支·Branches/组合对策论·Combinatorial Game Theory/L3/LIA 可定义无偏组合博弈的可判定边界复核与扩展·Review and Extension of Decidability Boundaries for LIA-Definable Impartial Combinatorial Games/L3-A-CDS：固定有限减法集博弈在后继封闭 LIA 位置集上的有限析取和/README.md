# 固定有限减法集博弈在后继封闭 LIA 位置集上的有限析取和：最终交付包

中文正式名：固定有限减法集博弈在后继封闭 LIA 位置集上的有限析取和之秩、Grundy 值、胜负与制胜迁移完整一阶理论。

英文正式名：Complete First-Order Theories of Finite Disjunctive Sums of Fixed Finite Subtraction Games on Successor-Closed LIA Position Sets: Rank, Grundy Values, Outcomes, and Winning Moves.

本包封装第一至第四轮的全部 **33 份研究文件**，另含本说明、恢复程序、验证程序和路径清单，共 **37 个文件成员**。归档根目录为 `CDS_L3`；全部包内路径为短 ASCII 路径，最长 22 个字符。`manifest.json` 保存原始中文路径、短路径、字节数与 SHA-256。

## 范围状态

- `L3_A_CDS_SCOPED_L3_PASS`
- `L3_A_NOT_CLOSED`
- `B1_NOT_CLOSED`
- `L4_NOT_CLAIMED`
- `PAPER_ORIGINALITY_NOT_ESTABLISHED`
- `EXTERNAL_INDEPENDENT_REVIEW_NOT_CLAIMED`

局部 L3 的数学依据是第二轮一般证明；有限计算、程序复跑和本交付验收不自行授级，也不冒充外部独立审稿。

## 验证与原名恢复

解压本包后，在解压目录外执行：

```bash
python3 CDS_L3/verify.py /path/to/package.zip
python3 CDS_L3/restore.py /path/to/package.zip /path/to/restored-branch-root
python3 CDS_L3/verify.py /path/to/package.zip /path/to/restored-branch-root
```

恢复目标是“组合对策论分支根目录”。程序按 `original_path` 重建原始中文目录和文件名；已有文件仅在逐字节一致时跳过，内容不同则拒绝覆盖。第二次恢复应写入 0 份文件。所有成员为普通 `0644` 文件，程序通过 Python 解释器调用，不依赖可执行位。

## 阅读与复跑入口

建议先读恢复后的《第四轮综合终审与局部 L3 判定》，再读《第二轮一般证明》和《第三轮接口规格》。第一、第三、第四轮程序均接受 `--output` 参数；复跑日志应写到隔离目录，并与包内对应主日志逐字节比较。第四轮会重放第三轮完整套件，其重放日志应与第三轮主日志一致。

本包不包含其他研究方向的文件，不声称单独恢复本方向即可闭合整个 L3-A、B1 或 L4。
