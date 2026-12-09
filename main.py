#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line of direct speech — a blurt said out loud to a room and
immediately regretted — to /output/entry.txt.
"""

import os

ENTRY = 'I told the whole table, "Relax, the boss is deaf," \u2014 and he took his hearing aid out.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
