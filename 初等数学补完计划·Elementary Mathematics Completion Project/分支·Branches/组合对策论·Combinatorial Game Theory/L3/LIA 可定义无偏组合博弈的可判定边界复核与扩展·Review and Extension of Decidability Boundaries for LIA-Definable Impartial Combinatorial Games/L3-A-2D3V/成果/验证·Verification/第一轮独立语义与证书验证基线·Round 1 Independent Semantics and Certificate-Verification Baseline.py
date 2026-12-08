#!/usr/bin/env python3
"""L3-A-2D3V Round 1 independent semantics and certificate baseline.

Two independent finite semantics are compared on all 56 small rules.  Z3 is
used only for separately labelled global candidate-certificate queries; its
unknown state is never converted to a Boolean verdict.
"""

import argparse
import collections
import hashlib
import itertools
import json
from pathlib import Path

import z3

LIMIT = 32
VECTORS = tuple(v for v in itertools.product(range(3), repeat=2) if v != (0, 0))
RULES = tuple(itertools.combinations(VECTORS, 3))
Position = tuple[int, int]
Rule = tuple[Position, Position, Position]


def validate_rule(rule: Rule) -> None:
    if len(rule) != 3 or len(set(rule)) != 3:
        raise ValueError(f"rule must contain three distinct vectors: {rule!r}")
    for vector in rule:
        if len(vector) != 2 or any(type(c) is not int for c in vector):
            raise ValueError(f"vectors must be integer pairs: {rule!r}")
        if vector == (0, 0) or any(c < 0 for c in vector):
            raise ValueError(f"vectors must be nonzero and nonnegative: {rule!r}")


def successors(rule: Rule, position: Position) -> tuple[Position, ...]:
    x, y = position
    return tuple(
        (x - a, y - b)
        for a, b in rule
        if x >= a and y >= b
    )


def rule_key(rule: Rule) -> str:
    return ";".join(f"({a},{b})" for a, b in rule)


def outcome_digest(outcomes: dict[Position, bool], limit: int = LIMIT) -> str:
    bits = "".join(
        "1" if outcomes[(x, y)] else "0"
        for x in range(limit)
        for y in range(limit)
    )
    return hashlib.sha256(bits.encode("ascii")).hexdigest()


def sum_layer_semantics(rule: Rule, limit: int = LIMIT) -> dict[Position, bool]:
    """Implementation A: direct dynamic programming on x+y layers."""
    validate_rule(rule)
    outcomes: dict[Position, bool] = {}
    for total in range(2 * limit - 1):
        for x in range(max(0, total - limit + 1), min(limit - 1, total) + 1):
            y = total - x
            position = (x, y)
            # True means P; false means N.
            outcomes[position] = all(
                not outcomes[successor]
                for successor in successors(rule, position)
            )
    return outcomes


def explicit_dag_semantics(rule: Rule, limit: int = LIMIT) -> dict[Position, bool]:
    """Implementation B: build an explicit DAG and Kahn-sort from terminals."""
    validate_rule(rule)
    nodes = [(x, y) for x in range(limit) for y in range(limit)]
    forward = {position: successors(rule, position) for position in nodes}
    backward: dict[Position, list[Position]] = {position: [] for position in nodes}
    remaining = {}
    for position in nodes:
        remaining[position] = len(forward[position])
        for successor in forward[position]:
            backward[successor].append(position)

    ready = collections.deque(position for position in nodes if remaining[position] == 0)
    outcomes: dict[Position, bool] = {}
    while ready:
        position = ready.popleft()
        if any(successor not in outcomes for successor in forward[position]):
            raise AssertionError(f"topological order violation at {position}")
        outcomes[position] = all(
            not outcomes[successor] for successor in forward[position]
        )
        for predecessor in backward[position]:
            remaining[predecessor] -= 1
            if remaining[predecessor] == 0:
                ready.append(predecessor)
    if len(outcomes) != len(nodes):
        raise AssertionError("explicit reachable graph was not processed as a finite DAG")
    return outcomes


def audit_local_semantics(rule: Rule, outcomes: dict[Position, bool], limit: int = LIMIT):
    legal_count = 0
    winning_count = 0
    for x in range(limit):
        for y in range(limit):
            position = (x, y)
            moves = successors(rule, position)
            legal_count += len(moves)
            winning = [q for q in moves if outcomes[q]]
            if outcomes[position]:
                if winning:
                    raise AssertionError(f"P-to-P counterexample: {rule}, {position}, {winning}")
            else:
                if not winning:
                    raise AssertionError(f"N-without-P-successor: {rule}, {position}")
            for successor in moves:
                actual_winning_edge = not outcomes[position] and outcomes[successor]
                expected_winning_edge = successor in winning and not outcomes[position]
                if actual_winning_edge != expected_winning_edge:
                    raise AssertionError("winning-transition mismatch")
                winning_count += int(actual_winning_edge)
    return legal_count, winning_count


def grundy_1d(subtractions: tuple[int, ...], length: int = LIMIT) -> tuple[int, ...]:
    values = []
    for n in range(length):
        reachable = {values[n - s] for s in subtractions if n >= s}
        value = 0
        while value in reachable:
            value += 1
        values.append(value)
    return tuple(values)


def axis_moves(rule: Rule):
    x_moves = tuple(sorted(a for a, b in rule if b == 0))
    y_moves = tuple(sorted(b for a, b in rule if a == 0))
    if len(x_moves) + len(y_moves) != 3 or not x_moves or not y_moves:
        return None
    return x_moves, y_moves


def z3_grundy_1d(term, subtractions: tuple[int, ...]):
    if subtractions == (1,):
        return term % 2
    if subtractions == (2,):
        return (term / 2) % 2
    if subtractions == (1, 2):
        return term % 3
    raise ValueError(f"no frozen candidate formula for {subtractions!r}")


def solve_counterexample_query(name: str, formula, variables) -> dict:
    solver = z3.Solver()
    solver.set(timeout=30000)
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


def global_certificate_checks(rule: Rule, x_moves: tuple[int, ...], y_moves: tuple[int, ...]):
    x, y, u, v = z3.Ints("x y u v")
    variables = (x, y, u, v)

    def candidate(a, b):
        return z3_grundy_1d(a, x_moves) == z3_grundy_1d(b, y_moves)

    legal_disjuncts = []
    winning_disjuncts = []
    for a, b in rule:
        legal_disjuncts.append(z3.And(x >= a, y >= b, u == x - a, v == y - b))
        winning_disjuncts.append(z3.And(x >= a, y >= b, candidate(x - a, y - b)))

    # A counterexample to global condition A: candidate P -> candidate P.
    query_a = z3.And(
        x >= 0, y >= 0, candidate(x, y),
        z3.Or(*legal_disjuncts), candidate(u, v),
    )
    # A counterexample to global condition B: outside candidate, no move into it.
    query_b = z3.And(
        x >= 0, y >= 0, z3.Not(candidate(x, y)),
        z3.Not(z3.Or(*winning_disjuncts)),
    )
    return [
        solve_counterexample_query("A_P_TO_P_COUNTEREXAMPLE", query_a, variables),
        solve_counterexample_query("B_N_WITHOUT_P_COUNTEREXAMPLE", query_b, variables),
    ]


def main() -> dict:
    if len(VECTORS) != 8 or len(RULES) != 56:
        raise AssertionError("small-rule enumeration must contain exactly 56 rules")

    invalid_rules = [
        ((0, 0), (0, 1), (1, 0)),
        ((1, 0), (1, 0), (0, 1)),
        ((-1, 0), (0, 1), (1, 1)),
        ((1, 0), (0, 1)),
    ]
    rejected_invalid_rules = 0
    for invalid in invalid_rules:
        try:
            validate_rule(invalid)
        except ValueError:
            rejected_invalid_rules += 1
    if rejected_invalid_rules != len(invalid_rules):
        raise AssertionError("invalid-input rejection failed")

    rule_records = []
    total_positions = 0
    total_legal_transitions = 0
    total_winning_transitions = 0
    axis_records = []

    for rule in RULES:
        semantics_a = sum_layer_semantics(rule)
        semantics_b = explicit_dag_semantics(rule)
        if semantics_a != semantics_b:
            differences = [p for p in semantics_a if semantics_a[p] != semantics_b.get(p)]
            raise AssertionError(f"independent semantics differ: {rule}, {differences[:8]}")
        legal_count, winning_count = audit_local_semantics(rule, semantics_a)
        total_positions += LIMIT * LIMIT
        total_legal_transitions += legal_count
        total_winning_transitions += winning_count
        record = {
            "rule": rule_key(rule),
            "p_positions_in_rectangle": sum(semantics_a.values()),
            "outcome_sha256": outcome_digest(semantics_a),
            "legal_transitions_checked": legal_count,
            "winning_transitions_checked": winning_count,
            "independent_semantics_identical": True,
        }
        rule_records.append(record)

        moves = axis_moves(rule)
        if moves is not None:
            x_moves, y_moves = moves
            gx = grundy_1d(x_moves)
            gy = grundy_1d(y_moves)
            mismatches = []
            for x in range(LIMIT):
                for y in range(LIMIT):
                    xor_prediction = (gx[x] ^ gy[y]) == 0
                    if semantics_a[(x, y)] != xor_prediction:
                        mismatches.append((x, y))
            if mismatches:
                raise AssertionError(f"pure-axis XOR mismatch: {rule}, {mismatches[:8]}")
            axis_records.append({
                "rule": rule_key(rule),
                "x_subtractions": x_moves,
                "y_subtractions": y_moves,
                "xor_positions_checked": LIMIT * LIMIT,
                "xor_mismatches": 0,
            })

    if len(axis_records) != 4:
        raise AssertionError("the small enumeration must contain four pure-axis rules")

    coupled_rule: Rule = ((0, 1), (1, 0), (1, 1))
    coupled_outcomes = sum_layer_semantics(coupled_rule)
    xor_prediction_at_11 = ((1 % 2) ^ (1 % 2)) == 0
    if not xor_prediction_at_11 or coupled_outcomes[(1, 1)]:
        raise AssertionError("frozen coupled-move XOR counterexample did not reproduce")
    if (0, 0) not in successors(coupled_rule, (1, 1)) or not coupled_outcomes[(0, 0)]:
        raise AssertionError("the diagonal winning move to the terminal P-position is missing")
    coupled_counterexample = {
        "rule": rule_key(coupled_rule),
        "position": [1, 1],
        "component_grundy_model": "each coordinate independently uses subtraction set {1}",
        "xor_prediction": "P",
        "actual_outcome": "N",
        "witness_move": [1, 1],
        "witness_successor": [0, 0],
        "successor_actual_outcome": "P",
        "conclusion": "CDS-style component XOR does not extend to coupled moves",
    }

    certificate_records = []
    for rule in RULES:
        moves = axis_moves(rule)
        if moves is None:
            continue
        x_moves, y_moves = moves
        checks = global_certificate_checks(rule, x_moves, y_moves)
        if any(check["result"] != "unsat" for check in checks):
            raise AssertionError(f"known pure-axis global certificate failed: {rule}, {checks}")
        certificate_records.append({
            "rule": rule_key(rule),
            "candidate": "G_%s(x) = G_%s(y)" % (x_moves, y_moves),
            "checks": checks,
            "certificate_verdict": "GLOBAL_A_AND_B_PASS",
        })

    mutant_rule = coupled_rule
    mutant_checks = global_certificate_checks(mutant_rule, (1,), (1,))
    if mutant_checks[0]["result"] != "sat":
        raise AssertionError("certificate checker failed to detect the P-to-P mutant")
    if mutant_checks[1]["result"] != "unsat":
        raise AssertionError("unexpected result for the mutant condition-B query")
    mutant_record = {
        "rule": rule_key(mutant_rule),
        "candidate": "x mod 2 = y mod 2",
        "checks": mutant_checks,
        "certificate_verdict": "REJECTED_BY_GLOBAL_CONDITION_A",
        "expected_witness_position": [1, 1],
    }

    unknown_count = sum(
        check["result"] == "unknown"
        for record in certificate_records + [mutant_record]
        for check in record["checks"]
    )
    if unknown_count:
        raise AssertionError("this frozen baseline expected all certificate queries to resolve")

    return {
        "schema": "L3-A-2D3V-R1-SEMANTICS-CERTIFICATE-BASELINE-V1",
        "status": "FINITE_SEMANTIC_BASELINE_PASS",
        "general_semilinearity": "UNPROVED",
        "local_l3_awarded": False,
        "completed_local_l3_count": 8,
        "rectangle": {"x": [0, LIMIT - 1], "y": [0, LIMIT - 1]},
        "semantics": {
            "implementation_A": "direct x+y-layer dynamic programming",
            "implementation_B": "explicit finite DAG with terminal-first Kahn topological order",
            "true_means": "P",
            "false_means": "N",
        },
        "summary": {
            "small_vectors": len(VECTORS),
            "rules_enumerated": len(RULES),
            "positions_per_rule": LIMIT * LIMIT,
            "positions_checked_by_each_semantics": total_positions,
            "cross_semantics_position_comparisons": total_positions,
            "legal_transitions_checked": total_legal_transitions,
            "winning_transitions_checked": total_winning_transitions,
            "pure_axis_rules_xor_checked": len(axis_records),
            "global_axis_certificates_passed": len(certificate_records),
            "global_certificate_queries": 2 * len(certificate_records) + 2,
            "deliberate_mutants_rejected": 1,
            "invalid_rules_rejected": rejected_invalid_rules,
            "solver_unknown_count": unknown_count,
        },
        "coupled_xor_counterexample": coupled_counterexample,
        "axis_xor_checks": axis_records,
        "global_axis_certificate_checks": certificate_records,
        "deliberate_certificate_mutant": mutant_record,
        "rules": rule_records,
        "z3_version": z3.get_version_string(),
        "scope_note": "Finite enumeration and four known axis certificates are not a general three-move semilinearity theorem.",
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
