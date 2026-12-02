#!/usr/bin/env python3
"""One scathing line of code review feedback.

The reviewer leaves it on a pull request: a catch block that eats
every exception in silence, the magic number 86400 turning up four
times dressed as "a day", and an `isValid` that blesses everything
it sees. The blow lands on the code and the naming, never on the
person who wrote it.
"""

import os
import sys

ENTRY = "This catch block swallows exceptions like it's on a diet of silence, the magic number 86400 appears four times pretending to be 'a day,' and `isValid` returns true for everything\u2014bold naming, zero truth."
LIMIT = 240


def validate(text):
    if not text or text != text.strip():
        raise ValueError("entry must be non-empty with no surrounding whitespace")
    if len(text) > LIMIT:
        raise ValueError(f"entry is {len(text)} chars, over the {LIMIT} limit")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    return text


def run():
    text = validate(ENTRY)
    print(text)
    print(f"({len(text)}/{LIMIT} chars)", file=sys.stderr)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return text


if __name__ == "__main__":
    run()
