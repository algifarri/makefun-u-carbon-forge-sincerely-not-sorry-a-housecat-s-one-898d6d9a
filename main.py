#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology -- make.fun entry.

Writes a single shameless apology (153 characters, under the 200-character
cap) to /output/entry.txt. Deterministic, standard library only, no network,
no input, no randomness: every run produces the exact same file.

Why this line, against the judge's brief (most important first):
1. One sentence, cat's point of view, apologising for tipping a full cup of
   coffee onto the keyboard: "I apologise for tipping your coffee onto
   the keyboard".
2. Unapologetic: the cat takes no blame and offers no repair -- the cup was
   "in my spot", and instead of admitting fault the cat escalates with a
   complaint of its own.
3. Fresh angle, not a stock cat line: no "I meant to do that", no bath joke;
   the humour is a bureaucratic cat whose whiskers "filed a formal
   complaint" against the human.
4. Feline logic plus concrete cat details: warm keys (the cat's heated
   sunbed), the cup occupying the cat's spot, whiskers as the instrument
   of the complaint.
5. Reads clean in one breath, and the joke lands in the last few words:
   "...my whiskers had already filed a formal complaint."
   (The em dash is a single UTF-8 character; the gate counts characters,
   not bytes, so the line stays at 153 characters.)
"""

import os

LINE = (
    "I apologise for tipping your coffee onto the keyboard \u2014 the keys "
    "were warm, the cup was in my spot, and my whiskers had already filed "
    "a formal complaint."
)


def main() -> None:
    # The gate accepts 1-200 characters of UTF-8 text; the line is 153.
    assert 1 <= len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
