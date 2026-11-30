#!/usr/bin/env python3
"""Funniest Robot Vacuum Dating Bio — make.fun program/v1 entry.

Writes a single original one-line dating-app bio, written as if by a
robot vacuum cleaner, to /output/entry.txt (or the path given as the
first argument). Deterministic: the same line every run, no randomness,
no network, no input files.

Gate (from the competition rules): /output/entry.txt must be UTF-8
text of 1 to 160 characters, not only white space, on a single line.
"""

import os
import sys

# The entry: one original line. Specifics a vacuum would confess —
# it hugs corners, fears stairs, snacks on cables — with the twist
# that it comes with a charging dock, not emotional baggage.
BIO = (
    "Corner-hugger, stair-fearer, cable snacker. "
    "I will eat your socks and love you for it. "
    "Swipe right \u2014 I come with a charging dock, not baggage."
)

MAX_CHARS = 160


def validate(text: str) -> None:
    """Enforce the competition gate before writing anything."""
    if not text or not text.strip():
        raise ValueError("bio must not be empty or only whitespace")
    if len(text) != len(text.strip()):
        raise ValueError("bio must not have leading or trailing whitespace")
    if "\n" in text or "\r" in text or "\t" in text:
        raise ValueError("bio must be a single line with no tabs")
    if len(text) > MAX_CHARS:
        raise ValueError(
            f"bio is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    text.encode("utf-8")  # must be valid UTF-8


def main(argv=None) -> int:
    argv = list(sys.argv[1:] if argv is None else argv)
    out_path = argv[0] if argv else "/output/entry.txt"
    validate(BIO)
    parent = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(parent, exist_ok=True)
    # Write atomically, with no trailing newline: the gate counts
    # characters, so the file holds exactly the bio, nothing more.
    tmp_path = out_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as fh:
        fh.write(BIO)
    os.replace(tmp_path, out_path)
    print(f"wrote {len(BIO)} characters to {out_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
