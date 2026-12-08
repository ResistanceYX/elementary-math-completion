#!/usr/bin/env python3
r"""B3-DM-87: whole-book structure, dependency, source and rating review.

This program does not execute DM01--86; R9 delivery acceptance does that in a
separate fresh-process gate. A frozen PDF can be supplied for a fresh C119
source replay. Without it, the embedded source audit is checked as a record and
is explicitly reported as such rather than as a new extraction.
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import importlib.util
import json
from pathlib import Path, PurePosixPath
import re
import subprocess
import tempfile
import urllib.parse

import yaml

HERE = Path(__file__).resolve().parent
MAIN = "全书复核与边界固化·Whole-Book Review and Boundary Consolidation.md"
LEDGER = "验证·Verification/B3-R9全书复核台账.json"
AUDIT = "验证·Verification/B3-R9-C119来源审计.json"
PROBLEM = "问题图谱与研究边界·Problem Map and Research Boundaries.md"
MONOGRAPHS = "专著与原始文献·Monographs and Primary Sources.md"
AXIOMS = "公理与定义·Axioms and Definitions.md"
CALIBRATION = "施工校准与勘误·Construction Calibration and Corrections.md"
TEXTS = [
    "测绘·Survey.md",
    "专著与原始文献·Monographs and Primary Sources.md",
    "施工规划·Construction Plan.md",
    "施工校准与勘误·Construction Calibration and Corrections.md",
    "语料冻结与卡片规范·Corpus Freeze and Card Schemas.md",
    "公理与定义·Axioms and Definitions.md",
    "核心定理 I·Core Theorems I.md",
    "核心定理 II·Core Theorems II.md",
    "核心定理 III·Core Theorems III.md",
    "方法目录·Method Catalog.md",
    "三角形谱系与对象卡·Triangle Genealogy and Object Cards.md",
    "问题图谱与研究边界·Problem Map and Research Boundaries.md",
    MAIN,
]
CARD_TEXTS = TEXTS[6:12]
COMMON_FIELDS = {
    "id", "kind", "status", "title_zh", "title_en", "aliases", "sector",
    "definition", "domain", "degeneracy", "sources", "evidence", "dependencies",
    "dedup_key", "verification", "non_entailments", "revision",
}
ID_PATTERN = (r"B3-(?:AX|CAL|DM|THM|EX|S|M)-\d+|"
              r"B3-R[1-9]-(?:C\d{3}|REL-\d{3})|B3-Q-\d{2}|T\d{2}-O\d{2}")
EVIDENCE_MARKERS = [
    "DEFINED_HERE", "PROVED_HERE", "STANDARD_EXTERNAL", "DATABASE_ASSERTION",
    "SYMBOLIC_CERTIFICATE", "FINITE_COMPUTED local", "NUMERIC_EXPERIMENT",
    "PASSAGES", "PENDING_EQUIVALENCE", "OPEN_AS_OF", "RESOLVED_HERE",
    "FUTURE_L3_CANDIDATE_SPEC", "SOURCE_GAP", "NOT_REGISTERED",
    "JUNCTION_ONLY", "NOT_APPLICABLE", "EXECUTED", "PLANNED",
    "APPEND_ONLY_CORRECTION_ACTIVE",
]


def load_module(name: str, relative: str):
    spec = importlib.util.spec_from_file_location(name, HERE.parent / relative)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


R7A = load_module("b3_r9_review_r7", "验证·Verification/B3-R7交付验收·Delivery Acceptance.py")
R8A = load_module("b3_r9_review_r8", "验证·Verification/B3-R8交付验收·Delivery Acceptance.py")


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def identifiers(text: str) -> collections.Counter:
    return collections.Counter(re.findall(ID_PATTERN, text))


def evidence_counts(text: str) -> dict[str, int]:
    return {marker: text.count(marker) for marker in EVIDENCE_MARKERS}


def document_stats(root: Path, relative: str) -> tuple[dict, list[dict]]:
    path = root / relative
    text = path.read_text(encoding="utf-8")
    chinese, english = R7A.split_bilingual(text)
    cn_tree, en_tree = R7A.pandoc_ast(chinese), R7A.pandoc_ast(english)
    cn_math, en_math = R7A.math_counter(cn_tree), R7A.math_counter(en_tree)
    require(cn_math == en_math, f"formula multiset mismatch: {relative}")
    cn_tables = [R7A.table_shape(node) for node in R7A.walk(cn_tree, "Table")]
    en_tables = [R7A.table_shape(node) for node in R7A.walk(en_tree, "Table")]
    require(cn_tables == en_tables, f"table shape mismatch: {relative}")
    cn_code, en_code = R7A.code_blocks(cn_tree), R7A.code_blocks(en_tree)
    require(cn_code == en_code, f"code block mismatch: {relative}")
    require(identifiers(chinese) == identifiers(english), f"identifier mismatch: {relative}")
    require(evidence_counts(chinese) == evidence_counts(english),
            f"evidence-marker mismatch: {relative}")
    cn_h3 = [n for n in R7A.walk(cn_tree, "Header") if n["c"][0] == 3]
    en_h3 = [n for n in R7A.walk(en_tree, "Header") if n["c"][0] == 3]
    cn_h4 = [n for n in R7A.walk(cn_tree, "Header") if n["c"][0] == 4]
    en_h4 = [n for n in R7A.walk(en_tree, "Header") if n["c"][0] == 4]
    require(len(cn_h3) == len(en_h3) and len(cn_h4) == len(en_h4),
            f"heading count mismatch: {relative}")
    cn_numbers = re.findall(r"^###\s+(\d+)\.", chinese, re.M)
    en_numbers = re.findall(r"^###\s+(\d+)\.", english, re.M)
    require(cn_numbers == en_numbers, f"numbered heading mismatch: {relative}")
    if relative == MAIN:
        require(cn_numbers == [str(i) for i in range(8)], "R9 section sequence")
    cards = [yaml.safe_load(block) for block in cn_code] if relative in CARD_TEXTS else []
    exercises = sorted(set(re.findall(r"B3-EX-\d{2}", chinese)))
    stats = {
        "path": relative,
        "sha256": sha256(path),
        "formal_cards": len(cards),
        "exercise_ids": exercises,
        "per_language": {
            "formula_nodes": sum(cn_math.values()),
            "tables": len(cn_tables),
            "code_blocks": len(cn_code),
            "level_3_headings": len(cn_h3),
            "level_4_headings": len(cn_h4),
        },
        "local_links": len(R7A.local_links(text)),
    }
    return stats, cards


def validate_documents(root: Path, ledger: dict) -> list[dict]:
    stored = {entry["path"]: entry for entry in ledger["document_matrix"]}
    require(list(stored) == TEXTS, "document matrix paths or order")
    computed = []
    all_cards = []
    for relative in TEXTS:
        stats, cards = document_stats(root, relative)
        expected = dict(stored[relative])
        expected_program = expected.pop("program_range")
        require(stats == expected, f"document matrix mismatch: {relative}\n{stats}\n!=\n{expected}")
        require(isinstance(expected_program, str) and expected_program, f"program range: {relative}")
        computed.append({**stats, "program_range": expected_program})
        all_cards.extend((relative, card) for card in cards)
    require(computed == ledger["document_matrix"], "complete document matrix recomputation")
    counts = ledger["independent_counts"]
    require(sum(x["per_language"]["formula_nodes"] for x in computed[:12]) ==
            counts["historical_formula_nodes_per_language"] == 1662, "historical formula total")
    require(sum(x["per_language"]["tables"] for x in computed[:12]) ==
            counts["historical_tables_per_language"] == 44, "historical table total")
    require(len(all_cards) == counts["formal_cards"] == 110, "formal-card total")
    return computed


def validate_all_markdown_links(root: Path) -> int:
    count = 0
    for path in sorted(root.rglob("*.md")):
        relative = path.relative_to(root).as_posix()
        text = path.read_text(encoding="utf-8")
        for destination in R7A.local_links(text):
            target_text = urllib.parse.unquote(destination.split("#", 1)[0])
            require(target_text, f"empty local link: {relative}: {destination}")
            target = (path.parent / target_text).resolve()
            require(target.is_file(), f"missing local link: {relative}: {destination}")
            require(root.resolve() in target.parents, f"link escapes root: {relative}: {destination}")
            count += 1
    return count


def validate_cards(root: Path, ledger: dict) -> list[tuple[str, dict]]:
    cards = []
    for relative in CARD_TEXTS:
        _, document_cards = document_stats(root, relative)
        cards.extend((relative, card) for card in document_cards)
    require(len(cards) == 110, "110 formal cards")
    require(collections.Counter(card["kind"] for _, card in cards) ==
            collections.Counter({"OBJECT": 77, "THEOREM": 17, "METHOD": 8, "PROBLEM": 8}),
            "card-kind counts")
    ids = [card["id"] for _, card in cards]
    require(len(set(ids)) == 110, "duplicate card identifier")
    require(len({card["dedup_key"] for _, card in cards}) == 110, "duplicate dedup key")
    for _, card in cards:
        expected_fields = COMMON_FIELDS | ({"problem"} if card["kind"] == "PROBLEM" else set())
        require(set(card) == expected_fields, f"card fields: {card['id']}")
        require(card["sources"] and card["evidence"] and card["verification"],
                f"empty source/evidence/verification: {card['id']}")
        require(card["non_entailments"], f"empty non-entailments: {card['id']}")
    objects = [card for _, card in cards if card["kind"] == "OBJECT"]
    require(len({c["title_zh"] for c in objects}) == 77 and
            len({c["title_en"] for c in objects}) == 77, "object-title duplicates")
    title_counts = collections.Counter(card["title_en"] for _, card in cards)
    require({key: value for key, value in title_counts.items() if value > 1} ==
            {"Euler line": 2}, "only legal cross-kind title reuse")
    euler = [card for _, card in cards if card["title_en"] == "Euler line"]
    require({c["id"] for c in euler} == {"B3-THM-05", "T02-O27"} and
            {c["kind"] for c in euler} == {"THEOREM", "OBJECT"}, "Euler-line title adjudication")

    r7 = json.loads((root / R7A.LEDGER).read_text(encoding="utf-8"))
    r8 = json.loads((root / R8A.LEDGER).read_text(encoding="utf-8"))
    require([c for c in objects] == r7["cards"], "object YAML/JSON mismatch")
    problems = [card for _, card in cards if card["kind"] == "PROBLEM"]
    require(problems == r8["cards"], "problem YAML/JSON mismatch")
    # Freshly rerun the established card, matrix and candidate validators, then
    # add the global cross-round checks below rather than treating them as enough.
    R7A.validate_cards_and_ledger(root)
    R8A.validate_cards_and_ledger(root)
    require(ledger["card_registry"]["object_ids"] == [c["id"] for c in objects], "object registry")
    require(ledger["card_registry"]["theorem_ids"] ==
            [c["id"] for _, c in cards if c["kind"] == "THEOREM"], "theorem registry")
    require(ledger["card_registry"]["method_ids"] ==
            [c["id"] for _, c in cards if c["kind"] == "METHOD"], "method registry")
    require(ledger["card_registry"]["problem_ids"] ==
            [c["id"] for c in problems], "problem registry")
    return cards


def validate_dependencies(root: Path, cards: list[tuple[str, dict]], ledger: dict) -> None:
    r7 = json.loads((root / R7A.LEDGER).read_text(encoding="utf-8"))
    formal_ids = {card["id"] for _, card in cards}
    object_ids = {card["id"] for _, card in cards if card["kind"] == "OBJECT"}
    candidate_ids = {c["candidate_id"] for c in r7["candidates"]}
    axiom_ids = {f"B3-AX-{i:02d}" for i in range(1, 11)}
    calibration_ids = {f"B3-CAL-{i:02d}" for i in range(1, 5)}
    dm_ids = {f"B3-DM-{i:02d}" for i in range(1, 86)}
    source_ids = {f"B3-S{i:02d}" for i in range(1, 7)}
    global_ids = formal_ids | candidate_ids | axiom_ids | calibration_ids | dm_ids | source_ids
    axiom_text = (root / AXIOMS).read_text(encoding="utf-8")
    cn_axiom, en_axiom = R7A.split_bilingual(axiom_text)
    for axiom in axiom_ids:
        require(f"**{axiom}｜" in cn_axiom and f"**{axiom} |" in en_axiom,
                f"axiom definition interface missing: {axiom}")
    calibration_text = (root / CALIBRATION).read_text(encoding="utf-8")
    for calibration in calibration_ids:
        require(calibration in calibration_text, f"calibration missing: {calibration}")

    graph, object_graph = {}, {}
    dependency_total = 0
    for relative, card in cards:
        dependencies = card["dependencies"]
        dependency_total += len(dependencies)
        graph[card["id"]] = [d for d in dependencies if d in formal_ids]
        if card["kind"] == "OBJECT":
            object_graph[card["id"]] = [d for d in dependencies if d in object_ids]
        text = (root / relative).read_text(encoding="utf-8")
        chinese, english = R7A.split_bilingual(text)
        for dependency in dependencies:
            if dependency in global_ids:
                continue
            lemma = re.fullmatch(r"Lemma ([37]\.[1-4])", dependency)
            require(lemma is not None, f"unresolved dependency: {card['id']} -> {dependency}")
            label = lemma.group(1)
            require(f"**引理 {label}｜" in chinese and
                    re.search(rf"\*\*Lemma {re.escape(label)}\s*[｜|]", english) is not None,
                    f"local lemma missing in {relative}: {dependency}")
        for verification in card["verification"]:
            require(verification in dm_ids, f"untraceable verification: {card['id']} -> {verification}")
    require(dependency_total == 411, f"dependency record total: {dependency_total}")
    require(sum(map(len, graph.values())) == 217, "formal-card edge total")
    require(sum(map(len, object_graph.values())) == 103, "object-object edge total")
    require(all(node not in edges for node, edges in graph.items()), "formal-card self-loop")
    state, stack = {}, []

    def visit(node):
        require(state.get(node) != 1, f"dependency cycle: {stack + [node]}")
        if state.get(node) == 2:
            return
        state[node] = 1
        stack.append(node)
        for target in graph[node]:
            visit(target)
        stack.pop()
        state[node] = 2

    for node in graph:
        if not state.get(node):
            visit(node)
    counts = ledger["independent_counts"]
    require(counts["all_card_dependency_records"] == dependency_total and
            counts["formal_card_dependency_edges"] == 217 and
            counts["object_dependency_edges"] == 103 and
            counts["formal_card_dependency_cycles"] == 0 and
            counts["formal_card_self_loops"] == 0, "stored dependency counts")


def validate_sources(root: Path, cards: list[tuple[str, dict]], ledger: dict) -> None:
    for _, card in cards:
        joined = " | ".join(card["sources"])
        if "B3-S01" in joined:
            require(all(token in joined for token in ("§", "printed", "PDF", "PASSAGES")),
                    f"incomplete Yiu locator: {card['id']}")
        if "B3-S02" in joined:
            require("2026-12-07" in joined, f"undated ETC source: {card['id']}")
            numbers = [int(x) for x in re.findall(r"X\((\d+)\)", joined)]
            require(all(number <= 18 for number in numbers), f"ETC scope expansion: {card['id']}")
        require(not re.search(r"B3-S0[3-6]", joined),
                f"CHECK_ONLY source silently used in a formal card: {card['id']}")
    bibliography = (root / MONOGRAPHS).read_text(encoding="utf-8")
    for name in ("Gallatly", "Mackay", "Forum Geometricorum"):
        rows = [line for line in bibliography.splitlines() if name in line and line.startswith("|")]
        require(len(rows) == 2 and all("`PENDING`" in row for row in rows),
                f"legacy PENDING status changed: {name}")
    source_review = ledger["source_review"]
    require(source_review["frozen_source_ids"] == [f"B3-S{i:02d}" for i in range(1, 7)] and
            source_review["implicit_seventh_source"] is False, "frozen source registry")
    require(source_review["etc_access_date"] == "2026-12-07" and
            "X(1)—X(18)" in source_review["etc_scope"], "ETC scope registry")


def summary_dependencies(segment: str) -> dict[str, list[str]]:
    output = {}
    for line in segment.splitlines():
        match = re.match(r"^\| (B3-Q-\d{2}) \|.*\| ([^|]+) \|$", line)
        if match:
            output[match.group(1)] = [x.strip() for x in match.group(2).split(",")]
    return output


def validate_correction(root: Path, ledger: dict) -> None:
    require(len(ledger["corrections"]) == 1, "exactly one R9 correction")
    correction = ledger["corrections"][0]
    require(correction["calibration_id"] == "B3-CAL-05" and correction["target"] == "B3-Q-06" and
            correction["new_evidence_state"] == "APPEND_ONLY_CORRECTION_ACTIVE" and
            correction["historical_bytes_changed"] is False, "CAL05 registry")
    text = (root / PROBLEM).read_text(encoding="utf-8")
    chinese, english = R7A.split_bilingual(text)
    cn = summary_dependencies(chinese)
    en = summary_dependencies(english)
    expected_ids = [f"B3-Q-{i:02d}" for i in range(1, 9)]
    require(list(cn) == list(en) == expected_ids, "problem summary rows")
    require(cn == en, "Chinese/English summary dependencies")
    r8 = json.loads((root / R8A.LEDGER).read_text(encoding="utf-8"))
    machine = {card["id"]: card["dependencies"] for card in r8["cards"]}
    differences = {qid: (cn[qid], machine[qid]) for qid in expected_ids if cn[qid] != machine[qid]}
    require(differences == {"B3-Q-06": (correction["original_summary_dependencies"],
                                        correction["machine_card_dependencies"])},
            f"only CAL05 may differ: {differences}")
    require(correction["effective_dependencies"] == correction["machine_card_dependencies"] and
            correction["original_summary_dependencies"][2] == "T03-O03" and
            correction["effective_dependencies"][2] == "T03-O01", "CAL05 exact third dependency")
    effective = {qid: (correction["effective_dependencies"] if qid == "B3-Q-06" else cn[qid])
                 for qid in expected_ids}
    require(effective == machine, "effective summary/YAML/JSON consistency")
    # The historical wrong pointer remains protected; the correction lives in R9.
    require("T06-O04, T05-O01, T03-O03, B3-THM-13" in chinese and
            "T06-O04, T05-O01, T03-O03, B3-THM-13" in english,
            "historical Q06 rows were silently rewritten")
    main_text = (root / MAIN).read_text(encoding="utf-8")
    require(main_text.count("B3-CAL-05") >= 4 and "APPEND_ONLY_CORRECTION_ACTIVE" in main_text,
            "CAL05 effective reading interface missing from R9 treatise")


def validate_historical_manifests(root: Path) -> int:
    total = 0
    for number in range(1, 9):
        relative = f"验证·Verification/B3-R{number}文件清单.json"
        manifest = json.loads((root / relative).read_text(encoding="utf-8"))
        for entry in manifest["files"]:
            # R1 calls the field canonical_path; R2--R8 call it path.
            path_value = entry.get("path", entry.get("canonical_path"))
            require(isinstance(path_value, str) and path_value, f"manifest path schema: {relative}")
            pure = PurePosixPath(path_value)
            require(not pure.is_absolute() and ".." not in pure.parts,
                    f"unsafe historical manifest path: {path_value}")
            path = root / path_value
            require(path.is_file(), f"historical manifest file missing: {path_value}")
            require(entry["sha256"] == sha256(path), f"historical manifest hash: {path_value}")
            require(entry["bytes"] == path.stat().st_size, f"historical manifest size: {path_value}")
            total += 1
    require(total == 96, f"historical manifest entry total: {total}")
    return total


def validate_c119(root: Path, ledger: dict, pdf: Path | None, require_pdf: bool) -> str:
    audit = json.loads((root / AUDIT).read_text(encoding="utf-8"))
    expected = {
        "candidate_id": "B3-R7-C119", "source_id": "B3-S01",
        "sha256": "3fd970c3a7cabb180fd187df466f7463164e7a1746aae28e646eaaaaa20215fa",
        "pdf_pages": 160, "fresh_extraction_characters": 187927,
        "search_terms": {"antipedal": 0, "anti-pedal": 0, "anti–pedal": 0, "anti—pedal": 0},
        "pedal_occurrences": 60, "result": "FROZEN_SOURCE_GAP_REMAINS",
    }
    for key, value in expected.items():
        require(audit[key] == value, f"C119 audit field: {key}")
    require(audit["extraction"]["program"] == "pdftotext" and
            audit["extraction"]["layout_flag"] is False and
            audit["extraction"]["fresh_extraction_characters"] == 187927,
            "C119 extraction convention")
    r7 = json.loads((root / R7A.LEDGER).read_text(encoding="utf-8"))
    c119 = next(c for c in r7["candidates"] if c["candidate_id"] == "B3-R7-C119")
    require(c119["decision"] == "PENDING_EQUIVALENCE" and c119["target"] == "T04-O03" and
            c119["blocks_scoped_L1"] is True, "C119 blocker changed")
    t04 = next(c for c in r7["cards"] if c["id"] == "T04-O03")
    require(t04["title_zh"] == "项目暂用反垂足构造三角形" and
            "PENDING_EQUIVALENCE" in t04["degeneracy"] and
            "PENDING_EQUIVALENCE" in t04["non_entailments"], "provisional T04-O03 boundary")
    require(ledger["source_review"]["c119_result"] == "FROZEN_SOURCE_GAP_REMAINS",
            "ledger C119 result")
    if pdf is None:
        require(not require_pdf, "frozen PDF required but not supplied")
        return "C119 SOURCE RECORD PASS | embedded audit checked; no fresh PDF extraction claimed"
    pdf = pdf.resolve()
    require(pdf.is_file(), f"frozen PDF missing: {pdf}")
    require(sha256(pdf) == audit["sha256"], "frozen PDF SHA256 mismatch")
    with tempfile.TemporaryDirectory(prefix="b3-r9-c119-") as temporary:
        output = Path(temporary) / "Yiu.txt"
        subprocess.run(["pdftotext", str(pdf), str(output)], check=True,
                       capture_output=True, text=True, timeout=120)
        text = output.read_text(encoding="utf-8")
    info = subprocess.run(["pdfinfo", str(pdf)], check=True, capture_output=True,
                          text=True, timeout=120).stdout
    pages = int(re.search(r"^Pages:\s+(\d+)$", info, re.M).group(1))
    lowered = text.lower()
    counts = {term: lowered.count(term) for term in audit["search_terms"]}
    require(pages == 160 and len(text) == 187927 and counts == audit["search_terms"] and
            lowered.count("pedal") == 60, "fresh C119 PDF terminology replay")
    return "C119 SOURCE REPLAY PASS | same SHA256, 160 pages, 187927 characters, four zero counts and pedal=60"


def validate_rating(root: Path, ledger: dict) -> None:
    decisions = ledger["rating_decisions"]
    require(decisions["L1"]["decision"] == "REFUSED_ORIGINAL_R7_REQUEST" and
            decisions["L1"]["blocker"] == "B3-R7-C119", "L1 refusal")
    require(decisions["L2"]["decision"] == "SCOPED_AWARDED" and
            decisions["L2"]["effective_reading_interface"] == "B3-CAL-05" and
            decisions["L2"]["includes_classical_antipedal_naming_equivalence"] is False,
            "scoped L2 boundary")
    require(decisions["L3"]["decision"] == decisions["L4"]["decision"] == "NOT_ADJUDICATED",
            "L3/L4 non-adjudication")
    r8 = json.loads((root / R8A.LEDGER).read_text(encoding="utf-8"))
    future = [card["id"] for card in r8["cards"] if card["status"] == "FUTURE_L3_CANDIDATE_SPEC"]
    require(future == ["B3-Q-07", "B3-Q-08"], "future L3 specification guard")
    main_text = (root / MAIN).read_text(encoding="utf-8")
    require("限定范围 L1 拒绝" in main_text and "scoped L1 under the original R7 request is refused" in main_text,
            "bilingual L1 refusal absent")
    require("限定范围 L2 授予" in main_text and "scoped L2 is awarded" in main_text,
            "bilingual scoped L2 decision absent")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--b3-root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--yiu-pdf", type=Path)
    parser.add_argument("--require-frozen-pdf", action="store_true")
    arguments = parser.parse_args()
    root = arguments.b3_root.resolve()
    ledger = json.loads((root / LEDGER).read_text(encoding="utf-8"))
    require(ledger["schema"] == "B3-R9-whole-book-review-ledger-v0.1" and
            ledger["revision"] == "R9-v0.1@2026-12-08" and
            ledger["status"] == "R9_SCOPED_L1_REFUSED_SCOPED_L2_AWARDED", "R9 ledger header")
    require(ledger["scope"]["security"] == "没有新增凭据、秘密文件、敏感数据操作或其他安全授权。",
            "security scope")
    validate_documents(root, ledger)
    print("DOCUMENT PASS | 13 bilingual treatises; historical 1662 formulas and 44 tables per language")
    link_count = validate_all_markdown_links(root)
    print(f"LINK PASS | {link_count} local Markdown links resolve inside the canonical tree")
    cards = validate_cards(root, ledger)
    print("CARD PASS | 110 mirrored cards, 119 R7 candidates, 205 aliases and both executed matrices")
    validate_dependencies(root, cards, ledger)
    print("DEPENDENCY PASS | 411 records; 217 formal-card edges; 103 object edges; no cycle or self-loop")
    validate_sources(root, cards, ledger)
    print("SOURCE PASS | six frozen sources, dated ETC scope and legacy PENDING statuses preserved")
    validate_correction(root, ledger)
    print("CORRECTION PASS | B3-CAL-05 gives the sole effective Q06 summary override; R8 bytes remain")
    entries = validate_historical_manifests(root)
    print(f"HISTORY MANIFEST PASS | {entries} R1--R8 entries; path and canonical_path schemas both covered")
    source_message = validate_c119(root, ledger, arguments.yiu_pdf, arguments.require_frozen_pdf)
    print(source_message)
    validate_rating(root, ledger)
    print("RATING PASS | original scoped-L1 request refused; scoped L2 bounded; L3/L4 not adjudicated")
    print("B3-DM-87 PASS | 13 documents, 110 cards, 411 dependencies and all source/correction/rating gates")
    print("SCOPE: machine consistency supports proof review; no external completeness, general RCF algorithm or GitHub synchronization")


if __name__ == "__main__":
    main()
