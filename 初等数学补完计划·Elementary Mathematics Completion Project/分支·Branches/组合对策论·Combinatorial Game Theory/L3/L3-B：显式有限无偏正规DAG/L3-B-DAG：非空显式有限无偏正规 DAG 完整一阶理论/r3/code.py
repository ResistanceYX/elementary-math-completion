#!/usr/bin/env python3
"""Round 3 unified decision procedure and adversarial auditor for L3-B-DAG.

The production route uses Kahn ordering, reverse-topological relations, and
boolean structural evaluation. The independent finite oracle uses direct game
recursion, full path enumeration, and sets of total assignment environments.
All results are finite computed evidence, not a new general proof or an L3 award.
"""

import sys
sys.dont_write_bytecode = True

import argparse
import hashlib
import heapq
import itertools
import json
import random
from pathlib import Path


class Reject(ValueError):
    def __init__(self, code, detail=""):
        super().__init__(f"{code}: {detail}")
        self.code = code


def integer(value):
    return isinstance(value, int) and not isinstance(value, bool)


def validate_graph(n, edges):
    if not integer(n):
        raise Reject("BAD_N_TYPE")
    if n < 1:
        raise Reject("EMPTY_DOMAIN")
    if not isinstance(edges, (list, tuple)):
        raise Reject("BAD_EDGE_CONTAINER")
    clean = set()
    for item in edges:
        if not isinstance(item, (list, tuple)) or len(item) != 2:
            raise Reject("MALFORMED_EDGE")
        u, v = item
        if not integer(u) or not integer(v):
            raise Reject("BAD_VERTEX_TYPE")
        if not (0 <= u < n and 0 <= v < n):
            raise Reject("OUT_OF_RANGE_EDGE")
        if (u, v) in clean:
            raise Reject("DUPLICATE_EDGE")
        if u == v:
            raise Reject("SELF_LOOP")
        clean.add((u, v))

    successors = [[] for _ in range(n)]
    indegree = [0] * n
    for u, v in sorted(clean):
        successors[u].append(v)
        indegree[v] += 1
    queue = [v for v in range(n) if indegree[v] == 0]
    heapq.heapify(queue)
    order = []
    while queue:
        u = heapq.heappop(queue)
        order.append(u)
        for v in successors[u]:
            indegree[v] -= 1
            if indegree[v] == 0:
                heapq.heappush(queue, v)
    if len(order) != n:
        raise Reject("DIRECTED_CYCLE")
    return {
        "n": n,
        "edges": frozenset(clean),
        "succ": tuple(tuple(row) for row in successors),
        "topo": tuple(order),
    }


def mex(values):
    values = set(values)
    answer = 0
    while answer in values:
        answer += 1
    return answer


def compute_structure(graph, order=None):
    n = graph["n"]
    order = graph["topo"] if order is None else tuple(order)
    if sorted(order) != list(range(n)):
        raise Reject("BAD_TOPOLOGICAL_ORDER")
    position = {v: i for i, v in enumerate(order)}
    if any(position[u] >= position[v] for u, v in graph["edges"]):
        raise Reject("BAD_TOPOLOGICAL_ORDER")
    win = [False] * n
    grundy = [0] * n
    rank = [0] * n
    for v in reversed(order):
        succ = graph["succ"][v]
        win[v] = any(not win[w] for w in succ)
        grundy[v] = mex(grundy[w] for w in succ)
        rank[v] = 0 if not succ else 1 + max(rank[w] for w in succ)
    optimal = frozenset(
        (v, w) for v in range(n) for w in graph["succ"][v]
        if win[v] and not win[w]
    )
    return {
        "n": n,
        "edges": graph["edges"],
        "succ": graph["succ"],
        "topo": order,
        "win": tuple(win),
        "grundy": tuple(grundy),
        "rank": tuple(rank),
        "opt": optimal,
    }


def validate_formula(phi, n):
    if not isinstance(phi, tuple) or not phi or not isinstance(phi[0], str):
        raise Reject("MALFORMED_AST")
    tag = phi[0]
    if tag == "eq":
        if len(phi) != 3 or not all(isinstance(v, str) and v for v in phi[1:]):
            raise Reject("BAD_VARIABLE")
        return
    if tag in {"E", "O"}:
        if len(phi) != 3 or not all(isinstance(v, str) and v for v in phi[1:]):
            raise Reject("BAD_VARIABLE")
        return
    if tag == "W":
        if len(phi) != 2 or not isinstance(phi[1], str) or not phi[1]:
            raise Reject("BAD_VARIABLE")
        return
    if tag in {"G", "H"}:
        if len(phi) != 3 or not integer(phi[1]) or not isinstance(phi[2], str) or not phi[2]:
            raise Reject("BAD_STRATUM_SYNTAX")
        if not 0 <= phi[1] < n:
            raise Reject("OUT_OF_RANGE_STRATUM")
        return
    if tag == "not":
        if len(phi) != 2:
            raise Reject("BAD_CONNECTIVE_ARITY")
        validate_formula(phi[1], n)
        return
    if tag in {"and", "or"}:
        if len(phi) != 3:
            raise Reject("BAD_CONNECTIVE_ARITY")
        validate_formula(phi[1], n)
        validate_formula(phi[2], n)
        return
    if tag in {"exists", "forall"}:
        if len(phi) != 3 or not isinstance(phi[1], str) or not phi[1]:
            raise Reject("BAD_QUANTIFIER")
        validate_formula(phi[2], n)
        return
    raise Reject("UNKNOWN_PREDICATE_OR_OPERATOR")


def free_variables(phi):
    tag = phi[0]
    if tag in {"eq", "E", "O"}:
        return set(phi[1:])
    if tag == "W":
        return {phi[1]}
    if tag in {"G", "H"}:
        return {phi[2]}
    if tag == "not":
        return free_variables(phi[1])
    if tag in {"and", "or"}:
        return free_variables(phi[1]) | free_variables(phi[2])
    return free_variables(phi[2]) - {phi[1]}


def variables(phi):
    tag = phi[0]
    if tag in {"eq", "E", "O"}:
        return set(phi[1:])
    if tag == "W":
        return {phi[1]}
    if tag in {"G", "H"}:
        return {phi[2]}
    if tag == "not":
        return variables(phi[1])
    if tag in {"and", "or"}:
        return variables(phi[1]) | variables(phi[2])
    return {phi[1]} | variables(phi[2])


def evaluate(phi, structure, env, _memo=None, _free_cache=None):
    # Memoization is only over a subformula and the assignment of its own free
    # variables. Bound or irrelevant coordinates cannot affect the cached value.
    if _memo is None:
        _memo = {}
    if _free_cache is None:
        _free_cache = {}
    if phi not in _free_cache:
        _free_cache[phi] = frozenset(free_variables(phi))
    relevant = tuple((name, env[name]) for name in sorted(_free_cache[phi]))
    key = (phi, relevant)
    if key in _memo:
        return _memo[key]

    tag = phi[0]
    n = structure["n"]
    if tag == "eq":
        result = env[phi[1]] == env[phi[2]]
    elif tag == "E":
        result = (env[phi[1]], env[phi[2]]) in structure["edges"]
    elif tag == "O":
        result = (env[phi[1]], env[phi[2]]) in structure["opt"]
    elif tag == "W":
        result = structure["win"][env[phi[1]]]
    elif tag == "G":
        result = structure["grundy"][env[phi[2]]] == phi[1]
    elif tag == "H":
        result = structure["rank"][env[phi[2]]] == phi[1]
    elif tag == "not":
        result = not evaluate(phi[1], structure, env, _memo, _free_cache)
    elif tag == "and":
        result = evaluate(phi[1], structure, env, _memo, _free_cache) and evaluate(
            phi[2], structure, env, _memo, _free_cache
        )
    elif tag == "or":
        result = evaluate(phi[1], structure, env, _memo, _free_cache) or evaluate(
            phi[2], structure, env, _memo, _free_cache
        )
    elif tag == "exists":
        variable, body = phi[1], phi[2]
        result = False
        for value in range(n):
            extended = dict(env)
            extended[variable] = value
            if evaluate(body, structure, extended, _memo, _free_cache):
                result = True
                break
    elif tag == "forall":
        variable, body = phi[1], phi[2]
        result = True
        for value in range(n):
            extended = dict(env)
            extended[variable] = value
            if not evaluate(body, structure, extended, _memo, _free_cache):
                result = False
                break
    else:
        raise AssertionError("validated formula has unknown tag")
    _memo[key] = result
    return result


def decide(n, edges, phi):
    graph = validate_graph(n, edges)
    structure = compute_structure(graph)
    validate_formula(phi, n)
    if free_variables(phi):
        raise Reject("OPEN_SENTENCE")
    answer = evaluate(phi, structure, {})
    assert isinstance(answer, bool)
    return answer


def public_decide(n, edges, phi):
    try:
        return decide(n, edges, phi)
    except Reject as error:
        return {"status": "REJECT", "code": error.code}


def oracle_semantics(graph):
    # No topological order, no memoization, and no production DP arrays.
    n = graph["n"]
    succ = graph["succ"]

    def winning(v):
        return any(not winning(w) for w in succ[v])

    def grundy(v):
        return mex(grundy(w) for w in succ[v])

    def paths_from(v):
        lengths = []
        def walk(u, length):
            if not succ[u]:
                lengths.append(length)
            else:
                for w in succ[u]:
                    walk(w, length + 1)
        walk(v, 0)
        return lengths

    win = tuple(winning(v) for v in range(n))
    path_rows = [paths_from(v) for v in range(n)]
    return {
        "n": n,
        "edges": graph["edges"],
        "succ": succ,
        "win": win,
        "grundy": tuple(grundy(v) for v in range(n)),
        "rank": tuple(max(rows) for rows in path_rows),
        "opt": frozenset(
            (v, w) for v in range(n) for w in succ[v] if win[v] and not win[w]
        ),
        "path_count": sum(len(rows) for rows in path_rows),
    }


def oracle_satisfiers(phi, structure):
    # Semantic route B for logic: compute sets of total environments, not booleans.
    # Bitsets and memoized AST nodes only optimize this independent route; its
    # quantifier semantics remains coordinate replacement over total environments.
    names = sorted(variables(phi))
    coordinate = {name: i for i, name in enumerate(names)}
    environments = list(itertools.product(range(structure["n"]), repeat=len(names)))
    environment_index = {env: i for i, env in enumerate(environments)}
    universe = (1 << len(environments)) - 1
    replacements = {}
    for name in names:
        table = []
        for env in environments:
            row = []
            for value in range(structure["n"]):
                changed = list(env)
                changed[coordinate[name]] = value
                row.append(environment_index[tuple(changed)])
            table.append(row)
        replacements[name] = table
    memo = {}

    def sat(node):
        if node in memo:
            return memo[node]
        tag = node[0]
        answer = 0
        if tag == "eq":
            for i, env in enumerate(environments):
                if env[coordinate[node[1]]] == env[coordinate[node[2]]]:
                    answer |= 1 << i
        elif tag in {"E", "O"}:
            relation = structure["edges"] if tag == "E" else structure["opt"]
            for i, env in enumerate(environments):
                if (env[coordinate[node[1]]], env[coordinate[node[2]]]) in relation:
                    answer |= 1 << i
        elif tag == "W":
            for i, env in enumerate(environments):
                if structure["win"][env[coordinate[node[1]]]]:
                    answer |= 1 << i
        elif tag in {"G", "H"}:
            values = structure["grundy"] if tag == "G" else structure["rank"]
            for i, env in enumerate(environments):
                if values[env[coordinate[node[2]]]] == node[1]:
                    answer |= 1 << i
        elif tag == "not":
            answer = universe ^ sat(node[1])
        elif tag == "and":
            answer = sat(node[1]) & sat(node[2])
        elif tag == "or":
            answer = sat(node[1]) | sat(node[2])
        else:
            variable, body = node[1], node[2]
            body_sat = sat(body)
            table = replacements[variable]
            for i in range(len(environments)):
                outcomes = [bool(body_sat & (1 << j)) for j in table[i]]
                if (tag == "exists" and any(outcomes)) or (tag == "forall" and all(outcomes)):
                    answer |= 1 << i
        memo[node] = answer
        return answer

    satisfying_bits = sat(phi)
    satisfying = {env for i, env in enumerate(environments) if satisfying_bits & (1 << i)}
    return names, environments, satisfying


def oracle_sentence(phi, structure):
    names, environments, satisfying = oracle_satisfiers(phi, structure)
    assert not free_variables(phi)
    if not satisfying:
        return False
    if len(satisfying) == len(environments):
        return True
    raise AssertionError("closed sentence depends on residual total environment")


def EQ(x, y): return ("eq", x, y)
def E(x, y): return ("E", x, y)
def O(x, y): return ("O", x, y)
def W(x): return ("W", x)
def G(k, x): return ("G", k, x)
def H(r, x): return ("H", r, x)
def NOT(p): return ("not", p)
def AND(p, q): return ("and", p, q)
def OR(p, q): return ("or", p, q)
def EX(x, p): return ("exists", x, p)
def ALL(x, p): return ("forall", x, p)
def IMP(p, q): return OR(NOT(p), q)
def IFF(p, q): return AND(IMP(p, q), IMP(q, p))


def ANDS(items):
    items = list(items)
    if not items:
        return EQ("x", "x")
    answer = items[-1]
    for item in reversed(items[:-1]):
        answer = AND(item, answer)
    return answer


def ORS(items):
    items = list(items)
    if not items:
        return NOT(EQ("x", "x"))
    answer = items[-1]
    for item in reversed(items[:-1]):
        answer = OR(item, answer)
    return answer


def formula_suite(n):
    x, y, z = "x", "y", "z"
    suite = [
        ("nonempty_domain", EX(x, EQ(x, x))),
        ("W_excluded_middle", ALL(x, OR(W(x), NOT(W(x))))),
        ("P_iff_G0", ALL(x, IFF(NOT(W(x)), G(0, x)))),
        ("terminal_iff_H0", ALL(x, IFF(H(0, x), NOT(EX(y, E(x, y)))))),
        ("H0_implies_G0", ALL(x, IMP(H(0, x), G(0, x)))),
        ("G0_implies_H0_nonlaw", ALL(x, IMP(G(0, x), H(0, x)))),
        ("optimal_definition", ALL(x, ALL(y, IFF(O(x, y), ANDS([E(x, y), W(x), NOT(W(y))]))))),
        ("optimal_iff_edge_to_P", ALL(x, ALL(y, IFF(O(x, y), AND(E(x, y), NOT(W(y))))))),
        ("winning_iff_optimal", ALL(x, IFF(W(x), EX(y, O(x, y))))),
        ("optimal_targets_G0", ALL(x, ALL(y, IMP(O(x, y), G(0, y))))),
        ("P_successors_are_N", ALL(x, IMP(NOT(W(x)), ALL(y, IMP(E(x, y), W(y)))))),
        ("no_two_way_edge", ALL(x, ALL(y, IMP(E(x, y), NOT(E(y, x)))))),
        ("no_self_edge", ALL(x, NOT(E(x, x)))),
        ("G_cover", ALL(x, ORS(G(k, x) for k in range(n)))),
        ("H_cover", ALL(x, ORS(H(r, x) for r in range(n)))),
        ("G_disjoint", ALL(x, ANDS(IMP(G(k, x), NOT(G(l, x))) for k in range(n) for l in range(k + 1, n)))),
        ("H_disjoint", ALL(x, ANDS(IMP(H(r, x), NOT(H(s, x))) for r in range(n) for s in range(r + 1, n)))),
        ("G_at_most_H", ALL(x, ORS(AND(G(k, x), H(r, x)) for k in range(n) for r in range(k, n)))),
        ("edge_rank_decreases", ALL(x, ALL(y, IMP(E(x, y), ORS(AND(H(s, x), H(r, y)) for s in range(n) for r in range(s)))))),
        ("edge_grundy_changes", ALL(x, ALL(y, IMP(E(x, y), ANDS(IMP(G(k, x), NOT(G(k, y))) for k in range(n)))))),
        ("terminal_exists", EX(x, ALL(y, NOT(E(x, y))))),
        ("source_exists", EX(x, ALL(y, NOT(E(y, x))))),
        ("P_exists", EX(x, NOT(W(x)))),
        ("G0_exists", EX(x, G(0, x))),
        ("H0_exists", EX(x, H(0, x))),
        ("all_have_move", ALL(x, EX(y, E(x, y)))),
        ("all_winning", ALL(x, W(x))),
        ("exists_winning", EX(x, W(x))),
        ("exists_edge", EX(x, EX(y, E(x, y)))),
        ("exists_optimal_edge", EX(x, EX(y, O(x, y)))),
        ("singleton_domain", EX(x, ALL(y, EQ(x, y)))),
        ("two_elements", EX(x, EX(y, NOT(EQ(x, y))))),
        ("three_elements", EX(x, EX(y, EX(z, ANDS([NOT(EQ(x, y)), NOT(EQ(x, z)), NOT(EQ(y, z))]))))),
        ("shadow_exists_forall", EX(x, ALL(x, W(x)))),
        ("shadow_mixed", EX(x, AND(W(x), ALL(x, W(x))))),
        ("forall_exists_equality", ALL(x, EX(y, EQ(x, y)))),
        ("winning_all_successors_P", EX(x, AND(W(x), ALL(y, IMP(E(x, y), NOT(W(y))))))),
        ("P_with_winning_successor", EX(x, AND(NOT(W(x)), EX(y, AND(E(x, y), W(y)))))),
        ("exists_nonterminal_P", EX(x, AND(G(0, x), EX(y, E(x, y))))),
        (f"exists_G_{n-1}", EX(x, G(n - 1, x))),
        (f"exists_H_{n-1}", EX(x, H(n - 1, x))),
        ("equality_symmetric", ALL(x, ALL(y, IMP(EQ(x, y), EQ(y, x))))),
    ]
    if n > 1:
        suite.append(("exists_G1", EX(x, G(1, x))))
    return suite


def targeted_graph_specs():
    return [
        ("isolated_8", 8, []),
        ("complete_forward_8", 8, [(i, j) for i in range(8) for j in range(i + 1, 8)]),
        ("complete_backward_8", 8, [(j, i) for i in range(8) for j in range(i + 1, 8)]),
        ("chain_12", 12, [(i, i + 1) for i in range(11)]),
        ("chain_3_nonterminal_P", 3, [(0, 1), (1, 2)]),
        ("branching_minmax_5", 5, [(0, 1), (0, 2), (2, 3), (3, 4)]),
        ("disconnected_7", 7, [(0, 1), (0, 2), (1, 3), (2, 3), (4, 5)]),
        ("star_8", 8, [(0, i) for i in range(1, 8)]),
        ("double_diamond_8", 8, [(0, 1), (0, 2), (1, 3), (2, 3), (3, 4), (3, 5), (4, 6), (5, 6), (6, 7)]),
        ("layered_9", 9, [(0, 2), (0, 3), (1, 3), (1, 4), (2, 5), (3, 5), (3, 6), (4, 6), (5, 7), (6, 8)]),
    ]


def graph_inventory():
    records = []
    cyclic_rejected = {}
    for n in range(1, 5):
        possible = [(u, v) for u in range(n) for v in range(n) if u != v]
        rejected = 0
        for mask in range(1 << len(possible)):
            edges = [possible[i] for i in range(len(possible)) if mask & (1 << i)]
            try:
                validate_graph(n, edges)
            except Reject as error:
                assert error.code == "DIRECTED_CYCLE"
                rejected += 1
                continue
            records.append({"family": f"exhaustive_n_{n}", "name": f"all_{n}_{mask}", "n": n, "edges": edges})
        cyclic_rejected[str(n)] = rejected

    for n, sample_count in [(5, 1024), (6, 256), (7, 64)]:
        possible = [(i, j) for i in range(n) for j in range(i + 1, n)]
        step = (1 << len(possible)) // sample_count
        for mask in range(0, 1 << len(possible), step):
            edges = [possible[i] for i in range(len(possible)) if mask & (1 << i)]
            records.append({"family": f"forward_n_{n}", "name": f"forward_{n}_{mask}", "n": n, "edges": edges})

    rng = random.Random(20261207)
    for n in range(5, 11):
        for index in range(10):
            permutation = list(range(n))
            rng.shuffle(permutation)
            probability = [0.08, 0.20, 0.35, 0.45][index % 4]
            edges = []
            for i in range(n):
                for j in range(i + 1, n):
                    if rng.random() < probability:
                        edges.append((permutation[i], permutation[j]))
            records.append({"family": f"random_n_{n}", "name": f"random_{n}_{index}", "n": n, "edges": edges})

    for name, n, edges in targeted_graph_specs():
        records.append({"family": "targeted", "name": name, "n": n, "edges": edges})
    return records, cyclic_rejected


def compare_semantics(production, oracle):
    n = production["n"]
    assert production["win"] == oracle["win"]
    assert production["grundy"] == oracle["grundy"]
    assert production["rank"] == oracle["rank"]
    assert production["opt"] == oracle["opt"]
    checks = 0
    for v in range(n):
        succ = production["succ"][v]
        assert 0 <= production["grundy"][v] <= len(succ) <= n - 1
        assert 0 <= production["rank"][v] <= n - 1
        assert 0 <= production["grundy"][v] <= production["rank"][v]
        assert production["win"][v] == (production["grundy"][v] != 0)
        assert (production["rank"][v] == 0) == (not succ)
        assert sum(production["grundy"][v] == k for k in range(n)) == 1
        assert sum(production["rank"][v] == r for r in range(n)) == 1
        if not production["win"][v]:
            assert all(production["win"][w] for w in succ)
        assert production["win"][v] == any((v, w) in production["opt"] for w in range(n))
        checks += 9
        for w in succ:
            assert production["rank"][v] > production["rank"][w]
            assert production["grundy"][v] != production["grundy"][w]
            assert ((v, w) in production["opt"]) == (not production["win"][w])
            checks += 3
    return checks


def run_inventory(records):
    families = {}
    per_formula = {}
    targeted_rows = []
    totals = {
        "graphs": 0,
        "semantic_positions": 0,
        "semantic_point_and_edge_checks": 0,
        "complete_paths": 0,
        "closed_formulas": 0,
        "formula_true": 0,
        "formula_false": 0,
        "public_decide_calls": 0,
    }
    for record in records:
        n, edges = record["n"], record["edges"]
        graph = validate_graph(n, edges)
        production = compute_structure(graph)
        oracle = oracle_semantics(graph)
        semantic_checks = compare_semantics(production, oracle)
        family = families.setdefault(record["family"], {
            "graphs": 0,
            "semantic_positions": 0,
            "semantic_point_and_edge_checks": 0,
            "complete_paths": 0,
            "closed_formulas": 0,
            "formula_true": 0,
            "formula_false": 0,
        })
        family["graphs"] += 1
        family["semantic_positions"] += n
        family["semantic_point_and_edge_checks"] += semantic_checks
        family["complete_paths"] += oracle["path_count"]
        totals["graphs"] += 1
        totals["semantic_positions"] += n
        totals["semantic_point_and_edge_checks"] += semantic_checks
        totals["complete_paths"] += oracle["path_count"]

        for index, (formula_name, phi) in enumerate(formula_suite(n)):
            validate_formula(phi, n)
            assert not free_variables(phi)
            actual = evaluate(phi, production, {})
            if index == 0 or formula_name == "all_have_move":
                # Exercise the complete public pipeline on both a universally
                # true sentence and a universally false sentence for every DAG.
                assert decide(n, edges, phi) == actual
                totals["public_decide_calls"] += 1
            expected = oracle_sentence(phi, oracle)
            assert actual == expected, (record["name"], formula_name, actual, expected)
            family["closed_formulas"] += 1
            totals["closed_formulas"] += 1
            key = "formula_true" if actual else "formula_false"
            family[key] += 1
            totals[key] += 1
            row = per_formula.setdefault(formula_name, {"true": 0, "false": 0})
            row["true" if actual else "false"] += 1

        if record["family"] == "targeted":
            targeted_rows.append({
                "name": record["name"],
                "n": n,
                "edges": [list(edge) for edge in sorted(production["edges"])],
                "win": list(production["win"]),
                "grundy": list(production["grundy"]),
                "rank": list(production["rank"]),
                "rank_by_paths": list(oracle["rank"]),
                "optimal_moves": [list(edge) for edge in sorted(production["opt"])],
                "complete_paths": oracle["path_count"],
            })
    totals["public_decide_calls"] = totals["public_decide_calls"]
    return families, totals, per_formula, targeted_rows


def random_open_ast(rng, n, depth):
    names = ["x", "y", "z"]
    if depth == 0 or rng.random() < 0.22:
        kind = rng.choice(["eq", "E", "O", "W", "G", "H"])
        if kind == "eq":
            return EQ(rng.choice(names), rng.choice(names))
        if kind in {"E", "O"}:
            return (kind, rng.choice(names), rng.choice(names))
        if kind == "W":
            return W(rng.choice(names))
        return (kind, rng.randrange(n), rng.choice(names))
    kind = rng.choice(["not", "and", "or", "exists", "forall"])
    if kind == "not":
        return NOT(random_open_ast(rng, n, depth - 1))
    if kind in {"and", "or"}:
        return (kind, random_open_ast(rng, n, depth - 1), random_open_ast(rng, n, depth - 1))
    return (kind, rng.choice(names), random_open_ast(rng, n, depth - 1))


def run_random_formulas(records):
    selected = [r for r in records if r["family"] == "targeted" and r["n"] <= 8]
    total = 0
    true_count = 0
    rows = []
    for index, record in enumerate(selected):
        n = record["n"]
        graph = validate_graph(n, record["edges"])
        production = compute_structure(graph)
        oracle = oracle_semantics(graph)
        rng = random.Random(20261207 + 1009 * index)
        local_true = 0
        for _ in range(24):
            raw = random_open_ast(rng, n, 4)
            phi = ALL("x", EX("y", ALL("z", raw)))
            validate_formula(phi, n)
            assert not free_variables(phi)
            actual = evaluate(phi, production, {})
            expected = oracle_sentence(phi, oracle)
            assert actual == expected, (record["name"], phi, actual, expected)
            total += 1
            true_count += int(actual)
            local_true += int(actual)
        rows.append({"graph": record["name"], "formulas": 24, "true": local_true, "false": 24 - local_true})
    return {"graphs": len(selected), "formulas": total, "true": true_count, "false": total - true_count, "per_graph": rows}


def run_open_formulas(records):
    selected = [r for r in records if r["family"] == "targeted" and r["n"] <= 8]
    assignments = 0
    formula_instances = 0
    for record in selected:
        n = record["n"]
        graph = validate_graph(n, record["edges"])
        production = compute_structure(graph)
        oracle = oracle_semantics(graph)
        x, y = "x", "y"
        formulas = [
            W(x), NOT(W(x)), G(0, x), H(0, x), E(x, y), O(x, y),
            AND(W(x), ALL(x, W(x))),
            EX(y, AND(E(x, y), NOT(W(y)))),
            AND(G(0, x), NOT(H(0, x))),
            OR(E(x, y), EQ(x, y)),
        ]
        for phi in formulas:
            validate_formula(phi, n)
            assert free_variables(phi)
            names, environments, satisfying = oracle_satisfiers(phi, oracle)
            for env_tuple in environments:
                env = dict(zip(names, env_tuple))
                actual = evaluate(phi, production, env)
                assert actual == (env_tuple in satisfying), (record["name"], phi, env_tuple)
                assignments += 1
            formula_instances += 1
    return {"graphs": len(selected), "open_formula_instances": formula_instances, "assignment_comparisons": assignments}


def run_topological_independence():
    specs = [
        ("isolated_5", 5, []),
        ("three_chains_6", 6, [(0, 1), (2, 3), (4, 5)]),
        ("diamond_with_tail_6", 6, [(0, 1), (0, 2), (1, 3), (2, 3), (4, 5)]),
        ("partial_order_7", 7, [(0, 3), (1, 3), (1, 4), (2, 4), (3, 5), (4, 5), (5, 6)]),
    ]
    rows = []
    for name, n, edges in specs:
        graph = validate_graph(n, edges)
        canonical = compute_structure(graph)
        count = 0
        for order in itertools.permutations(range(n)):
            position = {v: i for i, v in enumerate(order)}
            if any(position[u] >= position[v] for u, v in graph["edges"]):
                continue
            other = compute_structure(graph, order)
            assert other["win"] == canonical["win"]
            assert other["grundy"] == canonical["grundy"]
            assert other["rank"] == canonical["rank"]
            assert other["opt"] == canonical["opt"]
            count += 1
        assert count >= 1
        rows.append({"graph": name, "topological_orders_checked": count})
    try:
        compute_structure(validate_graph(3, [(0, 1), (1, 2)]), (2, 1, 0))
    except Reject as error:
        assert error.code == "BAD_TOPOLOGICAL_ORDER"
        bad_order_rejected = True
    else:
        raise AssertionError("invalid topological order accepted")
    return {"per_graph": rows, "orders_checked": sum(r["topological_orders_checked"] for r in rows), "bad_order_rejected": bad_order_rejected}


def run_deep_formula():
    n, edges = 4, [(0, 1), (1, 2), (2, 3)]
    production = compute_structure(validate_graph(n, edges))
    oracle = oracle_semantics(validate_graph(n, edges))
    phi = W("x")
    for i in range(40):
        phi = ("exists" if i % 2 == 0 else "forall", "x", phi)
    validate_formula(phi, n)
    assert not free_variables(phi)
    actual = evaluate(phi, production, {})
    expected = oracle_sentence(phi, oracle)
    assert actual == expected
    negated = phi
    for _ in range(60):
        negated = NOT(negated)
    assert evaluate(negated, production, {}) == oracle_sentence(negated, oracle)
    return {"alternating_same_variable_quantifiers": 40, "additional_negations": 60, "truth": actual}


def invalid_input_tests():
    valid_sentence = EX("x", EQ("x", "x"))
    graph_cases = [
        ("empty_graph", 0, [], "EMPTY_DOMAIN"),
        ("negative_n", -1, [], "EMPTY_DOMAIN"),
        ("boolean_n", True, [], "BAD_N_TYPE"),
        ("float_n", 2.0, [], "BAD_N_TYPE"),
        ("bad_edge_container", 2, {0, 1}, "BAD_EDGE_CONTAINER"),
        ("malformed_edge", 2, [(0,)], "MALFORMED_EDGE"),
        ("boolean_vertex", 2, [(False, 1)], "BAD_VERTEX_TYPE"),
        ("string_vertex", 2, [("0", 1)], "BAD_VERTEX_TYPE"),
        ("high_endpoint", 2, [(0, 2)], "OUT_OF_RANGE_EDGE"),
        ("negative_endpoint", 2, [(-1, 0)], "OUT_OF_RANGE_EDGE"),
        ("duplicate_edge", 2, [(0, 1), (0, 1)], "DUPLICATE_EDGE"),
        ("self_loop", 2, [(0, 0)], "SELF_LOOP"),
        ("two_cycle", 2, [(0, 1), (1, 0)], "DIRECTED_CYCLE"),
        ("three_cycle", 3, [(0, 1), (1, 2), (2, 0)], "DIRECTED_CYCLE"),
        ("disconnected_cycle", 4, [(0, 1), (1, 0), (2, 3)], "DIRECTED_CYCLE"),
        ("cycle_with_tail", 4, [(0, 1), (1, 2), (2, 1), (2, 3)], "DIRECTED_CYCLE"),
    ]
    graph_rows = []
    for name, n, edges, code in graph_cases:
        result = public_decide(n, edges, valid_sentence)
        assert result == {"status": "REJECT", "code": code}, (name, result)
        graph_rows.append({"name": name, "status": "REJECT", "code": result["code"]})

    x = "x"
    formula_cases = [
        ("open_sentence", W(x), "OPEN_SENTENCE"),
        ("free_variable_under_quantifier", EX(x, W("y")), "OPEN_SENTENCE"),
        ("unknown_predicate", ("Q", x), "UNKNOWN_PREDICATE_OR_OPERATOR"),
        ("unknown_operator", ("xor", W(x), W(x)), "UNKNOWN_PREDICATE_OR_OPERATOR"),
        ("out_of_range_G", G(2, x), "OUT_OF_RANGE_STRATUM"),
        ("out_of_range_H", H(2, x), "OUT_OF_RANGE_STRATUM"),
        ("negative_H", H(-1, x), "OUT_OF_RANGE_STRATUM"),
        ("boolean_G", ("G", True, x), "BAD_STRATUM_SYNTAX"),
        ("float_H", ("H", 0.0, x), "BAD_STRATUM_SYNTAX"),
        ("list_ast", ["W", x], "MALFORMED_AST"),
        ("bad_not_arity", ("not", W(x), W(x)), "BAD_CONNECTIVE_ARITY"),
        ("bad_and_arity", ("and", W(x)), "BAD_CONNECTIVE_ARITY"),
        ("bad_variable", ("W", 0), "BAD_VARIABLE"),
        ("bad_binary_arity", ("E", x), "BAD_VARIABLE"),
        ("bad_quantifier", ("exists", 0, W(x)), "BAD_QUANTIFIER"),
    ]
    formula_rows = []
    for name, phi, code in formula_cases:
        result = public_decide(2, [], phi)
        assert result == {"status": "REJECT", "code": code}, (name, result)
        formula_rows.append({"name": name, "status": "REJECT", "code": result["code"]})
    return {
        "illegal_graphs": graph_rows,
        "illegal_formulas": formula_rows,
        "total_rejections": len(graph_rows) + len(formula_rows),
    }


def mutation_tests():
    rows = []

    single = compute_structure(validate_graph(1, []))
    bad_single = dict(single)
    bad_single["win"] = (True,)
    phi = EX("x", NOT(W("x")))
    assert evaluate(phi, single, {}) is True
    assert evaluate(phi, bad_single, {}) is False
    rows.append({"mutation": "terminal_marked_winning", "status": "DETECTED", "counterexample": "single_vertex/P_exists"})

    chain4 = compute_structure(validate_graph(4, [(0, 1), (1, 2), (2, 3)]))
    wrong_grundy = [0] * 4
    for v in reversed(chain4["topo"]):
        succ = chain4["succ"][v]
        wrong_grundy[v] = 0 if not succ else max(wrong_grundy[w] for w in succ)
    mismatch = next(v for v in range(4) if wrong_grundy[v] != chain4["grundy"][v])
    rows.append({"mutation": "max_instead_of_mex", "status": "DETECTED", "counterexample": f"chain4/vertex_{mismatch}"})

    branch = compute_structure(validate_graph(5, [(0, 1), (0, 2), (2, 3), (3, 4)]))
    wrong_rank = [0] * 5
    for v in reversed(branch["topo"]):
        succ = branch["succ"][v]
        wrong_rank[v] = 0 if not succ else 1 + min(wrong_rank[w] for w in succ)
    assert wrong_rank[0] != branch["rank"][0]
    rows.append({"mutation": "minimum_branch_instead_of_longest_rank", "status": "DETECTED", "counterexample": "branching_minmax_5/root"})

    chain3 = compute_structure(validate_graph(3, [(0, 1), (1, 2)]))
    bad_optimal = dict(chain3)
    bad_optimal["opt"] = chain3["edges"]
    phi = ALL("x", ALL("y", IMP(O("x", "y"), NOT(W("y")))))
    assert evaluate(phi, chain3, {}) is True
    assert evaluate(phi, bad_optimal, {}) is False
    rows.append({"mutation": "all_edges_marked_optimal", "status": "DETECTED", "counterexample": "chain3/edge_0_to_1"})

    def broken_shadow_eval(phi, structure, env):
        if phi[0] not in {"exists", "forall"}:
            return evaluate(phi, structure, env)
        variable, body = phi[1], phi[2]
        outcomes = []
        for value in range(structure["n"]):
            extended = dict(env)
            if variable not in extended:
                extended[variable] = value
            outcomes.append(broken_shadow_eval(body, structure, extended))
        return any(outcomes) if phi[0] == "exists" else all(outcomes)

    shadow = EX("x", ALL("x", W("x")))
    assert evaluate(shadow, chain3, {}) is False
    assert broken_shadow_eval(shadow, chain3, {}) is True
    rows.append({"mutation": "shadowing_does_not_override_old_binding", "status": "DETECTED", "counterexample": "chain3/exists_x_forall_x_W"})

    existence = EX("x", W("x"))
    wrong_existence = ALL("x", W("x"))
    assert evaluate(existence, chain3, {}) is True
    assert evaluate(wrong_existence, chain3, {}) is False
    rows.append({"mutation": "exists_evaluated_as_forall", "status": "DETECTED", "counterexample": "chain3/exists_x_W"})
    assert len(rows) == 6
    return rows


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    output = Path(args.output)
    code_hash = hashlib.sha256(Path(__file__).resolve().read_bytes()).hexdigest()

    records, cyclic_rejected = graph_inventory()
    families, totals, per_formula, targeted_rows = run_inventory(records)
    assert totals["graphs"] == 1986, totals["graphs"]
    assert cyclic_rejected == {"1": 0, "2": 1, "3": 39, "4": 3553}
    expected_counts = {
        "exhaustive_n_1": 1, "exhaustive_n_2": 3, "exhaustive_n_3": 25, "exhaustive_n_4": 543,
        "forward_n_5": 1024, "forward_n_6": 256, "forward_n_7": 64, "targeted": 10,
    }
    for family, count in expected_counts.items():
        assert families[family]["graphs"] == count, (family, families[family]["graphs"])
    for n in range(5, 11):
        assert families[f"random_n_{n}"]["graphs"] == 10

    complete = next(row for row in targeted_rows if row["name"] == "complete_forward_8")
    assert complete["grundy"] == [7, 6, 5, 4, 3, 2, 1, 0]
    assert complete["rank"] == [7, 6, 5, 4, 3, 2, 1, 0]
    nonterminal_p = next(row for row in targeted_rows if row["name"] == "chain_3_nonterminal_P")
    assert nonterminal_p["grundy"][0] == 0 and nonterminal_p["rank"][0] == 2

    random_formulas = run_random_formulas(records)
    open_formulas = run_open_formulas(records)
    topological = run_topological_independence()
    deep_formula = run_deep_formula()
    invalid = invalid_input_tests()
    mutations = mutation_tests()

    report = {
        "schema": "L3-B-DAG/R3-unified-adversarial-v1",
        "status": "R3_UNIFIED_IMPLEMENTATION_ADVERSARIAL_PASS",
        "evidence_scope": "FINITE_COMPUTED local",
        "general_proof_status": "ROUND_2_GENERAL_PROOF_COMPLETE (separate document)",
        "scoped_L3_awarded": False,
        "unknown_results": 0,
        "implementation_sha256": code_hash,
        "routes": {
            "production": "Kahn validation; reverse-topological relations; boolean structural evaluation",
            "game_oracle": "direct recursion without memoization plus complete path enumeration",
            "logic_oracle": "sets of total assignment environments with quantifier coordinate replacement",
        },
        "graph_families": families,
        "totals": totals,
        "exhaustive_cyclic_graphs_rejected": cyclic_rejected,
        "per_formula": per_formula,
        "targeted_examples": targeted_rows,
        "random_nested_closed_formulas": random_formulas,
        "open_formula_assignment_checks": open_formulas,
        "topological_order_independence": topological,
        "deep_formula": deep_formula,
        "invalid_input_tests": invalid,
        "mutation_tests": mutations,
        "limitations": [
            "All computation is finite evidence and does not replace the Round 2 general proof.",
            "Full loop-free graph enumeration is through n=4; larger families are complete forward DAGs, samples, or targeted graphs.",
            "Algorithmic independence is not external independent review.",
            "No complexity, class-theory, infinite-game, paper-originality, or scoped-L3 claim follows from this log.",
        ],
    }
    payload = json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(payload, encoding="utf-8", newline="\n")
    print(json.dumps({
        "status": report["status"],
        "graphs": totals["graphs"],
        "positions": totals["semantic_positions"],
        "closed_formulas": totals["closed_formulas"],
        "random_formulas": random_formulas["formulas"],
        "open_assignment_comparisons": open_formulas["assignment_comparisons"],
        "topological_orders": topological["orders_checked"],
        "invalid_rejections": invalid["total_rejections"],
        "mutations_detected": len(mutations),
        "output_sha256": hashlib.sha256(payload.encode("utf-8")).hexdigest(),
    }, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
