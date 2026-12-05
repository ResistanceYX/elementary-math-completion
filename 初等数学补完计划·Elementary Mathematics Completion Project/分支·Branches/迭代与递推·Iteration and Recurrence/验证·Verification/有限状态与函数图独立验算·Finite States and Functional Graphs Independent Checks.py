#!/usr/bin/env python3
"""B2 有限状态与函数图独立验算 / Independent checks for B2 finite states and functional graphs.

只使用 Python 标准库。穷举结果只登记为 FINITE_COMPUTED local，
不替代 D3-P1--D3-P10 的一般证明。

Uses only the Python standard library. Exhaustive results are classified only as
FINITE_COMPUTED local and do not replace the general proofs D3-P1--D3-P10.
"""

from collections import deque
from itertools import product


def reference_parameters(successors, start):
    """首次重复参考算法；不调用 Floyd 或 Brent。 / First-repetition reference algorithm."""
    seen = {}
    x = start
    n = 0
    while x not in seen:
        seen[x] = n
        x = successors[x]
        n += 1
    i = seen[x]
    return {
        "mu": i,
        "lambda": n - i,
        "entrance": x,
        "r": n,
        "i": i,
        "evaluations": n,
    }


def direct_orbit(successors, start, last_index):
    """直接递推轨道，不调用任何周期算法。 / Direct orbit through last_index."""
    orbit = [start]
    for _ in range(last_index):
        orbit.append(successors[orbit[-1]])
    return orbit


def direct_state(successors, start, index):
    """独立计算 x_index，供 Brent 块不变量对照。 / Independent x_index for block checks."""
    x = start
    for _ in range(index):
        x = successors[x]
    return x


def floyd(successors, start):
    """Floyd 完整算法；答案不来自 reference_parameters。 / Independent full Floyd algorithm."""
    evaluations = 0

    def f(x):
        nonlocal evaluations
        evaluations += 1
        return successors[x]

    a = start
    b = start
    t = 0
    while True:
        a = f(a)
        b = f(f(b))
        t += 1
        if a == b:
            break
    meeting = t
    meeting_state = a

    a = start
    mu = 0
    while a != b:
        a = f(a)
        b = f(b)
        mu += 1
    entrance = a

    c = f(a)
    lam = 1
    while c != a:
        c = f(c)
        lam += 1

    return {
        "mu": mu,
        "lambda": lam,
        "entrance": entrance,
        "meeting": meeting,
        "meeting_state": meeting_state,
        "evaluations": evaluations,
    }


def brent(successors, start, record_trace=False):
    """Brent 完整算法；答案不来自 reference_parameters。 / Independent full Brent algorithm."""
    evaluations = 0

    def f(x):
        nonlocal evaluations
        evaluations += 1
        return successors[x]

    power = 1
    ell = 1
    a = start
    b = f(start)
    trace = []

    while True:
        # 独立于指针轨迹重算两个下标，核对 D3-P9 的块不变量。
        # Recompute both indices independently to check the D3-P9 invariant.
        assert power >= 1 and power & (power - 1) == 0
        assert 1 <= ell <= power
        assert a == direct_state(successors, start, power - 1)
        assert b == direct_state(successors, start, power - 1 + ell)
        if record_trace:
            trace.append((power, power - 1, ell, a, b))
        if a == b:
            break
        if power == ell:
            a = b
            power *= 2
            ell = 0
        b = f(b)
        ell += 1

    lam = ell
    terminal_power = power
    detection_evaluations = evaluations

    a = start
    b = start
    for _ in range(lam):
        b = f(b)
    mu = 0
    while a != b:
        a = f(a)
        b = f(b)
        mu += 1

    return {
        "mu": mu,
        "lambda": lam,
        "entrance": a,
        "terminal_power": terminal_power,
        "detection_evaluations": detection_evaluations,
        "evaluations": evaluations,
        "trace": trace,
    }


def weak_components(successors):
    """忽略边方向做遍历。 / Traverse the graph with edge directions ignored."""
    size = len(successors)
    adjacent = [set() for _ in successors]
    for v, w in enumerate(successors):
        adjacent[v].add(w)
        adjacent[w].add(v)
    unseen = set(range(size))
    components = []
    while unseen:
        root = min(unseen)
        queue = deque([root])
        unseen.remove(root)
        component = set()
        while queue:
            v = queue.popleft()
            component.add(v)
            for w in adjacent[v]:
                if w in unseen:
                    unseen.remove(w)
                    queue.append(w)
        components.append(frozenset(component))
    return components


def cyclic_states(successors):
    """反复删除入度零顶点，独立求循环状态。 / Iteratively remove indegree-zero vertices."""
    indegree = [0] * len(successors)
    for w in successors:
        indegree[w] += 1
    queue = deque(v for v, degree in enumerate(indegree) if degree == 0)
    removed = [False] * len(successors)
    while queue:
        v = queue.popleft()
        if removed[v]:
            continue
        removed[v] = True
        w = successors[v]
        indegree[w] -= 1
        if indegree[w] == 0:
            queue.append(w)
    return {v for v in range(len(successors)) if not removed[v]}


def directed_cycles(successors, cyclic):
    """沿后继边列出不相交有向环。 / List disjoint directed cycles by following successors."""
    unseen = set(cyclic)
    cycles = []
    while unseen:
        root = min(unseen)
        cycle = []
        v = root
        while v not in cycle:
            assert v in cyclic
            cycle.append(v)
            v = successors[v]
        assert v == root
        assert set(cycle) <= unseen
        unseen.difference_update(cycle)
        cycles.append(tuple(cycle))
    return cycles


def depths(successors, cyclic):
    """从循环状态沿反向边广度优先求深度。 / Reverse BFS from all cyclic states."""
    predecessors = [[] for _ in successors]
    for v, w in enumerate(successors):
        predecessors[w].append(v)
    depth = [None] * len(successors)
    queue = deque()
    for v in sorted(cyclic):
        depth[v] = 0
        queue.append(v)
    while queue:
        v = queue.popleft()
        for p in predecessors[v]:
            if depth[p] is None:
                depth[p] = depth[v] + 1
                queue.append(p)
    assert all(value is not None for value in depth)
    return depth


def check_graph(successors):
    """核对 D3-P4/P5 的图结构部分。 / Check graph assertions in D3-P4/P5."""
    size = len(successors)
    components = weak_components(successors)
    cyclic = cyclic_states(successors)
    cycles = directed_cycles(successors, cyclic)
    depth = depths(successors, cyclic)

    assert set().union(*components) == set(range(size))
    assert sum(len(component) for component in components) == size
    assert set().union(*(set(cycle) for cycle in cycles)) == cyclic
    for component in components:
        contained = [cycle for cycle in cycles if set(cycle) <= component]
        assert len(contained) == 1
        cycle = contained[0]
        for index, v in enumerate(cycle):
            assert successors[v] == cycle[(index + 1) % len(cycle)]

    for v in range(size):
        if v in cyclic:
            assert depth[v] == 0
            assert any(v in cycle for cycle in cycles)
        else:
            assert depth[v] >= 1
            assert depth[successors[v]] == depth[v] - 1

    # 有限集合上的自映射：双射 iff 后继值互异 iff 所有状态循环。
    # On a finite set: bijection iff distinct successors iff all states cyclic.
    bijective = len(set(successors)) == size
    assert bijective == (cyclic == set(range(size)))
    return len(components), len(cycles)


def check_equality_criterion(successors, start, mu, lam):
    """逐项核对 D3-P3，而非只检查算法输出。 / Check D3-P3 term by term."""
    last = mu + 3 * lam
    orbit = direct_orbit(successors, start, last)
    for i in range(last + 1):
        for j in range(i + 1, last + 1):
            expected = i >= mu and (j - i) % lam == 0
            assert (orbit[i] == orbit[j]) == expected
    cycle = orbit[mu : mu + lam]
    assert len(set(cycle)) == lam
    assert orbit[mu + lam] == orbit[mu]


def first_repetition_in_sequence(values):
    """对给定序列查首次重复；不把输出当作状态转移。 / First repetition in a fixed sequence."""
    seen = {}
    for n, value in enumerate(values):
        if value in seen:
            return seen[value], n
        seen[value] = n
    raise AssertionError("No repetition in the supplied sequence")


def main():
    small_map_count = 0
    instance_count = 0
    component_count = 0
    cycle_count = 0
    max_floyd_evaluations = 0
    max_brent_evaluations = 0

    for size in range(1, 6):
        states = tuple(range(size))
        for successors in product(states, repeat=size):
            small_map_count += 1
            components, cycles = check_graph(successors)
            component_count += components
            cycle_count += cycles
            assert components == cycles

            cyclic = cyclic_states(successors)
            depth = depths(successors, cyclic)
            for start in states:
                reference = reference_parameters(successors, start)
                mu = reference["mu"]
                lam = reference["lambda"]
                entrance = reference["entrance"]
                assert reference["evaluations"] == mu + lam
                assert reference["r"] == mu + lam <= size
                assert reference["i"] == mu
                assert depth[start] == mu
                assert entrance in cyclic

                check_equality_criterion(successors, start, mu, lam)

                f_result = floyd(successors, start)
                assert (f_result["mu"], f_result["lambda"], f_result["entrance"]) == (
                    mu,
                    lam,
                    entrance,
                )
                expected_meeting = lam * ((max(mu, 1) + lam - 1) // lam)
                assert f_result["meeting"] == expected_meeting
                assert f_result["meeting"] <= mu + lam
                assert f_result["evaluations"] == 3 * expected_meeting + 2 * mu + lam
                assert f_result["evaluations"] <= 5 * (mu + lam)
                orbit_to_meeting = direct_orbit(successors, start, 2 * expected_meeting)
                assert f_result["meeting_state"] == orbit_to_meeting[expected_meeting]
                assert orbit_to_meeting[expected_meeting] == orbit_to_meeting[2 * expected_meeting]

                b_result = brent(successors, start)
                assert (b_result["mu"], b_result["lambda"], b_result["entrance"]) == (
                    mu,
                    lam,
                    entrance,
                )
                threshold = max(mu + 1, lam)
                expected_power = 1 << (threshold - 1).bit_length()
                assert b_result["terminal_power"] == expected_power
                assert expected_power < 2 * threshold
                assert b_result["detection_evaluations"] == expected_power - 1 + lam
                assert b_result["evaluations"] == expected_power - 1 + 2 * lam + 2 * mu
                assert b_result["evaluations"] < 4 * (mu + lam) + 1

                max_floyd_evaluations = max(max_floyd_evaluations, f_result["evaluations"])
                max_brent_evaluations = max(max_brent_evaluations, b_result["evaluations"])
                instance_count += 1

    assert small_map_count == sum(size**size for size in range(1, 6)) == 3413
    assert instance_count == sum(size**size * size for size in range(1, 6)) == 16739

    # 统一例题及 R3-1、R3-2、R3-5、R3-7、R3-8、R3-11。
    # Running example and the corresponding exercises.
    example = [1, 2, 3, 4, 5, 3, 2, 6, 8]
    assert direct_orbit(example, 0, 9) == [0, 1, 2, 3, 4, 5, 3, 4, 5, 3]
    assert reference_parameters(example, 0) == {
        "mu": 3,
        "lambda": 3,
        "entrance": 3,
        "r": 6,
        "i": 3,
        "evaluations": 6,
    }
    assert reference_parameters(example, 6)["mu"] == 2
    assert reference_parameters(example, 6)["lambda"] == 3
    assert reference_parameters(example, 7)["mu"] == 3
    assert reference_parameters(example, 7)["lambda"] == 3
    assert cyclic_states(example) == {3, 4, 5, 8}
    assert weak_components(example) == [frozenset({0, 1, 2, 3, 4, 5, 6, 7}), frozenset({8})]
    assert depths(example, {3, 4, 5, 8}) == [3, 2, 1, 0, 0, 0, 2, 3, 0]

    example_floyd = floyd(example, 0)
    assert example_floyd == {
        "mu": 3,
        "lambda": 3,
        "entrance": 3,
        "meeting": 3,
        "meeting_state": 3,
        "evaluations": 18,
    }
    example_brent = brent(example, 0, record_trace=True)
    assert example_brent["mu"] == 3 and example_brent["lambda"] == 3
    assert example_brent["entrance"] == 3
    assert example_brent["terminal_power"] == 4
    assert example_brent["detection_evaluations"] == 6
    assert example_brent["evaluations"] == 15
    assert [(row[0], row[2]) for row in example_brent["trace"]] == [
        (1, 1),
        (2, 1),
        (2, 2),
        (4, 1),
        (4, 2),
        (4, 3),
    ]

    from_six_floyd = floyd(example, 6)
    from_six_brent = brent(example, 6)
    assert (from_six_floyd["mu"], from_six_floyd["lambda"], from_six_floyd["meeting"]) == (2, 3, 3)
    assert from_six_floyd["evaluations"] == 16
    assert (from_six_brent["mu"], from_six_brent["lambda"]) == (2, 3)
    assert from_six_brent["terminal_power"] == 4
    assert from_six_brent["evaluations"] == 13

    # R3-3：部分起点纯周期，但全局非双射。 / Local pure periodicity without global bijectivity.
    local_cycles = [0, 0, 3, 2]
    assert cyclic_states(local_cycles) == {0, 2, 3}
    assert len(set(local_cycles)) != len(local_cycles)

    # R3-9：输出序列的首次重复不是状态轨道的首次重复。 / Output repetition is not state repetition.
    output_states = [1, 2, 2]
    output_map = [0, 1, 0]
    state_orbit = direct_orbit(output_states, 0, 5)
    output_orbit = [output_map[x] for x in state_orbit]
    assert state_orbit == [0, 1, 2, 2, 2, 2]
    assert output_orbit == [0, 1, 0, 0, 0, 0]
    assert (reference_parameters(output_states, 0)["mu"], reference_parameters(output_states, 0)["lambda"]) == (2, 1)
    output_i, output_r = first_repetition_in_sequence(output_orbit)
    assert (output_i, output_r - output_i) == (0, 2)
    assert output_orbit[0] == output_orbit[2] and state_orbit[0] != state_orbit[2]

    # R3-10：只检查精确整数轨道的有限前缀；一般无重复结论由正文归纳证明。
    # Only finite prefixes are checked; the general nonrepetition proof is in the chapter.
    translation_prefix_length = 100
    for start in (-2, 0, 3):
        orbit = [start]
        for _ in range(translation_prefix_length):
            orbit.append(orbit[-1] + 1)
        assert len(set(orbit)) == translation_prefix_length + 1
        assert all(orbit[n] == start + n for n in range(translation_prefix_length + 1))

    print(f"small_maps_checked: {small_map_count}")
    print(f"map_start_instances_checked: {instance_count}")
    print(f"weak_components_checked: {component_count}")
    print(f"unique_cycles_checked: {cycle_count}")
    print(f"max_floyd_evaluations_observed: {max_floyd_evaluations}")
    print(f"max_brent_evaluations_observed: {max_brent_evaluations}")
    print("running_example_parameters: mu=3, lambda=3, entrance=3")
    print("running_example_depths: [3, 2, 1, 0, 0, 0, 2, 3, 0]")
    print("running_example_floyd: meeting=3, evaluations=18")
    print("running_example_brent: terminal_power=4, detection_evaluations=6, evaluations=15")
    print("from_six: mu=2, lambda=3, Floyd meeting=3/evaluations=16, Brent block=4/evaluations=13")
    print("output_false_positive: actual=(mu=2, lambda=1), output-only=(mu=0, lambda=2)")
    print(f"integer_translation_distinct_prefix_length: {translation_prefix_length + 1} states per start")
    print("FINITE_COMPUTED local only; finite prefixes do not prove the infinite nonrepetition theorem.")
    print("ALL ASSERTIONS PASSED / 全部断言通过")
    print("ALL ROUND-3 CHECKS PASSED / 第3轮全部检查通过")


if __name__ == "__main__":
    main()
