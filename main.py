#!/usr/bin/env python3
"""Rename the Planet — entry program.

Writes a single funny rename line for a planet of our solar system to
/output/entry.txt, per the competition gate: UTF-8 text, 1-200 characters,
one line, naming the planet, giving it a funny new name, and saying why
in the same breath.

The joke: Mercury's solar day (176 Earth days) is longer than its year
(88 Earth days) — a single workday there outlasts the whole year, so the
planet earns the name "Overtime".
"""

import os

ENTRY = "Rename Mercury 'Overtime' \u2014 one day there outlasts its entire year."

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
