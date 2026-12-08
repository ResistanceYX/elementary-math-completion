#!/usr/bin/env python3
"""Round 8 all-parameter c=3 certificates and symbolic window proofs.

Four residue classes modulo 6 receive explicit static blocks, finite prefixes,
periodic tails and higher-window formulas. Together with R4 and R6 this covers
H_a(3,d) for every a,d>=1. Finite grids are implementation checks only;
symbolic queries have no parameter upper bound.
"""

import argparse
import hashlib
import importlib.util
import json
from functools import lru_cache
from pathlib import Path

import z3

R6_PATH = Path(__file__).with_name(
    "第六轮窗口闭合证书生成与全局验证器·Round 6 Window-Closure Certificate Generator and Global Verifier.py"
)
SPEC = importlib.util.spec_from_file_location("round6_verifier", R6_PATH)
r6 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(r6)
r5 = r6.r5

FORMAT = "L3-A-2D3V-R8-C3-ALL-PARAMETERS-V1"
SOLVER_TIMEOUT_MS = 120000
r5.SOLVER_TIMEOUT_MS = SOLVER_TIMEOUT_MS
KINDS = ("z1", "z2", "z4", "z5")


def ls(base, periods, label):
    return {"base": tuple(base), "periods": tuple(tuple(p) for p in periods), "label": label}


@lru_cache(None)
def parameters(a):
    assert a >= 7 and a % 3 != 0
    rem = a % 6
    assert rem in (1, 2, 4, 5)
    kind = {1: "z1", 2: "z2", 4: "z4", 5: "z5"}[rem]
    t = a // 6
    assert t >= 1
    if kind == "z1":
        N, R = 3 * t + 1, 6 * a + 3
    elif kind == "z2":
        N, R = 3 * t + 2, 6 * a + 6
    else:
        N = 2 * t + 2
        R = 4 * a + (4 if kind == "z4" else 2)
    return {"a": a, "kind": kind, "t": t, "N": N, "H": 2 * N, "R": R}


def in_e3(x):
    return x >= 0 and x % 6 in (0, 1, 2)


@lru_cache(None)
def f_set(a):
    data = parameters(a)
    kind, R = data["kind"], data["R"]
    if kind == "z1":
        F = tuple(x for x in range(R) if
                  (0 <= x < a and in_e3(x)) or
                  (2 * a <= x < 3 * a and in_e3(x - 2 * a + 1)) or
                  (4 * a <= x < 5 * a and in_e3(x - 4 * a + 2)))
    elif kind == "z2":
        F = tuple(x for x in range(R) if
                  (0 <= x < a and in_e3(x)) or
                  (2 * a <= x < 3 * a + 3 and in_e3(x - 2 * a + 2)) or
                  (4 * a + 3 <= x < 5 * a + 3 and in_e3(x - 4 * a - 3 + 1)))
    else:
        delta = 2 if kind == "z4" else 1
        low = tuple(x for x in range(a) if in_e3(x))
        F = tuple(sorted(low + tuple(2 * a + delta + x for x in low)))
    assert len(F) == 3 * data["N"]
    return F


@lru_cache(None)
def cutoff_l(a, m):
    data = parameters(a)
    kind, t, N = data["kind"], data["t"], data["N"]
    assert 0 <= m < N
    if kind == "z1":
        if m < t:
            return 6 * m + 3
        if m == t:
            return 2 * a + 2
        if m < 2 * t:
            return 2 * a + 6 * (m - t) + 2
        if m == 2 * t:
            return 4 * a + 1
        return 4 * a + 6 * (m - 2 * t) + 1
    if kind == "z2":
        if m < t:
            return 6 * m + 3
        if m == t:
            return 2 * a + 1
        if m <= 2 * t:
            return 2 * a + 6 * (m - t) + 1
        if m == 2 * t + 1:
            return 4 * a + 5
        return 4 * a + 6 * (m - 2 * t - 1) + 5
    if kind == "z4":
        if m <= t:
            return 6 * m + 3
        return 2 * a + 6 * (m - t - 1) + 5
    if m <= t:
        return 6 * m + 3
    return 2 * a + 6 * (m - t - 1) + 4


@lru_cache(None)
def c_set(a, m):
    L = cutoff_l(a, m)
    result = tuple(x for x in f_set(a) if x < L)
    assert len(result) == 3 * (m + 1), (a, m, len(result), L)
    if m == parameters(a)["N"] - 1:
        assert result == f_set(a)
    return result


@lru_cache(None)
def tail_spec(a, m):
    data = parameters(a)
    kind, t, N = data["kind"], data["t"], data["N"]
    assert 1 <= m < N
    s = cutoff_l(a, m - 1) + 3
    if kind == "z1":
        if m <= t:
            name, U = "U0", set(range(a))
        elif m <= 2 * t:
            name = "odd_mid"
            U = {0, 1} | set(range(3, a)) | {a + 2}
        else:
            name = "mid_late"
            U = {0} | set(range(3, a)) | {a + 1, a + 2}
    elif kind == "z2":
        if m <= t:
            name, U = "U0", set(range(a))
        elif m <= 2 * t:
            name = "mid_late"
            U = {0} | set(range(3, a)) | {a + 1, a + 2}
        elif m == 2 * t + 1:
            name, U = "even_lastmid", set(range(3, a + 3))
        else:
            name = "late"
            U = {3, 4} | set(range(6, a + 3)) | {a + 5}
    elif kind == "z4":
        if m <= t:
            name, U = "U0", set(range(a))
        else:
            name, U = "simple_even", set(range(2, a + 2))
    else:
        if m <= t:
            name, U = "U0", set(range(a))
        else:
            name, U = "simple_odd", set(range(1, a + 1))
    assert len(U) == a
    return s, name, tuple(sorted(U))


def tail_member(a, m, x):
    s, _kind, U = tail_spec(a, m)
    return x >= s and x % (2 * a) in U


@lru_cache(None)
def tail_bases(a, m):
    s, _kind, _U = tail_spec(a, m)
    result = tuple(x for x in range(s, s + 2 * a) if tail_member(a, m, x))
    assert len(result) == a
    return result


def base_contains(a, r, x):
    N = parameters(a)["N"]
    assert 0 <= r < 2 * N
    if x < 0:
        return False
    if r == 0:
        return (x // a) % 2 == 0
    if r % 2 == 1:
        return x in c_set(a, (r - 1) // 2)
    m = r // 2
    return x in c_set(a, m - 1) or tail_member(a, m, x)


def certificate_c3(a, d, r_override=None):
    data = parameters(a)
    N, H = data["N"], data["H"]
    R = data["R"] if r_override is None else r_override
    result = []
    for rho in range(d):
        for r in range(H):
            for b in f_set(a):
                result.append(ls(
                    (b, d * (H + r) + rho), ((R, d * H), (0, d * H)),
                    f"permanent_r{r}_b{b}_rho{rho}",
                ))
            if r == 0:
                finite = ()
            elif r % 2 == 1:
                finite = c_set(a, (r - 1) // 2)
            else:
                finite = c_set(a, r // 2 - 1)
            for b in finite:
                result.append(ls(
                    (b, d * r + rho), ((R, d * H),),
                    f"current_r{r}_b{b}_rho{rho}",
                ))
            if r == 0:
                bases = tuple(range(a))
            elif r % 2 == 0:
                bases = tail_bases(a, r // 2)
            else:
                bases = ()
            for b in bases:
                result.append(ls(
                    (b, d * r + rho), ((R, d * H), (2 * a, 0)),
                    f"tail_r{r}_b{b}_rho{rho}",
                ))
    expected = d * N * (9 * N + a)
    assert len(result) == expected, (a, d, len(result), expected)
    return result


def direct_candidate_c3(a, d, x, y, r_override=None):
    data = parameters(a)
    H = data["H"]
    R = data["R"] if r_override is None else r_override
    n, _rho = divmod(y, d)
    q, r = divmod(n, H)
    j, offset = divmod(x, R)
    if j < q and offset in f_set(a):
        return True
    return base_contains(a, r, x - q * R)


def zmod(value, modulus):
    return value % modulus


def z3_c_prefix(a, m, x):
    # Fixed-instance formulas use finite point disjunctions for SMT performance.
    # The independent all-parameter prover below retains the modular definition.
    return z3.Or(*[x == b for b in c_set(a, m)])


def z3_base_contains(a, r, z, disabled_tail_residue=None):
    if r == 0:
        tail = z3.And(z >= 0, zmod(z / a, 2) == 0)
        if disabled_tail_residue is not None:
            dr, du = disabled_tail_residue
            if dr == 0:
                tail = z3.And(tail, zmod(z, 2 * a) != du)
        return tail
    if r % 2 == 1:
        return z3_c_prefix(a, (r - 1) // 2, z)
    m = r // 2
    s, kind, U = tail_spec(a, m)
    tail = z3.And(z >= s, z3.Or(*[zmod(z, 2 * a) == u for u in U]))
    if disabled_tail_residue is not None:
        dr, du = disabled_tail_residue
        if dr == r:
            tail = z3.And(tail, zmod(z, 2 * a) != du)
    return z3.Or(z3_c_prefix(a, m - 1, z), tail)


def direct_z3_c3(a, d, x, y, r_override=None,
                  disabled_permanent_phase=None, disabled_tail_residue=None):
    data = parameters(a)
    H = data["H"]
    R = data["R"] if r_override is None else r_override
    n = y / d
    q = n / H
    phase = zmod(n, H)
    j = x / R
    offset = zmod(x, R)
    permanent = z3.And(j < q, z3.Or(*[offset == b for b in f_set(a)]))
    alternatives = []
    z = x - q * R
    for r in range(H):
        allowed = permanent if disabled_permanent_phase != r else z3.BoolVal(False)
        current = z3_base_contains(
            a, r, z, disabled_tail_residue=disabled_tail_residue
        )
        alternatives.append(z3.And(phase == r, z3.Or(allowed, current)))
    return z3.Or(*alternatives)


def rule_c3(a, d):
    return ((a, 0), (3, d), (a + 3, d))


def make_box(a, d):
    data = parameters(a)
    return max(60, 5 * data["R"] + 4 * a + 12), d * (3 * data["H"] + 4)


def family_candidate(family, a, d, x, y, **kwargs):
    if family == "c3_transpose":
        return direct_candidate_c3(a, d, y, x, **kwargs)
    return direct_candidate_c3(a, d, x, y, **kwargs)


def family_z3(family, a, d, x, y, **kwargs):
    if family == "c3_transpose":
        return direct_z3_c3(a, d, y, x, **kwargs)
    return direct_z3_c3(a, d, x, y, **kwargs)


def verify_true_instance(family, a, d, rule, certificate, box):
    certified = r5.enumerate_linear_sets(certificate, *box)
    actual = r5.exact_p_positions(rule, *box)
    direct = {
        (x, y) for x in range(box[0]) for y in range(box[1])
        if family_candidate(family, a, d, x, y)
    }
    if certified != actual or direct != actual:
        raise AssertionError({
            "representation_mismatch": (family, a, d),
            "certificate_minus_actual": sorted(certified - actual)[:20],
            "actual_minus_certificate": sorted(actual - certified)[:20],
            "direct_minus_actual": sorted(direct - actual)[:20],
            "actual_minus_direct": sorted(actual - direct)[:20],
        })
    queries = r5.global_ab(rule, lambda x, y: family_z3(family, a, d, x, y))
    if [q["status"] for q in queries.values()] != ["unsat", "unsat"]:
        raise AssertionError({"global_failure": (family, a, d), "queries": queries})
    data = parameters(a)
    return {
        "family": family, "a": a, "d": d, "kind": data["kind"],
        "N": data["N"], "H": data["H"], "R": data["R"],
        "rule": [list(move) for move in rule], "box": list(box),
        "position_comparisons_per_representation": box[0] * box[1],
        "linear_set_count": len(certificate),
        "expected_linear_set_count": d * data["N"] * (9 * data["N"] + a),
        "certificate_sha256": r5.certificate_sha256(certificate),
        "queries": queries,
        "finite_certificate_equals_exact_dp": True,
        "finite_direct_formula_equals_exact_dp": True,
    }


def verify_static_instance(a):
    data = parameters(a)
    R, F = data["R"], f_set(a)
    width = 4 * R + 5
    certificate = [ls((b,), ((R,),), f"static_b{b}") for b in F]
    certified = r5.enumerate_linear_sets(certificate, width)
    actual = set(x for x, value in enumerate(r6.exact_static((3, a, a + 3), width)) if value)
    direct = {x for x in range(width) if x % R in F}
    if certified != actual or direct != actual:
        raise AssertionError({"static_representation_mismatch": a})
    queries = r6.global_ab_static_moves((3, a, a + 3), R, F)
    if [q["status"] for q in queries.values()] != ["unsat", "unsat"]:
        raise AssertionError({"static_global_failure": a, "queries": queries})
    return {
        "a": a, "kind": data["kind"], "R": R, "F_size": len(F),
        "box_width": width, "position_comparisons_per_representation": width,
        "linear_set_count": len(certificate), "queries": queries,
        "finite_certificate_equals_exact_dp": True,
        "finite_direct_formula_equals_exact_dp": True,
    }


# ---- All-parameter symbolic proof obligations ----

def zE3(x, shift=0):
    value = (x + shift) % 6
    return z3.Or(value == 0, value == 1, value == 2)


def kind_a(kind, t):
    return 6 * t + {"z1": 1, "z2": 2, "z4": 4, "z5": 5}[kind]


def kind_R(kind, a):
    if kind == "z1":
        return 6 * a + 3
    if kind == "z2":
        return 6 * a + 6
    return 4 * a + (4 if kind == "z4" else 2)


def zF(x, a, kind):
    if kind == "z1":
        return z3.Or(
            z3.And(x >= 0, x < a, zE3(x)),
            z3.And(x >= 2 * a, x < 3 * a, zE3(x - 2 * a, 1)),
            z3.And(x >= 4 * a, x < 5 * a, zE3(x - 4 * a, 2)),
        )
    if kind == "z2":
        return z3.Or(
            z3.And(x >= 0, x < a, zE3(x)),
            z3.And(x >= 2 * a, x < 3 * a + 3, zE3(x - 2 * a, 2)),
            z3.And(x >= 4 * a + 3, x < 5 * a + 3, zE3(x - 4 * a - 3, 1)),
        )
    delta = 2 if kind == "z4" else 1
    return z3.Or(
        z3.And(x >= 0, x < a, zE3(x)),
        z3.And(x >= 2 * a + delta, x < 3 * a + delta,
               zE3(x - 2 * a - delta)),
    )


def zC(x, a, cutoff, kind):
    return z3.And(zF(x, a, kind), x >= 0, x < cutoff)


def U_member(u, a, kind):
    if kind == "U0":
        return z3.And(u >= 0, u < a)
    if kind == "odd_mid":
        return z3.Or(u == 0, u == 1, z3.And(u >= 3, u < a), u == a + 2)
    if kind == "mid_late":
        return z3.Or(u == 0, z3.And(u >= 3, u < a), u == a + 1, u == a + 2)
    if kind == "even_lastmid":
        return z3.And(u >= 3, u <= a + 2)
    if kind == "late":
        return z3.Or(u == 3, u == 4, z3.And(u >= 6, u <= a + 2), u == a + 5)
    if kind == "simple_even":
        return z3.And(u >= 2, u <= a + 1)
    if kind == "simple_odd":
        return z3.And(u >= 1, u <= a)
    raise ValueError(kind)


def wrap2a(value, a):
    return z3.If(value >= 2 * a, value - 2 * a, value)


def wrap_signed(value, R):
    return z3.If(value < 0, value + R, value)


def phase_data(phase, t, m):
    family = phase.split("_")[0]
    stage = phase[len(family) + 1:]
    a = kind_a(family, t)
    if family == "z1":
        if stage == "early":
            l, L, tail = 6 * m - 3, 6 * m + 3, "U0"
            sigma = 6 * m
        elif stage == "transition1":
            l, L, tail = 6 * m - 3, 2 * a + 2, "U0"
            sigma = 6 * m
        elif stage == "middle":
            l = 2 * a + 6 * (m - t - 1) + 2
            L, tail = 2 * a + 6 * (m - t) + 2, "odd_mid"
            sigma = 6 * (m - t) - 1
        elif stage == "transition2":
            l = z3.If(t == 1, 2 * a + 2, 2 * a + 6 * t - 4)
            L, tail = 4 * a + 1, "odd_mid"
            sigma = 6 * t - 1
        else:
            l = 4 * a + 6 * (m - 2 * t - 1) + 1
            L, tail = 4 * a + 6 * (m - 2 * t) + 1, "mid_late"
            sigma = 6 * (m - 2 * t) - 2
    elif family == "z2":
        if stage == "early":
            l, L, tail = 6 * m - 3, 6 * m + 3, "U0"
            sigma = 6 * m
        elif stage == "transition1":
            l, L, tail = 6 * m - 3, 2 * a + 1, "U0"
            sigma = 6 * m
        elif stage == "middle":
            l = 2 * a + 6 * (m - t - 1) + 1
            L, tail = 2 * a + 6 * (m - t) + 1, "mid_late"
            sigma = 6 * (m - t) - 2
        elif stage == "transition2":
            l, L, tail = 2 * a + 6 * t + 1, 4 * a + 5, "even_lastmid"
            sigma = 6 * t + 4
        else:
            l = 4 * a + 6 * (m - 2 * t - 2) + 5
            L = 4 * a + 6 * (m - 2 * t - 1) + 5
            tail = "late"
            sigma = 6 * (m - 2 * t - 1) + 2
    else:
        delta = 5 if family == "z4" else 4
        tail0 = "simple_even" if family == "z4" else "simple_odd"
        if stage == "early":
            l, L, tail = 6 * m - 3, 6 * m + 3, "U0"
            sigma = 6 * m
        else:
            l = z3.If(m == t + 1, 6 * t + 3,
                      2 * a + 6 * (m - t - 2) + delta)
            L = 2 * a + 6 * (m - t - 1) + delta
            tail = tail0
            s_value = l + 3
            sigma = z3.If(m == t + 1, s_value, s_value - 2 * a)
    s = l + 3
    return a, l, s, L, tail, sigma, family


def phase_constraints(phase, t, m):
    family = phase.split("_")[0]
    stage = phase[len(family) + 1:]
    if stage == "early":
        if family in ("z4", "z5"):
            return z3.And(t >= 1, m >= 1, m <= t)
        return z3.And(t >= 2, m >= 1, m <= t - 1)
    if family in ("z4", "z5"):
        return z3.And(t >= 1, m >= t + 1, m <= 2 * t + 1)
    if stage == "transition1":
        return z3.And(t >= 1, m == t)
    if stage == "middle":
        lower = t + 1
        upper = 2 * t - 1 if family == "z1" else 2 * t
        return z3.And(t >= 1, m >= lower, m <= upper)
    if stage == "transition2":
        return z3.And(t >= 1, m == (2 * t if family == "z1" else 2 * t + 1))
    lower = 2 * t + 1 if family == "z1" else 2 * t + 2
    upper = 3 * t if family == "z1" else 3 * t + 1
    return z3.And(t >= 1, m >= lower, m <= upper)


PHASES = (
    "z1_early", "z1_transition1", "z1_middle", "z1_transition2", "z1_late",
    "z2_early", "z2_transition1", "z2_middle", "z2_transition2", "z2_late",
    "z4_early", "z4_late", "z5_early", "z5_late",
)


def tail_at_offset(offset, a, sigma, kind):
    return U_member(wrap2a(sigma + offset, a), a, kind)


def even_initial_bad(phase):
    t, m, x = z3.Ints("t m x")
    a, l, s, _L, _tail, _sigma, family = phase_data(phase, t, m)
    C = lambda y: zC(y, a, l, family)
    good = C(x) == z3.And(
        z3.Not(C(x - 3)), z3.Not(C(x - a - 3)),
        z3.Or(x < a, z3.Not(C(x - a))),
    )
    return z3.And(phase_constraints(phase, t, m), x >= 0, x < s, z3.Not(good))


def even_boundary_bad(phase):
    t, m, r = z3.Ints("t m r")
    a, l, s, _L, tail, sigma, family = phase_data(phase, t, m)
    x = s + r
    C = lambda y: zC(y, a, l, family)
    current = tail_at_offset(r, a, sigma, tail)
    previous = z3.If(
        x < a, z3.BoolVal(False),
        z3.If(r >= a, tail_at_offset(r - a, a, sigma, tail), C(x - a)),
    )
    good = current == z3.And(z3.Not(C(x - 3)), z3.Not(C(x - a - 3)), z3.Not(previous))
    return z3.And(phase_constraints(phase, t, m), r >= 0, r < 2 * a, z3.Not(good))


def previous_s(y, s, a, l, sigma, tail, family):
    offset = y - s
    return z3.If(
        y < 0, z3.BoolVal(False),
        z3.If(y >= s, tail_at_offset(offset, a, sigma, tail), zC(y, a, l, family)),
    )


def odd_initial_bad(phase):
    t, m, x = z3.Ints("t m x")
    a, l, s, L, _tail, _sigma, family = phase_data(phase, t, m)
    C = lambda y: zC(y, a, l, family)
    Cplus = lambda y: zC(y, a, L, family)
    good = Cplus(x) == z3.And(
        z3.Not(C(x - 3)), z3.Not(C(x - a - 3)),
        z3.Or(x < a, z3.Not(Cplus(x - a))),
    )
    return z3.And(phase_constraints(phase, t, m), x >= 0, x < s, z3.Not(good))


def odd_boundary_bad(phase):
    t, m, r = z3.Ints("t m r")
    a, l, s, L, tail, sigma, family = phase_data(phase, t, m)
    x = s + r
    Cplus = lambda y: zC(y, a, L, family)
    good = Cplus(x) == z3.And(
        z3.Not(previous_s(x - 3, s, a, l, sigma, tail, family)),
        z3.Not(previous_s(x - a - 3, s, a, l, sigma, tail, family)),
        z3.Or(x < a, z3.Not(Cplus(x - a))),
    )
    return z3.And(phase_constraints(phase, t, m), r >= 0, r < 2 * a, z3.Not(good))


def verify_symbolic(name, group, query, variables, scope):
    record = r5.solve_query(query, variables)
    if record["status"] != "unsat":
        raise AssertionError({"symbolic_proof_obligation_failed": name, "result": record})
    return {"name": name, "group": group, "scope": scope, "result": record}


def symbolic_proof_records():
    records = []
    t, r = z3.Ints("t r")
    for family in KINDS:
        a = kind_a(family, t)
        R = kind_R(family, a)
        domain = z3.And(t >= 1, r >= 0, r < R)
        static_queries = {
            "A_all_periods": z3.And(
                domain, zF(r, a, family),
                z3.Or(*[zF(wrap_signed(r - move, R), a, family)
                        for move in (3, a, a + 3)]),
            ),
            "B_first_period": z3.And(
                domain, z3.Not(zF(r, a, family)),
                z3.Not(z3.Or(*[
                    z3.And(r >= move, zF(r - move, a, family))
                    for move in (3, a, a + 3)
                ])),
            ),
            "B_later_periods": z3.And(
                domain, z3.Not(zF(r, a, family)),
                z3.Not(z3.Or(*[
                    zF(wrap_signed(r - move, R), a, family)
                    for move in (3, a, a + 3)
                ])),
            ),
        }
        for name, query in static_queries.items():
            records.append(verify_symbolic(
                f"{family}_{name}", "R8_STATIC_C3", query, [t, r],
                "ALL_T_GE1_AND_ALL_PERIOD_RESIDUES_IN_THE_GIVEN_MOD6_CLASS",
            ))

    tail_kinds = (
        "U0", "odd_mid", "mid_late", "even_lastmid", "late",
        "simple_even", "simple_odd",
    )
    av, u = z3.Ints("a u")
    domain_u = z3.And(av >= 7, u >= 0, u < 2 * av)
    for kind in tail_kinds:
        member = lambda value: U_member(value, av, kind)
        shift = lambda value: wrap2a(value, av)
        alt_bad = z3.And(domain_u, z3.Not(member(shift(u + av)) == z3.Not(member(u))))
        coverage_bad = z3.And(
            domain_u, z3.Not(member(shift(u + 3))),
            z3.Not(member(shift(u + av + 3))),
        )
        for suffix, query in (("alternation", alt_bad), ("coverage", coverage_bad)):
            records.append(verify_symbolic(
                f"{kind}_{suffix}", "R8_TAIL_PROPERTIES", query, [av, u],
                "ALL_A_GE7_AND_ALL_RESIDUES_MODULO_2A",
            ))

    functions = (even_initial_bad, even_boundary_bad, odd_initial_bad, odd_boundary_bad)
    for phase in PHASES:
        for function in functions:
            tv, mv = z3.Ints("t m")
            records.append(verify_symbolic(
                f"{phase}_{function.__name__}", "R8_BASE_WINDOW", function(phase), [tv, mv],
                "ALL_T_AND_ALL_M_IN_THE_STATED_PHASE_WITH_ALL_X_OR_R",
            ))

    z, move = z3.Ints("z move")
    for family in KINDS:
        a = kind_a(family, t)
        R = kind_R(family, a)
        offset = R + z - move
        w3_bad = z3.And(
            t >= 1, z >= 0,
            z3.Or(move == 3, move == a, move == a + 3),
            z < move, zF(offset, a, family),
        )
        records.append(verify_symbolic(
            f"{family}_W3_cross_boundary_offset_not_in_F", "R8_W3", w3_bad,
            [t, z, move], "ALL_T_ALL_Z_AND_ALL_THREE_CROSSING_MOVES",
        ))
    assert len(records) == 86, len(records)
    return records


# ---- Concrete certificates, adversarial tests and finite implementation grid ----

def true_instances():
    values = [
        (7, 1), (13, 2), (25, 1),
        (8, 1), (14, 2), (26, 1),
        (10, 1), (16, 2), (28, 1),
        (11, 1), (17, 2), (29, 1),
    ]
    for a, d in values:
        yield "c3", a, d, rule_c3(a, d), certificate_c3(a, d), make_box(a, d)
    for a, d in [(7, 2), (14, 1), (16, 1), (23, 1)]:
        box = make_box(a, d)
        yield (
            "c3_transpose", a, d, r6.transpose_rule(rule_c3(a, d)),
            r6.transpose_certificate(certificate_c3(a, d)), (box[1], box[0]),
        )


def mutants():
    a, d = 13, 1
    R = parameters(a)["R"]
    rule = rule_c3(a, d)
    yield (
        "wrong_window_slope", rule, certificate_c3(a, d, r_override=R + 1),
        make_box(a, d),
        lambda x, y: direct_z3_c3(a, d, x, y, r_override=R + 1),
    )

    a, d = 8, 1
    rule = rule_c3(a, d)
    certificate = [
        item for item in certificate_c3(a, d)
        if not item["label"].startswith("permanent_r0_")
    ]
    yield (
        "missing_permanent_blocks_in_phase_zero", rule, certificate, make_box(a, d),
        lambda x, y: direct_z3_c3(a, d, x, y, disabled_permanent_phase=0),
    )

    a, d = 10, 1
    rule = rule_c3(a, d)
    certificate = [
        item for item in certificate_c3(a, d)
        if item["label"] != "tail_r0_b0_rho0"
    ]
    yield (
        "missing_row_zero_tail_residue", rule, certificate, make_box(a, d),
        lambda x, y: direct_z3_c3(a, d, x, y, disabled_tail_residue=(0, 0)),
    )

    a, d = 11, 1
    rule = rule_c3(a, d)
    certificate = certificate_c3(a, d) + [
        ls((a, 0), (), "deliberate_extra_P_point")
    ]
    yield (
        "extra_P_point_with_P_successor", rule, certificate, make_box(a, d),
        lambda x, y: z3.Or(direct_z3_c3(a, d, x, y), z3.And(x == a, y == 0)),
    )


def parameter_grid_sweep():
    comparisons = 0
    values = 0
    kind_counts = {kind: 0 for kind in KINDS}
    for a in range(7, 62):
        if a % 3 == 0:
            continue
        values += 1
        data = parameters(a)
        kind_counts[data["kind"]] += 1
        R, H = data["R"], data["H"]
        width, height = 5 * R + 4 * a + 10, 3 * H + 5
        actual = r5.exact_p_positions(rule_c3(a, 1), width, height)
        direct = {
            (x, y) for x in range(width) for y in range(height)
            if direct_candidate_c3(a, 1, x, y)
        }
        if actual != direct:
            raise AssertionError({
                "grid_mismatch": a,
                "actual_minus_direct": sorted(actual - direct)[:20],
                "direct_minus_actual": sorted(direct - actual)[:20],
            })
        comparisons += width * height
    return {
        "a_range": [7, 61], "excluded_multiples_of_3": True, "normalized_d": 1,
        "parameter_values": values, "kind_counts": kind_counts,
        "position_comparisons": comparisons, "mismatch_count": 0,
        "scope": "Finite implementation sweep only; all-parameter coverage comes from R8 symbolic proofs and induction.",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    parser.add_argument("--skip-grid", action="store_true")
    parser.add_argument("--symbolic-only", action="store_true")
    args = parser.parse_args()

    symbolic_records = symbolic_proof_records()
    if args.symbolic_only:
        output = Path(args.output)
        output.write_text(json.dumps({
            "format": FORMAT + "-SYMBOLIC-DEVELOPMENT",
            "symbolic_proof_query_count": len(symbolic_records),
            "symbolic_proof_unsat_count": sum(
                record["result"]["status"] == "unsat" for record in symbolic_records
            ),
            "symbolic_proof_obligations": symbolic_records,
            "status": "PASS",
        }, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
        print(json.dumps({
            "status": "PASS", "symbolic_proof_unsat": len(symbolic_records),
            "log_sha256": hashlib.sha256(output.read_bytes()).hexdigest(),
        }, sort_keys=True))
        return

    true_records = [verify_true_instance(*item) for item in true_instances()]
    static_records = [verify_static_instance(a) for a in (7, 8, 10, 11, 13, 14, 16, 17)]
    mutant_records = [r6.verify_mutant(*item) for item in mutants()]
    grid = None if args.skip_grid else parameter_grid_sweep()

    symbolic_queries = [record["result"] for record in symbolic_records]
    true_queries = [q for record in true_records for q in record["queries"].values()]
    static_queries = [q for record in static_records for q in record["queries"].values()]
    mutant_queries = [q for record in mutant_records for q in record["queries"].values()]
    all_queries = symbolic_queries + true_queries + static_queries + mutant_queries
    unknown_count = sum(q["status"] == "unknown" for q in all_queries)
    if unknown_count:
        raise AssertionError("unknown SMT state encountered")

    groups = sorted({record["group"] for record in symbolic_records})
    log = {
        "format": FORMAT,
        "mathematical_scope": (
            "R8 gives explicit all-parameter formulas in every nonmultiple-of-3 "
            "residue class for c=3. With R4 and R6, H_a(3,d) is solved for every "
            "a,d>=1. General c and the full three-move class remain open."
        ),
        "symbolic_proof_scope": (
            "Eighty-six all-parameter counterexample queries: no upper bound on t,m; "
            "infinite tails are closed by general alternation/coverage induction."
        ),
        "global_formula_representation": (
            "Quantifier-free Presburger formulas on unbounded nonnegative integer variables."
        ),
        "solver_timeout_ms_per_query": SOLVER_TIMEOUT_MS,
        "symbolic_proof_query_count": len(symbolic_queries),
        "symbolic_proof_unsat_count": sum(q["status"] == "unsat" for q in symbolic_queries),
        "symbolic_group_counts": {
            group: sum(record["group"] == group for record in symbolic_records)
            for group in groups
        },
        "true_2d_instance_count": len(true_records),
        "family_counts": {
            family: sum(record["family"] == family for record in true_records)
            for family in ["c3", "c3_transpose"]
        },
        "kind_counts_true_instances": {
            kind: sum(record["kind"] == kind for record in true_records)
            for kind in KINDS
        },
        "true_2d_global_query_count": len(true_queries),
        "true_2d_global_unsat_count": sum(q["status"] == "unsat" for q in true_queries),
        "static_fixed_instance_count": len(static_records),
        "static_fixed_global_query_count": len(static_queries),
        "static_fixed_global_unsat_count": sum(q["status"] == "unsat" for q in static_queries),
        "mutant_count": len(mutant_records),
        "mutants_rejected": sum(
            record["rejected_by_at_least_one_global_counterexample"]
            for record in mutant_records
        ),
        "unknown_count": unknown_count,
        "total_2d_position_comparisons_per_representation": sum(
            record["position_comparisons_per_representation"] for record in true_records
        ),
        "total_static_position_comparisons_per_representation": sum(
            record["position_comparisons_per_representation"] for record in static_records
        ),
        "total_2d_linear_sets": sum(record["linear_set_count"] for record in true_records),
        "parameter_grid_sweep": grid,
        "symbolic_proof_obligations": symbolic_records,
        "true_2d_instances": true_records,
        "static_fixed_instances": static_records,
        "mutants": mutant_records,
        "c3_all_a_d_proved_with_R4_R6": True,
        "general_H_a_c_d_parameters_proved": False,
        "general_semilinearity_proved": False,
        "full_class_local_L3_awarded": False,
        "completed_local_L3_count": 8,
        "round_9_started": False,
        "status": "PASS",
    }
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(
        json.dumps(log, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    print(json.dumps({
        "status": "PASS", "symbolic_proof_unsat": log["symbolic_proof_unsat_count"],
        "true_2d_instances": len(true_records),
        "true_2d_global_unsat": log["true_2d_global_unsat_count"],
        "static_fixed_instances": len(static_records),
        "static_fixed_global_unsat": log["static_fixed_global_unsat_count"],
        "mutants_rejected": log["mutants_rejected"], "unknown": unknown_count,
        "comparisons_2d_per_representation": log["total_2d_position_comparisons_per_representation"],
        "linear_sets_2d": log["total_2d_linear_sets"],
        "grid_comparisons": None if grid is None else grid["position_comparisons"],
        "log_sha256": digest,
    }, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
