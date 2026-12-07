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
from pathlib import Path

BUNDLE = Path(__file__).resolve().parent
R2_SOURCE = "验证·Verification/第二轮独立语义与翻译核验器·Round 2 Independent Semantic and Translation Auditor.txt"
R2_LOG = "验证·Verification/第二轮独立语义与翻译核验记录·Round 2 Independent Semantic and Translation Audit Log.json"
R3_SOURCE = "验证·Verification/第三轮统一判定器与对抗测试·Round 3 Uniform Decider and Adversarial Tests.txt"
R3_LOG = "验证·Verification/第三轮统一判定器与对抗测试记录·Round 3 Uniform Decider and Adversarial Test Log.json"
R4_SOURCE = "验证·Verification/第四轮对抗性复核器·Round 4 Adversarial Auditor.txt"
R4_LOG = "验证·Verification/第四轮对抗性复核记录·Round 4 Adversarial Audit Log.json"


def sha256(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def check_file(path: Path, entry: dict) -> None:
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
    results = []
    with tempfile.TemporaryDirectory(prefix="mps_l3_restored_verify_") as temporary:
        work = Path(temporary)
        r2_dir = work / "r2"
        r2_dir.mkdir()
        r2_copy = r2_dir / "auditor.txt"
        r2_copy.write_bytes((restored / R2_SOURCE).read_bytes())
        run([sys.executable, str(r2_copy)], r2_dir, environment)
        r2_generated = r2_dir / Path(R2_LOG).name
        if r2_generated.read_bytes() != (restored / R2_LOG).read_bytes():
            raise AssertionError("Restored Round 2 rerun differs from the frozen log")
        results.append({"round": "ROUND_2", "byte_identical": True, "sha256": sha256(r2_generated.read_bytes())})

        r3_generated = work / "r3.json"
        run([
            sys.executable, str(restored / R3_SOURCE),
            "--self-test", "--output", str(r3_generated),
        ], work, environment)
        if r3_generated.read_bytes() != (restored / R3_LOG).read_bytes():
            raise AssertionError("Restored Round 3 rerun differs from the frozen log")
        results.append({"round": "ROUND_3", "byte_identical": True, "sha256": sha256(r3_generated.read_bytes())})

        r4_generated = work / "r4.json"
        run([sys.executable, str(restored / R4_SOURCE), str(r4_generated)], work, environment)
        if r4_generated.read_bytes() != (restored / R4_LOG).read_bytes():
            raise AssertionError("Restored Round 4 rerun differs from the frozen log")
        results.append({"round": "ROUND_4", "byte_identical": True, "sha256": sha256(r4_generated.read_bytes())})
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
    for entry in entries:
        check_file(BUNDLE / entry["payload_path"], entry)

    restored_count = None
    rerun_results = None
    if arguments.restored is not None:
        restored = arguments.restored.resolve()
        for entry in entries:
            check_file(restored / entry["original_path"], entry)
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
