#!/usr/bin/env python3
"""Round 1 finite baseline for L3-B-DAG.

This program computes finite evidence only. It does not prove the candidate
general theorems and does not award scoped L3. Two game-semantics routes are
kept separate: reverse-topological dynamic programming, and direct recursion
with full path enumeration for longest-play rank.
"""

import sys

sys.dont_write_bytecode = True

import argparse
import hashlib
import heapq
import itertools
import json
from pathlib import Path


class InputError(ValueError):
    def __init__(self, code, message):
        super().__init__(message)
        self.code = code


def is_int(value):
    return isinstance(value, int) and not isinstance(value, bool)


def validate_dag(n, edges):
    if not is_int(n):
        raise InputError("BAD_N_TYPE", "vertex count must be an integer")
    if n < 1:
        raise InputError("EMPTY_DOMAIN", "the encoded vertex set must be nonempty")
    if not isinstance(edges, (list, tuple)):
        raise InputError("BAD_EDGE_CONTAINER", "edges must be a list or tuple")
    normalized = []
    seen = set()
    for edge in edges:
        if not isinstance(edge, (list, tuple)) or len(edge) != 2:
            raise InputError("MALFORMED_EDGE", "every edge must have two endpoints")
        u, v = edge
        if not is_int(u) or not is_int(v):
            raise InputError("BAD_VERTEX_TYPE", "endpoints must be integers")
        if not (0 <= u < n and 0 <= v < n):
            raise InputError("OUT_OF_RANGE_EDGE", "endpoint outside the vertex set")
        pair = (u, v)
        if pair in seen:
            raise InputError("DUPLICATE_EDGE", "edge set encoding contains a duplicate")
        seen.add(pair)
        normalized.append(pair)
    if any(u == v for u, v in normalized):
        raise InputError("SELF_LOOP", "self loops are cyclic and illegal")

    adjacency = [[] for _ in range(n)]
    indegree = [0] * n
    for u, v in normalized:
        adjacency[u].append(v)
        indegree[v] += 1
    for row in adjacency:
        row.sort()
    heap = [v for v in range(n) if indegree[v] == 0]
    heapq.heapify(heap)
    topological = []
    while heap:
        u = heapq.heappop(heap)
        topological.append(u)
        for v in adjacency[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                heapq.heappush(heap, v)
    if len(topological) != n:
        raise InputError("DIRECTED_CYCLE", "input contains a directed cycle")
    return tuple(tuple(row) for row in adjacency), tuple(topological), tuple(sorted(normalized))


def mex(values):
    forbidden = set(values)
    value = 0
    while value in forbidden:
        value += 1
    return value


def dynamic_semantics(n, adjacency, topological):
    win = [False] * n
    grundy = [0] * n
    rank = [0] * n
    for v in reversed(topological):
        successors = adjacency[v]
        win[v] = any(not win[w] for w in successors)
        grundy[v] = mex(grundy[w] for w in successors)
        rank[v] = 0 if not successors else 1 + max(rank[w] for w in successors)
    optimal = frozenset(
        (v, w)
        for v in range(n)
        for w in adjacency[v]
        if win[v] and not win[w]
    )
    return tuple(win), tuple(grundy), tuple(rank), optimal


def direct_recursive_semantics(n, adjacency):
    # Deliberately no memoization and no topological order: this is an
    # independent finite route, not a second copy of the DP loop.
    def win_at(v):
        return any(not win_at(w) for w in adjacency[v])

    def grundy_at(v):
        return mex(grundy_at(w) for w in adjacency[v])

    win = tuple(win_at(v) for v in range(n))
    grundy = tuple(grundy_at(v) for v in range(n))
    return win, grundy


def path_rank_and_count(start, adjacency):
    lengths = []

    def visit(v, length):
        if not adjacency[v]:
            lengths.append(length)
            return
        for w in adjacency[v]:
            visit(w, length + 1)

    visit(start, 0)
    return max(lengths), len(lengths)


def check_one_dag(n, edges):
    adjacency, topological, normalized_edges = validate_dag(n, edges)
    win_dp, grundy_dp, rank_dp, optimal_dp = dynamic_semantics(n, adjacency, topological)
    win_rec, grundy_rec = direct_recursive_semantics(n, adjacency)
    ranks_path = []
    total_paths = 0
    point_checks = 0
    for v in range(n):
        rank_path, path_count = path_rank_and_count(v, adjacency)
        ranks_path.append(rank_path)
        total_paths += path_count
        assert win_dp[v] == win_rec[v]
        assert grundy_dp[v] == grundy_rec[v]
        assert rank_dp[v] == rank_path
        assert 0 <= grundy_dp[v] <= len(adjacency[v]) <= n - 1
        assert 0 <= rank_dp[v] <= n - 1
        assert 0 <= grundy_dp[v] <= rank_dp[v]
        assert win_dp[v] == (grundy_dp[v] != 0)
        assert (rank_dp[v] == 0) == (len(adjacency[v]) == 0)
        assert sum(grundy_dp[v] == k for k in range(n)) == 1
        assert sum(rank_dp[v] == r for r in range(n)) == 1
        point_checks += 11

    optimal_independent = frozenset(
        (v, w)
        for v in range(n)
        for w in adjacency[v]
        if win_rec[v] and not win_rec[w]
    )
    assert optimal_dp == optimal_independent
    for v, w in optimal_dp:
        assert (v, w) in normalized_edges
        assert win_dp[v] and not win_dp[w] and grundy_dp[w] == 0
    for v in range(n):
        assert win_dp[v] == any((v, w) in optimal_dp for w in range(n))

    return {
        "n": n,
        "edges": normalized_edges,
        "adjacency": adjacency,
        "win_dp": win_dp,
        "grundy_dp": grundy_dp,
        "rank_dp": rank_dp,
        "optimal_dp": optimal_dp,
        "win_rec": win_rec,
        "grundy_rec": grundy_rec,
        "rank_path": tuple(ranks_path),
        "point_checks": point_checks,
        "total_paths": total_paths,
    }


def eq(x, y):
    return ("eq", x, y)


def edge(x, y):
    return ("E", x, y)


def optimal(x, y):
    return ("O", x, y)


def win(x):
    return ("W", x)


def grundy(k, x):
    return ("G", k, x)


def rank(r, x):
    return ("H", r, x)


def negate(phi):
    return ("not", phi)


def conjunction(phi, psi):
    return ("and", phi, psi)


def disjunction(phi, psi):
    return ("or", phi, psi)


def exists(x, phi):
    return ("exists", x, phi)


def forall(x, phi):
    return ("forall", x, phi)


def implies(phi, psi):
    return disjunction(negate(phi), psi)


def iff(phi, psi):
    return conjunction(implies(phi, psi), implies(psi, phi))


def big_and(items):
    items = list(items)
    if not items:
        return eq("x", "x")
    result = items[-1]
    for item in reversed(items[:-1]):
        result = conjunction(item, result)
    return result


def big_or(items):
    items = list(items)
    if not items:
        return negate(eq("x", "x"))
    result = items[-1]
    for item in reversed(items[:-1]):
        result = disjunction(item, result)
    return result


def validate_formula(phi, n, top_level=True):
    if not isinstance(phi, tuple) or not phi or not isinstance(phi[0], str):
        raise InputError("MALFORMED_AST", "formula node must be a nonempty tagged tuple")
    tag = phi[0]
    if tag == "eq":
        if len(phi) != 3 or not all(isinstance(x, str) and x for x in phi[1:]):
            raise InputError("BAD_VARIABLE", "equality expects two variable names")
        return
    if tag in {"E", "O"}:
        if len(phi) != 3 or not all(isinstance(x, str) and x for x in phi[1:]):
            raise InputError("BAD_VARIABLE", "binary relation expects two variables")
        return
    if tag == "W":
        if len(phi) != 2 or not isinstance(phi[1], str) or not phi[1]:
            raise InputError("BAD_VARIABLE", "W expects one variable")
        return
    if tag in {"G", "H"}:
        if len(phi) != 3 or not is_int(phi[1]) or not isinstance(phi[2], str) or not phi[2]:
            raise InputError("BAD_STRATUM_SYNTAX", "stratum expects an integer and a variable")
        if not 0 <= phi[1] < n:
            raise InputError("OUT_OF_RANGE_STRATUM", "stratum is outside the finite signature")
        return
    if tag == "not":
        if len(phi) != 2:
            raise InputError("BAD_CONNECTIVE_ARITY", "negation expects one body")
        validate_formula(phi[1], n, False)
        return
    if tag in {"and", "or"}:
        if len(phi) != 3:
            raise InputError("BAD_CONNECTIVE_ARITY", "boolean connective expects two bodies")
        validate_formula(phi[1], n, False)
        validate_formula(phi[2], n, False)
        return
    if tag in {"exists", "forall"}:
        if len(phi) != 3 or not isinstance(phi[1], str) or not phi[1]:
            raise InputError("BAD_QUANTIFIER", "quantifier expects a variable and a body")
        validate_formula(phi[2], n, False)
        return
    raise InputError("UNKNOWN_PREDICATE_OR_OPERATOR", "unknown formula tag")


def free_variables(phi):
    tag = phi[0]
    if tag == "eq" or tag in {"E", "O"}:
        return set(phi[1:])
    if tag == "W":
        return {phi[1]}
    if tag in {"G", "H"}:
        return {phi[2]}
    if tag == "not":
        return free_variables(phi[1])
    if tag in {"and", "or"}:
        return free_variables(phi[1]) | free_variables(phi[2])
    if tag in {"exists", "forall"}:
        return free_variables(phi[2]) - {phi[1]}
    raise AssertionError("validated formula has an unknown tag")


def evaluate(phi, n, adjacency, win_values, grundy_values, rank_values, optimal_values, env):
    tag = phi[0]
    if tag == "eq":
        return env[phi[1]] == env[phi[2]]
    if tag == "E":
        return (env[phi[1]], env[phi[2]]) in {
            (v, w) for v in range(n) for w in adjacency[v]
        }
    if tag == "O":
        return (env[phi[1]], env[phi[2]]) in optimal_values
    if tag == "W":
        return win_values[env[phi[1]]]
    if tag == "G":
        return grundy_values[env[phi[2]]] == phi[1]
    if tag == "H":
        return rank_values[env[phi[2]]] == phi[1]
    if tag == "not":
        return not evaluate(phi[1], n, adjacency, win_values, grundy_values, rank_values, optimal_values, env)
    if tag == "and":
        return evaluate(phi[1], n, adjacency, win_values, grundy_values, rank_values, optimal_values, env) and evaluate(
            phi[2], n, adjacency, win_values, grundy_values, rank_values, optimal_values, env
        )
    if tag == "or":
        return evaluate(phi[1], n, adjacency, win_values, grundy_values, rank_values, optimal_values, env) or evaluate(
            phi[2], n, adjacency, win_values, grundy_values, rank_values, optimal_values, env
        )
    if tag in {"exists", "forall"}:
        variable, body = phi[1], phi[2]
        outcomes = []
        for value in range(n):
            extended = dict(env)
            extended[variable] = value
            outcomes.append(
                evaluate(body, n, adjacency, win_values, grundy_values, rank_values, optimal_values, extended)
            )
        return any(outcomes) if tag == "exists" else all(outcomes)
    raise AssertionError("validated formula has an unknown tag")


def model_check(n, edges, phi):
    checked = check_one_dag(n, edges)
    validate_formula(phi, n)
    if free_variables(phi):
        raise InputError("OPEN_SENTENCE", "top-level formula must be closed")
    value = evaluate(
        phi,
        n,
        checked["adjacency"],
        checked["win_dp"],
        checked["grundy_dp"],
        checked["rank_dp"],
        checked["optimal_dp"],
        {},
    )
    assert isinstance(value, bool)
    return value, checked


def formula_suite(n):
    x, y = "x", "y"
    items = [
        ("nonempty_domain", exists(x, eq(x, x)), lambda s: True),
        ("excluded_middle_W", forall(x, disjunction(win(x), negate(win(x)))), lambda s: True),
        ("P_iff_G0", forall(x, iff(negate(win(x)), grundy(0, x))), lambda s: True),
        ("terminal_iff_H0", forall(x, iff(rank(0, x), negate(exists(y, edge(x, y))))), lambda s: True),
        ("H0_implies_G0", forall(x, implies(rank(0, x), grundy(0, x))), lambda s: True),
        (
            "optimal_move_definition",
            forall(x, forall(y, implies(optimal(x, y), big_and([edge(x, y), win(x), negate(win(y))])))),
            lambda s: True,
        ),
        ("winning_iff_optimal_successor", forall(x, iff(win(x), exists(y, optimal(x, y)))), lambda s: True),
        ("optimal_targets_G0", forall(x, forall(y, implies(optimal(x, y), grundy(0, y)))), lambda s: True),
        ("no_two_way_edge", forall(x, forall(y, implies(edge(x, y), negate(edge(y, x))))), lambda s: True),
        ("G_strata_cover", forall(x, big_or(grundy(k, x) for k in range(n))), lambda s: True),
        ("H_strata_cover", forall(x, big_or(rank(r, x) for r in range(n))), lambda s: True),
        (
            "G_strata_disjoint",
            forall(x, big_and(implies(grundy(k, x), negate(grundy(l, x))) for k in range(n) for l in range(k + 1, n))),
            lambda s: True,
        ),
        (
            "H_strata_disjoint",
            forall(x, big_and(implies(rank(r, x), negate(rank(s, x))) for r in range(n) for s in range(r + 1, n))),
            lambda s: True,
        ),
        (
            "G_at_most_H_by_strata",
            forall(x, big_or(conjunction(grundy(k, x), rank(r, x)) for k in range(n) for r in range(k, n))),
            lambda s: True,
        ),
        ("terminal_exists", exists(x, forall(y, negate(edge(x, y)))), lambda s: True),
        ("P_exists", exists(x, negate(win(x))), lambda s: True),
        ("G0_exists", exists(x, grundy(0, x)), lambda s: True),
        ("H0_exists", exists(x, rank(0, x)), lambda s: True),
        ("all_vertices_have_move", forall(x, exists(y, edge(x, y))), lambda s: False),
        ("all_vertices_winning", forall(x, win(x)), lambda s: False),
        ("exists_winning", exists(x, win(x)), lambda s: any(s["win_rec"])),
        ("exists_edge", exists(x, exists(y, edge(x, y))), lambda s: bool(s["edges"])),
        ("singleton_domain", exists(x, forall(y, eq(x, y))), lambda s: n == 1),
        ("shadow_exists_forall", exists(x, forall(x, win(x))), lambda s: all(s["win_rec"])),
        (
            "shadow_mixed",
            exists(x, conjunction(win(x), forall(x, win(x)))),
            lambda s: any(s["win_rec"]) and all(s["win_rec"]),
        ),
        ("forall_exists_equality", forall(x, exists(y, eq(x, y))), lambda s: True),
        (
            "winning_with_all_successors_P",
            exists(x, conjunction(win(x), forall(y, implies(edge(x, y), negate(win(y)))))),
            lambda s: any(
                s["win_rec"][v] and all(not s["win_rec"][w] for w in s["adjacency"][v]) for v in range(n)
            ),
        ),
        (
            "P_with_winning_successor",
            exists(x, conjunction(negate(win(x)), exists(y, conjunction(edge(x, y), win(y))))),
            lambda s: any(
                not s["win_rec"][v] and any(s["win_rec"][w] for w in s["adjacency"][v]) for v in range(n)
            ),
        ),
        (f"exists_G_{n-1}", exists(x, grundy(n - 1, x)), lambda s: any(g == n - 1 for g in s["grundy_rec"])),
        (f"exists_H_{n-1}", exists(x, rank(n - 1, x)), lambda s: any(r == n - 1 for r in s["rank_path"])),
    ]
    if n > 1:
        items.append(("exists_G1", exists(x, grundy(1, x)), lambda s: any(g == 1 for g in s["grundy_rec"])))
    return items


def run_exhaustive(max_n=4):
    aggregate = {}
    formula_names = None
    for n in range(1, max_n + 1):
        possible_edges = [(u, v) for u in range(n) for v in range(n) if u != v]
        valid = 0
        cyclic = 0
        positions = 0
        edge_total = 0
        point_checks = 0
        path_total = 0
        formula_evaluations = 0
        true_formulas = 0
        false_formulas = 0
        per_formula = {}
        suite = formula_suite(n)
        current_names = [name for name, _, _ in suite]
        if formula_names is None:
            formula_names = current_names
        for mask in range(1 << len(possible_edges)):
            edges = [possible_edges[i] for i in range(len(possible_edges)) if mask & (1 << i)]
            try:
                checked = check_one_dag(n, edges)
            except InputError as error:
                assert error.code == "DIRECTED_CYCLE"
                cyclic += 1
                continue
            valid += 1
            positions += n
            edge_total += len(checked["edges"])
            point_checks += checked["point_checks"]
            path_total += checked["total_paths"]
            for name, phi, expected_function in suite:
                expected = expected_function(checked)
                actual = evaluate(
                    phi,
                    n,
                    checked["adjacency"],
                    checked["win_dp"],
                    checked["grundy_dp"],
                    checked["rank_dp"],
                    checked["optimal_dp"],
                    {},
                )
                assert validate_formula(phi, n) is None
                assert not free_variables(phi)
                assert actual == expected, (n, edges, name, expected, actual)
                formula_evaluations += 1
                true_formulas += int(actual)
                false_formulas += int(not actual)
                row = per_formula.setdefault(name, {"true": 0, "false": 0})
                row["true" if actual else "false"] += 1
        aggregate[str(n)] = {
            "loop_free_graphs_enumerated": 1 << len(possible_edges),
            "valid_labeled_dags": valid,
            "cyclic_graphs_rejected": cyclic,
            "valid_plus_cyclic": valid + cyclic,
            "semantic_positions_compared": positions,
            "edges_in_valid_dags": edge_total,
            "direct_point_checks": point_checks,
            "complete_paths_enumerated": path_total,
            "closed_formula_evaluations": formula_evaluations,
            "formula_true_results": true_formulas,
            "formula_false_results": false_formulas,
            "per_formula": per_formula,
        }
        assert valid + cyclic == (1 << len(possible_edges))
    return aggregate


def targeted_examples():
    examples = [
        ("five_isolated_vertices", 5, []),
        ("complete_forward_dag", 5, [(i, j) for i in range(5) for j in range(i + 1, 5)]),
        ("five_vertex_chain", 5, [(i, i + 1) for i in range(4)]),
        ("backward_labelled_complete_dag", 5, [(j, i) for i in range(5) for j in range(i + 1, 5)]),
        ("disconnected_branching", 7, [(0, 1), (0, 2), (1, 3), (2, 3), (4, 5)]),
    ]
    rows = []
    for name, n, edges in examples:
        checked = check_one_dag(n, edges)
        rows.append(
            {
                "name": name,
                "n": n,
                "edges": [list(e) for e in checked["edges"]],
                "win_dp": list(checked["win_dp"]),
                "win_recursive": list(checked["win_rec"]),
                "grundy_dp": list(checked["grundy_dp"]),
                "grundy_recursive": list(checked["grundy_rec"]),
                "rank_dp": list(checked["rank_dp"]),
                "rank_by_full_paths": list(checked["rank_path"]),
                "optimal_moves": [list(e) for e in sorted(checked["optimal_dp"])],
                "complete_paths_enumerated": checked["total_paths"],
            }
        )
    complete = rows[1]
    assert complete["grundy_dp"] == [4, 3, 2, 1, 0]
    assert complete["rank_dp"] == [4, 3, 2, 1, 0]
    chain = rows[2]
    assert chain["grundy_dp"] == [0, 1, 0, 1, 0]
    assert chain["rank_dp"] == [4, 3, 2, 1, 0]
    isolated = rows[0]
    assert isolated["grundy_dp"] == [0, 0, 0, 0, 0]
    assert isolated["rank_dp"] == [0, 0, 0, 0, 0]
    return rows


def invalid_input_tests():
    graph_cases = [
        ("empty_graph", 0, [], "EMPTY_DOMAIN"),
        ("negative_n", -1, [], "EMPTY_DOMAIN"),
        ("boolean_n", True, [], "BAD_N_TYPE"),
        ("self_loop", 2, [(0, 0)], "SELF_LOOP"),
        ("two_cycle", 2, [(0, 1), (1, 0)], "DIRECTED_CYCLE"),
        ("three_cycle", 3, [(0, 1), (1, 2), (2, 0)], "DIRECTED_CYCLE"),
        ("high_endpoint", 2, [(0, 2)], "OUT_OF_RANGE_EDGE"),
        ("negative_endpoint", 2, [(-1, 0)], "OUT_OF_RANGE_EDGE"),
        ("duplicate_edge", 2, [(0, 1), (0, 1)], "DUPLICATE_EDGE"),
        ("malformed_edge", 2, [(0,)], "MALFORMED_EDGE"),
        ("boolean_endpoint", 2, [(False, 1)], "BAD_VERTEX_TYPE"),
    ]
    graph_rows = []
    for name, n, edges, expected_code in graph_cases:
        try:
            validate_dag(n, edges)
        except InputError as error:
            assert error.code == expected_code, (name, error.code, expected_code)
            graph_rows.append({"name": name, "status": "REJECTED", "code": error.code})
        else:
            raise AssertionError((name, "illegal graph was accepted"))

    x = "x"
    formula_cases = [
        ("open_sentence", win(x), "OPEN_SENTENCE"),
        ("unknown_predicate", ("Q", x), "UNKNOWN_PREDICATE_OR_OPERATOR"),
        ("out_of_range_G", grundy(2, x), "OUT_OF_RANGE_STRATUM"),
        ("negative_H", rank(-1, x), "OUT_OF_RANGE_STRATUM"),
        ("malformed_node", ("and", win(x)), "BAD_CONNECTIVE_ARITY"),
        ("bad_variable_type", ("W", 0), "BAD_VARIABLE"),
        ("boolean_stratum", ("G", True, x), "BAD_STRATUM_SYNTAX"),
        ("bad_quantifier", ("exists", 0, win(x)), "BAD_QUANTIFIER"),
    ]
    formula_rows = []
    for name, phi, expected_code in formula_cases:
        try:
            model_check(2, [], phi)
        except InputError as error:
            assert error.code == expected_code, (name, error.code, expected_code)
            formula_rows.append({"name": name, "status": "REJECTED", "code": error.code})
        else:
            raise AssertionError((name, "illegal formula was accepted"))
    return {"illegal_graphs": graph_rows, "illegal_formulas": formula_rows}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    output = Path(args.output)
    code_path = Path(__file__).resolve()
    code_hash = hashlib.sha256(code_path.read_bytes()).hexdigest()

    exhaustive = run_exhaustive(4)
    expected_dag_counts = {1: 1, 2: 3, 3: 25, 4: 543}
    for n, count in expected_dag_counts.items():
        assert exhaustive[str(n)]["valid_labeled_dags"] == count

    report = {
        "schema": "L3-B-DAG/R1-finite-baseline-v1",
        "status": "R1_FINITE_BASELINE_PASS",
        "evidence_scope": "FINITE_COMPUTED local",
        "general_theorem_proved": False,
        "scoped_L3_awarded": False,
        "unknown_results": 0,
        "implementation_sha256": code_hash,
        "routes": {
            "route_A": "reverse-topological dynamic programming",
            "route_B": "direct recursion without memoization or topological order",
            "rank_route_B": "enumeration of every directed path from every vertex",
            "logic_route": "structural recursion with exhaustive finite assignment extension",
        },
        "exhaustive_labeled_loop_free_graphs": exhaustive,
        "targeted_examples": targeted_examples(),
        "invalid_input_tests": invalid_input_tests(),
        "limitations": [
            "Finite enumeration is not a general proof.",
            "The exhaustive run covers loop-free encoded graphs through n=4 only.",
            "No complexity, class-theory, infinite-game, or paper-originality claim follows.",
            "A passing log does not award scoped L3.",
        ],
    }
    payload = json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(payload, encoding="utf-8", newline="\n")
    summary = {
        "status": report["status"],
        "valid_dags": sum(row["valid_labeled_dags"] for row in exhaustive.values()),
        "cyclic_rejected": sum(row["cyclic_graphs_rejected"] for row in exhaustive.values()),
        "positions": sum(row["semantic_positions_compared"] for row in exhaustive.values()),
        "formula_evaluations": sum(row["closed_formula_evaluations"] for row in exhaustive.values()),
        "output_sha256": hashlib.sha256(payload.encode("utf-8")).hexdigest(),
    }
    print(json.dumps(summary, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
