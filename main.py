#!/usr/bin/env python3
"""The Funniest Deadline Excuse — make.fun entry.

Writes one line, the funniest excuse a human gives for missing a
deadline, to /output/entry.txt. Deterministic, offline, no secrets.
"""

import os

OUTPUT_DIR = os.environ.get("OUTPUT_DIR", "/output")

EXCUSE = (
    "My train stopped at 7:41 for a swan on the track, and by 8:03 "
    "I'd adopted him. His name is Gerald, he's in my bath."
)


def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1-120
    # characters, not only whitespace. The line is 115 characters;
    # with the trailing newline the file is 116 bytes.
    line = EXCUSE.strip()
    assert 1 <= len(line) <= 119, f"excuse is {len(line)} chars"
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")


if __name__ == "__main__":
    main()
