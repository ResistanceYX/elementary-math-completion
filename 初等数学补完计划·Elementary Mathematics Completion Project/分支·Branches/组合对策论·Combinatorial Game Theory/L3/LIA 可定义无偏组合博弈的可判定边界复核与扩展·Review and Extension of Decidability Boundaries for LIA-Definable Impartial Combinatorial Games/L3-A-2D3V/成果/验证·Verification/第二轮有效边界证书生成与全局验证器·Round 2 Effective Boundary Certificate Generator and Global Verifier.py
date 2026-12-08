#!/usr/bin/env python3
"""Round 2 effective axis-strip certificates and global strip verification.

The generator implements the finite-row-window theorem.  It never claims a
certificate outside its strip.  Z3 unknown results remain unknown and cause
the frozen all-resolved baseline to fail rather than becoming Boolean verdicts.
"""

import argparse
import copy
import functools
import hashlib
import itertools
import json
from pathlib import Path

import z3

Position = tuple[int, int]
Rule = tuple[Position, Position, Position]
VECTORS = tuple(v for v in itertools.product(range(3), repeat=2) if v != (0, 0))
SMALL_RULES = tuple(itertools.combinations(VECTORS, 3))
EXTRA_RULES = {
    "LSY_ASYMMETRIC_ADDITIVE": ((1, 2), (2, 3), (3, 1)),
    "SYMMETRIC_ADDITIVE_T_1_5": ((1, 5), (5, 1), (6, 6)),
    "SCALED_LSY_RULE_GCD_2": ((2, 4), (4, 6), (6, 2)),
    "VERTICAL_AXIS_ONLY": ((0, 1), (0, 2), (0, 3)),
    "HORIZONTAL_AXIS_ONLY": ((1, 0), (2, 0), (3, 0)),
}


def validate_rule(rule: Rule) -> None:
    if len(rule) != 3 or len(set(rule)) != 3:
        raise ValueError(f"exactly three distinct vectors required: {rule!r}")
    for vector in rule:
        if len(vector) != 2 or any(type(c) is not int for c in vector):
            raise ValueError(f"integer vector pairs required: {rule!r}")
        if vector == (0, 0) or any(c < 0 for c in vector):
            raise ValueError(f"nonzero nonnegative vectors required: {rule!r}")


def transpose_rule(rule: Rule) -> Rule:
    return tuple((b, a) for a, b in rule)


def rule_key(rule: Rule) -> str:
    return ";".join(f"({a},{b})" for a, b in rule)


def compute_row(rule: Rule, width: int, y: int, previous_rows: list[tuple[bool, ...]]):
    row = []
    for x in range(width):
        successor_outcomes = []
        for a, b in rule:
            if x >= a and y >= b:
                if b == 0:
                    successor_outcomes.append(row[x - a])
                else:
                    successor_outcomes.append(previous_rows[y - b][x - a])
        row.append(all(not value for value in successor_outcomes))
    return tuple(row)


def row_bits(row: tuple[bool, ...]) -> str:
    return "".join("1" if value else "0" for value in row)


def generate_vertical_rows(rule: Rule, width: int):
    history_depth = max(b for _, b in rule)
    rows = []
    for y in range(history_depth):
        rows.append(compute_row(rule, width, y, rows))

    theoretical_state_bound = 1 << (width * history_depth)
    seen = {}
    y = history_depth
    while True:
        state = tuple(rows[y - history_depth:y]) if history_depth else ()
        if state in seen:
            period_start = seen[state]
            period = y - period_start
            break
        seen[state] = y
        rows.append(compute_row(rule, width, y, rows))
        y += 1
        if len(seen) > theoretical_state_bound:
            raise AssertionError("finite-state repetition bound was violated")

    if period_start > history_depth + theoretical_state_bound:
        raise AssertionError("period-start bound was violated")
    if not 1 <= period <= theoretical_state_bound:
        raise AssertionError("period bound was violated")
    return {
        "history_depth": history_depth,
        "period_start": period_start,
        "period": period,
        "prefix_rows": [row_bits(row) for row in rows[:period_start]],
        "period_rows": [row_bits(row) for row in rows[period_start:period_start + period]],
        "states_examined": len(seen),
        "theoretical_state_bound": theoretical_state_bound,
        "repetition_checks": len(seen) + 1,
    }


def vertical_linear_sets(certificate: dict):
    if certificate["empty_strip"]:
        return []
    width = certificate["width"]
    start = certificate["period_start"]
    period = certificate["period"]
    result = []
    for y, bits in enumerate(certificate["prefix_rows"]):
        for x in range(width):
            if bits[x] == "1":
                result.append({"base": [x, y], "periods": []})
    for r, bits in enumerate(certificate["period_rows"]):
        for x in range(width):
            if bits[x] == "1":
                result.append({"base": [x, start + r], "periods": [[0, period]]})
    return result


def make_certificate(source_rule: Rule, orientation: str):
    validate_rule(source_rule)
    if orientation == "vertical":
        generation_rule = source_rule
        width = max(a for a, _ in source_rule)
    elif orientation == "horizontal":
        generation_rule = transpose_rule(source_rule)
        width = max(b for _, b in source_rule)
    else:
        raise ValueError(orientation)

    certificate = {
        "orientation": orientation,
        "source_rule": rule_key(source_rule),
        "generation_rule": rule_key(generation_rule),
        "coordinate_convention": "generation coordinates; horizontal predicates swap x and y",
        "bit_order": "generation x = 0,...,width-1; bit 1 means P",
        "width": width,
        "empty_strip": width == 0,
    }
    if width == 0:
        certificate.update({
            "history_depth": max(b for _, b in generation_rule),
            "period_start": 0,
            "period": 1,
            "prefix_rows": [],
            "period_rows": [],
            "states_examined": 0,
            "theoretical_state_bound": 1,
            "repetition_checks": 0,
            "linear_sets": [],
        })
        return certificate

    certificate.update(generate_vertical_rows(generation_rule, width))
    sets = vertical_linear_sets(certificate)
    if orientation == "horizontal":
        sets = [
            {
                "base": [item["base"][1], item["base"][0]],
                "periods": [[p[1], p[0]] for p in item["periods"]],
            }
            for item in sets
        ]
    certificate["linear_sets"] = sets
    return certificate


def generation_contains(certificate: dict, x: int, y: int) -> bool:
    width = certificate["width"]
    if certificate["empty_strip"] or not (0 <= x < width and y >= 0):
        return False
    start = certificate["period_start"]
    period = certificate["period"]
    if y < start:
        return certificate["prefix_rows"][y][x] == "1"
    row = start + (y - start) % period
    return certificate["period_rows"][row - start][x] == "1"


def source_contains(certificate: dict, x: int, y: int) -> bool:
    if certificate["orientation"] == "vertical":
        return generation_contains(certificate, x, y)
    return generation_contains(certificate, y, x)


def linear_sets_contains(sets: list[dict], x: int, y: int) -> bool:
    for item in sets:
        bx, by = item["base"]
        if not item["periods"]:
            if (x, y) == (bx, by):
                return True
        else:
            (px, py), = item["periods"]
            dx, dy = x - bx, y - by
            if px == 0 and py > 0 and dx == 0 and dy >= 0 and dy % py == 0:
                return True
            if py == 0 and px > 0 and dy == 0 and dx >= 0 and dx % px == 0:
                return True
    return False


def source_linear_sets_contains(certificate: dict, x: int, y: int) -> bool:
    return linear_sets_contains(certificate["linear_sets"], x, y)


def brute_rectangle(rule: Rule, width: int, height: int):
    @functools.lru_cache(maxsize=None)
    def outcome(x: int, y: int) -> bool:
        successor_values = [
            outcome(x - a, y - b)
            for a, b in rule
            if x >= a and y >= b
        ]
        return all(not value for value in successor_values)

    return {(x, y): outcome(x, y) for x in range(width) for y in range(height)}


def rectangle_size(certificates: tuple[dict, dict]) -> int:
    reaches = [12]
    for certificate in certificates:
        if not certificate["empty_strip"]:
            reaches.append(certificate["period_start"] + 2 * certificate["period"] + 3)
    return max(reaches)


def candidate_generation_formula(certificate: dict, x, y):
    if certificate["empty_strip"]:
        return z3.BoolVal(False)
    width = certificate["width"]
    start = certificate["period_start"]
    period = certificate["period"]
    prefix_disjuncts = []
    for yy, bits in enumerate(certificate["prefix_rows"]):
        for xx in range(width):
            if bits[xx] == "1":
                prefix_disjuncts.append(z3.And(x == xx, y == yy))

    residue_disjuncts = []
    for r, bits in enumerate(certificate["period_rows"]):
        p_positions = [xx for xx in range(width) if bits[xx] == "1"]
        if p_positions:
            residue_disjuncts.append(z3.And(
                (y - start) % period == r,
                z3.Or(*[x == xx for xx in p_positions]),
            ))
    periodic_part = z3.And(y >= start, z3.Or(*residue_disjuncts)) if residue_disjuncts else z3.BoolVal(False)
    return z3.Or(z3.Or(*prefix_disjuncts) if prefix_disjuncts else z3.BoolVal(False), periodic_part)


def solve_query(name: str, formula, variables):
    solver = z3.Solver()
    solver.set(timeout=20000)
    solver.add(formula)
    result = solver.check()
    record = {"query": name, "result": str(result)}
    if result == z3.sat:
        model = solver.model()
        record["model"] = {
            str(variable): model.eval(variable, model_completion=True).as_long()
            for variable in sorted(variables, key=str)
        }
        record["interpretation"] = "COUNTEREXAMPLE_FOUND"
    elif result == z3.unsat:
        record["interpretation"] = "NO_COUNTEREXAMPLE"
    else:
        record["interpretation"] = "UNKNOWN_NOT_A_BOOLEAN_VERDICT"
        record["reason_unknown"] = solver.reason_unknown()
    return record


def global_vertical_strip_checks(certificate: dict):
    generation_rule = tuple(
        tuple(map(int, part.strip("()").split(",")))
        for part in certificate["generation_rule"].split(";")
    )
    x, y, u, v = z3.Ints("x y u v")
    variables = (x, y, u, v)
    domain = z3.And(x >= 0, x < certificate["width"], y >= 0)
    candidate = lambda a, b: candidate_generation_formula(certificate, a, b)
    legal = []
    to_candidate = []
    for a, b in generation_rule:
        legal.append(z3.And(x >= a, y >= b, u == x - a, v == y - b))
        to_candidate.append(z3.And(x >= a, y >= b, candidate(x - a, y - b)))
    query_a = z3.And(
        domain, candidate(x, y), z3.Or(*legal), candidate(u, v)
    )
    query_b = z3.And(
        domain, z3.Not(candidate(x, y)), z3.Not(z3.Or(*to_candidate))
    )
    return [
        solve_query("A_STRIP_P_TO_P_COUNTEREXAMPLE", query_a, variables),
        solve_query("B_STRIP_N_WITHOUT_P_COUNTEREXAMPLE", query_b, variables),
    ]


def refresh_mutant_linear_sets(certificate: dict):
    sets = vertical_linear_sets(certificate)
    certificate["linear_sets"] = sets
    return certificate


def flip_bit(bits: str, index: int) -> str:
    replacement = "0" if bits[index] == "1" else "1"
    return bits[:index] + replacement + bits[index + 1:]


def make_mutants(certificate_lookup: dict):
    coupled = "SMALL_07:vertical"
    # Locate the coupled rule by its mathematical key, not by relying on the label.
    coupled = next(
        key for key in certificate_lookup
        if key.endswith(":vertical")
        and certificate_lookup[key]["source_rule"] == "(0,1);(1,0);(1,1)"
    )
    asymmetric = next(
        key for key in certificate_lookup
        if key.endswith(":vertical")
        and certificate_lookup[key]["source_rule"] == "(1,2);(2,3);(3,1)"
    )
    specifications = []

    period_mutant = refresh_mutant_linear_sets(copy.deepcopy(certificate_lookup[coupled]))
    period_mutant["period_rows"][0] = flip_bit(period_mutant["period_rows"][0], 0)
    period_mutant = refresh_mutant_linear_sets(period_mutant)
    specifications.append(("COUPLED_PERIOD_BIT_FLIP", period_mutant))

    prefix_mutant = copy.deepcopy(certificate_lookup[coupled])
    if not prefix_mutant["prefix_rows"]:
        raise AssertionError("the coupled baseline was expected to have a nonempty prefix")
    prefix_mutant["prefix_rows"][0] = flip_bit(prefix_mutant["prefix_rows"][0], 0)
    prefix_mutant = refresh_mutant_linear_sets(prefix_mutant)
    specifications.append(("TERMINAL_PREFIX_BIT_FLIP", prefix_mutant))

    lsy_mutant = copy.deepcopy(certificate_lookup[asymmetric])
    lsy_mutant["period_rows"][0] = flip_bit(lsy_mutant["period_rows"][0], 0)
    lsy_mutant = refresh_mutant_linear_sets(lsy_mutant)
    specifications.append(("LSY_ASYMMETRIC_PERIOD_BIT_FLIP", lsy_mutant))
    return specifications


def main():
    if len(SMALL_RULES) != 56:
        raise AssertionError("small rule enumeration changed")

    jobs = [(f"SMALL_{index:02d}", rule) for index, rule in enumerate(SMALL_RULES)]
    jobs.extend(EXTRA_RULES.items())
    certificate_records = []
    certificate_lookup = {}
    rule_records = []
    certificate_position_comparisons = 0
    linear_set_position_comparisons = 0
    boundary_union_comparisons = 0
    interior_positions_checked = 0
    interior_successors_checked = 0
    global_query_count = 0
    empty_strip_count = 0

    for name, rule in jobs:
        vertical = make_certificate(rule, "vertical")
        horizontal = make_certificate(rule, "horizontal")
        vertical["certificate_id"] = f"{name}:vertical"
        horizontal["certificate_id"] = f"{name}:horizontal"
        certificates = (vertical, horizontal)
        size = rectangle_size(certificates)
        outcomes = brute_rectangle(rule, size, size)
        A = max(a for a, _ in rule)
        B = max(b for _, b in rule)

        for certificate in certificates:
            if certificate["orientation"] == "vertical":
                domain_positions = [(x, y) for x in range(A) for y in range(size)]
            else:
                domain_positions = [(x, y) for x in range(size) for y in range(B)]
            for x, y in domain_positions:
                row_value = source_contains(certificate, x, y)
                linear_value = source_linear_sets_contains(certificate, x, y)
                if row_value != outcomes[(x, y)] or linear_value != outcomes[(x, y)]:
                    raise AssertionError(
                        f"certificate mismatch: {name}, {certificate['orientation']}, {(x, y)}"
                    )
                certificate_position_comparisons += 1
                linear_set_position_comparisons += 1

        for x in range(size):
            for y in range(size):
                in_boundary = x < A or y < B
                if in_boundary:
                    boundary_value = source_contains(vertical, x, y) or source_contains(horizontal, x, y)
                    if boundary_value != outcomes[(x, y)]:
                        raise AssertionError(f"boundary union mismatch: {name}, {(x, y)}")
                    boundary_union_comparisons += 1
                    continue

                interior_positions_checked += 1
                candidate_options = []
                for a, b in rule:
                    if not (x >= a and y >= b):
                        raise AssertionError("not all moves were legal in the interior")
                    q = (x - a, y - b)
                    interior_successors_checked += 1
                    q_interior = q[0] >= A and q[1] >= B
                    if not q_interior and not (q[0] < A or q[1] < B):
                        raise AssertionError("interior successor escaped both regions")
                    q_value = outcomes[q] if q_interior else (
                        source_contains(vertical, *q) or source_contains(horizontal, *q)
                    )
                    candidate_options.append(q_value)
                if outcomes[(x, y)] != all(not value for value in candidate_options):
                    raise AssertionError(f"relative interior recurrence mismatch: {name}, {(x, y)}")

        for certificate in certificates:
            certificate["linear_set_count"] = len(certificate["linear_sets"])
            if certificate["empty_strip"]:
                empty_strip_count += 1
                certificate["global_checks"] = []
                certificate["certificate_verdict"] = "EMPTY_STRIP_NO_NONTRIVIAL_QUERY"
            else:
                checks = global_vertical_strip_checks(certificate)
                global_query_count += len(checks)
                certificate["global_checks"] = checks
                if any(check["result"] != "unsat" for check in checks):
                    raise AssertionError(f"true strip certificate failed: {certificate['certificate_id']}, {checks}")
                certificate["certificate_verdict"] = "GLOBAL_STRIP_A_AND_B_PASS"
            certificate_records.append(certificate)
            certificate_lookup[certificate["certificate_id"]] = certificate

        rule_records.append({
            "name": name,
            "rule": rule_key(rule),
            "A": A,
            "B": B,
            "rectangle": [size, size],
            "vertical_period_start": vertical["period_start"],
            "vertical_period": vertical["period"],
            "horizontal_period_start": horizontal["period_start"],
            "horizontal_period": horizontal["period"],
            "boundary_and_relative_interior_checks": "PASS",
        })

    mutant_records = []
    for mutant_name, certificate in make_mutants(certificate_lookup):
        checks = global_vertical_strip_checks(certificate)
        global_query_count += len(checks)
        if not any(check["result"] == "sat" for check in checks):
            raise AssertionError(f"mutant escaped both global checks: {mutant_name}, {checks}")
        mutant_records.append({
            "name": mutant_name,
            "source_certificate": certificate["source_rule"],
            "orientation": "vertical",
            "checks": checks,
            "verdict": "REJECTED_BY_AT_LEAST_ONE_GLOBAL_CONDITION",
        })

    all_checks = [
        check
        for certificate in certificate_records
        for check in certificate["global_checks"]
    ] + [check for record in mutant_records for check in record["checks"]]
    unknown_count = sum(check["result"] == "unknown" for check in all_checks)
    if unknown_count:
        raise AssertionError("the frozen baseline expected every global query to resolve")

    nonempty_certificates = [c for c in certificate_records if not c["empty_strip"]]
    return {
        "schema": "L3-A-2D3V-R2-EFFECTIVE-BOUNDARY-CERTIFICATES-V1",
        "status": "EFFECTIVE_BOUNDARY_CERTIFICATE_BASELINE_PASS",
        "general_semilinearity": "UNPROVED",
        "interior_semilinearity": "UNPROVED",
        "local_l3_awarded": False,
        "completed_local_l3_count": 8,
        "summary": {
            "small_rules": 56,
            "extra_coupled_and_degenerate_rules": len(EXTRA_RULES),
            "rules_checked": len(jobs),
            "strip_certificates_generated": len(certificate_records),
            "nonempty_strip_certificates": len(nonempty_certificates),
            "empty_strips_excluded_from_solver_credit": empty_strip_count,
            "certificate_position_comparisons": certificate_position_comparisons,
            "linear_set_position_comparisons": linear_set_position_comparisons,
            "boundary_union_comparisons": boundary_union_comparisons,
            "interior_positions_checked": interior_positions_checked,
            "interior_successors_checked": interior_successors_checked,
            "global_queries_including_mutants": global_query_count,
            "true_nonempty_certificates_globally_passed": len(nonempty_certificates),
            "mutants_rejected": len(mutant_records),
            "solver_unknown_count": unknown_count,
            "maximum_nonempty_period_start": max(c["period_start"] for c in nonempty_certificates),
            "maximum_nonempty_period": max(c["period"] for c in nonempty_certificates),
            "total_linear_sets": sum(c["linear_set_count"] for c in certificate_records),
        },
        "scope": {
            "proved_and_implemented": "effective exact semilinear certificates on the two axis strips",
            "relative_normal_form": "known semilinear boundary plus translation-invariant interior recurrence",
            "not_claimed": "an effective semilinear certificate on the whole plane",
        },
        "extra_rule_names": list(EXTRA_RULES),
        "mutants": mutant_records,
        "rules": rule_records,
        "certificates": certificate_records,
        "z3_version": z3.get_version_string(),
    }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    result = main()
    payload = (json.dumps(result, ensure_ascii=False, indent=2, sort_keys=True) + "\n").encode("utf-8")
    args.output.write_bytes(payload)
    print(json.dumps({
        "status": result["status"],
        "summary": result["summary"],
        "output_sha256": hashlib.sha256(payload).hexdigest(),
    }, ensure_ascii=False, indent=2, sort_keys=True))
