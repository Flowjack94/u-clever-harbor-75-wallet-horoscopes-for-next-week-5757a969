#!/usr/bin/env python3
"""Wallet Horoscopes for Next Week.

Writes one line, at most 20 words: next week's horoscope for a crypto
wallet, judged by a tired degen.
"""

import os

LINE = (
    "Next week Mercury retrogrades into your gas fees: three swaps, "
    "$41 gone, and your airdrop still says 'coming soon.'"
)


def main():
    # 19 words, 115 chars: Mercury retrograde frames the week; gas fees
    # and a never-arriving airdrop are the two pains, $41 the receipt.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
