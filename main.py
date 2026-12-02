#!/usr/bin/env python3
"""Last Words at One Percent.

A phone battery's final line at 1%, written to /output/entry.txt.
Pure standard library only; deterministic output.
"""

import os

LINE = "I could've made it to the charger. You spent my last percent on a dog falling off a couch."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
