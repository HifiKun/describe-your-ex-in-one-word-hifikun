#!/usr/bin/env python3
"""Describe Your Ex in One Word — entry program.

Writes a single word to /output/entry.txt: Expired.

Why this word: an ex, like milk past its date, was fine once and is now
something you throw out without a second thought. The carton still sits
in the fridge, the label still says what it was, but nobody in their
right mind would drink it again. One word, no caption needed: the joke
is a product label applied to a person. It is not the obvious insult
(toxic, liar, cheater); it is a verdict with a shelf life, and anyone
who has ever cleaned out a fridge recognises it at a glance. The word
does the whole job on its own: past tense, past date, past person.
"""

from pathlib import Path

WORD = "Expired"
OUTPUT_PATH = Path("/output/entry.txt")


def validate(word: str) -> str:
    cleaned = word.strip()
    if not 1 <= len(cleaned) <= 111:
        raise ValueError("entry must be 1 to 111 characters")
    if len(cleaned.split()) != 1:
        raise ValueError("entry must be exactly one word")
    return cleaned


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(validate(WORD), encoding="utf-8")


if __name__ == "__main__":
    main()
