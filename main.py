#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You: one-line entry.

The line is spoken by a battery at 3%, judging its owner: it has
witnessed the owner win yet another shower argument against nobody.
"""

from pathlib import Path

# Finisher rewrite: same entry, gate re-verified before resubmit.
ENTRY = "3% left; you won another shower argument against nobody."


def check(line: str) -> None:
    if not 1 <= len(line) <= 200:
        raise ValueError("entry length outside 1-200 characters")
    if not line.strip():
        raise ValueError("entry is only whitespace")
    if len(line.split()) > 25:
        raise ValueError("entry over 25 words")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must stay on one line")


def main() -> None:
    check(ENTRY)
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
