#!/usr/bin/env python3
"""Round 10 odd-quotient all-span certificates and implementation checks.

For every c>=2 and a=(2t+1)c+r with 0<r<c, this module generates the
explicit Round 10 semilinear certificate. The all-c theorem is proved in the
accompanying mathematical document; finite grids and fixed-instance SMT
queries below check implementation only and are not the source of generality.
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

FORMAT = "L3-A-2D3V-R10-ODD-QUOTIENT-ALL-SPAN-V1"
SOLVER_TIMEOUT_MS = 120000
r5.SOLVER_TIMEOUT_MS = SOLVER_TIMEOUT_MS


def ls(base, periods, label):
    return {"base": tuple(base), "periods": tuple(tuple(p) for p in periods), "label": label}


@lru_cache(None)
def parameters(c, a):
    assert c >= 2 and a > c
    k, r = divmod(a, c)
    assert k >= 1 and k % 2 == 1 and 0 < r < c
    t = (k - 1) // 2
    N = t + 1
    return {
        "c": c, "a": a, "k": k, "r": r, "t": t,
        "N": N, "H": 2 * N, "R": 2 * a + c - r,
    }


@lru_cache(None)
def f_set(c, a):
    data = parameters(c, a)
    F = tuple(x for x in range(a) if (x // c) % 2 == 0)
    assert len(F) == c * data["N"]
    return F


@lru_cache(None)
def c_set(c, a, m):
    data = parameters(c, a)
    assert 0 <= m < data["N"]
    L = 2 * c * m + c
    result = tuple(x for x in range(L) if (x // c) % 2 == 0)
    assert len(result) == c * (m + 1)
    assert result == tuple(x for x in f_set(c, a) if x < L)
    if m == data["N"] - 1:
        assert result == f_set(c, a)
    return result


def tail_member(c, a, m, x):
    assert 1 <= m < parameters(c, a)["N"]
    return x >= 2 * c * m and x % (2 * a) < a


@lru_cache(None)
def tail_bases(c, a, m):
    assert 1 <= m < parameters(c, a)["N"]
    s = 2 * c * m
    result = tuple(x for x in range(s, s + 2 * a) if x % (2 * a) < a)
    assert len(result) == a
    return result


def base_contains(c, a, row, x):
    N = parameters(c, a)["N"]
    assert 0 <= row < 2 * N
    if x < 0:
        return False
    if row == 0:
        return (x // a) % 2 == 0
    if row % 2 == 1:
        return x in c_set(c, a, (row - 1) // 2)
    m = row // 2
    return x in c_set(c, a, m - 1) or tail_member(c, a, m, x)


def certificate_odd(c, a, d, r_override=None):
    data = parameters(c, a)
    N, H = data["N"], data["H"]
    R = data["R"] if r_override is None else r_override
    result = []
    for rho in range(d):
        for row in range(H):
            for b in f_set(c, a):
                result.append(ls(
                    (b, d * (H + row) + rho), ((R, d * H), (0, d * H)),
                    f"permanent_r{row}_b{b}_rho{rho}",
                ))
            if row == 0:
                finite = ()
            elif row % 2 == 1:
                finite = c_set(c, a, (row - 1) // 2)
            else:
                finite = c_set(c, a, row // 2 - 1)
            for b in finite:
                result.append(ls(
                    (b, d * row + rho), ((R, d * H),),
                    f"current_r{row}_b{b}_rho{rho}",
                ))
            if row == 0:
                bases = tuple(range(a))
            elif row % 2 == 0:
                bases = tail_bases(c, a, row // 2)
            else:
                bases = ()
            for b in bases:
                result.append(ls(
                    (b, d * row + rho), ((R, d * H), (2 * a, 0)),
                    f"tail_r{row}_b{b}_rho{rho}",
                ))
    expected = d * N * (3 * c * N + a)
    assert len(result) == expected, (c, a, d, len(result), expected)
    return result


def direct_candidate_odd(c, a, d, x, y, r_override=None):
    data = parameters(c, a)
    H = data["H"]
    R = data["R"] if r_override is None else r_override
    n, _rho = divmod(y, d)
    q, row = divmod(n, H)
    j, offset = divmod(x, R)
    if j < q and offset in f_set(c, a):
        return True
    return base_contains(c, a, row, x - q * R)


def z3_c_prefix(c, a, m, x):
    return z3.Or(*[x == b for b in c_set(c, a, m)])


def z3_base_contains(c, a, row, z, disabled_tail_residue=None):
    if row == 0:
        tail = z3.And(z >= 0, (z / a) % 2 == 0)
        if disabled_tail_residue is not None:
            dr, du = disabled_tail_residue
            if dr == 0:
                tail = z3.And(tail, z % (2 * a) != du)
        return tail
    if row % 2 == 1:
        return z3_c_prefix(c, a, (row - 1) // 2, z)
    m = row // 2
    tail = z3.And(z >= 2 * c * m, z % (2 * a) < a)
    if disabled_tail_residue is not None:
        dr, du = disabled_tail_residue
        if dr == row:
            tail = z3.And(tail, z % (2 * a) != du)
    return z3.Or(z3_c_prefix(c, a, m - 1, z), tail)


def direct_z3_odd(c, a, d, x, y, r_override=None,
                  disabled_permanent_phase=None, disabled_tail_residue=None):
    data = parameters(c, a)
    H = data["H"]
    R = data["R"] if r_override is None else r_override
    n = y / d
    q = n / H
    phase = n % H
    j = x / R
    offset = x % R
    permanent = z3.And(j < q, z3.Or(*[offset == b for b in f_set(c, a)]))
    alternatives = []
    z = x - q * R
    for row in range(H):
        allowed = permanent if disabled_permanent_phase != row else z3.BoolVal(False)
        current = z3_base_contains(c, a, row, z, disabled_tail_residue)
        alternatives.append(z3.And(phase == row, z3.Or(allowed, current)))
    return z3.Or(*alternatives)


def rule_odd(c, a, d):
    return ((a, 0), (c, d), (a + c, d))


def make_box(c, a, d):
    data = parameters(c, a)
    return 5 * data["R"] + 4 * a + 2 * c + 10, d * (3 * data["H"] + 4)


def family_candidate(family, c, a, d, x, y, **kwargs):
    if family == "odd_transpose":
        return direct_candidate_odd(c, a, d, y, x, **kwargs)
    return direct_candidate_odd(c, a, d, x, y, **kwargs)


def family_z3(family, c, a, d, x, y, **kwargs):
    if family == "odd_transpose":
        return direct_z3_odd(c, a, d, y, x, **kwargs)
    return direct_z3_odd(c, a, d, x, y, **kwargs)


def verify_true_instance(family, c, a, d, rule, certificate, box):
    certified = r5.enumerate_linear_sets(certificate, *box)
    actual = r5.exact_p_positions(rule, *box)
    direct = {
        (x, y) for x in range(box[0]) for y in range(box[1])
        if family_candidate(family, c, a, d, x, y)
    }
    if certified != actual or direct != actual:
        raise AssertionError({
            "representation_mismatch": (family, c, a, d),
            "certificate_minus_actual": sorted(certified - actual)[:20],
            "actual_minus_certificate": sorted(actual - certified)[:20],
            "direct_minus_actual": sorted(direct - actual)[:20],
            "actual_minus_direct": sorted(actual - direct)[:20],
        })
    queries = r5.global_ab(rule, lambda x, y: family_z3(family, c, a, d, x, y))
    if [q["status"] for q in queries.values()] != ["unsat", "unsat"]:
        raise AssertionError({"global_failure": (family, c, a, d), "queries": queries})
    data = parameters(c, a)
    return {
        "family": family, "c": c, "a": a, "d": d,
        "k": data["k"], "r": data["r"], "N": data["N"],
        "H": data["H"], "R": data["R"],
        "rule": [list(move) for move in rule], "box": list(box),
        "position_comparisons_per_representation": box[0] * box[1],
        "linear_set_count": len(certificate),
        "expected_linear_set_count": d * data["N"] * (3 * c * data["N"] + a),
        "certificate_sha256": r5.certificate_sha256(certificate),
        "queries": queries,
        "finite_certificate_equals_exact_dp": True,
        "finite_direct_formula_equals_exact_dp": True,
    }


def verify_static_instance(c, a):
    data = parameters(c, a)
    R, F = data["R"], f_set(c, a)
    width = 4 * R + 5
    certificate = [ls((b,), ((R,),), f"static_b{b}") for b in F]
    certified = r5.enumerate_linear_sets(certificate, width)
    actual = set(x for x, value in enumerate(r6.exact_static((c, a, a + c), width)) if value)
    direct = {x for x in range(width) if x % R in F}
    if certified != actual or direct != actual:
        raise AssertionError({"static_representation_mismatch": (c, a)})
    queries = r6.global_ab_static_moves((c, a, a + c), R, F)
    if [q["status"] for q in queries.values()] != ["unsat", "unsat"]:
        raise AssertionError({"static_global_failure": (c, a), "queries": queries})
    return {
        "c": c, "a": a, "k": data["k"], "r": data["r"],
        "R": R, "F_size": len(F), "box_width": width,
        "position_comparisons_per_representation": width,
        "linear_set_count": len(certificate), "queries": queries,
        "finite_certificate_equals_exact_dp": True,
        "finite_direct_formula_equals_exact_dp": True,
    }


def true_instances():
    values = [
        (2, 3, 1), (2, 7, 2), (2, 11, 1),
        (3, 4, 1), (3, 5, 2), (3, 10, 1), (3, 11, 2),
        (4, 5, 1), (4, 7, 2), (4, 13, 1), (4, 15, 2),
        (5, 6, 1), (5, 9, 2), (5, 16, 1), (5, 19, 2), (5, 26, 1), (5, 29, 2),
        (6, 7, 1), (6, 11, 2), (6, 19, 1),
        (7, 8, 1), (7, 13, 2), (7, 22, 1),
        (8, 9, 1), (8, 15, 2), (8, 25, 1),
        (9, 10, 1), (9, 17, 2), (9, 28, 1),
        (10, 11, 1), (10, 19, 2), (10, 31, 1),
    ]
    for c, a, d in values:
        yield "odd", c, a, d, rule_odd(c, a, d), certificate_odd(c, a, d), make_box(c, a, d)
    for c, a, d in [(2, 7, 1), (3, 11, 1), (5, 19, 1),
                    (6, 23, 1), (7, 22, 1), (9, 28, 1)]:
        box = make_box(c, a, d)
        yield (
            "odd_transpose", c, a, d, r6.transpose_rule(rule_odd(c, a, d)),
            r6.transpose_certificate(certificate_odd(c, a, d)), (box[1], box[0]),
        )


def static_instances():
    return [
        (2, 3), (2, 7), (3, 5), (3, 10), (4, 7), (4, 13),
        (5, 9), (5, 16), (5, 26), (6, 11), (6, 19),
        (7, 13), (7, 22), (8, 15), (8, 25), (9, 17), (9, 28),
        (10, 19), (10, 31),
    ]


def mutants():
    c, a, d = 5, 16, 1
    R = parameters(c, a)["R"]
    rule = rule_odd(c, a, d)
    yield (
        "wrong_window_slope", rule, certificate_odd(c, a, d, r_override=R + 1),
        make_box(c, a, d),
        lambda x, y: direct_z3_odd(c, a, d, x, y, r_override=R + 1),
    )

    c, a, d = 3, 10, 1
    rule = rule_odd(c, a, d)
    certificate = [
        item for item in certificate_odd(c, a, d)
        if not item["label"].startswith("permanent_r0_")
    ]
    yield (
        "missing_permanent_blocks_in_phase_zero", rule, certificate, make_box(c, a, d),
        lambda x, y: direct_z3_odd(c, a, d, x, y, disabled_permanent_phase=0),
    )

    c, a, d = 7, 22, 1
    rule = rule_odd(c, a, d)
    certificate = [
        item for item in certificate_odd(c, a, d)
        if item["label"] != "tail_r0_b0_rho0"
    ]
    yield (
        "missing_row_zero_tail_residue", rule, certificate, make_box(c, a, d),
        lambda x, y: direct_z3_odd(c, a, d, x, y, disabled_tail_residue=(0, 0)),
    )

    c, a, d = 5, 16, 1
    rule = rule_odd(c, a, d)
    certificate = certificate_odd(c, a, d) + [ls((a, 0), (), "deliberate_extra_P_point")]
    yield (
        "extra_P_point_with_P_successor", rule, certificate, make_box(c, a, d),
        lambda x, y: z3.Or(direct_z3_odd(c, a, d, x, y), z3.And(x == a, y == 0)),
    )


def parameter_grid_sweep():
    comparisons = 0
    values = 0
    c_counts = {}
    k_counts = {1: 0, 3: 0, 5: 0}
    for c in range(2, 12):
        c_counts[c] = 0
        for k in (1, 3, 5):
            for r in range(1, c):
                a = k * c + r
                values += 1
                c_counts[c] += 1
                k_counts[k] += 1
                data = parameters(c, a)
                R, H = data["R"], data["H"]
                width, height = 5 * R + 4 * a + 10, 3 * H + 5
                actual = r5.exact_p_positions(rule_odd(c, a, 1), width, height)
                direct = {
                    (x, y) for x in range(width) for y in range(height)
                    if direct_candidate_odd(c, a, 1, x, y)
                }
                if actual != direct:
                    raise AssertionError({
                        "grid_mismatch": (c, a),
                        "actual_minus_direct": sorted(actual - direct)[:20],
                        "direct_minus_actual": sorted(direct - actual)[:20],
                    })
                comparisons += width * height
    return {
        "c_range": [2, 11], "quotient_values": [1, 3, 5], "all_r_from_1_to_c_minus_1": True,
        "normalized_d": 1, "parameter_values": values, "c_counts": c_counts,
        "k_counts": k_counts, "position_comparisons": comparisons, "mismatch_count": 0,
        "scope": "Finite implementation sweep only; all-c coverage comes from the manual R10 induction.",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    parser.add_argument("--skip-grid", action="store_true")
    args = parser.parse_args()

    true_records = [verify_true_instance(*item) for item in true_instances()]
    static_records = [verify_static_instance(c, a) for c, a in static_instances()]
    mutant_records = [r6.verify_mutant(*item) for item in mutants()]
    grid = None if args.skip_grid else parameter_grid_sweep()

    true_queries = [q for record in true_records for q in record["queries"].values()]
    static_queries = [q for record in static_records for q in record["queries"].values()]
    mutant_queries = [q for record in mutant_records for q in record["queries"].values()]
    all_queries = true_queries + static_queries + mutant_queries
    unknown_count = sum(q["status"] == "unknown" for q in all_queries)
    if unknown_count:
        raise AssertionError("unknown SMT state encountered")

    log = {
        "format": FORMAT,
        "mathematical_scope": (
            "For every c>=2 and every a=(2t+1)c+r with t>=0 and 0<r<c, "
            "R10 proves explicit semilinear P-positions for H_a(c,d), all d>=1. "
            "Even quotients and the full three-move class remain open."
        ),
        "general_proof_basis": (
            "Manual static A/B induction plus the four-regime R10 base-window proof "
            "and R6 window closure. Finite tests below are implementation checks only."
        ),
        "general_proof_lemmas": [
            "R10_ODD_STATIC", "R10_SINGLE_TAIL", "R10_BASE_WINDOW",
            "R10_W3", "R10_ODD_QUOTIENT_ALL_C",
        ],
        "global_formula_representation": (
            "Quantifier-free Presburger formulas on unbounded nonnegative integer variables "
            "after parameters are fixed."
        ),
        "solver_timeout_ms_per_query": SOLVER_TIMEOUT_MS,
        "true_2d_instance_count": len(true_records),
        "family_counts": {
            family: sum(record["family"] == family for record in true_records)
            for family in ["odd", "odd_transpose"]
        },
        "c_counts_true_instances": {
            str(c): sum(record["c"] == c for record in true_records)
            for c in range(2, 11)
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
        "true_2d_instances": true_records,
        "static_fixed_instances": static_records,
        "mutants": mutant_records,
        "odd_quotient_all_c_proved_by_manual_induction": True,
        "even_quotient_all_c_proved": False,
        "general_H_a_c_d_parameters_proved": False,
        "general_semilinearity_proved": False,
        "full_class_local_L3_awarded": False,
        "completed_local_L3_count": 8,
        "round_11_started": False,
        "status": "PASS",
    }
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(
        json.dumps(log, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    print(json.dumps({
        "status": "PASS", "true_2d_instances": len(true_records),
        "true_2d_global_unsat": log["true_2d_global_unsat_count"],
        "static_fixed_instances": len(static_records),
        "static_fixed_global_unsat": log["static_fixed_global_unsat_count"],
        "mutants_rejected": log["mutants_rejected"], "unknown": unknown_count,
        "comparisons_2d_per_representation": log["total_2d_position_comparisons_per_representation"],
        "linear_sets_2d": log["total_2d_linear_sets"],
        "grid_parameter_values": None if grid is None else grid["parameter_values"],
        "grid_comparisons": None if grid is None else grid["position_comparisons"],
        "log_sha256": digest,
    }, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
