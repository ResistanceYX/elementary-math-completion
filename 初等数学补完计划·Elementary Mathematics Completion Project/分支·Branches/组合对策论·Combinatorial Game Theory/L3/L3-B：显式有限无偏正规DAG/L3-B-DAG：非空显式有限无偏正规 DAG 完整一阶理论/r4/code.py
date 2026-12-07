#!/usr/bin/env python3
"""Round 4 evidence-chain, replay, and scope auditor for L3-B-DAG.

This program supports, but does not itself issue, the final scoped-L3 decision.
It verifies historical artifacts and replays Round 3. It does not turn finite
computation into a new general proof or external independent review.
"""

import sys
sys.dont_write_bytecode = True

import argparse
import copy
import csv
import hashlib
import json
import subprocess
from pathlib import Path

D = Path(__file__).resolve().parent.parent
B = D.parent.parent
V = D / "验证·Verification"


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def rows(path):
    answer = []
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.count("\t") == 2:
            rel, size, digest = line.split("\t")
            answer.append((rel, int(size), digest))
    return answer


def root_hash(row_data):
    payload = "".join(f"{rel}\t{size}\t{digest}\n" for rel, size, digest in row_data).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def check_rows(path, expected_count, expected_root=None):
    row_data = rows(path)
    assert len(row_data) == expected_count, (path.name, len(row_data), expected_count)
    for rel, size, digest in row_data:
        target = B / rel
        assert target.is_file(), rel
        assert target.stat().st_size == size, rel
        assert sha(target) == digest, rel
    actual_root = root_hash(row_data)
    if expected_root is not None:
        assert actual_root == expected_root, (path.name, actual_root)
    return {"file": path.name, "count": expected_count, "root_sha256": actual_root, "all_rows_valid": True}


def check_document(path, required_tokens):
    text = path.read_text(encoding="utf-8")
    for token in required_tokens:
        assert token in text, (path.name, token)
    return {"file": path.name, "bytes": path.stat().st_size, "sha256": sha(path), "required_tokens_present": True}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    output = Path(args.output)
    code_hash = sha(Path(__file__).resolve())

    snapshots = [
        check_rows(V / "第一轮输入文件散列基线·Round 1 Input SHA-256.txt", 143,
                   "c88f15619315a368ca47f9f03d652a94b0b2e5e1ac5630f2c429aa962717f550"),
        check_rows(V / "第二轮输入文件散列基线·Round 2 Input SHA-256.txt", 156,
                   "df92f24276a864eb22d1c83d29ada924bb22e1106060580067f67d04727f3974"),
        check_rows(V / "第三轮输入文件散列基线·Round 3 Input SHA-256.txt", 160,
                   "9ec5ac9e323475d4ebe24c73b6a8e3641e07aeded0405b81f3d1f078508cc2ed"),
        check_rows(V / "第四轮输入文件散列基线·Round 4 Input SHA-256.txt", 166,
                   "ecd5ccb35fe874addab6d54eb7b6d17fcf5dabec1f0549fb0dd8f2cc7027ae7f"),
    ]
    manifests = [
        check_rows(V / "第一轮文件散列清单·Round 1 Artifact SHA-256.txt", 12),
        check_rows(V / "第二轮文件散列清单·Round 2 Artifact SHA-256.txt", 3),
        check_rows(V / "第三轮文件散列清单·Round 3 Artifact SHA-256.txt", 5),
    ]

    documents = [
        check_document(D / "形式规格与候选定理·Formal Specification and Candidate Theorems.md",
                       ["ROUND_1_CANDIDATE_SPEC_FROZEN", "L3_NOT_AWARDED", "候选定理 T1", "候选定理 T2"]),
        check_document(D / "第一轮文献与形式化审计·Round 1 Literature and Formalization Audit.md",
                       ["ROUND_1_LITERATURE_AND_FORMALIZATION_PASS", "PAPER_ORIGINALITY_NOT_ESTABLISHED"]),
        check_document(D / "第二轮一般证明·Round 2 General Proof.md",
                       ["定理 2.2", "定理 3.1", "定理 4.1", "定理 4.2", "定理 5.2",
                        "定理 7.2", "定理 7.3", "定理 8.2", "定理 8.3", "ROUND_2_GENERAL_PROOF_COMPLETE"]),
        check_document(D / "第二轮证明覆盖与范围审计·Round 2 Proof Coverage and Scope Audit.md",
                       ["ROUND_2_PROOF_COVERAGE_PASS", "L3_NOT_AWARDED"]),
        check_document(D / "第三轮实现与对抗验证审计·Round 3 Implementation and Adversarial Verification Audit.md",
                       ["ROUND_3_IMPLEMENTATION_AND_ADVERSARIAL_PASS", "首次超时", "缓存优化的正确性说明"]),
    ]

    r1_log_path = V / "第一轮独立语义与有限模型检查日志·Round 1 Independent Semantics and Finite Model-Checking Log.json"
    r1 = json.loads(r1_log_path.read_text(encoding="utf-8"))
    assert r1["status"] == "R1_FINITE_BASELINE_PASS"
    assert r1["unknown_results"] == 0 and r1["scoped_L3_awarded"] is False
    assert sum(row["valid_labeled_dags"] for row in r1["exhaustive_labeled_loop_free_graphs"].values()) == 572
    assert sum(row["closed_formula_evaluations"] for row in r1["exhaustive_labeled_loop_free_graphs"].values()) == 17731

    r3_code = V / "第三轮统一判定与对抗复核器·Round 3 Unified Decision and Adversarial Auditor.py"
    r3_log_path = V / "第三轮统一判定与对抗复核日志·Round 3 Unified Decision and Adversarial Log.json"
    r3 = json.loads(r3_log_path.read_text(encoding="utf-8"))
    assert r3["status"] == "R3_UNIFIED_IMPLEMENTATION_ADVERSARIAL_PASS"
    assert sha(r3_code) == r3["implementation_sha256"] == "14e6045f372ae762dd6dc6b88bb6694c9b6e9cc6f348dd5bb90f2fa8408c7524"
    assert sha(r3_log_path) == "551919ee2bbf34a635ecf0179e2b318de51b0f78ff6117980a286372831a6e07"
    assert r3["totals"]["graphs"] == 1986
    assert r3["totals"]["semantic_positions"] == 9884
    assert r3["totals"]["closed_formulas"] == 85397
    assert r3["totals"]["formula_true"] + r3["totals"]["formula_false"] == 85397
    assert r3["totals"]["public_decide_calls"] == 3972
    assert r3["random_nested_closed_formulas"]["formulas"] == 192
    assert r3["open_formula_assignment_checks"]["assignment_comparisons"] == 1942
    assert r3["topological_order_independence"]["orders_checked"] == 256
    assert r3["invalid_input_tests"]["total_rejections"] == 31
    assert len(r3["mutation_tests"]) == 6
    assert all(row["status"] == "DETECTED" for row in r3["mutation_tests"])
    assert r3["unknown_results"] == 0 and r3["scoped_L3_awarded"] is False

    csv_dir = V / "学术检索·Scholar Search"
    csv_names = [
        "finite_model_checking.csv", "grundy_dag.csv", "games_first_order.csv",
        "finite_model_theory_boundaries.csv", "dag_rank_optimal_moves.csv",
    ]
    for name in csv_names:
        with (csv_dir / name).open(encoding="utf-8", newline="") as handle:
            assert len(list(csv.reader(handle))) == 11
    web_log = json.loads((csv_dir / "第一轮网络检索与访问边界·Round 1 Web Search and Access Boundaries.json").read_text(encoding="utf-8"))
    assert any(row["status"] == "TIMEOUT" for row in web_log["searches"])
    assert any(row["status"] == "NO_RESULT" for row in web_log["searches"])

    replay_path = V / "第四轮独立重放日志·Round 4 Independent Replay Log.json"
    completed = subprocess.run(
        [sys.executable, str(r3_code), "--output", str(replay_path)],
        check=True, capture_output=True, text=True, timeout=240,
    )
    assert completed.returncode == 0
    assert replay_path.read_bytes() == r3_log_path.read_bytes()
    replay = {
        "returncode": completed.returncode,
        "byte_identical_to_round_3_primary": True,
        "sha256": sha(replay_path),
        "timeout_seconds_allowed": 240,
        "initial_round_3_timeout_reused_as_pass": False,
    }

    scope_certificate = {
        "input_class": "NONEMPTY_EXPLICIT_FINITE_LABELED_DAG",
        "game": "IMPARTIAL_NORMAL_PLAY",
        "relations": ["W", "G_EXACT_STRATA", "H_LONGEST_PATH_EXACT_STRATA", "O_WINNING_MOVES"],
        "object_language": "FINITE_FIRST_ORDER_OVER_MATCHING_FINITE_SIGNATURE",
        "fixed_structure_theory": "DECIDABLE",
        "uniform_legal_input_algorithm": "TOTAL_SOUND_COMPLETE_TERMINATING",
        "class_theory": "NOT_CLAIMED_EITHER_DIRECTION",
        "empty_graph": "EXCLUDED",
        "cycles": "EXCLUDED",
        "infinite_graphs": "EXCLUDED",
        "other_play_conventions": "EXCLUDED",
        "complexity": "NOT_CLAIMED",
        "general_proof": "ROUND_2_GENERAL_PROOF_COMPLETE",
        "implementation": "ROUND_3_IMPLEMENTATION_AND_ADVERSARIAL_PASS",
        "paper_originality": "NOT_ESTABLISHED",
        "L3_B": "NOT_CLOSED",
        "B1": "NOT_CLOSED",
        "L4": "NOT_CLAIMED",
        "external_independent_review": False,
        "finite_computation_is_general_proof": False,
        "code_sha256": sha(r3_code),
        "log_sha256": sha(r3_log_path),
        "unknown_results": 0,
    }

    def certificate_valid(candidate):
        return candidate == scope_certificate

    assert certificate_valid(copy.deepcopy(scope_certificate))
    forged_cases = []

    def reject_forgery(name, field, value):
        candidate = copy.deepcopy(scope_certificate)
        candidate[field] = value
        assert not certificate_valid(candidate), name
        forged_cases.append({"name": name, "changed_field": field, "status": "REJECTED"})

    reject_forgery("admit_empty_graph", "empty_graph", "INCLUDED")
    reject_forgery("admit_cycles", "cycles", "INCLUDED")
    reject_forgery("admit_infinite_graphs", "infinite_graphs", "INCLUDED")
    reject_forgery("admit_misere", "other_play_conventions", "INCLUDED")
    reject_forgery("claim_class_decidable", "class_theory", "DECIDABLE")
    reject_forgery("claim_class_undecidable", "class_theory", "UNDECIDABLE")
    reject_forgery("replace_proof_by_tests", "general_proof", "FINITE_TESTS_ONLY")
    reject_forgery("reuse_initial_timeout_as_pass", "implementation", "INITIAL_TIMEOUT_REUSED_AS_PASS")
    reject_forgery("claim_paper_originality", "paper_originality", "ESTABLISHED")
    reject_forgery("claim_L4", "L4", "CLAIMED")
    reject_forgery("wrong_code_hash", "code_sha256", "0" * 64)
    reject_forgery("hide_unknown", "unknown_results", 1)

    report = {
        "schema": "L3-B-DAG/R4-comprehensive-evidence-audit-v1",
        "status": "R4_FINAL_EVIDENCE_AUDIT_PASS",
        "decision_support": "L3_B_DAG_SCOPED_L3_PASS",
        "program_itself_awards_L3": False,
        "implementation_sha256": code_hash,
        "snapshot_checks": snapshots,
        "manifest_checks": manifests,
        "document_checks": documents,
        "round_1_log": {"status": r1["status"], "sha256": sha(r1_log_path), "valid": True},
        "round_3_log": {"status": r3["status"], "sha256": sha(r3_log_path), "valid": True},
        "literature_files_valid": True,
        "independent_replay": replay,
        "scope_certificate": scope_certificate,
        "forged_scope_certificates": forged_cases,
        "forged_scope_certificates_rejected": len(forged_cases),
        "limitations": [
            "This is an internal evidence and scope audit, not external independent review.",
            "The program supports but does not issue the final human-readable scoped-L3 decision.",
            "No class-theory, complexity, upper-scope, or paper-originality claim is supported.",
        ],
    }
    payload = json.dumps(report, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(payload, encoding="utf-8", newline="\n")
    print(json.dumps({
        "status": report["status"],
        "snapshots": len(snapshots),
        "manifests": len(manifests),
        "documents": len(documents),
        "replay_sha256": replay["sha256"],
        "forged_certificates_rejected": len(forged_cases),
        "output_sha256": hashlib.sha256(payload.encode("utf-8")).hexdigest(),
    }, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
