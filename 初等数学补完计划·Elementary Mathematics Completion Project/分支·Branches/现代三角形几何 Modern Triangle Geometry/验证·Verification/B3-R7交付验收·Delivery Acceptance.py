#!/usr/bin/env python3
r"""B3 R7 bilingual, genealogy, dependency, program and manifest acceptance.

Run with --b3-root pointing at a fully restored B3 directory. The R1--R6
canonical payloads must already be present. AST parsing and fresh certificate
execution are separate checks. No closure level is granted and no R8 is entered.
"""

from __future__ import annotations

import argparse
import ast as py_ast
import collections
import hashlib
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import urllib.parse

import yaml


GENEALOGY = "三角形谱系与对象卡·Triangle Genealogy and Object Cards.md"
CORE = "方法目录·Method Catalog.md"
CORE_III = "核心定理 III·Core Theorems III.md"
CORE_II = "核心定理 II·Core Theorems II.md"
CORE_I = "核心定理 I·Core Theorems I.md"
SURVEY = "测绘·Survey.md"
MONOGRAPHS = "专著与原始文献·Monographs and Primary Sources.md"
PLAN = "施工规划·Construction Plan.md"
CALIBRATION = "施工校准与勘误·Construction Calibration and Corrections.md"
SCHEMAS = "语料冻结与卡片规范·Corpus Freeze and Card Schemas.md"
AXIOMS = "公理与定义·Axioms and Definitions.md"
RECORD = "验证·Verification/B3-R7验证记录·Verification Record.md"
CERTIFICATE = "验证·Verification/B3-R7谱系与退化证书·Genealogy and Degeneracy Certificates.py"
CASE_CERTIFICATE = "验证·Verification/B3-R7逐卡分案证书·Card-by-Card Case Certificates.py"
LEDGER = "验证·Verification/B3-R7候选与去重台账.json"
ACCEPTANCE = "验证·Verification/B3-R7交付验收·Delivery Acceptance.py"
MANIFEST = "验证·Verification/B3-R7文件清单.json"
PANDOC_FORMAT = "markdown+tex_math_dollars+tex_math_single_backslash"

TEXT_DEPENDENCIES = {
    CORE, CORE_III, CORE_II, CORE_I, SURVEY, MONOGRAPHS,
    PLAN, CALIBRATION, SCHEMAS, AXIOMS,
}
TEXT_PAYLOAD = TEXT_DEPENDENCIES | {GENEALOGY}
CASES = {
    "general", "isosceles", "equilateral", "right_triangle",
    "sideline_point", "zero_coordinate_sum", "zero_denominator",
}
SECTOR_COUNTS = {
    "T01": 7, "T02": 29, "T03": 12, "T04": 10,
    "T05": 7, "T06": 4, "T07": 4, "T08": 4,
}
EXPECTED_BY_CASE = {
    "general": 73, "isosceles": 71, "equilateral": 71,
    "right_triangle": 71, "sideline_point": 26,
    "zero_coordinate_sum": 47, "zero_denominator": 23,
}
EXPECTED_BY_SECTOR = {
    "T01": 36, "T02": 144, "T03": 66, "T04": 53,
    "T05": 44, "T06": 24, "T07": 10, "T08": 5,
}
EXPECTED_DECISIONS = {
    "NEW": 77, "ALIAS_OF": 22, "SPLIT_FROM": 3,
    "OUT_OF_SCOPE": 16, "PENDING_EQUIVALENCE": 1,
}
ETC_TARGETS = {
    "B3-R7-C086": "T02-O01", "B3-R7-C087": "T02-O05",
    "B3-R7-C088": "T02-O06", "B3-R7-C089": "T02-O07",
    "B3-R7-C090": "T02-O08", "B3-R7-C091": "T02-O12",
    "B3-R7-C092": "T02-O10", "B3-R7-C093": "T02-O11",
    "B3-R7-C094": "T02-O09", "B3-R7-C095": "T02-O17",
    "B3-R7-C096": "T02-O13", "B3-R7-C097": "T02-O14",
    "B3-R7-C098": "T02-O15", "B3-R7-C099": "T02-O16",
}
SPLIT_TARGETS = {
    "B3-R7-C100": ["T01-O04", "T01-O05"],
    "B3-R7-C101": ["T03-O11", "T03-O12"],
    "B3-R7-C102": ["T05-O03", "T05-O04"],
}

# The 34 R1--R6 canonical payloads are append-only history.
PROTECTED = {
    SURVEY: "f284709ab9c27e6598ae1f7210eed340df274215a1630b9d2bea07ac41a8e1eb",
    MONOGRAPHS: "f2ab15b1af4c8d7f68dcc5c049bbc6a35cf636e59ab373d4826dce61c39f810f",
    PLAN: "fc9fbc7581540d9e328f9078e3526a4277ee1e0ae8abd38e58a48d06509611ca",
    CALIBRATION: "2b1a8ef9e24deee0014d30a4ba2b349ee4432c56a04370a02b19f7b4db909025",
    SCHEMAS: "19fb894224f93f2da23f5fb5d663f278ef473d1116906f194d403bd5940f80d4",
    AXIOMS: "08f8da318bbd9c26176ed44a6552f8284c7dbe4dd07ea6e3d6c6281606bd0705",
    CORE_I: "a1303f169bcb77ab94640b560fc269529a9b86f49c2f6eb75f3ff17c1d3ac5fc",
    "验证·Verification/B3-R1坐标与退化校准·Coordinate Calibration.py": "2de6a5f6af183f54fb5b6a7b561fd2d4071dfc1c2603e2481309308e65f3dbed",
    "验证·Verification/B3-R1交付验收·Delivery Acceptance.py": "5de8639a7f0fa8989717a459d82e7ff4dc691977b30f6c67d86ac2b66a9924cd",
    "验证·Verification/B3-R1验证记录·Verification Record.md": "7cd6b452910e1abcccdd24268b23fd0b30c771b7ae14bfc1b2f990b95a98509a",
    "验证·Verification/B3-R1文件清单.json": "82895a774ac2cfda907b8e1ae282212d9ba7066094d9dd20c42f91fcc5876976",
    "验证·Verification/B3-R2符号与构造证书·Symbolic and Construction Certificates.py": "7dc09a06449bfb96329fdf9c5cf95f7a34c2aee1cff951831739ee562b904257",
    "验证·Verification/B3-R2交付验收·Delivery Acceptance.py": "4b80b08a83de113505fcffb7f3508760b00c5da00c350cfac75fdf860bbe5a94",
    "验证·Verification/B3-R2验证记录·Verification Record.md": "9cecc93f3fa83a6909e4e77c7888ac6f6999309b20ff7d5ce9b98eef2a34ba57",
    "验证·Verification/B3-R2文件清单.json": "40d4fae67732c06c3c699400c661af8cd4ec370932913690fa58b689cf5e1bc5",
    "验证·Verification/B3-R3定理证书与特殊分案·Theorem Certificates and Special Cases.py": "856f4f61725f986f54839f7a2392b22a0ddaab1336514d47b8a8d1a99244e8d3",
    "验证·Verification/B3-R3交付验收·Delivery Acceptance.py": "10e24bb70bc896ea51875ee91b79770c7e68fd1b4f0f9b705fceddc23f3fc0bd",
    "验证·Verification/B3-R3验证记录·Verification Record.md": "357ca792167bc1b16345d9939470d0b73e74f1060e4546ceab818ffd967b4540",
    "验证·Verification/B3-R3文件清单.json": "bafd01bfd43016078c8e2af2bf286ead55b03dddcc5bcf0583a733e66305f574",
    CORE_II: "cd4653f21bc744ee57bc43ef75bea95e6dc5ce58e6ad18365ffd677c55d73d71",
    "验证·Verification/B3-R4中心与相切证书·Center and Tangency Certificates.py": "57fc0cf61bc764f1c1146cff927a3c71a1822aaea788c1dd6fed3b35277829ac",
    "验证·Verification/B3-R4交付验收·Delivery Acceptance.py": "828fae3ec1d4f5dba52f90e1ec8ea9ad723d97be823a16ad8fe893e0139a79d3",
    "验证·Verification/B3-R4验证记录·Verification Record.md": "712c69e9c8083449d0bcfda0351aa3fa3cc049ae7e9ca76f5654e18ed1a29564",
    "验证·Verification/B3-R4文件清单.json": "3b63c9690884644b7264c1b8f0a1230a66ce76161c00371c349948194f580eae",
    CORE_III: "3667db2cad4dd4c430c268ce53eb42a9acc104c632acfd549197884142637168",
    "验证·Verification/B3-R5派生共轭与参数证书·Derived Conjugacy and Parameter Certificates.py": "024f1118c56515511984f1614fd51a982c6c44a9735f2d9e01930f4ed9dea281",
    "验证·Verification/B3-R5交付验收·Delivery Acceptance.py": "fc500c5556d84d4f3e9d640aa94939f610e6a14381f7be3d019881975b5dfb86",
    "验证·Verification/B3-R5验证记录·Verification Record.md": "658403bf08ad4886ca94c9becd9b91e404584fe2435f15db60710269ad301f3d",
    "验证·Verification/B3-R5文件清单.json": "ad30a51b1333556f728e581f771168e41440a72b7fb798af2396b41f6be9e835",
    CORE: "53dddc547e81dd0d83ae7910977b79c1f0eeb3afab94efbe05c10568df93b3a8",
    "验证·Verification/B3-R6验证记录·Verification Record.md": "4dc655105c49b35d70d0b9bdd5a2bbbca01c32008b9df48264a1fbe2a573731c",
    "验证·Verification/B3-R6方法与失效证书·Method and Failure Certificates.py": "d857b53209359e1767caf62ddb2778ff26a9bbfa80531891c9b7671ee8625694",
    "验证·Verification/B3-R6交付验收·Delivery Acceptance.py": "7305d862ac4708ed101423c541ad7eaf404b2905bdd8b2e40b19f0912ad1ff01",
    "验证·Verification/B3-R6文件清单.json": "b53045e1298f52f32ff0591796db85761e89ecd1f837e7e01cee262ca832df38",
}

EXPECTED = {
    GENEALOGY: {"headings": 16, "numbered": 8, "card_headings": 77,
                "tables": 6, "math": 0, "code": 77},
    RECORD: {"headings": 8, "numbered": 8, "card_headings": 0,
             "tables": 6, "math": 0, "code": 1},
}
REQUIRED_CARD_FIELDS = {
    "id", "kind", "status", "title_zh", "title_en", "aliases", "sector",
    "definition", "domain", "degeneracy", "sources", "evidence", "dependencies",
    "dedup_key", "verification", "non_entailments", "revision",
}


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def pandoc_ast(markdown: str) -> dict:
    process = subprocess.run(
        ["pandoc", "-f", PANDOC_FORMAT, "-t", "json"],
        input=markdown, text=True, capture_output=True, check=True,
    )
    return json.loads(process.stdout)


def walk(value, node_type: str) -> list:
    output = []
    if isinstance(value, dict):
        if value.get("t") == node_type:
            output.append(value)
        for child in value.values():
            output.extend(walk(child, node_type))
    elif isinstance(value, list):
        for child in value:
            output.extend(walk(child, node_type))
    return output


def split_bilingual(text: str) -> tuple[str, str]:
    require("## 中文版\n" in text and "## English Version\n" in text,
            "missing bilingual section markers")
    chinese = text.split("## 中文版\n", 1)[1].split("## English Version\n", 1)[0]
    english = text.split("## English Version\n", 1)[1]
    return chinese, english


def normalized_math(math_text: str) -> str:
    return re.sub(r"\s+", "", math_text)


def math_counter(tree: dict) -> collections.Counter:
    return collections.Counter(
        normalized_math(node["c"][1]) for node in walk(tree, "Math")
    )


def table_shape(table: dict) -> tuple:
    content = table["c"]
    column_count = len(content[2])
    rows = []
    for row in walk(content, "Row"):
        rows.append(tuple(len(cell) for cell in row["c"][1]))
    return column_count, tuple(rows)


def code_blocks(tree: dict) -> list[str]:
    return [node["c"][1] for node in walk(tree, "CodeBlock")]


def identifiers(text: str) -> collections.Counter:
    pattern = r"B3-(?:AX|CAL|DM|THM|EX|S|M)-\d+|B3-R7-(?:C\d{3}|REL-\d{3})"
    return collections.Counter(re.findall(pattern, text))


def evidence_counts(text: str) -> dict[str, int]:
    markers = [
        "DEFINED_HERE", "PROVED_HERE", "STANDARD_EXTERNAL",
        "DATABASE_ASSERTION", "SYMBOLIC_CERTIFICATE", "FINITE_COMPUTED local",
        "NUMERIC_EXPERIMENT", "PASSAGES", "PENDING_EQUIVALENCE",
    ]
    return {marker: text.count(marker) for marker in markers}


def local_links(text: str) -> list[str]:
    destinations = re.findall(r"(?<!!)\[[^\]]+\]\(([^)]+)\)", text)
    return [
        destination for destination in destinations
        if not re.match(r"^[a-z]+://", destination) and not destination.startswith("#")
    ]


def validate_document(root: Path, relative: str) -> dict:
    path = root / relative
    text = path.read_text(encoding="utf-8")
    chinese, english = split_bilingual(text)
    cn_tree, en_tree = pandoc_ast(chinese), pandoc_ast(english)
    cn_math, en_math = math_counter(cn_tree), math_counter(en_tree)
    require(cn_math == en_math, f"formula multiset mismatch: {relative}")
    cn_tables = [table_shape(node) for node in walk(cn_tree, "Table")]
    en_tables = [table_shape(node) for node in walk(en_tree, "Table")]
    require(cn_tables == en_tables, f"table shape mismatch: {relative}")
    require(code_blocks(cn_tree) == code_blocks(en_tree),
            f"code block mismatch: {relative}")
    require(identifiers(chinese) == identifiers(english),
            f"identifier multiset mismatch: {relative}")
    require(evidence_counts(chinese) == evidence_counts(english),
            f"evidence marker mismatch: {relative}")
    cn_h3 = [node for node in walk(cn_tree, "Header") if node["c"][0] == 3]
    en_h3 = [node for node in walk(en_tree, "Header") if node["c"][0] == 3]
    cn_h4 = [node for node in walk(cn_tree, "Header") if node["c"][0] == 4]
    en_h4 = [node for node in walk(en_tree, "Header") if node["c"][0] == 4]
    require(len(cn_h3) == len(en_h3), f"heading count mismatch: {relative}")
    require(len(cn_h4) == len(en_h4), f"card heading count mismatch: {relative}")
    start = 0 if relative == GENEALOGY else 1
    expected_numbers = [str(i) for i in range(start, start + 8)]
    cn_numbers = re.findall(r"^###\s+(\d+)\.", chinese, re.M)
    en_numbers = re.findall(r"^###\s+(\d+)\.", english, re.M)
    require(cn_numbers == en_numbers == expected_numbers,
            f"numbered heading sequence mismatch: {relative}")
    stats = {
        "headings": len(cn_h3), "numbered": len(cn_numbers),
        "card_headings": len(cn_h4), "tables": len(cn_tables),
        "math": sum(cn_math.values()), "code": len(code_blocks(cn_tree)),
    }
    require(stats == EXPECTED[relative],
            f"unexpected document statistics: {relative}: {stats}")
    for destination in local_links(text):
        target_text = urllib.parse.unquote(destination.split("#", 1)[0])
        target = (path.parent / target_text).resolve()
        require(target.is_file(), f"missing local link target: {relative}: {destination}")
        require(target == root.resolve() or root.resolve() in target.parents,
                f"local link escapes B3 root: {relative}: {destination}")
    return {**stats, "links": len(local_links(text)), "sha256": sha256(path)}


def validate_recursive_text_links(root: Path) -> None:
    closure = set()
    pending = [GENEALOGY, CORE]
    while pending:
        relative = pending.pop()
        if relative in closure:
            continue
        closure.add(relative)
        path = root / relative
        for destination in local_links(path.read_text(encoding="utf-8")):
            target_text = urllib.parse.unquote(destination.split("#", 1)[0])
            target = (path.parent / target_text).resolve()
            require(target.is_file(), f"recursive link target missing: {relative}: {destination}")
            require(root.resolve() in target.parents,
                    f"recursive link escapes root: {destination}")
            linked = target.relative_to(root.resolve()).as_posix()
            require(linked in TEXT_PAYLOAD,
                    f"text closure contains undeclared payload: {linked}")
            pending.append(linked)
    require(closure == TEXT_PAYLOAD,
            f"recursive text closure mismatch: {sorted(closure)}")


def expected_card_ids() -> list[str]:
    return [
        f"{sector}-O{number:02d}"
        for sector, count in SECTOR_COUNTS.items()
        for number in range(1, count + 1)
    ]


def validate_cards_and_ledger(root: Path) -> None:
    ledger = json.loads((root / LEDGER).read_text(encoding="utf-8"))
    require(ledger["schema"] == "B3-R7-coverage-ledger-v0.1", "ledger schema mismatch")
    require(ledger["revision"] == "R7-v0.1@2026-12-07", "ledger revision mismatch")
    require(ledger["status"] == "SCOPED_L1_CANDIDATES_ONLY_NO_RATING",
            "ledger status must deny a rating")
    require(ledger["scope"]["security"] ==
            "没有新增凭据、秘密文件、敏感数据操作或其他安全授权。",
            "security boundary changed")
    require("no R8" in ledger["scope"]["stop_line"], "R8 stop line missing")

    text = (root / GENEALOGY).read_text(encoding="utf-8")
    chinese, english = split_bilingual(text)
    cn_blocks = code_blocks(pandoc_ast(chinese))
    en_blocks = code_blocks(pandoc_ast(english))
    require(cn_blocks == en_blocks and len(cn_blocks) == 77,
            "77 byte-identical mirrored YAML object cards required")
    yaml_cards = [yaml.safe_load(block) for block in cn_blocks]
    cards = ledger["cards"]
    require(yaml_cards == cards, "YAML and JSON object cards differ")
    ids = expected_card_ids()
    require([card["id"] for card in cards] == ids, "object-card sequence mismatch")
    require(len({card["dedup_key"] for card in cards}) == 77,
            "deduplication keys are not unique")
    id_set = set(ids)
    graph = {identifier: [] for identifier in ids}
    for card in cards:
        identifier = card["id"]
        require(set(card) == REQUIRED_CARD_FIELDS,
                f"card field set mismatch: {identifier}")
        require(card["kind"] == "OBJECT" and card["status"] == "ACTIVE",
                f"card kind/status mismatch: {identifier}")
        require(card["revision"].startswith("R7-v0.1@2026-12-07"),
                f"card revision mismatch: {identifier}")
        verification = card["verification"]
        require(len(verification) == len(set(verification)),
                f"duplicate verification link: {identifier}")
        require(all(re.fullmatch(r"B3-DM-(?:6[1-9]|7[0-5])", item)
                    for item in verification),
                f"invalid verification link: {identifier}")
        graph[identifier] = [item for item in card["dependencies"] if item in id_set]
        for dependency in card["dependencies"]:
            if re.fullmatch(r"T\d{2}-O\d{2}", dependency):
                require(dependency in id_set,
                        f"unresolved object dependency: {identifier}: {dependency}")
    edge_count = sum(map(len, graph.values()))
    require(edge_count == 103, f"object dependency edge count is {edge_count}, not 103")
    visiting, visited = set(), set()

    def visit(identifier: str) -> None:
        require(identifier not in visiting, f"object dependency cycle at {identifier}")
        if identifier in visited:
            return
        visiting.add(identifier)
        for dependency in graph[identifier]:
            visit(dependency)
        visiting.remove(identifier)
        visited.add(identifier)

    for identifier in graph:
        visit(identifier)

    candidates = ledger["candidates"]
    require([item["candidate_id"] for item in candidates] ==
            [f"B3-R7-C{number:03d}" for number in range(1, 120)],
            "candidate sequence mismatch")
    decisions = collections.Counter(item["decision"] for item in candidates)
    require(decisions == collections.Counter(EXPECTED_DECISIONS),
            f"candidate disposition mismatch: {decisions}")
    new_targets = [item["target"] for item in candidates if item["decision"] == "NEW"]
    require(new_targets == ids, "NEW candidates do not biject to the 77 principal cards")
    by_candidate = {item["candidate_id"]: item for item in candidates}
    for identifier, target in ETC_TARGETS.items():
        item = by_candidate[identifier]
        require(item["decision"] == "ALIAS_OF" and item["target"] == target,
                f"ETC mapping mismatch: {identifier}")
        require("@2026-12-07" in item["origin_ref"],
                f"ETC access date missing: {identifier}")
        require(any("DATABASE_ASSERTION" in source for source in item["sources"]),
                f"ETC evidence label missing: {identifier}")
    for identifier, target in SPLIT_TARGETS.items():
        item = by_candidate[identifier]
        require(item["decision"] == "SPLIT_FROM" and item["target"] == target,
                f"split mapping mismatch: {identifier}")
    blockers = [item for item in candidates if item["blocks_scoped_L1"]]
    require(len(blockers) == 1 and blockers[0]["candidate_id"] == "B3-R7-C119",
            "C119 must be the unique candidate-level scoped-L1 blocker")
    c119 = by_candidate["B3-R7-C119"]
    require(c119["decision"] == "PENDING_EQUIVALENCE" and
            c119["target"] == "T04-O03" and c119["source_gap"],
            "C119 pending-equivalence source gap is not explicit")
    require(ledger["rating_blockers"] == [{
        "candidate_id": "B3-R7-C119",
        "reason": "PENDING_EQUIVALENCE for classical antipedal naming",
        "r9_action": "resolve with an exact general equivalence and auditable frozen-source definition, or refuse scoped L1",
    }], "rating blocker registry mismatch")

    require(len(ledger["relations"]) == 9, "nine conditional relations required")
    require([item["relation_id"] for item in ledger["relations"]] ==
            [f"B3-R7-REL-{number:03d}" for number in range(1, 10)],
            "conditional relation sequence mismatch")
    require(len(ledger["alias_index"]) == 205, "205 alias-index entries required")
    require(all(item["target"] in id_set for item in ledger["alias_index"]),
            "alias index contains an unresolved target")
    etc_aliases = [item for item in ledger["alias_index"]
                   if item.get("kind") == "DATED_ETC_ALIAS"]
    require(len(etc_aliases) == 14 and
            all(item["access_date"] == "2026-12-07" for item in etc_aliases),
            "fourteen dated ETC alias-index entries required")
    require(ledger["independent_counts"]["object_dependency_edges"] == 103 and
            ledger["independent_counts"]["object_dependency_cycles"] == 0,
            "independent dependency counts mismatch")

    matrix = ledger["test_matrix"]
    require(set(matrix["cases"]) == CASES, "test-case registry mismatch")
    require(set(matrix["by_card"]) == id_set, "matrix card set mismatch")
    flat = []
    for identifier, row in matrix["by_card"].items():
        require(set(row) == CASES, f"matrix case set mismatch: {identifier}")
        for case, cell in row.items():
            flat.append((identifier, case, cell))
            if cell["status"] == "EXECUTED":
                tests = cell["tests"]
                require("B3-DM-75" in tests and len(tests) == len(set(tests)),
                        f"executed cell lacks unique DM75 linkage: {identifier}/{case}")
            else:
                require(cell["status"] == "NOT_APPLICABLE",
                        f"unknown matrix status: {identifier}/{case}")
                require(not cell["tests"] and "／" in cell["reason"],
                        f"N/A cell lacks structural bilingual reason: {identifier}/{case}")
        has_execution = any(cell["status"] == "EXECUTED" for cell in row.values())
        card = cards[ids.index(identifier)]
        require(("B3-DM-75" in card["verification"]) == has_execution,
                f"card/DM75 linkage mismatch: {identifier}")
    require(len(flat) == 539, "matrix must contain 539 cells")
    counts = collections.Counter(cell["status"] for _, _, cell in flat)
    require(counts == collections.Counter({"EXECUTED": 382, "NOT_APPLICABLE": 157}),
            f"matrix execution counts mismatch: {counts}")
    require(matrix["counts"] == {"EXECUTED": 382, "NOT_APPLICABLE": 157, "TOTAL": 539},
            "matrix count registry mismatch")
    by_case = collections.Counter(case for _, case, cell in flat if cell["status"] == "EXECUTED")
    by_sector = collections.Counter(
        identifier[:3] for identifier, _, cell in flat if cell["status"] == "EXECUTED"
    )
    require(dict(by_case) == EXPECTED_BY_CASE, f"matrix by-case mismatch: {by_case}")
    require(dict(by_sector) == EXPECTED_BY_SECTOR, f"matrix by-sector mismatch: {by_sector}")
    require(sum("B3-DM-75" in card["verification"] for card in cards) == 73,
            "exactly 73 cards have executed DM75 cells")


def validate_python(root: Path) -> None:
    for relative in (CERTIFICATE, CASE_CERTIFICATE, ACCEPTANCE):
        source = (root / relative).read_text(encoding="utf-8")
        py_ast.parse(source, filename=relative)
    environment = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    family = subprocess.run(
        ["python3", str(root / CERTIFICATE)], text=True,
        capture_output=True, check=True, env=environment,
    )
    lines = family.stdout.splitlines()
    for number in range(61, 75):
        require(any(line.startswith(f"B3-DM-{number} PASS") for line in lines),
                f"missing certificate pass B3-DM-{number}")
    require("ALL B3-R7 GENEALOGY AND DEGENERACY CERTIFICATES PASSED 14/14" in lines,
            "missing final 14/14 certificate marker")
    require(any("NO L1 RATING" in line and "NO R8" in line for line in lines),
            "family certificate stop line missing")
    case_run = subprocess.run(
        ["python3", str(root / CASE_CERTIFICATE)], text=True,
        capture_output=True, check=True, env=environment,
    )
    case_lines = case_run.stdout.splitlines()
    require(any(line.startswith("B3-DM-75 PASS") for line in case_lines),
            "missing B3-DM-75 pass")
    require("EXECUTED 382 | NOT_APPLICABLE 157 | TOTAL 539" in case_lines,
            "fresh DM75 count output mismatch")
    require(any("Every EXECUTED cell was individually evaluated" in line
                for line in case_lines), "individual-execution marker missing")
    require(any("NO GENERAL PROOF FROM FINITE CASES" in line and
                "NO L1 RATING" in line and "NO R8" in line for line in case_lines),
            "DM75 evidence and stop line missing")


def manifest_expected() -> set[str]:
    return TEXT_PAYLOAD | {RECORD, CERTIFICATE, CASE_CERTIFICATE, LEDGER, ACCEPTANCE}


def validate_manifest(root: Path) -> None:
    manifest = json.loads((root / MANIFEST).read_text(encoding="utf-8"))
    require(manifest["round"] == "B3-R7", "wrong manifest round")
    require(manifest["manifest_excludes_itself"] is True,
            "manifest must expressly exclude itself")
    require(manifest["canonical_payload_count_including_manifest"] == 17,
            "manifest scope including itself must contain seventeen files")
    require(manifest["new_R7_canonical_payload_count_including_manifest"] == 7,
            "R7 increment including manifest must contain seven files")
    require(len(manifest["files"]) == 16,
            "manifest must list sixteen entries excluding itself")
    listed = set()
    for entry in manifest["files"]:
        relative = entry["path"]
        require(relative not in listed, f"duplicate manifest path: {relative}")
        listed.add(relative)
        pure = PurePosixPath(relative)
        require(not pure.is_absolute() and ".." not in pure.parts,
                f"unsafe manifest path: {relative}")
        path = root / relative
        require(path.is_file(), f"manifest file missing: {relative}")
        require(entry["sha256"] == sha256(path), f"manifest hash mismatch: {relative}")
        require(entry["bytes"] == path.stat().st_size,
                f"manifest size mismatch: {relative}")
        expected_layer = (
            "verification" if relative.startswith("验证·Verification/")
            else "text" if relative == GENEALOGY else "text-dependency"
        )
        require(entry["layer"] == expected_layer,
                f"manifest layer mismatch: {relative}")
    require(listed == manifest_expected(), "manifest payload set mismatch")


def validate_protected(root: Path) -> None:
    require(len(PROTECTED) == 34, "thirty-four pre-R7 payloads must be protected")
    for relative, expected in PROTECTED.items():
        path = root / relative
        require(path.is_file(), f"protected file missing: {relative}")
        require(sha256(path) == expected, f"protected file changed: {relative}")


def validate_no_caches(root: Path) -> None:
    offenders = [
        path for path in root.rglob("*")
        if "__pycache__" in path.parts or path.suffix in {".pyc", ".pyo"}
    ]
    require(not offenders, f"cache artifacts found: {offenders}")


def validate_scope(root: Path) -> None:
    expected = set(PROTECTED) | manifest_expected() | {MANIFEST}
    actual = {
        path.relative_to(root).as_posix()
        for path in root.rglob("*") if path.is_file()
    }
    require(actual == expected,
            f"canonical scope mismatch; missing={sorted(expected-actual)}, extra={sorted(actual-expected)}")
    require(len(actual) == 41,
            "R7 restored tree must contain exactly forty-one canonical payloads")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--b3-root", type=Path, default=Path(__file__).resolve().parent.parent,
    )
    arguments = parser.parse_args()
    root = arguments.b3_root.resolve()
    require(root.is_dir(), f"B3 root does not exist: {root}")
    validate_protected(root)
    for relative in (GENEALOGY, RECORD):
        stats = validate_document(root, relative)
        print(f"DOCUMENT PASS {relative}: {stats}")
    validate_recursive_text_links(root)
    print("LINK PASS: eleven-document recursive text closure is exact and remains inside the B3 root")
    validate_cards_and_ledger(root)
    print("CARD PASS: 77 mirrored YAML/JSON cards, 119 dispositions, 205 aliases, 9 relations and 103 acyclic edges")
    print("MATRIX PASS: 382 executed cells, 157 structural N/A cells, 539 total; DM75 links are exact")
    validate_python(root)
    print("PROGRAM PASS: AST parsing and fresh B3-DM-61--75 execution are separate and complete")
    validate_manifest(root)
    print("MANIFEST PASS: 16 listed entries; manifest itself completes the 17-file manifest scope and 7-file R7 increment")
    validate_no_caches(root)
    validate_scope(root)
    print("HISTORY PASS: all 34 pre-R7 canonical payloads are byte-for-byte unchanged")
    print("SCOPE PASS: exactly 41 restored canonical payloads; no cache or undeclared R8 material")
    print("RATING BLOCK PASS: B3-R7-C119 remains PENDING_EQUIVALENCE and blocks scoped L1")
    print("ALL B3-R7 DELIVERY ACCEPTANCE CHECKS PASSED")
    print("SCOPE: local R7 acceptance only; scoped L1 candidates only, no rating, no GitHub synchronization and no R8")


if __name__ == "__main__":
    main()
