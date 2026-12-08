#!/usr/bin/env python3
"""Round 4 sloped-block certificates, global A/B checks and obstructions.

General validity comes only from the Round 4 proof document. Finite DP and
parameter sweeps are implementation checks, never universal proof substitutes.
SMT sat/unsat/unknown states are preserved separately.
"""

import argparse
import hashlib
import json
from pathlib import Path

import z3

FORMAT = "L3-A-2D3V-R4-SLOPED-BLOCKS-V1"
SOLVER_TIMEOUT_MS = 120000


def ls(base, periods, label):
    return {
        "base": tuple(base),
        "periods": tuple(tuple(period) for period in periods),
        "label": label,
    }


def in_e(x, a):
    return x >= 0 and (x // a) % 2 == 0


def template_parameters(a, c):
    assert a >= 1 and c >= 1
    k, r = divmod(c, a)
    b0 = tuple(x for x in range(c) if in_e(x, a))
    if k % 2 == 1:
        h = (k + 1) * a
        case = "odd_quotient"
        valid = True
    elif k > 0 and r == 0:
        h = c
        case = "positive_even_quotient_zero_residue"
        valid = True
    else:
        h = c + a
        case = "small_c_half_cover" if k == 0 and 2 * c >= a else "template_obstructed"
        valid = k == 0 and 2 * c >= a
    return {
        "a": a,
        "c": c,
        "k": k,
        "r": r,
        "b0": b0,
        "bmax": max(b0),
        "h": h,
        "R": c + h,
        "case": case,
        "valid": valid,
    }


def certificate_h_a(a, c, d, r_override=None):
    assert a >= 1 and c >= 1 and d >= 1
    data = template_parameters(a, c)
    R = data["R"] if r_override is None else r_override
    result = []
    for rho in range(d):
        for u in range(a):
            result.append(ls((u, rho), ((2 * a, 0),), f"zero_u{u}_rho{rho}"))
    for rho in range(d):
        for b in data["b0"]:
            result.append(ls((b, d + rho), ((0, d),), f"initial_b{b}_rho{rho}"))
    for rho in range(d):
        for b in data["b0"]:
            result.append(
                ls(
                    (R + b, 3 * d + rho),
                    ((R, 2 * d), (0, d)),
                    f"retained_b{b}_rho{rho}",
                )
            )
    for rho in range(d):
        for u in range(a):
            result.append(
                ls(
                    (R + u, 2 * d + rho),
                    ((R, 2 * d), (2 * a, 0)),
                    f"tail_u{u}_rho{rho}",
                )
            )
    assert len(result) == 2 * d * (len(data["b0"]) + a)
    return result


def transpose_certificate(certificate):
    return [
        ls(
            (item["base"][1], item["base"][0]),
            tuple((p[1], p[0]) for p in item["periods"]),
            "transpose_" + item["label"],
        )
        for item in certificate
    ]


def transpose_rule(rule):
    return tuple((b, a) for a, b in rule)


def enumerate_linear_sets(certificate, width, height):
    points = set()

    def rec(periods, index, x, y):
        if x >= width or y >= height:
            return
        if index == len(periods):
            points.add((x, y))
            return
        px, py = periods[index]
        assert px > 0 or py > 0
        n = 0
        while True:
            nx, ny = x + n * px, y + n * py
            if nx >= width or ny >= height:
                break
            rec(periods, index + 1, nx, ny)
            n += 1

    for item in certificate:
        bx, by = item["base"]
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
                    if b == 0:
                        successors.append(row[x - a])
                    else:
                        successors.append(rows[y - b][x - a])
            is_p = all(not value for value in successors)
            row[x] = is_p
            if is_p:
                result.add((x, y))
        rows.append(row)
    return result


def direct_candidate(a, c, d, x, y, r_override=None):
    data = template_parameters(a, c)
    R = data["R"] if r_override is None else r_override
    n, _rho = divmod(y, d)
    if n == 0:
        return in_e(x, a)
    if x in data["b0"]:
        return True
    j, offset = divmod(x, R)
    if j >= 1 and offset in data["b0"] and n > 2 * j:
        return True
    if n >= 2 and n % 2 == 0:
        m = n // 2
        return x >= m * R and in_e(x - m * R, a)
    return False


def zmod(value, modulus):
    return value % modulus


def z3_e(value, a):
    return zmod(value / a, 2) == 0


def direct_z3_candidate(a, c, d, x, y, r_override=None):
    """Quantifier-free Presburger formula for the same sloped-block template."""
    data = template_parameters(a, c)
    R = data["R"] if r_override is None else r_override
    b0 = data["b0"]
    n = y / d
    zero = z3.And(n == 0, z3_e(x, a))
    initial = z3.And(n >= 1, z3.Or(*[x == b for b in b0]))
    j = x / R
    offset = zmod(x, R)
    retained = z3.And(
        x >= R,
        z3.Or(*[offset == b for b in b0]),
        n > 2 * j,
    )
    m = n / 2
    tail = z3.And(
        n >= 2,
        zmod(n, 2) == 0,
        x >= m * R,
        z3_e(x - m * R, a),
    )
    return z3.Or(zero, initial, retained, tail)


def family_candidate(family, parameters, x, y, r_override=None):
    a, c, d = parameters
    if family == "H_a_transpose":
        return direct_candidate(a, c, d, y, x, r_override=r_override)
    return direct_candidate(a, c, d, x, y, r_override=r_override)


def family_z3_candidate(family, parameters, x, y, r_override=None):
    a, c, d = parameters
    if family == "H_a_transpose":
        return direct_z3_candidate(a, c, d, y, x, r_override=r_override)
    return direct_z3_candidate(a, c, d, x, y, r_override=r_override)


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
    legal_uv = []
    for a, b in rule:
        legal_uv.append(z3.And(x >= a, y >= b, u == x - a, v == y - b))
    query_a = z3.And(
        x >= 0,
        y >= 0,
        u >= 0,
        v >= 0,
        candidate_function(x, y),
        z3.Or(*legal_uv),
        candidate_function(u, v),
    )
    to_candidate = []
    for a, b in rule:
        to_candidate.append(
            z3.And(x >= a, y >= b, candidate_function(x - a, y - b))
        )
    query_b = z3.And(
        x >= 0,
        y >= 0,
        z3.Not(candidate_function(x, y)),
        z3.Not(z3.Or(*to_candidate)),
    )
    return {
        "A_P_TO_P_COUNTEREXAMPLE": solve_query(query_a, [x, y, u, v]),
        "B_N_WITHOUT_P_COUNTEREXAMPLE": solve_query(query_b, [x, y]),
    }


def certificate_sha256(certificate):
    payload = json.dumps(certificate, ensure_ascii=False, sort_keys=True).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def make_box(a, c, d):
    R = template_parameters(a, c)["R"]
    return max(48, 4 * R + 2 * c + 4 * a + 8), 12 * d + 4


def verify_true_instance(family, parameters, rule, certificate, box):
    width, height = box
    a, c, d = parameters
    certified = enumerate_linear_sets(certificate, width, height)
    actual = exact_p_positions(rule, width, height)
    direct = {
        (x, y)
        for x in range(width)
        for y in range(height)
        if family_candidate(family, parameters, x, y)
    }
    if certified != actual or direct != actual:
        raise AssertionError({
            "family": family,
            "parameters": parameters,
            "box": box,
            "certificate_minus_actual": sorted(certified - actual)[:20],
            "actual_minus_certificate": sorted(actual - certified)[:20],
            "direct_minus_actual": sorted(direct - actual)[:20],
            "actual_minus_direct": sorted(actual - direct)[:20],
        })
    queries = global_ab(rule, lambda x, y: family_z3_candidate(family, parameters, x, y))
    statuses = [record["status"] for record in queries.values()]
    if statuses != ["unsat", "unsat"]:
        raise AssertionError({"true_certificate_not_globally_verified": queries})
    data = template_parameters(a, c)
    return {
        "family": family,
        "parameters": list(parameters),
        "case": data["case"],
        "quotient": data["k"],
        "residue": data["r"],
        "B0_size": len(data["b0"]),
        "h": data["h"],
        "R": data["R"],
        "rule": [list(move) for move in rule],
        "box": list(box),
        "position_comparisons_per_representation": width * height,
        "linear_set_count": len(certificate),
        "expected_linear_set_count": 2 * d * (len(data["b0"]) + a),
        "certificate_sha256": certificate_sha256(certificate),
        "queries": queries,
        "finite_certificate_equals_exact_dp": True,
        "finite_direct_formula_equals_exact_dp": True,
    }


def verify_obstructed_instance(parameters):
    a, c, d = parameters
    data = template_parameters(a, c)
    assert not data["valid"]
    rule = ((a, 0), (c, d), (c + a, d))
    certificate = certificate_h_a(a, c, d)
    box = make_box(a, c, d)
    certified = enumerate_linear_sets(certificate, *box)
    direct = {
        (x, y)
        for x in range(box[0])
        for y in range(box[1])
        if direct_candidate(a, c, d, x, y)
    }
    if certified != direct:
        raise AssertionError({"obstructed_certificate_representation_mismatch": parameters})

    witness = (2 * c, 2 * d)
    witness_box = (2 * c + 1, 2 * d + 1)
    actual = exact_p_positions(rule, *witness_box)
    if witness not in actual or direct_candidate(a, c, d, *witness):
        raise AssertionError({"uniform_obstruction_witness_failed": parameters})
    successors = []
    for dx, dy in rule:
        x, y = witness
        if x >= dx and y >= dy:
            target = (x - dx, y - dy)
            successors.append({"target": list(target), "is_P": target in actual})
    if not successors or any(item["is_P"] for item in successors):
        raise AssertionError({"witness_has_P_successor": parameters, "successors": successors})

    queries = global_ab(rule, lambda x, y: direct_z3_candidate(a, c, d, x, y))
    statuses = [record["status"] for record in queries.values()]
    if statuses != ["unsat", "sat"]:
        raise AssertionError({"obstruction_global_status_mismatch": parameters, "queries": queries})
    return {
        "parameters": list(parameters),
        "case": data["case"],
        "quotient": data["k"],
        "residue": data["r"],
        "R": data["R"],
        "rule": [list(move) for move in rule],
        "uniform_witness": list(witness),
        "witness_is_exact_P": True,
        "witness_is_candidate_N": True,
        "witness_successors": successors,
        "queries": queries,
        "condition_A_globally_holds": True,
        "condition_B_globally_fails": True,
    }


def verify_mutant(name, rule, certificate, box, candidate_function):
    certified = enumerate_linear_sets(certificate, *box)
    actual = exact_p_positions(rule, *box)
    differences = {
        "certificate_minus_actual": sorted(certified - actual)[:20],
        "actual_minus_certificate": sorted(actual - certified)[:20],
    }
    if certified == actual:
        raise AssertionError({"mutant_has_no_finite_difference": name})
    queries = global_ab(rule, candidate_function)
    statuses = [record["status"] for record in queries.values()]
    if "sat" not in statuses or "unknown" in statuses:
        raise AssertionError({"mutant_rejection_failed": name, "queries": queries})
    return {
        "name": name,
        "rule": [list(move) for move in rule],
        "box": list(box),
        "finite_difference_count_in_box": len(certified.symmetric_difference(actual)),
        "finite_difference_witnesses": differences,
        "queries": queries,
        "rejected_by_at_least_one_global_counterexample": True,
    }


def true_instances():
    parameters_list = [
        (1, 1, 1), (1, 2, 1), (1, 3, 2), (1, 4, 1), (1, 8, 2),
        (2, 1, 3), (2, 2, 1), (2, 3, 2), (2, 4, 1), (2, 6, 2), (2, 8, 1),
        (3, 2, 1), (3, 3, 1), (3, 4, 2), (3, 6, 1), (3, 9, 3),
        (3, 10, 1), (3, 12, 2),
        (4, 2, 1), (4, 3, 2), (4, 4, 1), (4, 5, 2), (4, 8, 1),
        (4, 12, 2), (4, 13, 1),
        (5, 3, 1), (5, 4, 2), (5, 5, 1), (5, 7, 2), (5, 10, 1), (5, 15, 2),
        (7, 4, 2), (9, 5, 1),
    ]
    for parameters in parameters_list:
        a, c, d = parameters
        assert template_parameters(a, c)["valid"]
        rule = ((a, 0), (c, d), (c + a, d))
        yield "H_a", parameters, rule, certificate_h_a(a, c, d), make_box(a, c, d)
    for parameters in [(1, 3, 2), (2, 3, 1), (3, 6, 2), (4, 3, 1), (5, 10, 2)]:
        a, c, d = parameters
        original_rule = ((a, 0), (c, d), (c + a, d))
        original_box = make_box(a, c, d)
        yield (
            "H_a_transpose",
            parameters,
            transpose_rule(original_rule),
            transpose_certificate(certificate_h_a(a, c, d)),
            (original_box[1], original_box[0]),
        )


def obstructed_parameters():
    return [
        (3, 1, 1), (5, 2, 1), (7, 3, 2),
        (2, 5, 1), (3, 7, 2), (3, 8, 1), (4, 9, 1), (2, 9, 2),
    ]


def mutants():
    a, c, d = 2, 3, 2
    correct_R = template_parameters(a, c)["R"]
    rule = ((a, 0), (c, d), (c + a, d))
    yield (
        "wrong_sloped_period",
        rule,
        certificate_h_a(a, c, d, r_override=correct_R + 1),
        make_box(a, c, d),
        lambda x, y: direct_z3_candidate(a, c, d, x, y, r_override=correct_R + 1),
    )

    a, c, d = 3, 4, 1
    rule = ((a, 0), (c, d), (c + a, d))
    cert = [item for item in certificate_h_a(a, c, d) if item["label"] != "initial_b1_rho0"]
    original = lambda x, y: direct_z3_candidate(a, c, d, x, y)
    removed_initial = lambda x, y: z3.And(y / d >= 1, x == 1, zmod(y, d) == 0)
    yield (
        "missing_initial_B0_point",
        rule,
        cert,
        make_box(a, c, d),
        lambda x, y: z3.And(original(x, y), z3.Not(removed_initial(x, y))),
    )

    a, c, d = 2, 4, 2
    R = template_parameters(a, c)["R"]
    rule = ((a, 0), (c, d), (c + a, d))
    label = "tail_u0_rho1"
    cert = [item for item in certificate_h_a(a, c, d) if item["label"] != label]
    original = lambda x, y: direct_z3_candidate(a, c, d, x, y)

    def removed_tail(x, y):
        m = (y - (2 * d + 1)) / (2 * d)
        start = R + R * m
        return z3.And(
            y >= 2 * d + 1,
            zmod(y - (2 * d + 1), 2 * d) == 0,
            x >= start,
            zmod(x - start, 2 * a) == 0,
        )

    yield (
        "missing_one_tail_residue",
        rule,
        cert,
        make_box(a, c, d),
        lambda x, y: z3.And(original(x, y), z3.Not(removed_tail(x, y))),
    )

    a, c, d = 3, 6, 1
    rule = ((a, 0), (c, d), (c + a, d))
    cert = certificate_h_a(a, c, d) + [ls((c, d), ((0, d),), "deliberate_extra_P_point")]
    original = lambda x, y: direct_z3_candidate(a, c, d, x, y)
    yield (
        "extra_P_point_with_P_successor",
        rule,
        cert,
        make_box(a, c, d),
        lambda x, y: z3.Or(original(x, y), z3.And(y / d >= 1, x == c, zmod(y, d) == 0)),
    )


def parameter_grid_sweep():
    valid_count = 0
    obstructed_count = 0
    valid_comparisons = 0
    obstruction_witnesses = 0
    case_counts = {
        "odd_quotient": 0,
        "positive_even_quotient_zero_residue": 0,
        "small_c_half_cover": 0,
        "template_obstructed": 0,
    }
    for a in range(1, 16):
        for c in range(1, 26):
            data = template_parameters(a, c)
            case_counts[data["case"]] += 1
            if data["valid"]:
                valid_count += 1
                R = data["R"]
                box = (3 * R + 2 * c + 4 * a + 12, 10)
                rule = ((a, 0), (c, 1), (c + a, 1))
                actual = exact_p_positions(rule, *box)
                direct = {
                    (x, y)
                    for x in range(box[0])
                    for y in range(box[1])
                    if direct_candidate(a, c, 1, x, y)
                }
                if actual != direct:
                    raise AssertionError({
                        "grid_valid_mismatch": (a, c),
                        "actual_minus_direct": sorted(actual - direct)[:20],
                        "direct_minus_actual": sorted(direct - actual)[:20],
                    })
                valid_comparisons += box[0] * box[1]
            else:
                obstructed_count += 1
                witness = (2 * c, 2)
                rule = ((a, 0), (c, 1), (c + a, 1))
                actual = exact_p_positions(rule, 2 * c + 1, 3)
                if witness not in actual or direct_candidate(a, c, 1, *witness):
                    raise AssertionError({"grid_obstruction_witness_failed": (a, c)})
                obstruction_witnesses += 1
    return {
        "a_range": [1, 15],
        "c_range": [1, 25],
        "total_parameter_pairs": 15 * 25,
        "valid_parameter_pairs": valid_count,
        "obstructed_parameter_pairs": obstructed_count,
        "case_counts": case_counts,
        "valid_position_comparisons": valid_comparisons,
        "uniform_obstruction_witnesses_checked": obstruction_witnesses,
        "mismatch_count": 0,
        "scope": "Normalized d=1 finite-grid implementation sweep only; general coverage is proved separately.",
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    parser.add_argument("--skip-grid", action="store_true")
    args = parser.parse_args()

    records = []
    for family, parameters, rule, certificate, box in true_instances():
        records.append(verify_true_instance(family, parameters, rule, certificate, box))

    obstruction_records = [verify_obstructed_instance(p) for p in obstructed_parameters()]
    mutant_records = [verify_mutant(*item) for item in mutants()]
    grid = None if args.skip_grid else parameter_grid_sweep()

    true_queries = [query for record in records for query in record["queries"].values()]
    obstruction_queries = [query for record in obstruction_records for query in record["queries"].values()]
    mutant_queries = [query for record in mutant_records for query in record["queries"].values()]
    all_queries = true_queries + obstruction_queries + mutant_queries
    unknown_count = sum(query["status"] == "unknown" for query in all_queries)
    if unknown_count:
        raise AssertionError("unknown SMT state encountered")

    case_names = [
        "odd_quotient",
        "positive_even_quotient_zero_residue",
        "small_c_half_cover",
    ]
    log = {
        "format": FORMAT,
        "mathematical_scope": "Theorem R4-BLOCK covers exactly the three declared parameter cases; computations validate fixed instances and obstructions only.",
        "global_formula_representation": "Quantifier-free Presburger formulas over unbounded nonnegative integer variables; no finite domain is assumed.",
        "finite_representation_crosscheck": "Explicit linear-set expansion and direct formula both equal exact dynamic programming on every true-instance box.",
        "solver_timeout_ms_per_query": SOLVER_TIMEOUT_MS,
        "true_instance_count": len(records),
        "family_counts": {
            family: sum(record["family"] == family for record in records)
            for family in ["H_a", "H_a_transpose"]
        },
        "true_case_counts": {
            case: sum(record["case"] == case and record["family"] == "H_a" for record in records)
            for case in case_names
        },
        "true_global_query_count": len(true_queries),
        "true_global_unsat_count": sum(query["status"] == "unsat" for query in true_queries),
        "obstructed_instance_count": len(obstruction_records),
        "obstructed_global_A_unsat_count": sum(
            record["queries"]["A_P_TO_P_COUNTEREXAMPLE"]["status"] == "unsat"
            for record in obstruction_records
        ),
        "obstructed_global_B_sat_count": sum(
            record["queries"]["B_N_WITHOUT_P_COUNTEREXAMPLE"]["status"] == "sat"
            for record in obstruction_records
        ),
        "mutant_count": len(mutant_records),
        "mutants_rejected": sum(record["rejected_by_at_least_one_global_counterexample"] for record in mutant_records),
        "unknown_count": unknown_count,
        "total_position_comparisons_per_representation": sum(
            record["position_comparisons_per_representation"] for record in records
        ),
        "total_linear_sets": sum(record["linear_set_count"] for record in records),
        "parameter_grid_sweep": grid,
        "true_instances": records,
        "obstructed_instances": obstruction_records,
        "mutants": mutant_records,
        "status": "PASS",
    }
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(log, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    print(json.dumps({
        "status": log["status"],
        "true_instances": len(records),
        "true_global_unsat": log["true_global_unsat_count"],
        "obstructed_instances": len(obstruction_records),
        "obstructed_A_unsat": log["obstructed_global_A_unsat_count"],
        "obstructed_B_sat": log["obstructed_global_B_sat_count"],
        "mutants_rejected": log["mutants_rejected"],
        "unknown": unknown_count,
        "comparisons_per_representation": log["total_position_comparisons_per_representation"],
        "linear_sets": log["total_linear_sets"],
        "grid": None if grid is None else {
            "valid": grid["valid_parameter_pairs"],
            "obstructed": grid["obstructed_parameter_pairs"],
            "comparisons": grid["valid_position_comparisons"],
        },
        "log_sha256": digest,
    }, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
