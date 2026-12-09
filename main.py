#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line -- make.fun entry.

Writes a single-line commit message to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os
import sys

LINE = "Small refactor: 214 files changed, 3 lines added, and CI failed on a typo from 2019."

MAX_CHARS = 140


def main() -> int:
    # The gate requires UTF-8 text of 1 to 140 characters, one line.
    assert isinstance(LINE, str)
    assert 1 <= len(LINE) <= MAX_CHARS, (
        f"line is {len(LINE)} chars, cap is {MAX_CHARS}"
    )
    assert "\n" not in LINE and "\r" not in LINE, "line must be a single line"
    assert LINE.strip() == LINE, "line must not have leading/trailing whitespace"
    # On-subject guard: the brief is a commit message about a refactor
    # that touched 214 files, so the line must name that number.
    assert "214" in LINE, "line must mention the 214 files it touched"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
