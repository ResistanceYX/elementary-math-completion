#!/usr/bin/env python3
"""B2 公理与定义有限验算 / Independent finite checks for B2 axioms and definitions.

只使用 Python 标准库、任意精度整数和 Fraction 精确有理数。
Uses only the Python standard library, arbitrary-precision integers, and exact Fractions.

有限枚举不替代 D2-P1--D2-P11 的一般证明；形式级数只检查明确截断的系数。
Finite enumeration does not replace the general proofs D2-P1--D2-P11;
formal series are checked only through explicitly truncated coefficients.
"""

from fractions import Fraction
from functools import lru_cache
from itertools import product
from math import comb


def total_orbit(f, x0, count):
    """返回前 count 个状态。 / Return the first count states."""
    values = [x0]
    for _ in range(count - 1):
        values.append(f(values[-1]))
    return values


def first_repetition(f, x0, limit):
    """首次重复指标 (i,j)。 / Indices (i,j) of the first repeated state."""
    seen = {}
    x = x0
    for n in range(limit + 1):
        if x in seen:
            return seen[x], n
        seen[x] = n
        x = f(x)
    raise AssertionError("No repetition within the stated finite limit")


def linear_recurrence(order, coefficients, initial, count):
    """a_{n+k}=sum c_i a_{n+i} 的精确序列。 / Exact sequence of a linear recurrence."""
    assert len(initial) == order and len(coefficients) == order
    a = list(initial)
    while len(a) < count:
        n = len(a) - order
        a.append(sum(coefficients[i] * a[n + i] for i in range(order)))
    return a[:count]


def zmul(a, b, degree):
    """截断至 degree 的形式 Cauchy 乘积。 / Formal Cauchy product truncated to degree."""
    out = [Fraction(0) for _ in range(degree + 1)]
    for i, x in enumerate(a):
        if i > degree:
            break
        for j, y in enumerate(b):
            if i + j > degree:
                break
            out[i + j] += x * y
    return out


def zadd(a, b, sign=1):
    degree = max(len(a), len(b)) - 1
    aa = a + [Fraction(0)] * (degree + 1 - len(a))
    bb = b + [Fraction(0)] * (degree + 1 - len(b))
    return [aa[i] + sign * bb[i] for i in range(degree + 1)]


def geometric(r, degree):
    r = Fraction(r)
    return [r**n for n in range(degree + 1)]


def difference_at_zero(values, k):
    """Delta^k a_0，使用精确二项式交错和。 / Exact forward difference at zero."""
    assert len(values) > k
    return sum((-1) ** (k - j) * comb(k, j) * values[j] for j in range(k + 1))


@lru_cache(None)
def josephus_recurrence(n):
    """一基、步长 2、先淘汰 2 号。 / One-based step-two Josephus recurrence."""
    assert n >= 1
    if n == 1:
        return 1
    if n % 2 == 0:
        return 2 * josephus_recurrence(n // 2) - 1
    return 2 * josephus_recurrence(n // 2) + 1


def josephus_closed(n):
    assert n >= 1
    m = n.bit_length() - 1
    ell = n - (1 << m)
    assert 0 <= ell < (1 << m)
    return 2 * ell + 1


def josephus_simulation(n):
    """逐步淘汰的独立规则模拟。 / Independent elimination-by-elimination simulation."""
    assert n >= 1
    people = list(range(1, n + 1))
    start = 0  # 当前报 1 的位置 / position currently counting one
    while len(people) > 1:
        eliminated = (start + 1) % len(people)
        people.pop(eliminated)
        start = eliminated % len(people)
    return people[0]


def main():
    # R2-1：部分映射与吸收停止。 / Partial map and absorbing halt.
    partial_segment = [0, 1, 2]
    assert partial_segment[-1] == 2
    extended = partial_segment + ["HALT"] * 5
    assert extended[:3] == [0, 1, 2] and set(extended[3:]) == {"HALT"}

    # R2-2：Fibonacci 记忆状态。 / Fibonacci memory state.
    fib = linear_recurrence(2, [1, 1], [0, 1], 20)
    assert fib[:6] == [0, 1, 1, 2, 3, 5]
    s3 = (fib[3], fib[4])
    assert s3 == (2, 3)

    # R2-3：精确有理轨道与有限范围公式核对。 / Exact rational orbit and finite formula check.
    f = lambda x: (x + Fraction(1)) / 2
    rational_orbit = total_orbit(f, Fraction(0), 100)
    assert rational_orbit[:4] == [Fraction(0), Fraction(1, 2), Fraction(3, 4), Fraction(7, 8)]
    for n, x in enumerate(rational_orbit):
        assert x == 1 - Fraction(1, 2**n)

    # R2-4：共轭坐标 y=2x。 / Conjugate coordinate y=2x.
    g = lambda y: (y + Fraction(2)) / 2
    conjugate_orbit = total_orbit(g, Fraction(0), 100)
    for n, (x, y) in enumerate(zip(rational_orbit, conjugate_orbit)):
        assert y == 2 * x == 2 - Fraction(2, 2**n)
    assert conjugate_orbit[3] == Fraction(7, 4)

    # D2-P3：穷举小有限映射，核对一次重复向后续延伸。 / Exhaustive small-map repetition checks.
    repetition_cases = 0
    for size in range(1, 5):
        states = tuple(range(size))
        for table in product(states, repeat=size):
            fmap = lambda x, table=table: table[x]
            for x0 in states:
                i, j = first_repetition(fmap, x0, size)
                orb = total_orbit(fmap, x0, j + 3 * (j - i) + 2)
                for t in range(2 * (j - i) + 1):
                    assert orb[i + t] == orb[j + t]
                repetition_cases += 1
    assert repetition_cases == sum(size ** size * size for size in range(1, 5))

    # 正文例题与 R2-5：二阶相异根。 / Textbook example and R2-5 distinct roots.
    rec_a = linear_recurrence(2, [-2, 3], [2, 3], 101)
    for n, value in enumerate(rec_a):
        assert value == 1 + 2**n
    rec_b = linear_recurrence(2, [-6, 5], [2, 5], 101)
    for n, value in enumerate(rec_b):
        assert value == 2**n + 3**n

    # R2-6：重根实例 a_n=n。 / Repeated-root instance a_n=n.
    repeated = linear_recurrence(2, [-1, 2], [0, 1], 101)
    assert repeated == list(range(101))
    # A*1^n+B*1^n 恒为常数；这里直接排除常数列的可能性。 / Constant forms cannot match.
    assert len(set(repeated[:3])) == 3

    # D2-P7：形式几何级数逐系数核对。 / Coefficientwise formal geometric-series checks.
    degree = 80
    for r in [Fraction(-2), Fraction(0), Fraction(1, 2), Fraction(2)]:
        series = geometric(r, degree)
        factor = [Fraction(1), -r] + [Fraction(0)] * (degree - 1)
        product_series = zmul(factor, series, degree)
        assert product_series == [Fraction(1)] + [Fraction(0)] * degree

    # 正文形式生成函数例题：A=(1-z)^(-1)+(1-2z)^(-1)。 / Formal-GF example.
    a_formal = [Fraction(v) for v in rec_a[: degree + 1]]
    rhs = zadd(geometric(1, degree), geometric(2, degree))
    assert a_formal == rhs
    # 核对 (1-3z+2z^2)A=2-3z 的已截断系数。 / Check the truncated recurrence equation.
    denominator = [Fraction(1), Fraction(-3), Fraction(2)] + [Fraction(0)] * (degree - 2)
    lhs = zmul(denominator, a_formal, degree)
    assert lhs == [Fraction(2), Fraction(-3)] + [Fraction(0)] * (degree - 1)

    # R2-7：A=z/((1-z)(1-2z)) 与 a_n=2^n-1。 / First-order formal-GF exercise.
    first_order = [0]
    for _ in range(degree):
        first_order.append(2 * first_order[-1] + 1)
    expected = zadd(geometric(2, degree), geometric(1, degree), sign=-1)
    assert [Fraction(v) for v in first_order] == expected
    for n, value in enumerate(first_order):
        assert value == 2**n - 1

    # D2-P8/P9：平方和、差分和 Newton 前向公式。 / Square sums, differences, and Newton formula.
    square_sums = [0]
    for j in range(80):
        square_sums.append(square_sums[-1] + (j + 1) ** 2)
    for n, value in enumerate(square_sums):
        assert value == n * (n + 1) * (2 * n + 1) // 6
        d1 = difference_at_zero(square_sums, 1)
        d2 = difference_at_zero(square_sums, 2)
        d3 = difference_at_zero(square_sums, 3)
        d4 = difference_at_zero(square_sums, 4)
        assert (d1, d2, d3, d4) == (1, 3, 2, 0)
        newton = n * d1 + 3 * comb(n, 2) + 2 * comb(n, 3)
        assert value == newton
    for n in range(len(square_sums) - 1):
        assert square_sums[n + 1] - square_sums[n] == (n + 1) ** 2
    # 另一个 Newton 核对：Fibonacci 的有限前缀。 / Independent Newton check on Fibonacci prefixes.
    for n in range(20):
        newton_fib = sum(comb(n, k) * difference_at_zero(fib, k) for k in range(n + 1))
        assert newton_fib == fib[n]

    # R2-9 与额外范围：递推、闭式、独立淘汰模拟三方一致。 / Three-way Josephus agreement.
    assert josephus_recurrence(13) == josephus_closed(13) == 11
    assert josephus_recurrence(16) == josephus_closed(16) == 1
    for n in range(1, 1001):
        assert josephus_recurrence(n) == josephus_closed(n)
    for n in range(1, 61):
        assert josephus_simulation(n) == josephus_closed(n)

    # R2-10：恒定输出不蕴含恒定状态。 / Constant output does not imply constant state.
    toggle_orbit = total_orbit(lambda x: 1 - x, 0, 20)
    outputs = [0 for _ in toggle_orbit]
    assert toggle_orbit[:4] == [0, 1, 0, 1]
    assert len(set(toggle_orbit)) == 2 and set(outputs) == {0}

    results = {
        "partial_maximal_segment": partial_segment,
        "fibonacci_s3": s3,
        "rational_orbit_first_four": rational_orbit[:4],
        "conjugate_y3": conjugate_orbit[3],
        "small_deterministic_maps_checked": repetition_cases,
        "linear_example_a10": rec_a[10],
        "exercise_R2_5_a10": rec_b[10],
        "formal_geometric_coefficient_degree": degree,
        "formal_GF_example_a10": a_formal[10],
        "exercise_R2_7_a10": first_order[10],
        "square_sum_N80": square_sums[80],
        "josephus_J13": josephus_closed(13),
        "josephus_J16": josephus_closed(16),
        "josephus_recurrence_closed_range": "1..1000",
        "josephus_independent_simulation_range": "1..60",
    }
    for key, value in results.items():
        print(f"{key}: {value}")
    print("All computations use exact integers or Fractions; no floating-point orbit is used.")
    print("FINITE_COMPUTED local only; no universal theorem is proved by enumeration.")
    print("ALL ASSERTIONS PASSED / 全部断言通过")
    print("ALL ROUND-2 CHECKS PASSED / 第2轮全部检查通过")


if __name__ == "__main__":
    main()
