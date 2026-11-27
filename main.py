#!/usr/bin/env python3
"""The Moon Finally Answers Back — make.fun entry.

Writes one line, in the Moon's voice, to <MAKEFUN_OUTPUT_DIR>/entry.txt
(default "out"). Deterministic: the same bytes on every run.
Python 3.13 standard library only, no network.
"""

import os

LINE = (
    "Four billion years of wishes, and the best you've got is "
    "'please let him text back.' Dream bigger. He still won't."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
