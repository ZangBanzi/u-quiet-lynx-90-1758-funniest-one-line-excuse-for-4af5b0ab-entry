#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late.

Writes one original excuse line to entry.txt in the output
directory. The gate accepts 1 to 200 characters of UTF-8 text;
outside the grader, MAKEFUN_OUTPUT_DIR stands in for /output.
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

# The joke turns on treating the GPS like a disappointed parent:
# the driver is not lost, he is busy apologising to the machine
# that was supposed to be helping him arrive on time.
LINE = (
    "I'm late because my GPS said 'recalculating' in a tone so "
    "disappointed I had to pull over and apologise to it."
)

# Gate limit from the kit rules: one line, 200 characters.
LIMIT = 200


def main() -> None:
    """Validate the line, then write it with a trailing newline."""
    if not LINE.strip() or "\n" in LINE:
        raise ValueError("entry must be one non-empty line")
    if len(LINE) > LIMIT:
        raise ValueError(f"entry is {len(LINE)} chars, limit is {LIMIT}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(f"wrote entry.txt ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
