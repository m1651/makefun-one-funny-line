#!/usr/bin/env python3
"""One Funny Line — make.fun bounty entry (u-plucky-marten-98-one-funny-line-d685b47a).

Writes a single original one-liner to /output/entry.txt (or $OUTPUT_DIR/entry.txt).
Python standard library only; no network access.
"""

import os
import sys

LINE = (
    "I asked my GPS for directions to adulthood. "
    "It said 'Recalculating' and has been silent for six years."
)

MIN_CHARS = 1
MAX_CHARS = 200


def main() -> int:
    line = LINE.strip()

    if not line:
        print("error: line is empty", file=sys.stderr)
        return 1
    if line != LINE:
        print("error: line has unexpected leading/trailing whitespace", file=sys.stderr)
        return 1
    if not (MIN_CHARS <= len(line) <= MAX_CHARS):
        print(
            f"error: line is {len(line)} characters, must be {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    if not line.strip():
        print("error: line is only whitespace", file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line)

    print(line)
    print(f"characters: {len(line)}")
    print(f"wrote: {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
