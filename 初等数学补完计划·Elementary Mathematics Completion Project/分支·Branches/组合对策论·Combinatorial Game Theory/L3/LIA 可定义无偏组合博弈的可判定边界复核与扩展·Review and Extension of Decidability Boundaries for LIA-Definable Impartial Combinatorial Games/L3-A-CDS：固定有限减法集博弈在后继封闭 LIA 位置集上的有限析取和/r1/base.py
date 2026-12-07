#!/usr/bin/env python3
"""Round 1 independent finite semantics baseline for L3-A-CDS.

This program supplies finite regression evidence and selected general Z3 checks
for successor closure. It does not prove the candidate theorems, decide the
full object theory, or award local L3.
"""

from __future__ import annotations

import argparse
import hashlib
import itertools
import json
from functools import lru_cache
from pathlib import Path
from typing import Iterable, Sequence

import z3

MAX_COMPONENT_N = 96
PRODUCT_BOX = 7
FINITE_CLOSURE_BOX = 9
EXHAUSTIVE_PATH_SUM = 5
SOLVER_TIMEOUT_MS = 10000

RULES = [
    (1,),
    (2,),
    (1, 2),
    (1, 3),
    (2, 4),
    (1, 2, 4),
]
ALL_SMALL_RULES = [
    tuple(s for s in range(1, 5) if mask & (1 << (s - 1)))
    for mask in range(1, 16)
]


def mex(values: Iterable[int]) -> int:
    forbidden = set(values)
    n = 0
    while n in forbidden:
        n += 1
    return n


def grundy_table(rule: Sequence[int], limit: int) -> list[int]:
    values: list[int] = []
    for n in range(limit + 1):
        values.append(mex(values[n - s] for s in rule if n >= s))
    return values


def rank_table(rule: Sequence[int], limit: int) -> list[int]:
    values: list[int] = []
    for n in range(limit + 1):
        successors = [1 + values[n - s] for s in rule if n >= s]
        values.append(max(successors, default=0))
    return values


def repeated_window_certificate(values: Sequence[int], width: int) -> dict:
    """Extract a finite repeated-window candidate, never a general proof."""
    seen: dict[tuple[int, ...], int] = {}
    for end in range(width - 1, len(values)):
        start = end - width + 1
        window = tuple(values[start : end + 1])
        if window in seen:
            previous = seen[window]
            period = start - previous
            if period > 0:
                return {
                    "N": previous,
                    "p": period,
                    "observed_through": len(values) - 1,
                    "window_width": width,
                }
        seen[window] = start
    raise ValueError("No repeated window in the finite table")


def periodic_evaluation(values: Sequence[int], cert: dict, n: int) -> int:
    n0, period = cert["N"], cert["p"]
    if n < n0:
        return values[n]
    return values[n0 + (n - n0) % period]


@lru_cache(maxsize=None)
def one_dimensional_path_lengths(rule: tuple[int, ...], n: int) -> tuple[int, ...]:
    successors = [n - s for s in rule if n >= s]
    if not successors:
        return (0,)
    lengths: list[int] = []
    for y in successors:
        lengths.extend(1 + value for value in one_dimensional_path_lengths(rule, y))
    return tuple(lengths)


def constraint_eval(constraint: dict, position: Sequence[int]) -> bool:
    kind = constraint["kind"]
    if kind == "true":
        return True
    if kind == "false":
        return False
    if kind == "sum_le":
        return sum(position) <= constraint["k"]
    if kind == "box":
        return all(x <= constraint["k"] for x in position)
    if kind == "sum_even":
        return sum(position) % 2 == 0
    if kind == "first_even_sum_le":
        return position[0] % 2 == 0 and sum(position) <= constraint["k"]
    if kind == "zero":
        return all(x == 0 for x in position)
    if kind == "singleton":
        return tuple(position) == tuple(constraint["point"])
    if kind == "diagonal":
        return len(position) == 2 and position[0] == position[1]
    raise ValueError(f"Unknown constraint: {kind}")


def constraint_z3(constraint: dict, variables: Sequence[z3.ArithRef]) -> z3.BoolRef:
    kind = constraint["kind"]
    if kind == "true":
        return z3.BoolVal(True)
    if kind == "false":
        return z3.BoolVal(False)
    if kind == "sum_le":
        return z3.Sum(list(variables)) <= constraint["k"]
    if kind == "box":
        return z3.And([x <= constraint["k"] for x in variables])
    if kind == "sum_even":
        return z3.Sum(list(variables)) % 2 == 0
    if kind == "first_even_sum_le":
        return z3.And(
            variables[0] % 2 == 0,
            z3.Sum(list(variables)) <= constraint["k"],
        )
    if kind == "zero":
        return z3.And([x == 0 for x in variables])
    if kind == "singleton":
        return z3.And([x == k for x, k in zip(variables, constraint["point"])])
    if kind == "diagonal":
        return z3.And(len(variables) == 2, variables[0] == variables[1])
    raise ValueError(f"Unknown constraint: {kind}")


def successors(
    position: Sequence[int], rules: Sequence[Sequence[int]], constraint: dict
) -> list[tuple[int, ...]]:
    result: list[tuple[int, ...]] = []
    for i, rule in enumerate(rules):
        for s in rule:
            if position[i] >= s:
                candidate = list(position)
                candidate[i] -= s
                target = tuple(candidate)
                if constraint_eval(constraint, target):
                    result.append(target)
    return result


def xor_values(values: Iterable[int]) -> int:
    result = 0
    for value in values:
        result ^= value
    return result


def run_component_checks() -> tuple[dict, dict[tuple[int, ...], list[int]], list[str]]:
    failures: list[str] = []
    tables: dict[tuple[int, ...], list[int]] = {}
    certificates: list[dict] = []
    periodic_mismatches = 0
    rank_mismatches = 0
    path_positions = 0
    complete_plays = 0
    path_mismatches = 0

    for rule in ALL_SMALL_RULES:
        values = grundy_table(rule, MAX_COMPONENT_N)
        tables[rule] = values
        cert = repeated_window_certificate(values, max(rule))
        for n in range(MAX_COMPONENT_N + 1):
            if periodic_evaluation(values, cert, n) != values[n]:
                periodic_mismatches += 1
                failures.append(f"Periodic evaluation mismatch: {rule=}, {n=}")

        ranks = rank_table(rule, MAX_COMPONENT_N)
        for n, actual in enumerate(ranks):
            expected = n // min(rule)
            if actual != expected:
                rank_mismatches += 1
                failures.append(f"Rank DP mismatch: {rule=}, {n=}, {actual=}, {expected=}")

        local_path_positions = 0
        local_complete_plays = 0
        for n in range(10):
            lengths = one_dimensional_path_lengths(rule, n)
            path_positions += 1
            local_path_positions += 1
            complete_plays += len(lengths)
            local_complete_plays += len(lengths)
            if max(lengths) != n // min(rule):
                path_mismatches += 1
                failures.append(f"Exhaustive path rank mismatch: {rule=}, {n=}")

        certificates.append(
            {
                "S": list(rule),
                **cert,
                "max_grundy_observed": max(values),
                "finite_periodic_evaluation_points": MAX_COMPONENT_N + 1,
                "rank_dp_points": MAX_COMPONENT_N + 1,
                "exhaustive_path_positions": local_path_positions,
                "exhaustive_complete_plays": local_complete_plays,
            }
        )

    report = {
        "rulesets": len(ALL_SMALL_RULES),
        "component_limit": MAX_COMPONENT_N,
        "finite_repeated_window_candidates": len(certificates),
        "periodic_evaluation_mismatches": periodic_mismatches,
        "rank_dp_mismatches": rank_mismatches,
        "exhaustive_path_positions": path_positions,
        "exhaustive_complete_plays": complete_plays,
        "exhaustive_path_rank_mismatches": path_mismatches,
        "certificates": certificates,
        "evidence_limit": "Repeated windows and all comparisons are finite observations, not general periodicity or rank proofs.",
    }
    return report, tables, failures


def build_instances() -> list[dict]:
    instances: list[dict] = []

    def add(rules: Sequence[Sequence[int]], constraint: dict, path_check: bool = False) -> None:
        rules_tuple = tuple(tuple(rule) for rule in rules)
        instances.append(
            {
                "id": f"I{len(instances) + 1:03d}",
                "rules": rules_tuple,
                "constraint": dict(constraint),
                "path_check": path_check,
            }
        )

    families: list[tuple[tuple[int, ...], ...]] = []
    families.extend((rule,) for rule in RULES)
    families.extend(itertools.product(RULES, repeat=2))
    families.extend(
        [
            ((1,), (2,), (1, 2)),
            ((1, 2), (1, 3), (2, 4)),
            ((2,), (2, 4), (2,)),
            ((1, 2, 4), (1,), (1, 3)),
        ]
    )
    for index, family in enumerate(families):
        add(family, {"kind": "true"}, path_check=(len(family) <= 2 and index < 20))

    two_pile = list(itertools.product(RULES, repeat=2))
    for family in two_pile[:12]:
        add(family, {"kind": "sum_le", "k": 4}, path_check=True)
    for family in two_pile[12:20]:
        add(family, {"kind": "box", "k": 3}, path_check=True)

    even_rules = [(2,), (2, 4)]
    for family in itertools.product(even_rules, repeat=2):
        add(family, {"kind": "sum_even"}, path_check=True)
    add(((2,), (2, 4), (2,)), {"kind": "sum_even"})

    for first in even_rules:
        for second in RULES:
            add((first, second), {"kind": "first_even_sum_le", "k": 6}, path_check=True)

    add(((1,), (1, 2)), {"kind": "zero"}, path_check=True)
    add(((2,), (2, 4)), {"kind": "zero"}, path_check=True)
    return instances


def finite_closure_scan(rules: Sequence[Sequence[int]], constraint: dict) -> dict:
    tested_positions = 0
    tested_moves = 0
    violations: list[dict] = []
    m = len(rules)
    for position in itertools.product(range(FINITE_CLOSURE_BOX + 1), repeat=m):
        if not constraint_eval(constraint, position):
            continue
        tested_positions += 1
        for i, rule in enumerate(rules):
            for s in rule:
                if position[i] >= s:
                    target = list(position)
                    target[i] -= s
                    tested_moves += 1
                    if not constraint_eval(constraint, target):
                        violations.append(
                            {
                                "position": list(position),
                                "component": i,
                                "subtraction": s,
                                "target": target,
                            }
                        )
    return {
        "tested_positions": tested_positions,
        "tested_moves": tested_moves,
        "violations": violations,
    }


def exhaustive_product_path_stats(
    position: tuple[int, ...], rules: Sequence[Sequence[int]], constraint: dict
) -> tuple[int, int]:
    options = successors(position, rules, constraint)
    if not options:
        return 1, 0
    play_count = 0
    maximum_length = 0
    for target in options:
        child_count, child_length = exhaustive_product_path_stats(target, rules, constraint)
        play_count += child_count
        maximum_length = max(maximum_length, 1 + child_length)
    return play_count, maximum_length


def run_product_checks(
    tables: dict[tuple[int, ...], list[int]],
) -> tuple[dict, list[str]]:
    failures: list[str] = []
    instances = build_instances()
    total_positions = 0
    total_edges = 0
    total_closure_positions = 0
    total_closure_moves = 0
    path_positions = 0
    complete_plays = 0
    mismatch_counts = {
        "grundy_xor": 0,
        "rank_formula": 0,
        "winning_recursion_vs_xor": 0,
        "winning_move_semantics": 0,
        "exhaustive_path_rank": 0,
        "finite_closure": 0,
    }
    per_constraint: dict[str, dict] = {}

    for instance in instances:
        rules = instance["rules"]
        constraint = instance["constraint"]
        m = len(rules)
        kind = constraint["kind"]
        bucket = per_constraint.setdefault(
            kind,
            {"instances": 0, "positions": 0, "edges": 0, "path_positions": 0},
        )
        bucket["instances"] += 1

        closure = finite_closure_scan(rules, constraint)
        total_closure_positions += closure["tested_positions"]
        total_closure_moves += closure["tested_moves"]
        if closure["violations"]:
            mismatch_counts["finite_closure"] += len(closure["violations"])
            failures.append(
                f"Finite closure failure in valid instance {instance['id']}: "
                f"{closure['violations'][0]}"
            )

        @lru_cache(maxsize=None)
        def direct_grundy(position: tuple[int, ...]) -> int:
            return mex(direct_grundy(y) for y in successors(position, rules, constraint))

        @lru_cache(maxsize=None)
        def direct_rank(position: tuple[int, ...]) -> int:
            return max(
                (1 + direct_rank(y) for y in successors(position, rules, constraint)),
                default=0,
            )

        @lru_cache(maxsize=None)
        def direct_win(position: tuple[int, ...]) -> bool:
            return any(not direct_win(y) for y in successors(position, rules, constraint))

        positions = [
            x
            for x in itertools.product(range(PRODUCT_BOX + 1), repeat=m)
            if constraint_eval(constraint, x)
        ]
        for position in positions:
            total_positions += 1
            bucket["positions"] += 1
            options = successors(position, rules, constraint)
            total_edges += len(options)
            bucket["edges"] += len(options)

            component_values = [tables[rule][position[i]] for i, rule in enumerate(rules)]
            expected_grundy = xor_values(component_values)
            expected_rank = sum(position[i] // min(rule) for i, rule in enumerate(rules))
            actual_grundy = direct_grundy(position)
            actual_rank = direct_rank(position)
            actual_win = direct_win(position)

            if actual_grundy != expected_grundy:
                mismatch_counts["grundy_xor"] += 1
                failures.append(f"Product XOR mismatch: {instance['id']}, {position}")
            if actual_rank != expected_rank:
                mismatch_counts["rank_formula"] += 1
                failures.append(f"Product rank mismatch: {instance['id']}, {position}")
            if actual_win != (expected_grundy != 0):
                mismatch_counts["winning_recursion_vs_xor"] += 1
                failures.append(f"Product winning mismatch: {instance['id']}, {position}")

            for target in options:
                semantic_winning_move = actual_win and not direct_win(target)
                grundy_winning_move = actual_grundy != 0 and direct_grundy(target) == 0
                xor_winning_move = expected_grundy != 0 and xor_values(
                    [tables[rule][target[i]] for i, rule in enumerate(rules)]
                ) == 0
                if not (
                    semantic_winning_move == grundy_winning_move == xor_winning_move
                ):
                    mismatch_counts["winning_move_semantics"] += 1
                    failures.append(
                        f"Winning move mismatch: {instance['id']}, {position}, {target}"
                    )

            if instance["path_check"] and sum(position) <= EXHAUSTIVE_PATH_SUM:
                play_count, path_rank = exhaustive_product_path_stats(
                    position, rules, constraint
                )
                path_positions += 1
                bucket["path_positions"] += 1
                complete_plays += play_count
                if path_rank != actual_rank:
                    mismatch_counts["exhaustive_path_rank"] += 1
                    failures.append(f"Product path rank mismatch: {instance['id']}, {position}")

    report = {
        "instances": len(instances),
        "positions": total_positions,
        "edges": total_edges,
        "finite_closure_box": FINITE_CLOSURE_BOX,
        "finite_closure_positions": total_closure_positions,
        "finite_closure_moves": total_closure_moves,
        "product_box": PRODUCT_BOX,
        "exhaustive_path_sum_limit": EXHAUSTIVE_PATH_SUM,
        "exhaustive_path_positions": path_positions,
        "exhaustive_complete_plays": complete_plays,
        "mismatch_counts": mismatch_counts,
        "per_constraint": per_constraint,
        "evidence_limit": "Direct recursive product semantics is exact on each tested finite starting box; it is not a general proof for all inputs.",
    }
    return report, failures


def z3_nonempty_and_closure(
    rules: Sequence[Sequence[int]], constraint: dict
) -> dict:
    m = len(rules)
    variables = [z3.Int(f"x_{j}") for j in range(m)]
    nonnegative = z3.And([x >= 0 for x in variables])
    position_formula = constraint_z3(constraint, variables)

    nonempty_solver = z3.Solver()
    nonempty_solver.set("timeout", SOLVER_TIMEOUT_MS)
    nonempty_solver.add(nonnegative, position_formula)
    nonempty_status = str(nonempty_solver.check())

    closure_statuses: list[dict] = []
    for i, rule in enumerate(rules):
        for s in rule:
            target = list(variables)
            target[i] = variables[i] - s
            bad_solver = z3.Solver()
            bad_solver.set("timeout", SOLVER_TIMEOUT_MS)
            bad_solver.add(
                nonnegative,
                position_formula,
                variables[i] >= s,
                z3.Not(constraint_z3(constraint, target)),
            )
            status = str(bad_solver.check())
            closure_statuses.append(
                {"component": i, "subtraction": s, "violation_query": status}
            )
    return {
        "rules": [list(rule) for rule in rules],
        "constraint": constraint,
        "nonempty_query": nonempty_status,
        "closure_checks": closure_statuses,
    }


def run_z3_checks() -> tuple[dict, list[str]]:
    failures: list[str] = []
    valid_representatives = [
        (((1, 2),), {"kind": "true"}),
        (((1,), (1, 2)), {"kind": "true"}),
        (((2,), (2, 4), (2,)), {"kind": "true"}),
        (((1,), (1, 2)), {"kind": "sum_le", "k": 4}),
        (((1, 2), (1, 3)), {"kind": "box", "k": 3}),
        (((2,), (2, 4)), {"kind": "sum_even"}),
        (((2,), (1, 3)), {"kind": "first_even_sum_le", "k": 6}),
        (((1,), (1, 2)), {"kind": "zero"}),
    ]
    valid_reports: list[dict] = []
    for rules, constraint in valid_representatives:
        report = z3_nonempty_and_closure(rules, constraint)
        valid_reports.append(report)
        if report["nonempty_query"] != "sat":
            failures.append(f"Unexpected nonempty status for valid representative: {report}")
        if any(c["violation_query"] != "unsat" for c in report["closure_checks"]):
            failures.append(f"Unexpected closure status for valid representative: {report}")

    singleton = {"kind": "singleton", "point": [1, 0]}
    diagonal = {"kind": "diagonal"}
    empty = {"kind": "false"}
    singleton_report = z3_nonempty_and_closure(((1,), (1,)), singleton)
    diagonal_report = z3_nonempty_and_closure(((1,), (1,)), diagonal)
    empty_report = z3_nonempty_and_closure(((1,), (1,)), empty)

    for report in (singleton_report, diagonal_report):
        if report["nonempty_query"] != "sat" or not any(
            c["violation_query"] == "sat" for c in report["closure_checks"]
        ):
            failures.append(f"Invalid constraint was not witnessed as expected: {report}")
    if empty_report["nonempty_query"] != "unsat":
        failures.append(f"Empty constraint was not witnessed as empty: {empty_report}")

    all_reports = valid_reports + [singleton_report, diagonal_report, empty_report]
    unknown_queries: list[dict] = []
    for report in all_reports:
        if report["nonempty_query"] not in ("sat", "unsat"):
            unknown_queries.append({"kind": "nonempty", "report": report})
        for check in report["closure_checks"]:
            if check["violation_query"] not in ("sat", "unsat"):
                unknown_queries.append({"kind": "closure", "report": report, "check": check})
    if unknown_queries:
        failures.append("Z3 returned an indeterminate status; no Boolean conversion was made")

    report = {
        "solver": "Z3",
        "version": z3.get_version_string(),
        "timeout_ms_per_query": SOLVER_TIMEOUT_MS,
        "valid_representatives": valid_reports,
        "invalid_nonempty_not_closed": singleton_report,
        "invalid_diagonal_not_closed": diagonal_report,
        "invalid_empty": empty_report,
        "unknown_queries": unknown_queries,
        "scope": "Selected general closure and nonempty checks only; not the future unified input checker.",
    }
    return report, failures


def build_counterexamples(tables: dict[tuple[int, ...], list[int]]) -> dict:
    rules = ((1,), (1,))
    singleton = {"kind": "singleton", "point": [1, 0]}
    source = (1, 0)
    restricted_options = successors(source, rules, singleton)

    @lru_cache(maxsize=None)
    def restricted_grundy_at(position: tuple[int, ...]) -> int:
        return mex(restricted_grundy_at(y) for y in successors(position, rules, singleton))

    @lru_cache(maxsize=None)
    def restricted_rank_at(position: tuple[int, ...]) -> int:
        return max(
            (1 + restricted_rank_at(y) for y in successors(position, rules, singleton)),
            default=0,
        )

    restricted_grundy = restricted_grundy_at(source)
    restricted_rank = restricted_rank_at(source)
    candidate_grundy = tables[(1,)][1] ^ tables[(1,)][0]
    candidate_rank = 1 // 1 + 0 // 1
    closure_witness = finite_closure_scan(rules, singleton)["violations"][0]

    def coupled_successors(position: tuple[int, int]) -> list[tuple[int, int]]:
        if position[0] >= 1 and position[1] >= 1:
            return [(position[0] - 1, position[1] - 1)]
        return []

    @lru_cache(maxsize=None)
    def coupled_grundy(position: tuple[int, int]) -> int:
        return mex(coupled_grundy(y) for y in coupled_successors(position))

    @lru_cache(maxsize=None)
    def coupled_rank(position: tuple[int, int]) -> int:
        return max((1 + coupled_rank(y) for y in coupled_successors(position)), default=0)

    coupled_records: list[dict] = []
    for position in ((1, 0), (1, 1)):
        xor_candidate = tables[(1,)][position[0]] ^ tables[(1,)][position[1]]
        rank_candidate = position[0] + position[1]
        coupled_records.append(
            {
                "position": list(position),
                "coupled_grundy": coupled_grundy(position),
                "xor_candidate": xor_candidate,
                "coupled_rank": coupled_rank(position),
                "rank_candidate": rank_candidate,
                "xor_mismatch": coupled_grundy(position) != xor_candidate,
                "rank_mismatch": coupled_rank(position) != rank_candidate,
            }
        )

    return {
        "non_successor_closed_stay_in_C_alternative_semantics": {
            "rules": [[1], [1]],
            "C": "x_0=1 and x_1=0",
            "source": list(source),
            "closure_witness": closure_witness,
            "stay_in_C_successors": [list(x) for x in restricted_options],
            "stay_in_C_grundy": restricted_grundy,
            "xor_candidate": candidate_grundy,
            "stay_in_C_rank": restricted_rank,
            "rank_candidate": candidate_rank,
            "conclusion": "Deleting out-of-C successors changes both mex and longest play; this alternative semantics is rejected by the target input contract.",
        },
        "out_of_scope_coupled_move": {
            "move_vectors": [[1, 1]],
            "component_rules": [[1], [1]],
            "records": coupled_records,
            "conclusion": "A simultaneous two-coordinate subtraction is not a disjunctive sum of the two one-coordinate games.",
        },
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()

    component_report, tables, component_failures = run_component_checks()
    product_report, product_failures = run_product_checks(tables)
    z3_report, z3_failures = run_z3_checks()
    counterexamples = build_counterexamples(tables)
    failures = component_failures + product_failures + z3_failures

    source_bytes = Path(__file__).read_bytes()
    report = {
        "schema": "L3-A-CDS-R1-FINITE-SEMANTICS-v1",
        "date": "2026-12-07",
        "status": "R1_FINITE_SEMANTIC_BASELINE_PASS" if not failures else "R1_BASELINE_FAIL",
        "evidence_level": "FINITE_COMPUTED_PLUS_SELECTED_GENERAL_Z3_CLOSURE_CHECKS",
        "candidate_theorems_proved": False,
        "general_decision_procedure_implemented": False,
        "local_L3_awarded": False,
        "completed_local_L3_count_unchanged": 7,
        "implementation_sha256": hashlib.sha256(source_bytes).hexdigest(),
        "component_checks": component_report,
        "product_checks": product_report,
        "z3_checks": z3_report,
        "preserved_counterexamples": counterexamples,
        "failures": failures,
        "scope_limits": [
            "No finite test count is used as a general theorem proof.",
            "No full first-order sentence translator or Presburger decision procedure is implemented in Round 1.",
            "Non-successor-closed inputs are invalid for the target theory, not silently assigned stay-in-C semantics.",
            "Coupled vector moves, negative coordinates, loopy play, partizan play and misere play are outside scope.",
            "No priority, publication, complexity or general multidimensional subtraction-game claim is made."
        ],
    }
    payload = json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(payload, encoding="utf-8")
    print(
        json.dumps(
            {
                "status": report["status"],
                "component_rulesets": component_report["rulesets"],
                "product_instances": product_report["instances"],
                "product_positions": product_report["positions"],
                "product_edges": product_report["edges"],
                "product_mismatches": product_report["mismatch_counts"],
                "z3_unknown_queries": len(z3_report["unknown_queries"]),
                "failures": len(failures),
                "output": str(args.output),
            },
            ensure_ascii=False,
            sort_keys=True,
        )
    )
    return 0 if not failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
