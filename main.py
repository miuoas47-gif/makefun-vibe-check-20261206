#!/usr/bin/env python3
"""Vibe Check — one line naming the vibe this codebase gives off.

The whole codebase is this file: one lonely main.py, zero dependencies,
whose whole career is writing a single sentence about itself into
$MAKEFUN_OUTPUT_DIR/entry.txt and calling that a codebase.
Deterministic: the same line on every run.
"""

import os

LINE = (
    "One lonely main.py, zero dependencies, whose whole career is writing "
    "a single sentence about itself into entry.txt and calling that a codebase."
)


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
