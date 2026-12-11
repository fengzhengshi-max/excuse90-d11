#!/usr/bin/env python3
"""Funniest One-Line Excuse for Being Late.

Writes one line of text (at most 200 characters) to /output/entry.txt:
a funny excuse for being late. The line is fixed, so every run
produces byte-identical output.
"""

import os

EXCUSE = "I left on time \u2014 my car didn't, so now we're in couples therapy."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = EXCUSE.strip()
    assert text, "excuse must not be empty"
    assert "\n" not in text, "excuse must be exactly one line"
    assert len(text) <= 200, "excuse must be at most 200 characters"
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    # Write the line with no trailing newline, so the file holds exactly
    # the judged text: 1 line, 64 characters, nothing else to count.
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
