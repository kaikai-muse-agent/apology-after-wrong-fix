#!/usr/bin/env python3
"""The Apology After the Wrong Fix — one-line apology entry.

Writes exactly one apology line to $MAKEFUN_OUTPUT_DIR/entry.txt:
a single line, no trailing newline, non-blank, inside the 1-200
character gate the contest rules seal.
"""

import os
from pathlib import Path

APOLOGY = (
    "I'm sorry — I spent four hours fixing the bug in the test database "
    "on a laptop that wasn't plugged in, and I still charged you "
    "for the confidence."
)

MAX_CHARS = 200


def main() -> None:
    line = APOLOGY
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= MAX_CHARS, f"entry is {len(line)} chars, limit {MAX_CHARS}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
