#!/usr/bin/env python3
"""Write the entry: one line from a phone battery at 3%."""
import os

ENTRY = "3% left, and you just turned the brightness up to read my low-battery warning."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
