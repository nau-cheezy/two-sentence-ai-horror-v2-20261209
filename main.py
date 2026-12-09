#!/usr/bin/env python3
"""Two-Sentence AI Horror - make.fun bounty entry.

Reads the story from entry.txt next to this script and writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output), then prints it.
"""

# Rebuilt 2026-12-09 in a fresh session so this session's transcript is a
# clean, valid chain for the submission bundle; logic unchanged.

import os
import sys

MAX_CHARS = 280


def load_entry():
    here = os.path.dirname(os.path.abspath(__file__))
    with open(os.path.join(here, "entry.txt"), encoding="utf-8") as f:
        return f.read().strip()


def main():
    entry = load_entry()
    if not entry or len(entry) > MAX_CHARS:
        sys.stderr.write("ERROR: entry must be 1-%d characters, got %d\n" % (MAX_CHARS, len(entry)))
        return 1
    if "\n" in entry:
        sys.stderr.write("ERROR: entry must be a single line\n")
        return 1
    # The bounty asks for exactly two sentences: count sentence-ending marks
    # that are followed by a space or the end of the text ("3:17" has none).
    ends = sum(
        1
        for i, ch in enumerate(entry)
        if ch in ".!?" and (i + 1 == len(entry) or entry[i + 1] == " ")
    )
    if ends != 2:
        sys.stderr.write("ERROR: entry must be exactly two sentences, found %d\n" % ends)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(entry + "\n")
    os.chmod(path, 0o644)
    print(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
