# 第三轮接口规格

方向：`L3-A-CDS`  
日期：2026-12-07  
状态：`ROUND_3_INTERFACE_FROZEN`

## 1. 输入

统一入口接收 JSON 对象：

```json
{
  "rules": [[1], [1, 2]],
  "C": "x0 + x1 <= 6",
  "sentence": "forall x0 x1. C(x0, x1) -> exists r. R(x0, x1, r)",
  "timeout_ms": 10000
}
```

- `rules`：非空有限列表，第 \(i\) 项是第 \(i\) 个分量的非空有限正整数列表；堆数由列表长度确定；
- `C`：纯 LIA 公式字符串，自由坐标变量只能为 `x0` 至 `x{m-1}`，允许某些坐标自由变量空置；
- `sentence`：闭合对象句字符串；
- `timeout_ms`：可选，正整数，默认 10000。超时只可能产生 `UNKNOWN` 类状态。

坐标从 0 开始，关系参数顺序为：

```text
C(x0, ..., x{m-1})
W(x0, ..., x{m-1})
R(x0, ..., x{m-1}, rank)
G(x0, ..., x{m-1}, grundy)
M(x0, ..., x{m-1}, y0, ..., y{m-1})
O(x0, ..., x{m-1}, y0, ..., y{m-1})
```

`M` 和 `O` 的前半参数是源位置，后半参数是目标位置。所有关系在位置集外的语义与第二轮证明一致。

## 2. 公式语法

按优先级从低到高支持：

```text
<->                 双向蕴含
->                  蕴含，右结合
or                  析取
and                 合取
not                 否定
forall x y. F       全称量化
exists x y. F       存在量化
C(t, ...) 等关系     关系原子
t = u, t != u       相等与不等
t < u, t <= u       顺序
t > u, t >= u       顺序
true, false         布尔常量
(F)                 公式括号
```

项语法为：

```text
自然数常量
变量
(t)
t + u
常量 * t
t * 常量
```

变量名匹配 `[A-Za-z_][A-Za-z0-9_]*`。不允许变量乘变量、一般减法、除法、函数符号、策略或规则集量化。量词也支持 `forall x, y. F` 写法。

所有变量论域均为自然数。转换为求解器整数公式时：

\[
\exists x\,\varphi
\mapsto \exists x\ge0\,\varphi,
\qquad
\forall x\,\varphi
\mapsto \forall x\,(x\ge0\rightarrow\varphi).
\]

## 3. 输出状态

合法输入上的对象句结果：

- `TRUE`：翻译后的闭合句为 `sat`；
- `FALSE`：翻译后的闭合句为 `unsat`；
- `UNKNOWN`：最终求解器返回 `unknown`、超时或不能决定。

输入及语法状态：

- `INVALID_INPUT`：JSON、规则、语法、关系名、元数或自由变量条件错误；
- `INVALID_EMPTY_POSITION_SET`：位置集为空；
- `INVALID_NOT_SUCCESSOR_CLOSED`：存在闭包违反；
- `UNKNOWN_INPUT_NONEMPTY`：非空性检查不能决定；
- `UNKNOWN_SUCCESSOR_CLOSED`：后继封闭检查不能决定。

非法输入状态和 `UNKNOWN` 均不是对象句 `FALSE`。

## 4. 实现边界

程序实现第二轮证明中的：

1. 分量 Grundy 表与重复窗口证书；
2. 分量层级的 LIA 公式；
3. 六类关系的完整展开；
4. 新鲜变量桥接和捕获规避翻译；
5. 自然数论域到整数求解器的编码；
6. 输入非空性、后继封闭性和最终句子检查。

具体后端是 Z3 5.5.0。数学证明使用经典完备 Presburger 判定过程；工程程序保留后端 `UNKNOWN`，不声称当前可执行后端在所有输入上都表现出数学意义上的完备性。

## 5. 调用

```bash
python3 第三轮统一判定器.py decide --input 输入.json --output 输出.json
```

输出 JSON 包含输入检查、分量证书摘要、翻译散列、最终状态和求解器状态，不包含时间戳，便于确定性复跑。
