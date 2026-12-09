#!/usr/bin/env python3
"""Validate a two-sentence AI horror entry and copy it to the output dir.

Reads entry.txt next to this script, checks it is exactly two sentences,
at most 280 characters, and a single line, then writes it to
$MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os
import re
import sys

MAX_CHARS = 280
SENTENCE_END = re.compile(r"[.!?]")
SENTENCE_SPLIT = re.compile(r"(?<=[.!?])\s+")
CONTROL_CHARS = re.compile(r"[\x00-\x1f\x7f]")


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    return 1


def count_sentences(text):
    """Split on a sentence terminator followed by whitespace.

    A colon inside a time such as 3:17 carries no terminator, so it can
    never split a sentence here; only . ! ? followed by whitespace (or the
    end of the text) marks a boundary.
    """
    parts = [p for p in SENTENCE_SPLIT.split(text) if p]
    if not parts:
        return 0, []
    if not SENTENCE_END.search(parts[-1][-1:]):
        return 0, []
    for part in parts:
        if not SENTENCE_END.search(part[-1:]):
            return 0, []
    return len(parts), parts


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    entry_path = os.path.join(here, "entry.txt")
    try:
        with open(entry_path, "r", encoding="utf-8") as handle:
            entry = handle.read().strip()
    except OSError as exc:
        return fail(f"cannot read entry.txt: {exc}")

    if not entry:
        return fail("entry is empty (entry.txt must hold the two-sentence story)")

    if "\n" in entry or "\r" in entry:
        return fail("entry must be exactly one line")

    if CONTROL_CHARS.search(entry):
        return fail("entry contains control characters")

    if len(entry) > MAX_CHARS:
        return fail(
            f"entry is {len(entry)} characters, over the {MAX_CHARS} limit"
        )

    sentence_count, _parts = count_sentences(entry)
    if sentence_count != 2:
        return fail(f"entry must be exactly 2 sentences, found {sentence_count}")

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    try:
        with open(output_path, "w", encoding="utf-8") as handle:
            handle.write(entry + "\n")
        os.chmod(output_path, 0o644)
    except OSError as exc:
        return fail(f"cannot write {output_path}: {exc}")

    print(entry)
    return 0


if __name__ == "__main__":
    sys.exit(main())
