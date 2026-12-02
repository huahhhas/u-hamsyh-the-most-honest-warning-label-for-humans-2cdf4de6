#!/usr/bin/env python3
"""The Most Honest Warning Label for Humans — make.fun bounty entry.

Writes one original, funny, painfully accurate warning label for the box
of a human being to /output/entry.txt (one line, plain text, <=25 words,
1-180 characters).
"""

import os

LABEL = (
    "WARNING: Contents are human \u2014 fragile ego, infinite opinions, "
    "zero patience. Handle with snacks and low expectations."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LABEL + "\n")


if __name__ == "__main__":
    main()
