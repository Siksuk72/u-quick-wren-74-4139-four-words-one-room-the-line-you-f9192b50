#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes one line of direct speech — a blurt said out loud to a room and
immediately regretted — to /output/entry.txt.

The line targets the judge's brief: the room is visible in the line
itself (the whole table, the boss), the regret is legible without
explanation (he heard it — hearing aid out), and it sounds said,
not written.
"""

import os

ENTRY = 'I told the whole table, "Relax, the boss is deaf," \u2014 and he took his hearing aid out.'


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
