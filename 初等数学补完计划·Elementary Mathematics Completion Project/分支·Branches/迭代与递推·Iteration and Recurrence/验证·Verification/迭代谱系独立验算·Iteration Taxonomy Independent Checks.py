#!/usr/bin/env python3
"""Independent structural and exact finite checks for B2 Round 7.

Only Python's standard library is used.  The registry is encoded here
independently of the Markdown table.  Routing checks concern model
compatibility only.  They neither prove exhaustiveness nor award L1/L2/L3/L4.
Finite computations cover only the ranges printed in the actual output.
"""

from collections import Counter
from dataclasses import dataclass
from fractions import Fraction
from math import gcd, isqrt

F = Fraction


@dataclass(frozen=True)
class Unit:
    ident: str
    zone: str
    coords: tuple
    route: str
    refs: tuple

    @property
    def S(self): return self.coords[0]
    @property
    def R(self): return self.coords[1]
    @property
    def O(self): return self.coords[2]
    @property
    def A(self): return self.coords[3]
    @property
    def G(self): return self.coords[4]
    @property
    def E(self): return self.coords[5]
    @property
    def Q(self): return self.coords[6]
    @property
    def V(self): return self.coords[7]


def u(ident, zone, coords, route, *refs):
    return Unit(ident, zone, tuple(coords.split("; ")), route, tuple(refs))


REGISTRY = [
    u("I01", "B", "FINITE_SET; TOTAL_MAP; 1; AUTONOMOUS; DISCRETE; FINITE_TABLE; PERIOD; GENERAL_PROOF", "CORE_FINITE", "D3-P1", "D3-P2", "D3-P4"),
    u("I02", "B", "FINITE_RESIDUES; TOTAL_MAP; 1; AUTONOMOUS; ARITHMETIC; INTEGER_EXACT; PERIOD; GENERAL_PROOF", "CORE_FINITE", "D4-P5"),
    u("I03", "B", "FINITE_RESIDUES; TOTAL_MAP; 1; AUTONOMOUS; ARITHMETIC; INTEGER_EXACT; PERIOD; GENERAL_PROOF", "CORE_FINITE", "D4-P4", "D4-P5"),
    u("I04", "B", "FINITE_VECTORS; TOTAL_MAP; 2; AUTONOMOUS; ARITHMETIC; INTEGER_EXACT; PERIOD; GENERAL_PROOF", "CORE_FINITE", "D4-P7", "D4-P8", "D4-P9", "D4-P10"),
    u("I05", "B", "FINITE_VECTORS; TOTAL_MAP; 2; AUTONOMOUS; ARITHMETIC; INTEGER_EXACT; PERIOD; GENERAL_PROOF", "CORE_FINITE", "D4-P7"),
    u("I06", "B", "INTEGERS; TOTAL_MAP; 1; AUTONOMOUS; ARITHMETIC; INTEGER_EXACT; REPETITION; GENERAL_PROOF", "CORE_EXACT", "D7-P3-context"),
    u("I07", "B", "INTEGERS; TOTAL_MAP; 1; AUTONOMOUS; ARITHMETIC; INTEGER_EXACT; TERMINATION; GENERAL_PROOF", "CORE_TERMINATION", "D5-P3"),
    u("I08", "B", "INTEGERS; PARTIAL_MAP; 1; AUTONOMOUS; ARITHMETIC; INTEGER_EXACT; TERMINATION; GENERAL_PROOF", "CORE_PARTIAL", "D2-partial", "D5-P3"),
    u("I09", "B", "RATIONALS; TIME_DEPENDENT; 1; NONAUTONOMOUS; ARITHMETIC; FINITE_SEQUENCE_EXACT; CLOSED_FORM; GENERAL_PROOF", "CORE_NONAUTONOMOUS", "D5-P7"),
    u("I10", "B", "FINITE_SET; TOTAL_MAP; 1; AUTONOMOUS; PIECEWISE_AFFINE; RATIONAL_GRID; PERIOD; GENERAL_PROOF", "CORE_FINITE", "D6-P1", "D6-P2"),
    u("I11", "B", "RATIONAL_CIRCLE; TOTAL_MAP; 1; AUTONOMOUS; PIECEWISE_AFFINE; RATIONAL_EXACT; PERIOD; GENERAL_PROOF", "CORE_EXACT", "D6-P3"),
    u("I12", "B", "RATIONAL_INTERVAL; TOTAL_MAP; 1; AUTONOMOUS; LIPSCHITZ; RATIONAL_EXACT; FINITE_ERROR; GENERAL_PROOF", "CORE_EXACT", "D6-P4", "D6-P6"),
    u("I13", "E", "RATIONAL_INTERVAL; TOTAL_MAP; 1; AUTONOMOUS; LIPSCHITZ; RATIONAL_EXACT; FIXED_POINT_EXISTENCE; GENERAL_PROOF", "WARNING_EXISTENCE_GAP", "D6-P5"),
    u("I14", "B", "RATIONALS; FUNCTIONAL_EQUATION; NOT_APPLICABLE; NOT_APPLICABLE; ADDITIVE; RATIONAL_EXACT; ADDITIVE_SOLUTIONS; GENERAL_PROOF", "CORE_EXACT", "D6-P7"),
    u("I15", "A", "RATIONALS; TOTAL_MAP; 2; AUTONOMOUS; ARITHMETIC; RATIONAL_EXACT; CLOSED_FORM; GENERAL_PROOF", "CANONICAL_INTERFACE", "D2-P5", "D2-P6"),
    u("I16", "A", "POSITIVE_INTEGERS; TOTAL_MAP; NOT_APPLICABLE; AUTONOMOUS; ARITHMETIC; INTEGER_EXACT; CLOSED_FORM; GENERAL_PROOF", "CANONICAL_INTERFACE", "D2-P10", "D2-P11"),
    u("I17", "C", "REAL_INTERVAL; TOTAL_MAP; 1; AUTONOMOUS; C1_REAL; ABSTRACT_REAL; STABILITY; GENERAL_PROOF", "JUNCTION_REAL_ANALYSIS", "D6-J1"),
    u("I18", "C", "REAL_INTERVAL; SEQUENCE; NOT_APPLICABLE; NOT_APPLICABLE; ORDERED_REAL; ABSTRACT_REAL; STABILITY; GENERAL_PROOF", "JUNCTION_REAL_ANALYSIS", "D6-J2"),
    u("I19", "C", "COMPLETE_METRIC; TOTAL_MAP; 1; AUTONOMOUS; COMPLETE_SPACE; ABSTRACT_METRIC; FIXED_POINT_EXISTENCE; GENERAL_PROOF", "JUNCTION_COMPLETENESS", "D6-J3"),
    u("I20", "C", "REAL_INTERVAL; CONTINUOUS_MAP; 1; AUTONOMOUS; CONTINUOUS_REAL; ABSTRACT_REAL; GLOBAL_PERIODS; EXTERNAL_THEOREM", "JUNCTION_CONTINUOUS_INTERVAL", "D6-J4"),
    u("I21", "C", "REAL_NUMBERS; FUNCTIONAL_EQUATION; NOT_APPLICABLE; NOT_APPLICABLE; ADDITIVE; ABSTRACT_REAL; ADDITIVE_SOLUTIONS; EXTERNAL_THEOREM", "JUNCTION_CHOICE", "D6-J5"),
    u("I22", "C", "FINITE_DISTRIBUTIONS; STOCHASTIC_KERNEL; 1; AUTONOMOUS; NOT_APPLICABLE; RATIONAL_MATRIX; FINITE_DISTRIBUTION; FINITE_COMPUTED_LOCAL", "STOCHASTIC_INTERFACE", "finite-distribution-check"),
    u("I23", "E", "FINITE_FLOAT_STATES; TOTAL_MAP; 1; AUTONOMOUS; FLOAT_ARITHMETIC; BINARY64; TRUNCATED_ORBIT; FLOAT_EXPERIMENT", "FLOAT_ONLY", "float-prefix-check"),
    u("I24", "D", "UNFROZEN; UNFROZEN; UNFROZEN; UNFROZEN; UNFROZEN; UNFROZEN; DECISION_STATUS; PENDING_SOURCE", "LOGICAL_PENDING", "Conway-1972-pending"),
    u("I25", "E", "POSITIVE_INTEGERS; TOTAL_MAP; 1; AUTONOMOUS; PIECEWISE_AFFINE; INTEGER_EXACT; GLOBAL_TERMINATION; DEFERRED_TO_ROUND8", "ROUND8_DEFERRED", "Round-8-only"),
    u("I26", "E", "RATIONALS; TOTAL_MAP; 1; AUTONOMOUS; LIPSCHITZ; RATIONAL_EXACT; REPETITION; GENERAL_PROOF", "WARNING_EXACT_NOT_FINITE", "D7-P3"),
]

ALLOWED = [
    {"FINITE_SET", "FINITE_RESIDUES", "FINITE_VECTORS", "INTEGERS", "POSITIVE_INTEGERS", "RATIONALS", "RATIONAL_INTERVAL", "RATIONAL_CIRCLE", "REAL_INTERVAL", "REAL_NUMBERS", "COMPLETE_METRIC", "FINITE_DISTRIBUTIONS", "FINITE_FLOAT_STATES", "UNFROZEN"},
    {"TOTAL_MAP", "PARTIAL_MAP", "TIME_DEPENDENT", "SEQUENCE", "STOCHASTIC_KERNEL", "FUNCTIONAL_EQUATION", "CONTINUOUS_MAP", "UNFROZEN"},
    {"1", "2", "k", "NOT_APPLICABLE", "UNFROZEN"},
    {"AUTONOMOUS", "NONAUTONOMOUS", "NOT_APPLICABLE", "UNFROZEN"},
    {"DISCRETE", "ARITHMETIC", "PIECEWISE_AFFINE", "LIPSCHITZ", "C1_REAL", "ORDERED_REAL", "CONTINUOUS_REAL", "COMPLETE_SPACE", "ADDITIVE", "FLOAT_ARITHMETIC", "NOT_APPLICABLE", "UNFROZEN"},
    {"FINITE_TABLE", "INTEGER_EXACT", "RATIONAL_EXACT", "RATIONAL_GRID", "FINITE_SEQUENCE_EXACT", "ABSTRACT_REAL", "ABSTRACT_METRIC", "RATIONAL_MATRIX", "BINARY64", "UNFROZEN"},
    {"CLOSED_FORM", "FINAL_VALUE", "TERMINATION", "PERIOD", "FINITE_ERROR", "FIXED_POINT_EXISTENCE", "ADDITIVE_SOLUTIONS", "STABILITY", "GLOBAL_PERIODS", "FINITE_DISTRIBUTION", "TRUNCATED_ORBIT", "DECISION_STATUS", "GLOBAL_TERMINATION", "REPETITION"},
    {"GENERAL_PROOF", "FINITE_COMPUTED_LOCAL", "FLOAT_EXPERIMENT", "EXTERNAL_THEOREM", "EXTERNAL_COMPUTER_ASSISTED", "PREPRINT_CLAIM", "OPEN_AS_OF", "PENDING_SOURCE", "DEFERRED_TO_ROUND8"},
]

FINITE_STATES = {"FINITE_SET", "FINITE_RESIDUES", "FINITE_VECTORS", "FINITE_FLOAT_STATES"}
EXACT_ENCODINGS = {"FINITE_TABLE", "INTEGER_EXACT", "RATIONAL_EXACT", "RATIONAL_GRID", "FINITE_SEQUENCE_EXACT"}


def derive_route(x):
    """Route from coordinates; pending and warning routes take precedence."""
    if x.V == "PENDING_SOURCE":
        assert all(c == "UNFROZEN" for c in x.coords[:6])
        return "LOGICAL_PENDING"
    if x.V == "DEFERRED_TO_ROUND8":
        return "ROUND8_DEFERRED"
    if x.V == "FLOAT_EXPERIMENT" or x.E == "BINARY64":
        return "FLOAT_ONLY"
    if x.R == "STOCHASTIC_KERNEL":
        return "STOCHASTIC_INTERFACE"
    if x.zone == "E" and x.Q == "FIXED_POINT_EXISTENCE":
        return "WARNING_EXISTENCE_GAP"
    if x.zone == "E" and x.Q == "REPETITION":
        return "WARNING_EXACT_NOT_FINITE"
    if x.zone == "A":
        return "CANONICAL_INTERFACE"
    if x.G in {"C1_REAL", "ORDERED_REAL"}:
        return "JUNCTION_REAL_ANALYSIS"
    if x.G == "COMPLETE_SPACE":
        return "JUNCTION_COMPLETENESS"
    if x.R == "CONTINUOUS_MAP":
        return "JUNCTION_CONTINUOUS_INTERVAL"
    if x.S == "REAL_NUMBERS" and x.R == "FUNCTIONAL_EQUATION":
        return "JUNCTION_CHOICE"
    if x.R == "PARTIAL_MAP":
        return "CORE_PARTIAL"
    if x.A == "NONAUTONOMOUS" or x.R == "TIME_DEPENDENT":
        return "CORE_NONAUTONOMOUS"
    if x.S in FINITE_STATES and x.S != "FINITE_FLOAT_STATES":
        assert x.R == "TOTAL_MAP" and x.A == "AUTONOMOUS"
        assert x.E in EXACT_ENCODINGS
        assert x.Q == "PERIOD"
        return "CORE_FINITE"
    if x.Q == "TERMINATION":
        return "CORE_TERMINATION"
    if x.E in EXACT_ENCODINGS:
        return "CORE_EXACT"
    raise AssertionError(f"no route for {x.ident}")


def check_registry():
    assert [x.ident for x in REGISTRY] == [f"I{i:02d}" for i in range(1, 27)]
    for x in REGISTRY:
        assert x.zone in set("ABCDE")
        assert len(x.coords) == 8
        for value, allowed in zip(x.coords, ALLOWED):
            assert value in allowed, (x.ident, value)
        assert derive_route(x) == x.route, (x.ident, derive_route(x), x.route)
        if x.route == "CORE_FINITE":
            assert x.S in FINITE_STATES and x.S != "FINITE_FLOAT_STATES"
            assert x.V == "GENERAL_PROOF"
    invalid_coords = list(REGISTRY[0].coords)
    invalid_coords[6] = "CLOSED_FORM"
    try:
        derive_route(Unit("X00", "B", tuple(invalid_coords), "CORE_FINITE", ()))
    except AssertionError:
        pass
    else:
        raise AssertionError("CORE_FINITE accepted a non-period question")
    zones = Counter(x.zone for x in REGISTRY)
    assert zones == Counter({"A": 2, "B": 13, "C": 6, "D": 1, "E": 4})
    all_refs = {ref for x in REGISTRY for ref in x.refs}
    for chapter in ("D2", "D3", "D4", "D5", "D6"):
        assert any(ref.startswith(chapter) for ref in all_refs)
    assert sum(x.V == "PENDING_SOURCE" for x in REGISTRY) == 1
    assert sum(x.V == "DEFERRED_TO_ROUND8" for x in REGISTRY) == 1
    assert not any(x.V in {"OPEN_AS_OF", "PREPRINT_CLAIM", "EXTERNAL_COMPUTER_ASSISTED"} for x in REGISTRY)
    print(f"registry_units: {len(REGISTRY)}; zone_counts: {dict(sorted(zones.items()))}")
    print("coordinate_schema: eight fields per unit; all routes compatible; D2--D6 back-references present")
    print("unknowns_retained: I24=PENDING_SOURCE; I25=DEFERRED_TO_ROUND8; no current open/preprint claim")
    print("negative_route_probe: CORE_FINITE rejects a CLOSED_FORM question")


def first_repeat(f, x0, limit):
    seen = {x0: 0}
    orbit = [x0]
    x = x0
    for t in range(1, limit + 1):
        x = f(x)
        orbit.append(x)
        if x in seen:
            return seen[x], t - seen[x], orbit
        seen[x] = t
    raise AssertionError("no repetition within bound")


def first_repeat_reference(f, x0, size):
    orbit = [x0]
    for t in range(1, size + 1):
        nxt = f(orbit[-1])
        for s in range(t):
            if orbit[s] == nxt:
                return s, t - s, orbit + [nxt]
        orbit.append(nxt)
    raise AssertionError("finite reference bound failed")


def check_functional_graph():
    table = [1, 2, 3, 4, 5, 3, 2, 6, 8]
    f = lambda x: table[x]
    for x0 in range(9):
        got = first_repeat(f, x0, 9)
        ref = first_repeat_reference(f, x0, 9)
        assert got == ref
        mu, lam, orbit = got
        assert mu + lam <= 9 and len(set(orbit[:-1])) == mu + lam
    assert first_repeat(f, 0, 9)[:2] == (3, 3)
    assert first_repeat(f, 6, 9)[:2] == (2, 3)
    assert first_repeat(f, 7, 9)[:2] == (3, 3)
    print("I01_functional_graph: 9 starts checked by two implementations; from_0=(3,3), from_6=(2,3), from_7=(3,3)")


def check_affine_modular():
    maps = starts = 0
    for m in range(2, 17):
        for a in range(m):
            for b in range(m):
                maps += 1
                f = lambda x, a=a, b=b, m=m: (a * x + b) % m
                params = []
                for x0 in range(m):
                    starts += 1
                    mu, lam, _ = first_repeat(f, x0, m)
                    params.append((mu, lam))
                if gcd(a, m) == 1:
                    assert all(mu == 0 for mu, _ in params)
                else:
                    assert any(mu > 0 for mu, _ in params)
    f2 = lambda x: (5 * x + 3) % 8
    f3 = lambda x: (2 * x + 1) % 4
    assert first_repeat(f2, 0, 8)[:2] == (0, 8)
    assert first_repeat(f3, 0, 4)[:2] == (2, 1)
    print(f"I02_I03_affine_modular: {maps} maps and {starts} starts; gcd criterion matched; examples=(0,8),(2,1)")


def check_finite_memory():
    initial_states = terms = 0
    for m in range(2, 31):
        for u0 in range(m):
            for v0 in range(m):
                initial_states += 1
                a, b = u0, v0
                state = (u0, v0)
                for _ in range(20):
                    new = (a + b) % m
                    state = (state[1], (state[0] + state[1]) % m)
                    a, b = b, new
                    assert state == (a, b)
                    terms += 1
                mu, _, _ = first_repeat(lambda s: (s[1], (s[0] + s[1]) % m), (u0, v0), m * m)
                assert mu == 0
                mu5, _, _ = first_repeat(lambda s: (s[1], s[1]), (u0, v0), m * m)
                assert (mu5 == 0) == (u0 == v0)
    print(f"I04_I05_memory_states: {initial_states} initial pairs; {terms} Fibonacci window terms; singular-tail dichotomy checked")


def check_autonomization():
    p, size = 6, 14
    Fmaps = [lambda x, r=r: (x + 2 * r + 1) % size for r in range(p)]
    x = 3
    direct = [x]
    for n in range(240):
        x = Fmaps[n % p](x)
        direct.append(x)
    y = (0, 3)
    augmented = []
    for _ in range(240):
        augmented.append(y)
        n, xstate = y
        y = (n + 1, Fmaps[n % p](xstate))
    assert [xstate for _, xstate in augmented] == direct[:240]
    reduced = (0, 3)
    reduced_states = []
    for _ in range(240):
        reduced_states.append(reduced)
        r, xstate = reduced
        reduced = ((r + 1) % p, Fmaps[r](xstate))
    assert [xstate for _, xstate in reduced_states] == direct[:240]
    mu, lam, _ = first_repeat(lambda y: ((y[0] + 1) % p, Fmaps[y[0]](y[1])), (0, 3), p * size)
    assert mu + lam <= p * size
    assert reduced_states[mu + lam] == reduced_states[mu]
    print(f"D7-P1_autonomization: 240 direct/augmented/reduced projections agree; reduced_bound={p * size}; canonical=({mu},{lam})")


def check_integer_and_partial_examples():
    successor_terms = [0]
    for _ in range(1000):
        successor_terms.append(successor_terms[-1] + 1)
    assert len(set(successor_terms)) == 1001
    halving_steps = 0
    for n in range(5001):
        x = n
        steps = 0
        while x:
            nxt = x // 2
            assert nxt < x
            x = nxt
            steps += 1
        assert steps == n.bit_length()
        halving_steps += steps
    partial_orbits = 0
    for n in range(501):
        orbit = [n]
        while orbit[-1] > 0:
            orbit.append(orbit[-1] - 1)
        assert orbit == list(range(n, -1, -1))
        extended = orbit + ["HALT", "HALT"]
        assert extended[-1] == extended[-2] == "HALT"
        partial_orbits += 1
    print(f"I06_I07_I08_integer_examples: 1001 successor terms; 5001 halving starts and {halving_steps} strict drops; {partial_orbits} partial orbits")


def check_nonautonomous_closed_form():
    # Classical instance: x_{n+1}=(n+1)x_n+(n+1)!, x_0=2.
    x = 2
    fact = 1
    for n in range(31):
        assert x == fact * (n + 2)
        x = (n + 1) * x + fact * (n + 1)
        fact *= n + 1
    # Generic rational variable coefficients checked against weighted telescoping.
    checks = 0
    for N in range(1, 31):
        avec = [F((j % 4) + 1, (j % 3) + 1) for j in range(N)]
        bvec = [F((2 * j % 5) - 2, j + 2) for j in range(N)]
        x0 = F(3, 7)
        x = x0
        P = F(1)
        for j in range(N):
            x = avec[j] * x + bvec[j]
            P *= avec[j]
            reference = P * (x0 + sum((bvec[k] / math_prod(avec[:k + 1]) for k in range(j + 1)), F(0)))
            assert x == reference
            checks += 1
    print(f"I09_nonautonomous_telescoping: factorial example through n=30; {checks} generic exact closed-form terms")


def math_prod(values):
    result = F(1)
    for value in values:
        result *= value
    return result


def tent(x):
    assert 0 <= x <= 1
    return 2 * x if x < F(1, 2) else 2 - 2 * x


def check_tent_grid():
    points = orbits = 0
    for m in range(1, 41):
        for k in range(m + 1):
            x = F(k, m)
            y = tent(x)
            numerator = 2 * k if 2 * k < m else 2 * (m - k)
            assert y == F(numerator, m)
            assert (y * m).denominator == 1
            points += 1
    assert points == 860
    for m in range(1, 21):
        for k in range(m + 1):
            mu, lam, _ = first_repeat(tent, F(k, m), m + 1)
            assert mu + lam <= m + 1
            orbits += 1
    assert orbits == 230
    print(f"I10_tent_grids: {points} nonempty grid points with denominators 1..40; {orbits} finite-grid orbits")


def rotation(alpha, x):
    assert 0 < alpha < 1 and 0 <= x < 1
    return x + alpha if x < 1 - alpha else x + alpha - 1


def rotation_reference(p, q, x0, n):
    y = x0 + F(n * p, q)
    return y - y.numerator // y.denominator


def check_rotation():
    starts = terms = 0
    for q in range(2, 16):
        for p in range(1, q):
            if gcd(p, q) != 1:
                continue
            for x0 in (F(0), F(1, q + 1), F(1, 2 * q + 1)):
                starts += 1
                x = x0
                first_return = None
                for n in range(q + 1):
                    assert x == rotation_reference(p, q, x0, n)
                    if n and x == x0 and first_return is None:
                        first_return = n
                    if 0 < n < q:
                        assert x != x0
                    x = rotation(F(p, q), x)
                    terms += 1
                assert first_return == q
    assert starts > 0 and terms > 0
    print(f"I11_rational_rotation: {starts} parameter/start combinations; {terms} exact terms; least period=q throughout")


def check_contraction_and_gap():
    orbit_count = error_checks = residual_checks = 0
    xstar = F(5, 7)
    for q in (F(1, 2), F(1, 3), F(2, 3)):
        for k in range(-7, 15):
            x0 = F(k, 7)
            x = x0
            for n in range(17):
                assert x == xstar + q ** n * (x0 - xstar)
                assert abs(x - xstar) <= q ** n * abs(x0 - xstar)
                error_checks += 1
                nxt = q * x + (1 - q) * xstar
                residual = abs(x - nxt)
                assert abs(x - xstar) <= residual / (1 - q)
                residual_checks += 1
                x = nxt
            orbit_count += 1
    grid = sorted({F(k, d) for d in range(2, 31) for k in range(d, 3 * d + 1)
                   if 1 <= F(k, d) <= F(3, 2)})
    assert grid and F(1) in grid and F(3, 2) in grid
    gap = lambda x: x - (x * x - 2) / 4
    for x in grid:
        assert 1 <= gap(x) <= F(3, 2)
        assert gap(x) != x
    pairs = 0
    for x in grid:
        for y in grid:
            lhs = abs(gap(x) - gap(y))
            rhs = abs(x - y)
            assert 4 * lhs <= 2 * rhs
            pairs += 1
    print(f"I12_contraction: {orbit_count} exact orbits; {error_checks} closed-form/error checks; {residual_checks} residual bounds")
    print(f"I13_rational_gap: {len(grid)} nonempty grid points and {pairs} ordered pairs; no universal nonexistence claim from enumeration")


def check_cauchy_and_canonical_interfaces():
    values = sorted({F(k, d) for d in range(1, 13) for k in range(-5 * d, 5 * d + 1)})
    assert values
    cauchy_checks = 0
    for c in (F(-2, 3), F(0), F(5, 4)):
        f = lambda x, c=c: c * x
        for i, x in enumerate(values):
            for y in values[i::17]:
                assert f(x + y) == f(x) + f(y)
                cauchy_checks += 1
    for n in range(61):
        if n == 0:
            seq = [2, 3]
        else:
            seq.append(3 * seq[-1] - 2 * seq[-2])
        assert seq[n] == 1 + 2 ** n
    def josephus(n):
        if n == 1:
            return 1
        if n % 2 == 0:
            return 2 * josephus(n // 2) - 1
        return 2 * josephus(n // 2) + 1
    for n in range(1, 5001):
        power = 1 << (n.bit_length() - 1)
        ell = n - power
        assert 0 <= ell < power
        assert josephus(n) == 2 * ell + 1
    print(f"I14_rational_Cauchy: {cauchy_checks} additive substitutions over a nonempty exact grid")
    print("I15_I16_canonical_interfaces: 61 linear-recurrence terms; Josephus recurrence/closed form for n=1..5000")


def check_stochastic_and_float():
    P = ((F(1, 2), F(1, 2)), (F(1, 3), F(2, 3)))
    assert all(sum(row) == 1 for row in P)
    distribution = (F(1), F(0))
    distributions = [distribution]
    for _ in range(24):
        distribution = tuple(sum(distribution[j] * P[j][i] for j in range(2)) for i in range(2))
        assert sum(distribution) == 1 and all(x >= 0 for x in distribution)
        distributions.append(distribution)
    # Independent column-wise reference without calling the update expression.
    ref = (F(1), F(0))
    for n, got in enumerate(distributions):
        assert got == ref
        ref = (ref[0] / 2 + ref[1] / 3, ref[0] / 2 + 2 * ref[1] / 3)
    xfloat = 0.123456789
    xexact = F.from_float(xfloat)
    first_difference = None
    exact_prefix_terms = 12
    for n in range(exact_prefix_terms):
        xf = float(xfloat)
        xe = float(xexact)
        if first_difference is None and xf != xe:
            first_difference = n
        xfloat = 4.0 * xfloat * (1.0 - xfloat)
        xexact = 4 * xexact * (1 - xexact)
        assert 0.0 <= xfloat <= 1.0
    assert first_difference is not None
    print(f"I22_stochastic_distributions: {len(distributions)} rational distributions; row and total mass checks only")
    print(f"I23_float_prefix: {exact_prefix_terms} machine terms; first float/exact-rational display difference at n={first_difference}; no real-orbit conclusion")


def check_boundary_propositions():
    # D7-P3: exact, bounded, pairwise distinct rational orbit.
    halving = [F(1)]
    for _ in range(2000):
        halving.append(halving[-1] / 2)
    assert len(set(halving)) == 2001
    assert all(0 < x <= 1 for x in halving)
    assert all(x == F(1, 2 ** n) for n, x in enumerate(halving))
    # D7-P4: for every N in the range, the two models share 0..N and then diverge.
    prefix_checks = 0
    for N in range(1, 101):
        f = lambda x, N=N: min(x + 1, N)
        g = lambda x: x + 1
        a = b = 0
        for n in range(N + 1):
            assert a == b == n
            a, b = f(a), g(b)
            prefix_checks += 1
        assert a == N and b == N + 1
        assert all(f(a) == a for _ in range(10))
        gterms = [b]
        for _ in range(10):
            gterms.append(g(gterms[-1]))
        assert len(set(gterms)) == 11
    # D7-P5: constant output and nonrepeating state.
    states = list(range(1001))
    outputs = [0 for _ in states]
    assert len(set(states)) == 1001 and len(set(outputs)) == 1
    print(f"D7-P3_exact_bounded_nonrepeating: {len(halving)} exact terms; all distinct and bounded")
    print(f"D7-P4_truncation_pairs: N=1..100; {prefix_checks} shared prefix terms; later divergence checked")
    print("D7-P5_output_state_separation: 1001 distinct states with constant output; no converse inference")


def main():
    check_registry()
    check_functional_graph()
    check_affine_modular()
    check_finite_memory()
    check_autonomization()
    check_integer_and_partial_examples()
    check_nonautonomous_closed_form()
    check_tent_grid()
    check_rotation()
    check_contraction_and_gap()
    check_cauchy_and_canonical_interfaces()
    check_stochastic_and_float()
    check_boundary_propositions()
    print("FINITE_COMPUTED local and FLOAT_EXPERIMENT remain distinct from GENERAL_PROOF and EXTERNAL_THEOREM.")
    print("ALL ASSERTIONS PASSED / 全部断言通过")
    print("SCOPED L1 CANDIDATE STRUCTURE CHECKS PASSED / 限定范围 L1 候选结构检查通过")
    print("NO L1/L2/L3/L4 RATING AWARDED / 未授予 L1/L2/L3/L4 级别")
    print("ALL ROUND-7 CHECKS PASSED / 第7轮全部检查通过")


if __name__ == "__main__":
    main()
