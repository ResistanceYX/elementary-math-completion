#!/usr/bin/env python3
"""Short-path launcher for the archived R7--R10 programs.

The archived source bytes are not edited. Only while Python reads a source
file, its six historical program filename literals are mapped to the short
filenames used by this package. No mathematical, translation, solver, or
truth-decision expression is changed.
"""
from __future__ import annotations

import argparse
import importlib.machinery
import importlib.util
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
CODE = ROOT / "code"
PROGRAMS = {
    "7": CODE / "R7_translator.txt",
    "8": CODE / "R8_decider.txt",
    "9": CODE / "R9_cross_validator.txt",
    "10": CODE / "R10_auditor.txt",
}
NAME_MAP = {
    "L3-A-S-G一阶翻译器·First-Order Translator.txt": "R7_translator.txt",
    "L3-A-S-G求解器判定器·Solver-Backed Decider.txt": "R8_decider.txt",
    "L3-A-S-G双后端交叉验证器·Dual-Backend Cross-Validator.txt": "R9_cross_validator.txt",
    "L3-A-S-G独立翻译复核器·Independent-Translation Auditor.txt": "R10_auditor.txt",
    "L3-A-S-G嵌套项验证器·Nested-Term Verifier.txt": "nested_verifier.txt",
    "L3-A-S有限验证器·Finite Verifier.txt": "finite_verifier.txt",
}
SHORT_NAMES = frozenset(NAME_MAP.values())
ORIGINAL_GET_DATA = importlib.machinery.SourceFileLoader.get_data


def short_path_get_data(loader, path):
    data = ORIGINAL_GET_DATA(loader, path)
    candidate = Path(path)
    if candidate.parent == CODE and candidate.name in SHORT_NAMES:
        for old, new in NAME_MAP.items():
            data = data.replace(old.encode("utf-8"), new.encode("ascii"))
    return data


def main() -> int:
    parser = argparse.ArgumentParser(add_help=False)
    parser.add_argument("--round", choices=tuple(PROGRAMS), default="10")
    options, remaining = parser.parse_known_args()
    program = PROGRAMS[options.round]
    if not program.is_file():
        parser.error(f"missing archived source: {program}")
    sys.argv = [str(program), *remaining]
    importlib.machinery.SourceFileLoader.get_data = short_path_get_data
    loader = importlib.machinery.SourceFileLoader("__main__", str(program))
    spec = importlib.util.spec_from_loader(loader.name, loader)
    if spec is None:
        raise RuntimeError("cannot create module specification")
    module = importlib.util.module_from_spec(spec)
    sys.modules[loader.name] = module
    loader.exec_module(module)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
