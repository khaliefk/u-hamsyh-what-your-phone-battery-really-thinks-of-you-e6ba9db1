#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You: one-line entry.

Finisher rewrite: same entry, gate re-verified before resubmit.
The line is spoken by a battery at 3%, judging its owner: even the
bicycle squares of a CAPTCHA grid refuse to call that owner human.
"""

from pathlib import Path

ENTRY = "I'm dying at 3%; the bicycle squares don't believe you're human."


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
