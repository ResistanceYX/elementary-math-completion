#!/usr/bin/env python3
"""Round 13 reversed even-quotient two-dimensional window certificates.

General coverage comes from the manual R13 first-row, selector, component-row
induction and R6 window closure. Fixed-instance SMT queries and finite grids
check the compiler only; they do not prove arbitrary three-vector semilinearity.
"""

import argparse
import hashlib
import importlib.util
import json
from functools import lru_cache
from pathlib import Path

R12_PATH = Path(__file__).with_name(
    "第十二轮商偶数窗口证书生成与一般证明验证器·Round 12 Even-Quotient Window Certificate Generator and General-Proof Verifier.py"
)
SPEC = importlib.util.spec_from_file_location("round12_verifier", R12_PATH)
r12 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(r12)
r11 = r12.r11
r6 = r11.r6
r5 = r11.r5
z3 = r6.z3

FORMAT = "L3-A-2D3V-R13-REVERSED-EVEN-QUOTIENT-WINDOW-V1"
SOLVER_TIMEOUT_MS = 120000
r5.SOLVER_TIMEOUT_MS = SOLVER_TIMEOUT_MS

ls = r12.ls
contains = r12.contains
next_row = r12.next_row


@lru_cache(None)
def parameters(a, c):
    """R11 static parameters with small subtraction a and large subtraction c."""
    return r11.parameters(a, c)


@lru_cache(None)
def component_data(a, c):
    return r11.component_data(a, c)


@lru_cache(None)
def components(a, c):
    return r11.components(a, c)


@lru_cache(None)
def f_set(a, c):
    return r11.f_set(a, c)


@lru_cache(None)
def c_set(a, c, m):
    """C_m: the union of the first m complete Euclidean components."""
    data = parameters(a, c)
    assert 0 <= m <= data["lambda"]
    M = data["K"]
    result = f_set(a, c)[:m * M]
    assert len(result) == m * M
    expected = tuple(sorted(point for comp in components(a, c)[:m] for point in comp))
    assert result == expected
    if m == data["lambda"]:
        assert result == f_set(a, c)
    return result


@lru_cache(None)
def c_frozenset(a, c, m):
    return frozenset(c_set(a, c, m))


@lru_cache(None)
def packet_data(a, c, m):
    """One whole component D_m and its R13 comparison band."""
    data = parameters(a, c)
    geo = component_data(a, c)
    assert 1 <= m < data["lambda"]
    C = c_set(a, c, m)
    D = components(a, c)[m]
    assert c_set(a, c, m + 1) == tuple(sorted(C + D))
    s = geo["b"][m]
    ell = geo["ell"][m]
    L = s + ell - 1
    B = s + a + c
    assert D[0] == s and D[-1] == L
    assert ell <= c + a and ell < 2 * c
    assert L >= s + c - 1
    P = frozenset(f_set(a, c))
    assert all(x not in P for x in range(s - c, s))
    assert all(x not in P for x in range(L + 1, B))
    if m < data["lambda"] - 1:
        assert geo["b"][m + 1] == s + ell + c
        assert geo["b"][m + 1] > B
    return {
        "C": C, "D": D, "s": s, "ell": ell, "L": L, "band_end": B,
        "component_index": m,
    }


def tail_epsilon(a, c, m, u):
    """Selector computed only from C_m and the next component base s_m."""
    data = parameters(a, c)
    assert 1 <= m < data["lambda"] and 0 <= u < a
    C = c_frozenset(a, c, m)
    s = packet_data(a, c, m)["s"]
    z = s + u
    return (not contains(C, z - a - c)) and (z < a or not contains(C, z - a))


@lru_cache(None)
def tail_residues(a, c, m):
    assert 1 <= m < parameters(a, c)["lambda"]
    first = [u for u in range(a) if tail_epsilon(a, c, m, u)]
    second = [u + a for u in range(a) if not tail_epsilon(a, c, m, u)]
    result = tuple(sorted(first + second))
    assert len(result) == a
    return result


def tail_member(a, c, m, x):
    s = packet_data(a, c, m)["s"]
    return x >= s and (x - s) % (2 * a) in tail_residues(a, c, m)


def base_contains(a, c, row, x):
    lam = parameters(a, c)["lambda"]
    assert 0 <= row < 2 * lam
    if x < 0:
        return False
    if row == 0:
        return (x // a) % 2 == 0
    if row % 2 == 1:
        return x in c_frozenset(a, c, (row + 1) // 2)
    m = row // 2
    return x in c_frozenset(a, c, m) or tail_member(a, c, m, x)


def certificate_reversed(a, c, d, r_override=None):
    data = parameters(a, c)
    lam, H = data["lambda"], 2 * data["lambda"]
    R = data["R"] if r_override is None else r_override
    result = []
    for rho in range(d):
        for row in range(H):
            for b in f_set(a, c):
                result.append(ls(
                    (b, d * (H + row) + rho), ((R, d * H), (0, d * H)),
                    f"permanent_r{row}_b{b}_rho{rho}",
                ))
            if row == 0:
                finite = ()
            elif row % 2 == 1:
                finite = c_set(a, c, (row + 1) // 2)
            else:
                finite = c_set(a, c, row // 2)
            for b in finite:
                result.append(ls(
                    (b, d * row + rho), ((R, d * H),),
                    f"current_r{row}_b{b}_rho{rho}",
                ))
            if row == 0:
                bases = tuple(range(a))
            elif row % 2 == 0:
                m = row // 2
                s = packet_data(a, c, m)["s"]
                bases = tuple(s + u for u in tail_residues(a, c, m))
            else:
                bases = ()
            for b in bases:
                result.append(ls(
                    (b, d * row + rho), ((R, d * H), (2 * a, 0)),
                    f"tail_r{row}_b{b}_rho{rho}",
                ))
    expected = d * lam * (2 * a * data["N"] + data["K"] * lam + a)
    assert len(result) == expected, (a, c, d, len(result), expected)
    return result


def direct_candidate_reversed(a, c, d, x, y, r_override=None):
    data = parameters(a, c)
    H = 2 * data["lambda"]
    R = data["R"] if r_override is None else r_override
    n, _rho = divmod(y, d)
    q, row = divmod(n, H)
    j, offset = divmod(x, R)
    if j < q and offset in f_set(a, c):
        return True
    return base_contains(a, c, row, x - q * R)


def z3_c_prefix(a, c, m, x):
    return z3.Or(*[x == b for b in c_set(a, c, m)])


def z3_base_contains(a, c, row, z, disabled_tail_residue=None):
    if row == 0:
        tail = z3.And(z >= 0, (z / a) % 2 == 0)
        if disabled_tail_residue is not None:
            dr, du = disabled_tail_residue
            if dr == 0:
                tail = z3.And(tail, z % (2 * a) != du)
        return tail
    if row % 2 == 1:
        return z3_c_prefix(a, c, (row + 1) // 2, z)
    m = row // 2
    s = packet_data(a, c, m)["s"]
    residues = tail_residues(a, c, m)
    tail = z3.And(z >= s, z3.Or(*[(z - s) % (2 * a) == u for u in residues]))
    if disabled_tail_residue is not None:
        dr, du = disabled_tail_residue
        if dr == row:
            tail = z3.And(tail, (z - s) % (2 * a) != du)
    return z3.Or(z3_c_prefix(a, c, m, z), tail)


def direct_z3_reversed(a, c, d, x, y, r_override=None,
                       disabled_permanent_phase=None, disabled_tail_residue=None):
    """Quantifier-free candidate, safe below negation in global query B."""
    data = parameters(a, c)
    H = 2 * data["lambda"]
    R = data["R"] if r_override is None else r_override
    W = d * H
    q = y / W
    phase = y % W
    j = x / R
    offset = x % R
    permanent = z3.And(j < q, z3.Or(*[offset == b for b in f_set(a, c)]))
    alternatives = []
    z = x - q * R
    for rho in range(d):
        for row in range(H):
            allowed = permanent if disabled_permanent_phase != row else z3.BoolVal(False)
            current = z3_base_contains(a, c, row, z, disabled_tail_residue)
            alternatives.append(z3.And(
                phase == d * row + rho,
                z3.Or(allowed, current),
            ))
    return z3.And(x >= 0, y >= 0, z3.Or(*alternatives))


def positive_z3_reversed(a, c, d, x, y):
    """Positive-occurrence linear-set encoding; never place below negation."""
    data = parameters(a, c)
    H, R = 2 * data["lambda"], data["R"]
    q = z3.FreshInt("r13_positive_window_q")
    j = z3.FreshInt("r13_positive_permanent_j")
    t = z3.FreshInt("r13_positive_tail_t")
    alternatives = []
    for rho in range(d):
        for row in range(H):
            permanent = z3.And(j < q, z3.Or(*[x == j * R + b for b in f_set(a, c)]))
            terms = []
            residues = ()
            start = 0
            if row == 0:
                residues = tuple(range(a))
            elif row % 2 == 1:
                terms.extend(x == q * R + b for b in c_set(a, c, (row + 1) // 2))
            else:
                m = row // 2
                terms.extend(x == q * R + b for b in c_set(a, c, m))
                start = packet_data(a, c, m)["s"]
                residues = tail_residues(a, c, m)
            if row == 0 or row % 2 == 0:
                terms.append(z3.Or(*[
                    x == q * R + start + 2 * a * t + u for u in residues
                ]))
            alternatives.append(z3.And(
                y == d * (H * q + row) + rho,
                z3.Or(permanent, z3.Or(*terms)),
            ))
    return z3.And(x >= 0, y >= 0, q >= 0, j >= 0, t >= 0, z3.Or(*alternatives))


def family_positive_z3(family, a, c, d, x, y):
    if family == "reversed_transpose":
        return positive_z3_reversed(a, c, d, y, x)
    return positive_z3_reversed(a, c, d, x, y)


def phase_z3_reversed(a, c, d, x, y, phase):
    """Candidate restricted to one exact vertical phase modulo d*H."""
    data = parameters(a, c)
    H, R = 2 * data["lambda"], data["R"]
    W = d * H
    row, rho = divmod(phase, d)
    assert 0 <= row < H and phase == d * row + rho
    q = y / W
    j = x / R
    offset = x % R
    z = x - q * R
    permanent = z3.And(j < q, z3.Or(*[offset == b for b in f_set(a, c)]))
    current = z3_base_contains(a, c, row, z)
    return z3.And(x >= 0, y >= 0, y % W == phase, z3.Or(permanent, current))


def family_phase_z3(family, a, c, d, x, y, phase):
    if family == "reversed_transpose":
        return phase_z3_reversed(a, c, d, y, x, phase)
    return phase_z3_reversed(a, c, d, x, y, phase)


def global_ab_reversed(family, a, c, d, rule):
    """Global A/B with polarity-correct encodings and exact B phase splitting."""
    x, y, u, v = z3.Ints("x y u v")
    legal_uv = [z3.And(x >= dx, y >= dy, u == x - dx, v == y - dy) for dx, dy in rule]
    query_a = z3.And(
        x >= 0, y >= 0, u >= 0, v >= 0,
        family_positive_z3(family, a, c, d, x, y),
        z3.Or(*legal_uv),
        family_positive_z3(family, a, c, d, u, v),
    )
    query_a_record = r5.solve_query(query_a, [x, y, u, v])

    W = d * (2 * parameters(a, c)["lambda"])
    phase_records = []
    for phase in range(W):
        vertical = x if family == "reversed_transpose" else y
        to_candidate = []
        for dx, dy in rule:
            vertical_step = dx if family == "reversed_transpose" else dy
            successor_phase = (phase - vertical_step) % W
            to_candidate.append(z3.And(
                x >= dx, y >= dy,
                family_phase_z3(family, a, c, d, x - dx, y - dy, successor_phase),
            ))
        query_b_phase = z3.And(
            x >= 0, y >= 0, vertical % W == phase,
            z3.Not(family_phase_z3(family, a, c, d, x, y, phase)),
            z3.Not(z3.Or(*to_candidate)),
        )
        record = r5.solve_query(query_b_phase, [x, y])
        record["phase"] = phase
        phase_records.append(record)
        if record["status"] != "unsat":
            break
    statuses = [record["status"] for record in phase_records]
    if "unknown" in statuses:
        failed = next(record for record in phase_records if record["status"] == "unknown")
        query_b_record = {
            "status": "unknown", "reason": failed.get("reason", "unknown"),
            "phase": failed["phase"], "phase_query_count": len(phase_records),
        }
    elif "sat" in statuses:
        failed = next(record for record in phase_records if record["status"] == "sat")
        query_b_record = {
            "status": "sat", "model": failed["model"], "phase": failed["phase"],
            "phase_query_count": len(phase_records),
        }
    else:
        query_b_record = {
            "status": "unsat", "phase_query_count": W, "phase_unsat_count": W,
        }
    return {
        "A_P_TO_P_COUNTEREXAMPLE": query_a_record,
        "B_N_WITHOUT_P_COUNTEREXAMPLE": query_b_record,
    }


def rule_reversed(a, c, d):
    return ((a, 0), (c, d), (a + c, d))


def make_box(a, c, d):
    data = parameters(a, c)
    return 4 * data["R"] + 3 * a + 2 * c + 10, d * (3 * (2 * data["lambda"]) + 4)


def family_candidate(family, a, c, d, x, y, **kwargs):
    if family == "reversed_transpose":
        return direct_candidate_reversed(a, c, d, y, x, **kwargs)
    return direct_candidate_reversed(a, c, d, x, y, **kwargs)


def verify_true_instance(family, a, c, d, rule, certificate, box):
    certified = r5.enumerate_linear_sets(certificate, *box)
    actual = r5.exact_p_positions(rule, *box)
    direct = {
        (x, y) for x in range(box[0]) for y in range(box[1])
        if family_candidate(family, a, c, d, x, y)
    }
    if certified != actual or direct != actual:
        raise AssertionError({
            "representation_mismatch": (family, a, c, d),
            "certificate_minus_actual": sorted(certified - actual)[:20],
            "actual_minus_certificate": sorted(actual - certified)[:20],
            "direct_minus_actual": sorted(direct - actual)[:20],
            "actual_minus_direct": sorted(actual - direct)[:20],
        })
    queries = global_ab_reversed(family, a, c, d, rule)
    if [q["status"] for q in queries.values()] != ["unsat", "unsat"]:
        raise AssertionError({"global_failure": (family, a, c, d), "queries": queries})
    data = parameters(a, c)
    return {
        "family": family, "a": a, "c": c, "d": d,
        "K": data["k"], "r": data["r"], "g": data["g"],
        "lambda": data["lambda"], "r_prime": data["r_prime"], "N": data["N"],
        "M": data["K"], "H": 2 * data["lambda"], "R": data["R"],
        "component_count": data["lambda"],
        "component_sizes": [len(comp) for comp in components(a, c)],
        "component_lengths": list(component_data(a, c)["ell"]),
        "rule": [list(move) for move in rule], "box": list(box),
        "position_comparisons_per_representation": box[0] * box[1],
        "linear_set_count": len(certificate),
        "expected_linear_set_count": d * data["lambda"] * (
            2 * a * data["N"] + data["K"] * data["lambda"] + a
        ),
        "certificate_sha256": r5.certificate_sha256(certificate),
        "queries": queries,
        "finite_certificate_equals_exact_dp": True,
        "finite_direct_formula_equals_exact_dp": True,
    }


def true_instances():
    values = [
        (2, 5, 1), (2, 9, 2), (2, 13, 1),
        (3, 7, 1), (3, 8, 2), (3, 13, 1),
        (4, 9, 1), (4, 10, 2), (4, 11, 1), (4, 19, 1),
        (5, 11, 1), (5, 12, 2), (5, 14, 1), (5, 22, 1),
        (6, 14, 1), (6, 15, 2), (6, 25, 1),
        (7, 15, 1), (7, 20, 2), (7, 31, 1),
        (8, 18, 1), (8, 20, 2), (9, 21, 1), (10, 22, 1),
    ]
    for a, c, d in values:
        yield (
            "reversed", a, c, d, rule_reversed(a, c, d),
            certificate_reversed(a, c, d), make_box(a, c, d),
        )
    for a, c, d in [(2, 9, 1), (3, 8, 1), (5, 12, 1), (6, 15, 1)]:
        box = make_box(a, c, d)
        yield (
            "reversed_transpose", a, c, d, r6.transpose_rule(rule_reversed(a, c, d)),
            r6.transpose_certificate(certificate_reversed(a, c, d)), (box[1], box[0]),
        )


def static_instances():
    return [
        (2, 5), (2, 9), (3, 7), (3, 8), (4, 10), (4, 19),
        (5, 12), (5, 22), (6, 15), (7, 20), (8, 20), (10, 22),
    ]


def mutants():
    a, c, d = 5, 12, 1
    R = parameters(a, c)["R"]
    rule = rule_reversed(a, c, d)
    yield (
        "wrong_window_slope", rule, certificate_reversed(a, c, d, r_override=R + 1),
        make_box(a, c, d),
        lambda x, y: direct_z3_reversed(a, c, d, x, y, r_override=R + 1),
    )

    a, c, d = 3, 8, 1
    rule = rule_reversed(a, c, d)
    certificate = [
        item for item in certificate_reversed(a, c, d)
        if not item["label"].startswith("permanent_r0_")
    ]
    yield (
        "missing_permanent_blocks_in_phase_zero", rule, certificate, make_box(a, c, d),
        lambda x, y: direct_z3_reversed(a, c, d, x, y, disabled_permanent_phase=0),
    )

    a, c, d = 2, 5, 1
    row, residue = 2, tail_residues(a, c, 1)[0]
    s = packet_data(a, c, 1)["s"]
    label = f"tail_r{row}_b{s + residue}_rho0"
    rule = rule_reversed(a, c, d)
    certificate = [item for item in certificate_reversed(a, c, d) if item["label"] != label]
    yield (
        "missing_reversed_selector_residue", rule, certificate, make_box(a, c, d),
        lambda x, y: direct_z3_reversed(a, c, d, x, y, disabled_tail_residue=(row, residue)),
    )

    a, c, d = 5, 12, 1
    rule = rule_reversed(a, c, d)
    certificate = certificate_reversed(a, c, d) + [ls((a, 0), (), "deliberate_extra_P_point")]
    yield (
        "extra_P_point_with_P_successor", rule, certificate, make_box(a, c, d),
        lambda x, y: z3.Or(direct_z3_reversed(a, c, d, x, y), z3.And(x == a, y == 0)),
    )


def base_component_grid_sweep():
    values = 0
    even_rows = 0
    first_rows = 0
    row_comparisons = 0
    selector_assertions = 0
    component_packets = 0
    gcd_reduced_values = 0
    a_counts = {}
    k_counts = {2: 0, 4: 0, 6: 0}
    for a in range(2, 13):
        a_counts[a] = 0
        for K in (2, 4, 6):
            for r in range(1, a):
                c = K * a + r
                values += 1
                a_counts[a] += 1
                k_counts[K] += 1
                data = parameters(a, c)
                if data["lambda"] < a:
                    gcd_reduced_values += 1

                first_width = 3 * c + 4 * a + 10
                zeroth = [(x // a) % 2 == 0 for x in range(first_width)]
                exact_first = next_row(zeroth, a, c)
                first_points = tuple(x for x, value in enumerate(exact_first) if value)
                if first_points != c_set(a, c, 1):
                    raise AssertionError({
                        "first_odd_row_mismatch": (a, c),
                        "actual": first_points[:20], "expected": c_set(a, c, 1)[:20],
                    })
                first_rows += 1
                row_comparisons += first_width

                for m in range(1, data["lambda"]):
                    packet = packet_data(a, c, m)
                    component_packets += 1
                    assert len(tail_residues(a, c, m)) == a
                    selector_assertions += 1
                    width = packet["band_end"] + 4 * a + 10
                    previous = [x in c_frozenset(a, c, m) for x in range(width)]
                    exact_even = next_row(previous, a, c)
                    exact_odd = next_row(exact_even, a, c)
                    direct_even = [base_contains(a, c, 2 * m, x) for x in range(width)]
                    if exact_even != direct_even:
                        diff = next(x for x in range(width) if exact_even[x] != direct_even[x])
                        raise AssertionError({"even_row_formula_mismatch": (a, c, m, diff)})
                    odd_points = tuple(x for x, value in enumerate(exact_odd) if value)
                    if odd_points != c_set(a, c, m + 1):
                        raise AssertionError({
                            "odd_row_component_mismatch": (a, c, m),
                            "actual": odd_points[:20], "expected": c_set(a, c, m + 1)[:20],
                        })
                    even_rows += 1
                    row_comparisons += 2 * width
    return {
        "a_range": [2, 12], "quotient_values": [2, 4, 6],
        "all_r_from_1_to_a_minus_1": True,
        "parameter_values": values, "a_counts": a_counts, "K_counts": k_counts,
        "gcd_reduced_parameter_values": gcd_reduced_values,
        "first_odd_rows_checked": first_rows,
        "positive_even_rows_checked": even_rows,
        "whole_component_packets_checked": component_packets,
        "row_position_comparisons": row_comparisons,
        "selector_size_assertions": selector_assertions,
        "mismatch_count": 0,
        "scope": "Finite formula and component-geometry sweep; all-parameter W1 comes from the manual R13 induction.",
    }


def two_dimensional_grid_sweep():
    values = 0
    comparisons = 0
    linear_sets = 0
    a_counts = {}
    k_counts = {2: 0, 4: 0}
    for a in range(2, 8):
        a_counts[a] = 0
        for K in (2, 4):
            for r in range(1, a):
                c = K * a + r
                values += 1
                a_counts[a] += 1
                k_counts[K] += 1
                data = parameters(a, c)
                R, H = data["R"], 2 * data["lambda"]
                width, height = 3 * R + 2 * a + 10, 2 * H + 4
                actual = r5.exact_p_positions(rule_reversed(a, c, 1), width, height)
                direct = {
                    (x, y) for x in range(width) for y in range(height)
                    if direct_candidate_reversed(a, c, 1, x, y)
                }
                if actual != direct:
                    raise AssertionError({
                        "two_dimensional_grid_mismatch": (a, c),
                        "actual_minus_direct": sorted(actual - direct)[:20],
                        "direct_minus_actual": sorted(actual - direct)[:20],
                    })
                comparisons += width * height
                linear_sets += len(certificate_reversed(a, c, 1))
    return {
        "a_range": [2, 7], "quotient_values": [2, 4],
        "all_r_from_1_to_a_minus_1": True, "normalized_d": 1,
        "parameter_values": values, "a_counts": a_counts, "K_counts": k_counts,
        "position_comparisons": comparisons, "linear_set_count": linear_sets,
        "mismatch_count": 0,
        "scope": "Finite two-dimensional implementation sweep only.",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    parser.add_argument("--skip-grid", action="store_true")
    args = parser.parse_args()

    true_records = [verify_true_instance(*item) for item in true_instances()]
    static_records = [r11.verify_static_instance(a, c) for a, c in static_instances()]
    mutant_records = [r6.verify_mutant(*item) for item in mutants()]
    base_grid = None if args.skip_grid else base_component_grid_sweep()
    two_d_grid = None if args.skip_grid else two_dimensional_grid_sweep()

    true_queries = [q for record in true_records for q in record["queries"].values()]
    static_queries = [q for record in static_records for q in record["queries"].values()]
    mutant_queries = [q for record in mutant_records for q in record["queries"].values()]
    all_queries = true_queries + static_queries + mutant_queries
    true_b_phase_query_count = sum(
        record["queries"]["B_N_WITHOUT_P_COUNTEREXAMPLE"].get("phase_query_count", 1)
        for record in true_records
    )
    true_b_phase_unsat_count = sum(
        record["queries"]["B_N_WITHOUT_P_COUNTEREXAMPLE"].get("phase_unsat_count", 0)
        for record in true_records
    )
    unknown_count = sum(q["status"] == "unknown" for q in all_queries)
    if unknown_count:
        raise AssertionError("unknown SMT state encountered")

    log = {
        "format": FORMAT,
        "mathematical_scope": (
            "R13 proves W1 and the complete two-dimensional window for every a>=2 and "
            "c=K*a+r with even K>=2 and 0<r<a, for every d>=1 and coordinate transposes. "
            "Together with R12 for c<=a and R4 for reversed odd quotients and dividing "
            "cases, this proves the full H_a(c,d) family. Arbitrary three-vector T1 remains open."
        ),
        "general_proof_basis": (
            "Manual first-odd-row proof, whole-component band geometry, finite selector "
            "with complementary second half, component-row induction, R6 window closure, "
            "and the exhaustive R4/R12/R13 parameter splice."
        ),
        "general_proof_lemmas": [
            "R13_COMPONENT_BAND_GEOMETRY", "R13_FIRST_ODD_ROW",
            "R13_REVERSED_SELECTOR", "R13_COMPONENT_ROW_INDUCTION",
            "R13_BASE_WINDOW", "R13_REVERSED_WINDOW_PROOF",
            "R13_H_FAMILY_ALL_PARAMETERS",
        ],
        "solver_timeout_ms_per_query": SOLVER_TIMEOUT_MS,
        "true_2d_instance_count": len(true_records),
        "true_2d_global_query_count": len(true_queries),
        "true_2d_global_unsat_count": sum(q["status"] == "unsat" for q in true_queries),
        "true_2d_B_phase_subquery_count": true_b_phase_query_count,
        "true_2d_B_phase_unsat_count": true_b_phase_unsat_count,
        "static_fixed_instance_count": len(static_records),
        "static_fixed_global_unsat_count": sum(q["status"] == "unsat" for q in static_queries),
        "mutant_count": len(mutant_records),
        "mutants_rejected": sum(
            record["rejected_by_at_least_one_global_counterexample"] for record in mutant_records
        ),
        "unknown_count": unknown_count,
        "total_2d_position_comparisons_per_representation": sum(
            record["position_comparisons_per_representation"] for record in true_records
        ),
        "total_2d_linear_sets": sum(record["linear_set_count"] for record in true_records),
        "base_component_grid_sweep": base_grid,
        "two_dimensional_grid_sweep": two_d_grid,
        "true_2d_instances": true_records,
        "static_fixed_instances": static_records,
        "mutants": mutant_records,
        "reversed_W1_general_proof": True,
        "reversed_W2_general_proof": True,
        "reversed_W3_general_proof": True,
        "reversed_even_nondividing_region_proved": True,
        "general_H_a_c_d_parameters_proved": True,
        "general_semilinearity_proved": False,
        "general_T1_uniform_all_three_vector_inputs_proved": False,
        "h_family_scoped_local_L3_awarded": True,
        "h_family_scoped_L3_code": "L3-A-2D3V-H",
        "scoped_L3_award_basis": "Formal specification T3 item 3: an explicit infinite coupled family with effective semilinear certificates and an all-input general proof.",
        "full_class_local_L3_awarded": False,
        "completed_local_L3_count": 9,
        "round_14_started": False,
        "remaining_general_class": "Arbitrary legal three-element subsets of N^2 minus the zero vector; the special H-family sum structure is not general.",
        "status": "PASS",
    }
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(log, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    print(json.dumps({
        "status": "PASS", "true_2d_instances": len(true_records),
        "true_2d_global_unsat": log["true_2d_global_unsat_count"],
        "true_2d_B_phase_unsat": f"{true_b_phase_unsat_count}/{true_b_phase_query_count}",
        "static_fixed_global_unsat": log["static_fixed_global_unsat_count"],
        "mutants_rejected": log["mutants_rejected"], "unknown": unknown_count,
        "comparisons_2d_per_representation": log["total_2d_position_comparisons_per_representation"],
        "linear_sets_2d": log["total_2d_linear_sets"],
        "base_grid_parameter_values": None if base_grid is None else base_grid["parameter_values"],
        "base_grid_first_rows": None if base_grid is None else base_grid["first_odd_rows_checked"],
        "base_grid_even_rows": None if base_grid is None else base_grid["positive_even_rows_checked"],
        "base_grid_component_packets": None if base_grid is None else base_grid["whole_component_packets_checked"],
        "base_grid_row_comparisons": None if base_grid is None else base_grid["row_position_comparisons"],
        "two_d_grid_parameter_values": None if two_d_grid is None else two_d_grid["parameter_values"],
        "two_d_grid_comparisons": None if two_d_grid is None else two_d_grid["position_comparisons"],
        "log_sha256": digest,
    }, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
