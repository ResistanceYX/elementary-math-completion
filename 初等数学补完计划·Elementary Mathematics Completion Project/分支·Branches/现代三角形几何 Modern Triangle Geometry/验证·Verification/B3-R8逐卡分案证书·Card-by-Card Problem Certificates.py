#!/usr/bin/env python3
"""B3-DM-85: actually execute forty card-by-card problem-matrix cells.

The optional --results path receives the recomputed matrix for canonical-ledger
updates. Once the stored ledger is EXECUTED, a full matrix comparison is required.
"""
from __future__ import annotations

import argparse
import importlib.util
import json
from pathlib import Path

import sympy as sp

HERE = Path(__file__).resolve().parent
CORE_PATH = HERE / "B3-R8问题与边界证书·Problem and Boundary Certificates.py"
LEDGER_PATH = HERE / "B3-R8问题与边界台账.json"
spec = importlib.util.spec_from_file_location("b3_r8_core_for_matrix", CORE_PATH)
CORE = importlib.util.module_from_spec(spec)
assert spec.loader is not None
spec.loader.exec_module(CORE)
R8 = json.loads(LEDGER_PATH.read_text(encoding="utf-8"))
R7 = CORE.R7
DIMS = ["exact_statement", "source_date", "attempted_path_replay",
        "partial_result_replay", "non_entailment_guard"]
QIDS = [f"B3-Q-{i:02d}" for i in range(1, 9)]
CORE_TESTS = {
    "B3-Q-01": CORE.dm76, "B3-Q-02": CORE.dm77, "B3-Q-03": CORE.dm78,
    "B3-Q-04": CORE.dm79, "B3-Q-05": CORE.dm80, "B3-Q-06": CORE.dm81,
    "B3-Q-07": CORE.dm82, "B3-Q-08": CORE.dm83,
}
REASON = {
    "exact_statement": "2026-12-08 实际执行：精确命题、参数范围与退化边界／actually executed: exact proposition, parameter range and degeneracy boundary",
    "source_date": "2026-12-08 实际执行：来源回指、核查日期与动态快照日期／actually executed: source backreference, checking date and dynamic-snapshot date",
    "attempted_path_replay": "2026-12-08 实际执行：该卡已试路径独立重放／actually executed: independent replay of this card's attempted path",
    "partial_result_replay": "2026-12-08 实际执行：已知部分结果独立重放／actually executed: independent replay of known partial results",
    "non_entailment_guard": "2026-12-08 实际执行：不可推出项与范围阻止守卫／actually executed: non-entailment and scope-blocker guards",
}
STATEMENT_TOKENS = {
    "B3-Q-01": ["精确命题", "T04-O03", "共同定义域", "antipedal"],
    "B3-Q-02": ["X(1)—X(18)", "2026-12-07", "十八条", "不创建重复对象"],
    "B3-Q-03": ["浮点残差", "精确符号化简", "e²", "e≠0"],
    "B3-Q-04": ["xyz≠0", "T[x:y:z]", "当且仅当", "对合"],
    "B3-Q-05": ["H_K", "K(u,v)", "b=c", "等边"],
    "B3-Q-06": ["非零系数三元组", "xyz≠0", "等角共轭", "L:"],
    "B3-Q-07": ["定义域 D", "齐次次数 h", "F_f", "本轮只冻结"],
    "B3-Q-08": ["有限构造程序", "量词自由", "有理系数", "不调用通用量词消去"],
}
GUARD = {
    "B3-Q-01": ("B3-R8-C001", "NEW_PROBLEM", "不得把", "全世界尚未解决"),
    "B3-Q-02": ("B3-R8-C009", "OUT_OF_SCOPE", "不固定", "永久中心总数"),
    "B3-Q-03": ("B3-R8-C019", "NOT_REGISTERED", "不把", "所有计算机发现"),
    "B3-Q-04": ("B3-R8-C015", "OUT_OF_SCOPE", "不推出", "分类"),
    "B3-Q-05": ("B3-R8-C014", "OUT_OF_SCOPE", "不把", "任意三次曲线"),
    "B3-Q-06": ("B3-R8-C015", "OUT_OF_SCOPE", "不生成", "所有特殊圆锥曲线"),
    "B3-Q-07": ("B3-R8-C016", "OUT_OF_SCOPE", "不宣布", "可判定性"),
    "B3-Q-08": ("B3-R8-C018", "JUNCTION_ONLY", "不宣布通用 RCF", "completeness"),
}


def card(qid):
    return next(c for c in R8["cards"] if c["id"] == qid)


def candidate(cid):
    return next(c for c in R8["candidates"] if c["candidate_id"] == cid)


def exact_statement(qid):
    q = card(qid)
    for token in STATEMENT_TOKENS[qid]:
        CORE.require(token in q["definition"] or token in q["domain"], f"{qid} exact-statement token {token}")
    CORE.require(q["domain"] and q["degeneracy"], f"{qid} domain and degeneracy")
    CORE.require("／" in q["definition"] and "／" in q["domain"], f"{qid} bilingual statement")
    CORE.require(q["kind"] == "PROBLEM" and q["id"] == qid, f"{qid} stable identity")
    return ["required proposition tokens present", "parameter range and degeneracy boundary present",
            "Chinese/English exact statement mirror present"]


def source_date(qid):
    q = card(qid)
    p = q["problem"]
    CORE.require(p["checked_at"] == CORE.DATE, f"{qid} checked_at")
    CORE.require(CORE.DATE in q["revision"] and q["sources"], f"{qid} revision and sources")
    CORE.require(p["search_scope"] and p["attempted_paths"], f"{qid} actual scope/path fields")
    tests = ["checking date and revision date", "nonempty source and search-scope backreferences"]
    if qid == "B3-Q-01":
        CORE.require("2026-12-08" in p["search_scope"] and "未检索未冻结" in p["search_scope"], "Q01 dated scope")
        tests.append("open-status date and unfrozen-source exclusion")
    elif qid == "B3-Q-02":
        aliases = [a for a in R7["alias_index"] if a["kind"] == "DATED_ETC_ALIAS"]
        CORE.require(len(aliases) == 14 and all(a["access_date"] == "2026-12-07" for a in aliases), "Q02 source dates")
        CORE.require("未刷新网页" in p["search_scope"], "Q02 no web refresh")
        tests.append("fourteen source snapshots dated 2026-12-07; no 2026-12-08 refresh claimed")
    elif qid in {"B3-Q-04", "B3-Q-05", "B3-Q-06"}:
        CORE.require(any("B3-DM-71" in s for s in q["sources"]), f"{qid} R7 certificate source")
        tests.append("R7 B3-DM-71 backreference and R8 checking date")
    elif qid in {"B3-Q-07", "B3-Q-08"}:
        CORE.require(any("Survey" in s for s in q["sources"]), f"{qid} Survey junction source")
        tests.append("Survey junction backreference; no external algorithm source invented")
    else:
        CORE.require(any("B3-DM-74" in s for s in q["sources"]), "Q03 R7 evidence source")
        tests.append("R7 B3-DM-74 evidence-separation backreference")
    return tests


def attempted_path(qid):
    test = CORE_TESTS[qid]
    message = test()
    return [f"{test.__name__} independently executed", message]


def partial_result(qid):
    if qid == "B3-Q-01":
        relation = next(r for r in R7["relations"] if r["relation_id"] == "B3-R7-REL-003")
        CORE.require(relation["members"] == ["T04-O03", "T04-O06"], "Q01 REL-003 members")
        CORE.require(relation["type"] == "DEFINITION_EQUIVALENCE_AT_PARAMETER", "Q01 parameter-only result")
        CORE.require("PENDING_EQUIVALENCE" in relation["non_entailment"], "Q01 naming gap remains")
        return ["R7 REL-003 parameter equivalence located", "external naming PENDING_EQUIVALENCE preserved"]
    if qid == "B3-Q-02":
        aliases = [a for a in R7["alias_index"] if a["kind"] == "DATED_ETC_ALIAS"]
        exclusions = [c for c in R7["candidates"] if c["candidate_id"] in {"B3-R7-C103", "B3-R7-C104", "B3-R7-C105", "B3-R7-C106"}]
        CORE.require(len(aliases) == 14 and len(exclusions) == 4, "Q02 partial-result totals")
        CORE.require(all(c["decision"] == "OUT_OF_SCOPE" for c in exclusions), "Q02 exclusion decisions")
        return ["fourteen aliases independently recounted", "four exclusions independently recounted"]
    if qid == "B3-Q-03":
        e = sp.symbols("e", nonzero=True)
        residual = sp.expand((1 + e) ** 2 - (1 + 2 * e))
        CORE.require(residual == e ** 2, "Q03 exact residual")
        value = residual.subs(e, sp.Rational(1, 10 ** 8))
        CORE.require(value == sp.Rational(1, 10 ** 16) and value != 0, "Q03 exact nonzero value")
        return ["symbolic residual e^2", "exact residual 1/10^16 is nonzero"]
    if qid == "B3-Q-04":
        point = [sp.Integer(1), sp.Integer(2), sp.Rational(-2, 3)]
        E = lambda X: sp.expand(X[0] * X[1] + X[1] * X[2] + X[2] * X[0])
        image = CORE.principal_domain([point[1] * point[2], point[2] * point[0], point[0] * point[1]])
        CORE.require(E(point) == 0 and sum(image) == 0, "Q04 finite two-way witness")
        second = [image[1] * image[2], image[2] * image[0], image[0] * image[1]]
        CORE.require(CORE.same_projective(second, point), "Q04 finite involution witness")
        return ["finite point 1:2:-2/3 lies on E and its image on the line at infinity", "finite involution replay"]
    if qid == "B3-Q-05":
        # SA=1, SB=SC=2 gives H=x(y-z); K(0,1)=4:2:2.
        H = lambda X: sp.expand(X[0] * (X[1] - X[2]))
        K = [4, 2, 2]
        other_branch = [0, 1, 1]
        CORE.require(H(K) == 0 and H(other_branch) == 0, "Q05 finite zero-set branches")
        CORE.require(not CORE.same_projective(K, other_branch), "Q05 parameter image is not the other branch")
        return ["finite isosceles H=x(y-z) checked on both branches", "K(0,1)=4:2:2 distinguished from 0:1:1"]
    if qid == "B3-Q-06":
        x, y, z, a2, b2, c2 = 1, 2, 3, 4, 9, 16
        p, q, r = -1, 2, 3
        image = [sp.Rational(a2, x), sp.Rational(b2, y), sp.Rational(c2, z)]
        conic = sp.expand(p * image[1] * image[2] + q * image[2] * image[0] + r * image[0] * image[1])
        line = p * sp.Rational(x, a2) + q * sp.Rational(y, b2) + r * sp.Rational(z, c2)
        CORE.require(line == sp.Rational(109, 144), "Q06 nontrivial finite line")
        CORE.require(conic == sp.Rational(218, 3) and conic == 96 * line, "Q06 exact finite conic identity")
        return ["mixed-sign finite line equals 109/144", "finite conic equals 218/3 = 96 times the line"]
    if qid == "B3-Q-07":
        example = (2, 3, 4)
        output = tuple(x ** 2 for x in example)
        scaled = tuple((2 * x) ** 2 for x in example)
        CORE.require(output == (4, 9, 16), "Q07 a^2 output")
        CORE.require(scaled == tuple(4 * x for x in output), "Q07 finite homogeneity")
        CORE.require(example[0] + example[1] == 5 and example[0] + example[2] == 6, "Q07 exact counterexample")
        return ["a^2 gives 4:9:16 and scaled output 16:36:64", "a+b gives 5 versus 6 after interchange"]
    if qid == "B3-Q-08":
        passed, certificate = CORE.verify_circumcenter_fragment([1, 3], [2, 1])
        CORE.require(passed and certificate["distances"] == [5, 5, 5], "Q08 finite exact certificate")
        CORE.require(certificate["cross"] == 12 and certificate["bisectors"] == (0, 0), "Q08 construction conditions")
        return ["fixed rational circumcenter verification true", "cross=12, both bisectors zero, all squared distances five"]
    raise AssertionError(qid)


def non_entailment(qid):
    q = card(qid)
    cid, decision, phrase_zh, phrase_tail = GUARD[qid]
    c = candidate(cid)
    decision_ok = c["decision"] == decision and (qid == "B3-Q-01" or c["target"] is None)
    CORE.require(decision_ok, f"{qid} boundary decision")
    CORE.require(phrase_zh in q["non_entailments"] and phrase_tail in q["non_entailments"], f"{qid} explicit non-entailment")
    CORE.require("不授予" in R8["scope"]["stop_line"] and "不进入 R9" in R8["scope"]["stop_line"], f"{qid} global no-rating stop line")
    tests = [f"{cid} remains {decision}", "card-specific forbidden inference present", "global no-rating and no-R9 stop line"]
    if qid == "B3-Q-01":
        CORE.require(R8["rating_blockers"][0]["candidate_id"] == "B3-R7-C119", "Q01 R9 blocker")
        tests.append("B3-R7-C119 remains an R9 blocker")
    if qid in {"B3-Q-07", "B3-Q-08"}:
        CORE.require(q["status"] == "FUTURE_L3_CANDIDATE_SPEC", f"{qid} not an implemented algorithm")
        tests.append("future specification is not an implemented algorithm")
    return tests


HANDLERS = {
    "exact_statement": exact_statement,
    "source_date": source_date,
    "attempted_path_replay": attempted_path,
    "partial_result_replay": partial_result,
    "non_entailment_guard": non_entailment,
}


def execute_matrix():
    by_card = {}
    for qid in QIDS:
        by_card[qid] = {}
        for dimension in DIMS:
            # Every cell calls its own handler; none is inferred from a neighboring pass.
            tests = HANDLERS[dimension](qid)
            CORE.require(tests and all(isinstance(t, str) and t for t in tests), f"{qid}/{dimension} actual tests")
            by_card[qid][dimension] = {"status": "EXECUTED", "tests": tests, "reason": REASON[dimension]}
            print(f"B3-DM-85 {qid}/{dimension} PASS | {len(tests)} checks")
    result = {"dimensions": DIMS, "by_card": by_card,
              "summary": {"EXECUTED": 40, "PLANNED": 0, "TOTAL": 40,
                          "status": "ALL_CELLS_ACTUALLY_EXECUTED_BY_B3_DM_85"}}
    return result


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--results", type=Path, help="optional path for the recomputed matrix JSON")
    args = parser.parse_args()
    result = execute_matrix()
    stored = R8["test_matrix"]
    if stored.get("summary", {}).get("status") != "AWAITING_B3_DM_85":
        CORE.require(stored == result, "stored matrix must equal the independently recomputed matrix")
    if args.results:
        args.results.parent.mkdir(parents=True, exist_ok=True)
        args.results.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("B3-DM-85 PASS | EXECUTED 40 | PLANNED 0 | TOTAL 40")
    print("Every cell was individually evaluated; no R7 link or group certificate was counted as an R8 cell.")
    print("FINITE CASES ARE NOT GENERAL PROOFS | NO DECIDABILITY THEOREM | NO RATING | NO R9")


if __name__ == "__main__":
    main()
