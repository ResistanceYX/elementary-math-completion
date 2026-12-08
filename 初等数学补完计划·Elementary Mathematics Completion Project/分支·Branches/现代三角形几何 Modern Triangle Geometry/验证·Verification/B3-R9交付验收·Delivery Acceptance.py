#!/usr/bin/env python3
r"""B3 R9 complete-history, full-program, rating, manifest and scope acceptance.

Run against the fully restored 56-file B3 root. AST parsing of all 21 Python
files is separate from fresh execution of DM01--87. Historical delivery
acceptance programs retain their old exact-scope stop lines and are therefore
AST/byte audited here, while every mathematical certificate is freshly run.
"""
from __future__ import annotations

import argparse
import ast as py_ast
import hashlib
import importlib.util
import json
import os
from pathlib import Path, PurePosixPath
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
RECORD = "验证·Verification/B3-R9验证记录·Verification Record.md"
EXERCISE = "验证·Verification/B3-R9习题独立重放·Independent Exercise Replay.py"
REVIEW = "验证·Verification/B3-R9全书复核证书·Whole-Book Review Certificates.py"
LEDGER = "验证·Verification/B3-R9全书复核台账.json"
AUDIT = "验证·Verification/B3-R9-C119来源审计.json"
ACCEPTANCE = "验证·Verification/B3-R9交付验收·Delivery Acceptance.py"
MANIFEST = "验证·Verification/B3-R9文件清单.json"
MAIN = "全书复核与边界固化·Whole-Book Review and Boundary Consolidation.md"
R8_MANIFEST = "验证·Verification/B3-R8文件清单.json"
R8_PROBLEM = "问题图谱与研究边界·Problem Map and Research Boundaries.md"
R8_RECORD = "验证·Verification/B3-R8验证记录·Verification Record.md"
R8_CORE = "验证·Verification/B3-R8问题与边界证书·Problem and Boundary Certificates.py"
R8_CARD = "验证·Verification/B3-R8逐卡分案证书·Card-by-Card Problem Certificates.py"
R8_LEDGER = "验证·Verification/B3-R8问题与边界台账.json"
R8_ACCEPTANCE = "验证·Verification/B3-R8交付验收·Delivery Acceptance.py"
R9_NEW = {MAIN, RECORD, EXERCISE, REVIEW, LEDGER, AUDIT, ACCEPTANCE, MANIFEST}


def load_module(name: str, relative: str):
    spec = importlib.util.spec_from_file_location(name, HERE.parent / relative)
    module = importlib.util.module_from_spec(spec)
    assert spec.loader is not None
    spec.loader.exec_module(module)
    return module


R8A = load_module("b3_r9_acceptance_r8", "验证·Verification/B3-R8交付验收·Delivery Acceptance.py")
R9R = load_module("b3_r9_acceptance_review", REVIEW)

PROTECTED = dict(R8A.PROTECTED)
PROTECTED.update({
    R8_PROBLEM: "cd3976286a76aa559660292cf300a8d789d1438bb9240eb41f924e68d1a95ca5",
    R8_RECORD: "f42c1e5cee28ad7353900a42cca0335eb3a0592a97b93440dbb82bf198662c56",
    R8_CORE: "cb9c2e3740733cf102b659739b160e3ab3ffa5f088fdd72613ee1f4d300bf281",
    R8_CARD: "f008bce8c04b1be987d02e113f7e57fbcf75925b9ae4bebf386b4b545009cab3",
    R8_LEDGER: "378d059621a1ebf8308d42afa98a49f23af4160cfbb175d964354b5e2cefa1ee",
    R8_ACCEPTANCE: "c03d9cf033e49d2b80682747ecd3828d5668264beb93d4c5ee5e0e15ae8da4b2",
    R8_MANIFEST: "1aeda9f61a7fec7b40fb2575e17b7a9e27db1b46a78d0ffffc8d8fb677693740",
})
assert len(PROTECTED) == 48
TEXTS = set(R9R.TEXTS)
EXPECTED = set(PROTECTED) | R9_NEW


def require(condition: bool, message: str) -> None:
    if not condition:
        raise AssertionError(message)


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def validate_protected(root: Path) -> None:
    require(len(PROTECTED) == 48, "forty-eight historical payloads")
    for relative, expected in PROTECTED.items():
        path = root / relative
        require(path.is_file(), f"protected file missing: {relative}")
        require(sha256(path) == expected, f"protected file changed: {relative}")


def validate_r9_record(root: Path) -> dict:
    stats, cards = R9R.document_stats(root, RECORD)
    require(not cards, "verification record must not create formal cards")
    text = (root / RECORD).read_text(encoding="utf-8")
    chinese, english = R9R.R7A.split_bilingual(text)
    cn_numbers = re.findall(r"^###\s+(\d+)\.", chinese, re.M)
    en_numbers = re.findall(r"^###\s+(\d+)\.", english, re.M)
    require(cn_numbers == en_numbers == [str(i) for i in range(8)], "R9 record sections")
    require(stats["per_language"]["code_blocks"] == 1, "one mirrored final-output block")
    require("B3-DM-86 PASS | 25/25" in text and "B3-DM-87 PASS | 13 documents" in text and
            "ALL B3-R9 DELIVERY ACCEPTANCE CHECKS PASSED" in text,
            "final R9 output record incomplete")
    return stats


def expected_dm_numbers(range_text: str) -> set[int]:
    match = re.fullmatch(r"B3-DM-(\d{2})(?:—(\d{2}))?", range_text)
    require(match is not None, f"bad DM range: {range_text}")
    first = int(match.group(1))
    last = int(match.group(2)) if match.group(2) else first
    return set(range(first, last + 1))


def output_dm_numbers(output: str) -> set[int]:
    found = set()
    for match in re.finditer(r"PASS\s+B3-DM-(\d{2})|B3-DM-(\d{2})\s+PASS", output):
        found.add(int(match.group(1) or match.group(2)))
    return found


def validate_programs(root: Path, ledger: dict, yiu_pdf: Path | None,
                      require_frozen_pdf: bool) -> None:
    python_files = sorted(path for path in root.rglob("*.py"))
    require(len(python_files) == 21, f"twenty-one canonical Python files expected, got {len(python_files)}")
    for path in python_files:
        py_ast.parse(path.read_text(encoding="utf-8"), filename=path.relative_to(root).as_posix())
    environment = dict(os.environ, PYTHONDONTWRITEBYTECODE="1")
    registry = ledger["program_registry"]
    require(len(registry) == 12, "twelve fresh certificate programs")
    covered = set()
    for item in registry:
        relative = item["program"]
        expected_numbers = expected_dm_numbers(item["range"])
        command = [sys.executable, "-B", str(root / relative)]
        if relative in {EXERCISE, REVIEW}:
            command += ["--b3-root", str(root)]
        if relative == REVIEW and yiu_pdf is not None:
            command += ["--yiu-pdf", str(yiu_pdf)]
            if require_frozen_pdf:
                command += ["--require-frozen-pdf"]
        elif relative == REVIEW and require_frozen_pdf:
            command += ["--require-frozen-pdf"]
        process = subprocess.run(command, cwd=root, text=True, capture_output=True,
                                 env=environment, timeout=300)
        require(process.returncode == 0,
                f"fresh execution failed: {relative}\nSTDOUT:\n{process.stdout}\nSTDERR:\n{process.stderr}")
        require(item["expected"] in process.stdout,
                f"fresh output marker missing: {relative}: {item['expected']}")
        actual_numbers = output_dm_numbers(process.stdout)
        require(expected_numbers <= actual_numbers,
                f"DM output coverage missing: {relative}: {sorted(expected_numbers - actual_numbers)}")
        require(not (covered & expected_numbers), f"duplicate DM coverage: {item['range']}")
        covered |= expected_numbers
        print(f"FRESH PASS {item['range']} | {relative}")
    require(covered == set(range(1, 88)), f"DM01--87 coverage mismatch: {sorted(covered)}")
    require(not list(root.rglob("__pycache__")) and not list(root.rglob("*.pyc")),
            "cache produced by fresh execution")


def validate_manifest(root: Path) -> None:
    manifest_path = root / MANIFEST
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    require(manifest["round"] == "B3-R9", "manifest round")
    require(manifest["manifest_excludes_itself"] is True, "manifest self-exclusion")
    require(manifest["canonical_payload_count_including_manifest"] == 56, "56-file scope")
    require(manifest["new_R9_canonical_payload_count_including_manifest"] == 8, "eight-file R9 increment")
    require(manifest["historical_R1_R8_canonical_payload_count"] == 48, "48-file history")
    require(manifest["full_restored_canonical_payload_count"] == 56, "56-file restoration")
    require(manifest["text_payload_count"] == 13 and manifest["verification_payload_count"] == 43,
            "text/verification counts")
    require(manifest["archive_roots"] == {"text": "B3-R9-T/", "verification": "B3-R9-V/",
                                           "ledger": "B3-R9-L/"}, "short archive roots")
    require(manifest["ledger_archive_path"] == "B3-R9-L/B3-R9文件清单.json", "ledger archive path")
    listed = set()
    archive_paths = set()
    for entry in manifest["files"]:
        relative = entry["path"]
        pure = PurePosixPath(relative)
        require(not pure.is_absolute() and ".." not in pure.parts, f"unsafe path: {relative}")
        require(relative not in listed, f"duplicate manifest path: {relative}")
        listed.add(relative)
        path = root / relative
        require(path.is_file(), f"manifest file missing: {relative}")
        require(entry["sha256"] == sha256(path), f"manifest hash mismatch: {relative}")
        require(entry["bytes"] == path.stat().st_size, f"manifest size mismatch: {relative}")
        if relative in TEXTS:
            expected_layer = "text"
            expected_archive = f"B3-R9-T/{Path(relative).name}"
        else:
            expected_layer = "verification"
            require(relative.startswith("验证·Verification/"), f"unexpected non-text path: {relative}")
            expected_archive = f"B3-R9-V/{Path(relative).name}"
        require(entry["layer"] == expected_layer, f"manifest layer: {relative}")
        require(entry["archive_path"] == expected_archive, f"archive path: {relative}")
        require(entry["archive_path"] not in archive_paths, f"duplicate archive path: {relative}")
        archive_paths.add(entry["archive_path"])
    require(listed == EXPECTED - {MANIFEST}, "55 listed payloads excluding the manifest")
    require(len(manifest["files"]) == 55 and len(archive_paths) == 55, "55 unique archive entries")
    require(manifest["layer_file_counts"] == {"text": 13, "verification": 42, "ledger": 1},
            "layer file counts")
    require(manifest["github_synchronized"] is False, "GitHub boundary")


def validate_scope(root: Path) -> None:
    actual = {path.relative_to(root).as_posix() for path in root.rglob("*") if path.is_file()}
    require(actual == EXPECTED,
            f"canonical scope mismatch; missing={sorted(EXPECTED-actual)}, extra={sorted(actual-EXPECTED)}")
    require(len(actual) == 56 and len(R9_NEW) == 8, "56-file complete scope and eight-file increment")
    offenders = [path for path in root.rglob("*")
                 if "__pycache__" in path.parts or path.suffix in {".pyc", ".pyo"}]
    require(not offenders, f"cache artifacts: {offenders}")


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--b3-root", type=Path, default=Path(__file__).resolve().parent.parent)
    parser.add_argument("--yiu-pdf", type=Path)
    parser.add_argument("--require-frozen-pdf", action="store_true")
    arguments = parser.parse_args()
    root = arguments.b3_root.resolve()
    require(root.is_dir(), f"B3 root missing: {root}")
    ledger = json.loads((root / LEDGER).read_text(encoding="utf-8"))
    require(ledger["scope"]["security"] == "没有新增凭据、秘密文件、敏感数据操作或其他安全授权。",
            "security boundary")
    validate_protected(root)
    print("HISTORY PASS | all 48 R1--R8 canonical payloads are byte-for-byte unchanged")
    stats = validate_r9_record(root)
    print(f"R9 RECORD PASS | {stats}")
    R9R.validate_correction(root, ledger)
    R9R.validate_rating(root, ledger)
    entries = R9R.validate_historical_manifests(root)
    print(f"RATING AND CORRECTION PASS | L1 refused, scoped L2 bounded, CAL05 active; {entries} old manifest entries")
    validate_programs(root, ledger, arguments.yiu_pdf, arguments.require_frozen_pdf)
    print("PROGRAM PASS | AST parsing of 21 files is separate from fresh DM01--87 execution")
    validate_manifest(root)
    print("MANIFEST PASS | 55 listed entries plus the manifest complete the 56-file, three-layer delivery")
    validate_scope(root)
    print("SCOPE PASS | exactly 56 canonical payloads; no cache or undeclared material")
    print("ALL B3-R9 DELIVERY ACCEPTANCE CHECKS PASSED")
    print("RATING: original scoped-L1 request REFUSED; designated R2--R8 tutorial chain scoped L2 ACTIVE; L3/L4 not adjudicated")
    print("SCOPE: local restored-tree acceptance only; no B6, new research or GitHub synchronization")


if __name__ == "__main__":
    main()
