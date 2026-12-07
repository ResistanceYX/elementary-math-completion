#!/usr/bin/env python3
"""Restore original UTF-8 research paths from the short-path payload.

Usage:
    python3 restore.py --target restored

The operation is idempotent. Existing files are left untouched only when their
bytes already match the manifest; conflicting files are refused before writing.
"""

from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath

BUNDLE = Path(__file__).resolve().parent


def sha256_bytes(data: bytes) -> str:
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


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=Path, default=Path.cwd() / "restored")
    arguments = parser.parse_args()
    manifest = json.loads((BUNDLE / "manifest.json").read_text(encoding="utf-8"))
    target = arguments.target.resolve()
    entries = manifest["research_files"]
    if manifest["research_file_count"] != len(entries):
        raise ValueError("Manifest file-count mismatch")

    plans = []
    original_paths = set()
    payload_paths = set()
    for entry in entries:
        payload_relative = safe_relative(entry["payload_path"])
        original_relative = safe_relative(entry["original_path"])
        if str(original_relative) in original_paths:
            raise ValueError(f"Duplicate original path: {original_relative}")
        if str(payload_relative) in payload_paths:
            raise ValueError(f"Duplicate payload path: {payload_relative}")
        original_paths.add(str(original_relative))
        payload_paths.add(str(payload_relative))
        source = (BUNDLE / Path(*payload_relative.parts)).resolve()
        destination = (target / Path(*original_relative.parts)).resolve()
        if not contained(BUNDLE, source) or not contained(target, destination):
            raise ValueError("Path escapes its permitted root")
        data = source.read_bytes()
        if len(data) != entry["bytes"] or sha256_bytes(data) != entry["sha256"]:
            raise ValueError(f"Payload hash mismatch: {payload_relative}")
        if destination.exists():
            if not destination.is_file() or destination.read_bytes() != data:
                raise FileExistsError(f"Conflicting restored file: {destination}")
        plans.append((destination, data))

    restored = 0
    skipped = 0
    for destination, data in plans:
        if destination.exists():
            skipped += 1
            continue
        destination.parent.mkdir(parents=True, exist_ok=True)
        destination.write_bytes(data)
        restored += 1

    print(json.dumps({
        "result": "RESTORE_PASS",
        "target": str(target),
        "research_files": len(plans),
        "written": restored,
        "already_identical": skipped,
        "idempotent_replay": restored == 0 and skipped == len(plans),
    }, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
