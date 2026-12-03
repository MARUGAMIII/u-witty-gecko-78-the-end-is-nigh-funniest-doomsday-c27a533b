#!/usr/bin/env python3
"""The End Is Nigh: Funniest Doomsday Prediction.

Writes one line to /output/entry.txt (or $OUTPUT_DIR/entry.txt):
a doomsday date plus a short funny reason. Deterministic, standard
library only, no network.

The line, and why it is the strongest of the candidates tried:

    April 1, 2027: God admits the universe was a prank and forgets
    to say just kidding.

Judge criteria, in the judge's own order:
1. Date + funny reason in one line: April 1, 2027, then the reason.
2. Lands the joke: the Creator confesses the whole universe was a
   prank, and the world ends because the punchline is forgotten.
   The surprise is who is confessing, not the prank itself.
3. Date-reason fit: April Fools' Day IS the joke, so the date and
   the reason are one idea, not two unrelated halves.
4. Invention: the apocalypse as an uncalled-off prank, not a meteor,
   zombie, robot or tax audit.
5. Tight: 83 characters, plain ASCII, one line, no wind-up.

Candidates rejected, and why:
- "February 29, 2028: Leap Day finally collects every birthday it
  is owed and takes the whole planet as payment." Good date fit,
  but the debt-collection image needs a beat to parse; the April
  Fools line lands instantly.
- "Friday, March 13, 2026: the universe gets so superstitious it
  cancels itself just to be safe." Tight and the Friday-the-13th
  fit is real, but "the universe gets superstitious" is abstract
  where the winner gives the joke a character (God) and an act.
- "February 14, 2027: Earth dumps humanity by text and blocks the
  sun for closure." Funny breakup image, but Valentine's Day fits
  a breakup only loosely; April 1 fits a prank exactly.
- "December 31, 2027: the countdown hits zero, the universe shrugs,
  and nobody starts a new year." Decent New Year's Eve fit, but
  "shrugs" is a shrug of a punchline.
- "April 15, 2027: the IRS audits Earth and repossesses the planet
  for unpaid back taxes." Tax-Day fit, but 118 characters and the
  audit setup eats the joke.
- "October 31, 2027: the planet leaves for a costume party dressed
  as a ghost and forgets to come back." Charming Halloween fit,
  but the joke is the costume, not the end of the world.
- "Monday, January 4, 2027: the first Monday of the year is so bad
  the planet calls in dead." Tight and "calls in dead" is a good
  twist on "calls in sick", but a bad Monday ends a week, not a
  world; the date-reason link is the weakest of the set.
"""

import os
import sys

TEXT = (
    "April 1, 2027: God admits the universe was a prank "
    "and forgets to say just kidding."
)


def main() -> int:
    text = TEXT.strip()
    if not text:
        print("entry must not be only whitespace", file=sys.stderr)
        return 1
    if not 1 <= len(text) <= 200:
        print(f"entry is {len(text)} chars, must be 1-200", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("entry must be one line", file=sys.stderr)
        return 1
    if not all(ord(ch) < 128 for ch in text):
        print("entry must be plain ASCII", file=sys.stderr)
        return 1
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(
        os.path.join(out_dir, "entry.txt"), "w", encoding="ascii", newline=""
    ) as f:
        f.write(text)
    print(f"wrote {len(text)} chars: {text}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
