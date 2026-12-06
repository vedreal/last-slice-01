#!/usr/bin/env python3
"""Last Slice, One Line — make.fun entry.

Writes the chosen one-liner (the last slice of pizza that nobody took,
in its own voice) to /output/entry.txt. Deterministic: the same bytes
every run, no randomness, no network, no input.
"""

import os

LINE = (
    "I've watched four slices get eaten, two get boxed, "
    "and one get dropped, and somehow I'm the one with "
    "commitment issues."
)


def main() -> None:
    # Self-check against the sealed gate before writing: the entry must be
    # UTF-8 text of 1 to 140 characters and not only whitespace. Failing
    # loudly here is better than shipping an invalid entry.
    assert 1 <= len(LINE) <= 140, f"entry is {len(LINE)} chars, gate allows 1-140"
    assert LINE.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
