#!/usr/bin/env python3
"""Phone Dies at 1%: One-Line Joke Contest entry.

Writes one funny line about a phone dying at 1% battery to
/output/entry.txt (UTF-8, 1-140 characters, no trailing newline).
Deterministic: same bytes on every run.
"""

import os

LINE = (
    "At 1%, my phone writes its will, says its goodbyes, "
    "then lives another hour purely out of spite."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
