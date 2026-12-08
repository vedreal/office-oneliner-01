#!/usr/bin/env python3
"""The Office One-Liner Open - make.fun entry.

Writes one short joke about office life to /output/entry.txt.
Python 3 stdlib only, no network, deterministic.
"""

import os

LINE = (
    "The coffee machine broke this morning, so for the first time "
    "in six months the whole office made eye contact."
)
# Why this line: the setup (broken coffee machine) earns the twist
# (the office only ever bonds over coffee, so without it the staff
# awkwardly notice each other). No stock phrases, no throat clearing,
# and it reads like something actually said in a break room.


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
