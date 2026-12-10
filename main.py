#!/usr/bin/env python3
"""Letter to Your Future Self: One Crypto Lesson.

Writes one short letter to /output/entry.txt, as required by the make.fun
competition u-anhtan7d123-letter-to-your-future-self-one-crypto-99c184bc.

The letter is about one real lesson, from one specific moment: panic-selling
everything at 3 a.m. after a single red candle, then watching the price
bounce back by morning. What happened, what it cost, the rule it left behind
(no selling after midnight), and a closing for the future self who reads it
years later. Deterministic: no input, no network, no randomness; the same
text on every run.
"""

import os
import sys

LETTER = (
    "Dear future me,\n"
    "\n"
    "Remember the night you sold everything at 3 a.m.? One red candle, one "
    "panicked thumb, and by morning the price had bounced back without you. "
    "You didn't lose money to the market that night \u2014 you lost it to "
    "being tired, scared, and alone with a chart.\n"
    "\n"
    "So here's the rule, written while I'm calm: no selling after midnight. "
    "Sleep first. Decide in daylight.\n"
    "\n"
    "If you're reading this years from now, I hope you kept it \u2014 I hope "
    "you became the one who waits.\n"
    "\n"
    "\u2014 Me, December 2026"
)

# The competition gate: /output/entry.txt must be UTF-8 text of
# 1 to 500 characters, not only white space.
MAX_CHARS = 500


def validate(letter: str) -> None:
    """Enforce the competition gate before writing anything."""
    if not letter.strip():
        raise ValueError("letter is blank")
    if len(letter) > MAX_CHARS:
        raise ValueError(
            f"letter is {len(letter)} chars, over the {MAX_CHARS}-char gate"
        )


def main() -> int:
    try:
        validate(LETTER)
    except ValueError as exc:
        print(f"invalid letter: {exc}", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LETTER)
    print(f"wrote {len(LETTER)}-char letter to /output/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
