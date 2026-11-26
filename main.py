#!/usr/bin/env python3
"""The Internet in One Word — make.fun entry.

Writes a single word describing the whole internet to /output/entry.txt.
The word is the entry itself: one word, nothing else.
"""

from pathlib import Path

WORD = "yapping"

# The sealed gate: /output/entry.txt must be UTF-8 text of 1-30 characters,
# not only whitespace. Validate before writing so a bad word fails loudly
# here instead of silently producing an invalid entry.
assert 1 <= len(WORD) <= 30, "word must be 1-30 characters"
assert WORD.strip() == WORD and len(WORD.split()) == 1, "entry must be a single word"
WORD.encode("utf-8")


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(WORD + "\n", encoding="utf-8")
    # Read back and confirm what the grader will see.
    assert target.read_text(encoding="utf-8").strip() == WORD


if __name__ == "__main__":
    main()
