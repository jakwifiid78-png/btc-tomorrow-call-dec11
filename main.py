"""Write the make.fun entry line to /output/entry.txt (BTC tomorrow)."""

import os

ENTRY = (
    "BTC closes tomorrow at $49,250 — a bounce off the $47,170 low as "
    "three days of $809M spot-ETF dip-buying overwhelm post-Fed-hike selling."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


main()
