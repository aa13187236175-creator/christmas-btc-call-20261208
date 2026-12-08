#!/usr/bin/env python3
"""Emit a concise Bitcoin outlook for Christmas Day 2026 into /output/entry.txt.

Python standard library only; no network access. The output is a fixed,
short English analysis that closes with a single headline price call, a
range, and an explicit confidence level.
"""

import os

OUTLOOK = (
    "Bitcoin heads into Christmas 2026 torn between solid structural demand "
    "and thin holiday liquidity. Three forces decide the year-end price.\n\n"
    "Spot ETFs are the floor: US funds have channelled steady institutional "
    "buying since their January 2024 debut, and December inflows matter more "
    "than retail sentiment. Supply is tight: the April 2024 halving halved "
    "new issuance to 450 BTC daily, and exchange reserves hover near "
    "multi-year lows, so small demand shifts move price sharply. Macro helps: "
    "the Fed is easing, real yields are drifting down, and a softer dollar "
    "supports risk assets.\n\n"
    "What kills this call: a year-end de-risking flush in thin books, a week "
    "of heavy ETF outflows, or a hawkish Fed surprise.\n\n"
    "Christmas Day 2026 call: $145,000, range $120,000-$170,000, "
    "confidence 55%."
)

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(OUTLOOK)

if __name__ == "__main__":
    main()
