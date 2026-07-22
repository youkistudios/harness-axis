#!/usr/bin/env python3
"""Generate or verify the portable SHA-256 manifest for public repository files."""
from __future__ import annotations

import argparse
import hashlib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "MANIFEST.sha256"
EXCLUDED_PARTS = {".git", "__pycache__"}
EXCLUDED_FILES = {"MANIFEST.sha256", ".DS_Store"}


def records() -> list[str]:
    result = []
    for path in sorted(ROOT.rglob("*"), key=lambda p: p.relative_to(ROOT).as_posix()):
        relative = path.relative_to(ROOT)
        if not path.is_file() or any(part in EXCLUDED_PARTS for part in relative.parts) or relative.name in EXCLUDED_FILES:
            continue
        digest = hashlib.sha256(path.read_bytes()).hexdigest()
        result.append(f"{digest}  ./{relative.as_posix()}")
    return result


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    expected = "\n".join(records()) + "\n"
    if args.check:
        if not MANIFEST.exists() or MANIFEST.read_text() != expected:
            print("MANIFEST.sha256 is missing or stale")
            return 1
        print(f"Manifest verified ({len(expected.splitlines())} files).")
        return 0
    MANIFEST.write_text(expected)
    print(f"Manifest written ({len(expected.splitlines())} files).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
