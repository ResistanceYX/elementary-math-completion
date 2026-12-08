#!/usr/bin/env python3
r"""B3 R4 bilingual, card, dependency, program and manifest acceptance.

Run with --b3-root pointing at a fully restored B3 directory. The R1/R2/R3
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


CORE = "核心定理 II·Core Theorems II.md"
CORE_I = "核心定理 I·Core Theorems I.md"
RECORD = "验证·Verification/B3-R4验证记录·Verification Record.md"
CERTIFICATE = "验证·Verification/B3-R4中心与相切证书·Center and Tangency Certificates.py"
ACCEPTANCE = "验证·Verification/B3-R4交付验收·Delivery Acceptance.py"
MANIFEST = "验证·Verification/B3-R4文件清单.json"
PANDOC_FORMAT = "markdown+tex_math_dollars+tex_math_single_backslash"

SURVEY = "测绘·Survey.md"
MONOGRAPHS = "专著与原始文献·Monographs and Primary Sources.md"
PLAN = "施工规划·Construction Plan.md"
CALIBRATION = "施工校准与勘误·Construction Calibration and Corrections.md"
SCHEMAS = "语料冻结与卡片规范·Corpus Freeze and Card Schemas.md"
AXIOMS = "公理与定义·Axioms and Definitions.md"
TEXT_PAYLOAD = {CORE, CORE_I, SURVEY, MONOGRAPHS, PLAN, CALIBRATION, SCHEMAS, AXIOMS}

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
}

EXPECTED = {
    CORE: {"headings": 10, "tables": 4, "math": 338, "code": 4},
    RECORD: {"headings": 7, "tables": 4, "math": 0, "code": 1},
}

EXPECTED_VERIFICATION = {
    "B3-THM-08": ["B3-DM-38", "B3-DM-39"],
    "B3-THM-09": ["B3-DM-40"],
    "B3-THM-10": ["B3-DM-41", "B3-DM-42"],
    "B3-THM-11": ["B3-DM-43", "B3-DM-44"],
}

EXPECTED_DEPENDENCIES = {
    "B3-THM-08": ["B3-AX-01", "B3-AX-03", "B3-AX-05", "B3-THM-01", "Lemma 3.1"],
    "B3-THM-09": ["B3-AX-01", "B3-AX-03", "B3-AX-05", "B3-THM-01", "Lemma 3.1"],
    "B3-THM-10": ["B3-AX-01", "B3-AX-02", "B3-AX-03", "B3-AX-05", "B3-AX-08", "B3-THM-01", "Lemma 3.1"],
    "B3-THM-11": ["B3-AX-01", "B3-AX-02", "B3-AX-03", "B3-THM-06", "Lemma 3.1", "Lemma 7.1", "Lemma 7.2", "Lemma 7.3", "Lemma 7.4"],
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
    return collections.Counter(re.findall(r"B3-(?:AX|CAL|DM|THM|EX|S)-\d+", text))


def evidence_counts(text: str) -> dict[str, int]:
    markers = ["DEFINED_HERE", "PROVED_HERE", "STANDARD_EXTERNAL",
               "SYMBOLIC_CERTIFICATE", "FINITE_COMPUTED local", "PASSAGES"]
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
    require(cn_blocks == en_blocks and len(cn_blocks) == 4, "four mirrored YAML theorem cards required")
    cards = [yaml.safe_load(block) for block in cn_blocks]
    required_fields = {"id", "kind", "status", "title_zh", "title_en", "aliases",
                       "sector", "definition", "domain", "degeneracy", "sources",
                       "evidence", "dependencies", "dedup_key", "verification",
                       "non_entailments", "revision"}
    expected_ids = [f"B3-THM-{number:02d}" for number in range(8, 12)]
    require([card["id"] for card in cards] == expected_ids, "theorem-card sequence mismatch")
    graph = {identifier: [] for identifier in expected_ids}
    for card in cards:
        identifier = card["id"]
        require(set(card) == required_fields, f"card field set mismatch: {identifier}")
        require(card["kind"] == "THEOREM" and card["status"] == "ACTIVE", f"card kind/status mismatch: {identifier}")
        require(card["revision"] == "R4-v0.1@2026-12-07", f"card revision mismatch: {identifier}")
        require(card["verification"] == EXPECTED_VERIFICATION[identifier], f"card verification map mismatch: {identifier}")
        require(card["dependencies"] == EXPECTED_DEPENDENCIES[identifier], f"card dependencies mismatch: {identifier}")
        require("PROVED_HERE" in card["evidence"], f"general proof marker missing: {identifier}")
        require(any(str(item).startswith("SYMBOLIC_CERTIFICATE") for item in card["evidence"]),
                f"symbolic certificate marker missing: {identifier}")
        source_text = " ".join(str(item) for item in card["sources"])
        require("B3-S01" in source_text and "PASSAGES" in source_text,
                f"passage-level source marker missing: {identifier}")
        graph[identifier] = [item for item in card["dependencies"] if item in graph]
    require(graph == {identifier: [] for identifier in expected_ids}, "inter-card dependency edges must be empty")
    visiting, visited = set(), set()

    def visit(identifier: str) -> None:
        require(identifier not in visiting, f"theorem dependency cycle at {identifier}")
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
    for number in range(37, 45):
        require(f"PASS B3-DM-{number}" in lines, f"missing certificate pass B3-DM-{number}")
    require("ALL B3-R4 CENTER AND TANGENCY CHECKS PASSED (8/8)" in lines,
            "missing final 8/8 certificate marker")
    require(process.returncode == 0, "certificate execution failed")


def manifest_expected() -> set[str]:
    return {CORE, RECORD, CERTIFICATE, ACCEPTANCE,
            CORE_I, SURVEY, MONOGRAPHS, PLAN, CALIBRATION, SCHEMAS, AXIOMS}


def validate_manifest(root: Path) -> None:
    manifest = json.loads((root / MANIFEST).read_text(encoding="utf-8"))
    require(manifest["round"] == "B3-R4", "wrong manifest round")
    require(manifest["manifest_excludes_itself"] is True, "manifest must expressly exclude itself")
    require(manifest["canonical_payload_count_including_manifest"] == 12,
            "canonical payload count including manifest must be twelve")
    require(len(manifest["files"]) == 11, "manifest must list eleven entries excluding itself")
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
    require(len(PROTECTED) == 19, "nineteen pre-R4 payloads must be protected")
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
    require(len(actual) == 24, "R4 restored tree must contain exactly twenty-four canonical payloads")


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
    print("LINK PASS: eight-document recursive text closure is exact and remains inside the B3 root")
    validate_cards(root)
    print("CARD PASS: four mirrored YAML cards, required fields, verification map and acyclic dependency graph")
    validate_python(root)
    print("PROGRAM PASS: AST parse and fresh 8/8 execution are separate and complete")
    validate_manifest(root)
    print("MANIFEST PASS: 11 listed entries; manifest itself is the twelfth canonical payload")
    validate_no_caches(root)
    validate_scope(root)
    print("HISTORY PASS: all 19 pre-R4 canonical payloads are byte-for-byte unchanged")
    print("SCOPE PASS: exactly 24 restored canonical payloads; no cache or undeclared R5 material")
    print("ALL B3-R4 DELIVERY ACCEPTANCE CHECKS PASSED")
    print("SCOPE: local R4 acceptance only; no L1/L2/L3/L4, no GitHub synchronization and no R5 construction is claimed")


if __name__ == "__main__":
    main()
