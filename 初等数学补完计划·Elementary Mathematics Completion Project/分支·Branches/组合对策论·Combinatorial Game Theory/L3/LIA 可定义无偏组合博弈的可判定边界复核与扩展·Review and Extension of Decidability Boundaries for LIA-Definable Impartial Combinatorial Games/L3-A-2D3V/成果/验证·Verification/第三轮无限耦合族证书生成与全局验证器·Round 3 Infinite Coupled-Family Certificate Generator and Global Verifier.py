#!/usr/bin/env python3
"""Round 3 explicit semilinear certificates and global A/B verification.

Mathematical validity for all parameters comes from the Round 3 proof document.
This program checks sampled fixed instances; finite checks are not promoted to
universal proof. Every SMT query preserves sat/unsat/unknown separately.
"""

import argparse
import hashlib
import itertools
import json
from pathlib import Path

import z3

FORMAT = "L3-A-2D3V-R3-CERTIFICATES-V1"
SOLVER_TIMEOUT_MS = 120000


def ls(base, periods, label):
    return {
        "base": tuple(base),
        "periods": tuple(tuple(p) for p in periods),
        "label": label,
    }


def certificate_g_odd(k, l):
    assert k >= 1 and l >= 1 and (k + l) % 2 == 1
    return [
        ls((0, 0), ((2, 0), (0, 2)), "even_even"),
        ls((1, 1), ((2, 0), (0, 2)), "odd_odd"),
    ]


def certificate_even_sum_mutant():
    # Deliberately wrong whenever k+l is even.
    return [
        ls((0, 0), ((2, 0), (0, 2)), "even_even"),
        ls((1, 1), ((2, 0), (0, 2)), "odd_odd"),
    ]


def certificate_o(a, b):
    assert a >= 1 and b >= 1
    return [
        ls((u, v), ((2 * a, 0), (0, 2 * b)), f"residue_{u}_{v}")
        for u in range(a)
        for v in range(b)
    ]


def certificate_h(c, d, s_override=None):
    assert c >= 0 and d >= 1
    if c == 0:
        return [
            ls((0, rho), ((2, 0), (0, 2 * d)), f"zero_c_residue_{rho}")
            for rho in range(d)
        ]
    q = (c + 1) // 2
    s = c + 2 * q if s_override is None else s_override
    result = []
    for rho in range(d):
        result.append(ls((0, rho), ((2, 0),), f"zero_row_{rho}"))
    for i in range(q):
        for rho in range(d):
            result.append(ls((2 * i, d + rho), ((0, d),), f"initial_{i}_{rho}"))
    for i in range(q):
        for rho in range(d):
            result.append(
                ls(
                    (s + 2 * i, 3 * d + rho),
                    ((s, 2 * d), (0, d)),
                    f"retained_{i}_{rho}",
                )
            )
    for rho in range(d):
        result.append(
            ls(
                (s, 2 * d + rho),
                ((s, 2 * d), (2, 0)),
                f"active_tail_{rho}",
            )
        )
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

    def rec(base, periods, index, x, y):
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
            rec(base, periods, index + 1, nx, ny)
            n += 1

    for item in certificate:
        bx, by = item["base"]
        rec(item["base"], item["periods"], 0, bx, by)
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


def direct_candidate(family, parameters, x, y):
    if family == "G_odd":
        return (x + y) % 2 == 0
    if family == "G_even_sum_mutant":
        return (x + y) % 2 == 0
    if family == "O":
        a, b = parameters
        return (x // a) % 2 == 0 and (y // b) % 2 == 0
    if family in {"H", "H_transpose"}:
        c, d = parameters
        if family == "H_transpose":
            x, y = y, x
        if c == 0:
            return x % 2 == 0 and (y // d) % 2 == 0
        q = (c + 1) // 2
        s = c + 2 * q
        n, rho = divmod(y, d)
        if n == 0:
            return x % 2 == 0
        blocks = []
        for j in range(0, n // 2 + 1):
            if j == 0 or 2 * j < n:
                blocks.append((s * j, 2 * j))
        for start, _ in blocks:
            dx = x - start
            if 0 <= dx <= 2 * q - 2 and dx % 2 == 0:
                return True
        if n % 2 == 0 and n >= 2:
            m = n // 2
            if x >= s * m and (x - s * m) % 2 == 0:
                return True
        return False
    raise ValueError(family)


class Compiler:
    def __init__(self):
        self.serial = 0

    def candidate(self, certificate, x, y):
        alternatives = []
        for item in certificate:
            bx, by = item["base"]
            ex, ey = bx, by
            variables = []
            constraints = []
            for px, py in item["periods"]:
                self.serial += 1
                n = z3.Int(f"r3_n_{self.serial}")
                variables.append(n)
                constraints.append(n >= 0)
                ex = ex + n * px
                ey = ey + n * py
            constraints.extend([x == ex, y == ey])
            alternatives.append(z3.Exists(variables, z3.And(*constraints)) if variables else z3.And(*constraints))
        return z3.Or(*alternatives) if alternatives else z3.BoolVal(False)


def zmod(value, modulus):
    return value % modulus


def direct_z3_candidate(family, parameters, x, y, s_override=None):
    """Quantifier-free Presburger form of the same semilinear certificate."""
    if family in {"G_odd", "G_even_sum_mutant"}:
        return zmod(x + y, 2) == 0
    if family == "O":
        a, b = parameters
        return z3.And(zmod(x / a, 2) == 0, zmod(y / b, 2) == 0)
    if family == "H_transpose":
        c, d = parameters
        return direct_z3_candidate("H", (c, d), y, x, s_override=s_override)
    if family == "H":
        c, d = parameters
        n = y / d
        if c == 0:
            return z3.And(zmod(x, 2) == 0, zmod(n, 2) == 0)
        q = (c + 1) // 2
        s = c + 2 * q if s_override is None else s_override
        zero_row = z3.And(n == 0, zmod(x, 2) == 0)
        initial = z3.And(n >= 1, z3.Or(*[x == 2 * i for i in range(q)]))
        j = x / s
        offset = zmod(x, s)
        retained = z3.And(
            x >= s,
            offset <= 2 * q - 2,
            zmod(offset, 2) == 0,
            n > 2 * j,
        )
        m = n / 2
        active_tail = z3.And(
            n >= 2,
            zmod(n, 2) == 0,
            x >= s * m,
            zmod(x - s * m, 2) == 0,
        )
        return z3.Or(zero_row, initial, retained, active_tail)
    raise ValueError(family)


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


def global_ab(rule, certificate, candidate_function=None):
    compiler = Compiler()
    if candidate_function is None:
        candidate_function = lambda a, b: compiler.candidate(certificate, a, b)
    x, y, u, v = z3.Ints("x y u v")
    domain_a = z3.And(x >= 0, y >= 0, u >= 0, v >= 0)
    legal_uv = []
    for a, b in rule:
        legal_uv.append(z3.And(x >= a, y >= b, u == x - a, v == y - b))
    query_a = z3.And(
        domain_a,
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


def jsonable_certificate(certificate):
    return [
        {
            "base": list(item["base"]),
            "periods": [list(period) for period in item["periods"]],
            "label": item["label"],
        }
        for item in certificate
    ]


def verify_true_instance(family, parameters, rule, certificate, box):
    width, height = box
    certified = enumerate_linear_sets(certificate, width, height)
    actual = exact_p_positions(rule, width, height)
    direct = {
        (x, y)
        for x in range(width)
        for y in range(height)
        if direct_candidate(family, parameters, x, y)
    }
    if certified != actual or direct != actual:
        raise AssertionError(
            {
                "family": family,
                "parameters": parameters,
                "box": box,
                "certificate_minus_actual": sorted(certified - actual)[:20],
                "actual_minus_certificate": sorted(actual - certified)[:20],
                "direct_minus_actual": sorted(direct - actual)[:20],
                "actual_minus_direct": sorted(actual - direct)[:20],
            }
        )
    candidate_function = lambda a, b: direct_z3_candidate(family, parameters, a, b)
    queries = global_ab(rule, certificate, candidate_function=candidate_function)
    statuses = [record["status"] for record in queries.values()]
    if statuses != ["unsat", "unsat"]:
        raise AssertionError({"true_certificate_not_globally_verified": queries})
    return {
        "family": family,
        "parameters": list(parameters),
        "rule": [list(move) for move in rule],
        "box": list(box),
        "position_comparisons_per_representation": width * height,
        "linear_set_count": len(certificate),
        "certificate_sha256": certificate_sha256(certificate),
        "queries": queries,
        "finite_certificate_equals_exact_dp": True,
        "finite_direct_formula_equals_exact_dp": True,
    }


def verify_mutant(name, rule, certificate, box, candidate_function):
    width, height = box
    certified = enumerate_linear_sets(certificate, width, height)
    actual = exact_p_positions(rule, width, height)
    finite_differences = {
        "certificate_minus_actual": sorted(certified - actual)[:20],
        "actual_minus_certificate": sorted(actual - certified)[:20],
    }
    queries = global_ab(rule, certificate, candidate_function=candidate_function)
    statuses = [record["status"] for record in queries.values()]
    if "sat" not in statuses:
        raise AssertionError({"mutant_was_not_rejected": name, "queries": queries})
    if "unknown" in statuses:
        raise AssertionError({"mutant_query_unknown": name, "queries": queries})
    return {
        "name": name,
        "rule": [list(move) for move in rule],
        "box": list(box),
        "finite_difference_count_in_box": len(certified.symmetric_difference(actual)),
        "finite_difference_witnesses": finite_differences,
        "queries": queries,
        "rejected_by_at_least_one_global_counterexample": True,
    }


def instances():
    for parameters in [(1, 2), (2, 1), (1, 4), (2, 3), (3, 2), (4, 1), (3, 4), (10, 11)]:
        k, l = parameters
        rule = ((1, 0), (0, 1), (k, l))
        yield "G_odd", parameters, rule, certificate_g_odd(k, l), (50, 50)
    for parameters in [(1, 1), (1, 2), (2, 1), (2, 3), (3, 2), (4, 5)]:
        a, b = parameters
        rule = ((a, 0), (0, b), (a, b))
        yield "O", parameters, rule, certificate_o(a, b), (8 * a + 3, 8 * b + 3)
    h_parameters = [
        (0, 1), (0, 2), (0, 3),
        (1, 1), (1, 2), (1, 3),
        (2, 1), (2, 2),
        (3, 1), (3, 2), (3, 4),
        (4, 1), (4, 3),
        (5, 1), (5, 2),
        (6, 1), (7, 2), (8, 1), (12, 1),
    ]
    for parameters in h_parameters:
        c, d = parameters
        q = (c + 1) // 2
        s = c + 2 * q if c else 2
        box = (max(48, 4 * s + 2 * c + 8), 14 * d)
        rule = ((1, 0), (c, d), (c + 1, d))
        yield "H", parameters, rule, certificate_h(c, d), box
    for parameters in [(0, 2), (1, 2), (3, 1), (4, 2)]:
        c, d = parameters
        q = (c + 1) // 2
        s = c + 2 * q if c else 2
        original_box = (max(48, 4 * s + 2 * c + 8), 14 * d)
        box = (original_box[1], original_box[0])
        rule = transpose_rule(((1, 0), (c, d), (c + 1, d)))
        yield "H_transpose", parameters, rule, transpose_certificate(certificate_h(c, d)), box


def mutants():
    rule = ((1, 0), (0, 1), (1, 1))
    wrong_parity = lambda a, b: direct_z3_candidate("G_even_sum_mutant", (1, 1), a, b)
    yield "G_even_sum_parity_formula", rule, certificate_even_sum_mutant(), (40, 40), wrong_parity

    rule = ((2, 0), (0, 3), (2, 3))
    cert = certificate_o(2, 3)[:-1]
    missing_o_residue = lambda a, b: z3.And(
        direct_z3_candidate("O", (2, 3), a, b),
        z3.Not(z3.And(zmod(a, 4) == 1, zmod(b, 6) == 2)),
    )
    yield "O_missing_residue_linear_set", rule, cert, (35, 43), missing_o_residue

    rule = ((1, 0), (3, 1), (4, 1))
    cert = certificate_h(3, 1, s_override=9)  # correct s=7
    wrong_slope = lambda a, b: direct_z3_candidate("H", (3, 1), a, b, s_override=9)
    yield "H_wrong_sloped_period", rule, cert, (80, 20), wrong_slope

    rule = ((1, 0), (2, 2), (3, 2))
    cert = certificate_h(2, 2)[:-1]

    def missing_h_tail(a, b):
        j = (b - 5) / 4
        removed = z3.And(
            b >= 5,
            zmod(b - 5, 4) == 0,
            a >= 4 + 4 * j,
            zmod(a - (4 + 4 * j), 2) == 0,
        )
        return z3.And(direct_z3_candidate("H", (2, 2), a, b), z3.Not(removed))

    yield "H_missing_active_tail_residue", rule, cert, (70, 30), missing_h_tail


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    args = parser.parse_args()

    records = []
    for family, parameters, rule, certificate, box in instances():
        records.append(verify_true_instance(family, parameters, rule, certificate, box))

    mutant_records = []
    for name, rule, certificate, box, candidate_function in mutants():
        mutant_records.append(verify_mutant(name, rule, certificate, box, candidate_function))

    query_records = [query for record in records for query in record["queries"].values()]
    mutant_query_records = [query for record in mutant_records for query in record["queries"].values()]
    all_queries = query_records + mutant_query_records
    unknown_count = sum(query["status"] == "unknown" for query in all_queries)
    log = {
        "format": FORMAT,
        "mathematical_scope": "General proofs cover all declared parameters; computation is sampled fixed-instance validation only.",
        "global_formula_representation": "Quantifier-free Presburger formulas generated from the same semilinear certificates; no finite domain is assumed.",
        "finite_representation_crosscheck": "Explicit linear-set points, direct formula points, and exact dynamic-programming P positions are equal in each recorded box.",
        "solver_timeout_ms_per_query": SOLVER_TIMEOUT_MS,
        "true_instance_count": len(records),
        "family_counts": {
            family: sum(record["family"] == family for record in records)
            for family in ["G_odd", "O", "H", "H_transpose"]
        },
        "true_global_query_count": len(query_records),
        "true_global_unsat_count": sum(query["status"] == "unsat" for query in query_records),
        "mutant_count": len(mutant_records),
        "mutant_global_query_count": len(mutant_query_records),
        "mutants_rejected": sum(record["rejected_by_at_least_one_global_counterexample"] for record in mutant_records),
        "unknown_count": unknown_count,
        "total_position_comparisons_per_representation": sum(record["position_comparisons_per_representation"] for record in records),
        "total_linear_sets": sum(record["linear_set_count"] for record in records),
        "true_instances": records,
        "mutants": mutant_records,
        "status": "PASS" if unknown_count == 0 else "UNKNOWN_PRESENT",
    }
    if unknown_count:
        raise AssertionError("unknown SMT state encountered")
    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(log, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    print(json.dumps({
        "status": log["status"],
        "true_instances": len(records),
        "true_global_unsat": log["true_global_unsat_count"],
        "mutants_rejected": log["mutants_rejected"],
        "unknown": unknown_count,
        "comparisons_per_representation": log["total_position_comparisons_per_representation"],
        "linear_sets": log["total_linear_sets"],
        "log_sha256": digest,
    }, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
