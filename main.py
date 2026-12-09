#!/usr/bin/env python3
"""Best Excuse Wins — writes one killer one-line excuse for missing a deadline.

The entry is a single fixed line: the program is deterministic (no clock,
no randomness, no network, no model calls), so every run writes exactly the
same text to /output/entry.txt, inside the 1-140 character gate.
"""

import os

# The line: the deadline personified as a date who got ghosted. Specific,
# sayable out loud, and the joke turns at the end instead of leaning on a
# stock excuse ("traffic", "my dog ate it") or an obvious pun.
EXCUSE = (
    "The deadline and I agreed to meet at noon \u2014 it showed up, "
    "I didn't, and now it's telling everyone I ghosted it."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = EXCUSE.strip()
    if not (1 <= len(text) <= 140):
        raise SystemExit(f"excuse is {len(text)} chars, must be 1-140")
    if text.count(".") + text.count("!") + text.count("?") > 1:
        raise SystemExit("excuse must be a single sentence")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()
