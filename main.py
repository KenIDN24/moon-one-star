#!/usr/bin/env python3
"""The Moon Gets One Star — one-line entry.

Writes the exact one-star review to /output/entry.txt.
Sealed gate: 1-120 characters (line is 90 chars, verified).
"""
import os

LINE = "Housekeeping never came once. Astronaut footprints from 1969 are still all over the lobby."


def main() -> None:
    # Sealed-gate guard: entry must be 1-120 chars, one line, non-blank.
    assert 1 <= len(LINE) <= 120, f"line length {len(LINE)} outside 1-120"
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
