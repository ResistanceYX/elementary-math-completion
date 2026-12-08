#!/usr/bin/env python3
"""Round 5 higher-window certificates for c=1 and static 1-D block games.

General validity comes from Theorems R5-STATIC and R5-C1-WINDOW. Finite checks
are implementation validation only. SMT sat/unsat/unknown states stay distinct.
"""

import argparse
import hashlib
import json
from pathlib import Path

import z3

FORMAT = "L3-A-2D3V-R5-HIGHER-WINDOWS-V1"
SOLVER_TIMEOUT_MS = 120000


def ls(base, periods, label):
    return {
        "base": tuple(base),
        "periods": tuple(tuple(period) for period in periods),
        "label": label,
    }


def in_e(x, a):
    return x >= 0 and (x // a) % 2 == 0


def parameters_c1(a):
    assert a >= 1
    K = (a + 1) // 2
    return {"a": a, "K": K, "H": 2 * K, "R": 2 * a + (a % 2)}


def f_set(s):
    return tuple(range(0, 2 * s, 2))


def base_row_data(a, r):
    data = parameters_c1(a)
    K, H = data["K"], data["H"]
    assert 0 <= r < H
    if r == 0:
        return {"finite": (), "tail_start": 0}
    if r % 2 == 1:
        m = (r - 1) // 2
        return {"finite": f_set(m + 1), "tail_start": None}
    m = r // 2
    finite = tuple(sorted(set(f_set(m)).union(range(2 * m, a))))
    return {"finite": finite, "tail_start": 2 * a}


def certificate_c1(a, d, r_override=None):
    assert a >= 1 and d >= 1
    data = parameters_c1(a)
    K, H = data["K"], data["H"]
    R = data["R"] if r_override is None else r_override
    F = f_set(K)
    result = []
    for rho in range(d):
        for r in range(H):
            for b in F:
                result.append(ls(
                    (b, d * (H + r) + rho),
                    ((R, d * H), (0, d * H)),
                    f"permanent_r{r}_b{b}_rho{rho}",
                ))
    for rho in range(d):
        for r in range(H):
            row = base_row_data(a, r)
            for b in row["finite"]:
                result.append(ls(
                    (b, d * r + rho),
                    ((R, d * H),),
                    f"current_r{r}_b{b}_rho{rho}",
                ))
            if row["tail_start"] is not None:
                for u in range(a):
                    result.append(ls(
                        (row["tail_start"] + u, d * r + rho),
                        ((R, d * H), (2 * a, 0)),
                        f"tail_r{r}_u{u}_rho{rho}",
                    ))
    expected = d * (2 * K * K + K + (2 * K - 1) * a)
    assert len(result) == expected, (len(result), expected)
    return result


def certificate_static_1d(a):
    data = parameters_c1(a)
    return [ls((b,), ((data["R"],),), f"static_b{b}") for b in f_set(data["K"])]


def transpose_certificate(certificate):
    return [ls(
        (item["base"][1], item["base"][0]),
        tuple((p[1], p[0]) for p in item["periods"]),
        "transpose_" + item["label"],
    ) for item in certificate]


def transpose_rule(rule):
    return tuple((b, a) for a, b in rule)


def direct_candidate_c1(a, d, x, y, r_override=None):
    data = parameters_c1(a)
    K, H = data["K"], data["H"]
    R = data["R"] if r_override is None else r_override
    n, _rho = divmod(y, d)
    q, r = divmod(n, H)
    j, offset = divmod(x, R)
    if j < q and offset in f_set(K):
        return True
    z = x - q * R
    if z < 0:
        return False
    row = base_row_data(a, r)
    if z in row["finite"]:
        return True
    start = row["tail_start"]
    return start is not None and z >= start and in_e(z - start, a)


def direct_static_1d(a, x):
    data = parameters_c1(a)
    return x % data["R"] in f_set(data["K"])


def legacy_r4_candidate_c1(a, x, n):
    """The Round 4 double-row candidate, used only to document its c=1 failure."""
    assert a >= 3
    R = a + 2
    if n == 0:
        return in_e(x, a)
    if n % 2 == 1:
        m = (n - 1) // 2
        return any(x == j * R for j in range(m + 1))
    m = n // 2
    if any(x == j * R for j in range(m)):
        return True
    return x >= m * R and in_e(x - m * R, a)


def enumerate_linear_sets(certificate, width, height=None):
    one_dimensional = height is None
    points = set()

    def rec(periods, index, x, y):
        if x >= width or (not one_dimensional and y >= height):
            return
        if index == len(periods):
            points.add(x if one_dimensional else (x, y))
            return
        px = periods[index][0]
        py = 0 if one_dimensional else periods[index][1]
        assert px > 0 or py > 0
        n = 0
        while True:
            nx, ny = x + n * px, y + n * py
            if nx >= width or (not one_dimensional and ny >= height):
                break
            rec(periods, index + 1, nx, ny)
            n += 1

    for item in certificate:
        bx = item["base"][0]
        by = 0 if one_dimensional else item["base"][1]
        rec(item["periods"], 0, bx, by)
    return points


def exact_p_positions(rule, width, height):
    rows = []
    result = set()
    for y in range(height):
        row = [False] * width
        for x in range(width):
            successors = []
            for a, b in rule:
                if x >= a and y >= b:
                    successors.append(row[x - a] if b == 0 else rows[y - b][x - a])
            is_p = all(not value for value in successors)
            row[x] = is_p
            if is_p:
                result.add((x, y))
        rows.append(row)
    return result


def exact_static_1d(a, width):
    moves = (1, a, a + 1)
    row = []
    result = set()
    for x in range(width):
        is_p = all(not row[x - move] for move in moves if x >= move)
        row.append(is_p)
        if is_p:
            result.add(x)
    return result


def zmod(value, modulus):
    return value % modulus


def z3_e(value, a):
    return zmod(value / a, 2) == 0


def direct_z3_c1(a, d, x, y, r_override=None, disabled_permanent_phase=None):
    data = parameters_c1(a)
    K, H = data["K"], data["H"]
    R = data["R"] if r_override is None else r_override
    n = y / d
    q = n / H
    phase = zmod(n, H)
    j = x / R
    offset = zmod(x, R)
    permanent = z3.And(j < q, z3.Or(*[offset == b for b in f_set(K)]))
    alternatives = []
    for r in range(H):
        z = x - q * R
        row = base_row_data(a, r)
        current_terms = [z == b for b in row["finite"]]
        if row["tail_start"] is not None:
            start = row["tail_start"]
            current_terms.append(z3.And(z >= start, z3_e(z - start, a)))
        current = z3.Or(*current_terms) if current_terms else z3.BoolVal(False)
        allowed_permanent = permanent if disabled_permanent_phase != r else z3.BoolVal(False)
        alternatives.append(z3.And(phase == r, z3.Or(allowed_permanent, current)))
    return z3.Or(*alternatives)


def direct_z3_static(a, x):
    data = parameters_c1(a)
    return z3.Or(*[zmod(x, data["R"]) == b for b in f_set(data["K"])])


def family_candidate(family, parameters, x, y, **kwargs):
    a, d = parameters
    if family == "H_a_1_transpose":
        return direct_candidate_c1(a, d, y, x, **kwargs)
    return direct_candidate_c1(a, d, x, y, **kwargs)


def family_z3_candidate(family, parameters, x, y, **kwargs):
    a, d = parameters
    if family == "H_a_1_transpose":
        return direct_z3_c1(a, d, y, x, **kwargs)
    return direct_z3_c1(a, d, x, y, **kwargs)


def solve_query(query, variables):
    solver = z3.Solver()
    solver.set(timeout=SOLVER_TIMEOUT_MS)
    solver.add(query)
    status = str(solver.check())
    record = {"status": status}
    if status == "sat":
        model = solver.model()
        record["model"] = {
            str(variable): model.eval(variable, model_completion=True).as_long()
            for variable in sorted(variables, key=str)
        }
    elif status == "unknown":
        record["reason"] = solver.reason_unknown()
    return record


def global_ab(rule, candidate_function):
    x, y, u, v = z3.Ints("x y u v")
    legal_uv = [z3.And(x >= a, y >= b, u == x - a, v == y - b) for a, b in rule]
    query_a = z3.And(
        x >= 0, y >= 0, u >= 0, v >= 0,
        candidate_function(x, y), z3.Or(*legal_uv), candidate_function(u, v),
    )
    to_candidate = [
        z3.And(x >= a, y >= b, candidate_function(x - a, y - b))
        for a, b in rule
    ]
    query_b = z3.And(
        x >= 0, y >= 0,
        z3.Not(candidate_function(x, y)),
        z3.Not(z3.Or(*to_candidate)),
    )
    return {
        "A_P_TO_P_COUNTEREXAMPLE": solve_query(query_a, [x, y, u, v]),
        "B_N_WITHOUT_P_COUNTEREXAMPLE": solve_query(query_b, [x, y]),
    }


def global_ab_static(a, candidate_function):
    x, u = z3.Ints("x u")
    legal = [z3.And(x >= move, u == x - move) for move in (1, a, a + 1)]
    query_a = z3.And(x >= 0, u >= 0, candidate_function(x), z3.Or(*legal), candidate_function(u))
    to_candidate = [z3.And(x >= move, candidate_function(x - move)) for move in (1, a, a + 1)]
    query_b = z3.And(x >= 0, z3.Not(candidate_function(x)), z3.Not(z3.Or(*to_candidate)))
    return {
        "A_P_TO_P_COUNTEREXAMPLE": solve_query(query_a, [x, u]),
        "B_N_WITHOUT_P_COUNTEREXAMPLE": solve_query(query_b, [x]),
    }


def certificate_sha256(certificate):
    payload = json.dumps(certificate, ensure_ascii=False, sort_keys=True).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def make_box(a, d):
    data = parameters_c1(a)
    return max(54, 5 * data["R"] + 4 * a + 12), d * (3 * data["H"] + 4)


def verify_true_instance(family, parameters, rule, certificate, box):
    a, d = parameters
    certified = enumerate_linear_sets(certificate, *box)
    actual = exact_p_positions(rule, *box)
    direct = {
        (x, y) for x in range(box[0]) for y in range(box[1])
        if family_candidate(family, parameters, x, y)
    }
    if certified != actual or direct != actual:
        raise AssertionError({
            "family": family, "parameters": parameters, "box": box,
            "certificate_minus_actual": sorted(certified - actual)[:20],
            "actual_minus_certificate": sorted(actual - certified)[:20],
            "direct_minus_actual": sorted(direct - actual)[:20],
            "actual_minus_direct": sorted(actual - direct)[:20],
        })
    queries = global_ab(rule, lambda x, y: family_z3_candidate(family, parameters, x, y))
    if [record["status"] for record in queries.values()] != ["unsat", "unsat"]:
        raise AssertionError({"true_certificate_not_globally_verified": parameters, "queries": queries})
    data = parameters_c1(a)
    return {
        "family": family,
        "parameters": list(parameters),
        "K": data["K"], "H": data["H"], "R": data["R"],
        "rule": [list(move) for move in rule],
        "box": list(box),
        "position_comparisons_per_representation": box[0] * box[1],
        "linear_set_count": len(certificate),
        "certificate_sha256": certificate_sha256(certificate),
        "queries": queries,
        "finite_certificate_equals_exact_dp": True,
        "finite_direct_formula_equals_exact_dp": True,
    }


def verify_static_instance(a):
    data = parameters_c1(a)
    width = 8 * data["R"] + 10
    certificate = certificate_static_1d(a)
    certified = enumerate_linear_sets(certificate, width)
    actual = exact_static_1d(a, width)
    direct = {x for x in range(width) if direct_static_1d(a, x)}
    if certified != actual or direct != actual:
        raise AssertionError({"static_representation_mismatch": a})
    queries = global_ab_static(a, lambda x: direct_z3_static(a, x))
    if [record["status"] for record in queries.values()] != ["unsat", "unsat"]:
        raise AssertionError({"static_global_failure": a, "queries": queries})
    return {
        "a": a, "K": data["K"], "R": data["R"], "box_width": width,
        "position_comparisons_per_representation": width,
        "linear_set_count": len(certificate), "queries": queries,
        "finite_certificate_equals_exact_dp": True,
        "finite_direct_formula_equals_exact_dp": True,
    }


def verify_legacy_obstruction_repaired(a):
    assert a >= 3
    rule = ((a, 0), (1, 1), (a + 1, 1))
    actual = exact_p_positions(rule, 3, 3)
    witness = (2, 2)
    if witness not in actual:
        raise AssertionError({"legacy_witness_not_actual_P": a})
    if legacy_r4_candidate_c1(a, *witness):
        raise AssertionError({"legacy_witness_not_candidate_N": a})
    if not direct_candidate_c1(a, 1, *witness):
        raise AssertionError({"round_5_did_not_repair_witness": a})
    return {
        "a": a, "witness": list(witness), "exact_P": True,
        "round_4_candidate_N": True, "round_5_candidate_P": True,
    }


def verify_mutant(name, rule, certificate, box, candidate_function):
    certified = enumerate_linear_sets(certificate, *box)
    actual = exact_p_positions(rule, *box)
    if certified == actual:
        raise AssertionError({"mutant_has_no_finite_difference": name})
    queries = global_ab(rule, candidate_function)
    statuses = [record["status"] for record in queries.values()]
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
        (1, 1), (1, 2), (2, 1), (2, 3), (3, 1), (3, 2),
        (4, 1), (4, 2), (5, 1), (5, 3), (6, 1), (6, 2),
        (7, 1), (7, 2), (8, 1), (9, 2), (10, 1), (12, 2), (15, 1),
    ]
    for a, d in values:
        rule = ((a, 0), (1, d), (a + 1, d))
        yield "H_a_1", (a, d), rule, certificate_c1(a, d), make_box(a, d)
    for a, d in [(1, 2), (3, 1), (4, 2), (5, 1), (8, 2)]:
        original_rule = ((a, 0), (1, d), (a + 1, d))
        box = make_box(a, d)
        yield (
            "H_a_1_transpose", (a, d), transpose_rule(original_rule),
            transpose_certificate(certificate_c1(a, d)), (box[1], box[0]),
        )


def mutants():
    a, d = 5, 2
    R = parameters_c1(a)["R"]
    rule = ((a, 0), (1, d), (a + 1, d))
    yield (
        "wrong_window_slope", rule, certificate_c1(a, d, r_override=R + 1), make_box(a, d),
        lambda x, y: direct_z3_c1(a, d, x, y, r_override=R + 1),
    )

    a, d = 3, 1
    rule = ((a, 0), (1, d), (a + 1, d))
    cert = [item for item in certificate_c1(a, d) if not item["label"].startswith("permanent_r0_")]
    yield (
        "missing_permanent_blocks_in_phase_zero", rule, cert, make_box(a, d),
        lambda x, y: direct_z3_c1(a, d, x, y, disabled_permanent_phase=0),
    )

    a, d = 4, 2
    data = parameters_c1(a)
    H, R = data["H"], data["R"]
    rule = ((a, 0), (1, d), (a + 1, d))
    label = "tail_r0_u0_rho1"
    cert = [item for item in certificate_c1(a, d) if item["label"] != label]

    def removed_tail(x, y):
        q = (y - 1) / (d * H)
        start = q * R
        return z3.And(
            y >= 1, zmod(y - 1, d * H) == 0,
            x >= start, zmod(x - start, 2 * a) == 0,
        )

    yield (
        "missing_one_current_tail_residue", rule, cert, make_box(a, d),
        lambda x, y: z3.And(direct_z3_c1(a, d, x, y), z3.Not(removed_tail(x, y))),
    )

    a, d = 3, 1
    rule = ((a, 0), (1, d), (a + 1, d))
    cert = certificate_c1(a, d) + [ls((1, 1), (), "deliberate_extra_P_point")]
    yield (
        "extra_P_point_with_P_successor", rule, cert, make_box(a, d),
        lambda x, y: z3.Or(direct_z3_c1(a, d, x, y), z3.And(x == 1, y == 1)),
    )


def parameter_grid_sweep():
    comparisons = 0
    mismatch_count = 0
    for a in range(1, 41):
        data = parameters_c1(a)
        H, R = data["H"], data["R"]
        width, height = 5 * R + 4 * a + 10, 3 * H + 5
        rule = ((a, 0), (1, 1), (a + 1, 1))
        actual = exact_p_positions(rule, width, height)
        direct = {
            (x, y) for x in range(width) for y in range(height)
            if direct_candidate_c1(a, 1, x, y)
        }
        if actual != direct:
            mismatch_count += 1
            raise AssertionError({
                "grid_mismatch": a,
                "actual_minus_direct": sorted(actual - direct)[:20],
                "direct_minus_actual": sorted(direct - actual)[:20],
            })
        comparisons += width * height
    return {
        "a_range": [1, 40], "normalized_d": 1,
        "parameter_values": 40, "position_comparisons": comparisons,
        "mismatch_count": mismatch_count,
        "scope": "Finite implementation sweep only; all-parameter coverage is proved by R5-C1-WINDOW.",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    parser.add_argument("--skip-grid", action="store_true")
    args = parser.parse_args()

    records = [verify_true_instance(*item) for item in true_instances()]
    static_records = [verify_static_instance(a) for a in range(1, 16)]
    legacy_records = [verify_legacy_obstruction_repaired(a) for a in (3, 5, 8, 12)]
    mutant_records = [verify_mutant(*item) for item in mutants()]
    grid = None if args.skip_grid else parameter_grid_sweep()

    true_queries = [query for record in records for query in record["queries"].values()]
    static_queries = [query for record in static_records for query in record["queries"].values()]
    mutant_queries = [query for record in mutant_records for query in record["queries"].values()]
    all_queries = true_queries + static_queries + mutant_queries
    unknown_count = sum(query["status"] == "unknown" for query in all_queries)
    if unknown_count:
        raise AssertionError("unknown SMT state encountered")

    log = {
        "format": FORMAT,
        "mathematical_scope": "R5-C1-WINDOW covers all a,d for c=1; R5-STATIC covers all a. Other c values remain unresolved.",
        "global_formula_representation": "Quantifier-free Presburger formulas on unbounded nonnegative integer variables.",
        "solver_timeout_ms_per_query": SOLVER_TIMEOUT_MS,
        "true_2d_instance_count": len(records),
        "family_counts": {
            family: sum(record["family"] == family for record in records)
            for family in ["H_a_1", "H_a_1_transpose"]
        },
        "true_2d_global_query_count": len(true_queries),
        "true_2d_global_unsat_count": sum(q["status"] == "unsat" for q in true_queries),
        "static_1d_instance_count": len(static_records),
        "static_1d_global_query_count": len(static_queries),
        "static_1d_global_unsat_count": sum(q["status"] == "unsat" for q in static_queries),
        "legacy_obstructions_repaired": len(legacy_records),
        "mutant_count": len(mutant_records),
        "mutants_rejected": sum(r["rejected_by_at_least_one_global_counterexample"] for r in mutant_records),
        "unknown_count": unknown_count,
        "total_2d_position_comparisons_per_representation": sum(
            r["position_comparisons_per_representation"] for r in records
        ),
        "total_static_position_comparisons_per_representation": sum(
            r["position_comparisons_per_representation"] for r in static_records
        ),
        "total_2d_linear_sets": sum(r["linear_set_count"] for r in records),
        "parameter_grid_sweep": grid,
        "true_2d_instances": records,
        "static_1d_instances": static_records,
        "legacy_obstruction_repairs": legacy_records,
        "mutants": mutant_records,
        "status": "PASS",
    }
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(log, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    print(json.dumps({
        "status": "PASS", "true_2d_instances": len(records),
        "true_2d_global_unsat": log["true_2d_global_unsat_count"],
        "static_1d_instances": len(static_records),
        "static_1d_global_unsat": log["static_1d_global_unsat_count"],
        "legacy_obstructions_repaired": len(legacy_records),
        "mutants_rejected": log["mutants_rejected"], "unknown": unknown_count,
        "comparisons_2d_per_representation": log["total_2d_position_comparisons_per_representation"],
        "linear_sets_2d": log["total_2d_linear_sets"],
        "grid_comparisons": None if grid is None else grid["position_comparisons"],
        "log_sha256": digest,
    }, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
