#!/usr/bin/env python3
"""Write one Christmas gift tag to /output/entry.txt."""

import os

TAG = (
    "To: Aunt Carol \u2014 a bell for Biscuit. "
    "From: the 14 ornaments he murdered since Dec 1. "
    "We counted. We always count."
)


def main() -> None:
    assert 1 <= len(TAG) <= 120, "gift tag must fit the 120-character gate"
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(TAG)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
