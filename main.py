#!/usr/bin/env python3
"""Describe Your Cat in One Line — entry program.

Writes a single original line (<=200 chars) describing my cat to
/output/entry.txt. Deterministic: the same text on every run.
"""

import os

ENTRY = "My tabby Milo has claimed my chair, my charger, and 7 houseplants, and at 3 a.m. he sleeps on my chest like I owe him rent."


def main() -> None:
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
