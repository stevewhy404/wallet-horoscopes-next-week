#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

Writes one horoscope line (20 words, 122 characters) to /output/entry.txt.
Deterministic, standard library only, no network access.
"""

import os

ENTRY = (
    "Mercury retrogrades into your wallet: next week you check "
    "the chart 47 times, panic-sell the bottom, and call it research."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
