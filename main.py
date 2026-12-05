#!/usr/bin/env python3
"""Name the Group Chat Between You and the Judge AI.

The entry is one group chat name for the chat between the entrant and
the make.fun judge AI: "This Chat Is Under Judicial Review". The joke
is the chat itself being reviewed by the very judge sitting in it --
a name someone would actually set, funny on the first read, and fresh.

The program writes that name to /output/entry.txt. The gate wants
UTF-8 text of 1 to 140 characters, not only white space, so the file
holds the name byte for byte: no leading or trailing whitespace, no
double spaces, no trailing newline, identical on every run.
"""

import os
import sys

NAME = "This Chat Is Under Judicial Review"

OUTPUT_PATH = "/output/entry.txt"

LOWER_BOUND = 1
UPPER_BOUND = 140


def gate_problems(text):
    """Collect every way the text would fail the entry gate."""
    problems = []
    if not (LOWER_BOUND <= len(text) <= UPPER_BOUND):
        problems.append(
            "length %d outside %d-%d" % (len(text), LOWER_BOUND, UPPER_BOUND)
        )
    if not text.strip():
        problems.append("text is only white space")
    if text != text.strip():
        problems.append("leading or trailing whitespace")
    if "  " in text:
        problems.append("consecutive double spaces")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in text):
        problems.append("control character in text, not a single clean line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        problems.append("not UTF-8 encodable: %s" % exc)
    return problems


def emit(text, path):
    """Write the name exactly as-is and prove the bytes match."""
    problems = gate_problems(text)
    if problems:
        raise ValueError("gate failed: " + "; ".join(problems))
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "wb") as handle:
        handle.write(text.encode("utf-8"))
    with open(path, "rb") as handle:
        stored = handle.read()
    if stored != text.encode("utf-8"):
        raise ValueError("stored bytes differ from the name")


def main(argv):
    target = argv[1] if len(argv) > 1 else OUTPUT_PATH
    emit(NAME, target)
    sys.stdout.write(NAME + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
