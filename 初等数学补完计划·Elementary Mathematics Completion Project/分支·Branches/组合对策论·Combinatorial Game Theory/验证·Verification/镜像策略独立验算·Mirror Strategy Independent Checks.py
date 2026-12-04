#!/usr/bin/env python3
"""镜像策略有限验算 / Independent finite checks for mirror strategy.

仅使用合法行动与递归胜负定义；不使用 Bouton、异或 Nim 和或 SG 公式。
Uses only legal moves and recursive winning definitions, never Bouton, XOR, or SG.
"""
from functools import lru_cache


def canon(pos):
    return tuple(sorted(pos))


def nim_options(pos):
    """正规／misère 共用合法行动；差别只在终端胜负。 / Shared Nim moves."""
    pos = canon(pos)
    out = set()
    for i, size in enumerate(pos):
        for new_size in range(size):
            nxt = list(pos)
            nxt[i] = new_size
            out.add(canon(nxt))
    return out


@lru_cache(None)
def normal_nim_win(pos):
    """当前行动者是否必胜；无行动即负。 / Normal-play recursion."""
    pos = canon(pos)
    return any(not normal_nim_win(nxt) for nxt in nim_options(pos))


@lru_cache(None)
def misere_nim_win(pos):
    """当前行动者是否必胜；无行动即胜。 / Misère-play recursion."""
    pos = canon(pos)
    opts = nim_options(pos)
    if not opts:
        return True
    return any(not misere_nim_win(nxt) for nxt in opts)


def subtraction_options(pos, allowed=(1, 2)):
    """两个独立取子分量。 / Two independent subtraction components."""
    pos = canon(pos)
    out = set()
    for i, size in enumerate(pos):
        for s in allowed:
            if s <= size:
                nxt = list(pos)
                nxt[i] -= s
                out.add(canon(nxt))
    return out


@lru_cache(None)
def normal_subtraction_win(pos):
    pos = canon(pos)
    return any(not normal_subtraction_win(nxt)
               for nxt in subtraction_options(pos))


@lru_cache(None)
def shared_allowance_win(state):
    """状态为 (a,b,剩余全局行动额度)。 / State (a,b,global moves left)."""
    a, b, allowance = state
    if allowance == 0:
        return False
    out = []
    if a:
        out.append((a - 1, b, allowance - 1))
    if b:
        out.append((a, b - 1, allowance - 1))
    return any(not shared_allowance_win(nxt) for nxt in out)


def main():
    # 文档中的对局路径 / The concrete line printed in the treatise.
    path = [(3, 3), (1, 3), (1, 1), (0, 1), (0, 0)]
    for before, after in zip(path, path[1:]):
        assert canon(after) in nim_options(before), (before, after)

    # 双堆镜像回应的合法性：只验证有限范围，不代替定理证明。
    # Legality over a finite range; this does not replace the proof.
    for n in range(7):
        assert not normal_nim_win((n, n))
        for k in range(n):
            assert canon((k, n)) in nim_options((n, n))
            assert canon((k, k)) in nim_options((k, n))

    for n in range(1, 5):
        assert normal_nim_win((n, n, n))

    for n in range(9):
        assert not normal_subtraction_win((n, n))

    checks = {
        "normal_Nim_(3,3)_current_player_wins": normal_nim_win((3, 3)),
        "normal_Nim_(1,2)_current_player_wins": normal_nim_win((1, 2)),
        "normal_Nim_(2,2,2)_current_player_wins": normal_nim_win((2, 2, 2)),
        "normal_Nim_(1,1)_current_player_wins": normal_nim_win((1, 1)),
        "misere_Nim_(1,1)_current_player_wins": misere_nim_win((1, 1)),
        "subtraction_{1,2}_(3,3)_current_player_wins": normal_subtraction_win((3, 3)),
        "shared_allowance_(1,1,1)_current_player_wins": shared_allowance_win((1, 1, 1)),
    }
    expected = {
        "normal_Nim_(3,3)_current_player_wins": False,
        "normal_Nim_(1,2)_current_player_wins": True,
        "normal_Nim_(2,2,2)_current_player_wins": True,
        "normal_Nim_(1,1)_current_player_wins": False,
        "misere_Nim_(1,1)_current_player_wins": True,
        "subtraction_{1,2}_(3,3)_current_player_wins": False,
        "shared_allowance_(1,1,1)_current_player_wins": True,
    }
    assert checks == expected

    print("Path / 对局路径:", " -> ".join(map(str, path)))
    for key, value in checks.items():
        print(f"{key}: {value}")
    print("Equal two-pile Nim tested for n=0..6: all P-positions; "
          "equal three-pile Nim tested for n=1..4: all N-positions.")
    print("Equal two-component {1,2}-subtraction games tested for n=0..8: all P-positions.")
    print("ALL ASSERTIONS PASSED / 全部断言通过")


if __name__ == "__main__":
    main()
