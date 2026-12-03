#!/usr/bin/env python3
"""The One Percent Excuse — a laptop's final words at 1% battery.

Writes a single one-line excuse, in the laptop's own voice, to
/output/entry.txt (the file the judge reads).
"""

import os

LINE = "One percent, and my last words are: the charger was right there. You saw it. We both saw it."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
