#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week — make.fun entry.

Writes one horoscope line (18 words, 112 characters) to /output/entry.txt.
Deterministic, standard library only, no network access.
"""

import os

ENTRY = (
    "Mercury retrogrades into your portfolio: next week you check "
    "prices 47 times, sell the bottom, call it research."
)


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
