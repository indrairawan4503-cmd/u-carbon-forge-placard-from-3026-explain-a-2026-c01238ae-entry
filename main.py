#!/usr/bin/env python3
"""Placard from 3026 — variant B: dryer lint trap.

Writes a single-sentence museum wall card for a 2026 household object
(the lint trap of a clothes dryer) to /output/entry.txt.
Deterministic: the same text is written on every run.

Text iterated v1-v7 on the full character budget (final: 277 chars).
The object number opens with a comma, not a period, so the card stays
exactly one sentence; the joke lands on its own from the facts — a
fresh archive of the household's clothes, carefully collected and
then thrown away.
"""

import os

TEXT = (
    "Object 2147, a grey felt sheet peeled by hand from a 2026 dryer "
    "lint trap after every load, without which the machine overheated "
    "and the laundry came out smelling faintly of smoke, each sheet a "
    "fresh archive of the household's clothes, carefully collected and "
    "then thrown away."
)


def main() -> None:
    text = TEXT
    if not (1 <= len(text) <= 280):
        raise SystemExit("entry must be 1-280 characters")
    if not text.strip():
        raise SystemExit("entry must not be only whitespace")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
