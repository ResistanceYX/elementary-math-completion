#!/usr/bin/env python3
"""Round 4 expanded adversarial, replay and mutation audit for L3-A-CDS."""

from __future__ import annotations

import argparse
import hashlib
import importlib.util
import itertools
import json
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIRECTION = HERE.parent
DECIDER = HERE / "第三轮统一判定器·Round 3 Unified Decision Procedure.py"
R3_VERIFIER = HERE / "第三轮对抗验证·Round 3 Adversarial Verification.py"
R3_LOG = HERE / "第三轮对抗验证日志·Round 3 Adversarial Verification Log.json"
R3_REPLAY = HERE / "第四轮第三轮重放日志·Round 4 Third-Round Replay Log.json"
SPEC = importlib.util.spec_from_file_location("cds_r4_decider", DECIDER)
cds = importlib.util.module_from_spec(SPEC)
sys.modules["cds_r4_decider"] = cds
SPEC.loader.exec_module(cds)


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Audit:
    def __init__(self):
        self.records: list[dict] = []
        self.failures: list[dict] = []

    def record(self, group: str, name: str, expected: str, actual: str, **extra) -> None:
        row = {"group": group, "name": name, "expected": expected, "actual": actual, **extra}
        self.records.append(row)
        if actual != expected:
            self.failures.append(row)

    def case(self, group: str, name: str, document: dict, expected: str) -> None:
        result = cds.decide_document(document)
        self.record(
            group,
            name,
            expected,
            result["status"],
            final_query=result.get("final_query"),
            translation_sha256=result.get("translation_sha256"),
            reason=result.get("reason", ""),
        )


def expanded_manual(audit: Audit) -> None:
    one = {"rules": [[1]], "C": "true"}
    two = {"rules": [[1], [1]], "C": "true"}
    nonconvex = {"rules": [[2]], "C": "x0=0 or x0=2"}
    bounded = {"rules": [[1], [1]], "C": "x0+x1<=2"}
    cases = [
        ("nonconvex_C_present", nonconvex, "C(2)", "TRUE"),
        ("nonconvex_exact_values", nonconvex, "G(2,1) and R(2,1) and W(2)", "TRUE"),
        ("nonconvex_move", nonconvex, "M(2,0) and O(2,0)", "TRUE"),
        ("nonconvex_hole", nonconvex, "C(1)", "FALSE"),
        ("nonconvex_no_move_to_hole", nonconvex, "not M(2,1)", "TRUE"),
        (
            "large_valid_coordinate",
            {"rules": [[1]], "C": "x0<=100 or x0=101"},
            "G(101,1) and R(101,101)",
            "TRUE",
        ),
        (
            "large_coordinate_closure_violation",
            {"rules": [[1]], "C": "x0<=100 or x0=102"},
            "true",
            "INVALID_NOT_SUCCESSOR_CLOSED",
        ),
        (
            "quantified_empty_C",
            {"rules": [[1]], "C": "exists q. x0=q and x0<0"},
            "true",
            "INVALID_EMPTY_POSITION_SET",
        ),
        (
            "quantified_even_rank",
            {"rules": [[2]], "C": "exists q. x0=2*q"},
            "forall x0 q. (C(x0) and x0=2*q) -> R(x0,q)",
            "TRUE",
        ),
        (
            "four_pile_exact_values",
            {"rules": [[1], [2], [1, 2], [2, 4]], "C": "x0+x1+x2+x3<=4"},
            "G(1,1,1,1,0) and R(1,1,1,1,2) and not W(1,1,1,1)",
            "TRUE",
        ),
        (
            "G_functional",
            two,
            "forall x0 x1 k1 k2. G(x0,x1,k1) and G(x0,x1,k2) -> k1=k2",
            "TRUE",
        ),
        (
            "R_functional",
            two,
            "forall x0 x1 r1 r2. R(x0,x1,r1) and R(x0,x1,r2) -> r1=r2",
            "TRUE",
        ),
        ("G_total_on_C", two, "forall x0 x1. exists k. G(x0,x1,k)", "TRUE"),
        ("R_total_on_C", two, "forall x0 x1. exists r. R(x0,x1,r)", "TRUE"),
        ("W_iff_exists_O_one", one, "forall x0. W(x0) <-> exists y0. O(x0,y0)", "TRUE"),
        (
            "W_iff_exists_O_two",
            two,
            "forall x0 x1. W(x0,x1) <-> exists y0 y1. O(x0,x1,y0,y1)",
            "TRUE",
        ),
        (
            "O_characterization",
            bounded,
            "forall x0 x1 y0 y1. O(x0,x1,y0,y1) <-> (M(x0,x1,y0,y1) and W(x0,x1) and not W(y0,y1))",
            "TRUE",
        ),
        (
            "rank_zero_terminal",
            two,
            "forall x0 x1. R(x0,x1,0) <-> not (exists y0 y1. M(x0,x1,y0,y1))",
            "TRUE",
        ),
        ("grundy_zero_not_rank_zero", one, "forall x0. G(x0,0) <-> R(x0,0)", "FALSE"),
        ("nonterminal_P_position", one, "G(2,0) and R(2,2) and not W(2)", "TRUE"),
        ("bounded_grundy_range", one, "forall x0. not G(x0,2)", "TRUE"),
        ("two_pile_xor_range", two, "forall x0 x1 k. G(x0,x1,k) -> k<=1", "TRUE"),
        ("two_pile_xor_zero", two, "G(1,1,0)", "TRUE"),
        ("two_pile_xor_one", two, "G(1,0,1)", "TRUE"),
        ("losing_source_no_O", two, "not O(1,1,0,1)", "TRUE"),
        ("winning_source_O", two, "O(1,0,0,0)", "TRUE"),
        (
            "nested_shadowing",
            one,
            "forall x0. exists k. G(x0,k) and (forall x0. exists q. R(x0,q))",
            "TRUE",
        ),
        ("C_excluded_middle", bounded, "forall x0 x1. C(x0,x1) or not C(x0,x1)", "TRUE"),
    ]
    for name, base, sentence, expected in cases:
        document = dict(base)
        document["sentence"] = sentence
        audit.case("expanded_manual", name, document, expected)

    deep = "R(v0,v0)"
    for i in reversed(range(14)):
        deep = f"{'forall' if i % 2 == 0 else 'exists'} v{i}. {deep}"
    audit.case("quantifier_stress", "fourteen_alternating_quantifiers", dict(one, sentence=deep), "TRUE")
    audit.case(
        "quantifier_stress",
        "forty_negations",
        dict(one, sentence="not " * 40 + "G(1,1)"),
        "TRUE",
    )
    audit.case(
        "quantifier_stress",
        "forty_one_negations",
        dict(one, sentence="not " * 41 + "G(1,1)"),
        "FALSE",
    )


def is_move(source, target, rules) -> bool:
    return any(
        source[i] == target[i] + s
        and all(source[j] == target[j] for j in range(len(rules)) if j != i)
        for i, rule in enumerate(rules)
        for s in rule
    )


def expanded_direct_semantics(audit: Audit) -> None:
    rules = ((1, 3), (2,), (1, 2, 4))
    c_text = "x0+x1+x2<=4"
    predicate = lambda x: sum(x) <= 4
    positions = [x for x in itertools.product(range(5), repeat=3) if predicate(x)]
    sources = [x for x in positions if sum(x) <= 2]
    targets = list(itertools.product(range(4), repeat=3))

    def successors(position):
        return tuple(
            target
            for i, rule in enumerate(rules)
            for s in rule
            if position[i] >= s
            for target in [position[:i] + (position[i] - s,) + position[i + 1 :]]
            if predicate(target)
        )

    @lru_cache(maxsize=None)
    def grundy(position):
        values = {grundy(y) for y in successors(position)}
        result = 0
        while result in values:
            result += 1
        return result

    @lru_cache(maxsize=None)
    def rank(position):
        return max((1 + rank(y) for y in successors(position)), default=0)

    @lru_cache(maxsize=None)
    def win(position):
        return any(not win(y) for y in successors(position))

    for position in positions:
        args = ",".join(map(str, position))
        w = f"W({args})" if win(position) else f"not W({args})"
        sentence = f"G({args},{grundy(position)}) and R({args},{rank(position)}) and {w}"
        audit.case(
            "expanded_direct_points",
            f"three_pile:{position}",
            {"rules": [list(r) for r in rules], "C": c_text, "sentence": sentence},
            "TRUE",
        )
    for source in sources:
        source_args = ",".join(map(str, source))
        atoms = []
        for target in targets:
            target_args = ",".join(map(str, target))
            move = predicate(target) and is_move(source, target, rules)
            winning_move = move and win(source) and not win(target)
            m = f"M({source_args},{target_args})"
            o = f"O({source_args},{target_args})"
            atoms.append(m if move else f"not {m}")
            atoms.append(o if winning_move else f"not {o}")
        audit.case(
            "expanded_direct_edges",
            f"three_pile:{source}",
            {
                "rules": [list(r) for r in rules],
                "C": c_text,
                "sentence": " and ".join(f"({atom})" for atom in atoms),
            },
            "TRUE",
        )


class BuggyWTranslator(cds.Translator):
    def relation_body(self, name, variables):
        if name == "W":
            positions = tuple(cds.Var(v) for v in variables[: self.m])
            return cds.Not(cds.Pred("G", positions + (cds.Const(0),)))
        return super().relation_body(name, variables)


class BuggyRankTranslator(cds.Translator):
    def relation_body(self, name, variables):
        if name == "R":
            positions = tuple(cds.Var(v) for v in variables[: self.m])
            return cds.conj(
                [cds.Pred("C", positions), cds.eq(cds.Var(variables[self.m]), cds.Const(0))]
            )
        return super().relation_body(name, variables)


class BuggyGrundyTranslator(cds.Translator):
    def relation_body(self, name, variables):
        if name == "G":
            positions = tuple(cds.Var(v) for v in variables[: self.m])
            return cds.conj(
                [cds.Pred("C", positions), cds.eq(cds.Var(variables[self.m]), cds.Const(0))]
            )
        return super().relation_body(name, variables)


class BuggyMoveTranslator(cds.Translator):
    def relation_body(self, name, variables):
        if name == "M":
            source = variables[: self.m]
            target = variables[self.m :]
            moves = []
            for i, rule in enumerate(self.rules):
                for s in rule:
                    moves.append(
                        cds.conj(
                            [cds.eq(cds.Var(source[i]), cds.Add(cds.Var(target[i]), cds.Const(s)))]
                            + [
                                cds.eq(cds.Var(target[j]), cds.Var(source[j]))
                                for j in range(self.m)
                                if j != i
                            ]
                        )
                    )
            return cds.disj(moves)
        return super().relation_body(name, variables)


def mutation_audit(audit: Audit) -> None:
    cases = [
        (
            "E_R1_01_W_without_C",
            BuggyWTranslator,
            {"rules": [[1], [1]], "C": "x0+x1<=2", "sentence": "not W(3,0)"},
        ),
        (
            "rank_forced_zero",
            BuggyRankTranslator,
            {"rules": [[1]], "C": "true", "sentence": "forall x0. R(x0,x0)"},
        ),
        (
            "grundy_forced_zero",
            BuggyGrundyTranslator,
            {"rules": [[1]], "C": "true", "sentence": "G(1,1)"},
        ),
        (
            "move_without_C",
            BuggyMoveTranslator,
            {"rules": [[1], [1]], "C": "x0+x1<=2", "sentence": "not M(3,0,2,0)"},
        ),
    ]
    original = cds.Translator
    for name, mutant, document in cases:
        correct = cds.decide_document(document)["status"]
        try:
            cds.Translator = mutant
            mutated = cds.decide_document(document)["status"]
        finally:
            cds.Translator = original
        killed = correct == "TRUE" and mutated == "FALSE"
        audit.record(
            "mutation_detection",
            name,
            "KILLED",
            "KILLED" if killed else "SURVIVED",
            correct_status=correct,
            mutated_status=mutated,
        )


def replay_round_three(audit: Audit) -> None:
    completed = subprocess.run(
        [sys.executable, str(R3_VERIFIER), "--output", str(R3_REPLAY)],
        capture_output=True,
        text=True,
        timeout=300,
    )
    identical = (
        completed.returncode == 0
        and R3_REPLAY.is_file()
        and R3_REPLAY.read_bytes() == R3_LOG.read_bytes()
    )
    audit.record(
        "round_3_replay",
        "full_162_case_replay",
        "BYTE_IDENTICAL",
        "BYTE_IDENTICAL" if identical else "MISMATCH",
        returncode=completed.returncode,
        replay_sha256=sha(R3_REPLAY) if R3_REPLAY.is_file() else None,
        original_sha256=sha(R3_LOG),
    )


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    audit = Audit()
    expanded_manual(audit)
    expanded_direct_semantics(audit)
    mutation_audit(audit)
    replay_round_three(audit)

    groups: dict[str, dict] = {}
    for row in audit.records:
        bucket = groups.setdefault(row["group"], {"cases": 0, "passed": 0, "failed": 0})
        bucket["cases"] += 1
        passed = row["actual"] == row["expected"]
        bucket["passed" if passed else "failed"] += 1
    report = {
        "schema": "L3-A-CDS-R4-COMPREHENSIVE-AUDIT-v1",
        "date": "2026-12-07",
        "status": "R4_FINAL_EVIDENCE_AUDIT_PASS" if not audit.failures else "R4_FINAL_EVIDENCE_AUDIT_FAIL",
        "decider_sha256": sha(DECIDER),
        "r3_verifier_sha256": sha(R3_VERIFIER),
        "r4_auditor_sha256": sha(Path(__file__)),
        "cases": len(audit.records),
        "group_counts": groups,
        "failures": audit.failures,
        "records": audit.records,
        "mutation_scope": "Mutants are injected only in memory and removed after each case; production source files are unchanged.",
        "replay_scope": "The complete Round 3 verification suite is rerun in a fresh process and compared byte-for-byte.",
        "evidence_scope": "This program audits evidence and implementation fidelity. It does not itself award scoped L3 and is not external peer review.",
        "local_L3_awarded_by_this_program": False,
    }
    payload = json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(payload, encoding="utf-8")
    print(
        json.dumps(
            {
                "status": report["status"],
                "cases": report["cases"],
                "group_counts": groups,
                "failures": len(audit.failures),
                "output": str(args.output),
            },
            ensure_ascii=False,
            sort_keys=True,
        )
    )
    return 0 if not audit.failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
