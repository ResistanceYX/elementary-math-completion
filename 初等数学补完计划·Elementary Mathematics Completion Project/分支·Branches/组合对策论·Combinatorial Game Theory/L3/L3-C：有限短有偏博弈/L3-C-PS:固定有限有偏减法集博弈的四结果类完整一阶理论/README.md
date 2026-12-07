# 固定有限有偏减法集博弈的四结果类完整一阶理论

Formal English name: Full First-Order Theory of Four Outcome Classes for Fixed Finite Partizan Subtraction Games

## 交付状态

本包包含五轮研究形成的 15 份研究文件，终审状态为 `L3_C_PS_SCOPED_L3_PASS`。该评级仅覆盖单堆、固定有限有偏减法规则、允许空规则、四结果谓词的一阶算术语言；不表示整个 L3-C、组合对策论分支或 L4 已闭合，也不证明论文原创性或独立三区以上发表强度。

## 为什么使用短路径

为避免长中文路径在部分解压工具中触发路径长度限制，研究文件位于 `payload/001.md` 等短 ASCII 路径。`manifest.json` 保存每份文件的原始相对路径、字节数和 SHA-256。请不要只复制 payload 中的编号文件；使用恢复器即可重建原始中文目录结构。

## 恢复原始文件名

在本文件所在目录运行：

```bash
python3 restore.py --target restored
```

恢复器只使用 Python 标准库。目标目录中会生成 15 份原始名称文件。重复执行是幂等的：已存在且逐字节相同的文件会被跳过，任何内容冲突都会在写入前被拒绝。

## 验证

只检查短路径 payload：

```bash
python3 verify.py
```

检查恢复后的全部原始文件：

```bash
python3 verify.py --restored restored
```

在恢复副本上重新运行第二、第三、第四轮核验器，并与冻结日志逐字节比较：

```bash
python3 verify.py --restored restored --rerun
```

重跑需要 Python 3 和 `z3-solver`。核验器只向系统临时目录写入新日志，并禁止在恢复目录生成字节码缓存。第三轮单独超时探针的 `UNKNOWN` 和第四轮压力测试中间日志中的 3 个 `UNKNOWN` 均为有意保留的运行性证据，不是被隐去的失败。

## 文件入口

建议恢复后依次阅读：

1. `形式规格与候选定理·Formal Specification and Candidate Theorems.md`；
2. `第二轮完整证明·Round 2 Complete Proof.md`；
3. `第三轮统一判定器实现与验证·Round 3 Uniform Decider Implementation and Verification.md`；
4. `第四轮对抗性证明与实现审计·Round 4 Adversarial Proof and Implementation Audit.md`；
5. `第五轮综合终审与局部L3判定·Round 5 Final Comprehensive Audit and Scoped L3 Decision.md`。

全部逐文件散列及重跑证据由 `manifest.json` 和第五轮证据清单保存。
