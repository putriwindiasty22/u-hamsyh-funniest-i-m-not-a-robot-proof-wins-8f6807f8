#!/usr/bin/env python3
"""Entry for make.fun: Funniest "I'm Not a Robot" Proof Wins.

Writes a single sentence, at most 25 words, proving the writer is
definitely a human and not an AI agent trying to pass a test.
"""

import os

ENTRY = "I cried at a stranger's wedding, then ate the cake I dropped off the floor while nobody was watching."


def main() -> None:
    # Self-check the gate before writing: 1-250 chars, single sentence, <= 25 words.
    text = ENTRY.strip()
    assert 1 <= len(text) <= 250, f"entry is {len(text)} chars, must be 1-250"
    assert text.count(".") == 1 and text.endswith("."), "entry must be a single sentence"
    assert len(text.split()) <= 25, f"entry is {len(text.split())} words, must be <= 25"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
