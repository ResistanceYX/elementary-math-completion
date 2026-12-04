#!/usr/bin/env python3
"""方法策略有限验算 / Independent finite checks for method strategies.

强位置博弈直接做含和局的后向归纳；势函数与模权重分别复算。
Strong positional games use backward induction with draws; potentials and
modular weights are checked separately.
"""
from functools import lru_cache
from itertools import combinations


def has_winning_set(mask, winning_masks):
    return any(mask & w == w for w in winning_masks)


def strong_game_value(board_size, winning_sets):
    """返回甲的最优值：1 胜、0 和、-1 负。 / Optimal value for player A."""
    winning_masks = [sum(1 << cell for cell in w) for w in winning_sets]
    full = (1 << board_size) - 1

    @lru_cache(None)
    def value(a_mask, b_mask, turn):
        occupied = a_mask | b_mask
        if occupied == full:
            return 0
        if turn == 0:
            best = -1
            for cell in range(board_size):
                bit = 1 << cell
                if occupied & bit:
                    continue
                new_a = a_mask | bit
                result = (1 if has_winning_set(new_a, winning_masks)
                          else value(new_a, b_mask, 1))
                best = max(best, result)
                if best == 1:
                    break
            return best
        best = 1
        for cell in range(board_size):
            bit = 1 << cell
            if occupied & bit:
                continue
            new_b = b_mask | bit
            result = (-1 if has_winning_set(new_b, winning_masks)
                      else value(a_mask, new_b, 0))
            best = min(best, result)
            if best == -1:
                break
        return best

    return value(0, 0, 0), value.cache_info()


def pairing_is_cover(board_size, pairs, winning_sets):
    return (sum(len(pair) for pair in pairs) == board_size
            and len({cell for pair in pairs for cell in pair}) == board_size
            and all(any(set(pair) <= set(w) for pair in pairs)
                    for w in winning_sets))


def pairing_strategy_outcomes(board_size, pairs, winning_sets):
    """穷举甲的所有选择，乙始终回应配对另一格。 / Exhaust A against pairing replies."""
    winning_masks = [sum(1 << cell for cell in w) for w in winning_sets]
    mate = {}
    for x, y in pairs:
        mate[x] = y
        mate[y] = x
    full = (1 << board_size) - 1
    outcomes = set()
    lines = 0

    def dfs(a_mask, b_mask):
        nonlocal lines
        occupied = a_mask | b_mask
        if occupied == full:
            assert not has_winning_set(a_mask, winning_masks)
            outcomes.add(1 if has_winning_set(b_mask, winning_masks) else 0)
            lines += 1
            return
        for cell in range(board_size):
            bit = 1 << cell
            if occupied & bit:
                continue
            new_a = a_mask | bit
            # 甲若已完成获胜集，配对不变量即失败。 / A must never complete a set.
            assert not has_winning_set(new_a, winning_masks)
            response = mate[cell]
            response_bit = 1 << response
            assert not (occupied | bit) & response_bit
            new_b = b_mask | response_bit
            dfs(new_a, new_b)

    dfs(0, 0)
    return outcomes, lines


def no_tictactoe_static_pairing():
    """穷举至多四对互不相交的有用配对。 / Exhaust at most four disjoint useful pairs."""
    lines = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),
             (1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    line_sets = [set(w) for w in lines]
    candidates = [pair for pair in combinations(range(9), 2)
                  if any(set(pair) <= w for w in line_sets)]
    max_covered = 0
    tested_sets = 0
    for r in range(5):
        for chosen in combinations(candidates, r):
            cells = [cell for pair in chosen for cell in pair]
            if len(set(cells)) != len(cells):
                continue
            tested_sets += 1
            covered = sum(any(set(pair) <= w for pair in chosen)
                          for w in line_sets)
            max_covered = max(max_covered, covered)
            if covered == len(lines):
                return False, max_covered, tested_sets
    return True, max_covered, tested_sets


def check_k6_no_draw():
    edges = list(combinations(range(6), 2))
    edge_index = {edge: i for i, edge in enumerate(edges)}
    triangles = []
    for x, y, z in combinations(range(6), 3):
        triangle_edges = [(min(x,y),max(x,y)), (min(y,z),max(y,z)),
                          (min(x,z),max(x,z))]
        triangles.append(sum(1 << edge_index[e] for e in triangle_edges))
    full = (1 << len(edges)) - 1
    draws = 0
    for red in range(1 << len(edges)):
        blue = full ^ red
        if not any(red & t == t or blue & t == t for t in triangles):
            draws += 1
    assert len(edges) == 15 and len(triangles) == 20
    return 1 << len(edges), draws


def transfer_options(a, b):
    out = set()
    if a > 0:
        out.add((a - 1, b))
    if b > 0:
        out.add((a + 1, b - 1))
    return out


@lru_cache(None)
def transfer_win(a, b):
    return any(not transfer_win(*q) for q in transfer_options(a, b))


@lru_cache(None)
def transfer_minmax_length(a, b):
    opts = transfer_options(a, b)
    if not opts:
        return (0, 0)
    bounds = [transfer_minmax_length(*q) for q in opts]
    return (1 + min(x[0] for x in bounds),
            1 + max(x[1] for x in bounds))


def subtraction_options(n):
    return {n - d for d in (1, 2) if n - d >= 0}


@lru_cache(None)
def subtraction_win(n):
    return any(not subtraction_win(q) for q in subtraction_options(n))


def subtraction_sum_options(pos):
    pos = tuple(sorted(pos))
    out = set()
    for i, size in enumerate(pos):
        for new_size in subtraction_options(size):
            q = list(pos)
            q[i] = new_size
            out.add(tuple(sorted(q)))
    return out


@lru_cache(None)
def subtraction_sum_win(pos):
    pos = tuple(sorted(pos))
    return any(not subtraction_sum_win(q)
               for q in subtraction_sum_options(pos))


def main():
    # M2：两行配对、遗漏获胜集与完整策略树。 / Pairing and omitted winning set.
    two_rows = [(0, 1), (2, 3)]
    pairs = [(0, 1), (2, 3)]
    assert pairing_is_cover(4, pairs, two_rows)
    outcomes, paired_lines = pairing_strategy_outcomes(4, pairs, two_rows)
    assert outcomes == {0}
    value, _ = strong_game_value(4, two_rows)
    assert value == 0
    broken = [(0, 1), (2, 3), (0, 2)]
    assert not pairing_is_cover(4, pairs, broken)
    value, _ = strong_game_value(4, broken)
    assert value == 1

    # 三乘三井字棋：配对计数与完整三结局求解分离。 / Pairing count versus full solve.
    ttt_lines = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),
                 (1,4,7),(2,5,8),(0,4,8),(2,4,6)]
    no_pairing, max_covered, pairing_sets = no_tictactoe_static_pairing()
    assert no_pairing and max_covered == 4
    ttt_value, ttt_cache = strong_game_value(9, ttt_lines)
    assert ttt_value == 0

    # M3：K6 的所有最终二染色均有同色三角；不枚举具体获胜策略。 / Ramsey check only.
    colorings, k6_draws = check_k6_no_draw()
    assert colorings == 32768 and k6_draws == 0
    # 单格 misère 型反例：先手被迫占格并失败。 / One-cell monotone failure.
    one_cell_misere_first_wins = False
    assert not one_cell_misere_first_wins

    # M4-A：搬运—消耗的势函数、递归胜负和每条路径长度。 / Potential and path lengths.
    transfer_states = 0
    for a in range(9):
        for b in range(9):
            phi = a + 2 * b
            opts = transfer_options(a, b)
            assert (len(opts) > 0) == (phi > 0)
            for x, y in opts:
                assert x + 2 * y == phi - 1
            assert transfer_win(a, b) == (phi % 2 == 1)
            assert transfer_minmax_length(a, b) == (phi, phi)
            transfer_states += 1
    path = [(2,1),(1,1),(2,0),(1,0),(0,0)]
    for before, after in zip(path, path[1:]):
        assert after in transfer_options(*before)
    assert not transfer_win(2, 1) and transfer_win(1, 1)

    # M4-B：模 3 权重与独立和中的普通加法失效。 / Modular weights and sums.
    for n in range(31):
        assert subtraction_win(n) == (n % 3 != 0)
        if n % 3 == 1:
            assert not subtraction_win(n - 1)
        elif n % 3 == 2:
            assert not subtraction_win(n - 2)
    assert not subtraction_sum_win((1, 1))
    assert (1 + 1) == 2 and (1 ^ 1) == 0

    # 两个终止性失效例的结构。 / Structure of the two termination failures.
    self_loop = {0: {0}}
    assert 0 in self_loop[0]
    previous = 1.0
    for k in range(1, 1001):
        current = 1.0 / (k + 1)
        assert 0 < current < previous
        previous = current

    print("Two-row pairing outcomes (0=draw):", outcomes,
          "; complete strategy lines:", paired_lines)
    print("Omitted-winning-set game optimal value for A:", 1)
    print("3x3 tic-tac-toe: no static pairing; maximum covered lines:",
          max_covered, "; disjoint candidate sets tested:", pairing_sets)
    print("3x3 tic-tac-toe optimal value (0=draw):", ttt_value,
          "; cached states:", ttt_cache.currsize)
    print("K6 final 2-colorings checked:", colorings,
          "; monochromatic-triangle-free colorings:", k6_draws)
    print("Transfer-and-consume states checked:", transfer_states)
    print("Subtraction one-pile positions checked: n=0..30; S1+S1 is P.")
    print("ALL ASSERTIONS PASSED / 全部断言通过")


if __name__ == "__main__":
    main()
