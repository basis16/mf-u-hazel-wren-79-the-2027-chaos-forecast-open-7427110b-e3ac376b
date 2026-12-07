#!/usr/bin/env python3
"""The 2027 Chaos Forecast Open — entry program.

Writes a single forecast line (at most 140 characters) about how chaotic
the 2027 economic crisis will be, to /output/entry.txt.

The line: one concrete scene, two hard numbers, and a thing a person
would actually say out loud when it happens.
"""

import os

FORECAST = (
    "March 2027: eggs $14 a dozen, rent up 40%, and a mother at the "
    "checkout puts back the milk, whispering, 'We eat half this week.'"
)


def main() -> None:
    text = FORECAST.strip()
    if not text or len(text) > 140:
        raise SystemExit(f"forecast must be 1-140 chars, got {len(text)}")
    if "\n" in text or "\r" in text:
        raise SystemExit("forecast must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to /output/entry.txt")
    print(text)


if __name__ == "__main__":
    main()
