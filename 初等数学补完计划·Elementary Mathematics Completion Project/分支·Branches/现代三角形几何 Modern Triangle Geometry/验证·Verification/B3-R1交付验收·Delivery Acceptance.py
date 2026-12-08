#!/usr/bin/env python3
r"""Validate the B3 R1 bilingual treatise layer and protected baseline files.

Usage: python3 B3-R1交付验收·Delivery\ Acceptance.py --root B3-R1-T
The check is structural and bibliographic; it is not mathematical proof review.
"""

from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path
import re
import subprocess
from urllib.parse import unquote, urlsplit


CALIBRATION = "施工校准与勘误·Construction Calibration and Corrections.md"
CORPUS = "语料冻结与卡片规范·Corpus Freeze and Card Schemas.md"
PROTECTED = {
    "测绘·Survey.md": "f284709ab9c27e6598ae1f7210eed340df274215a1630b9d2bea07ac41a8e1eb",
    "专著与原始文献·Monographs and Primary Sources.md": "f2ab15b1af4c8d7f68dcc5c049bbc6a35cf636e59ab373d4826dce61c39f810f",
    "施工规划·Construction Plan.md": "fc9fbc7581540d9e328f9078e3526a4277ee1e0ae8abd38e58a48d06509611ca",
}
EVIDENCE_STATES = [
    "PROVED_HERE", "STANDARD_EXTERNAL", "FINITE_COMPUTED local",
    "FINITE_COMPUTED external", "SYMBOLIC_CERTIFICATE", "NUMERIC_EXPERIMENT",
    "DATABASE_ASSERTION", "PREPRINT_CLAIM", "OPEN_AS_OF YYYY-MM-DD",
]


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def pandoc_ast(markdown: str) -> dict:
    process = subprocess.run(
        ["pandoc", "-f", "markdown+tex_math_dollars+tex_math_single_backslash", "-t", "json"],
        input=markdown, text=True, capture_output=True, check=True,
    )
    return json.loads(process.stdout)


def walk(node):
    if isinstance(node, dict):
        yield node
        for value in node.values():
            yield from walk(value)
    elif isinstance(node, list):
        for value in node:
            yield from walk(value)


def table_shape(table: dict) -> tuple:
    content = table["c"]
    colspecs, thead, tbodies, tfoot = content[2], content[3], content[4], content[5]
    head_rows = thead[1] if isinstance(thead, list) else thead.get("rows", [])
    body_shapes = []
    for body in tbodies:
        if isinstance(body, list):
            body_shapes.append((len(body[2]), len(body[3])))
        else:
            body_shapes.append((len(body.get("head_rows", [])), len(body.get("body_rows", []))))
    foot_rows = tfoot[1] if isinstance(tfoot, list) else tfoot.get("rows", [])
    return (len(colspecs), len(head_rows), tuple(body_shapes), len(foot_rows))


def normalized_math(math_text: str) -> str:
    return re.sub(r"\s+", "", math_text)


def split_bilingual(text: str) -> tuple[str, str]:
    require("## 中文版\n" in text and "## English Version\n" in text,
            "missing bilingual section markers")
    chinese = text.split("## 中文版\n", 1)[1].split("## English Version\n", 1)[0]
    english = text.split("## English Version\n", 1)[1]
    return chinese, english


def numbered_headings(text: str) -> list[tuple[int, str]]:
    headings = []
    for line in text.splitlines():
        match = re.match(r"^(#{3,6})\s+(\d+(?:\.\d+)*)\.\s", line)
        if match:
            headings.append((len(match.group(1)), match.group(2)))
    return headings


def identifiers(text: str) -> Counter:
    pattern = r"B3-(?:CAL|DM|THM|M|Q)-\d+|B3-S\d+"
    return Counter(re.findall(pattern, text))


def evidence_counts(text: str) -> Counter:
    return Counter({state: text.count(f"`{state}`") for state in EVIDENCE_STATES})


def local_links(ast: dict) -> list[str]:
    links = []
    for node in walk(ast):
        if node.get("t") == "Link":
            target = node["c"][2][0]
            parts = urlsplit(target)
            if not parts.scheme and not parts.netloc and parts.path:
                links.append(unquote(parts.path))
    return links


def validate_document(path: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    chinese, english = split_bilingual(text)
    zh_ast, en_ast = pandoc_ast(chinese), pandoc_ast(english)

    zh_headings, en_headings = numbered_headings(chinese), numbered_headings(english)
    require(zh_headings == en_headings and zh_headings,
            f"numbered heading mismatch: {path.name}")

    zh_tables = [table_shape(node) for node in walk(zh_ast) if node.get("t") == "Table"]
    en_tables = [table_shape(node) for node in walk(en_ast) if node.get("t") == "Table"]
    require(zh_tables == en_tables and zh_tables,
            f"table-shape mismatch: {path.name}: {zh_tables} != {en_tables}")

    zh_math = Counter(normalized_math(node["c"][1]) for node in walk(zh_ast) if node.get("t") == "Math")
    en_math = Counter(normalized_math(node["c"][1]) for node in walk(en_ast) if node.get("t") == "Math")
    require(zh_math == en_math and zh_math,
            f"formula multiset mismatch: {path.name}")

    zh_code = [node["c"][1] for node in walk(zh_ast) if node.get("t") == "CodeBlock"]
    en_code = [node["c"][1] for node in walk(en_ast) if node.get("t") == "CodeBlock"]
    require(zh_code == en_code, f"code-block mismatch: {path.name}")

    require(identifiers(chinese) == identifiers(english),
            f"identifier multiset mismatch: {path.name}: {identifiers(chinese)} != {identifiers(english)}")
    require(evidence_counts(chinese) == evidence_counts(english),
            f"evidence-state mismatch: {path.name}")

    checked_links = 0
    for ast, section in ((zh_ast, "Chinese"), (en_ast, "English")):
        for target in local_links(ast):
            resolved = (path.parent / target).resolve()
            require(resolved.exists(), f"missing {section} local link in {path.name}: {target}")
            checked_links += 1

    return {
        "file": path.name,
        "numbered_headings": len(zh_headings),
        "tables": len(zh_tables),
        "formulas": sum(zh_math.values()),
        "code_blocks": len(zh_code),
        "local_links_checked_per_language": checked_links // 2,
        "identifiers_mirrored": True,
        "evidence_states_mirrored": True,
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True,
                        help="canonical B3 directory or extracted B3-R1-T directory")
    args = parser.parse_args()
    root = args.root.resolve()
    require(root.is_dir(), f"not a directory: {root}")

    for filename in (CALIBRATION, CORPUS):
        require((root / filename).is_file(), f"missing required document: {filename}")
    for filename, expected_hash in PROTECTED.items():
        path = root / filename
        require(path.is_file(), f"missing protected baseline: {filename}")
        require(sha256(path) == expected_hash,
                f"protected baseline hash mismatch: {filename}")

    forbidden = [path for path in root.rglob("*")
                 if path.name == "__pycache__" or path.suffix in {".pyc", ".pyo"}]
    require(not forbidden, f"cache artifacts found: {forbidden}")

    reports = [validate_document(root / filename) for filename in (CALIBRATION, CORPUS)]
    print(json.dumps({"root": str(root), "protected_files": len(PROTECTED), "documents": reports},
                     ensure_ascii=False, indent=2))
    print("ALL B3-R1 TREATISE-LAYER CHECKS PASSED")
    print("SCOPE: structural/bibliographic validation, not general mathematical proof review")


if __name__ == "__main__":
    main()
