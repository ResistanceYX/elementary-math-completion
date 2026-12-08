#!/usr/bin/env python3
"""Round 7 all-parameter c=2 certificates and symbolic window proofs.

R7-STATIC-C2, R7-BASE-WINDOW and R7-ODD-C2-WINDOW cover every odd a>=5.
Together with R4 and R6 this covers H_a(2,d) for every a,d>=1.
Finite grids are implementation checks only; symbolic queries have no a/m bound.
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

FORMAT = "L3-A-2D3V-R7-C2-ALL-PARAMETERS-V1"
SOLVER_TIMEOUT_MS = 120000
r5.SOLVER_TIMEOUT_MS = SOLVER_TIMEOUT_MS


def ls(base, periods, label):
    return {"base": tuple(base), "periods": tuple(tuple(p) for p in periods), "label": label}


@lru_cache(None)
def parameters(a):
    assert a >= 5 and a % 2 == 1
    K = (a - 1) // 2
    return {
        "a": a, "K": K, "H": a + 1, "R": 4 * a + 2,
        "t": a // 4, "ell": (a - 1 + 3) // 4,
        "epsilon": 1 if a % 4 == 1 else 3,
    }


def in_e2(x):
    return x >= 0 and x % 4 in (0, 1)


def in_f_base(a, x):
    if 0 <= x < a:
        return in_e2(x)
    return 2 * a <= x < 3 * a and in_e2(3 * a - 1 - x)


@lru_cache(None)
def f_set(a):
    E = {x for x in range(a) if in_e2(x)}
    return tuple(sorted(E | {3 * a - 1 - x for x in E}))


@lru_cache(None)
def cutoff_l(a, m):
    data = parameters(a)
    K, ell, eps = data["K"], data["ell"], data["epsilon"]
    assert 0 <= m <= K
    if m < ell:
        return 4 * m + 2
    return 2 * a + 4 * (m - ell) + eps


@lru_cache(None)
def c_set(a, m):
    L = cutoff_l(a, m)
    result = tuple(x for x in f_set(a) if x < L)
    assert len(result) == 2 * (m + 1)
    if m == parameters(a)["K"]:
        assert result == f_set(a) and L == 3 * a
    return result


@lru_cache(None)
def tail_spec(a, m):
    data = parameters(a)
    K, t = data["K"], data["t"]
    assert 1 <= m <= K
    if m <= t:
        s, kind = 4 * m, "early"
    elif a % 4 == 1:
        s, kind = 2 * a + 4 * (m - t) - 1, "late1"
    else:
        s, kind = 2 * a + 4 * (m - t) - 3, "late3"
    if kind == "early":
        U = tuple(range(a))
    elif kind == "late1":
        U = tuple(sorted({0, a + 1} | set(range(2, a))))
    else:
        U = tuple(range(1, a + 1))
    assert len(U) == a
    return s, kind, U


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
    data = parameters(a)
    H, K = data["H"], data["K"]
    assert 0 <= r < H
    if x < 0:
        return False
    if r == 0:
        return (x // a) % 2 == 0
    if r % 2 == 1:
        return x in c_set(a, (r - 1) // 2)
    m = r // 2
    assert 1 <= m <= K
    return x in c_set(a, m - 1) or tail_member(a, m, x)


def certificate_odd_c2(a, d, r_override=None):
    data = parameters(a)
    H, K = data["H"], data["K"]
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
    expected = d * (a + 1) * (4 * a + 3) // 2
    assert len(result) == expected, (a, d, len(result), expected)
    return result


def direct_candidate_c2(a, d, x, y, r_override=None):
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


def z3_e2(x):
    return z3.Or(zmod(x, 4) == 0, zmod(x, 4) == 1)


def z3_f_base(a, x):
    low = z3.And(x >= 0, x < a, z3_e2(x))
    high = z3.And(x >= 2 * a, x < 3 * a, z3_e2(3 * a - 1 - x))
    return z3.Or(low, high)


def z3_c_prefix(a, m, x):
    # Concrete fixed-a formulas use the same finite points as the certificate.
    # The independent all-parameter symbolic prover below keeps the modular
    # definition zC; avoiding nested moduli here substantially reduces SMT time.
    return z3.Or(*[x == b for b in c_set(a, m)])


def z3_base_contains(a, r, z, disabled_tail_residue=None):
    data = parameters(a)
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


def direct_z3_c2(a, d, x, y, r_override=None,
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


def rule_c2(a, d):
    return ((a, 0), (2, d), (a + 2, d))


def make_box(a, d):
    data = parameters(a)
    return max(60, 5 * data["R"] + 4 * a + 12), d * (3 * data["H"] + 4)


def family_candidate(family, a, d, x, y, **kwargs):
    if family == "odd_c2_transpose":
        return direct_candidate_c2(a, d, y, x, **kwargs)
    return direct_candidate_c2(a, d, x, y, **kwargs)


def family_z3(family, a, d, x, y, **kwargs):
    if family == "odd_c2_transpose":
        return direct_z3_c2(a, d, y, x, **kwargs)
    return direct_z3_c2(a, d, x, y, **kwargs)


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
    return {
        "family": family, "a": a, "d": d,
        "K": parameters(a)["K"], "H": parameters(a)["H"], "R": parameters(a)["R"],
        "rule": [list(move) for move in rule], "box": list(box),
        "position_comparisons_per_representation": box[0] * box[1],
        "linear_set_count": len(certificate),
        "expected_linear_set_count": d * (a + 1) * (4 * a + 3) // 2,
        "certificate_sha256": r5.certificate_sha256(certificate),
        "queries": queries,
        "finite_certificate_equals_exact_dp": True,
        "finite_direct_formula_equals_exact_dp": True,
    }


def verify_static_instance(a):
    R = parameters(a)["R"]
    F = f_set(a)
    width = 4 * R + 5
    certificate = [ls((b,), ((R,),), f"static_b{b}") for b in F]
    certified = r5.enumerate_linear_sets(certificate, width)
    actual = set(x for x, value in enumerate(r6.exact_static((2, a, a + 2), width)) if value)
    direct = {x for x in range(width) if x % R in F}
    if certified != actual or direct != actual:
        raise AssertionError({"static_representation_mismatch": a})
    queries = r6.global_ab_static_moves((2, a, a + 2), R, F)
    if [q["status"] for q in queries.values()] != ["unsat", "unsat"]:
        raise AssertionError({"static_global_failure": a, "queries": queries})
    return {
        "a": a, "R": R, "F_size": len(F), "box_width": width,
        "position_comparisons_per_representation": width,
        "linear_set_count": len(certificate), "queries": queries,
        "finite_certificate_equals_exact_dp": True,
        "finite_direct_formula_equals_exact_dp": True,
    }


# ---- All-parameter symbolic proof obligations ----

def zE2(x):
    return z3.Or(x % 4 == 0, x % 4 == 1)


def zF(x, a):
    low = z3.And(x >= 0, x < a, zE2(x))
    high = z3.And(x >= 2 * a, x < 3 * a, zE2(3 * a - 1 - x))
    return z3.Or(low, high)


def zC(x, a, cutoff):
    return z3.And(zF(x, a), x >= 0, x < cutoff)


def U_member(u, a, kind):
    if kind == "early":
        return z3.And(u >= 0, u < a)
    if kind == "late1":
        return z3.Or(u == 0, z3.And(u >= 2, u < a), u == a + 1)
    return z3.And(u >= 1, u <= a)


def wrap2a(value, a):
    return z3.If(value >= 2 * a, value - 2 * a, value)


def wrap_signed(value, R):
    return z3.If(value < 0, value + R, value)


def phase_data(kind, t, m):
    if kind.startswith("m1"):
        a = 4 * t + 1
        if kind == "m1_early":
            l, s, L, tail = 4 * m - 2, 4 * m, 4 * m + 2, "early"
        elif kind == "m1_transition":
            l, s, L, tail = 4 * m - 2, 4 * m, 2 * a + 1, "early"
        else:
            l = 2 * a + 4 * (m - t) - 3
            s, L, tail = 2 * a + 4 * (m - t) - 1, 2 * a + 4 * (m - t) + 1, "late1"
    else:
        a = 4 * t + 3
        if kind == "m3_early":
            l, s, L, tail = 4 * m - 2, 4 * m, 4 * m + 2, "early"
        else:
            l = z3.If(m == t + 1, 4 * m - 2, 2 * a + 4 * (m - t) - 5)
            s, L, tail = 2 * a + 4 * (m - t) - 3, 2 * a + 4 * (m - t) - 1, "late3"
    sigma = s if tail == "early" else s - 2 * a
    return a, l, s, L, tail, sigma


def phase_constraints(kind, t, m):
    if kind == "m1_early":
        return z3.And(t >= 2, m >= 1, m <= t - 1)
    if kind == "m1_transition":
        return z3.And(t >= 1, m == t)
    if kind == "m1_late":
        return z3.And(t >= 1, m >= t + 1, m <= 2 * t)
    if kind == "m3_early":
        return z3.And(t >= 1, m >= 1, m <= t)
    return z3.And(t >= 1, m >= t + 1, m <= 2 * t + 1)


def tail_at_offset(offset, a, sigma, kind):
    return U_member(wrap2a(sigma + offset, a), a, kind)


def even_initial_bad(kind):
    t, m, x = z3.Ints("t m x")
    a, l, s, _L, _tail, _sigma = phase_data(kind, t, m)
    C = lambda y: zC(y, a, l)
    good = C(x) == z3.And(
        z3.Not(C(x - 2)), z3.Not(C(x - a - 2)),
        z3.Or(x < a, z3.Not(C(x - a))),
    )
    return z3.And(phase_constraints(kind, t, m), x >= 0, x < s, z3.Not(good))


def even_boundary_bad(kind):
    t, m, r = z3.Ints("t m r")
    a, l, s, _L, tail, sigma = phase_data(kind, t, m)
    x = s + r
    C = lambda y: zC(y, a, l)
    current = tail_at_offset(r, a, sigma, tail)
    previous = z3.If(
        x < a, z3.BoolVal(False),
        z3.If(r >= a, tail_at_offset(r - a, a, sigma, tail), C(x - a)),
    )
    good = current == z3.And(z3.Not(C(x - 2)), z3.Not(C(x - a - 2)), z3.Not(previous))
    return z3.And(phase_constraints(kind, t, m), r >= 0, r < 2 * a, z3.Not(good))


def previous_s(y, s, a, l, sigma, tail):
    offset = y - s
    return z3.If(
        y < 0, z3.BoolVal(False),
        z3.If(y >= s, tail_at_offset(offset, a, sigma, tail), zC(y, a, l)),
    )


def odd_initial_bad(kind):
    t, m, x = z3.Ints("t m x")
    a, l, s, L, _tail, _sigma = phase_data(kind, t, m)
    C = lambda y: zC(y, a, l)
    Cplus = lambda y: zC(y, a, L)
    good = Cplus(x) == z3.And(
        z3.Not(C(x - 2)), z3.Not(C(x - a - 2)),
        z3.Or(x < a, z3.Not(Cplus(x - a))),
    )
    return z3.And(phase_constraints(kind, t, m), x >= 0, x < s, z3.Not(good))


def odd_boundary_bad(kind):
    t, m, r = z3.Ints("t m r")
    a, l, s, L, tail, sigma = phase_data(kind, t, m)
    x = s + r
    Cplus = lambda y: zC(y, a, L)
    good = Cplus(x) == z3.And(
        z3.Not(previous_s(x - 2, s, a, l, sigma, tail)),
        z3.Not(previous_s(x - a - 2, s, a, l, sigma, tail)),
        z3.Or(x < a, z3.Not(Cplus(x - a))),
    )
    return z3.And(phase_constraints(kind, t, m), r >= 0, r < 2 * a, z3.Not(good))


def verify_symbolic(name, group, query, variables, scope):
    record = r5.solve_query(query, variables)
    if record["status"] != "unsat":
        raise AssertionError({"symbolic_proof_obligation_failed": name, "result": record})
    return {"name": name, "group": group, "scope": scope, "result": record}


def symbolic_proof_records():
    records = []
    a, r = z3.Ints("a r")
    R = 4 * a + 2
    domain = z3.And(a >= 5, a % 2 == 1, r >= 0, r < R)
    static_queries = {
        "A_all_periods": z3.And(
            domain, zF(r, a),
            z3.Or(*[zF(wrap_signed(r - move, R), a) for move in (2, a, a + 2)]),
        ),
        "B_first_period": z3.And(
            domain, z3.Not(zF(r, a)),
            z3.Not(z3.Or(*[
                z3.And(r >= move, zF(r - move, a)) for move in (2, a, a + 2)
            ])),
        ),
        "B_later_periods": z3.And(
            domain, z3.Not(zF(r, a)),
            z3.Not(z3.Or(*[
                zF(wrap_signed(r - move, R), a) for move in (2, a, a + 2)
            ])),
        ),
    }
    for name, query in static_queries.items():
        records.append(verify_symbolic(
            name, "R7_STATIC_C2", query, [a, r],
            "ALL_ODD_A_GE5_AND_ALL_PERIOD_RESIDUES",
        ))

    for kind in ("early", "late1", "late3"):
        if kind == "early":
            av, u = z3.Ints("a u")
            a_expr = av
            domain_u = z3.And(av >= 5, av % 2 == 1, u >= 0, u < 2 * av)
            variables = [av, u]
        else:
            tv, u = z3.Ints("t u")
            a_expr = 4 * tv + (1 if kind == "late1" else 3)
            domain_u = z3.And(tv >= 1, u >= 0, u < 2 * a_expr)
            variables = [tv, u]
        member = lambda value: U_member(value, a_expr, kind)
        shift = lambda value: wrap2a(value, a_expr)
        alt_bad = z3.And(domain_u, z3.Not(member(shift(u + a_expr)) == z3.Not(member(u))))
        coverage_bad = z3.And(
            domain_u, z3.Not(member(shift(u + 2))),
            z3.Not(member(shift(u + a_expr + 2))),
        )
        for suffix, query in (("alternation", alt_bad), ("coverage", coverage_bad)):
            records.append(verify_symbolic(
                f"{kind}_{suffix}", "R7_TAIL_PROPERTIES", query, variables,
                "ALL_PARAMETERS_IN_THE_CORRESPONDING_ODD_RESIDUE_CLASS",
            ))

    kinds = ("m1_early", "m1_transition", "m1_late", "m3_early", "m3_late")
    functions = (even_initial_bad, even_boundary_bad, odd_initial_bad, odd_boundary_bad)
    for kind in kinds:
        for function in functions:
            t, m = z3.Ints("t m")
            records.append(verify_symbolic(
                f"{kind}_{function.__name__}", "R7_BASE_WINDOW", function(kind), [t, m],
                "ALL_T_AND_ALL_M_IN_THE_STATED_PHASE_WITH_ALL_X_OR_R",
            ))

    z, move = z3.Ints("z move")
    offset = R + z - move
    w3_bad = z3.And(
        a >= 5, a % 2 == 1, z >= 0,
        z3.Or(move == 2, move == a, move == a + 2),
        z < move, zF(offset, a),
    )
    records.append(verify_symbolic(
        "W3_cross_boundary_offset_not_in_F", "R7_W3", w3_bad, [a, z, move],
        "ALL_ODD_A_GE5_ALL_Z_AND_ALL_THREE_CROSSING_MOVES",
    ))
    assert len(records) == 30
    return records


# ---- Concrete certificates, adversarial tests and finite implementation grid ----

def true_instances():
    values = [
        (5, 1), (5, 2), (7, 1), (9, 2), (11, 1),
        (13, 2), (17, 1), (21, 1), (25, 1), (29, 1),
    ]
    for a, d in values:
        yield (
            "odd_c2", a, d, rule_c2(a, d), certificate_odd_c2(a, d), make_box(a, d)
        )
    for a, d in [(5, 2), (9, 1), (13, 1), (21, 1)]:
        box = make_box(a, d)
        yield (
            "odd_c2_transpose", a, d, r6.transpose_rule(rule_c2(a, d)),
            r6.transpose_certificate(certificate_odd_c2(a, d)), (box[1], box[0]),
        )


def mutants():
    a, d = 9, 1
    R = parameters(a)["R"]
    rule = rule_c2(a, d)
    yield (
        "wrong_window_slope", rule, certificate_odd_c2(a, d, r_override=R + 1),
        make_box(a, d),
        lambda x, y: direct_z3_c2(a, d, x, y, r_override=R + 1),
    )

    a, d = 7, 1
    rule = rule_c2(a, d)
    certificate = [
        item for item in certificate_odd_c2(a, d)
        if not item["label"].startswith("permanent_r0_")
    ]
    yield (
        "missing_permanent_blocks_in_phase_zero", rule, certificate, make_box(a, d),
        lambda x, y: direct_z3_c2(a, d, x, y, disabled_permanent_phase=0),
    )

    a, d = 5, 1
    rule = rule_c2(a, d)
    certificate = [
        item for item in certificate_odd_c2(a, d)
        if item["label"] != "tail_r0_b0_rho0"
    ]
    yield (
        "missing_row_zero_tail_residue", rule, certificate, make_box(a, d),
        lambda x, y: direct_z3_c2(a, d, x, y, disabled_tail_residue=(0, 0)),
    )

    a, d = 5, 1
    rule = rule_c2(a, d)
    certificate = certificate_odd_c2(a, d) + [
        ls((a, 0), (), "deliberate_extra_P_point")
    ]
    yield (
        "extra_P_point_with_P_successor", rule, certificate, make_box(a, d),
        lambda x, y: z3.Or(direct_z3_c2(a, d, x, y), z3.And(x == a, y == 0)),
    )


def parameter_grid_sweep():
    comparisons = 0
    values = 0
    for a in range(5, 62, 2):
        values += 1
        data = parameters(a)
        R, H = data["R"], data["H"]
        width, height = 5 * R + 4 * a + 10, 3 * H + 5
        actual = r5.exact_p_positions(rule_c2(a, 1), width, height)
        direct = {
            (x, y) for x in range(width) for y in range(height)
            if direct_candidate_c2(a, 1, x, y)
        }
        if actual != direct:
            raise AssertionError({
                "grid_mismatch": a,
                "actual_minus_direct": sorted(actual - direct)[:20],
                "direct_minus_actual": sorted(direct - actual)[:20],
            })
        comparisons += width * height
    return {
        "odd_a_range": [5, 61], "normalized_d": 1,
        "parameter_values": values, "position_comparisons": comparisons,
        "mismatch_count": 0,
        "scope": "Finite implementation sweep only; all-parameter coverage comes from R7 symbolic proofs and induction.",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    parser.add_argument("--skip-grid", action="store_true")
    args = parser.parse_args()

    symbolic_records = symbolic_proof_records()
    true_records = [verify_true_instance(*item) for item in true_instances()]
    static_records = [verify_static_instance(a) for a in range(5, 20, 2)]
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
            "R7 proves every odd a>=5 for c=2. With R4 and R6, H_a(2,d) is solved "
            "for every a,d>=1. General c and the full three-move class remain open."
        ),
        "symbolic_proof_scope": (
            "Thirty all-parameter counterexample queries: no upper bound on a,t,m; "
            "the infinite tails are closed by general alternation/coverage induction."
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
            for family in ["odd_c2", "odd_c2_transpose"]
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
        "odd_c2_all_parameters_proved": True,
        "c2_all_a_d_proved_with_R4_R6": True,
        "general_H_a_c_d_parameters_proved": False,
        "general_semilinearity_proved": False,
        "full_class_local_L3_awarded": False,
        "completed_local_L3_count": 8,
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
