#!/usr/bin/env python3
"""Independent adversarial verification for the Round 3 unified decider."""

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
DECIDER_PATH = HERE / "第三轮统一判定器·Round 3 Unified Decision Procedure.py"
SPEC = importlib.util.spec_from_file_location("cds_r3_decider", DECIDER_PATH)
cds = importlib.util.module_from_spec(SPEC)
sys.modules["cds_r3_decider"] = cds
SPEC.loader.exec_module(cds)


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


class Verification:
    def __init__(self):
        self.records: list[dict] = []
        self.failures: list[dict] = []

    def case(self, group: str, name: str, document: dict, expected: str, backend=None) -> dict:
        result = cds.decide_document(document, backend)
        actual = result["status"]
        record = {
            "group": group,
            "name": name,
            "expected": expected,
            "actual": actual,
            "final_query": result.get("final_query"),
            "translation_sha256": result.get("translation_sha256"),
            "reason": result.get("reason", ""),
        }
        self.records.append(record)
        if actual != expected:
            self.failures.append(record)
        return result


def manual_cases(v: Verification) -> None:
    one = {"rules": [[1]], "C": "true"}
    two = {"rules": [[1], [1]], "C": "true"}
    bounded = {"rules": [[1], [1]], "C": "x0+x1 <= 2"}
    cases = [
        ("rank_identity", one, "forall x0. R(x0, x0)", "TRUE"),
        ("grundy_parity", one, "forall x0. G(x0, 0) <-> exists q. x0 = 2*q", "TRUE"),
        ("win_iff_nonzero", one, "forall x0. W(x0) <-> not G(x0, 0)", "TRUE"),
        ("some_win", one, "exists x0. W(x0)", "TRUE"),
        ("not_all_win", one, "forall x0. W(x0)", "FALSE"),
        ("two_pile_rank", two, "forall x0 x1. R(x0, x1, x0+x1)", "TRUE"),
        (
            "two_pile_xor_parity",
            two,
            "forall x0 x1. G(x0,x1,0) <-> ((exists q0. x0=2*q0) <-> (exists q1. x1=2*q1))",
            "TRUE",
        ),
        ("no_uniform_grundy", one, "exists k. forall x0. G(x0,k)", "FALSE"),
        ("each_has_grundy", one, "forall x0. exists k. G(x0,k)", "TRUE"),
        (
            "mixed_quantifier_false",
            one,
            "forall x0. exists k. G(x0,k) and forall x1. G(x1,k)",
            "FALSE",
        ),
        ("quantifier_names_q_r", one, "forall q. exists r. R(q,r)", "TRUE"),
        (
            "division_name_pressure",
            one,
            "forall x0. exists q. exists r. x0=q+r and R(x0,q)",
            "TRUE",
        ),
        (
            "compound_term_rank",
            one,
            "forall x0. exists q. q=0 and R(x0,x0+q)",
            "TRUE",
        ),
        ("comma_quantifiers", two, "forall x0, x1. R(x0,x1,x0+x1)", "TRUE"),
        ("shadowing_true", one, "exists k. forall x0. exists x0. G(x0,k)", "TRUE"),
        ("compound_argument", one, "G(1+1,0)", "TRUE"),
        ("impossible_grundy_target", one, "G(2,2)", "FALSE"),
        ("impossible_rank_target", one, "R(2,1)", "FALSE"),
        ("move_direction_true", one, "M(1,0)", "TRUE"),
        ("move_direction_false", one, "M(0,1)", "FALSE"),
        ("winning_move_true", one, "O(1,0)", "TRUE"),
        ("winning_move_false", one, "O(2,1)", "FALSE"),
        ("outside_W_erratum", bounded, "not W(3,0)", "TRUE"),
        ("outside_G", bounded, "not G(3,0,0)", "TRUE"),
        ("outside_R", bounded, "not R(3,0,3)", "TRUE"),
        ("outside_M", bounded, "not M(3,0,2,0)", "TRUE"),
        ("outside_O", bounded, "not O(3,0,2,0)", "TRUE"),
        ("W_implies_C", bounded, "forall x0 x1. W(x0,x1) -> C(x0,x1)", "TRUE"),
        (
            "G_implies_C",
            bounded,
            "forall x0 x1 k. G(x0,x1,k) -> C(x0,x1)",
            "TRUE",
        ),
        (
            "quantified_C",
            {"rules": [[2], [1, 2]], "C": "x0+x1<=4 and (forall z. z>=0 -> x0<=x0+z)"},
            "forall x0 x1. C(x0,x1) -> exists r. R(x0,x1,r)",
            "TRUE",
        ),
        ("C_false_outside", bounded, "C(3,0)", "FALSE"),
        ("natural_nonnegative", one, "forall x. x>=0", "TRUE"),
        ("no_negative_witness", one, "exists x. x<0", "FALSE"),
        ("empty_C", {"rules": [[1]], "C": "false"}, "true", "INVALID_EMPTY_POSITION_SET"),
        (
            "not_closed_C",
            {"rules": [[1], [1]], "C": "x0=1 and x1=0"},
            "true",
            "INVALID_NOT_SUCCESSOR_CLOSED",
        ),
        ("free_sentence", one, "W(x0)", "INVALID_INPUT"),
        ("variable_multiplication", one, "exists x y. x*y=1", "INVALID_INPUT"),
        ("unknown_relation", one, "P(0)", "INVALID_INPUT"),
        ("hidden_unknown_relation", one, "false and P(0)", "INVALID_INPUT"),
        ("hidden_free_variable", one, "false and W(x0)", "INVALID_INPUT"),
        ("duplicate_quantifier_binding", one, "exists x x. x=0", "INVALID_INPUT"),
        ("wrong_arity", one, "W(0,0)", "INVALID_INPUT"),
        (
            "shadowed_coordinate_inside_C",
            {"rules": [[2]], "C": "x0<=4 and (exists x0. x0=0)"},
            "forall x0. C(x0) -> exists r. R(x0,r)",
            "TRUE",
        ),
        ("bad_rules", {"rules": [[]], "C": "true"}, "true", "INVALID_INPUT"),
        ("mixed_bad_rule", {"rules": [[1, "a"]], "C": "true"}, "true", "INVALID_INPUT"),
    ]
    for name, base, sentence, expected in cases:
        document = dict(base)
        document["sentence"] = sentence
        v.case("manual_and_syntax", name, document, expected)


class UnknownBackend:
    version = "INJECTED_UNKNOWN_BACKEND"

    def __init__(self, statuses):
        self.statuses = iter(statuses)

    def check_closed(self, formula):
        status = next(self.statuses)
        return cds.QueryResult(status, "injected_unknown" if status == "unknown" else "")


def unknown_cases(v: Verification) -> None:
    base = {"rules": [[1]], "C": "true", "sentence": "true"}
    v.case(
        "unknown_discipline",
        "nonempty_unknown",
        base,
        "UNKNOWN_INPUT_NONEMPTY",
        UnknownBackend(["unknown"]),
    )
    v.case(
        "unknown_discipline",
        "closure_unknown",
        base,
        "UNKNOWN_SUCCESSOR_CLOSED",
        UnknownBackend(["sat", "unknown"]),
    )
    v.case(
        "unknown_discipline",
        "final_unknown",
        base,
        "UNKNOWN",
        UnknownBackend(["sat", "unsat", "unknown"]),
    )


def is_move(source: tuple[int, ...], target: tuple[int, ...], rules) -> bool:
    for i, rule in enumerate(rules):
        for s in rule:
            if source[i] == target[i] + s and all(
                source[j] == target[j] for j in range(len(rules)) if j != i
            ):
                return True
    return False


def finite_family_cases(v: Verification) -> None:
    families = [
        {
            "name": "unbounded_two_pile",
            "rules": ((1,), (1,)),
            "C": "true",
            "predicate": lambda x: True,
            "positions": list(itertools.product(range(5), repeat=2)),
            "edge_sources": list(itertools.product(range(3), repeat=2)),
            "targets": list(itertools.product(range(3), repeat=2)),
        },
        {
            "name": "even_bounded_two_pile",
            "rules": ((2,), (1, 2)),
            "C": "x0+x1<=5 and exists q. x0=2*q",
            "predicate": lambda x: x[0] % 2 == 0 and sum(x) <= 5,
            "positions": list(itertools.product(range(5), range(6))),
            "edge_sources": None,
            "targets": list(itertools.product(range(5), range(6))),
        },
        {
            "name": "bounded_three_pile",
            "rules": ((1,), (2,), (1, 2)),
            "C": "x0+x1+x2<=3",
            "predicate": lambda x: sum(x) <= 3,
            "positions": list(itertools.product(range(4), repeat=3)),
            "edge_sources": None,
            "targets": list(itertools.product(range(3), repeat=3)),
        },
    ]
    for family in families:
        rules = family["rules"]
        predicate = family["predicate"]
        legal_positions = [x for x in family["positions"] if predicate(x)]
        edge_sources = (
            legal_positions
            if family["edge_sources"] is None
            else [x for x in family["edge_sources"] if predicate(x)]
        )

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
        def direct_grundy(position):
            values = {direct_grundy(y) for y in successors(position)}
            result = 0
            while result in values:
                result += 1
            return result

        @lru_cache(maxsize=None)
        def direct_rank(position):
            return max((1 + direct_rank(y) for y in successors(position)), default=0)

        @lru_cache(maxsize=None)
        def direct_win(position):
            return any(not direct_win(y) for y in successors(position))

        for position in legal_positions:
            args = ",".join(map(str, position))
            grundy = direct_grundy(position)
            rank = direct_rank(position)
            winning = direct_win(position)
            win_atom = f"W({args})" if winning else f"not W({args})"
            sentence = f"G({args},{grundy}) and R({args},{rank}) and {win_atom}"
            document = {"rules": [list(r) for r in rules], "C": family["C"], "sentence": sentence}
            v.case(
                "finite_point_semantics",
                f"{family['name']}:G_R_W:{position}",
                document,
                "TRUE",
            )

        for source in edge_sources:
            source_args = ",".join(map(str, source))
            atoms: list[str] = []
            for target in family["targets"]:
                target_args = ",".join(map(str, target))
                move = predicate(source) and predicate(target) and is_move(source, target, rules)
                winning_move = move and direct_win(source) and not direct_win(target)
                m_atom = f"M({source_args},{target_args})"
                o_atom = f"O({source_args},{target_args})"
                atoms.append(m_atom if move else f"not {m_atom}")
                atoms.append(o_atom if winning_move else f"not {o_atom}")
            document = {
                "rules": [list(r) for r in rules],
                "C": family["C"],
                "sentence": " and ".join(f"({atom})" for atom in atoms),
            }
            v.case(
                "finite_edge_semantics",
                f"{family['name']}:M_O:{source}",
                document,
                "TRUE",
            )


def certificate_cases(v: Verification) -> None:
    rules = [
        tuple(s for s in range(1, 5) if mask & (1 << (s - 1)))
        for mask in range(1, 16)
    ]
    for rule in rules:
        cert = cds.build_certificate(rule)
        limit = 96
        direct: list[int] = []
        for n in range(limit + 1):
            values = {direct[n - s] for s in rule if n >= s}
            value = 0
            while value in values:
                value += 1
            direct.append(value)
        mismatches = 0
        for n in range(limit + 1):
            periodic = (
                cert.values[n]
                if n < cert.N
                else cert.values[cert.N + (n - cert.N) % cert.p]
            )
            mismatches += periodic != direct[n]
        width = max(rule)
        window_equal = (
            cert.values[cert.N : cert.N + width]
            == cert.values[cert.N + cert.p : cert.N + cert.p + width]
        )
        actual = "PASS" if mismatches == 0 and window_equal else f"FAIL:{mismatches}:{window_equal}"
        record = {
            "group": "certificate_independent_semantics",
            "name": f"rule_{rule}",
            "expected": "PASS",
            "actual": actual,
            "N": cert.N,
            "p": cert.p,
            "comparison_points": limit + 1,
        }
        v.records.append(record)
        if actual != "PASS":
            v.failures.append(record)


def cli_case(v: Verification) -> None:
    input_path = Path("/tmp/l3_a_cds_r3_cli_input.json")
    output_path = Path("/tmp/l3_a_cds_r3_cli_output.json")
    document = {"rules": [[1]], "C": "true", "sentence": "forall x0. R(x0,x0)"}
    input_path.write_text(json.dumps(document), encoding="utf-8")
    completed = subprocess.run(
        [sys.executable, str(DECIDER_PATH), "decide", "--input", str(input_path), "--output", str(output_path)],
        capture_output=True,
        text=True,
        timeout=60,
    )
    actual = "ERROR"
    translation_hash = None
    if completed.returncode == 0 and output_path.is_file():
        result = json.loads(output_path.read_text(encoding="utf-8"))
        actual = result["status"]
        translation_hash = result.get("translation_sha256")
    record = {
        "group": "public_cli",
        "name": "decide_entry_point",
        "expected": "TRUE",
        "actual": actual,
        "returncode": completed.returncode,
        "translation_sha256": translation_hash,
    }
    v.records.append(record)
    if actual != "TRUE":
        v.failures.append(record)
    input_path.unlink(missing_ok=True)
    output_path.unlink(missing_ok=True)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True, type=Path)
    args = parser.parse_args()
    verification = Verification()
    manual_cases(verification)
    unknown_cases(verification)
    certificate_cases(verification)
    finite_family_cases(verification)
    cli_case(verification)

    group_counts: dict[str, dict] = {}
    for record in verification.records:
        group = record["group"]
        bucket = group_counts.setdefault(group, {"cases": 0, "passed": 0, "failed": 0})
        bucket["cases"] += 1
        expected = record["expected"]
        actual = record["actual"]
        passed = actual == expected
        bucket["passed" if passed else "failed"] += 1

    report = {
        "schema": "L3-A-CDS-R3-ADVERSARIAL-VERIFICATION-v1",
        "date": "2026-12-07",
        "status": "ROUND_3_ADVERSARIAL_PASS" if not verification.failures else "ROUND_3_ADVERSARIAL_FAIL",
        "decider_sha256": sha(DECIDER_PATH),
        "verification_sha256": sha(Path(__file__)),
        "z3_version": cds.z3.get_version_string(),
        "cases": len(verification.records),
        "public_decide_document_calls": sum(
            1
            for r in verification.records
            if r["group"] in ("manual_and_syntax", "unknown_discipline", "finite_point_semantics", "finite_edge_semantics")
        ),
        "public_cli_calls": sum(1 for r in verification.records if r["group"] == "public_cli"),
        "group_counts": group_counts,
        "failures": verification.failures,
        "records": verification.records,
        "unknown_protocol": "UNKNOWN responses are injected by a scripted backend; this tests status discipline and is not presented as a measured timeout.",
        "semantic_independence": "Finite point and edge expectations come from direct mex, longest-path, win/loss and move recursions, not from the translator's XOR or rank formulas.",
        "general_proof_note": "Round 2 supplies the general proof. These tests assess executable fidelity and do not replace that proof or external review.",
        "local_L3_awarded": False,
    }
    payload = json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(payload, encoding="utf-8")
    print(
        json.dumps(
            {
                "status": report["status"],
                "cases": report["cases"],
                "public_decide_document_calls": report["public_decide_document_calls"],
                "group_counts": group_counts,
                "failures": len(verification.failures),
                "output": str(args.output),
            },
            ensure_ascii=False,
            sort_keys=True,
        )
    )
    return 0 if not verification.failures else 1


if __name__ == "__main__":
    raise SystemExit(main())
