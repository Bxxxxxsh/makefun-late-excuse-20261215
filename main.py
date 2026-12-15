#!/usr/bin/env python3
"""Write one funny excuse for running late to /output/entry.txt.

The keys were put somewhere safe. Past me is not cooperating.
"""

import os

LINE = (
    "Sorry I'm late - I put my keys somewhere safe, and past me "
    "has lawyered up and refuses to cooperate with the investigation."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
