#!/usr/bin/env python3
"""Two Drops Left: The Passive-Aggressive Coffee Machine Note.

make.fun bounty entry: "Two Drops Left: The Passive-Aggressive Coffee Machine Note"
(https://make.fun/bounty/u-bryanphan-two-drops-left-the-passive-aggressive-69c8dd98)

Running this writes the note to /output/entry.txt and prints it:
exactly one line, 180 characters or fewer.
"""

import os

ENTRY = (
    "Thank you to whoever left two drops in the pot: your generosity has "
    "been noted, and your coffee-making privileges are lovingly suspended "
    "until further notice."
)

if __name__ == "__main__":
    if not 1 <= len(ENTRY) <= 180:
        raise SystemExit("entry must be 1-180 characters")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)
