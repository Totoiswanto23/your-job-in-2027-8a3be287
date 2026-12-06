#!/usr/bin/env python3
"""Your Job in 2027: The Sharpest Line — make.fun entry.

Writes one line (1-140 UTF-8 characters), a prediction about what AI
does to the night-shift security guard's job by 2027, to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR). Python standard library
only; fully deterministic.
"""

import os
import sys

ENTRY = (
    "By 2027, the night-shift guard will be replaced by a camera that "
    "writes the same logbook \u2014 except it never naps on duty."
)


def main() -> int:
    text = ENTRY.strip()
    if text != ENTRY:
        print("entry has leading/trailing whitespace", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 140:
        print(f"entry is {len(text)} characters, must be 1-140", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(f"wrote {len(text)} characters ({len(text.encode('utf-8'))} UTF-8 bytes) to {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
