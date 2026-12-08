#!/usr/bin/env python3
"""Round 6 residue scaling and general higher-window closure certificates.

R6-GCD-SCALE, R6-SCALED-C1 and R6-WINDOW-CLOSURE are general theorems.
Odd a,c=2 records are FIXED INSTANCE certificates only, not an all-odd theorem.
"""

import argparse
import copy
import hashlib
import importlib.util
import json
from pathlib import Path

import z3

R5_PATH = Path(__file__).with_name(
    "第五轮高窗口证书生成与全局验证器·Round 5 Higher-Window Certificate Generator and Global Verifier.py"
)
SPEC = importlib.util.spec_from_file_location("round5_verifier", R5_PATH)
r5 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(r5)

FORMAT = "L3-A-2D3V-R6-WINDOW-CLOSURE-V1"
SOLVER_TIMEOUT_MS = 120000
r5.SOLVER_TIMEOUT_MS = SOLVER_TIMEOUT_MS


def ls(base, periods, label):
    return {"base": tuple(base), "periods": tuple(tuple(p) for p in periods), "label": label}


def scaled_certificate_c1(b, g, d, r_override=None):
    assert b >= 1 and g >= 1 and d >= 1
    result = []
    for item in r5.certificate_c1(b, d, r_override=r_override):
        for rho in range(g):
            result.append(ls(
                (g * item["base"][0] + rho, item["base"][1]),
                tuple((g * p[0], p[1]) for p in item["periods"]),
                item["label"] + f"_scaled_residue{rho}",
            ))
    K = (b + 1) // 2
    assert len(result) == g * d * (2 * K * K + K + (2 * K - 1) * b)
    return result


def scaled_candidate_c1(b, g, d, x, y, r_override=None):
    return r5.direct_candidate_c1(b, d, x // g, y, r_override=r_override)


def scaled_z3_c1(b, g, d, x, y, r_override=None):
    return r5.direct_z3_c1(b, d, x / g, y, r_override=r_override)


def scaled_rule(b, g, d):
    return ((g * b, 0), (g, d), (g * (b + 1), d))


def scaled_box(b, g, d):
    width, height = r5.make_box(b, d)
    return g * width + g - 1, height


def transpose_certificate(certificate):
    return [ls(
        (item["base"][1], item["base"][0]),
        tuple((p[1], p[0]) for p in item["periods"]),
        "transpose_" + item["label"],
    ) for item in certificate]


def transpose_rule(rule):
    return tuple((v, u) for u, v in rule)


def exact_rows(a, c, height, width):
    rows = []
    for n in range(height):
        row = [False] * width
        for x in range(width):
            successors = []
            if x >= a:
                successors.append(row[x - a])
            if n >= 1 and x >= c:
                successors.append(rows[n - 1][x - c])
            if n >= 1 and x >= c + a:
                successors.append(rows[n - 1][x - c - a])
            row[x] = all(not value for value in successors)
        rows.append(row)
    return rows


def exact_static(moves, width):
    row = []
    for x in range(width):
        row.append(all(not row[x - move] for move in moves if x >= move))
    return row


def odd_c2_data(a):
    """Extract a fixed-instance window; extraction is not a general odd-a proof."""
    assert a >= 5 and a % 2 == 1
    H, R, p = a + 1, 4 * a + 2, 2 * a
    width = 10 * R + 30 * a
    rows = exact_rows(a, 2, H, width)
    base = []
    for n, row in enumerate(rows):
        if n % 2 == 1:
            assert not any(row[-4 * p:])
            item = {"finite": tuple(x for x, value in enumerate(row) if value),
                    "tail_start": None, "tail_residues": ()}
        else:
            start = None
            for s in range(0, width - 5 * p):
                if any(row[s:s + p]) and all(row[x] == row[x + p] for x in range(s, width - p)):
                    start = s
                    break
            assert start is not None, (a, n)
            item = {
                "finite": tuple(x for x in range(start) if row[x]),
                "tail_start": start,
                "tail_residues": tuple(u for u in range(p) if row[start + u]),
            }
        # Verify the decomposition on the entire extraction row.
        for x, value in enumerate(row):
            represented = x in item["finite"]
            if item["tail_start"] is not None and x >= item["tail_start"]:
                represented = represented or (x - item["tail_start"]) % p in item["tail_residues"]
            assert represented == value, (a, n, x)
        base.append(item)
    static = exact_static((2, a, a + 2), 2 * R + 1)
    F = tuple(x for x in range(R) if static[x])
    assert all(static[x] == static[x + R] for x in range(R))
    assert base[-1]["tail_start"] is None and base[-1]["finite"] == F
    return {"a": a, "H": H, "R": R, "F": F, "base": tuple(base)}


def base_contains(item, a, z):
    if z < 0:
        return False
    if z in item["finite"]:
        return True
    start = item["tail_start"]
    return start is not None and z >= start and (z - start) % (2 * a) in item["tail_residues"]


def odd_c2_candidate(data, x, y):
    a, H, R, F = data["a"], data["H"], data["R"], data["F"]
    q, r = divmod(y, H)
    j, offset = divmod(x, R)
    if j < q and offset in F:
        return True
    return base_contains(data["base"][r], a, x - q * R)


def odd_c2_certificate(data, r_override=None):
    a, H = data["a"], data["H"]
    R = data["R"] if r_override is None else r_override
    result = []
    for r in range(H):
        for b in data["F"]:
            result.append(ls(
                (b, H + r), ((R, H), (0, H)), f"permanent_r{r}_b{b}"
            ))
        row = data["base"][r]
        for b in row["finite"]:
            result.append(ls((b, r), ((R, H),), f"current_r{r}_b{b}"))
        if row["tail_start"] is not None:
            for u in row["tail_residues"]:
                result.append(ls(
                    (row["tail_start"] + u, r), ((R, H), (2 * a, 0)),
                    f"tail_r{r}_u{u}",
                ))
    return result


def zmod(value, modulus):
    return value % modulus


def odd_c2_z3(data, x, y, r_override=None, disabled_permanent_phase=None):
    a, H = data["a"], data["H"]
    R = data["R"] if r_override is None else r_override
    q = y / H
    phase = zmod(y, H)
    j = x / R
    offset = zmod(x, R)
    permanent = z3.And(j < q, z3.Or(*[offset == b for b in data["F"]]))
    alternatives = []
    for r, row in enumerate(data["base"]):
        z = x - q * R
        terms = [z == b for b in row["finite"]]
        if row["tail_start"] is not None:
            start = row["tail_start"]
            terms.append(z3.And(
                z >= start,
                z3.Or(*[zmod(z - start, 2 * a) == u for u in row["tail_residues"]]),
            ))
        current = z3.Or(*terms) if terms else z3.BoolVal(False)
        allowed = permanent if disabled_permanent_phase != r else z3.BoolVal(False)
        alternatives.append(z3.And(phase == r, z3.Or(allowed, current)))
    return z3.Or(*alternatives)


def scaled_family_candidate(family, b, g, d, x, y, **kwargs):
    if family == "scaled_c1_transpose":
        return scaled_candidate_c1(b, g, d, y, x, **kwargs)
    return scaled_candidate_c1(b, g, d, x, y, **kwargs)


def scaled_family_z3(family, b, g, d, x, y, **kwargs):
    if family == "scaled_c1_transpose":
        return scaled_z3_c1(b, g, d, y, x, **kwargs)
    return scaled_z3_c1(b, g, d, x, y, **kwargs)


def verify_scaled_instance(family, b, g, d, rule, certificate, box):
    certified = r5.enumerate_linear_sets(certificate, *box)
    actual = r5.exact_p_positions(rule, *box)
    direct = {
        (x, y) for x in range(box[0]) for y in range(box[1])
        if scaled_family_candidate(family, b, g, d, x, y)
    }
    if certified != actual or direct != actual:
        raise AssertionError({
            "scaled_representation_mismatch": (b, g, d, family),
            "certificate_minus_actual": sorted(certified - actual)[:20],
            "actual_minus_certificate": sorted(actual - certified)[:20],
            "direct_minus_actual": sorted(direct - actual)[:20],
            "actual_minus_direct": sorted(actual - direct)[:20],
        })
    queries = r5.global_ab(rule, lambda x, y: scaled_family_z3(family, b, g, d, x, y))
    if [q["status"] for q in queries.values()] != ["unsat", "unsat"]:
        raise AssertionError({"scaled_global_failure": (b, g, d), "queries": queries})
    K = (b + 1) // 2
    return {
        "family": family, "b": b, "g": g, "d": d,
        "original_a": g * b, "original_c": g,
        "new_round_4_obstructed_region": g >= 2 and b >= 3,
        "rule": [list(move) for move in rule], "box": list(box),
        "position_comparisons_per_representation": box[0] * box[1],
        "linear_set_count": len(certificate),
        "expected_linear_set_count": g * d * (2 * K * K + K + (2 * K - 1) * b),
        "certificate_sha256": r5.certificate_sha256(certificate),
        "queries": queries,
        "finite_certificate_equals_exact_dp": True,
        "finite_direct_formula_equals_exact_dp": True,
    }


def global_ab_static_moves(moves, R, F):
    x, u = z3.Ints("x u")
    candidate = lambda value: z3.Or(*[zmod(value, R) == b for b in F])
    legal = [z3.And(x >= move, u == x - move) for move in moves]
    query_a = z3.And(x >= 0, u >= 0, candidate(x), z3.Or(*legal), candidate(u))
    to_candidate = [z3.And(x >= move, candidate(x - move)) for move in moves]
    query_b = z3.And(x >= 0, z3.Not(candidate(x)), z3.Not(z3.Or(*to_candidate)))
    return {
        "A_P_TO_P_COUNTEREXAMPLE": r5.solve_query(query_a, [x, u]),
        "B_N_WITHOUT_P_COUNTEREXAMPLE": r5.solve_query(query_b, [x]),
    }


def verify_odd_instance(a):
    data = odd_c2_data(a)
    H, R, F = data["H"], data["R"], data["F"]
    certificate = odd_c2_certificate(data)
    box = (5 * R + 20, 3 * H + 5)
    rule = ((a, 0), (2, 1), (a + 2, 1))
    certified = r5.enumerate_linear_sets(certificate, *box)
    actual = r5.exact_p_positions(rule, *box)
    direct = {
        (x, y) for x in range(box[0]) for y in range(box[1])
        if odd_c2_candidate(data, x, y)
    }
    if certified != actual or direct != actual:
        raise AssertionError({
            "odd_representation_mismatch": a,
            "certificate_minus_actual": sorted(certified - actual)[:20],
            "actual_minus_certificate": sorted(actual - certified)[:20],
            "direct_minus_actual": sorted(direct - actual)[:20],
            "actual_minus_direct": sorted(actual - direct)[:20],
        })

    # W3 is a finite table because only z < max(move) can cross a period.
    separation_checks = 0
    for row in data["base"]:
        for z in range(a + 2):
            if not base_contains(row, a, z):
                continue
            for move in (2, a, a + 2):
                if z < move:
                    separation_checks += 1
                    assert R + z - move > 0
                    assert R + z - move not in F, (a, z, move)
    static_queries = global_ab_static_moves((2, a, a + 2), R, F)
    if [q["status"] for q in static_queries.values()] != ["unsat", "unsat"]:
        raise AssertionError({"odd_static_global_failure": a, "queries": static_queries})
    queries = r5.global_ab(rule, lambda x, y: odd_c2_z3(data, x, y))
    if [q["status"] for q in queries.values()] != ["unsat", "unsat"]:
        raise AssertionError({"odd_global_failure": a, "queries": queries})
    return {
        "a": a, "scope": "FIXED_INSTANCE_ONLY_NOT_ALL_ODD_A",
        "H": H, "R": R, "F": list(F),
        "base_tail_residue_counts": [len(row["tail_residues"]) for row in data["base"]],
        "W1_base_rows_generated_by_exact_recurrence": True,
        "W2_static_global_unsat": True,
        "W3_separation_checks": separation_checks,
        "rule": [list(move) for move in rule], "box": list(box),
        "position_comparisons_per_representation": box[0] * box[1],
        "linear_set_count": len(certificate),
        "certificate_sha256": r5.certificate_sha256(certificate),
        "queries": queries, "static_queries": static_queries,
        "finite_certificate_equals_exact_dp": True,
        "finite_direct_formula_equals_exact_dp": True,
    }


def verify_mutant(name, rule, certificate, box, candidate_function):
    certified = r5.enumerate_linear_sets(certificate, *box)
    actual = r5.exact_p_positions(rule, *box)
    if certified == actual:
        raise AssertionError({"mutant_has_no_finite_difference": name})
    queries = r5.global_ab(rule, candidate_function)
    statuses = [q["status"] for q in queries.values()]
    if "sat" not in statuses or "unknown" in statuses:
        raise AssertionError({"mutant_rejection_failed": name, "queries": queries})
    return {
        "name": name, "rule": [list(move) for move in rule], "box": list(box),
        "finite_difference_count_in_box": len(certified.symmetric_difference(actual)),
        "finite_difference_witnesses": {
            "certificate_minus_actual": sorted(certified - actual)[:20],
            "actual_minus_certificate": sorted(actual - certified)[:20],
        },
        "queries": queries,
        "rejected_by_at_least_one_global_counterexample": True,
    }



def true_instances():
    values = [
        (1, 2, 1), (1, 2, 2), (2, 2, 1), (3, 2, 1), (3, 2, 2),
        (4, 2, 1), (5, 2, 1), (5, 2, 2), (6, 2, 1), (8, 2, 2),
        (10, 2, 1),
        (1, 3, 1), (1, 3, 2), (2, 3, 1), (3, 3, 1), (3, 3, 2),
        (4, 3, 1), (5, 3, 2),
        (3, 4, 1), (4, 4, 2), (3, 5, 1),
    ]
    for b, g, d in values:
        yield (
            "scaled_c1", b, g, d, scaled_rule(b, g, d),
            scaled_certificate_c1(b, g, d), scaled_box(b, g, d),
        )
    for b, g, d in [(3, 2, 1), (4, 3, 2), (5, 2, 1), (3, 4, 1), (2, 3, 2)]:
        box = scaled_box(b, g, d)
        yield (
            "scaled_c1_transpose", b, g, d, transpose_rule(scaled_rule(b, g, d)),
            transpose_certificate(scaled_certificate_c1(b, g, d)), (box[1], box[0]),
        )


def gcd_scaling_grid():
    """Finite implementation cross-check; R6-GCD-SCALE supplies the general proof."""
    comparisons = 0
    parameter_values = 0
    for b in range(1, 7):
        for c in range(1, 6):
            for g in range(1, 5):
                for d in range(1, 3):
                    parameter_values += 1
                    width, height = 3 * (b + c) + 8, 5 * d + 3
                    scaled_width = g * width + g - 1
                    base_rule = ((b, 0), (c, d), (b + c, d))
                    scaled_rule_value = (
                        (g * b, 0), (g * c, d), (g * (b + c), d)
                    )
                    # The residue rho=0 column contains u=width at x=g*width.
                    # Compute one extra base column so no comparison is made
                    # against an uncomputed, implicitly false base position.
                    base = r5.exact_p_positions(base_rule, width + 1, height)
                    scaled = r5.exact_p_positions(
                        scaled_rule_value, scaled_width, height
                    )
                    mismatches = []
                    for x in range(scaled_width):
                        for y in range(height):
                            expected = (x // g, y) in base
                            if ((x, y) in scaled) != expected:
                                mismatches.append((x, y))
                    if mismatches:
                        raise AssertionError({
                            "gcd_scaling_grid_mismatch": (b, c, g, d),
                            "witnesses": mismatches[:20],
                        })
                    comparisons += scaled_width * height
    return {
        "b_range": [1, 6], "c_range": [1, 5],
        "g_range": [1, 4], "d_range": [1, 2],
        "parameter_values": parameter_values,
        "position_comparisons": comparisons,
        "mismatch_count": 0,
        "scope": "Finite implementation sweep only; all-parameter coverage is proved by R6-GCD-SCALE.",
    }


def mutants():
    b, g, d = 3, 2, 1
    R = r5.parameters_c1(b)["R"]
    rule = scaled_rule(b, g, d)
    yield (
        "scaled_wrong_window_slope", rule,
        scaled_certificate_c1(b, g, d, r_override=R + 1), scaled_box(b, g, d),
        lambda x, y: scaled_z3_c1(b, g, d, x, y, r_override=R + 1),
    )

    b, g, d = 3, 2, 1
    rule = scaled_rule(b, g, d)
    certificate = scaled_certificate_c1(b, g, d) + [
        ls((6, 0), (), "deliberate_extra_P_point")
    ]
    yield (
        "scaled_extra_P_point_with_P_successor", rule, certificate,
        scaled_box(b, g, d),
        lambda x, y: z3.Or(
            scaled_z3_c1(b, g, d, x, y), z3.And(x == 6, y == 0)
        ),
    )

    a = 5
    data = odd_c2_data(a)
    R = data["R"]
    rule = ((a, 0), (2, 1), (a + 2, 1))
    box = (5 * R + 20, 3 * data["H"] + 5)
    yield (
        "odd_fixed_wrong_window_slope", rule,
        odd_c2_certificate(data, r_override=R + 1), box,
        lambda x, y: odd_c2_z3(data, x, y, r_override=R + 1),
    )

    certificate = [
        item for item in odd_c2_certificate(data)
        if not item["label"].startswith("permanent_r0_")
    ]
    yield (
        "odd_fixed_missing_permanent_blocks_in_phase_zero", rule,
        certificate, box,
        lambda x, y: odd_c2_z3(data, x, y, disabled_permanent_phase=0),
    )


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    parser.add_argument("--skip-grid", action="store_true")
    args = parser.parse_args()

    scaled_records = [verify_scaled_instance(*item) for item in true_instances()]
    odd_records = [verify_odd_instance(a) for a in (5, 7, 9, 11, 13, 15)]
    mutant_records = [verify_mutant(*item) for item in mutants()]
    grid = None if args.skip_grid else gcd_scaling_grid()

    scaled_queries = [
        query for record in scaled_records for query in record["queries"].values()
    ]
    odd_2d_queries = [
        query for record in odd_records for query in record["queries"].values()
    ]
    odd_static_queries = [
        query for record in odd_records for query in record["static_queries"].values()
    ]
    mutant_queries = [
        query for record in mutant_records for query in record["queries"].values()
    ]
    all_queries = scaled_queries + odd_2d_queries + odd_static_queries + mutant_queries
    unknown_count = sum(query["status"] == "unknown" for query in all_queries)
    if unknown_count:
        raise AssertionError("unknown SMT state encountered")

    log = {
        "format": FORMAT,
        "mathematical_scope": (
            "R6-GCD-SCALE, R6-SCALED-C1 and R6-WINDOW-CLOSURE are general theorems. "
            "Odd a,c=2 certificates cover only a=5,7,9,11,13,15; no all-odd formula is claimed."
        ),
        "global_formula_representation": (
            "Quantifier-free Presburger formulas on unbounded nonnegative integer variables."
        ),
        "solver_timeout_ms_per_query": SOLVER_TIMEOUT_MS,
        "general_theorem_names": [
            "R6-GCD-SCALE", "R6-SCALED-C1", "R6-WINDOW-CLOSURE"
        ],
        "scaled_instance_count": len(scaled_records),
        "scaled_family_counts": {
            family: sum(record["family"] == family for record in scaled_records)
            for family in ["scaled_c1", "scaled_c1_transpose"]
        },
        "scaled_instances_in_round_4_obstructed_region": sum(
            record["new_round_4_obstructed_region"] for record in scaled_records
        ),
        "scaled_global_query_count": len(scaled_queries),
        "scaled_global_unsat_count": sum(
            query["status"] == "unsat" for query in scaled_queries
        ),
        "odd_fixed_instance_count": len(odd_records),
        "odd_fixed_parameters": [record["a"] for record in odd_records],
        "odd_fixed_scope": "FIXED_INSTANCE_ONLY_NOT_ALL_ODD_A",
        "odd_2d_global_query_count": len(odd_2d_queries),
        "odd_2d_global_unsat_count": sum(
            query["status"] == "unsat" for query in odd_2d_queries
        ),
        "odd_static_global_query_count": len(odd_static_queries),
        "odd_static_global_unsat_count": sum(
            query["status"] == "unsat" for query in odd_static_queries
        ),
        "mutant_count": len(mutant_records),
        "mutants_rejected": sum(
            record["rejected_by_at_least_one_global_counterexample"]
            for record in mutant_records
        ),
        "unknown_count": unknown_count,
        "scaled_position_comparisons_per_representation": sum(
            record["position_comparisons_per_representation"]
            for record in scaled_records
        ),
        "odd_position_comparisons_per_representation": sum(
            record["position_comparisons_per_representation"] for record in odd_records
        ),
        "scaled_linear_sets": sum(
            record["linear_set_count"] for record in scaled_records
        ),
        "odd_linear_sets": sum(record["linear_set_count"] for record in odd_records),
        "gcd_scaling_grid": grid,
        "scaled_instances": scaled_records,
        "odd_fixed_instances": odd_records,
        "mutants": mutant_records,
        "general_odd_c2_formula_proved": False,
        "general_H_a_parameters_proved": False,
        "general_semilinearity_proved": False,
        "full_class_local_L3_awarded": False,
        "completed_local_L3_count": 8,
        "status": "PASS",
    }
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(
        json.dumps(log, ensure_ascii=False, indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    print(json.dumps({
        "status": "PASS",
        "scaled_instances": len(scaled_records),
        "scaled_global_unsat": log["scaled_global_unsat_count"],
        "odd_fixed_instances": len(odd_records),
        "odd_2d_global_unsat": log["odd_2d_global_unsat_count"],
        "odd_static_global_unsat": log["odd_static_global_unsat_count"],
        "mutants_rejected": log["mutants_rejected"],
        "unknown": unknown_count,
        "scaled_comparisons_per_representation": log[
            "scaled_position_comparisons_per_representation"
        ],
        "odd_comparisons_per_representation": log[
            "odd_position_comparisons_per_representation"
        ],
        "scaled_linear_sets": log["scaled_linear_sets"],
        "odd_linear_sets": log["odd_linear_sets"],
        "grid_comparisons": None if grid is None else grid["position_comparisons"],
        "log_sha256": digest,
    }, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
