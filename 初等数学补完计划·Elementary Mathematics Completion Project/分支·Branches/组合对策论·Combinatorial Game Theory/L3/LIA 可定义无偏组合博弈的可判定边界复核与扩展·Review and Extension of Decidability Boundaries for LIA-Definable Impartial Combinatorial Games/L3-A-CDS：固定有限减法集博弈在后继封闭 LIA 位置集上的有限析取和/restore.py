#!/usr/bin/env python3
"""Restore the 33 CDS-L3 research files without overwriting different content."""
import hashlib
import json
from pathlib import Path, PurePosixPath
import sys
import zipfile

ROOT = "CDS_L3"


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def parts(relative):
    path = PurePosixPath(relative)
    if path.is_absolute() or not path.parts:
        raise ValueError(f"unsafe path: {relative!r}")
    if any(part in ("", ".", "..") or "\\" in part or "\x00" in part or ":" in part
           for part in path.parts):
        raise ValueError(f"unsafe path: {relative!r}")
    return path.parts


def main():
    if len(sys.argv) != 3:
        raise SystemExit("usage: python3 restore.py PACKAGE.zip RESTORED_BRANCH_ROOT")
    archive, destination = Path(sys.argv[1]), Path(sys.argv[2])
    with zipfile.ZipFile(archive) as zf:
        bad = zf.testzip()
        if bad is not None:
            raise ValueError(f"CRC failure: {bad}")
        manifest = json.loads(zf.read(f"{ROOT}/manifest.json"))
        records = manifest["research_files"]
        if len(records) != 33 or len({r["original_path"] for r in records}) != 33:
            raise ValueError("manifest must contain 33 unique research files")
        restored = skipped = 0
        for record in records:
            member = f"{ROOT}/{'/'.join(parts(record['archive_path']))}"
            data = zf.read(member)
            if len(data) != record["bytes"] or sha256(data) != record["sha256"]:
                raise ValueError(f"payload mismatch: {member}")
            target = destination.joinpath(*parts(record["original_path"]))
            if target.exists():
                if not target.is_file() or target.read_bytes() != data:
                    raise FileExistsError(f"refusing to overwrite: {target}")
                skipped += 1
            else:
                target.parent.mkdir(parents=True, exist_ok=True)
                target.write_bytes(data)
                restored += 1
    print(json.dumps({"status": "RESTORE_PASS", "restored": restored,
                      "skipped_identical": skipped, "total": len(records)},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
