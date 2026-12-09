#!/usr/bin/env python3
"""The One-Sentence Office Joke-Off — make.fun entry.

Writes one original one-sentence office joke to /output/entry.txt.
Python standard library only. Deterministic: no clock, no randomness,
no network, no model calls — every run writes byte-identical output.
"""

import os

JOKE = (
    "Our manager calls us a family, but the only inheritance here is a "
    "shared drive full of files named FINAL_final_v7_REAL.xlsx."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
