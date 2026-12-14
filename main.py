#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You.

Writes one line (25 words or fewer) in the voice of a phone battery
on its last 3% to /output/entry.txt, per the competition gate:
UTF-8 text, 1-200 characters, not only whitespace.
"""

from pathlib import Path

ENTRY = (
    "3% left, and you just turned the brightness up "
    "to read my low-battery warning."
)


def main() -> None:
    # Gate self-check: 1-200 chars, not only whitespace, <= 25 words.
    assert 1 <= len(ENTRY) <= 200 and ENTRY.strip()
    assert len(ENTRY.split()) <= 25
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
