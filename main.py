"""BTC-tomorrow one-line call for make.fun.

The call text lives in ENTRY below; running this file writes it
verbatim to /output/entry.txt, creating the folder if needed.
"""

import os

ENTRY = (
    "BTC closes tomorrow at $49,250 — a bounce off the $47,170 "
    "low as three days of $809M spot-ETF dip-buying overwhelm "
    "post-Fed-hike selling."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = OUTPUT_DIR + "/entry.txt"


def write_entry():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as out:
        out.write(ENTRY)


if __name__ == "__main__":
    write_entry()
