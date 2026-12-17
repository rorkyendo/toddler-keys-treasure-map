#!/usr/bin/env python3
"""Funniest excuse for being late to work (max 140 chars).

Candidates considered:
1. Toddler hid the car keys in the dog's water bowl and charged
   one cookie for the treasure map.
2. Elevator stuck between floors with a man showing 400 boat
   photos.
3. The bus driver took a detour to return a lost wedding ring.
Option 1 wins: tiny villain, concrete hiding place, and a ransom
price so small the boss has to forgive it.
"""
import os
import sys

LINE = (
    "My toddler hid my car keys in the dog's water bowl, then "
    "charged me one cookie for the treasure map."
)
MAX_CHARS = 140


def main() -> None:
    assert 1 <= len(LINE) <= MAX_CHARS, len(LINE)
    assert "\n" not in LINE
    assert LINE == LINE.strip() and "  " not in LINE
    out = sys.argv[1] if len(sys.argv) > 1 else (
        "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    )
    os.makedirs(os.path.dirname(os.path.abspath(out)), exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
