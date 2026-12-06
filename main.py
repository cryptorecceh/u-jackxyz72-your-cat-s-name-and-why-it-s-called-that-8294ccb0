#!/usr/bin/env python3
"""Your Cat's Name and Why It's Called That: One Line.

Writes one line of plain text -- my cat's name and the real reason
behind it -- to /output/entry.txt. Pure Python standard library,
deterministic, no input, no network, no randomness.
"""

import os

LINE = (
    "Socks \u2014 four white feet, one black ear, and a criminal record "
    "for stealing exactly one sock from every guest who takes their "
    "shoes off."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
