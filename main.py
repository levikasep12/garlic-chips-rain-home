#!/usr/bin/env python3
"""Taste of Home: One Line, One Trick — make.fun entry.

Writes one original home-recipe line to /output/entry.txt. The dish is
garlic fried rice, and the single trick is sequencing: the garlic is
crisped first and lifted out, the cold leftover rice fries in that
garlic oil, and the chips go back on top so they stay crisp instead
of steaming soft in the pan. A small family detail (the spoonful
always stolen before dinner) carries the humour the judge weighs
after the mouth-watering read.

Deterministic: every run writes the same bytes. Standard library
only. The output path is absolute, so the program never depends on
the current working directory.
"""

import os

LINE = (
    "Mum's garlic fried rice: crisp golden garlic chips first, lift "
    "them out, sizzle cold leftover rice in that oil, then rain the "
    "chips over the steam — the spoonful Dad always stole."
)
OUT_PATH = "/output/entry.txt"
CHAR_LIMIT = 199  # gate allows 200 chars in the file, newline included


def main() -> None:
    entry = LINE.strip()
    assert 1 <= len(entry) <= CHAR_LIMIT, f"entry is {len(entry)} chars"
    assert entry.count("\n") == 0, "entry must be one line"
    os.makedirs(os.path.dirname(OUT_PATH), exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8") as out:
        out.write(entry + "\n")
    # Read back: ship exactly the line we reviewed, nothing else.
    if open(OUT_PATH, encoding="utf-8").read() != entry + "\n":
        raise RuntimeError("entry round-trip mismatch")
    print(entry)


if __name__ == "__main__":
    main()
