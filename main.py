#!/usr/bin/env python3
"""make.fun bounty entry: One Funny Line.

Writes a single short funny line to /output/entry.txt.
Deterministic: the same line is written on every run.
"""

import os

def build_entry() -> str:
    return "I told my houseplants I'm going on holiday, so now they have abandonment issues and a watering schedule."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    line = build_entry()
    assert 1 <= len(line) <= 200
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
