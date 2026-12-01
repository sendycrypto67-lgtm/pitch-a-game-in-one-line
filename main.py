#!/usr/bin/env python3
"""Pitch a Game in One Line — entry program.

Writes the one-line game pitch to /output/entry.txt.
Gate: UTF-8 text of 1 to 140 characters, not only white space.
"""

import os

# The pitch: 125 characters, 22 words — the title names the game,
# the dash turns the premise, and the last clause is the payoff.
PITCH = "DEAD LAUNDRY: run a laundromat for ghosts \u2014 every stain is unfinished business, and only the right wash cycle sets them free."


def main() -> None:
    text = PITCH.strip()
    assert "\n" not in text, "pitch must be a single line"
    assert 1 <= len(text) <= 140, f"pitch is {len(text)} chars, must be 1-140"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"{len(text)} chars: {text}")


if __name__ == "__main__":
    main()
