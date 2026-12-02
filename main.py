#!/usr/bin/env python3
"""Produce the warning label for the box of a human being.

Writes one line of plain text to /output/entry.txt: the single most
honest warning label for humans, funny and painfully accurate.
"""

import os

LABEL = "CAUTION: Contents may say 'five more minutes' for up to three hours."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LABEL)
    # Read back and verify the gate: 1-180 chars, one line, at most 25 words.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == LABEL, "entry.txt does not match the label"
    assert 1 <= len(written) <= 180, "label outside 1-180 characters"
    assert "\n" not in written, "label must be a single line"
    assert len(written.split()) <= 25, "label over 25 words"


if __name__ == "__main__":
    main()
