#!/usr/bin/env python3
"""The Funniest One-Line Note You'd Stick on a Bathroom Mirror.

Writes exactly one short mirror note to /output/entry.txt.
The competition gate accepts UTF-8 text of 1 to 140 characters
that is not only white space.
"""

import os
import sys

NOTE = (
    "Morning, blanket thief \u2014 you drooled on my pillow, "
    "left me no covers, and I'm still making you pancakes."
)
OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140


def check(note):
    """Return a problem description, or None when the note passes the gate.

    The gate wants 1 to 140 UTF-8 characters, not only white space;
    a mirror note also has to sit on a single line to be read at a glance.
    """
    if not note.strip():
        return "note is blank"
    if "\n" in note or "\r" in note:
        return "note must fit on one line"
    if not 1 <= len(note) <= MAX_CHARS:
        return "note is %d characters, outside 1-%d" % (len(note), MAX_CHARS)
    try:
        note.encode("utf-8")
    except UnicodeEncodeError:
        return "note is not encodable as UTF-8"
    return None


def main():
    problem = check(NOTE)
    if problem is not None:
        print(problem, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(NOTE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
