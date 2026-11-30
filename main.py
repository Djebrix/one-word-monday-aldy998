#!/usr/bin/env python3
"""One Word Monday.

Writes exactly one word -- the word that sums up Monday -- to
entry.txt inside $ENTRY_OUTPUT_DIR (default /output).

The word is "unpaused": the weekend was a pause, and Monday is the
moment life hits play again. Fresh, specific, and instantly
recognisable -- not the first obvious word for the day.

Standard library only, no network, deterministic: the same word every run.
"""

import os
import sys

WORD = "unpaused"


def main() -> int:
    word = WORD

    # The gate: exactly one word, 1-16 characters, not only whitespace.
    assert isinstance(word, str)
    assert 1 <= len(word) <= 16, f"word must be 1-16 characters, got {len(word)}"
    assert word.strip() != "", "word must not be only whitespace"
    assert len(word.split()) == 1, "word must be exactly one word"
    assert word == word.strip(), "word must have no surrounding whitespace"

    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(word)
    return 0


if __name__ == "__main__":
    sys.exit(main())
