#!/usr/bin/env python3
"""B2 Round 8: independent finite checks for the problem map.

This program proves no open conjecture and reproduces no external supercomputer
record. Every finite range is printed explicitly. Standard library only.
"""
from pathlib import Path
from fractions import Fraction
from itertools import product
from functools import lru_cache
import re
import time

START = time.perf_counter()
ROOT = Path(__file__).resolve().parents[1]
TREATISE = ROOT / "专著·Treatise" / "问题图谱与研究边界·Problem Map and Research Boundaries.md"
TEXT = TREATISE.read_text(encoding="utf-8")
ZH, EN = TEXT.split("## English Version", 1)


def first_repeat_dict(F, s):
    """Dictionary implementation, with the initial state registered."""
    seen = {s: 0}
    orbit = [s]
    x = s
    while True:
        x = F[x]
        orbit.append(x)
        if x in seen:
            mu = seen[x]
            return mu, len(orbit) - 1 - mu, orbit[:-1]
        seen[x] = len(orbit) - 1


def first_repeat_list(F, s):
    """Independent list-scan reference; does not use a dictionary."""
    orbit = [s]
    while True:
        x = F[orbit[-1]]
        first = None
        for j, value in enumerate(orbit):
            if value == x:
                first = j
                break
        if first is not None:
            return first, len(orbit) - first, orbit
        orbit.append(x)


def naive_value(F, s, k):
    x = s
    for _ in range(k):
        x = F[x]
    return x


def cycle_value(F, s, k):
    mu, lam, prefix = first_repeat_dict(F, s)
    if k < len(prefix):
        return prefix[k]
    assert k >= mu
    return prefix[mu + (k - mu) % lam]


def explicit_reachable(F, s, t):
    seen = []
    x = s
    while True:
        if x == t:
            return True
        if x in seen:
            return False
        seen.append(x)
        x = F[x]


def check_explicit_graphs():
    maps = starts = reach_pairs = value_checks = 0
    for N in range(1, 5):
        for F in product(range(N), repeat=N):
            maps += 1
            for s in range(N):
                starts += 1
                a = first_repeat_dict(F, s)
                b = first_repeat_list(F, s)
                assert a[:2] == b[:2]
                mu, lam, prefix = a
                assert len(prefix) == mu + lam <= N
                assert len(set(prefix)) == len(prefix)
                for k in range(2 * N + 4):
                    assert cycle_value(F, s, k) == naive_value(F, s, k)
                    value_checks += 1
                for t in range(N):
                    reach_pairs += 1
                    expected = any(naive_value(F, s, k) == t for k in range(N + 1))
                    assert explicit_reachable(F, s, t) == expected
    sample = (1, 2, 3, 4, 2, 0)
    assert first_repeat_dict(sample, 0)[:2] == (2, 3)
    assert cycle_value(sample, 0, 10) == 4
    print(f"explicit_graphs: {maps} maps; {starts} starts; {reach_pairs} reachability pairs; {value_checks} exact kth-value checks")
    print("R8-2: (mu,lambda)=(2,3); F^10(0)=4")


def path_recursive(F, u, v, i):
    if i == 0:
        return u == v or F[u] == v
    for w in range(len(F)):
        if path_recursive(F, u, w, i - 1) and path_recursive(F, w, v, i - 1):
            return True
    return False


def check_succinct_graphs():
    maps = pairs = 0
    for m in (1, 2):
        N = 1 << m
        for F in product(range(N), repeat=N):
            maps += 1
            for x in range(N):
                for y in range(N):
                    pairs += 1
                    assert path_recursive(F, x, y, m) == explicit_reachable(F, x, y)
    selected_3bit = [
        tuple((x + 1) % 8 for x in range(8)),
        tuple(range(8)),
        (0,) * 8,
        tuple(reversed(range(8))),
        tuple(x ^ 1 for x in range(8)),
        (1, 2, 3, 0, 5, 6, 7, 4),
        (1, 0, 3, 2, 5, 4, 7, 6),
        (7, 6, 5, 4, 3, 2, 1, 0),
    ]
    for F in selected_3bit:
        maps += 1
        for x in range(8):
            for y in range(8):
                pairs += 1
                assert path_recursive(F, x, y, 3) == explicit_reachable(F, x, y)
    inc4 = (1, 2, 3, 0)
    assert path_recursive(inc4, 0, 3, 2)
    assert not path_recursive(inc4, 0, 3, 1)
    print(f"succinct_graphs: {maps} circuit-successor maps; {pairs} endpoint pairs; PATH agrees with explicit reachability")
    print("R8-4: PATH(0,3,2) true; PATH(0,3,1) false; no hardness claim")


def fib_step(limit):
    a, b = 0, 1
    out = [a]
    for _ in range(limit):
        out.append(b)
        a, b = b, a + b
    return out


def fib_double(n, mod=None):
    """Fast doubling; independent modular reductions are optional."""
    if n == 0:
        return (0, 1) if mod is None else (0, 1 % mod)
    a, b = fib_double(n >> 1, mod)
    c = a * (2 * b - a)
    d = a * a + b * b
    if mod is not None:
        c %= mod
        d %= mod
    if n & 1:
        return (d, c + d if mod is None else (c + d) % mod)
    return (c, d)


def mat_mul_2(A, B, mod):
    return (
        ((A[0][0] * B[0][0] + A[0][1] * B[1][0]) % mod,
         (A[0][0] * B[0][1] + A[0][1] * B[1][1]) % mod),
        ((A[1][0] * B[0][0] + A[1][1] * B[1][0]) % mod,
         (A[1][0] * B[0][1] + A[1][1] * B[1][1]) % mod),
    )


def fib_matrix_mod(n, mod):
    """Independent 2x2 matrix binary exponentiation."""
    result = ((1, 0), (0, 1))
    base = ((1, 1), (1, 0))
    e = n
    while e:
        if e & 1:
            result = mat_mul_2(result, base, mod)
        base = mat_mul_2(base, base, mod)
        e >>= 1
    return result[0][1]


def check_recurrences():
    exact = fib_step(500)
    for n, value in enumerate(exact):
        assert fib_double(n)[0] == value
    for n in range(1, 501):
        assert 2 ** ((n - 1) // 2) <= exact[n] <= 2 ** (n - 1)
    f100 = exact[100]
    assert f100 == 354224848179261915075
    assert f100.bit_length() == 69 and (100).bit_length() == 7
    indices = [0, 1, 2, 3, 10, 100, 500, 2**80 + 12345, 2**127 + 987654321]
    residues = 0
    for mod in (2, 3, 5, 97, 1009):
        for n in indices:
            assert fib_double(n, mod)[0] == fib_matrix_mod(n, mod)
            residues += 1
    for n in range(501):
        assert fib_matrix_mod(n, 1009) == exact[n] % 1009
    # A modular repetition does not imply an integer repetition.
    assert exact[4] % 2 == exact[1] % 2 and exact[4] != exact[1]
    print(f"exact_recurrences: 501 Fibonacci values by step/doubling; F_100 bit_length=69; input_100 bit_length=7")
    print(f"modular_recurrences: {residues} large-index matrix/doubling checks plus 501 direct residues; no integer-period inference")


def fractran_step(N, program):
    for r in program:
        value = N * r
        if value.denominator == 1:
            return value.numerator
    return None


def primes_above_two_and_three(count):
    ans = []
    x = 5
    while len(ans) < count:
        if all(x % p for p in range(2, int(x**0.5) + 1)):
            ans.append(x)
        x += 1
    return ans


def compile_counter_machine(instructions, tags=None, reverse_dec=False):
    tags = tags or primes_above_two_and_three(len(instructions))
    program = []
    for i, ins in enumerate(instructions):
        qi = tags[i]
        kind = ins[0]
        if kind == "halt":
            continue
        if kind == "inc":
            _, counter, j = ins
            factor = 2 if counter == 0 else 3
            program.append(Fraction(factor * tags[j], qi))
        elif kind == "dec":
            _, counter, j, k = ins
            factor = 2 if counter == 0 else 3
            branches = [Fraction(tags[j], factor * qi), Fraction(tags[k], qi)]
            if reverse_dec:
                branches.reverse()
            program.extend(branches)
        else:
            raise ValueError(kind)
    return program, tags


def counter_step(state, instructions):
    loc, a, b = state
    ins = instructions[loc]
    if ins[0] == "halt":
        return None
    if ins[0] == "inc":
        _, counter, j = ins
        return (j, a + 1 if counter == 0 else a, b + 1 if counter == 1 else b)
    _, counter, j, k = ins
    value = a if counter == 0 else b
    if value > 0:
        return (j, a - 1 if counter == 0 else a, b - 1 if counter == 1 else b)
    return (k, a, b)


def encode_counter(state, tags):
    loc, a, b = state
    return 2**a * 3**b * tags[loc]


def check_fractran():
    # Add a to b, clear a, and halt. Locations 0,1,2 have tags 5,7,11.
    instructions = [("dec", 0, 1, 2), ("inc", 1, 0), ("halt",)]
    program, tags = compile_counter_machine(instructions, tags=[5, 7, 11])
    state = (0, 3, 2)
    N = encode_counter(state, tags)
    steps = 0
    while True:
        next_state = counter_step(state, instructions)
        next_N = fractran_step(N, program)
        assert (next_state is None) == (next_N is None)
        if next_state is None:
            break
        state, N = next_state, next_N
        assert N == encode_counter(state, tags)
        steps += 1
        assert steps < 100
    assert steps == 7 and state == (2, 0, 5) and N == 2673
    # Exercise R8-7 uses a separate one-instruction decrement.
    dec = [("dec", 0, 1, 2), ("halt",), ("halt",)]
    dec_program, dec_tags = compile_counter_machine(dec, tags=[5, 7, 11])
    assert fractran_step(45, dec_program) == 99
    assert fractran_step(60, dec_program) == 42
    # Negative probe: reversing positive/zero branches breaks the positive case.
    wrong_program, _ = compile_counter_machine(dec, tags=[5, 7, 11], reverse_dec=True)
    assert fractran_step(60, wrong_program) != 42
    # Bounded checks cannot be promoted to an unbounded negative answer.
    assert fractran_step(360, program) is not None
    loop_program = [Fraction(2)]
    loop_n = 1
    for _ in range(100):
        loop_n = fractran_step(loop_n, loop_program)
    assert loop_n == 2**100
    print("FRACTRAN_counter_simulation: 7 synchronous steps; halt_state=2673; R8-7 values 99 and 42")
    print("FRACTRAN_negative_probe: reversed decrement branches rejected; 100-step loop prefix is not an unbounded proof")


# Hereditary terms are tuples of (coefficient, exponent_term), descending by exponent.
def hereditary(n, base):
    if n == 0:
        return ()
    digits = {}
    e = 0
    power = 1
    left = n
    while left:
        left, digit = divmod(left, base)
        if digit:
            digits[e] = digit
        e += 1
        power *= base
    return tuple((digits[e], hereditary(e, base)) for e in sorted(digits, reverse=True))


def eval_hereditary(term, base):
    return sum(c * base ** eval_hereditary(e, base) for c, e in term)


def changed_value(term, new_base):
    return sum(c * new_base ** changed_value(e, new_base) for c, e in term)


def ordinal(term):
    """CNF as ((exponential_ordinal, coefficient), ...); zero is ()."""
    return tuple((ordinal(e), c) for c, e in term)


def ordinal_compare(a, b):
    if not a or not b:
        return (len(a) > 0) - (len(b) > 0)
    c = ordinal_compare(a[0][0], b[0][0])
    if c:
        return c
    if a[0][1] != b[0][1]:
        return (a[0][1] > b[0][1]) - (a[0][1] < b[0][1])
    return ordinal_compare(a[1:], b[1:])


def goodstein_step(n, base):
    term = hereditary(n, base)
    assert eval_hereditary(term, base) == n
    bumped = changed_value(term, base + 1)
    return bumped - 1


def check_goodstein():
    values = [4]
    ordinals = [ordinal(hereditary(4, 2))]
    n, base = 4, 2
    for _ in range(5):
        term = hereditary(n, base)
        before = ordinal(term)
        bumped = changed_value(term, base + 1)
        bumped_ordinal = ordinal(hereditary(bumped, base + 1))
        assert ordinal_compare(before, bumped_ordinal) == 0
        n = bumped - 1
        base += 1
        after = ordinal(hereditary(n, base))
        assert ordinal_compare(after, before) < 0
        values.append(n)
        ordinals.append(after)
    assert values == [4, 26, 41, 60, 83, 109]
    assert values[0] < values[1] < values[2]
    print(f"Goodstein_finite_prefix: {values}; five strict ordinal descents despite numerical growth")
    print("Goodstein_boundary: finite prefix supports neither universal termination nor PA-unprovability by itself")


def collatz_direct(n):
    steps = 0
    peak = n
    while n != 1:
        n = n // 2 if n % 2 == 0 else 3 * n + 1
        steps += 1
        if n > peak:
            peak = n
    return steps, peak


def collatz_combined(n):
    """Independent accelerated map T(n)=n/2 or (3n+1)/2."""
    steps = 0
    while n != 1:
        n = n // 2 if n % 2 == 0 else (3 * n + 1) // 2
        steps += 1
        assert steps < 10000
    return steps


def check_collatz():
    total_direct = total_combined = 0
    global_peak = (1, 1)
    max_steps = (0, 1)
    for n in range(1, 100000):
        steps, peak = collatz_direct(n)
        combined = collatz_combined(n)
        total_direct += steps
        total_combined += combined
        if peak > global_peak[0]:
            global_peak = (peak, n)
        if steps > max_steps[0]:
            max_steps = (steps, n)
    assert collatz_direct(27) == (111, 9232)
    print(f"Collatz_local: all 1<=n<100000 reached 1 in both implementations; 99999 starts")
    print(f"Collatz_totals: direct_transitions={total_direct}; combined_transitions={total_combined}; max_steps={max_steps}; global_peak={global_peak}")
    print("Collatz_external_boundary: 2^71 record not rerun; strict n<2^71; 2^75/2^77 remain preprint plans")


def parse_registry(section):
    rows = []
    for line in section.splitlines():
        if re.match(r"^\| P\d\d ", line):
            cells = [x.strip() for x in line.strip().strip("|").split("|")]
            assert len(cells) == 8
            assert all(cells)
            rows.append(cells)
    return rows


def check_registry():
    expected_ids = [f"P{i:02d}" for i in range(1, 13)]
    zrows, erows = parse_registry(ZH), parse_registry(EN)
    assert [r[0] for r in zrows] == expected_ids
    assert [r[0] for r in erows] == expected_ids
    for rows in (zrows, erows):
        for row in rows:
            assert row[6] == "2026-12-05"
        assert "UNDECIDABLE" in rows[3][5]
        assert "PSPACE" in rows[1][4] or "PSPACE" in rows[1][5]
        assert "2^{71}" in rows[10][7]
        assert "2^{75}" in rows[10][7] and "2^{77}" in rows[10][7]
        assert "PA_UNPROVABLE" in rows[7][5]
        assert "OPEN_AS_OF 2026-12-05" in rows[10][5]
    for section in (ZH, EN):
        for i in range(1, 10):
            assert f"D8-P{i}" in section
        for i in range(1, 5):
            assert f"M8-{i}" in section
        for i in range(1, 13):
            assert f"R8-{i}" in section
    print("registry: 12 units per language; eight nonempty columns including ID and all seven required fields; dates aligned")
    print("logical_accounts: D8-P1--D8-P9 and M8-1--M8-4 present; external/open/preprint labels remain distinct")


def main():
    check_registry()
    check_explicit_graphs()
    check_succinct_graphs()
    check_recurrences()
    check_fractran()
    check_goodstein()
    check_collatz()
    print("FINITE_COMPUTED local is separate from PROVED, EXTERNAL_THEOREM, FINITE_COMPUTED external, and PREPRINT_CLAIM.")
    print("NO L1/L2/L3/L4 RATING AWARDED / 未授予 L1/L2/L3/L4 级别")
    print(f"ALL ROUND-8 CHECKS PASSED / 第8轮全部检查通过; elapsed_seconds={time.perf_counter()-START:.3f}")


if __name__ == "__main__":
    main()
