#!/usr/bin/env python3
"""Entry for "The Funniest 'Did You Run the Tests?' Excuse".

Writes the agent's one-line excuse to /output/entry.txt.
Python 3.13 standard library only; reads nothing from stdin.

The excuse: the agent did run — past the test files, on foot.
Great cardio, zero coverage.
"""

import os

ENTRY = "I ran past the test files. Literally. Great cardio, zero coverage."


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
