#!/usr/bin/env python3
"""Restore original UBR-RG paths after hash verification / 核验后恢复原始路径。"""

import argparse
import hashlib
import json
from pathlib import Path, PurePosixPath

SCHEMA = "UBR-RG-R6-delivery-v1"


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def safe_relative(raw, label):
    if not isinstance(raw, str) or not raw or "\\" in raw or "\x00" in raw:
        raise ValueError(f"Unsafe {label}: {raw!r}")
    path = PurePosixPath(raw)
    if path.is_absolute() or any(part in ("", ".", "..") for part in path.parts):
        raise ValueError(f"Unsafe {label}: {raw!r}")
    return Path(*path.parts)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path("restored"))
    parser.add_argument("--manifest", type=Path, default=Path(__file__).with_name("MANIFEST.json"))
    args = parser.parse_args()

    manifest_path = args.manifest.resolve()
    archive_root = manifest_path.parent
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("schema") != SCHEMA:
        raise ValueError("Unexpected manifest schema / 清单格式不符")
    records = manifest.get("records")
    if not isinstance(records, list) or len(records) != manifest.get("payload_file_count"):
        raise ValueError("Manifest count mismatch / 清单文件数不符")

    seen_archive = set()
    seen_original = set()
    restored = []
    for record in records:
        archive_rel = safe_relative(record.get("archive_path"), "archive path")
        original_rel = safe_relative(record.get("original_relative_path"), "original path")
        if str(archive_rel) in seen_archive or str(original_rel) in seen_original:
            raise ValueError("Duplicate manifest path / 清单路径重复")
        seen_archive.add(str(archive_rel))
        seen_original.add(str(original_rel))

        source = archive_root / archive_rel
        data = source.read_bytes()
        if len(data) != record["bytes"] or sha256(data) != record["sha256"]:
            raise ValueError(f"Payload verification failed before writing: {archive_rel}")

        target = args.output / original_rel
        if target.exists():
            if not target.is_file() or target.read_bytes() != data:
                raise FileExistsError(f"Refusing to overwrite different content: {target}")
        else:
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(data)
        written = target.read_bytes()
        if len(written) != record["bytes"] or sha256(written) != record["sha256"]:
            raise ValueError(f"Payload verification failed after writing: {target}")
        restored.append(str(original_rel))

    print(json.dumps({
        "status": "PASS",
        "restored_files": len(restored),
        "output": str(args.output),
        "scope": "Original relative paths restored after SHA-256 verification",
    }, ensure_ascii=False, sort_keys=True))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
