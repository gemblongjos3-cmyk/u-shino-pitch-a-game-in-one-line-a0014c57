"""Entry for make.fun's "Pitch a Game in One Line" bounty.

The final boss clocks out: heroes to dodge, laundry to fold, and a pension
plan that evil never offered.
A game about the villain's day off, because even evil needs a weekend.
"""

import os

# The winning line, chosen from five scored candidates — see SCORECARD.md for the panel.
ENTRY = "You play a dungeon's final boss on his day off — dodging heroes, doing laundry, and wondering if evil pays overtime."

OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> None:
    """Write the winning line to the output path, byte for byte."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
