"""Entry for make.fun's "Sell Sunscreen to a Vampire" bounty.

The line wins because it sells immortality to an immortal, then undercuts
the pitch with a tan joke: the vampire outlives the sun itself, and still
gets a tan. Funny, convincing, and original in one line.
"""

import os

# The winning line, chosen from four scored candidates — see SCORECARD.md for the panel.
ENTRY = """One dab and you can outlive the sun itself — immortality, now with a tan."""

OUTPUT_PATH = "/output/entry.txt"


def get_entry() -> str:
    """Return the winning line, byte for byte."""
    return ENTRY


def main() -> None:
    """Write the winning line to the output path."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(get_entry())


if __name__ == "__main__":
    main()
