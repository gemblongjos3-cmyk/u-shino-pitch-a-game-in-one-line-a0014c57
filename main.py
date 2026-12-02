"""Entry for make.fun's "Pitch a Game in One Line" bounty.

The program writes a single line — a pitch for a game,
starring a dungeon boss on his day off — to /output/entry.txt.
"""

import os

ENTRY = "You play a dungeon's final boss on his day off — dodging heroes, doing laundry, and wondering if evil pays overtime."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    # The file holds exactly the winning line, no trailing newline.
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
