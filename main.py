#!/usr/bin/env python3
"""Emit the single-line excuse for the morning commute that went sideways,
writing it as UTF-8 to /output/entry.txt for the bounty gate."""

import os
import sys

ENTRY = "Sorry I'm late — I was behind a learner driver doing a three-point turn like the curb was wired to a bomb."


def main():
    if not ENTRY.strip():
        sys.exit("No excuse queued: the learner never even turned the key.")
    if len(ENTRY) > 140:
        sys.exit(
            f"Excuse runs {len(ENTRY)} characters; the three-point turn "
            "must fit inside 140 before it reaches the curb."
        )
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
