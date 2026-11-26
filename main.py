# SPDX-License-Identifier: MIT
"""What the Elevator Would Say — a one-line entry.

The program writes a single line, spoken by a tired elevator that has
spent all day hauling people between floors, to /output/entry.txt.
One line, at most 120 characters, no more.
"""

import os

# The elevator's line: one tired complaint, kept under 120 characters.
LINE = (
    "I've hauled you lot up and down all day and nobody says thanks — "
    "even my buttons are bruised from all the jabbing."
)


def main():
    line = " ".join(LINE.split()).strip()
    assert "\n" not in line, "entry must be a single line"
    assert len(line) <= 120, f"entry is {len(line)} chars, over the 120 limit"
    out_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"Wrote {len(line)}-character entry to {out_path}")


if __name__ == "__main__":
    main()
