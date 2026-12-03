#!/usr/bin/env python3
"""Drama Queen Houseplant, One Line.

Writes one dramatic line in the voice of a houseplant nobody has
watered, to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

LINE = "Day 26 without water, so whoever visits next, please steal me. I've left the window open, packed my roots, and the pot comes too."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", ".")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    assert "\n" not in LINE and "\r" not in LINE, "entry must be a single line"
    assert 1 <= len(LINE) <= 140, "entry must be 1-140 characters"
    # No trailing newline: the file must hold exactly one line of text,
    # and newline="" keeps the bytes identical on every platform.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    verify_entry(path)


def verify_entry(path):
    """Re-read the written file and check the competition gate on it:
    UTF-8 text, one line, 1 to 140 characters."""
    with open(path, "rb") as f:
        raw = f.read()
    text = raw.decode("utf-8")
    assert "\n" not in text and "\r" not in text, "entry.txt must be one line"
    assert 1 <= len(text) <= 140, "entry.txt must be 1-140 characters"
    assert text == LINE, "entry.txt must hold exactly the entry line"


if __name__ == "__main__":
    main()
