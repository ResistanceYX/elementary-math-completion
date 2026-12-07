# 非空显式有限无偏正规 DAG 完整一阶理论：最终交付包

正式方向：非空显式有限无偏正规 DAG 的胜负、Grundy 层级、最长对局秩与制胜迁移完整一阶理论。

本包封装该方向第一至第四轮的全部 **30 份研究文件**，另含本说明、恢复程序、验证程序和路径清单，共 **34 个文件成员**。归档根目录为 `DAG_L3`；所有包内路径均为短 ASCII 路径，最长 22 个字符。`manifest.json` 保存每份研究文件的原始中文路径、短路径、字节数与 SHA-256。

## 范围状态

- `L3_B_DAG_SCOPED_L3_PASS`
- `L3_B_NOT_CLOSED`
- `B1_NOT_CLOSED`
- `L4_NOT_CLAIMED`
- `PAPER_ORIGINALITY_NOT_ESTABLISHED`

本包是内部复核后的限定局部 L3 交付，不冒充外部独立审稿，也不把有限计算升级为一般证明。

## 验证与恢复

先用系统解压工具展开本包，再在解压目录外执行：

```bash
python3 DAG_L3/verify.py /path/to/package.zip
python3 DAG_L3/restore.py /path/to/package.zip /path/to/restored-branch-root
python3 DAG_L3/verify.py /path/to/package.zip /path/to/restored-branch-root
```

恢复目标是“组合对策论分支根目录”。程序按 `original_path` 重建“未来工作／本方向／验证与检索”目录结构；已有文件仅在逐字节一致时跳过，内容不同则拒绝覆盖。第二次恢复应写入 0 份文件。

## 恢复后重跑

第一轮与第三轮程序可在仅含本方向的恢复副本中独立重跑，输出分别与 `r1/log.json`、`r3/log.json` 对应的原日志逐字节比较。

第四轮综合证据复核器还会检查本方向之外的 143 份历史分支文件，因此必须在完整分支副本中重跑；仅恢复本方向 30 份文件不构成第四轮全量复核环境。第四轮会再次调用第三轮程序，其重放日志应与第三轮主日志一致。

本包不包含其他研究方向的文件，也不声称单独恢复本方向即可完成整个 B1 分支审计。
