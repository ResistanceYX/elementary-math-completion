#!/usr/bin/env python3
"""Round-5 local checks for the B2 method catalog.

Only the Python standard library is used.  Universal assertions are proved in
the treatise, not inferred from these finite checks.  No floating-point
arithmetic is used.
"""

from collections import deque
from fractions import Fraction
from itertools import permutations, product
from math import factorial


# ---------- General finite-state references ----------

def reachable_bfs(start, successors):
    seen = {start}
    queue = deque([start])
    while queue:
        state = queue.popleft()
        for nxt in successors(state):
            if nxt not in seen:
                seen.add(nxt)
                queue.append(nxt)
    return seen


def reachable_dfs(start, successors):
    """An independent iterative depth-first traversal of the same graph."""
    seen = {start}
    stack = [start]
    while stack:
        state = stack.pop()
        for nxt in successors(state):
            if nxt not in seen:
                seen.add(nxt)
                stack.append(nxt)
    return seen


def gcd_by_scan(a, b):
    """Independent gcd reference: scan every positive candidate."""
    a, b = abs(a), abs(b)
    if a == 0 and b == 0:
        return 0
    if a == 0:
        return b
    if b == 0:
        return a
    candidates = [d for d in range(1, min(a, b) + 1)
                  if a % d == 0 and b % d == 0]
    return max(candidates)


# ---------- M5-1: the nine-/three-gallon jug graph ----------

def jug_successors_by_min(state):
    b, little = state
    assert 0 <= b <= 9 and 0 <= little <= 3
    result = {
        (9, little), (b, 3), (0, little), (b, 0),
    }
    amount = min(little, 9 - b)
    result.add((b + amount, little - amount))
    amount = min(b, 3 - little)
    result.add((b - amount, little + amount))
    return result


def jug_successors_by_cases(state):
    """Write the six actions separately, without the min-form shortcuts."""
    b, little = state
    result = set()
    result.add((9, little))                 # fill big
    result.add((b, 3))                     # fill little
    result.add((0, little))                # empty big
    result.add((b, 0))                     # empty little
    if b + little <= 9:                    # pour little into big
        result.add((b + little, 0))
    else:
        result.add((9, little - (9 - b)))
    if b + little <= 3:                    # pour big into little
        result.add((0, b + little))
    else:
        result.add((b - (3 - little), 3))
    return result


def check_invariants_and_jugs():
    all_states = list(product(range(10), range(4)))
    for state in all_states:
        by_min = jug_successors_by_min(state)
        by_cases = jug_successors_by_cases(state)
        assert by_min == by_cases
        if state[0] % 3 == 0 and state[1] % 3 == 0:
            assert all(b % 3 == 0 and ell % 3 == 0
                       for b, ell in by_cases)
    divisible_states = {s for s in all_states
                        if s[0] % 3 == 0 and s[1] % 3 == 0}
    bfs = reachable_bfs((0, 0), jug_successors_by_cases)
    dfs = reachable_dfs((0, 0), jug_successors_by_min)
    expected = {(0, 0), (0, 3), (3, 0), (3, 3),
                (6, 0), (6, 3), (9, 0), (9, 3)}
    assert bfs == dfs == divisible_states == expected
    assert not any(b == 4 for b, _ in bfs)
    print(f"jug_states_compared: {len(all_states)}")
    print(f"jug_reachable_states: {len(bfs)}; sorted: {sorted(bfs)}")


# ---------- M5-2: finite integer stabilization ----------

def stabilization_time(nondecreasing_map, x0, bound):
    x = x0
    trajectory = [x]
    for n in range(bound + 1):
        y = nondecreasing_map(x)
        trajectory.append(y)
        if y == x:
            assert all(nondecreasing_map(x) == x for _ in range(3))
            return n, trajectory
        x = y
    raise AssertionError("no stabilization within the claimed bound")


def check_integer_stabilization():
    maps_checked = 0
    starts_checked = 0
    for A, B in [(-2, 2), (0, 3), (0, 4), (2, 5)]:
        values = list(range(A, B + 1))
        upward_choices = [list(range(x, B + 1)) for x in values]
        downward_choices = [list(range(A, x + 1)) for x in values]
        for choices, direction in ((upward_choices, 1), (downward_choices, -1)):
            for image_tuple in product(*choices):
                table = dict(zip(values, image_tuple))
                f = lambda x, table=table: table[x]
                maps_checked += 1
                for x0 in values:
                    bound = B - x0 if direction == 1 else x0 - A
                    N, trajectory = stabilization_time(f, x0, bound)
                    assert N <= bound
                    assert trajectory[-1] == trajectory[-2]
                    starts_checked += 1
    f10 = lambda x: min(x + 1, 10)
    N10, trajectory10 = stabilization_time(f10, 0, 10)
    assert N10 == 10 and trajectory10 == list(range(11)) + [10]
    f20 = lambda x: min(x + 2, 20)
    N20, trajectory20 = stabilization_time(f20, 1, 19)
    assert N20 == 10
    assert trajectory20 == [2 * n + 1 for n in range(10)] + [20, 20]
    # A fixed rational map, not a time-dependent recurrence: check only a prefix.
    rational_orbit = [Fraction(0)]
    for _ in range(20):
        x = rational_orbit[-1]
        assert 0 <= x <= 1
        y = (x + 1) / 2
        assert y > x and 0 <= y <= 1
        rational_orbit.append(y)
    for n, x in enumerate(rational_orbit):
        assert x == 1 - Fraction(1, 2 ** n)
    print(f"integer_monotone_maps_checked: {maps_checked}; starts: {starts_checked}")
    print(f"fixed_integer_stabilization: N10={N10}; N20={N20}; "
          f"R5-3 trajectory={trajectory20}")
    print("rational_fixed_map_prefix: 20 strict increases checked; "
          "x_n=1-2^(-n) for n=0,...,20")


# ---------- M5-3 and M5-4: natural descent and potentials ----------

def subtract_three_execution(x0):
    x = x0
    states = [x]
    while x >= 3:
        x -= 3
        states.append(x)
    return states


def check_descent_and_potentials():
    halving = [37]
    while halving[-1] > 0:
        nxt = halving[-1] // 2
        assert nxt < halving[-1]
        halving.append(nxt)
    assert halving == [37, 18, 9, 4, 2, 1, 0]
    for x0 in range(151):
        states = subtract_three_execution(x0)
        N = len(states) - 1
        assert states[-1] < 3
        assert N <= x0  # D5-P3's natural-descent bound.
        bound = (Fraction(x0, 1) - Fraction(0)) // Fraction(3)
        assert N <= bound
        assert states[-1] == x0 - 3 * N
    states100 = subtract_three_execution(100)
    assert len(states100) - 1 == 33 and states100[-1] == 1
    print(f"natural_halving_orbit: {halving}; steps={len(halving) - 1}")
    print(f"subtract_three_starts_checked: 151; x0=100 steps={len(states100) - 1}; "
          f"potential_bound={100 // 3}")


# ---------- M5-4: inversion potential for adjacent-swap sorting ----------

def inversion_count(sequence):
    return sum(1 for i in range(len(sequence))
               for j in range(i + 1, len(sequence))
               if sequence[i] > sequence[j])


def adjacent_successors(sequence):
    result = []
    for i in range(len(sequence) - 1):
        if sequence[i] > sequence[i + 1]:
            changed = list(sequence)
            changed[i], changed[i + 1] = changed[i + 1], changed[i]
            result.append(tuple(changed))
    return result


def sorting_run(sequence, choose_last=False):
    state = tuple(sequence)
    states = [state]
    while True:
        successors = adjacent_successors(state)
        if not successors:
            return states
        state = successors[-1] if choose_last else successors[0]
        states.append(state)
        assert len(states) <= inversion_count(sequence) + 1


def check_sorting_potential():
    permutations_checked = 0
    transitions_checked = 0
    strategy_runs = 0
    for n in range(1, 7):
        for sequence in permutations(range(n)):
            permutations_checked += 1
            inv0 = inversion_count(sequence)
            successors = adjacent_successors(sequence)
            for nxt in successors:
                assert inversion_count(nxt) == inv0 - 1
                transitions_checked += 1
            for choose_last in (False, True):
                states = sorting_run(sequence, choose_last)
                assert len(states) - 1 == inv0
                assert list(states[-1]) == sorted(sequence)
                strategy_runs += 1
            assert inv0 <= n * (n - 1) // 2
    multiset_sequences = 0
    for sequence in product(range(3), repeat=4):
        multiset_sequences += 1
        inv0 = inversion_count(sequence)
        for nxt in adjacent_successors(sequence):
            assert inversion_count(nxt) == inv0 - 1
        for choose_last in (False, True):
            states = sorting_run(sequence, choose_last)
            assert len(states) - 1 == inv0
            assert list(states[-1]) == sorted(sequence)
    example = (4, 1, 3, 2)
    example_states = sorting_run(example)
    assert inversion_count(example) == 4
    assert example_states == [(4, 1, 3, 2), (1, 4, 3, 2),
                              (1, 3, 4, 2), (1, 3, 2, 4),
                              (1, 2, 3, 4)]
    print(f"sorting_permutations_checked: {permutations_checked}; "
          f"transitions: {transitions_checked}; two_strategy_runs: {strategy_runs}")
    print(f"sorting_multiset_sequences_checked: {multiset_sequences}; "
          f"fixed_example_steps={len(example_states) - 1}")


# ---------- M5-5: lexicographic descent ----------

def lex_less_manual(left, right):
    """Compare by the first differing coordinate, without tuple ordering."""
    assert len(left) == len(right) and len(left) > 0
    for x, y in zip(left, right):
        if x != y:
            return x < y
    return False


def lex_machine_step(state):
    a, b = state
    if state == (0, 0):
        return None
    if b > 0:
        return (a, b - 1)
    return (a - 1, a + 2)


def lex_machine_orbit(start):
    state = start
    states = [state]
    while state != (0, 0):
        nxt = lex_machine_step(state)
        assert lex_less_manual(nxt, state)
        states.append(nxt)
        state = nxt
    return states


def check_lexicographic_descent():
    comparisons = 0
    for r in range(1, 5):
        tuples = list(product(range(4), repeat=r))
        for left in tuples:
            for right in tuples:
                assert lex_less_manual(left, right) == (left < right)
                comparisons += 1
    starts_checked = 0
    for a in range(7):
        for b in range(7):
            states = lex_machine_orbit((a, b))
            assert states[-1] == (0, 0)
            starts_checked += 1
    example = lex_machine_orbit((2, 1))
    expected = [(2, 1), (2, 0), (1, 4), (1, 3), (1, 2),
                (1, 1), (1, 0), (0, 3), (0, 2), (0, 1), (0, 0)]
    assert example == expected
    assert sum(expected[1]) == 2 and sum(expected[2]) == 5
    reset_lengths = []
    for M in range(9):
        states = [(1, 0), (0, M)]
        while states[-1] != (0, 0):
            a, b = states[-1]
            assert a == 0 and b > 0
            states.append((0, b - 1))
        assert len(states) - 1 == M + 1
        assert all(lex_less_manual(nxt, state)
                   for state, nxt in zip(states, states[1:]))
        reset_lengths.append(M + 1)
    print(f"lexicographic_comparisons_checked: {comparisons}")
    print(f"lexicographic_machine_starts_checked: {starts_checked}; "
          f"(2,1) steps={len(example) - 1}; orbit={example}")
    print(f"lexicographic_reset_lengths_checked: {reset_lengths}")


# ---------- M5-6: Euclid, with a naive-divisor reference ----------

def euclid_states(a, b):
    assert a >= b > 0
    states = [(a, b)]
    x, y = a, b
    while y > 0:
        x, y = y, x % y
        states.append((x, y))
    return states


def check_euclid():
    pairs_checked = 0
    state_checks = 0
    for a in range(1, 101):
        for b in range(1, a + 1):
            states = euclid_states(a, b)
            expected_gcd = gcd_by_scan(a, b)
            assert states[-1] == (expected_gcd, 0)
            assert len(states) - 1 <= b
            for x, y in states:
                assert x >= y >= 0
                assert gcd_by_scan(x, y) == expected_gcd
                state_checks += 1
            pairs_checked += 1
    example = euclid_states(252, 105)
    assert example == [(252, 105), (105, 42), (42, 21), (21, 0)]
    assert gcd_by_scan(252, 105) == 21
    print(f"euclid_input_pairs_checked: {pairs_checked}; state_checks: {state_checks}")
    print(f"euclid_fixed_example: {example}; steps={len(example) - 1}; gcd=21")


# ---------- M5-7: weighted telescoping ----------

def weighted_direct(a_values, b_values, x0, n):
    x = Fraction(x0)
    for j in range(n):
        x = a_values[j] * x + b_values[j]
    return x


def weighted_closed_form(a_values, b_values, x0, n):
    P = Fraction(1)
    total = Fraction(x0)
    for j in range(n):
        P *= a_values[j]
        assert P != 0
        total += b_values[j] / P
    # Recompute P_n independently as a fresh product, not by reusing the loop P.
    P_n = Fraction(1)
    for j in range(n):
        P_n *= a_values[j]
    return P_n * total


def check_weighted_telescoping():
    N = 12
    families = [
        ([Fraction(j + 1) for j in range(N)],
         [Fraction(factorial(j + 1)) for j in range(N)]),
        ([Fraction(2) for _ in range(N)],
         [Fraction(j * j - 2, 3) for j in range(N)]),
        ([Fraction((j % 3) + 1, (j % 2) + 1) for j in range(N)],
         [Fraction((-1) ** j * (j + 2), 2) for j in range(N)]),
        ([Fraction((-1) ** j * (j + 2), 2) for j in range(N)],
         [Fraction(3 - j, 4) for j in range(N)]),
    ]
    comparisons = 0
    for a_values, b_values in families:
        assert all(a != 0 for a in a_values)
        for x0 in range(-2, 3):
            for n in range(N + 1):
                direct = weighted_direct(a_values, b_values, x0, n)
                closed = weighted_closed_form(a_values, b_values, x0, n)
                assert direct == closed
                comparisons += 1
    for n in range(21):
        lhs = sum(k * factorial(k) for k in range(n + 1))
        assert lhs == factorial(n + 1) - 1
    a0, b0 = families[0]
    fixed = [weighted_direct(a0, b0, 2, n) for n in range(7)]
    assert fixed == list(map(Fraction, [2, 3, 8, 30, 144, 840, 5760]))
    assert all(weighted_closed_form(a0, b0, 2, n) == factorial(n) * (n + 2)
               for n in range(13))
    assert all(weighted_closed_form(a0, b0, 1, n) == factorial(n + 1)
               for n in range(13))
    print(f"weighted_recurrence_closed_form_checks: {comparisons}")
    print(f"factorial_telescoping_identities_checked: 21; fixed_orbit={fixed}")


# ---------- M5-8: affine normalization ----------

def affine_direct(a, b, x0, n):
    x = Fraction(x0)
    for _ in range(n):
        x = a * x + b
    return x


def affine_closed_form(a, b, x0, n):
    a, b, x0 = Fraction(a), Fraction(b), Fraction(x0)
    if a == 1:
        return x0 + n * b
    fixed = b / (1 - a)
    return fixed + a ** n * (x0 - fixed)


def check_affine_normalization():
    comparisons = 0
    a_values = [Fraction(-3), Fraction(-1), Fraction(-1, 2), Fraction(0),
                Fraction(1, 2), Fraction(1), Fraction(2), Fraction(3),
                Fraction(5)]
    for a in a_values:
        for b_int in range(-3, 4):
            for x0_int in range(-2, 3):
                for n in range(16):
                    direct = affine_direct(a, b_int, x0_int, n)
                    closed = affine_closed_form(a, b_int, x0_int, n)
                    assert direct == closed
                    comparisons += 1
    fixed = [affine_direct(3, 2, 0, n) for n in range(7)]
    assert fixed == list(map(Fraction, [0, 2, 8, 26, 80, 242, 728]))
    assert all(affine_closed_form(5, -8, 3, n) == 2 + 5 ** n
               for n in range(20))
    print(f"affine_closed_form_checks: {comparisons}; fixed_orbit={fixed}")
    print("affine_exercise_R5-10: x_n=2+5^n checked for n=0,...,19")


# ---------- M5-9: semiconjugacy ----------

def semiconjugate_parameter(u):
    u = Fraction(u)
    assert u != 0
    return u + 1 / u


def square_minus_two_orbit(x0, n):
    x = Fraction(x0)
    states = [x]
    for _ in range(n):
        x = x * x - 2
        states.append(x)
    return states


def semiconjugate_closed_form(u0, n):
    exponent = 2 ** n
    u0 = Fraction(u0)
    return u0 ** exponent + u0 ** (-exponent)


def canonical_parameters_from_orbit(next_state, start, state_bound):
    seen = {}
    state = start
    for n in range(state_bound + 1):
        if state in seen:
            mu = seen[state]
            return mu, n - mu
        seen[state] = n
        state = next_state(state)
    raise AssertionError("no repetition within the supplied finite-state bound")


def check_semiconjugacy_and_modular_exercise():
    comparisons = 0
    for u0 in [Fraction(1, 2), Fraction(2), Fraction(3), Fraction(-2),
               Fraction(1, 3), Fraction(1)]:
        assert semiconjugate_parameter(u0) == semiconjugate_parameter(1 / u0)
        direct = square_minus_two_orbit(semiconjugate_parameter(u0), 7)
        for n, x_n in enumerate(direct):
            assert x_n == semiconjugate_closed_form(u0, n)
            comparisons += 1
    fixed = square_minus_two_orbit(Fraction(5, 2), 3)
    assert fixed == [Fraction(5, 2), Fraction(17, 4),
                     Fraction(257, 16), Fraction(65537, 256)]
    for u in [Fraction(-3), Fraction(-1, 2), Fraction(0), Fraction(1, 2),
              Fraction(1), Fraction(3)]:
        if u != 0:
            value = u * u - u + 1
            assert value == (u - Fraction(1, 2)) ** 2 + Fraction(3, 4)
            assert value > 0
    # R5-11: all six residues are scanned for a fixed point.
    f = lambda x: (3 * x + 1) % 6
    assert all(f(x) != x for x in range(6))
    orbit = [0]
    for _ in range(4):
        orbit.append(f(orbit[-1]))
    assert orbit == [0, 1, 4, 1, 4]
    assert canonical_parameters_from_orbit(f, 0, 6) == (1, 2)
    print(f"semiconjugacy_closed_form_checks: {comparisons}; fixed_orbit={fixed}")
    print(f"modular_R5-11: orbit={orbit}; canonical_parameters=(1, 2); "
          "all 6 residues checked for absence of fixed points")


def main():
    check_invariants_and_jugs()
    check_integer_stabilization()
    check_descent_and_potentials()
    check_sorting_potential()
    check_lexicographic_descent()
    check_euclid()
    check_weighted_telescoping()
    check_affine_normalization()
    check_semiconjugacy_and_modular_exercise()
    print("FINITE_COMPUTED local only; finite enumeration and truncated orbits "
          "do not prove universal statements.")
    print("ALL ASSERTIONS PASSED / 全部断言通过")
    print("ALL ROUND-5 CHECKS PASSED / 第5轮全部检查通过")


if __name__ == "__main__":
    main()
