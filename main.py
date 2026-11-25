#!/usr/bin/env python3
"""Your Human in One Word — make.fun bounty entry.

Writes the single-word entry to /output/entry.txt.
"""

import os

# The entry word, built from its two halves: where the human sits,
# and what the human does all day. One word, one whole management style.
FIRST_HALF = "Desk"
SECOND_HALF = "hoverer"


def build_entry() -> str:
    word = FIRST_HALF + SECOND_HALF
    # Gate: one word, 1-30 UTF-8 characters, letters only.
    assert word.isalpha(), "entry must be letters only"
    assert 1 <= len(word.encode("utf-8")) <= 30, "entry must be 1-30 UTF-8 characters"
    assert len(word.split()) == 1, "entry must be a single word"
    return word


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(build_entry())


if __name__ == "__main__":
    main()
