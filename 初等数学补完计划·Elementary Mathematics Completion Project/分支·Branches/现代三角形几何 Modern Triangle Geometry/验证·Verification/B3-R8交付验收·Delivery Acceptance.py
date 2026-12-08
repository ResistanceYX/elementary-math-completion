#!/usr/bin/env python3
r"""B3 R8 bilingual, problem-ledger, program, history and manifest acceptance.

Run with --b3-root pointing at a fully restored B3 directory. All R1--R7
canonical payloads must already be present. AST parsing and fresh DM61--85
execution are separate. No rating, GitHub synchronization or R9 action.
"""
from __future__ import annotations

import argparse
import ast as py_ast
import collections
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import urllib.parse

import yaml

HERE = Path(__file__).resolve().parent
PROBLEM = "问题图谱与研究边界·Problem Map and Research Boundaries.md"
RECORD = "验证·Verification/B3-R8验证记录·Verification Record.md"
CORE_CERT = "验证·Verification/B3-R8问题与边界证书·Problem and Boundary Certificates.py"
CARD_CERT = "验证·Verification/B3-R8逐卡分案证书·Card-by-Card Problem Certificates.py"
LEDGER = "验证·Verification/B3-R8问题与边界台账.json"
ACCEPTANCE = "验证·Verification/B3-R8交付验收·Delivery Acceptance.py"
MANIFEST = "验证·Verification/B3-R8文件清单.json"
R7_ACCEPTANCE = "验证·Verification/B3-R7交付验收·Delivery Acceptance.py"
R7_MANIFEST = "验证·Verification/B3-R7文件清单.json"
R7_BASE_CERT = "验证·Verification/B3-R7谱系与退化证书·Genealogy and Degeneracy Certificates.py"
R7_CARD_CERT = "验证·Verification/B3-R7逐卡分案证书·Card-by-Card Case Certificates.py"
R7_LEDGER = "验证·Verification/B3-R7候选与去重台账.json"
CORE = "方法目录·Method Catalog.md"
GENEALOGY = "三角形谱系与对象卡·Triangle Genealogy and Object Cards.md"


def load_r7_acceptance():
    spec = importlib.util.spec_from_file_location("b3_r8_history_r7_acceptance", HERE.parent / R7_ACCEPTANCE)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


R7A = load_r7_acceptance()
TEXT_DEPENDENCIES = set(R7A.TEXT_PAYLOAD)
TEXT_PAYLOAD = TEXT_DEPENDENCIES | {PROBLEM}
NEW_VERIFICATION = {RECORD, CORE_CERT, CARD_CERT, LEDGER, ACCEPTANCE}
R8_NEW = {PROBLEM, MANIFEST} | NEW_VERIFICATION

# R1--R6 history is imported from R7's frozen acceptance; R7's seven new
# payloads are added explicitly, yielding forty-one protected historical files.
PROTECTED = dict(R7A.PROTECTED)
PROTECTED.update({
    GENEALOGY: "755337d7fd66ba07a45971f6c3ead46372407a1792060557a392d07edee720c0",
    "验证·Verification/B3-R7验证记录·Verification Record.md": "44e923efb69c90a91738c9b046a5939ed394e3b080fb9a337e0e8cd2977a23e4",
    R7_BASE_CERT: "d6fb05172249a451b48ecf62255cb0b2af84c2f17351d7ee876781d73761cd03",
    R7_CARD_CERT: "547edf86f488c5c67940ea26a3f5b93dbe8d45e64dac58d3240819e5bf39f886",
    R7_LEDGER: "054474347463da164aa1289e0c125cbf646a195a45c82f3405c0fe259139d403",
    R7_ACCEPTANCE: "0c1372cbc1236553e2da6603a5ad953048af8aab1ea1566f6989ba6974c2a8a2",
    R7_MANIFEST: "836e3880e7a6101ddcafe0160ec2252918c52bca9626fd30a5e5c0614508cd97",
})
require_history_count = len(PROTECTED)
assert require_history_count == 41

EXPECTED = {
    PROBLEM: {"headings": 8, "numbered": 8, "card_headings": 8,
              "tables": 6, "math": 0, "code": 8},
    RECORD: {"headings": 8, "numbered": 8, "card_headings": 0,
             "tables": 6, "math": 0, "code": 1},
}
COMMON_FIELDS = {
    "id", "kind", "status", "title_zh", "title_en", "aliases", "sector",
    "definition", "domain", "degeneracy", "sources", "evidence", "dependencies",
    "dedup_key", "verification", "non_entailments", "revision",
}
EXPECTED_DECISIONS = {
    "NEW_PROBLEM": 8, "OUT_OF_SCOPE": 8, "NOT_A_PROBLEM": 1,
    "JUNCTION_ONLY": 1, "NOT_REGISTERED": 1,
}
EXPECTED_STATUSES = {
    "OPEN_AS_OF 2026-12-08": 1,
    "RESOLVED_HERE + DATABASE_ASSERTION": 1,
    "RESOLVED_HERE": 1,
    "PROVED_HERE": 3,
    "FUTURE_L3_CANDIDATE_SPEC": 2,
}
DIMS = ["exact_statement", "source_date", "attempted_path_replay",
        "partial_result_replay", "non_entailment_guard"]


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def identifiers(text: str) -> collections.Counter:
    pattern = (r"B3-(?:AX|CAL|DM|THM|EX|S|M)-\d+|"
               r"B3-R[78]-(?:C\d{3}|REL-\d{3})|B3-Q-\d{2}")
    return collections.Counter(re.findall(pattern, text))


def evidence_counts(text: str) -> dict[str, int]:
    markers = [
        "PROVED_HERE", "DATABASE_ASSERTION", "SYMBOLIC_CERTIFICATE",
        "FINITE_COMPUTED local", "NUMERIC_EXPERIMENT", "OPEN_AS_OF",
        "RESOLVED_HERE", "FUTURE_L3_CANDIDATE_SPEC", "SOURCE_GAP",
        "NOT_REGISTERED", "JUNCTION_ONLY", "NOT_APPLICABLE",
    ]
    return {marker: text.count(marker) for marker in markers}


def local_links(text: str) -> list[str]:
    return R7A.local_links(text)


def validate_document(root: Path, relative: str) -> dict:
    path = root / relative
    text = path.read_text(encoding="utf-8")
    chinese, english = R7A.split_bilingual(text)
    cn_tree, en_tree = R7A.pandoc_ast(chinese), R7A.pandoc_ast(english)
    cn_math, en_math = R7A.math_counter(cn_tree), R7A.math_counter(en_tree)
    require(cn_math == en_math, f"formula multiset mismatch: {relative}")
    cn_tables = [R7A.table_shape(node) for node in R7A.walk(cn_tree, "Table")]
    en_tables = [R7A.table_shape(node) for node in R7A.walk(en_tree, "Table")]
    require(cn_tables == en_tables, f"table shape mismatch: {relative}")
    require(R7A.code_blocks(cn_tree) == R7A.code_blocks(en_tree),
            f"code block mismatch: {relative}")
    require(identifiers(chinese) == identifiers(english),
            f"identifier multiset mismatch: {relative}")
    require(evidence_counts(chinese) == evidence_counts(english),
            f"evidence marker mismatch: {relative}: {evidence_counts(chinese)} != {evidence_counts(english)}")
    cn_h3 = [n for n in R7A.walk(cn_tree, "Header") if n["c"][0] == 3]
    en_h3 = [n for n in R7A.walk(en_tree, "Header") if n["c"][0] == 3]
    cn_h4 = [n for n in R7A.walk(cn_tree, "Header") if n["c"][0] == 4]
    en_h4 = [n for n in R7A.walk(en_tree, "Header") if n["c"][0] == 4]
    require(len(cn_h3) == len(en_h3) and len(cn_h4) == len(en_h4),
            f"heading count mismatch: {relative}")
    expected_numbers = [str(i) for i in range(8)]
    cn_numbers = re.findall(r"^###\s+(\d+)\.", chinese, re.M)
    en_numbers = re.findall(r"^###\s+(\d+)\.", english, re.M)
    require(cn_numbers == en_numbers == expected_numbers,
            f"numbered heading mismatch: {relative}")
    stats = {
        "headings": len(cn_h3), "numbered": len(cn_numbers),
        "card_headings": len(cn_h4), "tables": len(cn_tables),
        "math": sum(cn_math.values()), "code": len(R7A.code_blocks(cn_tree)),
    }
    require(stats == EXPECTED[relative], f"document statistics: {relative}: {stats}")
    for destination in local_links(text):
        target_text = urllib.parse.unquote(destination.split("#", 1)[0])
        target = (path.parent / target_text).resolve()
        require(target.is_file(), f"missing local link: {relative}: {destination}")
        require(root.resolve() in target.parents, f"link escapes root: {destination}")
    return {**stats, "links": len(local_links(text)), "sha256": sha256(path)}


def validate_recursive_text_links(root: Path) -> None:
    canonical = set(PROTECTED) | R8_NEW
    closure = set()
    pending = [PROBLEM, CORE]
    while pending:
        relative = pending.pop()
        if relative in closure:
            continue
        closure.add(relative)
        path = root / relative
        for destination in local_links(path.read_text(encoding="utf-8")):
            target_text = urllib.parse.unquote(destination.split("#", 1)[0])
            target = (path.parent / target_text).resolve()
            require(target.is_file(), f"recursive target missing: {relative}: {destination}")
            require(root.resolve() in target.parents, f"recursive link escapes root: {destination}")
            linked = target.relative_to(root.resolve()).as_posix()
            require(linked in canonical, f"undeclared link target: {linked}")
            if linked in TEXT_PAYLOAD:
                pending.append(linked)
    require(closure == TEXT_PAYLOAD,
            f"twelve-document text closure mismatch: {sorted(closure)}")


def validate_cards_and_ledger(root: Path) -> None:
    ledger = json.loads((root / LEDGER).read_text(encoding="utf-8"))
    r7 = json.loads((root / R7_LEDGER).read_text(encoding="utf-8"))
    require(ledger["schema"] == "B3-R8-problem-boundary-ledger-v0.1", "R8 ledger schema")
    require(ledger["revision"] == "R8-v0.1@2026-12-08", "R8 revision")
    require(ledger["status"] == "R8_SCOPED_PROBLEM_MAP_NO_RATING", "R8 no-rating status")
    require(ledger["scope"]["security"] == "没有新增凭据、秘密文件、敏感数据操作或其他安全授权。", "security scope")
    require("不进入 R9" in ledger["scope"]["stop_line"] and "不授予" in ledger["scope"]["stop_line"], "R9 stop line")
    require("不新增外部生成语料" in ledger["scope"]["external_corpus"], "external corpus boundary")
    require([s["id"] for s in ledger["source_registry"]] ==
            ["B3-S01", "B3-S02", "B3-S03—B3-S06", "PROJECT-R1—R6", "PROJECT-R7"],
            "no implicit seventh external source")

    text = (root / PROBLEM).read_text(encoding="utf-8")
    chinese, english = R7A.split_bilingual(text)
    cn_blocks = R7A.code_blocks(R7A.pandoc_ast(chinese))
    en_blocks = R7A.code_blocks(R7A.pandoc_ast(english))
    require(cn_blocks == en_blocks and len(cn_blocks) == 8, "eight mirrored YAML problem cards")
    cards = ledger["cards"]
    require([yaml.safe_load(block) for block in cn_blocks] == cards, "YAML/JSON problem cards differ")
    require([c["id"] for c in cards] == [f"B3-Q-{i:02d}" for i in range(1, 9)], "problem-card sequence")
    for index, card in enumerate(cards, 1):
        require(set(card) == COMMON_FIELDS | {"problem"}, f"problem-card fields: {card['id']}")
        require(card["kind"] == "PROBLEM", f"problem kind: {card['id']}")
        require(card["problem"]["checked_at"] == "2026-12-08", f"checking date: {card['id']}")
        for key in ("search_scope", "attempted_paths", "failure_reasons", "known_partial_results"):
            require(card["problem"].get(key), f"{card['id']} missing {key}")
        require(card["sources"] and card["dependencies"], f"source/dependency gap: {card['id']}")
        require(card["verification"] == [f"B3-DM-{75 + index}", "B3-DM-84", "B3-DM-85"],
                f"verification links: {card['id']}")
        require(card["revision"].startswith("R8-v0.1@2026-12-08"), f"revision: {card['id']}")
    statuses = collections.Counter(c["status"] for c in cards)
    require(statuses == collections.Counter(EXPECTED_STATUSES), f"status counts: {statuses}")
    require(ledger["independent_counts"]["status_counts"] == EXPECTED_STATUSES, "stored status counts")
    open_cards = [c for c in cards if c["status"].startswith("OPEN_AS_OF")]
    require(len(open_cards) == 1 and open_cards[0]["id"] == "B3-Q-01", "one scoped open card")
    require("未检索未冻结" in open_cards[0]["problem"]["search_scope"], "open search boundary")
    require("未重新打开外部 PDF 或网页" in open_cards[0]["problem"]["search_scope"], "no invented external R8 search")
    future = [c for c in cards if c["status"] == "FUTURE_L3_CANDIDATE_SPEC"]
    require([c["id"] for c in future] == ["B3-Q-07", "B3-Q-08"], "two future L3 specifications")
    spec_keys = {"signature", "model_class", "formula_fragment", "required_algorithm", "coverage_requirement"}
    for card in future:
        require(set(card["problem"]["future_l3_spec"]) == spec_keys, f"future spec fields: {card['id']}")
        require("算法本体未提供" in card["problem"]["known_partial_results"][-1], f"algorithm absent: {card['id']}")
    numeric = cards[2]["problem"]["numeric_record"]
    require(set(numeric) == {"expression", "input_e", "precision", "tolerance", "environment",
                             "observed_float_residual", "exact_residual", "classification"},
            "numeric provenance fields")
    require(numeric["observed_float_residual"] == "-2.220446049250313e-16", "floating residual record")
    require(numeric["exact_residual"] == "1/10000000000000000", "exact residual record")
    require("1e-12" in numeric["tolerance"] and "mant_dig=53" in numeric["precision"], "numeric tolerance/environment")
    require(cards[5]["dependencies"][2] == "T03-O01", "general circumconic uses barycentric coordinates")

    candidates = ledger["candidates"]
    require([c["candidate_id"] for c in candidates] == [f"B3-R8-C{i:03d}" for i in range(1, 20)],
            "R8 candidate sequence")
    decisions = collections.Counter(c["decision"] for c in candidates)
    require(decisions == collections.Counter(EXPECTED_DECISIONS), f"candidate decisions: {decisions}")
    require(ledger["independent_counts"]["decisions"] == EXPECTED_DECISIONS, "stored decision counts")
    require([c["target"] for c in candidates[:8]] == [c["id"] for c in cards], "NEW_PROBLEM bijection")
    require(all(c["target"] is None for c in candidates[8:]), "boundary records do not create cards")
    by_candidate = {c["candidate_id"]: c for c in candidates}
    require(by_candidate["B3-R8-C011"]["decision"] == "NOT_A_PROBLEM", "permanent total is not a problem")
    require(by_candidate["B3-R8-C018"]["decision"] == "JUNCTION_ONLY", "general RCF junction only")
    require(by_candidate["B3-R8-C019"]["decision"] == "NOT_REGISTERED", "unread claims not registered")
    require(ledger["independent_counts"]["candidates"] == 19 and
            ledger["independent_counts"]["problem_cards"] == 8 and
            ledger["independent_counts"]["boundary_records"] == 11, "independent headline counts")

    object_ids = {c["id"] for c in r7["cards"]}
    candidate_ids = {c["candidate_id"] for c in r7["candidates"]}
    edges = [(c["id"], d) for c in cards for d in c["dependencies"]]
    for source, target in edges:
        require(not target.startswith("B3-Q-"), "problem-to-problem dependency")
        require(target in object_ids or target in candidate_ids or target == "B3-S02" or
                re.fullmatch(r"B3-(?:AX|THM|M|CAL)-\d{2}", target),
                f"untraceable dependency: {source} -> {target}")
    stored_edges = [(e["source"], e["target"]) for e in ledger["dependency_closure"]["edges"]]
    require(edges == stored_edges and len(edges) == 28, "dependency edges recomputed")
    require(ledger["independent_counts"]["dependency_edges"] == 28 and
            ledger["independent_counts"]["problem_to_problem_cycles"] == 0, "dependency counts")
    require(cards[0]["dependencies"][0] == "B3-R7-C119", "Q01 carries C119")
    c119 = next(c for c in r7["candidates"] if c["candidate_id"] == "B3-R7-C119")
    require(c119["decision"] == "PENDING_EQUIVALENCE" and c119["blocks_scoped_L1"], "C119 still blocks")
    require(len(ledger["rating_blockers"]) == 1 and
            ledger["rating_blockers"][0]["candidate_id"] == "B3-R7-C119", "sole rating blocker")

    matrix = ledger["test_matrix"]
    require(matrix["dimensions"] == DIMS, "matrix dimensions")
    cells = [(c["id"], d, matrix["by_card"][c["id"]][d]) for c in cards for d in DIMS]
    require(len(cells) == 40, "forty matrix cells")
    for qid, dimension, cell in cells:
        require(cell["status"] == "EXECUTED", f"unexecuted cell: {qid}/{dimension}")
        require(cell["tests"] and all(isinstance(t, str) and t for t in cell["tests"]),
                f"empty actual tests: {qid}/{dimension}")
        require("实际执行" in cell["reason"] and "actually executed" in cell["reason"],
                f"bilingual execution reason: {qid}/{dimension}")
    require(matrix["summary"] == {"EXECUTED": 40, "PLANNED": 0, "TOTAL": 40,
                                  "status": "ALL_CELLS_ACTUALLY_EXECUTED_BY_B3_DM_85"},
            "matrix summary")


def validate_python(root: Path) -> None:
    programs = [R7_BASE_CERT, R7_CARD_CERT, CORE_CERT, CARD_CERT, ACCEPTANCE]
    for relative in programs:
        source = (root / relative).read_text(encoding="utf-8")
        py_ast.parse(source, filename=relative)
    # R8 certificates contain no network or general quantifier-elimination call.
    for relative in (CORE_CERT, CARD_CERT):
        tree = py_ast.parse((root / relative).read_text(encoding="utf-8"))
        imported = set()
        for node in py_ast.walk(tree):
            if isinstance(node, py_ast.Import):
                imported.update(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, py_ast.ImportFrom) and node.module:
                imported.add(node.module.split(".")[0])
        require(not imported & {"requests", "socket", "urllib", "http", "aiohttp"},
                f"network import forbidden in {relative}")
    environment = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    expected_markers = {
        R7_BASE_CERT: ("ALL B3-R7 GENEALOGY AND DEGENERACY CERTIFICATES PASSED 14/14",),
        R7_CARD_CERT: ("B3-DM-75 PASS | FINITE_COMPUTED local + SYMBOLIC_CERTIFICATE as applicable",
                       "EXECUTED 382 | NOT_APPLICABLE 157 | TOTAL 539"),
        CORE_CERT: ("ALL B3-R8 PROBLEM AND BOUNDARY CERTIFICATES PASSED 9/9",),
        CARD_CERT: ("B3-DM-85 PASS | EXECUTED 40 | PLANNED 0 | TOTAL 40",),
    }
    for relative, markers in expected_markers.items():
        # One narrowly scoped retry is allowed only for the observed transient
        # mount error; mathematical failures and all other exceptions never retry.
        for attempt in range(2):
            process = subprocess.run(
                [sys.executable, "-B", str(root / relative)],
                text=True, capture_output=True, env=environment, timeout=240,
            )
            transient = "BlockingIOError" in process.stderr and "Resource temporarily unavailable" in process.stderr
            if process.returncode == 0 or not transient or attempt == 1:
                break
        require(process.returncode == 0,
                f"fresh execution failed: {relative}\nSTDOUT:\n{process.stdout}\nSTDERR:\n{process.stderr}")
        for marker in markers:
            require(marker in process.stdout, f"fresh output marker missing: {relative}: {marker}")


def manifest_expected() -> set[str]:
    return TEXT_PAYLOAD | NEW_VERIFICATION


def validate_manifest(root: Path) -> None:
    manifest_path = root / MANIFEST
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    require(manifest["round"] == "B3-R8", "manifest round")
    require(manifest["manifest_excludes_itself"] is True, "manifest self-exclusion")
    require(manifest["canonical_payload_count_including_manifest"] == 18, "eighteen-file manifest scope")
    require(manifest["new_R8_canonical_payload_count_including_manifest"] == 7, "seven-file R8 increment")
    require(manifest["full_restored_canonical_payload_count"] == 48, "forty-eight-file restoration")
    require(manifest["historical_R1_R7_canonical_payload_count"] == 41, "forty-one-file history")
    listed = set()
    for entry in manifest["files"]:
        relative = entry["path"]
        require(relative not in listed, f"duplicate manifest entry: {relative}")
        listed.add(relative)
        path = root / relative
        require(path.is_file(), f"manifest file missing: {relative}")
        require(entry["sha256"] == sha256(path), f"manifest hash mismatch: {relative}")
        require(entry["bytes"] == path.stat().st_size, f"manifest size mismatch: {relative}")
        expected_layer = ("verification" if relative.startswith("验证·Verification/")
                          else "text" if relative == PROBLEM else "text-dependency")
        require(entry["layer"] == expected_layer, f"manifest layer: {relative}")
    require(listed == manifest_expected(), "manifest payload set")
    require(len(listed) == 17, "seventeen listed entries excluding the manifest")


def validate_protected(root: Path) -> None:
    require(len(PROTECTED) == 41, "forty-one historical payloads")
    for relative, expected in PROTECTED.items():
        path = root / relative
        require(path.is_file(), f"protected file missing: {relative}")
        require(sha256(path) == expected, f"protected file changed: {relative}")


def validate_no_caches(root: Path) -> None:
    offenders = [path for path in root.rglob("*")
                 if "__pycache__" in path.parts or path.suffix in {".pyc", ".pyo"}]
    require(not offenders, f"cache artifacts found: {offenders}")


def validate_scope(root: Path) -> None:
    expected = set(PROTECTED) | R8_NEW
    actual = {path.relative_to(root).as_posix() for path in root.rglob("*") if path.is_file()}
    require(actual == expected,
            f"canonical scope mismatch; missing={sorted(expected-actual)}, extra={sorted(actual-expected)}")
    require(len(actual) == 48, "exactly forty-eight restored canonical payloads")
    require(len(R8_NEW) == 7, "seven new R8 payloads")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--b3-root", type=Path, default=Path(__file__).resolve().parent.parent)
    arguments = parser.parse_args()
    root = arguments.b3_root.resolve()
    require(root.is_dir(), f"B3 root does not exist: {root}")
    validate_protected(root)
    for relative in (PROBLEM, RECORD):
        stats = validate_document(root, relative)
        print(f"DOCUMENT PASS {relative}: {stats}")
    validate_recursive_text_links(root)
    print("LINK PASS: twelve-document recursive text closure is exact and remains inside the B3 root")
    validate_cards_and_ledger(root)
    print("CARD PASS: 8 mirrored YAML/JSON problem cards, 19 decisions, 11 boundaries and 28 traceable dependencies")
    print("MATRIX PASS: EXECUTED 40 | PLANNED 0 | TOTAL 40; dated statuses and future-spec guards are exact")
    validate_python(root)
    print("PROGRAM PASS: AST parsing and fresh B3-DM-61--85 execution are separate and complete")
    validate_manifest(root)
    print("MANIFEST PASS: 17 listed entries; manifest itself completes the 18-file manifest scope and 7-file R8 increment")
    validate_no_caches(root)
    validate_scope(root)
    print("HISTORY PASS: all 41 R1--R7 canonical payloads are byte-for-byte unchanged")
    print("SCOPE PASS: exactly 48 restored canonical payloads; no cache or undeclared R9 material")
    print("RATING BLOCK PASS: B3-R7-C119 remains PENDING_EQUIVALENCE and blocks scoped L1")
    print("ALL B3-R8 DELIVERY ACCEPTANCE CHECKS PASSED")
    print("SCOPE: local R8 acceptance only; no rating, no GitHub synchronization and no R9")


if __name__ == "__main__":
    main()
