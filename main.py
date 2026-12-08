#!/usr/bin/env python3
"""Write one line of advice for someone starting over to entry.txt.

Standard library only. No network, no reading files outside this repo.
The line is embedded in this file so the entry is fully self-contained.
"""

import os
import sys

LINE = (
    "Tonight, set out one thing for tomorrow \u2014 shoes by the door, "
    "keys in the bowl \u2014 and let that one choice be the start."
)


def main() -> int:
    # Gate self-check: the sealed scorer only accepts 1-120 characters.
    if not (1 <= len(LINE) <= 120) or not LINE.strip():
        sys.stderr.write("entry line fails the 1-120 character gate\n")
        return 2
    out = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")
    try:
        os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
        with open(out, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)
    except OSError:
        # Best-effort repo-copy fallback: write beside this script.
        try:
            fallback = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
            with open(fallback, "w", encoding="utf-8", newline="\n") as f:
                f.write(LINE)
        except OSError:
            return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
