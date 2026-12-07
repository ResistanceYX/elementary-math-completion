#!/usr/bin/env python3
"""Verify CDS-L3 ZIP membership, CRC, payload hashes, and optional restoration."""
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
    if len(sys.argv) not in (2, 3):
        raise SystemExit("usage: python3 verify.py PACKAGE.zip [RESTORED_BRANCH_ROOT]")
    with zipfile.ZipFile(sys.argv[1]) as zf:
        bad = zf.testzip()
        if bad is not None:
            raise ValueError(f"CRC failure: {bad}")
        manifest = json.loads(zf.read(f"{ROOT}/manifest.json"))
        records = manifest["research_files"]
        if manifest["archive_root"] != ROOT or len(records) != 33:
            raise ValueError("wrong archive root or research-file count")
        if len({r["archive_path"] for r in records}) != 33:
            raise ValueError("duplicate archive path")
        if len({r["original_path"] for r in records}) != 33:
            raise ValueError("duplicate original path")
        expected = {f"{ROOT}/{name}" for name in
                    ("README.md", "restore.py", "verify.py", "manifest.json")}
        expected |= {f"{ROOT}/{'/'.join(parts(r['archive_path']))}" for r in records}
        names = zf.namelist()
        if len(names) != len(set(names)) or set(names) != expected:
            raise ValueError("archive membership differs from manifest")
        for name in names:
            name.encode("ascii")
            if len(name) > 22:
                raise ValueError(f"overlong member path: {name}")
            info = zf.getinfo(name)
            if info.create_system != 3 or ((info.external_attr >> 16) & 0o777) != 0o644:
                raise ValueError(f"member must have ordinary 0644 permissions: {name}")
        for record in records:
            member = f"{ROOT}/{'/'.join(parts(record['archive_path']))}"
            data = zf.read(member)
            if len(data) != record["bytes"] or sha256(data) != record["sha256"]:
                raise ValueError(f"payload mismatch: {member}")
        for name, record in manifest["helpers"].items():
            data = zf.read(f"{ROOT}/{'/'.join(parts(name))}")
            if len(data) != record["bytes"] or sha256(data) != record["sha256"]:
                raise ValueError(f"helper mismatch: {name}")
        restored_checked = 0
        if len(sys.argv) == 3:
            destination = Path(sys.argv[2])
            for record in records:
                target = destination.joinpath(*parts(record["original_path"]))
                data = target.read_bytes()
                if len(data) != record["bytes"] or sha256(data) != record["sha256"]:
                    raise ValueError(f"restored file mismatch: {target}")
                restored_checked += 1
    print(json.dumps({"status": "PACKAGE_VERIFICATION_PASS", "crc": "PASS",
                      "zip_members": len(names), "research_files": len(records),
                      "restored_files_checked": restored_checked,
                      "max_member_path_length": max(map(len, names))},
                     ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
