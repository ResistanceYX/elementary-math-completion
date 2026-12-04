#!/usr/bin/env python3
"""核心定理 II 有限验算 / Independent finite checks for Core Theorems II.

直接对和位置枚举合法后继并作 mex／胜负递归；异或只用于对照。
Enumerate legal successors of sum positions directly for mex/outcome recursion;
XOR is used only as an independent comparison.
"""
from functools import lru_cache, reduce
from itertools import combinations_with_replacement
from operator import xor


def mex(values):
    values = set(values)
    n = 0
    while n in values:
        n += 1
    return n


def canon(pos):
    return tuple(sorted(pos))


def xor_all(values):
    return reduce(xor, values, 0)


def nim_options(pos):
    pos = canon(pos)
    out = set()
    for i, size in enumerate(pos):
        for new_size in range(size):
            q = list(pos)
            q[i] = new_size
            out.add(canon(q))
    return out


def subtraction_options(n):
    return {n - d for d in (1, 2) if n - d >= 0}


def subtraction_sum_options(pos):
    pos = canon(pos)
    out = set()
    for i, size in enumerate(pos):
        for new_size in subtraction_options(size):
            q = list(pos)
            q[i] = new_size
            out.add(canon(q))
    return out


def mixed_options(nim_size, subtraction_size):
    out = {(new_size, subtraction_size)
           for new_size in range(nim_size)}
    out.update((nim_size, new_size)
               for new_size in subtraction_options(subtraction_size))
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
    pos = canon(pos)
    return mex(nim_grundy(q) for q in nim_options(pos))


@lru_cache(None)
def normal_subtraction_sum_win(pos):
    pos = canon(pos)
    return any(not normal_subtraction_sum_win(q)
               for q in subtraction_sum_options(pos))


@lru_cache(None)
def subtraction_sum_grundy(pos):
    pos = canon(pos)
    return mex(subtraction_sum_grundy(q)
               for q in subtraction_sum_options(pos))


@lru_cache(None)
def normal_mixed_win(nim_size, subtraction_size):
    return any(not normal_mixed_win(*q)
               for q in mixed_options(nim_size, subtraction_size))


@lru_cache(None)
def mixed_grundy(nim_size, subtraction_size):
    return mex(mixed_grundy(*q)
               for q in mixed_options(nim_size, subtraction_size))


@lru_cache(None)
def nim_rank(pos):
    """Nim 最长对局数；本程序另行逐堆求和。 / Longest Nim play, summed by piles."""
    return sum(canon(pos))


def bouton_constructive_moves(pos):
    """最高位构造，只承诺至少一个，不枚举全部获胜行动。 / Highest-bit construction only."""
    pos = canon(pos)
    x = xor_all(pos)
    out = set()
    for i, size in enumerate(pos):
        target = size ^ x
        if target < size:
            q = list(pos)
            q[i] = target
            out.add(canon(q))
    return out


def all_zero_xor_nim_moves(pos):
    pos = canon(pos)
    return {q for q in nim_options(pos) if xor_all(q) == 0}


def constructive_subtraction_moves(pos):
    """对 mex 保证的较小目标值构造行动。 / Construct moves for guaranteed smaller targets."""
    pos = canon(pos)
    values = tuple(n % 3 for n in pos)
    x = xor_all(values)
    out = set()
    for i, size in enumerate(pos):
        target = values[i] ^ x
        if target < values[i]:
            for new_size in subtraction_options(size):
                if new_size % 3 == target:
                    q = list(pos)
                    q[i] = new_size
                    out.add(canon(q))
    return out


def all_zero_xor_subtraction_moves(pos):
    pos = canon(pos)
    return {q for q in subtraction_sum_options(pos)
            if xor_all(n % 3 for n in q) == 0}


def constructive_mixed_moves(nim_size, subtraction_size):
    """混合和的最高位／较小目标构造。 / Highest-bit/smaller-target construction."""
    values = (nim_size, subtraction_size % 3)
    x = xor_all(values)
    out = set()
    nim_target = values[0] ^ x
    if nim_target < values[0]:
        out.add((nim_target, subtraction_size))
    subtraction_target = values[1] ^ x
    if subtraction_target < values[1]:
        for new_size in subtraction_options(subtraction_size):
            if new_size % 3 == subtraction_target:
                out.add((nim_size, new_size))
    return out


def all_zero_xor_mixed_moves(nim_size, subtraction_size):
    return {q for q in mixed_options(nim_size, subtraction_size)
            if (q[0] ^ (q[1] % 3)) == 0}


@lru_cache(None)
def shared_allowance_win(first, second, allowance):
    """每次取 1 枚，两个堆共享总行动额度；不是析取和。 / Coupled, not disjunctive."""
    if allowance == 0 or (first == 0 and second == 0):
        return False
    out = []
    if first > 0:
        out.append((first - 1, second, allowance - 1))
    if second > 0:
        out.append((first, second - 1, allowance - 1))
    return any(not shared_allowance_win(*q) for q in out)


def main():
    # 基础恒等式与 mex / Elementary identities and mex.
    for u in range(32):
        assert u ^ 0 == u and u ^ u == 0
        for v in range(32):
            assert u ^ v == v ^ u
            assert (u ^ v) ^ v == u
    assert mex(set()) == 0
    assert mex({0, 2}) == 1
    assert mex({0, 1, 2}) == 3

    # 84 个排序三堆 Nim：直接递归与分量异或对照。 / Direct recursion versus XOR.
    nim_positions = list(combinations_with_replacement(range(7), 3))
    assert len(nim_positions) == 84
    for pos in nim_positions:
        x = xor_all(pos)
        assert nim_grundy(pos) == x
        assert normal_nim_win(pos) == (x != 0)
        zero_moves = all_zero_xor_nim_moves(pos)
        constructed = bouton_constructive_moves(pos)
        assert constructed <= zero_moves
        assert (len(constructed) > 0) == (x != 0)
        assert (len(zero_moves) > 0) == (x != 0)

    # 455 个排序三取子分量：和位置 mex 递归不调用异或公式。 / 455 subtraction sums.
    subtraction_positions = list(combinations_with_replacement(range(13), 3))
    assert len(subtraction_positions) == 455
    for pos in subtraction_positions:
        x = xor_all(n % 3 for n in pos)
        assert subtraction_sum_grundy(pos) == x
        assert normal_subtraction_sum_win(pos) == (x != 0)
        zero_moves = all_zero_xor_subtraction_moves(pos)
        constructed = constructive_subtraction_moves(pos)
        assert constructed <= zero_moves
        assert (len(constructed) > 0) == (x != 0)
        assert (len(zero_moves) > 0) == (x != 0)

    # 104 个异规则混合和：分别生成两个分量的全部合法行动。 / 104 mixed-rule sums.
    mixed_positions = [(a, n) for a in range(8) for n in range(13)]
    assert len(mixed_positions) == 104
    for a, n in mixed_positions:
        x = a ^ (n % 3)
        assert mixed_grundy(a, n) == x
        assert normal_mixed_win(a, n) == (x != 0)
        zero_moves = all_zero_xor_mixed_moves(a, n)
        constructed = constructive_mixed_moves(a, n)
        assert constructed <= zero_moves
        assert (len(constructed) > 0) == (x != 0)
        assert (len(zero_moves) > 0) == (x != 0)

        # 有限外加分量中的 Nim 堆等价对照。 / Finite equivalence-in-context checks.
        assert normal_mixed_win(a, n) == normal_nim_win(canon((a, n % 3)))

    # 书中例题与“最高位构造不等于列出全部行动”。 / Worked examples and non-uniqueness.
    assert nim_grundy((3, 5, 6)) == 0
    assert nim_grundy((3, 5, 2)) == 4
    assert (1, 2, 3) in all_zero_xor_nim_moves((3, 5, 2))
    assert subtraction_sum_grundy((4, 7)) == 0
    assert subtraction_sum_grundy((4, 8)) == 3
    assert all_zero_xor_subtraction_moves((4, 8)) == {(2, 8), (4, 7)}
    assert constructive_subtraction_moves((4, 8)) == {(4, 7)}
    assert all_zero_xor_subtraction_moves((4, 8, 11)) == {(3, 8, 11)}
    assert mixed_grundy(5, 4) == 4
    assert constructive_mixed_moves(5, 4) == {(1, 4)}
    assert mixed_grundy(1, 4) == 0
    assert mixed_grundy(2, 2) == 0

    # 镜像、零值非终端与秩不变量。 / Mirror, nonzero options at zero value, and rank.
    for n in range(13):
        assert nim_grundy((n, n)) == 0
        assert subtraction_sum_grundy((n, n)) == 0
    assert nim_grundy((0,)) == nim_grundy((1, 1)) == 0
    assert nim_options((1, 1))
    assert nim_rank((0,)) == 0 and nim_rank((1, 1)) == 2

    # 失效边界：misère、共享额度、自环方程。 / Failure boundaries.
    assert not normal_nim_win((1, 1))
    assert misere_nim_win((1, 1))
    assert xor_all((1, 1)) == 0
    assert shared_allowance_win(1, 1, 1)
    for n in range(65):
        assert mex({n}) != n

    print("Nim triples checked:", len(nim_positions))
    print("Subtraction triples checked:", len(subtraction_positions))
    print("Mixed-rule pairs checked:", len(mixed_positions))
    print("All P-moves for (S4,S8):", sorted(all_zero_xor_subtraction_moves((4, 8))))
    print("Highest-bit constructed moves for (S4,S8):",
          sorted(constructive_subtraction_moves((4, 8))))
    print("All P-moves for (S4,S8,S11):",
          sorted(all_zero_xor_subtraction_moves((4, 8, 11))))
    print("Mixed winning move G5+S4 ->", sorted(constructive_mixed_moves(5, 4)))
    print("Normal/misère (1,1) player-to-move wins:",
          normal_nim_win((1, 1)), misere_nim_win((1, 1)))
    print("Shared-allowance coupled game (1,1; one move) player-to-move wins:",
          shared_allowance_win(1, 1, 1))
    print("ALL ASSERTIONS PASSED / 全部断言通过")


if __name__ == "__main__":
    main()
