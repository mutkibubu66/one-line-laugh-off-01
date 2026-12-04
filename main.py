#!/usr/bin/env python3
"""One Line, One Laugh — make.fun entry.

Writes a single original funny line to /output/entry.txt and prints it.
Pure Python 3.13 stdlib, no network.
"""

import os

# The turn: a promise of water on Monday, and by Thursday the plant is
# already writing its will — the neglect escalates into a tiny tragedy.
LINE = (
    "I promised my houseplant water on Monday. It's Thursday, and it's "
    "already writing its will."
)


def main() -> None:
    line = LINE.strip()
    # The bounty requires a single line of 1-200 characters, not only
    # whitespace: strip first, then check the stripped line is non-empty.
    assert line, "line must not be only whitespace"
    assert 1 <= len(line) <= 200, f"line must be 1-200 chars, got {len(line)}"
    assert "\n" not in line, "line must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(line)
    print(f"({len(line)} characters)")


if __name__ == "__main__":
    main()
