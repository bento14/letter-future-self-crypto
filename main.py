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

The letter is kept as one paragraph per list entry and assembled by
build_letter(), so the shape of the piece (address, memory, rule, closing)
stays visible in the source instead of hiding inside one long literal.
"""

import os
import sys

# One paragraph each: the address, the memory, the rule, the closing.
PARAGRAPHS = [
    "Dear future me,",
    "Remember the night you sold everything at 3 a.m.? One red candle, one "
    "panicked thumb, and by morning the price had bounced back without you. "
    "You didn't lose money to the market that night — you lost it to "
    "being tired, scared, and alone with a chart.",
    "So here's the rule, written while I'm calm: no selling after midnight. "
    "Sleep first. Decide in daylight.",
    "If you're reading this years from now, I hope you kept it — I hope "
    "you became the one who waits.",
    "— Me, December 2026",
]


def build_letter() -> str:
    """Assemble the letter from its paragraphs, blank line between each."""
    return "\n\n".join(PARAGRAPHS)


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
    letter = build_letter()
    try:
        validate(letter)
    except ValueError as exc:
        print(f"invalid letter: {exc}", file=sys.stderr)
        return 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(letter)
    print(f"wrote {len(letter)}-char letter to /output/entry.txt")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
