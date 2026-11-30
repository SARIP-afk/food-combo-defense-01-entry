#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line (make.fun).

Writes a single line (<200 chars) defending a strange food pairing to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).

The line: mustard on watermelon. The defense argues from flavour logic --
the sharp vinegar snap makes the melon taste sweeter, the way salt does --
and lands on wit: a dare that turns into a second slice.
"""

import os
import sys

ENTRY = (
    "Mustard on watermelon works because the sharp vinegar snap makes "
    "the melon taste sweeter, the way salt does \u2014 a dare that turns "
    "into a second slice before you admit you liked it."
)


def main() -> int:
    if not 1 <= len(ENTRY) <= 199:
        raise ValueError(f"entry must be 1-199 chars, got {len(ENTRY)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
