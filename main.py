#!/usr/bin/env python3
"""Write this entry's one line to the competition output directory.

The line itself lives in entry.txt beside this file. main.py reads it,
collapses any stray whitespace into a single line, checks the gate (UTF-8,
1-280 characters, not blank) and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt,
falling back to /output/entry.txt. Nothing here reads the clock, the network
or a random source, so every run writes the same bytes.
"""

import os
import sys

SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")
MAX_CHARS = 280


def read_line():
    """Return entry.txt as one whitespace-normalised line."""
    with open(SOURCE, encoding="utf-8") as fh:
        return " ".join(fh.read().split())


def main():
    line = read_line()
    if not 1 <= len(line) <= MAX_CHARS:
        sys.exit("entry.txt must hold 1 to %d characters, got %d" % (MAX_CHARS, len(line)))

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(line)

    print("wrote %s (%d characters)" % (target, len(line)))


if __name__ == "__main__":
    main()
