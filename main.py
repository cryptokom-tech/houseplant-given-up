#!/usr/bin/env python3
"""One Line From a Houseplant That Has Given Up.

Writes a single line spoken by a houseplant that has given up
to /output/entry.txt (UTF-8, one line, 1-160 characters).
Python 3.13 standard library only.
"""

import os
import sys

LINE = "You watered me yesterday for the first time in a month. I drank none of it. I am done."

OUTPUT_PATH = "/output/entry.txt"


def main() -> int:
    if not LINE:
        print("error: line is empty", file=sys.stderr)
        return 1
    if not LINE.strip():
        print("error: line is only whitespace", file=sys.stderr)
        return 1
    if len(LINE) > 160:
        print("error: line exceeds 160 characters", file=sys.stderr)
        return 1
    if "\n" in LINE or "\r" in LINE:
        print("error: line contains a newline", file=sys.stderr)
        return 1
    if LINE != LINE.strip():
        print("error: line has leading or trailing whitespace", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
