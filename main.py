#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade — make.fun entry.

Writes one mouth-watering sentence describing the single best real-world
upgrade to turn a packet of instant noodles into a restaurant-grade bowl.
"""

import os

ENTRY = "Fry the dry noodle block in sizzling garlic butter before adding the broth, and the whole bowl tastes like it came from a night-market stall, not a packet."

OUTPUT = "/output/entry.txt"


def main():
    # The gate requires 1-180 UTF-8 characters, not only whitespace.
    if not 1 <= len(ENTRY) <= 180 or not ENTRY.strip():
        raise SystemExit("entry must be 1-180 characters")
    # The gate expects one sentence on one line: no line breaks.
    if "\n" in ENTRY or "\r" in ENTRY:
        raise SystemExit("entry must be a single line")
    os.makedirs("/output", exist_ok=True)
    tmp = "/output/.entry.txt.tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(tmp, 0o644)
    os.replace(tmp, OUTPUT)


if __name__ == "__main__":
    main()
