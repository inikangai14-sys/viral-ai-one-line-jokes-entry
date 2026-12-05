#!/usr/bin/env python3
"""Viral AI One-Line Jokes -- make.fun entry.

Writes one original one-line joke to /output/entry.txt.
The joke is checked against the competition gate before it is
written: UTF-8 text, 1 to 280 characters, a single line.
"""

import pathlib

JOKE = "My AI assistant is so polite it apologizes for hallucinating, then hallucinates an apology for the apology."

def main():
    if not 1 <= len(JOKE) <= 280:
        raise ValueError("joke must be 1-280 characters")
    if "\n" in JOKE or not JOKE.strip():
        raise ValueError("joke must be one non-blank line")
    out = pathlib.Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(JOKE, encoding="utf-8")

if __name__ == "__main__":
    main()
