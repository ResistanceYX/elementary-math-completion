#!/usr/bin/env python3
r"""B3 R2 bilingual, provenance, program and manifest acceptance.

Run with --b3-root pointing at a fully restored B3 directory. AST parsing and
fresh certificate execution are separate checks. No closure level is granted.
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


AXIOMS = "公理与定义·Axioms and Definitions.md"
RECORD = "验证·Verification/B3-R2验证记录·Verification Record.md"
CERTIFICATE = "验证·Verification/B3-R2符号与构造证书·Symbolic and Construction Certificates.py"
ACCEPTANCE = "验证·Verification/B3-R2交付验收·Delivery Acceptance.py"
MANIFEST = "验证·Verification/B3-R2文件清单.json"
PANDOC_FORMAT = "markdown+tex_math_dollars+tex_math_single_backslash"

PROTECTED = {
    "测绘·Survey.md": "f284709ab9c27e6598ae1f7210eed340df274215a1630b9d2bea07ac41a8e1eb",
    "专著与原始文献·Monographs and Primary Sources.md": "f2ab15b1af4c8d7f68dcc5c049bbc6a35cf636e59ab373d4826dce61c39f810f",
    "施工规划·Construction Plan.md": "fc9fbc7581540d9e328f9078e3526a4277ee1e0ae8abd38e58a48d06509611ca",
    "施工校准与勘误·Construction Calibration and Corrections.md": "2b1a8ef9e24deee0014d30a4ba2b349ee4432c56a04370a02b19f7b4db909025",
    "语料冻结与卡片规范·Corpus Freeze and Card Schemas.md": "19fb894224f93f2da23f5fb5d663f278ef473d1116906f194d403bd5940f80d4",
    "验证·Verification/B3-R1坐标与退化校准·Coordinate Calibration.py": "2de6a5f6af183f54fb5b6a7b561fd2d4071dfc1c2603e2481309308e65f3dbed",
    "验证·Verification/B3-R1交付验收·Delivery Acceptance.py": "5de8639a7f0fa8989717a459d82e7ff4dc691977b30f6c67d86ac2b66a9924cd",
    "验证·Verification/B3-R1验证记录·Verification Record.md": "7cd6b452910e1abcccdd24268b23fd0b30c771b7ae14bfc1b2f990b95a98509a",
    "验证·Verification/B3-R1文件清单.json": "82895a774ac2cfda907b8e1ae282212d9ba7066094d9dd20c42f91fcc5876976",
}

EXPECTED = {
    AXIOMS: {"headings": 12, "tables": 5, "math": 261, "code": 0},
    RECORD: {"headings": 7, "tables": 4, "math": 0, "code": 1},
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
    return collections.Counter(
        normalized_math(node["c"][1]) for node in walk(ast, "Math")
    )


def table_shape(table: dict) -> tuple:
    content = table["c"]
    column_count = len(content[2])

    def rows(node_type: str) -> list:
        result = []
        for row in walk(content, node_type):
            if row["t"] == "Row":
                result.append(len(row["c"][1] if isinstance(row["c"][0], dict) else row["c"]))
        return result

    # A Row has c = [attr, cells] in current Pandoc. Count only direct cells.
    all_rows = []
    for row in walk(content, "Row"):
        cells = row["c"][1]
        all_rows.append(tuple(len(cell) for cell in cells))
    return column_count, tuple(all_rows)


def code_blocks(ast: dict) -> list[str]:
    return [node["c"][1] for node in walk(ast, "CodeBlock")]


def identifiers(text: str) -> collections.Counter:
    return collections.Counter(re.findall(r"B3-(?:AX|CAL|DM)-\d+", text))


def evidence_counts(text: str) -> dict[str, int]:
    markers = ["DEFINED_HERE", "PROVED_HERE", "STANDARD_EXTERNAL",
               "SYMBOLIC_CERTIFICATE", "FINITE_COMPUTED local"]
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
    require(code_blocks(cn_ast) == code_blocks(en_ast),
            f"code block mismatch: {relative}")
    require(identifiers(chinese) == identifiers(english),
            f"identifier multiset mismatch: {relative}")
    require(evidence_counts(chinese) == evidence_counts(english),
            f"evidence marker mismatch: {relative}")
    cn_headings = [node for node in walk(cn_ast, "Header") if node["c"][0] == 3]
    en_headings = [node for node in walk(en_ast, "Header") if node["c"][0] == 3]
    require(len(cn_headings) == len(en_headings), f"heading count mismatch: {relative}")
    cn_numbers = re.findall(r"^###\s+(\d+)\.", chinese, re.M)
    en_numbers = re.findall(r"^###\s+(\d+)\.", english, re.M)
    require(cn_numbers == en_numbers == [str(i) for i in range(1, len(cn_numbers)+1)],
            f"numbered heading sequence mismatch: {relative}")
    stats = {
        "headings": len(cn_headings),
        "tables": len(cn_tables),
        "math": sum(cn_math.values()),
        "code": len(code_blocks(cn_ast)),
    }
    require(stats == EXPECTED[relative], f"unexpected document statistics: {relative}: {stats}")
    links = local_links(text)
    for destination in links:
        target_text = urllib.parse.unquote(destination.split("#", 1)[0])
        target = (path.parent / target_text).resolve()
        require(target.exists(), f"missing local link target: {relative}: {destination}")
        require(target == root.resolve() or root.resolve() in target.parents,
                f"local link escapes B3 root: {relative}: {destination}")
    return {**stats, "links": len(links), "sha256": sha256(path)}


def validate_python(root: Path) -> None:
    for relative in (CERTIFICATE, ACCEPTANCE):
        source = (root / relative).read_text(encoding="utf-8")
        py_ast.parse(source, filename=relative)
    environment = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    process = subprocess.run(
        ["python3", str(root / CERTIFICATE)], text=True,
        capture_output=True, check=True, env=environment,
    )
    lines = process.stdout.splitlines()
    for number in range(14, 29):
        require(f"PASS B3-DM-{number}" in lines, f"missing certificate pass B3-DM-{number}")
    require("ALL B3-R2 SYMBOLIC AND CONSTRUCTION CHECKS PASSED (15/15)" in lines,
            "missing final 15/15 certificate marker")
    require(process.returncode == 0, "certificate execution failed")


def validate_manifest(root: Path) -> None:
    manifest = json.loads((root / MANIFEST).read_text(encoding="utf-8"))
    require(manifest["round"] == "B3-R2", "wrong manifest round")
    require(manifest["manifest_excludes_itself"] is True,
            "manifest must expressly exclude itself")
    require(len(manifest["files"]) == 9, "manifest must list nine entries excluding itself")
    listed = set()
    for entry in manifest["files"]:
        relative = entry["path"]
        listed.add(relative)
        pure = PurePosixPath(relative)
        require(not pure.is_absolute() and ".." not in pure.parts,
                f"unsafe manifest path: {relative}")
        path = root / relative
        require(path.is_file(), f"manifest file missing: {relative}")
        require(entry["sha256"] == sha256(path), f"manifest hash mismatch: {relative}")
        require(entry["bytes"] == path.stat().st_size, f"manifest size mismatch: {relative}")
    expected = {AXIOMS, RECORD, CERTIFICATE, ACCEPTANCE,
                "测绘·Survey.md",
                "专著与原始文献·Monographs and Primary Sources.md",
                "施工规划·Construction Plan.md",
                "施工校准与勘误·Construction Calibration and Corrections.md",
                "语料冻结与卡片规范·Corpus Freeze and Card Schemas.md"}
    require(listed == expected, "manifest payload set mismatch")


def validate_protected(root: Path) -> None:
    require(len(PROTECTED) == 9, "nine pre-R2 payloads must be protected")
    for relative, expected in PROTECTED.items():
        path = root / relative
        require(path.is_file(), f"protected file missing: {relative}")
        require(sha256(path) == expected, f"protected file changed: {relative}")


def validate_no_caches(root: Path) -> None:
    offenders = [path for path in root.rglob("*")
                 if "__pycache__" in path.parts or path.suffix in {".pyc", ".pyo"}]
    require(not offenders, f"cache artifacts found: {offenders}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--b3-root", type=Path,
                        default=Path(__file__).resolve().parent.parent)
    arguments = parser.parse_args()
    root = arguments.b3_root.resolve()
    require(root.is_dir(), f"B3 root does not exist: {root}")
    validate_protected(root)
    for relative in (AXIOMS, RECORD):
        stats = validate_document(root, relative)
        print(f"DOCUMENT PASS {relative}: {stats}")
    validate_python(root)
    print("PROGRAM PASS: AST parse and fresh 15/15 execution are separate and complete")
    validate_manifest(root)
    print("MANIFEST PASS: 9 listed entries; manifest itself is the tenth canonical payload")
    validate_no_caches(root)
    print("HISTORY PASS: all 9 pre-R2 canonical payloads are byte-for-byte unchanged")
    print("ALL B3-R2 DELIVERY ACCEPTANCE CHECKS PASSED")
    print("SCOPE: local R2 acceptance only; no L1/L2/L3/L4 and no R3 construction is claimed")


if __name__ == "__main__":
    main()
