#!/usr/bin/env python3
"""Entry for make.fun: What Your Phone Battery Really Thinks of You.

Gate spec: write /output/entry.txt as UTF-8 text of 1-200 characters,
not only whitespace. Brief: one line of 25 words or fewer, in the voice
of a phone battery on its last 3%, delivering a brutally honest verdict
on its owner's life choices. Stdlib only.
"""

import os

# Finisher rewrite: same entry, gate re-verified before resubmit.
ENTRY = "I'm dying at 3%; the bicycle squares don't believe you're human."


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert len(ENTRY.split()) <= 25, "entry must be 25 words or fewer"
    assert "\n" not in ENTRY, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
