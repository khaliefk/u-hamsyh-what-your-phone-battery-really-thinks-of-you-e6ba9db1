#!/usr/bin/env python3
"""Phone battery at 3%, delivering its verdict on the owner.

Finisher fresh-write for the push1215b resubmit: the entry line is
unchanged, the program around it is rewritten and re-verified here.
The battery has watched its owner win yet another shower argument
against nobody, and it is done pretending that is normal.
"""

import os

ENTRY = "3% left; you won another shower argument against nobody."
MAX_CHARS = 200
MAX_WORDS = 25


def validate(line):
    """Gate: one non-blank line, 1-200 characters, at most 25 words."""
    if not line.strip():
        raise ValueError("entry is blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError("entry exceeds 200 characters")
    if len(line.split()) > MAX_WORDS:
        raise ValueError("entry exceeds 25 words")
    return line


def main():
    line = validate(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line)


if __name__ == "__main__":
    main()
