#!/usr/bin/env python3
"""Your Fridge's Worst Advice — make.fun program/v1 entry.

Writes one line of terrible advice from a smart fridge to its owner
into $MAKEFUN_OUTPUT_DIR/entry.txt. Python standard library only,
deterministic: the same bytes on every run. Never writes into the
repository directory at run time.
"""

import os

LINE = (
    "Leave the door open overnight \u2014 the light inside is a free "
    "night-light, and the cold air keeps the kitchen fresh while the "
    "compressor finally gets its cardio in."
)


def main():
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    line = LINE.strip()
    assert 1 <= len(line) <= 280, "entry must be 1-280 characters"
    assert line.strip() == line and line, "entry must not be only whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
