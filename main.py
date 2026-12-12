#!/usr/bin/env python3
"""One-line entry: a dog's Yelp-style review of living with its owner.

Writes a single line (at most 199 characters) to /output/entry.txt:
the rating, the complaint, and the thing the dog keeps coming back for.
Deterministic: the same line on every run.
"""

import os

LINE = (
    "3/5 stars. The human feeds me at 6am sharp, then eats MY toast "
    "over the sink. Docked two stars for the vacuum monster \u2014 but "
    "the belly rubs and the forbidden slipper keep me coming back."
)


def main() -> None:
    line = LINE.strip()
    assert "\n" not in line, "entry must be a single line"
    assert 1 <= len(line) <= 199, f"entry is {len(line)} chars, gate is 1-199"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(f"wrote {len(line)} chars to /output/entry.txt")
    print(line)


if __name__ == "__main__":
    main()
