#!/usr/bin/env python3
"""Verify payload hashes, restored original files, and optional restored reruns.

Usage:
    python3 verify.py
    python3 verify.py --restored restored
    python3 verify.py --restored restored --rerun

The rerun option requires Python 3 and z3-solver. It writes only to a temporary
directory and disables bytecode caches in the restored tree.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path, PurePosixPath

BUNDLE = Path(__file__).resolve().parent
R3_SOURCE = "验证·Verification/第三轮统一判定器与对抗测试·Round 3 Uniform Decider and Adversarial Tests.txt"
R3_LOG = "验证·Verification/第三轮统一判定器与对抗测试日志·Round 3 Uniform Decider and Adversarial Test Log.json"
R4_SOURCE = "验证·Verification/第四轮对抗性复核器·Round 4 Adversarial Auditor.txt"
R4_LOG = "验证·Verification/第四轮对抗性复核记录·Round 4 Adversarial Audit Log.json"
R5_SOURCE = "验证·Verification/第五轮综合终审与集成复核器·Round 5 Final Integrated Auditor.txt"
R5_LOG = "验证·Verification/第五轮综合终审与证据清单·Round 5 Final Comprehensive Audit and Evidence Manifest.json"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def safe_relative(value: str) -> PurePosixPath:
    path = PurePosixPath(value)
    if path.is_absolute() or not path.parts:
        raise ValueError(f"Unsafe relative path: {value!r}")
    if any(part in {"", ".", ".."} for part in path.parts) or "\\" in value:
        raise ValueError(f"Unsafe relative path: {value!r}")
    return path


def contained(root: Path, candidate: Path) -> bool:
    try:
        candidate.relative_to(root)
        return True
    except ValueError:
        return False


def check_file(root: Path, relative: str, entry: dict) -> None:
    parts = safe_relative(relative)
    path = (root / Path(*parts.parts)).resolve()
    if not contained(root.resolve(), path):
        raise ValueError(f"Path escapes its permitted root: {relative}")
    data = path.read_bytes()
    if len(data) != entry["bytes"] or sha256(data) != entry["sha256"]:
        raise ValueError(f"Hash or byte-count mismatch: {path}")


def run(command: list[str], cwd: Path, env: dict) -> None:
    completed = subprocess.run(
        command, cwd=cwd, env=env, text=True,
        stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=900,
    )
    if completed.returncode != 0:
        raise RuntimeError(
            "Command failed: " + " ".join(command)
            + "\nSTDOUT:\n" + completed.stdout
            + "\nSTDERR:\n" + completed.stderr
        )


def rerun(restored: Path) -> list[dict]:
    environment = dict(os.environ)
    environment["PYTHONDONTWRITEBYTECODE"] = "1"
    environment["PYTHONHASHSEED"] = "0"
    results = []
    with tempfile.TemporaryDirectory(prefix="pbr_l3_restored_verify_") as temporary:
        work = Path(temporary)
        specifications = [
            ("ROUND_3", R3_SOURCE, R3_LOG, "--self-test"),
            ("ROUND_4", R4_SOURCE, R4_LOG, None),
            ("ROUND_5_FINAL_INTEGRATED", R5_SOURCE, R5_LOG, None),
        ]
        for index, (label, source, frozen_log, mode) in enumerate(specifications, 3):
            generated = work / f"r{index}.json"
            command = [sys.executable, str(restored / source)]
            if mode is not None:
                command.append(mode)
            command.extend(["--log", str(generated)])
            run(command, work, environment)
            if generated.read_bytes() != (restored / frozen_log).read_bytes():
                raise AssertionError(f"Restored {label} rerun differs from the frozen log")
            results.append({"round": label, "byte_identical": True,
                            "sha256": sha256(generated.read_bytes())})
    if list(restored.rglob("__pycache__")):
        raise AssertionError("A bytecode cache appeared in the restored tree")
    return results


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--restored", type=Path)
    parser.add_argument("--rerun", action="store_true")
    arguments = parser.parse_args()
    if arguments.rerun and arguments.restored is None:
        parser.error("--rerun requires --restored")

    manifest = json.loads((BUNDLE / "manifest.json").read_text(encoding="utf-8"))
    entries = manifest["research_files"]
    if manifest["research_file_count"] != len(entries):
        raise ValueError("Manifest file-count mismatch")
    for entry in entries:
        check_file(BUNDLE, entry["payload_path"], entry)

    restored_count = None
    rerun_results = None
    if arguments.restored is not None:
        restored = arguments.restored.resolve()
        for entry in entries:
            check_file(restored, entry["original_path"], entry)
        restored_count = len(entries)
        if arguments.rerun:
            rerun_results = rerun(restored)

    print(json.dumps({
        "result": "PACKAGE_VERIFY_PASS",
        "payload_files": len(entries),
        "restored_files": restored_count,
        "restored_reruns": rerun_results,
        "bytecode_cache_in_restored_tree": False,
    }, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
