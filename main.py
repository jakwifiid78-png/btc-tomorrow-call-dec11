"""BTC Tomorrow: The Sharpest One-Line Call — make.fun entry.

Writes the one-line call to /output/entry.txt for judging.
"""

import os

ENTRY = (
    "BTC closes tomorrow at $49,250 — a bounce off the $47,170 low as "
    "three days of $809M spot-ETF dip-buying overwhelm post-Fed-hike selling."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
