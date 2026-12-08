#!/usr/bin/env python3
r"""B3 R6 bilingual, method-card, dependency, program and manifest acceptance.

Run with --b3-root pointing at a fully restored B3 directory. The R1/R2/R3/R4/R5
verification payloads must already be present. AST parsing and fresh certificate
execution are separate checks. No closure level is granted.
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


CORE = "方法目录·Method Catalog.md"
CORE_III = "核心定理 III·Core Theorems III.md"
CORE_II = "核心定理 II·Core Theorems II.md"
CORE_I = "核心定理 I·Core Theorems I.md"
RECORD = "验证·Verification/B3-R6验证记录·Verification Record.md"
CERTIFICATE = "验证·Verification/B3-R6方法与失效证书·Method and Failure Certificates.py"
ACCEPTANCE = "验证·Verification/B3-R6交付验收·Delivery Acceptance.py"
MANIFEST = "验证·Verification/B3-R6文件清单.json"
PANDOC_FORMAT = "markdown+tex_math_dollars+tex_math_single_backslash"

SURVEY = "测绘·Survey.md"
MONOGRAPHS = "专著与原始文献·Monographs and Primary Sources.md"
PLAN = "施工规划·Construction Plan.md"
CALIBRATION = "施工校准与勘误·Construction Calibration and Corrections.md"
SCHEMAS = "语料冻结与卡片规范·Corpus Freeze and Card Schemas.md"
AXIOMS = "公理与定义·Axioms and Definitions.md"
TEXT_PAYLOAD = {CORE, CORE_III, CORE_II, CORE_I, SURVEY, MONOGRAPHS,
                PLAN, CALIBRATION, SCHEMAS, AXIOMS}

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
}

EXPECTED = {
    CORE: {"headings": 12, "tables": 4, "math": 303, "code": 8},
    RECORD: {"headings": 7, "tables": 4, "math": 0, "code": 1},
}

EXPECTED_VERIFICATION = {
    f"B3-M-{number:02d}": [f"B3-DM-{number + 52}"] for number in range(1, 9)
}

EXPECTED_DEPENDENCIES = {
    "B3-M-01": ["B3-AX-01", "B3-THM-01", "B3-THM-02", "B3-THM-03", "B3-THM-04"],
    "B3-M-02": ["B3-AX-01", "B3-AX-03", "B3-AX-04", "B3-AX-05", "B3-THM-01", "B3-THM-08"],
    "B3-M-03": ["B3-AX-01", "B3-AX-08", "B3-THM-05", "Lemma 3.1"],
    "B3-M-04": ["B3-AX-01", "B3-AX-08", "B3-THM-05", "B3-THM-06", "B3-THM-12", "B3-THM-13", "Lemma 3.2"],
    "B3-M-05": ["B3-AX-01", "B3-AX-08", "B3-THM-05", "B3-THM-06", "B3-THM-07"],
    "B3-M-06": ["B3-AX-01", "B3-AX-03", "B3-AX-04", "B3-AX-05", "B3-THM-13", "B3-THM-14", "B3-THM-17", "Lemma 3.3"],
    "B3-M-07": ["B3-M-02", "B3-THM-13"],
    "B3-M-08": ["B3-M-07", "B3-THM-07", "B3-THM-12"],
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


def math_counter(ast: dict) -> collections.Counter:
    return collections.Counter(normalized_math(node["c"][1]) for node in walk(ast, "Math"))


def table_shape(table: dict) -> tuple:
    content = table["c"]
    column_count = len(content[2])
    all_rows = []
    for row in walk(content, "Row"):
        cells = row["c"][1]
        all_rows.append(tuple(len(cell) for cell in cells))
    return column_count, tuple(all_rows)


def code_blocks(ast: dict) -> list[str]:
    return [node["c"][1] for node in walk(ast, "CodeBlock")]


def identifiers(text: str) -> collections.Counter:
    return collections.Counter(re.findall(r"B3-(?:AX|CAL|DM|THM|EX|S|M)-\d+", text))


def evidence_counts(text: str) -> dict[str, int]:
    markers = ["DEFINED_HERE", "PROVED_HERE", "STANDARD_EXTERNAL",
               "SYMBOLIC_CERTIFICATE", "FINITE_COMPUTED local",
               "NUMERIC_EXPERIMENT", "PASSAGES"]
    return {marker: text.count(marker) for marker in markers}


def local_links(text: str) -> list[str]:
    destinations = re.findall(r"(?<!!)\[[^\]]+\]\(([^)]+)\)", text)
    return [destination for destination in destinations
            if not re.match(r"^[a-z]+://", destination) and not destination.startswith("#")]


def validate_document(root: Path, relative: str) -> dict:
    path = root / relative
    text = path.read_text(encoding="utf-8")
    chinese, english = split_bilingual(text)
    cn_ast, en_ast = pandoc_ast(chinese), pandoc_ast(english)
    cn_math, en_math = math_counter(cn_ast), math_counter(en_ast)
    require(cn_math == en_math, f"formula multiset mismatch: {relative}")
    cn_tables = [table_shape(node) for node in walk(cn_ast, "Table")]
    en_tables = [table_shape(node) for node in walk(en_ast, "Table")]
    require(cn_tables == en_tables, f"table shape mismatch: {relative}")
    require(code_blocks(cn_ast) == code_blocks(en_ast), f"code block mismatch: {relative}")
    require(identifiers(chinese) == identifiers(english), f"identifier multiset mismatch: {relative}")
    require(evidence_counts(chinese) == evidence_counts(english), f"evidence marker mismatch: {relative}")
    cn_headings = [node for node in walk(cn_ast, "Header") if node["c"][0] == 3]
    en_headings = [node for node in walk(en_ast, "Header") if node["c"][0] == 3]
    require(len(cn_headings) == len(en_headings), f"heading count mismatch: {relative}")
    cn_numbers = re.findall(r"^###\s+(\d+)\.", chinese, re.M)
    en_numbers = re.findall(r"^###\s+(\d+)\.", english, re.M)
    require(cn_numbers == en_numbers == [str(i) for i in range(1, len(cn_numbers)+1)],
            f"numbered heading sequence mismatch: {relative}")
    stats = {"headings": len(cn_headings), "tables": len(cn_tables),
             "math": sum(cn_math.values()), "code": len(code_blocks(cn_ast))}
    require(stats == EXPECTED[relative], f"unexpected document statistics: {relative}: {stats}")
    for destination in local_links(text):
        target_text = urllib.parse.unquote(destination.split("#", 1)[0])
        target = (path.parent / target_text).resolve()
        require(target.exists(), f"missing local link target: {relative}: {destination}")
        require(target == root.resolve() or root.resolve() in target.parents,
                f"local link escapes B3 root: {relative}: {destination}")
    return {**stats, "links": len(local_links(text)), "sha256": sha256(path)}


def validate_recursive_text_links(root: Path) -> None:
    closure = set()
    pending = [CORE]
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
            require(root.resolve() in target.parents, f"recursive link escapes root: {destination}")
            linked = target.relative_to(root.resolve()).as_posix()
            require(linked in TEXT_PAYLOAD, f"text closure contains undeclared payload: {linked}")
            pending.append(linked)
    require(closure == TEXT_PAYLOAD, f"recursive text closure mismatch: {sorted(closure)}")


def validate_cards(root: Path) -> None:
    text = (root / CORE).read_text(encoding="utf-8")
    chinese, english = split_bilingual(text)
    cn_blocks = code_blocks(pandoc_ast(chinese))
    en_blocks = code_blocks(pandoc_ast(english))
    require(cn_blocks == en_blocks and len(cn_blocks) == 8, "eight mirrored YAML method cards required")
    cards = [yaml.safe_load(block) for block in cn_blocks]
    required_fields = {"id", "kind", "status", "title_zh", "title_en", "aliases",
                       "sector", "definition", "domain", "degeneracy", "sources",
                       "evidence", "dependencies", "dedup_key", "verification",
                       "non_entailments", "revision"}
    expected_ids = [f"B3-M-{number:02d}" for number in range(1, 9)]
    require([card["id"] for card in cards] == expected_ids, "method-card sequence mismatch")
    graph = {identifier: [] for identifier in expected_ids}
    for card in cards:
        identifier = card["id"]
        require(set(card) == required_fields, f"card field set mismatch: {identifier}")
        require(card["kind"] == "METHOD" and card["status"] == "ACTIVE",
                f"card kind/status mismatch: {identifier}")
        require(card["revision"] == "R6-v0.1@2026-12-07", f"card revision mismatch: {identifier}")
        require(card["verification"] == EXPECTED_VERIFICATION[identifier],
                f"card verification map mismatch: {identifier}")
        require(card["dependencies"] == EXPECTED_DEPENDENCIES[identifier],
                f"card dependencies mismatch: {identifier}")
        require(any(str(item).startswith("SYMBOLIC_CERTIFICATE") for item in card["evidence"]),
                f"symbolic certificate marker missing: {identifier}")
        if identifier == "B3-M-08":
            require(any(str(item).startswith("NUMERIC_EXPERIMENT") for item in card["evidence"]),
                    "numerical experiment marker missing: B3-M-08")
            require("PROVED_HERE" not in card["evidence"],
                    "numerical protocol must not acquire an unwritten general-proof marker")
        else:
            require("PROVED_HERE" in card["evidence"], f"general proof marker missing: {identifier}")
        source_text = " ".join(str(item) for item in card["sources"])
        if identifier <= "B3-M-06":
            require("B3-S01" in source_text and "PASSAGES" in source_text,
                    f"passage-level source marker missing: {identifier}")
        else:
            require("PROJECT" in source_text and "B3-S01" not in source_text,
                    f"project-only source boundary mismatch: {identifier}")
        graph[identifier] = [item for item in card["dependencies"] if item in graph]
    require(graph == {
        "B3-M-01": [], "B3-M-02": [], "B3-M-03": [], "B3-M-04": [],
        "B3-M-05": [], "B3-M-06": [], "B3-M-07": ["B3-M-02"],
        "B3-M-08": ["B3-M-07"],
    }, "inter-card dependency edges differ from the frozen R6 graph")
    visiting, visited = set(), set()

    def visit(identifier: str) -> None:
        require(identifier not in visiting, f"method dependency cycle at {identifier}")
        if identifier in visited:
            return
        visiting.add(identifier)
        for dependency in graph[identifier]:
            visit(dependency)
        visiting.remove(identifier)
        visited.add(identifier)

    for identifier in graph:
        visit(identifier)


def validate_python(root: Path) -> None:
    for relative in (CERTIFICATE, ACCEPTANCE):
        source = (root / relative).read_text(encoding="utf-8")
        py_ast.parse(source, filename=relative)
    environment = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    process = subprocess.run(["python3", str(root / CERTIFICATE)], text=True,
                             capture_output=True, check=True, env=environment)
    lines = process.stdout.splitlines()
    for number in range(53, 61):
        require(f"PASS B3-DM-{number}" in lines, f"missing certificate pass B3-DM-{number}")
    numeric = [line for line in lines if line.startswith("NUMERIC_EXPERIMENT B3-DM-60:")]
    require(len(numeric) == 1 and "candidate status only" in numeric[0]
            and "exact adjudication" in numeric[0], "numerical candidate separation marker missing")
    require("ALL B3-R6 METHOD AND FAILURE CHECKS PASSED (8/8)" in lines,
            "missing final 8/8 certificate marker")
    require(process.returncode == 0, "certificate execution failed")


def manifest_expected() -> set[str]:
    return {CORE, RECORD, CERTIFICATE, ACCEPTANCE,
            CORE_III, CORE_II, CORE_I, SURVEY, MONOGRAPHS,
            PLAN, CALIBRATION, SCHEMAS, AXIOMS}


def validate_manifest(root: Path) -> None:
    manifest = json.loads((root / MANIFEST).read_text(encoding="utf-8"))
    require(manifest["round"] == "B3-R6", "wrong manifest round")
    require(manifest["manifest_excludes_itself"] is True, "manifest must expressly exclude itself")
    require(manifest["canonical_payload_count_including_manifest"] == 14,
            "canonical payload count including manifest must be fourteen")
    require(len(manifest["files"]) == 13, "manifest must list thirteen entries excluding itself")
    listed = set()
    for entry in manifest["files"]:
        relative = entry["path"]
        require(relative not in listed, f"duplicate manifest path: {relative}")
        listed.add(relative)
        pure = PurePosixPath(relative)
        require(not pure.is_absolute() and ".." not in pure.parts, f"unsafe manifest path: {relative}")
        path = root / relative
        require(path.is_file(), f"manifest file missing: {relative}")
        require(entry["sha256"] == sha256(path), f"manifest hash mismatch: {relative}")
        require(entry["bytes"] == path.stat().st_size, f"manifest size mismatch: {relative}")
        expected_layer = "verification" if relative.startswith("验证·Verification/") else (
            "text" if relative == CORE else "text-dependency")
        require(entry["layer"] == expected_layer, f"manifest layer mismatch: {relative}")
    require(listed == manifest_expected(), "manifest payload set mismatch")


def validate_protected(root: Path) -> None:
    require(len(PROTECTED) == 29, "twenty-nine pre-R6 payloads must be protected")
    for relative, expected in PROTECTED.items():
        path = root / relative
        require(path.is_file(), f"protected file missing: {relative}")
        require(sha256(path) == expected, f"protected file changed: {relative}")


def validate_no_caches(root: Path) -> None:
    offenders = [path for path in root.rglob("*")
                 if "__pycache__" in path.parts or path.suffix in {".pyc", ".pyo"}]
    require(not offenders, f"cache artifacts found: {offenders}")


def validate_scope(root: Path) -> None:
    expected = set(PROTECTED) | manifest_expected() | {MANIFEST}
    actual = {path.relative_to(root).as_posix() for path in root.rglob("*") if path.is_file()}
    require(actual == expected,
            f"canonical scope mismatch; missing={sorted(expected-actual)}, extra={sorted(actual-expected)}")
    require(len(actual) == 34, "R6 restored tree must contain exactly thirty-four canonical payloads")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--b3-root", type=Path, default=Path(__file__).resolve().parent.parent)
    arguments = parser.parse_args()
    root = arguments.b3_root.resolve()
    require(root.is_dir(), f"B3 root does not exist: {root}")
    validate_protected(root)
    for relative in (CORE, RECORD):
        stats = validate_document(root, relative)
        print(f"DOCUMENT PASS {relative}: {stats}")
    validate_recursive_text_links(root)
    print("LINK PASS: ten-document recursive text closure is exact and remains inside the B3 root")
    validate_cards(root)
    print("CARD PASS: eight mirrored YAML cards, required fields, verification map and frozen acyclic dependency graph")
    validate_python(root)
    print("PROGRAM PASS: AST parse and fresh 8/8 execution are separate and complete")
    validate_manifest(root)
    print("MANIFEST PASS: 13 listed entries; manifest itself is the fourteenth canonical payload")
    validate_no_caches(root)
    validate_scope(root)
    print("HISTORY PASS: all 29 pre-R6 canonical payloads are byte-for-byte unchanged")
    print("SCOPE PASS: exactly 34 restored canonical payloads; no cache or undeclared R7 material")
    print("ALL B3-R6 DELIVERY ACCEPTANCE CHECKS PASSED")
    print("SCOPE: local R6 acceptance only; no L1/L2/L3/L4, no GitHub synchronization and no R7 construction is claimed")


if __name__ == "__main__":
    main()
