#!/usr/bin/env python3
"""B2 Round 4: exact, local checks for integers, residues, and recurrences.

Every result is FINITE_COMPUTED local.  No finite enumeration is promoted to
a universal theorem.  Reference paths intentionally differ from tested paths:
brute-force inverses, direct recurrence iteration, built-in exact modular
exponentiation, and naive adjacent-pair Fibonacci iteration.
"""

from itertools import product
from math import gcd


def least_residue_by_search(a, m):
    """Reference division: search the m possible residues by divisibility."""
    for r in range(m):
        if (a - r) % m == 0:
            q = (a - r) // m
            assert a == m * q + r
            return q, r
    raise AssertionError("no residue found")


def extended_euclid_residue(a, m):
    """Chapter algorithm, returning gcd and coefficients for (a mod m, m)."""
    R, r = a % m, m
    S, s = 1, 0
    T, t = 0, 1
    while r != 0:
        q = R // r
        R, r = r, R - q * r
        S, s = s, S - q * s
        T, t = t, T - q * t
    return R, S, T


def inverse_by_scan(a, m):
    """Independent reference: inspect all residues."""
    inverses = [u for u in range(m) if (a * u) % m == 1 % m]
    assert len(inverses) <= 1
    return inverses[0] if inverses else None


def fast_power_left(a, n, m):
    """Tested left-to-right binary method, with an exact operation counter."""
    if n == 0:
        return 1 % m, 0, []
    r, e = 1 % m, 0
    multiplications = 0
    trace = []
    for bit in bin(n)[2:]:
        r = (r * r) % m
        multiplications += 1
        e *= 2
        if bit == "1":
            r = (a * r) % m
            multiplications += 1
            e += 1
        trace.append((e, r))
    assert e == n
    return r, multiplications, trace


def canonical_parameters(next_state, start, state_bound):
    """First-repetition reference; independent of all matrix algorithms."""
    seen = {}
    state = start
    n = 0
    while state not in seen:
        assert n < state_bound
        seen[state] = n
        state = next_state(state)
        n += 1
    mu = seen[state]
    return mu, n - mu, n


def affine_step(x, a, b, m):
    return (a * x + b) % m


def affine_closed_form(a, b, x0, n, m):
    """Independent finite-sum formula using built-in exact modular powers."""
    geometric = sum(pow(a, j, m) for j in range(n)) % m
    return (pow(a, n, m) * x0 + b * geometric) % m


def recurrence_step(state, coefficients, m):
    """Direct shift-register recurrence; no matrix code is used here."""
    k = len(coefficients)
    new = sum(coefficients[j] * state[j] for j in range(k)) % m
    return tuple(state[1:]) + (new,)


def companion_matrix(coefficients, m):
    k = len(coefficients)
    A = [[0] * k for _ in range(k)]
    for i in range(k - 1):
        A[i][i + 1] = 1
    A[-1] = [c % m for c in coefficients]
    return A


def matrix_multiply(A, B, m):
    k = len(A)
    assert all(len(row) == k for row in A)
    assert len(B) == k and all(len(row) == k for row in B)
    return [
        [sum(A[i][t] * B[t][j] for t in range(k)) % m for j in range(k)]
        for i in range(k)
    ]


def identity_matrix(k):
    return [[int(i == j) for j in range(k)] for i in range(k)]


def matrix_power(A, n, m):
    """Tested binary matrix power, including a matrix-multiplication counter."""
    k = len(A)
    R = identity_matrix(k)
    B = [row[:] for row in A]
    count = 0
    e = n
    while e > 0:
        if e & 1:
            R = matrix_multiply(R, B, m)
            count += 1
        B = matrix_multiply(B, B, m)
        count += 1
        e //= 2
    return R, count


def matrix_vector(A, v, m):
    return tuple(sum(A[i][j] * v[j] for j in range(len(v))) % m
                 for i in range(len(A)))


def direct_state(start, coefficients, m, n):
    state = tuple(start)
    for _ in range(n):
        state = recurrence_step(state, coefficients, m)
    return state


def fibonacci_pair_naive(n, m):
    """Independent reference for fast doubling."""
    u, v = 0, 1 % m
    for _ in range(n):
        u, v = v, (u + v) % m
    return u, v


def fibonacci_pair_fast(n, m):
    """Tested doubling algorithm, with an exact multiplication counter."""
    if n == 0:
        return (0, 1 % m), 0
    u, v, e = 0, 1 % m, 0
    multiplications = 0
    for bit in bin(n)[2:]:
        p = (u * (2 * v - u)) % m
        q = (u * u + v * v) % m
        multiplications += 3
        if bit == "0":
            u, v = p, q
            e = 2 * e
        else:
            u, v = q, (p + q) % m
            e = 2 * e + 1
    assert e == n
    return (u, v), multiplications


def fibonacci_integer_prefix(last):
    F = [0, 1]
    while len(F) <= last:
        F.append(F[-1] + F[-2])
    return F


def check_division_and_congruence():
    division_cases = 0
    for m in range(2, 31):
        for a in range(-200, 201):
            q, r = least_residue_by_search(a, m)
            assert (q, r) == divmod(a, m)
            assert 0 <= r < m
            division_cases += 1

    congruence_cases = 0
    for m in range(2, 16):
        for a in range(-15, 16):
            for b in range(-15, 16):
                assert ((a - b) % m == 0) == ((a % m) == (b % m))
                for u in range(-2, 3):
                    for v in range(-2, 3):
                        aa = a + m * u
                        bb = b + m * v
                        assert (aa + bb) % m == (a + b) % m
                        assert (aa - bb) % m == (a - b) % m
                        assert (aa * bb) % m == (a * b) % m
                        congruence_cases += 1
    return division_cases, congruence_cases


def check_inverses():
    cases = 0
    invertible_cases = 0
    for m in range(2, 51):
        for a in range(-60, 61):
            g, s, t = extended_euclid_residue(a, m)
            a0 = a % m
            assert g == gcd(a0, m)
            assert s * a0 + t * m == g
            reference = inverse_by_scan(a, m)
            if g == 1:
                assert reference is not None
                assert (a * s) % m == 1 % m
                assert s % m == reference
                for x in range(m):
                    for y in range(m):
                        if (a * x) % m == (a * y) % m:
                            assert x == y
                invertible_cases += 1
            else:
                assert reference is None
            cases += 1
    g, s, t = extended_euclid_residue(17, 43)
    assert (g, s % 43, t) == (1, 38, 2)
    assert (17 * 18) % 43 == 5
    assert extended_euclid_residue(11, 26)[1] % 26 == 19
    assert (11 * 3) % 26 == 7
    return cases, invertible_cases


def check_projection_and_affine():
    projection_cases = 0
    # These integer affine choices have genuinely periodic integer orbits.
    for m in range(2, 13):
        for a, b_values in [(-1, range(-3, 4)), (0, range(-3, 4)), (1, (0,))]:
            for b in b_values:
                for x0 in range(-4, 5):
                    original = canonical_parameters(
                        lambda x, a=a, b=b: a * x + b,
                        x0,
                        20,
                    )
                    projected = canonical_parameters(
                        lambda y, a=a, b=b, m=m: (a * y + b) % m,
                        x0 % m,
                        m,
                    )
                    mu, lam, _ = original
                    mub, lamb, _ = projected
                    assert mub <= mu
                    assert lam % lamb == 0
                    projection_cases += 1

    # Squaring examples: periodic only at the three explicitly selected starts.
    for m in range(2, 21):
        for x0 in (-1, 0, 1):
            original = canonical_parameters(lambda x: x * x, x0, 10)
            projected = canonical_parameters(lambda y: (y * y) % m, x0 % m, m)
            assert projected[0] <= original[0]
            assert original[1] % projected[1] == 0
            projection_cases += 1

    assert canonical_parameters(lambda x: -x, 1, 10)[:2] == (0, 2)
    assert canonical_parameters(lambda x: -x % 2, 1, 2)[:2] == (0, 1)
    assert canonical_parameters(lambda x: x * x, -1, 10)[:2] == (1, 1)
    assert canonical_parameters(lambda x: (x * x) % 2, 1, 2)[:2] == (0, 1)
    assert canonical_parameters(lambda y: (2 * y) % 8, 1, 8)[:2] == (3, 1)
    assert (0 - 2) % 2 == 0 and (0 // 2 - 2 // 2) % 2 != 0

    formula_cases = 0
    for m in range(2, 16):
        starts = sorted(set([-2, -1, 0, 1, 2, m - 1]))
        for a in range(m):
            for b in range(m):
                for x0 in starts:
                    x = x0 % m
                    for n in range(21):
                        assert x == affine_closed_form(a, b, x0, n, m)
                        formula_cases += 1
                        x = affine_step(x, a, b, m)
    assert affine_closed_form(1, 5, 2, 7, 12) == 1
    assert affine_closed_form(1, 7, 4, 100, 15) == 14

    affine_maps = 0
    affine_orbits = 0
    for m in range(2, 15):
        states = list(range(m))
        for a in range(m):
            for b in range(m):
                images = [affine_step(x, a, b, m) for x in states]
                bijective = len(set(images)) == m
                all_pure = True
                for x0 in states:
                    mu, _, _ = canonical_parameters(
                        lambda x, a=a, b=b, m=m: affine_step(x, a, b, m),
                        x0,
                        m,
                    )
                    all_pure = all_pure and (mu == 0)
                    affine_orbits += 1
                assert bijective == (gcd(a, m) == 1)
                assert all_pure == bijective
                affine_maps += 1

    orbit8 = []
    x = 0
    for _ in range(9):
        orbit8.append(x)
        x = affine_step(x, 5, 3, 8)
    assert orbit8 == [0, 3, 2, 5, 4, 7, 6, 1, 0]
    assert canonical_parameters(lambda x: affine_step(x, 5, 3, 8), 0, 8)[:2] == (0, 8)
    assert canonical_parameters(lambda x: affine_step(x, 2, 1, 4), 0, 4)[:2] == (2, 1)
    assert affine_step(1, 2, 1, 4) == affine_step(3, 2, 1, 4) == 3
    assert canonical_parameters(lambda x: affine_step(x, 5, 1, 12), 0, 12)[:2] == (0, 4)
    assert canonical_parameters(lambda x: affine_step(x, 3, 1, 12), 0, 12)[:2] == (1, 2)
    assert affine_step(0, 3, 1, 12) == affine_step(4, 3, 1, 12) == 1
    return projection_cases, formula_cases, affine_maps, affine_orbits


def check_fast_power():
    cases = 0
    max_count = 0
    for m in range(2, 26):
        for a in range(-20, 21):
            for n in range(131):
                value, count, _ = fast_power_left(a, n, m)
                assert value == pow(a, n, m)
                if n > 0:
                    L = n.bit_length()
                    h = n.bit_count()
                    assert count == L + h
                    assert count <= 2 * L
                else:
                    assert count == 0
                max_count = max(max_count, count)
                cases += 1
    value, count, trace = fast_power_left(3, 101, 7)
    assert value == 5 and count == 11
    assert [r for _, r in trace] == [3, 6, 1, 1, 3, 2, 5]
    assert [e for e, _ in trace] == [1, 3, 6, 12, 25, 50, 101]
    value127, count127, _ = fast_power_left(7, 127, 20)
    assert (value127, count127) == (3, 14)
    assert pow(7, 4, 20) == 1 and (127 - 3) % 4 == 0
    return cases, max_count


def recurrence_families():
    for k, moduli in ((1, range(2, 9)), (2, range(2, 6)), (3, range(2, 5))):
        for m in moduli:
            for coefficients in product(range(m), repeat=k):
                yield k, m, tuple(coefficients)


def check_recurrences_and_matrices():
    instances = 0
    orbits = 0
    one_step_checks = 0
    matrix_vector_checks = 0
    for k, m, coefficients in recurrence_families():
        states = list(product(range(m), repeat=k))
        A = companion_matrix(coefficients, m)
        bound = m ** k

        images = [recurrence_step(s, coefficients, m) for s in states]
        bijective = len(set(images)) == bound
        assert bijective == (gcd(coefficients[0], m) == 1)

        all_pure = True
        for s in states:
            assert recurrence_step(s, coefficients, m) == matrix_vector(A, s, m)
            one_step_checks += 1
            mu, lam, first_repeat = canonical_parameters(
                lambda state, c=coefficients, m=m: recurrence_step(state, c, m),
                s,
                bound,
            )
            assert mu + lam == first_repeat <= bound
            all_pure = all_pure and (mu == 0)
            orbits += 1
        assert all_pure == bijective

        selected_states = sorted(set([
            tuple([0] * k),
            tuple([1] + [0] * (k - 1)),
            tuple([m - 1] * k),
        ]))
        for n in (0, 1, 2, 3, 4, 5, 7, 8, 12):
            P, matrix_count = matrix_power(A, n, m)
            assert matrix_count <= 2 * max(1, n.bit_length())
            for s in selected_states:
                assert matrix_vector(P, s, m) == direct_state(s, coefficients, m, n)
                matrix_vector_checks += 1
        instances += 1

    # Fixed running example C: a_{n+2} = 5 a_{n+1} - 6 a_n (mod 7).
    coefficients = (1, 5)  # -6 and 5 modulo 7
    start = (2, 5)
    A = companion_matrix(coefficients, 7)
    assert A == [[0, 1], [1, 5]]
    sequence = [direct_state(start, coefficients, 7, n)[0] for n in range(12)]
    assert sequence == [2, 5, 6, 0, 6, 2, 2, 5, 6, 0, 6, 2]
    assert canonical_parameters(
        lambda s: recurrence_step(s, coefficients, 7), start, 49
    )[:2] == (0, 6)
    A6, _ = matrix_power(A, 6, 7)
    A10, _ = matrix_power(A, 10, 7)
    assert A6 == identity_matrix(2)
    assert A10 == [[5, 2], [2, 1]]
    assert matrix_vector(A10, start, 7) == (6, 2)

    # D4-E8 and D4-E9 fixed checks.
    c3 = (3, 2, 1)
    s0 = (1, 0, 2)
    s1 = direct_state(s0, c3, 5, 1)
    s2 = direct_state(s0, c3, 5, 2)
    assert (s1, s2) == ((0, 2, 0), (2, 0, 4))
    c2 = (2, 2)
    assert recurrence_step((0, 0), c2, 4) == (0, 0)
    assert recurrence_step((2, 0), c2, 4) == (0, 0)
    return (instances, orbits, one_step_checks, matrix_vector_checks,
            sequence, A6, A10)


def check_fibonacci():
    pair_cases = 0
    max_multiplications = 0
    for m in range(2, 31):
        for n in range(251):
            fast, count = fibonacci_pair_fast(n, m)
            assert fast == fibonacci_pair_naive(n, m)
            if n > 0:
                assert count == 3 * n.bit_length()
            else:
                assert count == 0
            max_multiplications = max(max_multiplications, count)
            pair_cases += 1

    F = fibonacci_integer_prefix(202)
    for r in range(101):
        assert F[2 * r] == F[r] * (2 * F[r + 1] - F[r])
        assert F[2 * r + 1] == F[r] ** 2 + F[r + 1] ** 2
    assert (F[20], F[21]) == (6765, 10946)
    assert (F[20] % 1000, F[21] % 1000) == (765, 946)
    assert (F[24], F[25]) == (46368, 75025)
    assert (F[24] % 1000, F[25] % 1000) == (368, 25)

    # Q^n formula, checked modulo several fixed moduli against naive pairs.
    Q = [[1, 1], [1, 0]]
    matrix_formula_cases = 0
    for m in (2, 5, 6, 7, 1000):
        for n in range(1, 41):
            P, _ = matrix_power(Q, n, m)
            expected = [
                [F[n + 1] % m, F[n] % m],
                [F[n] % m, F[n - 1] % m],
            ]
            assert P == expected
            matrix_formula_cases += 1

    fib6 = canonical_parameters(
        lambda s: (s[1], (s[0] + s[1]) % 6), (0, 1), 36
    )
    assert fib6[:2] == (0, 24)
    prefix6 = [fibonacci_pair_naive(n, 6)[0] for n in range(26)]
    assert prefix6 == [0, 1, 1, 2, 3, 5, 2, 1, 3, 4, 1, 5, 0,
                       5, 5, 4, 3, 1, 4, 5, 3, 2, 5, 1, 0, 1]
    states6 = [fibonacci_pair_naive(n, 6) for n in range(24)]
    assert len(set(states6)) == 24
    assert fibonacci_pair_naive(24, 6) == (0, 1)

    _, trace20_count = fibonacci_pair_fast(20, 1000)
    assert trace20_count == 15  # 20 = (10100)_2, L = 5.
    return pair_cases, max_multiplications, matrix_formula_cases, fib6


def main():
    division_cases, congruence_cases = check_division_and_congruence()
    inverse_cases, invertible_cases = check_inverses()
    projection_cases, formula_cases, affine_maps, affine_orbits = check_projection_and_affine()
    power_cases, max_power_count = check_fast_power()
    (recurrence_instances, recurrence_orbits, one_step_checks,
     matrix_vector_checks, sequence, A6, A10) = check_recurrences_and_matrices()
    pair_cases, max_fibonacci_count, matrix_formula_cases, fib6 = check_fibonacci()

    print(f"division_cases_checked: {division_cases}")
    print(f"congruence_instances_checked: {congruence_cases}")
    print(f"modular_inverse_cases_checked: {inverse_cases}; invertible: {invertible_cases}")
    print(f"periodic_projection_cases_checked: {projection_cases}")
    print(f"affine_closed_form_checks: {formula_cases}")
    print(f"affine_maps_checked: {affine_maps}; affine_orbits_checked: {affine_orbits}")
    print(f"fast_power_cases_checked: {power_cases}; max_multiplications_observed: {max_power_count}")
    print(f"recurrence_instances_checked: {recurrence_instances}; state_orbits_checked: {recurrence_orbits}")
    print(f"companion_one_step_checks: {one_step_checks}")
    print(f"matrix_power_vs_direct_recurrence_checks: {matrix_vector_checks}")
    print(f"running_example_C_first_12_terms: {sequence}")
    print(f"running_example_C_A6: {A6}; A10: {A10}; A10_times_s0: (6, 2)")
    print(f"fibonacci_adjacent_pair_cases_checked: {pair_cases}; max_multiplications_observed: {max_fibonacci_count}")
    print(f"fibonacci_Q_matrix_cases_checked: {matrix_formula_cases}")
    print(f"fibonacci_mod6_state_parameters: mu={fib6[0]}, lambda={fib6[1]}, first_repeat={fib6[2]}")
    print("fixed_values: 3^101 mod 7 = 5; 7^127 mod 20 = 3; F20/F21 = 6765/10946; F24/F25 = 46368/75025")
    print("FINITE_COMPUTED local only; finite enumeration does not prove universal statements.")
    print("ALL ASSERTIONS PASSED / 全部断言通过")
    print("ALL ROUND-4 CHECKS PASSED / 第4轮全部检查通过")


if __name__ == "__main__":
    main()
