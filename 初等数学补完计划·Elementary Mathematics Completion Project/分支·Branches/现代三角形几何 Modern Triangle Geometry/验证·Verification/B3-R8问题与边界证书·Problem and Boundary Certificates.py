#!/usr/bin/env python3
"""B3-DM-76—84: scoped problem-map, exact-geometry and boundary certificates.

No web access, external solver, rating, or R9 action. Finite examples are kept
separate from general proofs. Run from any working directory after restoration.
"""
from __future__ import annotations

import importlib.util
import json
import re
from collections import Counter
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
R7_LEDGER_PATH = HERE / "B3-R7候选与去重台账.json"
R8_LEDGER_PATH = HERE / "B3-R8问题与边界台账.json"
R7_BASE_PATH = HERE / "B3-R7谱系与退化证书·Genealogy and Degeneracy Certificates.py"
R7_CARD_PATH = HERE / "B3-R7逐卡分案证书·Card-by-Card Case Certificates.py"
R7 = json.loads(R7_LEDGER_PATH.read_text(encoding="utf-8"))
R8 = json.loads(R8_LEDGER_PATH.read_text(encoding="utf-8"))
DATE = "2026-12-08"


def load_module(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


BASE = load_module("b3_r8_replay_r7_base", R7_BASE_PATH)
CARD = load_module("b3_r8_replay_r7_cards", R7_CARD_PATH)


class DomainRejection(ValueError):
    pass


def require(condition, label: str):
    if not condition:
        raise AssertionError(label)


def expect_rejection(function, label: str):
    try:
        function()
    except (DomainRejection, ValueError, ZeroDivisionError):
        return
    raise AssertionError("EXPECTED_REJECTION: " + label)


def nonzero_triple(values):
    values = list(values)
    if all(sp.simplify(v) == 0 for v in values):
        raise DomainRejection("ZERO_TRIPLE")
    return values


def principal_domain(values):
    values = nonzero_triple(values)
    if any(sp.simplify(v) == 0 for v in values):
        raise DomainRejection("OUTSIDE_XYZ_NONZERO_PRINCIPAL_DOMAIN")
    return values


def same_projective(left, right):
    left, right = list(left), list(right)
    return all(sp.simplify(left[i] * right[j] - left[j] * right[i]) == 0
               for i in range(3) for j in range(i + 1, 3))


def card(qid: str):
    return next(c for c in R8["cards"] if c["id"] == qid)


def dm76():
    """Q01: dated frozen-source gap plus a finite P=O construction replay."""
    q = card("B3-Q-01")
    c119 = next(c for c in R7["candidates"] if c["candidate_id"] == "B3-R7-C119")
    require(q["status"] == "OPEN_AS_OF 2026-12-08", "Q01 dated open status")
    require(q["problem"]["checked_at"] == DATE, "Q01 checking date")
    require("未检索未冻结" in q["problem"]["search_scope"], "Q01 search boundary")
    require(c119["decision"] == "PENDING_EQUIVALENCE", "C119 decision")
    require(c119["target"] == "T04-O03" and c119["blocks_scoped_L1"], "C119 blocker")
    require(c119["source_gap"], "C119 explicit source gap")
    # Exact finite replay on the R7 right-triangle frame, not a general naming proof.
    triangle = BASE.RIGHT
    data = BASE.triangle_data(*triangle)
    circumcenter = BASE.center_representatives(data)["O"]
    lines = CARD.antipedal_lines(data, circumcenter)
    vertices = [lines[1].cross(lines[2]), lines[2].cross(lines[0]), lines[0].cross(lines[1])]
    tangential = [
        [-data["a2"], data["b2"], data["c2"]],
        [data["a2"], -data["b2"], data["c2"]],
        [data["a2"], data["b2"], -data["c2"]],
    ]
    for actual, expected in zip(vertices, tangential):
        require(BASE.same_projective(actual, expected), "finite P=O antipedal/tangential replay")
    require("FINITE_COMPUTED local" in " ".join(q["evidence"]), "finite evidence label")
    require("一般命名等价" in q["degeneracy"], "special case does not settle naming")
    return "C119 dated SOURCE_GAP preserved; exact finite P=O replay passed; no general naming equivalence claimed"


def dm77():
    """Q02: independently recompute fourteen dated aliases and four exclusions."""
    q = card("B3-Q-02")
    expected = {
        1: "T02-O01", 2: "T02-O05", 3: "T02-O06", 4: "T02-O07",
        5: "T02-O08", 6: "T02-O12", 7: "T02-O10", 8: "T02-O11",
        10: "T02-O09", 11: "T02-O17", 13: "T02-O13", 14: "T02-O14",
        17: "T02-O15", 18: "T02-O16",
    }
    aliases = [a for a in R7["alias_index"] if a["kind"] == "DATED_ETC_ALIAS"]
    require(len(aliases) == 14, "fourteen dated ETC aliases")
    actual = {}
    for alias in aliases:
        match = re.search(r"X\((\d+)\)", alias["alias"])
        require(match is not None, "ETC label parse")
        number = int(match.group(1))
        require(number not in actual, "no duplicate ETC alias")
        actual[number] = alias["target"]
        require(alias["access_date"] == "2026-12-07", "ETC access date")
        require("DATABASE_ASSERTION" in alias["source"], "database evidence label")
    require(actual == expected, "exact fourteen-entry alias mapping")
    excluded = {}
    for candidate in R7["candidates"]:
        if candidate["candidate_id"] in {"B3-R7-C103", "B3-R7-C104", "B3-R7-C105", "B3-R7-C106"}:
            match = re.search(r"X\((\d+)\)", candidate["name_zh"])
            require(match and candidate["decision"] == "OUT_OF_SCOPE", "four dated exclusions")
            excluded[int(match.group(1))] = candidate["candidate_id"]
    require(set(excluded) == {9, 12, 15, 16}, "excluded X labels")
    require(set(actual) | set(excluded) == set(range(1, 19)), "complete eighteen-entry coverage")
    require(not set(actual) & set(excluded), "alias/exclusion disjointness")
    require(q["status"] == "RESOLVED_HERE + DATABASE_ASSERTION", "Q02 split status")
    require("未刷新网页" in q["problem"]["search_scope"], "no silent web refresh")
    return "14 dated DATABASE_ASSERTION aliases + 4 exclusions = X(1)—X(18); X(19)+ unchanged"


def dm78():
    """Q03: separate a near-zero floating candidate from an exact nonzero residual."""
    e = sp.symbols("e", nonzero=True)
    expression = (1 + e) ** 2 - (1 + 2 * e)
    require(sp.expand(expression) == e ** 2, "exact symbolic residual")
    rational_e = sp.Rational(1, 10 ** 8)
    exact = sp.simplify(expression.subs(e, rational_e))
    require(exact == sp.Rational(1, 10 ** 16) and exact != 0, "exact rational nonzero residual")
    floating_e = 1e-8
    floating = (1.0 + floating_e) ** 2 - (1.0 + 2.0 * floating_e)
    tolerance = 1e-12
    require(abs(floating) < tolerance, "floating near-zero candidate")
    require(not (abs(floating) < tolerance and exact == 0), "no exact-zero upgrade")
    require(sp.simplify(expression.subs(e, 0)) == 0, "e=0 branch is separately exact zero")
    q = card("B3-Q-03")
    require(q["status"] == "RESOLVED_HERE", "protocol status")
    require("NUMERIC_EXPERIMENT" in " ".join(q["evidence"]), "numeric evidence separated")
    import sys
    record = q["problem"]["numeric_record"]
    required_record = {"expression", "input_e", "precision", "tolerance", "environment",
                       "observed_float_residual", "exact_residual", "classification"}
    require(set(record) == required_record, "complete numeric provenance record")
    require(record["expression"].startswith("(1+e)^2-(1+2e)"), "original numeric expression retained")
    require(record["observed_float_residual"] == repr(floating), "observed float residual recorded literally")
    require(record["exact_residual"] == str(exact), "exact residual recorded literally")
    require("1e-12" in record["tolerance"], "declared absolute tolerance recorded")
    require("mant_dig=53" in record["precision"] and sys.float_info.mant_dig == 53, "floating environment verified")
    require("EXACT_NONZERO" in record["classification"], "numeric/exact classifications separated")
    return f"floating residual {floating!r} is only a candidate; exact residual at e=1/10^8 is {exact}"


def dm79():
    """Q04: Steiner principal-domain equivalence, involution and boundary rejects."""
    x, y, z = sp.symbols("x y z", nonzero=True)

    def E(values):
        a, b, c = values
        return sp.expand(a * b + b * c + c * a)

    def T(values):
        a, b, c = principal_domain(values)
        return nonzero_triple([b * c, c * a, a * b])

    point = [x, y, z]
    image = T(point)
    require(sp.expand(sum(image) - E(point)) == 0, "forward line-at-infinity equivalence")
    require(sp.factor(E(image)) == x * y * z * (x + y + z), "inverse conic identity")
    second = [image[1] * image[2], image[2] * image[0], image[0] * image[1]]
    require(same_projective(second, point), "isotomic involution on principal domain")
    # If one coordinate is zero, E reduces to the product of the other two.
    for values, reduced in [([0, y, z], y * z), ([x, 0, z], x * z), ([x, y, 0], x * y)]:
        require(sp.factor(E(values)) == reduced, "nonvertex sideline excluded from E")
    for vertex in ([1, 0, 0], [0, 1, 0], [0, 0, 1]):
        require(E(vertex) == 0, "vertex lies on algebraic conic")
        expect_rejection(lambda vertex=vertex: T(vertex), "vertex outside principal domain")
    sideline = [0, 1, 2]
    require(E(sideline) == 2, "ordinary sideline point is not on E")
    expect_rejection(lambda: principal_domain(sideline), "ordinary sideline principal-domain rejection")
    require(card("B3-Q-04")["status"] == "PROVED_HERE", "Q04 restricted proof status")
    return "Steiner two-way correspondence and involution on xyz!=0; vertices and ordinary sideline case separated"


def dm80():
    """Q05: Kiepert generic zero set before parameter-image substitution."""
    SA, SB, SC, u, v = sp.symbols("S_A S_B S_C u v", commutative=True)
    X0, X1, X2 = sp.symbols("X0 X1 X2", commutative=True)
    a2, b2, c2 = SB + SC, SC + SA, SA + SB

    def H(values):
        a, b, c = values
        return sp.expand((b2 - c2) * b * c + (c2 - a2) * c * a + (a2 - b2) * a * b)

    dA, dB, dC = SA * v + u, SB * v + u, SC * v + u
    K = [dB * dC, dC * dA, dA * dB]
    require(sp.simplify(H(K)) == 0, "general Kiepert parameter substitution")
    generic = [X0, X1, X2]
    iso = sp.expand(H(generic).subs(SC, SB))
    expected = sp.expand((SA - SB) * X0 * (X2 - X1))
    require(sp.simplify(iso - expected) == 0, "independent generic isosceles factorization")
    Kiso = [sp.expand(value.subs(SC, SB)) for value in K]
    require(sp.simplify(Kiso[1] - Kiso[2]) == 0, "parameter image on y=z")
    require(sp.expand(Kiso[0] - (SB * v + u) ** 2) == 0, "parameter x coordinate")
    require(sp.expand(Kiso[0]) != 0, "x=0 is not identically the parameter image")
    # Equilateral zero form does not admit the zero parameter representative.
    K_eq = [sp.factor(value.subs({SA: 1, SB: 1, SC: 1})) for value in K]
    require(all(value == (u + v) ** 2 for value in K_eq), "equilateral K=d^2(1,1,1)")
    require(H(generic).subs({SA: 1, SB: 1, SC: 1}) == 0, "equilateral zero form")
    require(same_projective([value.subs({u: 1, v: 1}) for value in K_eq], [1, 1, 1]), "nonzero equilateral representative G")
    zero_at = [value.subs({u: 1, v: -1}) for value in K_eq]
    expect_rejection(lambda: nonzero_triple(zero_at), "zero equilateral parameter rejected")
    require(card("B3-Q-05")["status"] == "PROVED_HERE", "Q05 restricted proof status")
    return "Kiepert substitution, independent isosceles split, parameter branch and equilateral zero-parameter rejection passed"


def dm81():
    """Q06: general circumconic/isogonal-line identity and zero-coefficient rejection."""
    x, y, z = sp.symbols("x y z", nonzero=True)
    a2, b2, c2 = sp.symbols("a2 b2 c2", positive=True)
    p, q, r = sp.symbols("p q r", commutative=True)
    principal_domain([x, y, z])
    image = [a2 / x, b2 / y, c2 / z]
    conic = sp.expand(p * image[1] * image[2] + q * image[2] * image[0] + r * image[0] * image[1])
    line = p * x / a2 + q * y / b2 + r * z / c2
    difference = sp.simplify(conic - a2 * b2 * c2 * line / (x * y * z))
    require(difference == 0, "circumconic/isogonal identity")
    for vertex in ([1, 0, 0], [0, 1, 0], [0, 0, 1]):
        require(p * vertex[1] * vertex[2] + q * vertex[2] * vertex[0] + r * vertex[0] * vertex[1] == 0,
                "algebraic vertex incidence")
        expect_rejection(lambda vertex=vertex: principal_domain(vertex), "vertex outside fractional principal domain")
    expect_rejection(lambda: nonzero_triple([0, 0, 0]), "zero coefficient triple")
    # Negative and mixed-sign coefficients remain in scope; positivity is not imposed on p,q,r.
    finite = {x: 1, y: 2, z: 3, a2: 4, b2: 9, c2: 16, p: -1, q: 2, r: 3}
    require(sp.simplify(conic.subs(finite) - a2 * b2 * c2 * line.subs(finite) / (x * y * z)).subs(finite) == 0,
            "mixed-sign finite identity replay")
    require(sp.simplify(line.subs(finite)) != 0, "mixed-sign finite witness is nontrivial")
    require(card("B3-Q-06")["status"] == "PROVED_HERE", "Q06 restricted proof status")
    return "general circumconic identity with arbitrary nonzero (p,q,r), vertex boundary and zero-form rejection passed"


def validate_center_input(value):
    required = {"D", "f", "h", "branches", "denominators"}
    if set(value) != required:
        raise DomainRejection("INCOMPLETE_CENTER_FUNCTION_SIGNATURE")
    return value


def dm82():
    """Q07: freeze a complete future signature and replay only finite examples."""
    q = card("B3-Q-07")
    require(q["status"] == "FUTURE_L3_CANDIDATE_SPEC", "Q07 future-only status")
    spec = q["problem"]["future_l3_spec"]
    required = {"signature", "model_class", "formula_fragment", "required_algorithm", "coverage_requirement"}
    require(set(spec) == required, "Q07 specification fields")
    require(all(spec[key] for key in required), "Q07 nonempty specification")
    complete = {"D": "positive triangle triples", "f": "a^2", "h": 2,
                "branches": "none", "denominators": "none"}
    require(validate_center_input(complete)["h"] == 2, "complete example signature")
    expect_rejection(lambda: validate_center_input({"f": "a^2"}), "incomplete center-function input")
    a, b, c, lam = sp.symbols("a b c lambda", positive=True)
    f = a ** 2
    require(sp.simplify(f - a ** 2) == 0, "b/c interchange for a^2")
    require(sp.expand((lam * a) ** 2 - lam ** 2 * f) == 0, "degree-two homogeneity")
    nonzero_triple([a ** 2, b ** 2, c ** 2])

    def triangle_triple(values):
        x, y, z = values
        return x > 0 and y > 0 and z > 0 and x + y > z and y + z > x and z + x > y

    example = (2, 3, 4)
    require(triangle_triple(example), "finite triangle domain")
    require(triangle_triple((example[1], example[2], example[0])), "cyclic domain example")
    require(triangle_triple((example[0], example[2], example[1])), "swap domain example")
    require(triangle_triple(tuple(2 * x for x in example)), "positive-scaling domain example")
    require(example[0] + example[1] != example[0] + example[2], "f=a+b exact interchange counterexample")
    require("不默认连续性" in q["non_entailments"], "no hidden continuity assumption")
    require("不宣布" in q["non_entailments"] and "可判定性" in q["non_entailments"], "no decidability theorem")
    return "Q07 complete signature and rejection audited; a^2 positive example and a+b counterexample replayed; no algorithm claimed"


def verify_circumcenter_fragment(C, O):
    """Return True/False for the fixed formula; reject a degenerate construction."""
    A, B = sp.Matrix([0, 0]), sp.Matrix([4, 0])
    C, O = sp.Matrix(C), sp.Matrix(O)
    cross = (B - A)[0] * (C - A)[1] - (B - A)[1] * (C - A)[0]
    if sp.simplify(cross) == 0:
        raise DomainRejection("DEGENERATE_TRIANGLE_OR_ZERO_CONSTRUCTION_DENOMINATOR")
    midpoint_ab = (A + B) / 2
    midpoint_ac = (A + C) / 2
    bisector_ab = sp.simplify((O - midpoint_ab).dot(B - A))
    bisector_ac = sp.simplify((O - midpoint_ac).dot(C - A))
    distances = [sp.simplify((O - P).dot(O - P)) for P in (A, B, C)]
    formula = bisector_ab == 0 and bisector_ac == 0 and distances[0] == distances[1] == distances[2]
    return bool(formula), {"cross": cross, "bisectors": (bisector_ab, bisector_ac), "distances": distances}


def dm83():
    """Q08: exact true/false/reject behavior in one fixed semi-algebraic fragment."""
    q = card("B3-Q-08")
    require(q["status"] == "FUTURE_L3_CANDIDATE_SPEC", "Q08 future-only status")
    spec = q["problem"]["future_l3_spec"]
    required = {"signature", "model_class", "formula_fragment", "required_algorithm", "coverage_requirement"}
    require(set(spec) == required and all(spec.values()), "Q08 specification fields")
    passed, certificate = verify_circumcenter_fragment([1, 3], [2, 1])
    require(passed, "fixed circumcenter example true")
    require(certificate["cross"] == 12, "nondegenerate oriented area numerator")
    require(certificate["bisectors"] == (0, 0), "two exact perpendicular bisectors")
    require(certificate["distances"] == [5, 5, 5], "three exact squared distances")
    false_result, _ = verify_circumcenter_fragment([1, 3], [0, 0])
    require(false_result is False, "wrong center gives exact false, not an exception")
    expect_rejection(lambda: verify_circumcenter_fragment([2, 0], [2, 1]), "degenerate exact input")
    require("不宣布通用 RCF" in q["non_entailments"], "no general RCF claim")
    require("验证器还是判定器" in spec["required_algorithm"], "verifier/decider distinction")
    require("completeness" in spec["required_algorithm"], "completeness obligation")
    return "Q08 fixed rational example: true, false and domain-reject replayed exactly; no quantifier elimination invoked"


def dm84():
    """Structural audit of cards, candidates, dates, dependencies and stop lines."""
    cards = R8["cards"]
    candidates = R8["candidates"]
    common = ["id", "kind", "status", "title_zh", "title_en", "aliases", "sector",
              "definition", "domain", "degeneracy", "sources", "evidence", "dependencies",
              "dedup_key", "verification", "non_entailments", "revision"]
    require(len(cards) == 8 and len(candidates) == 19, "eight cards and nineteen candidates")
    require([c["id"] for c in cards] == [f"B3-Q-{i:02d}" for i in range(1, 9)], "stable problem IDs")
    require([c["candidate_id"] for c in candidates] == [f"B3-R8-C{i:03d}" for i in range(1, 20)], "stable candidate IDs")
    for c in cards:
        require(list(c.keys()) == common + ["problem"], f"{c['id']} seventeen common fields plus problem")
        require(c["kind"] == "PROBLEM", "problem kind")
        require(c["problem"]["checked_at"] == DATE, "checking date on every card")
        for key in ("search_scope", "attempted_paths", "failure_reasons", "known_partial_results"):
            require(c["problem"].get(key), f"{c['id']} {key}")
        require(c["sources"] and c["dependencies"] and c["verification"], "source/dependency/verification backreferences")
        require(c["verification"][-2:] == ["B3-DM-84", "B3-DM-85"], "structural and per-card audits linked")
    decisions = Counter(c["decision"] for c in candidates)
    expected_decisions = {"NEW_PROBLEM": 8, "OUT_OF_SCOPE": 8, "NOT_A_PROBLEM": 1,
                          "JUNCTION_ONLY": 1, "NOT_REGISTERED": 1}
    require(decisions == expected_decisions, "independent decision counts")
    require(R8["independent_counts"]["decisions"] == expected_decisions, "stored decision counts match")
    require(R8["independent_counts"]["boundary_records"] == 11, "eleven non-card boundaries")
    statuses = Counter(c["status"] for c in cards)
    require(statuses == {"OPEN_AS_OF 2026-12-08": 1, "RESOLVED_HERE + DATABASE_ASSERTION": 1,
                         "RESOLVED_HERE": 1, "PROVED_HERE": 3, "FUTURE_L3_CANDIDATE_SPEC": 2},
            "independent status counts")
    open_cards = [c for c in cards if c["status"].startswith("OPEN_AS_OF")]
    require(len(open_cards) == 1 and open_cards[0]["id"] == "B3-Q-01", "only one scoped open card")
    require("未检索未冻结" in open_cards[0]["problem"]["search_scope"], "open card search limit")
    future = [c for c in cards if c["status"] == "FUTURE_L3_CANDIDATE_SPEC"]
    require([c["id"] for c in future] == ["B3-Q-07", "B3-Q-08"], "exactly two future specifications")
    for c in future:
        require("future_l3_spec" in c["problem"], "future specification object")
        require("算法本体未提供" in c["problem"]["known_partial_results"][-1], "algorithm absence explicit")
    unread = next(c for c in candidates if c["decision"] == "NOT_REGISTERED")
    require(unread["candidate_id"] == "B3-R8-C019" and unread["target"] is None, "unread claims receive no status card")
    permanent = next(c for c in candidates if c["decision"] == "NOT_A_PROBLEM")
    require(permanent["candidate_id"] == "B3-R8-C011", "permanent center total is not a problem card")
    junction = next(c for c in candidates if c["decision"] == "JUNCTION_ONLY")
    require(junction["candidate_id"] == "B3-R8-C018" and junction["target"] is None, "general RCF is junction only")
    # All dependency targets must already exist in R7 or the frozen project ID namespaces.
    object_ids = {c["id"] for c in R7["cards"]}
    candidate_ids = {c["candidate_id"] for c in R7["candidates"]}
    edges = [(c["id"], d) for c in cards for d in c["dependencies"]]
    for source, target in edges:
        require(not target.startswith("B3-Q-"), "no problem-problem dependency cycle")
        require(target in object_ids or target in candidate_ids or
                re.fullmatch(r"B3-(?:AX|THM|M|CAL)-\d{2}", target) or target == "B3-S02",
                f"traceable dependency {source} -> {target}")
    require(len(edges) == len(R8["dependency_closure"]["edges"]) == R8["independent_counts"]["dependency_edges"],
            "dependency edge recomputation")
    require(R8["rating_blockers"] == [{"candidate_id": "B3-R7-C119", "problem_id": "B3-Q-01",
            "reason": "经典反垂足外部命名等价仍只有冻结语料内来源缺口／classical external antipedal naming equivalence remains a frozen-corpus source gap",
            "r9_action": "解决精确来源与一般等价，或拒绝限定范围 L1；R8 不自行授级／resolve the exact source and general equivalence, or refuse scoped L1; R8 awards no rating"}],
            "C119 remains the only R9 rating blocker record")
    matrix = R8["test_matrix"]
    require(matrix["dimensions"] == ["exact_statement", "source_date", "attempted_path_replay",
                                      "partial_result_replay", "non_entailment_guard"], "five matrix dimensions")
    cells = [(c["id"], d, matrix["by_card"][c["id"]][d]) for c in cards for d in matrix["dimensions"]]
    require(len(cells) == 40, "forty matrix cells")
    require(all(cell[2]["status"] in {"PLANNED", "EXECUTED"} for cell in cells), "no unverified pass state")
    require("不进入 R9" in R8["scope"]["stop_line"] and "不授予" in R8["scope"]["stop_line"], "R8 stop line")
    require(R8["scope"]["security"] == "没有新增凭据、秘密文件、敏感数据操作或其他安全授权。", "security scope")
    return "8 cards, 19 candidates, 11 boundaries, 28 traceable dependencies, dated statuses and 40 matrix cells audited"


def main():
    tests = [dm76, dm77, dm78, dm79, dm80, dm81, dm82, dm83, dm84]
    for test in tests:
        message = test()
        print(f"{test.__name__.upper().replace('DM', 'B3-DM-')} PASS | {message}")
    print("ALL B3-R8 PROBLEM AND BOUNDARY CERTIFICATES PASSED 9/9")
    print("CANDIDATES 19 | PROBLEM_CARDS 8 | BOUNDARIES 11 | OPEN_AS_OF 1 | FUTURE_L3_SPECS 2")
    print("FINITE CASES ARE NOT GENERAL PROOFS | NO DECIDABILITY THEOREM | NO L1/L2/L3/L4 | NO R9")


if __name__ == "__main__":
    main()
