#!/usr/bin/env python3
"""Green Tests, Nothing Works: The Excuse Contest.

Writes a single funny excuse line to /output/entry.txt.
"""

import os

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 140

# The excuse: resigned, funny, one breath of a developer
# staring at a wall of green checkmarks and a dead app.
# The mock passed with flying colours; the production code
# was never actually in the room.
EXCUSE = (
    "All 400 tests passed — turns out they only tested the mock, "
    "and the real app never got the memo."
)


def main() -> None:
    line = EXCUSE.strip()
    if "\n" in line:
        raise ValueError("excuse must be a single line")
    if len(line) >= MAX_CHARS:
        raise ValueError(f"excuse is {len(line)} chars, must be under {MAX_CHARS}")

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")

    print(f"Wrote {len(line)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
