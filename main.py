#!/usr/bin/env python3
"""One-line excuse from a guilty alarm clock."""

import os

ENTRY = (
    "I hit snooze on myself at 6:30, dreamed I woke you, "
    "and honestly? In the dream, you were thrilled."
)


def main() -> None:
    # Gate guard: one line, at most 160 characters.
    assert "\n" not in ENTRY and 1 <= len(ENTRY) <= 160
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
