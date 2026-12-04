#!/usr/bin/env python3
"""核心定理 I 有限验算 / Independent finite checks for Core Theorems I.

使用后向递归、mex 和逐位整数异或；不把第四轮 SG 和分解当作前提。
Uses backward recursion, mex, and integer XOR; Round 4 SG decomposition is not assumed.
"""
from functools import lru_cache, reduce
from operator import xor


def mex(values):
    values = set(values)
    n = 0
    while n in values:
        n += 1
    return n


def subtraction_options(n):
    return {k for k in (n - 1, n - 2) if k >= 0}


@lru_cache(None)
def subtraction_win(n):
    return any(not subtraction_win(q) for q in subtraction_options(n))


@lru_cache(None)
def subtraction_grundy(n):
    return mex(subtraction_grundy(q) for q in subtraction_options(n))


def canon(pos):
    return tuple(sorted(pos))


def nim_options(pos):
    pos = canon(pos)
    out = set()
    for i, size in enumerate(pos):
        for new_size in range(size):
            q = list(pos)
            q[i] = new_size
            out.add(canon(q))
    return out


@lru_cache(None)
def normal_nim_win(pos):
    pos = canon(pos)
    return any(not normal_nim_win(q) for q in nim_options(pos))


@lru_cache(None)
def misere_nim_win(pos):
    pos = canon(pos)
    opts = nim_options(pos)
    if not opts:
        return True
    return any(not misere_nim_win(q) for q in opts)


@lru_cache(None)
def nim_grundy(pos):
    """单图 mex 递归；本脚本只据此断订单堆公式。 / Single-graph mex recursion."""
    pos = canon(pos)
    return mex(nim_grundy(q) for q in nim_options(pos))


def nim_sum(pos):
    return reduce(xor, pos, 0)


def bouton_moves(pos):
    """按 Bouton 证明构造所有由该公式给出的零异或后继。 / Constructive zero-XOR moves."""
    x = nim_sum(pos)
    out = []
    for i, a in enumerate(pos):
        b = a ^ x
        if b < a:
            q = list(pos)
            q[i] = b
            q = tuple(q)
            assert nim_sum(q) == 0
            out.append(q)
    return out


def main():
    # mex 基础 / Elementary mex checks.
    assert mex(set()) == 0
    assert mex({1, 2}) == 0
    assert mex({0, 2}) == 1
    assert mex({0, 1, 2}) == 3

    # D3-1、D3-2：先判 P/N，再独立计算 mex / Backward outcome and mex.
    expected = {0: (False, 0), 1: (True, 1), 2: (True, 2),
                3: (False, 0), 4: (True, 1)}
    for n, pair in expected.items():
        assert (subtraction_win(n), subtraction_grundy(n)) == pair
    for n in range(21):
        assert subtraction_grundy(n) == n % 3
        assert subtraction_win(n) == (n % 3 != 0)

    # 单堆 Grundy 值 / One-pile Grundy values.
    for n in range(9):
        assert nim_grundy((n,)) == n

    # Bouton 例题 / Bouton examples.
    assert nim_sum((3, 3)) == 0 and not normal_nim_win((3, 3))
    assert nim_sum((2, 1)) == 3 and normal_nim_win((2, 1))
    assert bouton_moves((2, 1)) == [(1, 1)]
    assert nim_sum((2, 2, 2)) == 2 and normal_nim_win((2, 2, 2))
    assert (0, 2, 2) in bouton_moves((2, 2, 2))
    assert nim_sum((3, 5, 6)) == 0 and bouton_moves((3, 5, 6)) == []
    assert nim_sum((3, 5, 2)) == 4
    assert bouton_moves((3, 5, 2)) == [(3, 1, 2)]
    assert nim_sum((7, 12, 5)) == 14
    assert bouton_moves((7, 12, 5)) == [(7, 2, 5)]
    assert nim_sum((7, 2, 5)) == 0

    # 有限范围中对照递归胜负与 Bouton 判据 / Finite recursive-vs-Bouton comparison.
    count = 0
    for a in range(7):
        for b in range(7):
            pos = (a, b)
            assert normal_nim_win(pos) == (nim_sum(pos) != 0)
            count += 1
    for a in range(5):
        for b in range(a, 5):
            for c in range(b, 5):
                pos = (a, b, c)
                assert normal_nim_win(pos) == (nim_sum(pos) != 0)
                count += 1

    # 零异或位置的每个合法后继都非零 / Every option of a zero-XOR position is nonzero.
    for pos in [(0, 0), (1, 1), (2, 2), (3, 5, 6), (1, 2, 3)]:
        assert nim_sum(pos) == 0
        for q in nim_options(pos):
            assert nim_sum(q) != 0

    # 正规／misère 边界与自环 / Normal-misère boundary and a self-loop.
    assert nim_sum((1, 1)) == 0
    assert normal_nim_win((1, 1)) is False
    assert misere_nim_win((1, 1)) is True
    loop_graph = {"p": {"p"}}
    assert "p" in loop_graph["p"]

    print("Subtraction n=0..4:", {n: (subtraction_win(n), subtraction_grundy(n))
                                  for n in range(5)})
    print("Subtraction period checked for n=0..20; one-pile Grundy for n=0..8.")
    print("Bouton moves: (3,5,2) ->", bouton_moves((3, 5, 2)),
          "; (7,12,5) ->", bouton_moves((7, 12, 5)))
    print("Recursive Nim positions compared with XOR:", count)
    print("misere_(1,1)_current_player_wins:", misere_nim_win((1, 1)))
    print("ALL ASSERTIONS PASSED / 全部断言通过")


if __name__ == "__main__":
    main()
