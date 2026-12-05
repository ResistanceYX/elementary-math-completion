#!/usr/bin/env python3
"""Exact finite checks for B2 Round 6.

Only Python's standard library is used.  Fraction arithmetic is exact.
No real-completeness, continuity, Sharkovskii, Banach-existence, or
Hamel-basis assertion is proved by this program.
"""

from fractions import Fraction
from functools import cmp_to_key
from math import gcd
from itertools import product

F = Fraction


def tent(x):
    """Branch implementation under test."""
    assert 0 <= x <= 1
    if x < F(1, 2):
        return 2 * x
    return 2 - 2 * x


def tent_grid_reference(k, m):
    """Independent integer-numerator formulas on G_m."""
    assert 0 <= k <= m and m > 0
    numerator = 2 * k if 2 * k < m else 2 * (m - k)
    return F(numerator, m)


def first_repeat(f, x0, limit):
    """Dictionary implementation under test; returns mu, lambda, prefix."""
    seen = {}
    orbit = []
    x = x0
    for t in range(limit + 1):
        if x in seen:
            mu = seen[x]
            lam = t - mu
            assert lam > 0
            return mu, lam, orbit + [x]
        seen[x] = t
        orbit.append(x)
        x = f(x)
    raise AssertionError("no repetition within the finite-state bound")


def first_repeat_reference(f, x0, size):
    """Independent list-and-nested-scan first-repetition construction."""
    orbit = [x0]
    for t in range(1, size + 1):
        nxt = f(orbit[-1])
        for s in range(t):
            if orbit[s] == nxt:
                return s, t - s, orbit + [nxt]
        orbit.append(nxt)
    raise AssertionError("finite pigeonhole bound failed")


def check_first_repetition():
    map_count = 0
    start_count = 0
    transition_count = 0
    for values in product(range(4), repeat=4):
        def f(x, values=values):
            return values[x]
        map_count += 1
        for x0 in range(4):
            start_count += 1
            got = first_repeat(f, x0, 4)
            ref = first_repeat_reference(f, x0, 4)
            assert got == ref
            mu, lam, orbit = got
            assert 0 <= mu and 1 <= lam and mu + lam <= 4
            assert len(orbit) == mu + lam + 1
            assert len(set(orbit[:-1])) == mu + lam
            assert orbit[mu + lam] == orbit[mu]
            for i in range(mu + lam):
                assert f(orbit[i]) == orbit[i + 1]
                transition_count += 1
            for d in range(1, lam):
                assert orbit[mu + d] != orbit[mu]
            if mu:
                assert orbit[mu - 1 + lam] != orbit[mu - 1]
            extended = [x0]
            for _ in range(mu + 2 * lam + 5):
                extended.append(f(extended[-1]))
            for n in range(mu, len(extended) - lam):
                assert extended[n + lam] == extended[n]
    print(f"finite_maps_checked: {map_count}; starts: {start_count}; transitions: {transition_count}")

    def rho_example(x):
        return {0: 1, 1: 2, 2: 1}[x]
    assert first_repeat(rho_example, 0, 3)[:2] == (1, 2)
    assert first_repeat(rho_example, 1, 3)[:2] == (0, 2)
    print("R6-3_first_repetition: from_0=(1,2); from_1=(0,2); noninjective map checked")


def check_tent_and_grids():
    grid_points = 0
    for m in range(1, 41):
        for k in range(m + 1):
            x = F(k, m)
            y = tent(x)
            ref = tent_grid_reference(k, m)
            assert y == ref
            assert 0 <= y <= 1
            assert y.denominator == m or m % y.denominator == 0
            assert (y * m).denominator == 1
            grid_points += 1
    assert tent(F(1, 5)) == F(2, 5)
    mu, lam, orbit = first_repeat(tent, F(1, 5), 6)
    assert (mu, lam) == (1, 2)
    assert orbit == [F(1, 5), F(2, 5), F(4, 5), F(2, 5)]
    grid_orbits = 0
    for m in range(1, 26):
        def f(x):
            return tent(x)
        for k in range(m + 1):
            mu, lam, orbit = first_repeat(f, F(k, m), m + 1)
            assert mu + lam <= m + 1
            assert len(set(orbit[:-1])) == mu + lam
            grid_orbits += 1
    print(f"tent_grid_points_checked: {grid_points}; denominators: 1..40; every grid invariant")
    fixed_tent_orbit = [F(1, 5), F(2, 5), F(4, 5), F(2, 5)]
    print(f"tent_finite_grid_orbits_checked: {grid_orbits}; R6-1 orbit={fixed_tent_orbit}; canonical=(1,2)")


def rotation(alpha, x):
    """Two-branch implementation under test."""
    assert 0 < alpha < 1 and 0 <= x < 1
    if x < 1 - alpha:
        return x + alpha
    return x + alpha - 1


def rotation_reference(p, q, x0, n):
    """Independent formula using integer floor of an exact Fraction."""
    y = x0 + F(n * p, q)
    return y - (y.numerator // y.denominator)


def check_rotations():
    parameter_sets = 0
    orbit_checks = 0
    for q in range(2, 21):
        for p in range(1, q):
            if gcd(p, q) != 1:
                continue
            alpha = F(p, q)
            for x0 in (F(0), F(1, q + 1), F(1, 2 * q + 1)):
                parameter_sets += 1
                x = x0
                first_return = None
                for n in range(0, 2 * q + 1):
                    assert x == rotation_reference(p, q, x0, n)
                    if n > 0 and x == x0 and first_return is None:
                        first_return = n
                    if n < q and n > 0:
                        assert x != x0
                    x = rotation(alpha, x)
                    orbit_checks += 1
                assert first_return == q
                assert rotation_reference(p, q, x0, q) == x0
    x7 = rotation_reference(2, 5, F(1, 10), 7)
    assert x7 == F(9, 10)
    print(f"rational_rotation_starts_checked: {parameter_sets}; exact_term_checks: {orbit_checks}; least period=q in every case")
    print(f"R6-2_rotation: alpha=2/5; x0=1/10; period=5; x7={x7}")


def cobweb(f, x0, steps, include_terminal=False):
    orbit = [x0]
    for _ in range(steps):
        orbit.append(f(orbit[-1]))
    vertices = []
    for n in range(steps):
        vertices.append((orbit[n], orbit[n]))
        vertices.append((orbit[n], orbit[n + 1]))
    if include_terminal:
        vertices.append((orbit[steps], orbit[steps]))
    return orbit, vertices


def check_cobwebs():
    half = lambda x: (x + 1) / 2
    orbit, vertices = cobweb(half, F(0), 3)
    assert orbit == [F(0), F(1, 2), F(3, 4), F(7, 8)]
    assert vertices == [
        (F(0), F(0)), (F(0), F(1, 2)),
        (F(1, 2), F(1, 2)), (F(1, 2), F(3, 4)),
        (F(3, 4), F(3, 4)), (F(3, 4), F(7, 8)),
    ]
    reflect = lambda x: 1 - x
    orbit2, vertices2 = cobweb(reflect, F(1, 4), 2, include_terminal=True)
    assert orbit2 == [F(1, 4), F(3, 4), F(1, 4)]
    assert vertices2[:5] == [
        (F(1, 4), F(1, 4)), (F(1, 4), F(3, 4)),
        (F(3, 4), F(3, 4)), (F(3, 4), F(1, 4)),
        (F(1, 4), F(1, 4)),
    ]
    print(f"cobweb_vertices_checked: {len(vertices) + 5}; affine_prefix={orbit}; R6-4_orbit={orbit2}")
    print("cobweb_scope: exact vertices only; no convergence assertion")


def affine_with_fixed_point(q, xstar, x):
    return q * x + (1 - q) * xstar


def check_contractions():
    qs = [F(1, 2), F(1, 3), F(2, 3), F(3, 4), F(1, 10)]
    starts = [F(k, 7) for k in range(-7, 15)]
    xstar = F(5, 7)
    orbit_cases = 0
    tail_checks = 0
    residual_checks = 0
    for q in qs:
        for x0 in starts:
            orbit = [x0]
            for _ in range(25):
                orbit.append(affine_with_fixed_point(q, xstar, orbit[-1]))
            d0 = abs(orbit[1] - orbit[0])
            for n in range(17):
                assert abs(orbit[n] - xstar) <= q ** n * abs(x0 - xstar)
                x = orbit[n]
                residual = abs(x - affine_with_fixed_point(q, xstar, x))
                assert abs(x - xstar) <= residual / (1 - q)
                residual_checks += 1
                for m in range(9):
                    bound = q ** n * (1 - q ** m) / (1 - q) * d0
                    assert abs(orbit[n + m] - orbit[n]) == abs(
                        q ** n * (1 - q ** m) * (x0 - xstar)
                    )
                    assert abs(orbit[n + m] - orbit[n]) <= bound
                    assert bound <= q ** n / (1 - q) * d0
                    tail_checks += 1
            orbit_cases += 1
    f = lambda x: (x + 1) / 2
    x = F(3, 4)
    assert abs(x - f(x)) / (1 - F(1, 2)) == F(1, 4)
    assert abs(x - 1) == F(1, 4)
    x = F(99, 100)
    assert f(x) == F(199, 200)
    assert abs(x - f(x)) == F(1, 200)
    print(f"conditional_contraction_orbits_checked: {orbit_cases}; finite_tail_bounds: {tail_checks}; residual_bounds: {residual_checks}")
    print("R6-5_residual: 1/4 with equality; M6-4_stopping_certificate_at_99/100: residual=1/200")


def gap_map(x):
    return x - (x * x - 2) / 4


def check_rational_existence_gap():
    grid = sorted({F(k, d) for d in range(2, 41) for k in range(0, 3 * d + 1)
                   if 1 <= F(k, d) <= F(3, 2)})
    assert grid and F(1) in grid and F(3, 2) in grid
    for x in grid:
        y = gap_map(x)
        assert 1 <= x <= F(3, 2)
        assert 1 <= y <= F(3, 2)
        assert F(5, 4) <= y <= F(23, 16)
        assert y != x
    pair_checks = 0
    for x in grid:
        for y in grid:
            identity = (x - y) * (1 - (x + y) / 4)
            assert gap_map(x) - gap_map(y) == identity
            assert abs(gap_map(x) - gap_map(y)) <= abs(x - y) / 2
            pair_checks += 1
    assert gap_map(F(1)) == F(5, 4)
    assert gap_map(F(3, 2)) == F(23, 16)
    orbit = [F(1)]
    for _ in range(20):
        nxt = gap_map(orbit[-1])
        assert 1 <= nxt <= F(3, 2) and nxt != orbit[-1]
        orbit.append(nxt)
    print(f"rational_gap_grid_points_checked: {len(grid)}; ordered_pairs: {pair_checks}; 20-step orbit remains in S")
    print(f"R6-8_gap_endpoints: f(1)={gap_map(F(1))}; f(3/2)={gap_map(F(3,2))}; finite f(x)!=x checks only")
    print("rational_gap_scope: no-fixed-point universality is proved by parity in the treatise, not by enumeration")


def ceiling_fraction(x):
    return -((-x.numerator) // x.denominator)


def stopping_index(q, E0, eps):
    raw = q / (1 - q) * (E0 / eps - 1)
    return max(0, ceiling_fraction(raw))


def check_stopping_bounds():
    qs = [F(1, 2), F(1, 3), F(2, 3), F(3, 4), F(9, 10)]
    E0s = [F(0), F(1), F(3, 2), F(10)]
    epss = [F(1), F(1, 10), F(1, 1000), F(3, 100)]
    certificates = 0
    bernoulli_checks = 0
    for q in qs:
        h = (1 - q) / q
        assert q == 1 / (1 + h)
        for n in range(41):
            assert (1 + h) ** n >= 1 + n * h
            assert q ** n <= 1 / (1 + n * h)
            bernoulli_checks += 1
        for E0 in E0s:
            for eps in epss:
                N = stopping_index(q, E0, eps)
                assert isinstance(N, int) and N >= 0
                for n in (N, N + 1, N + 17):
                    assert q ** n * E0 <= eps
                    certificates += 1
    q, E0, eps = F(1, 2), F(1), F(1, 1000)
    N = stopping_index(q, E0, eps)
    minimum = next(n for n in range(N + 1) if q ** n * E0 <= eps)
    assert N == 999 and minimum == 10
    assert all(q ** n * E0 > eps for n in range(minimum))
    print(f"log_free_stopping_certificates_checked: {certificates}; Bernoulli_checks: {bernoulli_checks}")
    print(f"R6-7_stopping_bound: sufficient_N={N}; independently_scanned_minimum={minimum}")


def check_cauchy_rationals():
    values = sorted({F(k, d) for d in range(1, 9) for k in range(-8, 9)})
    equation_checks = 0
    for c in (F(-2), F(0), F(4), F(7, 3)):
        f = lambda x, c=c: c * x
        for x in values:
            assert f(0) == 0
            assert f(-x) == -f(x)
            for n in range(-8, 9):
                assert f(n * x) == n * f(x)
            for y in values:
                assert f(x + y) == f(x) + f(y)
                equation_checks += 1
    f = lambda x: 4 * x
    assert f(F(-5, 6)) == F(-10, 3)
    assert 6 * f(F(5, 6)) == f(5) == 20
    print(f"rational_cauchy_additivity_checks: {equation_checks}; R6-11 value={f(F(-5,6))}")
    print("cauchy_scope: finite rational substitutions only; no real-regularity or Hamel-basis test")


def v2(n):
    exponent = 0
    while n % 2 == 0:
        exponent += 1
        n //= 2
    return exponent, n


def sharkovskii_before(m, n):
    """Arithmetic order comparator only; not an implementation of the theorem."""
    if m == n:
        return False
    em, om = v2(m)
    en, on = v2(n)
    m_pure = om == 1
    n_pure = on == 1
    if m_pure and n_pure:
        return em > en
    if m_pure:
        return False
    if n_pure:
        return True
    return (em, om) < (en, on)


def check_sharkovskii_arithmetic():
    items = [1, 2, 3, 4, 5, 6, 7, 8, 10, 12, 16, 20, 24]
    ordered = sorted(items, key=cmp_to_key(
        lambda a, b: -1 if sharkovskii_before(a, b) else (1 if sharkovskii_before(b, a) else 0)
    ))
    assert ordered == [3, 5, 7, 6, 10, 12, 20, 24, 16, 8, 4, 2, 1]
    assert sharkovskii_before(3, 6)
    assert not sharkovskii_before(6, 3)
    assert sharkovskii_before(6, 12)
    assert sharkovskii_before(12, 8)
    print(f"sharkovskii_arithmetic_order_checked: {ordered}")
    print("sharkovskii_scope: order arithmetic only; forcing and realization are not program-verified")


def main():
    check_first_repetition()
    check_tent_and_grids()
    check_rotations()
    check_cobwebs()
    check_contractions()
    check_rational_existence_gap()
    check_stopping_bounds()
    check_cauchy_rationals()
    check_sharkovskii_arithmetic()
    print("FINITE_COMPUTED local only; exact finite checks do not prove universal, analytic, or choice-based statements.")
    print("ALL ASSERTIONS PASSED / 全部断言通过")
    print("ALL ROUND-6 CHECKS PASSED / 第6轮全部检查通过")


if __name__ == "__main__":
    main()
