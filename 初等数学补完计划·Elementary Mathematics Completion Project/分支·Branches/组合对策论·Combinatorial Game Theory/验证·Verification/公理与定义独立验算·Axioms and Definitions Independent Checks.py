#!/usr/bin/env python3
"""公理与定义有限验算 / Independent finite checks for axioms and definitions.

只使用有序位置、合法行动、有限图秩和终端递归；不调用 Nim 胜负公式或 SG。
Uses ordered positions, legal moves, finite graph rank, and terminal recursion only.
"""
from functools import lru_cache


def options(pos):
    """有序多堆 Nim 的直接可选项。 / Immediate options of ordered multi-pile Nim."""
    out = set()
    for i, size in enumerate(pos):
        for new_size in range(size):
            q = list(pos)
            q[i] = new_size
            out.add(tuple(q))
    return out


@lru_cache(None)
def rank(pos):
    """有限无偏有向无环位置图的最长路径边数。 / Longest-path rank."""
    opts = options(pos)
    return 0 if not opts else 1 + max(rank(q) for q in opts)


@lru_cache(None)
def normal_win(pos):
    opts = options(pos)
    return any(not normal_win(q) for q in opts)


@lru_cache(None)
def misere_win(pos):
    opts = options(pos)
    if not opts:
        return True
    return any(not misere_win(q) for q in opts)


def reachable(start):
    seen = {start}
    stack = [start]
    while stack:
        p = stack.pop()
        for q in options(p):
            if q not in seen:
                seen.add(q)
                stack.append(q)
    return seen


def assert_path(path):
    for p, q in zip(path, path[1:]):
        assert q in options(p), (p, q)
    assert not options(path[-1])


def main():
    # D2-2：单堆秩与 G4 最长路径 / One-pile rank and a longest path from G4.
    for n in range(7):
        assert rank((n,)) == n
        assert len(reachable((n,))) == n + 1
        assert rank((n,)) <= len(reachable((n,))) - 1
    longest_g4 = [(4,), (3,), (2,), (1,), (0,)]
    assert_path(longest_g4)
    assert len(longest_g4) - 1 == rank((4,)) == 4

    # D2-3：有序对 (2,1) 的全部可选项与具体胜负 / Options and outcome.
    assert options((2, 1)) == {(0, 1), (1, 1), (2, 0)}
    assert normal_win((1, 1)) is False
    assert normal_win((2, 1)) is True
    assert normal_win((0, 0)) is False
    assert misere_win((0, 0)) is True

    # D2-4：根位置同为 P，秩却不同 / Same root outcome, distinct ranks.
    assert normal_win((0,)) is False
    assert normal_win((1, 1)) is False
    assert rank((0,)) == 0
    assert rank((1, 1)) == 2

    # D2-5：秩和上界与可达性 / Rank-sum bound and attainment.
    assert rank((2, 3)) == rank((2,)) + rank((3,)) == 5
    longest_g23 = [(2, 3), (1, 3), (1, 2), (0, 2), (0, 1), (0, 0)]
    assert_path(longest_g23)
    assert len(longest_g23) - 1 == 5

    # 额外有限范围：双堆 Nim 的秩恰为石子总数，且满足可达位置数界。
    # Additional finite range: rank equals total stones and obeys the vertex bound.
    for a in range(5):
        for b in range(5):
            p = (a, b)
            vertices = reachable(p)
            assert len(vertices) == (a + 1) * (b + 1)
            assert rank(p) == a + b
            assert rank(p) <= len(vertices) - 1

    # D2-1 的结构检查：有偏行动集不同；自环不是有限终止位置图。
    # Structural checks: partizan option sets differ; a self-loop is a cycle.
    left_only = {"L": {"delete"}, "R": set()}
    assert left_only["L"] != left_only["R"]
    loop_graph = {"p": {"p"}}
    assert "p" in loop_graph["p"]

    results = {
        "rank_G4": rank((4,)),
        "options_(2,1)": sorted(options((2, 1))),
        "normal_(2,1)_current_player_wins": normal_win((2, 1)),
        "normal_(1,1)_current_player_wins": normal_win((1, 1)),
        "normal_terminal_current_player_wins": normal_win((0, 0)),
        "misere_terminal_current_player_wins": misere_win((0, 0)),
        "rank_G0": rank((0,)),
        "rank_G1_plus_G1": rank((1, 1)),
        "rank_G2_plus_G3": rank((2, 3)),
        "self_loop_detected": True,
        "strictly_partizan_option_sets_differ": True,
    }
    for key, value in results.items():
        print(f"{key}: {value}")
    print("One-pile ranks tested for n=0..6; ordered two-pile ranks for a,b=0..4.")
    print("ALL ASSERTIONS PASSED / 全部断言通过")


if __name__ == "__main__":
    main()
