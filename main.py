#!/usr/bin/env python3
"""Washing Machine — make.fun entry.

Writes one short first-person line in a washing machine's voice to
/output/entry.txt. The line is fixed and deterministic: the same text
is written on every run.
"""

import os
import stat

# The entry: the washing machine, blamed for walking across the floor
# after being overloaded. One line, first person, smug and wronged.
ENTRY_TEXT = (
    "You overload me, I walk across the floor, "
    "and somehow I'm the dramatic one."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

MIN_LENGTH = 1
MAX_LENGTH = 280


def validate(text: str) -> None:
    """Gate: 1-280 characters, a single line, not only whitespace."""
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry length {len(text)} outside {MIN_LENGTH}-{MAX_LENGTH}"
        )
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(ENTRY_TEXT)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY_TEXT)
    os.chmod(OUTPUT_PATH, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    # Round-trip check: what landed on disk must be byte-for-byte the entry.
    with open(OUTPUT_PATH, "r", encoding="utf-8", newline="") as fh:
        written = fh.read()
    if written != ENTRY_TEXT:
        raise ValueError(
            f"round-trip mismatch: file holds {len(written)} chars, "
            f"expected {len(ENTRY_TEXT)}"
        )
    print(f"wrote {len(ENTRY_TEXT)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
