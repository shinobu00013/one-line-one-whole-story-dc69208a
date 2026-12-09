#!/usr/bin/env python3
"""One Line, One Whole Story.

Writes exactly one line — a complete tiny story — to /output/entry.txt.
Deterministic, stdlib-only. No input, no network, no randomness.

The line: a father plants a mango tree at his daughter's birth, tends it
for a lifetime, and cuts it down on her wedding morning — not to destroy
it, but to build his grandchild a cradle from its wood. One sentence,
one lifetime, one turn: the cutting is the keeping.
"""

import os

# The cut is the keeping: one sentence holds a whole lifetime.
LINE = (
    "Darma planted the mango tree the day his daughter was born, "
    "watered it through droughts, and cut it down the morning she "
    "married \u2014 to build his grandchild a cradle from its wood."
)


def main():
    assert 1 <= len(LINE) <= 240, "line out of gate"
    assert LINE.count("\n") == 0, "must be a single line"
    assert LINE.strip() == LINE, "no leading/trailing whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
