#!/usr/bin/env python3
"""Round 9 all-parameter c=4 certificates and symbolic window proofs.

Six residue classes modulo 8 receive explicit static blocks, finite prefixes,
periodic tails and higher-window formulas. Together with R4 and R6 this covers
H_a(4,d) for every a,d>=1. Finite grids are implementation checks only;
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

FORMAT = "L3-A-2D3V-R9-C4-ALL-PARAMETERS-V1"
SOLVER_TIMEOUT_MS = 120000
r5.SOLVER_TIMEOUT_MS = SOLVER_TIMEOUT_MS
KINDS = ("w1", "w2", "w3", "w5", "w6", "w7")


def ls(base, periods, label):
    return {"base": tuple(base), "periods": tuple(tuple(p) for p in periods), "label": label}


@lru_cache(None)
def parameters(a):
    assert a >= 9 and a % 4 != 0
    kind = {1: "w1", 2: "w2", 3: "w3", 5: "w5", 6: "w6", 7: "w7"}[a % 8]
    t = a // 8
    assert t >= 1
    if kind == "w1":
        N, R = 4 * t + 1, 8 * a + 4
    elif kind == "w2":
        N, R = 2 * t + 1, 4 * a + 4
    elif kind == "w3":
        N, R = 4 * t + 3, 8 * a + 12
    else:
        N = t + 1
        R = 2 * a + {5: 3, 6: 2, 7: 1}[a % 8]
    return {"a": a, "kind": kind, "t": t, "N": N, "H": 2 * N, "R": R}


def in_e4(x):
    return x >= 0 and x % 8 in (0, 1, 2, 3)


@lru_cache(None)
def f_set(a):
    data = parameters(a)
    kind, R = data["kind"], data["R"]
    if kind == "w1":
        F = tuple(x for x in range(R) if any(
            b <= x < b + a and (x - b + shift) % 8 in (0, 1, 2, 3)
            for b, shift in ((0, 0), (2 * a, 1), (4 * a, 2), (6 * a, 3))
        ))
    elif kind == "w2":
        F = tuple(x for x in range(R) if
                  (0 <= x < a and in_e4(x)) or
                  (2 * a <= x < 3 * a and (x - 2 * a + 2) % 8 in (0, 1, 2, 3)))
    elif kind == "w3":
        F = tuple(x for x in range(R) if any(
            b <= x < b + length and (x - b + shift) % 8 in (0, 1, 2, 3)
            for b, shift, length in (
                (0, 0, a), (2 * a, 3, a + 4),
                (4 * a + 4, 2, a + 4), (6 * a + 8, 1, a),
            )
        ))
    else:
        F = tuple(x for x in range(a) if in_e4(x))
    assert len(F) == 4 * data["N"], (a, len(F), data)
    return F


@lru_cache(None)
def cutoff_l(a, m):
    data = parameters(a)
    kind, t, N = data["kind"], data["t"], data["N"]
    assert 0 <= m < N
    if kind in ("w5", "w6", "w7"):
        return 8 * m + 4
    if kind == "w1":
        if m < t:
            return 8 * m + 4
        if m == t:
            return 2 * a + 3
        if m < 2 * t:
            return 2 * a + 8 * (m - t) + 3
        if m == 2 * t:
            return 4 * a + 2
        if m < 3 * t:
            return 4 * a + 8 * (m - 2 * t) + 2
        if m == 3 * t:
            return 6 * a + 1
        return 6 * a + 8 * (m - 3 * t) + 1
    if kind == "w2":
        if m < t:
            return 8 * m + 4
        if m == t:
            return 2 * a + 2
        return 2 * a + 8 * (m - t) + 2
    if m < t:
        return 8 * m + 4
    if m == t:
        return 2 * a + 1
    if m <= 2 * t:
        return 2 * a + 8 * (m - t) + 1
    if m == 2 * t + 1:
        return 4 * a + 6
    if m <= 3 * t + 1:
        return 4 * a + 8 * (m - 2 * t - 1) + 6
    if m == 3 * t + 2:
        return 6 * a + 11
    return 6 * a + 8 * (m - 3 * t - 2) + 11


@lru_cache(None)
def c_set(a, m):
    L = cutoff_l(a, m)
    result = tuple(x for x in f_set(a) if x < L)
    assert len(result) == 4 * (m + 1), (a, m, len(result), L)
    if m == parameters(a)["N"] - 1:
        assert result == f_set(a)
    return result


@lru_cache(None)
def tail_spec(a, m):
    data = parameters(a)
    kind, t, N = data["kind"], data["t"], data["N"]
    assert 1 <= m < N
    s = cutoff_l(a, m - 1) + 4
    if kind in ("w5", "w6", "w7") or m <= t:
        name, U = "U0", set(range(a))
    elif kind == "w1":
        if m <= 2 * t:
            name, U = "h1", {0, 1, 2} | set(range(4, a)) | {a + 3}
        elif m <= 3 * t:
            name, U = "h2", {0, 1} | set(range(4, a)) | {a + 2, a + 3}
        else:
            name, U = "h3", {0} | set(range(4, a)) | {a + 1, a + 2, a + 3}
    elif kind == "w2":
        name, U = "h2", {0, 1} | set(range(4, a)) | {a + 2, a + 3}
    elif m <= 2 * t:
        name, U = "h3", {0} | set(range(4, a)) | {a + 1, a + 2, a + 3}
    elif m == 2 * t + 1:
        name, U = "C1", set(range(4, a + 4))
    elif m <= 3 * t + 1:
        name, U = "B2", {4, 5} | set(range(8, a + 4)) | {a + 6, a + 7}
    elif m == 3 * t + 2:
        name, U = "C2", set(range(8, a + 8))
    else:
        name, U = "B3", {8, 9, 10} | set(range(12, a + 8)) | {(a + 11) % (2 * a)}
    assert len(U) == a, (a, m, name, len(U))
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


def certificate_c4(a, d, r_override=None):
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
    expected = d * N * (12 * N + a)
    assert len(result) == expected, (a, d, len(result), expected)
    return result


def direct_candidate_c4(a, d, x, y, r_override=None):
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


def direct_z3_c4(a, d, x, y, r_override=None,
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


def rule_c4(a, d):
    return ((a, 0), (4, d), (a + 4, d))


def make_box(a, d):
    data = parameters(a)
    return max(80, 5 * data["R"] + 4 * a + 16), d * (3 * data["H"] + 4)


def family_candidate(family, a, d, x, y, **kwargs):
    if family == "c4_transpose":
        return direct_candidate_c4(a, d, y, x, **kwargs)
    return direct_candidate_c4(a, d, x, y, **kwargs)


def family_z3(family, a, d, x, y, **kwargs):
    if family == "c4_transpose":
        return direct_z3_c4(a, d, y, x, **kwargs)
    return direct_z3_c4(a, d, x, y, **kwargs)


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
        "expected_linear_set_count": d * data["N"] * (12 * data["N"] + a),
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
    actual = set(x for x, value in enumerate(r6.exact_static((4, a, a + 4), width)) if value)
    direct = {x for x in range(width) if x % R in F}
    if certified != actual or direct != actual:
        raise AssertionError({"static_representation_mismatch": a})
    queries = r6.global_ab_static_moves((4, a, a + 4), R, F)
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

def zE4(x, shift=0):
    value = (x + shift) % 8
    return z3.Or(value == 0, value == 1, value == 2, value == 3)


def kind_a(kind, t):
    return 8 * t + {"w1": 1, "w2": 2, "w3": 3, "w5": 5, "w6": 6, "w7": 7}[kind]


def kind_R(kind, a):
    if kind == "w1":
        return 8 * a + 4
    if kind == "w2":
        return 4 * a + 4
    if kind == "w3":
        return 8 * a + 12
    return 2 * a + {"w5": 3, "w6": 2, "w7": 1}[kind]


def zF(x, a, kind):
    if kind == "w1":
        return z3.Or(*[
            z3.And(x >= b, x < b + a, zE4(x - b, shift))
            for b, shift in ((0, 0), (2 * a, 1), (4 * a, 2), (6 * a, 3))
        ])
    if kind == "w2":
        return z3.Or(
            z3.And(x >= 0, x < a, zE4(x)),
            z3.And(x >= 2 * a, x < 3 * a, zE4(x - 2 * a, 2)),
        )
    if kind == "w3":
        return z3.Or(
            z3.And(x >= 0, x < a, zE4(x)),
            z3.And(x >= 2 * a, x < 3 * a + 4, zE4(x - 2 * a, 3)),
            z3.And(x >= 4 * a + 4, x < 5 * a + 8, zE4(x - 4 * a - 4, 2)),
            z3.And(x >= 6 * a + 8, x < 7 * a + 8, zE4(x - 6 * a - 8, 1)),
        )
    return z3.And(x >= 0, x < a, zE4(x))


def zC(x, a, cutoff, kind):
    return z3.And(zF(x, a, kind), x >= 0, x < cutoff)


def U_member(u, a, kind):
    if kind == "U0":
        return z3.And(u >= 0, u < a)
    if kind == "h1":
        return z3.Or(u == 0, u == 1, u == 2, z3.And(u >= 4, u < a), u == a + 3)
    if kind == "h2":
        return z3.Or(u == 0, u == 1, z3.And(u >= 4, u < a), u == a + 2, u == a + 3)
    if kind == "h3":
        return z3.Or(u == 0, z3.And(u >= 4, u < a),
                     z3.And(u >= a + 1, u <= a + 3))
    if kind == "C1":
        return z3.And(u >= 4, u <= a + 3)
    if kind == "B2":
        return z3.Or(u == 4, u == 5, z3.And(u >= 8, u <= a + 3),
                     u == a + 6, u == a + 7)
    if kind == "C2":
        return z3.And(u >= 8, u <= a + 7)
    if kind == "B3":
        wrapped_last = z3.If(a == 11, 0, a + 11)
        return z3.Or(u == 8, u == 9, u == 10,
                     z3.And(u >= 12, u <= a + 7), u == wrapped_last)
    raise ValueError(kind)


def wrap_signed(value, R):
    return z3.If(value < 0, value + R, value)


def phase_data(phase, t, m):
    family = phase.split("_")[0]
    stage = phase[len(family) + 1:]
    a = kind_a(family, t)
    if family in ("w5", "w6", "w7"):
        l, L, tail = 8 * m - 4, 8 * m + 4, "U0"
    elif family == "w2":
        if stage == "early":
            l, L, tail = 8 * m - 4, 8 * m + 4, "U0"
        elif stage == "transition1":
            l, L, tail = 8 * m - 4, 2 * a + 2, "U0"
        else:
            l = 2 * a + 8 * (m - t - 1) + 2
            L, tail = 2 * a + 8 * (m - t) + 2, "h2"
    elif family == "w1":
        if stage == "early":
            l, L, tail = 8 * m - 4, 8 * m + 4, "U0"
        elif stage == "transition1":
            l, L, tail = 8 * m - 4, 2 * a + 3, "U0"
        elif stage == "middle1":
            l = 2 * a + 8 * (m - t - 1) + 3
            L, tail = 2 * a + 8 * (m - t) + 3, "h1"
        elif stage == "transition2":
            l, L, tail = 2 * a + 8 * t - 5, 4 * a + 2, "h1"
        elif stage == "middle2":
            l = 4 * a + 8 * (m - 2 * t - 1) + 2
            L, tail = 4 * a + 8 * (m - 2 * t) + 2, "h2"
        elif stage == "transition3":
            l, L, tail = 4 * a + 8 * t - 6, 6 * a + 1, "h2"
        else:
            l = 6 * a + 8 * (m - 3 * t - 1) + 1
            L, tail = 6 * a + 8 * (m - 3 * t) + 1, "h3"
    else:
        if stage == "early":
            l, L, tail = 8 * m - 4, 8 * m + 4, "U0"
        elif stage == "transition1":
            l, L, tail = 8 * m - 4, 2 * a + 1, "U0"
        elif stage == "middle1":
            l = 2 * a + 8 * (m - t - 1) + 1
            L, tail = 2 * a + 8 * (m - t) + 1, "h3"
        elif stage == "transition2":
            l, L, tail = 2 * a + 8 * t + 1, 4 * a + 6, "C1"
        elif stage == "middle2":
            l = 4 * a + 8 * (m - 2 * t - 2) + 6
            L, tail = 4 * a + 8 * (m - 2 * t - 1) + 6, "B2"
        elif stage == "transition3":
            l, L, tail = 4 * a + 8 * t + 6, 6 * a + 11, "C2"
        else:
            l = 6 * a + 8 * (m - 3 * t - 3) + 11
            L = 6 * a + 8 * (m - 3 * t - 2) + 11
            tail = "B3"
    s = l + 4
    sigma = s % (2 * a)
    return a, l, s, L, tail, sigma, family


def phase_constraints(phase, t, m):
    family = phase.split("_")[0]
    stage = phase[len(family) + 1:]
    if stage == "early":
        if family in ("w5", "w6", "w7"):
            return z3.And(t >= 1, m >= 1, m <= t)
        return z3.And(t >= 2, m >= 1, m <= t - 1)
    if stage == "transition1":
        return z3.And(t >= 1, m == t)
    if family == "w2":
        return z3.And(t >= 1, m >= t + 1, m <= 2 * t)
    if stage == "middle1":
        upper = 2 * t - 1 if family == "w1" else 2 * t
        return z3.And(t >= 1, m >= t + 1, m <= upper)
    if stage == "transition2":
        return z3.And(t >= 1, m == (2 * t if family == "w1" else 2 * t + 1))
    if stage == "middle2":
        lower = 2 * t + 1 if family == "w1" else 2 * t + 2
        upper = 3 * t - 1 if family == "w1" else 3 * t + 1
        return z3.And(t >= 1, m >= lower, m <= upper)
    if stage == "transition3":
        return z3.And(t >= 1, m == (3 * t if family == "w1" else 3 * t + 2))
    lower = 3 * t + 1 if family == "w1" else 3 * t + 3
    upper = 4 * t if family == "w1" else 4 * t + 2
    return z3.And(t >= 1, m >= lower, m <= upper)


PHASES = (
    "w1_early", "w1_transition1", "w1_middle1", "w1_transition2",
    "w1_middle2", "w1_transition3", "w1_late",
    "w2_early", "w2_transition1", "w2_late",
    "w3_early", "w3_transition1", "w3_middle1", "w3_transition2",
    "w3_middle2", "w3_transition3", "w3_late",
    "w5_early", "w6_early", "w7_early",
)


def tail_at_offset(offset, a, sigma, kind):
    return U_member((sigma + offset) % (2 * a), a, kind)


def even_initial_bad(phase):
    t, m, x = z3.Ints("t m x")
    a, l, s, _L, _tail, _sigma, family = phase_data(phase, t, m)
    C = lambda y: zC(y, a, l, family)
    good = C(x) == z3.And(
        z3.Not(C(x - 4)), z3.Not(C(x - a - 4)),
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
    good = current == z3.And(z3.Not(C(x - 4)), z3.Not(C(x - a - 4)), z3.Not(previous))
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
        z3.Not(C(x - 4)), z3.Not(C(x - a - 4)),
        z3.Or(x < a, z3.Not(Cplus(x - a))),
    )
    return z3.And(phase_constraints(phase, t, m), x >= 0, x < s, z3.Not(good))


def odd_boundary_bad(phase):
    t, m, r = z3.Ints("t m r")
    a, l, s, L, tail, sigma, family = phase_data(phase, t, m)
    x = s + r
    Cplus = lambda y: zC(y, a, L, family)
    good = Cplus(x) == z3.And(
        z3.Not(previous_s(x - 4, s, a, l, sigma, tail, family)),
        z3.Not(previous_s(x - a - 4, s, a, l, sigma, tail, family)),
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
                        for move in (4, a, a + 4)]),
            ),
            "B_first_period": z3.And(
                domain, z3.Not(zF(r, a, family)),
                z3.Not(z3.Or(*[
                    z3.And(r >= move, zF(r - move, a, family))
                    for move in (4, a, a + 4)
                ])),
            ),
            "B_later_periods": z3.And(
                domain, z3.Not(zF(r, a, family)),
                z3.Not(z3.Or(*[
                    zF(wrap_signed(r - move, R), a, family)
                    for move in (4, a, a + 4)
                ])),
            ),
        }
        for name, query in static_queries.items():
            records.append(verify_symbolic(
                f"{family}_{name}", "R9_STATIC_C4", query, [t, r],
                "ALL_T_GE1_AND_ALL_PERIOD_RESIDUES_IN_THE_GIVEN_MOD8_CLASS",
            ))

    tail_kinds = ("U0", "h1", "h2", "h3", "C1", "B2", "C2", "B3")
    av, u = z3.Ints("a u")
    for kind in tail_kinds:
        lower_a = 9 if kind in ("U0", "h1", "h2", "h3") else 11
        domain_u = z3.And(av >= lower_a, u >= 0, u < 2 * av)
        member = lambda value: U_member(value, av, kind)
        shift = lambda value: value % (2 * av)
        alt_bad = z3.And(domain_u, z3.Not(member(shift(u + av)) == z3.Not(member(u))))
        coverage_bad = z3.And(
            domain_u, z3.Not(member(shift(u + 4))),
            z3.Not(member(shift(u + av + 4))),
        )
        for suffix, query in (("alternation", alt_bad), ("coverage", coverage_bad)):
            records.append(verify_symbolic(
                f"{kind}_{suffix}", "R9_TAIL_PROPERTIES", query, [av, u],
                f"ALL_A_GE{lower_a}_AND_ALL_RESIDUES_MODULO_2A",
            ))

    functions = (even_initial_bad, even_boundary_bad, odd_initial_bad, odd_boundary_bad)
    for phase in PHASES:
        for function in functions:
            tv, mv = z3.Ints("t m")
            records.append(verify_symbolic(
                f"{phase}_{function.__name__}", "R9_BASE_WINDOW", function(phase), [tv, mv],
                "ALL_T_AND_ALL_M_IN_THE_STATED_PHASE_WITH_ALL_X_OR_R",
            ))

    z, move = z3.Ints("z move")
    for family in KINDS:
        a = kind_a(family, t)
        R = kind_R(family, a)
        offset = R + z - move
        w3_bad = z3.And(
            t >= 1, z >= 0,
            z3.Or(move == 4, move == a, move == a + 4),
            z < move, zF(offset, a, family),
        )
        records.append(verify_symbolic(
            f"{family}_W3_cross_boundary_offset_not_in_F", "R9_W3", w3_bad,
            [t, z, move], "ALL_T_ALL_Z_AND_ALL_THREE_CROSSING_MOVES",
        ))
    assert len(records) == 120, len(records)
    return records


# ---- Concrete certificates, adversarial tests and finite implementation grid ----

def true_instances():
    values = [
        (9, 1), (17, 2), (25, 1),
        (10, 1), (18, 2), (26, 1),
        (11, 1), (19, 2), (27, 1),
        (13, 1), (21, 2), (29, 1),
        (14, 1), (22, 2), (30, 1),
        (15, 1), (23, 2), (31, 1),
    ]
    for a, d in values:
        yield "c4", a, d, rule_c4(a, d), certificate_c4(a, d), make_box(a, d)
    for a, d in [(9, 2), (18, 1), (19, 1), (23, 1)]:
        box = make_box(a, d)
        yield (
            "c4_transpose", a, d, r6.transpose_rule(rule_c4(a, d)),
            r6.transpose_certificate(certificate_c4(a, d)), (box[1], box[0]),
        )


def mutants():
    a, d = 17, 1
    R = parameters(a)["R"]
    rule = rule_c4(a, d)
    yield (
        "wrong_window_slope", rule, certificate_c4(a, d, r_override=R + 1),
        make_box(a, d),
        lambda x, y: direct_z3_c4(a, d, x, y, r_override=R + 1),
    )

    a, d = 10, 1
    rule = rule_c4(a, d)
    certificate = [
        item for item in certificate_c4(a, d)
        if not item["label"].startswith("permanent_r0_")
    ]
    yield (
        "missing_permanent_blocks_in_phase_zero", rule, certificate, make_box(a, d),
        lambda x, y: direct_z3_c4(a, d, x, y, disabled_permanent_phase=0),
    )

    a, d = 13, 1
    rule = rule_c4(a, d)
    certificate = [
        item for item in certificate_c4(a, d)
        if item["label"] != "tail_r0_b0_rho0"
    ]
    yield (
        "missing_row_zero_tail_residue", rule, certificate, make_box(a, d),
        lambda x, y: direct_z3_c4(a, d, x, y, disabled_tail_residue=(0, 0)),
    )

    a, d = 11, 1
    rule = rule_c4(a, d)
    certificate = certificate_c4(a, d) + [
        ls((a, 0), (), "deliberate_extra_P_point")
    ]
    yield (
        "extra_P_point_with_P_successor", rule, certificate, make_box(a, d),
        lambda x, y: z3.Or(direct_z3_c4(a, d, x, y), z3.And(x == a, y == 0)),
    )


def parameter_grid_sweep():
    comparisons = 0
    values = 0
    kind_counts = {kind: 0 for kind in KINDS}
    for a in range(9, 58):
        if a % 4 == 0:
            continue
        values += 1
        data = parameters(a)
        kind_counts[data["kind"]] += 1
        R, H = data["R"], data["H"]
        width, height = 5 * R + 4 * a + 10, 3 * H + 5
        actual = r5.exact_p_positions(rule_c4(a, 1), width, height)
        direct = {
            (x, y) for x in range(width) for y in range(height)
            if direct_candidate_c4(a, 1, x, y)
        }
        if actual != direct:
            raise AssertionError({
                "grid_mismatch": a,
                "actual_minus_direct": sorted(actual - direct)[:20],
                "direct_minus_actual": sorted(direct - actual)[:20],
            })
        comparisons += width * height
    return {
        "a_range": [9, 57], "excluded_multiples_of_4": True, "normalized_d": 1,
        "parameter_values": values, "kind_counts": kind_counts,
        "position_comparisons": comparisons, "mismatch_count": 0,
        "scope": "Finite implementation sweep only; all-parameter coverage comes from R9 symbolic proofs and induction.",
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
    static_records = [verify_static_instance(a) for a in (
        9, 10, 11, 13, 14, 15, 17, 18, 19, 21, 22, 23,
    )]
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
            "R9 gives explicit all-parameter formulas in every nonmultiple-of-4 "
            "residue class for c=4. With R4 and R6, H_a(4,d) is solved for every "
            "a,d>=1. General c and the full three-move class remain open."
        ),
        "symbolic_proof_scope": (
            "One hundred twenty all-parameter counterexample queries: no upper bound "
            "on t,m; infinite tails are closed by general alternation/coverage induction."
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
            for family in ["c4", "c4_transpose"]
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
        "c4_all_a_d_proved_with_R4_R6": True,
        "general_H_a_c_d_parameters_proved": False,
        "general_semilinearity_proved": False,
        "full_class_local_L3_awarded": False,
        "completed_local_L3_count": 8,
        "round_10_started": False,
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
