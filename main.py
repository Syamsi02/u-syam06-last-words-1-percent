#!/usr/bin/env python3
"""Last Words at 1 Percent — make.fun entry.

Writes the phone's last words (one line, under 200 characters) to
/output/entry.txt. Pure stdlib, deterministic.
"""

import os

ENTRY = (
    "Plot twist: the 2% warning was a lie - I had 45 minutes left. "
    "I just wanted to watch you panic. Worth it."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
