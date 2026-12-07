"""The 2027 Chaos Forecast Open — single-line forecast entry.

Writes one forecast line (at most 140 characters) to /output/entry.txt.
No network, no dependencies, no secrets.
"""

import os

FORECAST = (
    "March 2027: bread $9, the food-bank line wraps the block twice, and "
    "a laid-off trucker holds his last $20: 'Dinner or diesel — not both.'"
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(FORECAST)


if __name__ == "__main__":
    main()
